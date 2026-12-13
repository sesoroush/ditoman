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
    for button in ('1','3','6'):
        p.select_option('#bh-period',button)
        p.wait_for_selector('#bh-result svg')
        assert '—' not in p.locator('#bh-result tbody tr').nth(2).locator('td').nth(2).inner_text()
    p.select_option('#bh-from',p.locator('#bh-to').input_value())
    assert p.locator('#bh-result svg').count() == 0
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
