"""Run with Playwright and installed Chromium after the scoped live build."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import threading
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, *args):
        pass


def static_quotes(browser, origin, en):
    """Test the actual links before hydration, including repeated leaderboard stocks."""
    p = browser.new_page(java_script_enabled=False)
    p.route('**/*', lambda route: route.continue_() if route.request.url.startswith(origin) else route.abort())
    p.goto(origin + ('bourse.en.html' if en else 'bourse.html'))
    links = set(p.locator('.bh a[href^="#stock-"]').evaluate_all('els => els.map(a => a.hash.slice(1))'))
    targets = p.locator('.bh-target').evaluate_all('els => els.map(e => e.id)')
    assert links and len(targets) == len(set(targets)) and links == set(targets)
    first = p.locator('.bh-co').first
    anchor = first.get_attribute('href')
    first.click()
    target = p.locator(anchor)
    target.wait_for(state='visible', timeout=5000)
    assert anchor[7:] in target.text_content()
    print('PASS static quotes', len(links), 'en' if en else 'fa', flush=True)
    p.close()


def practice(p, en):
    p.click('#bh-learn a[href="#bh-practice"]')
    p.wait_for_selector('#bh-case fieldset')
    assert p.locator('#bh-case fieldset').count() == 3
    assert p.evaluate("document.body.scrollWidth <= innerWidth")
    start = p.locator('#bh-from').input_value()
    end = p.locator('#bh-to').input_value()
    tickers = [p.locator('#bh-' + x).input_value() for x in ('a','b')]
    for i in range(3):
        p.check(f'#bh-case input[name=q{i}][value="0"]')
    p.click('#bh-case button[type=submit]')
    feedback = p.locator('#bh-feedback')
    assert ('3 / 3' if en else '۳ / ۳') in feedback.inner_text()
    assert p.evaluate("document.body.scrollWidth <= innerWidth")
    if en:
        assert not re.search('[آ-ی]',p.locator('#bh-practice').inner_text())
    with p.expect_download() as downloaded:
        feedback.locator('button').click()
    raw = downloaded.value.path().read_bytes()
    assert all(len(line) <= 75 for line in raw.split(b'\r\n'))
    ics = raw.replace(b'\r\n ',b'').decode()
    assert ics.count('BEGIN:VEVENT') == 3
    dates = re.findall(r'DTSTART;VALUE=DATE:(\d{8})',ics)
    assert dates == p.evaluate("""() => [7,30,90].map(offset => {
        const d = new Date();
        return new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()+offset))
            .toISOString().slice(0,10).replace(/-/g,'');
    })""")
    fragment = ics.split('URL:https://ditoman.com/')[1].split('#')[1].split('\r')[0]
    assert fragment == '/'.join(['bh-practice', *tickers, start, end])
    p.check('#bh-case input[name=q0][value="1"]')
    assert not feedback.inner_text()
    p.click('#bh-case button[type=submit]')
    assert ('2 / 3' if en else '۲ / ۳') in feedback.inner_text()
    p.select_option('#bh-period','1')
    assert not feedback.inner_text()
    p.evaluate('hash => location.hash = hash',fragment)
    p.wait_for_function("day => document.querySelector('#bh-from').value === day",arg=start)
    assert p.locator('#bh-to').input_value() == end
    p.evaluate("hash => location.hash = hash",fragment.replace(start, '1990-01-01'))
    p.wait_for_selector('#bh-case form',state='detached')
    assert p.locator('#bh-result svg').count() == 0
    p.select_option('#bh-period','all')
    p.click('#bh-practice summary')



def exercise(browser, origin, en, width):
    issues = []
    p = browser.new_page(viewport={'width': width, 'height': 850}, reduced_motion='reduce')
    p.set_default_timeout(12000)
    p.on('pageerror', lambda e: issues.append(str(e)))
    p.on('response', lambda r: issues.append(r.url) if r.status >= 400 else None)
    p.route('**/*',lambda route:route.continue_() if route.request.url.startswith(origin) else route.abort())
    p.goto(origin + ('bourse.en.html' if en else 'bourse.html'))
    p.add_style_tag(content='html{scroll-behavior:auto!important}')
    p.wait_for_selector('#bh-result svg')
    p.evaluate("document.fonts.ready")
    assert p.eval_on_selector_all("#bh-result svg text", """labels => labels.length >= 2 &&
      labels.every(t => t.getBBox().x + t.getBBox().width < 50)"""), "Chart labels overlap data"
    assert p.evaluate("document.body.scrollWidth <= innerWidth")
    data = json.loads(p.locator('#bh-data').text_content())
    assert len(data['rows']) == p.locator('#bh-a option').count()
    assert p.locator('#bh-top tbody tr:visible').count() == 20
    p.click('#bh-more')
    assert p.locator('#bh-top tbody tr:visible').count() == 100
    p.click('#bh-more')
    if en:
        assert not re.search('[آ-ی]',p.locator('.bh').inner_text())
    practice(p, en)
    for button in ('1','3','6'):
        p.select_option('#bh-period',button)
        p.wait_for_selector('#bh-result svg')
        assert '—' not in p.locator('#bh-result tbody tr').nth(2).locator('td').nth(2).inner_text()
    p.select_option('#bh-from',p.locator('#bh-to').input_value())
    assert p.locator('#bh-result svg').count() == 0
    assert not p.locator('#bh-case form').count()
    p.select_option('#bh-period','all')
    p.wait_for_selector('#bh-result svg')
    p.select_option('#bh-mode','groups')
    assert 2 <= p.locator('#bh-a option').count() <= len(data['rows'])
    assert p.locator('#bh-pair tbody tr').count() >= 5
    p.select_option('#bh-mode','stocks')
    a = p.locator('#bh-a').input_value()
    p.select_option('#bh-b',a)
    assert p.locator('#bh-a').input_value() != p.locator('#bh-b').input_value()
    q = p.locator('#bh-in')
    q.fill('Mobarakeh' if en else 'فولاد')
    assert 'IRO1FOLD0001' in p.locator('#bh-res a').first.get_attribute('href')
    q.press('ArrowDown')
    q.press('Enter')
    p.wait_for_function("document.querySelector('#bh-a').value === 'IRO1FOLD0001'")
    q.fill('فرابورس')
    q.press('Enter')
    p.wait_for_function("document.querySelector('#bh-a').value === 'IRO3FRBZ0001'")
    assert not p.locator('#bh-pair a[href*="bank-saman"]').count()
    q.fill('no-such-company-xx')
    assert not p.locator('#bh-res a').count()
    q.press('Escape')
    assert p.locator('#bh-res').is_hidden()
    assert p.evaluate("document.body.scrollWidth <= innerWidth")
    if width == 1280:
        results = p.evaluate("""async lang => {
          const cs = JSON.parse(document.querySelector('#bh-data').textContent).rows;
          const bad = [];
          for (const c of cs) {
            const asset = c.art?.[lang];
            if (!asset) continue;
            const pic = new Image();
            pic.src = asset.path;
            try { await pic.decode(); } catch { bad.push(c.id); }
          }
          return bad;
        }""",'en' if en else 'fa')
        assert not results, results
    assert not issues, issues
    print('PASS',width,'en' if en else 'fa',flush=True)
    p.close()


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server, sync_playwright() as pw:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        b = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        try:
            for english in (False, True):
                static_quotes(b, 'http://127.0.0.1:%s/' % server.server_port, english)
            for w in (360,768,1280):
                for english in (False,True):
                    exercise(b,'http://127.0.0.1:%s/' % server.server_port, english,w)
        finally:
            b.close()
            server.shutdown()
