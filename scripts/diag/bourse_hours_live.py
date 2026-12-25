"""CL-2026-12-25-01 on the published site: the exchange page's "market is open" badge at set times (read-only).
The page and its scripts are the live ones; only the clock and the day written in the data file are set by the test."""
import datetime as D, json, time, re
from playwright.sync_api import sync_playwright
B = "https://ditoman.com/"
TZ = D.timezone(D.timedelta(hours=3, minutes=30))
CASES = [((2026, 12, 28), 12, 20, True), ((2026, 12, 28), 12, 40, False), ((2026, 12, 29), 8, 50, False), ((2026, 12, 29), 9, 5, True),
         ((2026, 12, 29), 12, 45, True), ((2026, 12, 29), 13, 0, False), ((2027, 1, 5), 12, 59, True), ((2027, 1, 5), 13, 20, False)]
wrong = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    base = b.new_context().request.get(B + "market/bourse/live.json?v=" + str(int(time.time()))).json()
    print("published data file: last session", base["session_date"], "fetched", base["fetched_utc"], "rows", len(base["rows"]))
    for page in ("bourse.html", "bourse.en.html"):
        for day, h, m, want in CASES:
            now = D.datetime(*day, h, m, tzinfo=TZ)
            j = dict(base, session_date="%04d-%02d-%02d" % day, fetched_utc=(now - D.timedelta(minutes=3)).astimezone(D.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
            c = b.new_context(viewport={"width": 390, "height": 860}); er = []; scripts = []
            def route(r, j=j):
                u = r.request.url
                if re.search(r"/(live|bourse)\.json", u): r.fulfill(status=200, content_type="application/json", headers={"access-control-allow-origin": "*"}, body=json.dumps(j))
                elif re.search(r"google-analytics|googletagmanager|doubleclick", u): r.abort()
                else: r.continue_()
            c.route("**/*", route)
            if ".en." in page: c.add_init_script("try{localStorage.setItem('ditoman-lang','en')}catch(e){}")
            pg = c.new_page(); pg.on("pageerror", lambda e: er.append(str(e)[:120])); pg.on("request", lambda r: scripts.append(r.url) if "bourse-live.js" in r.url else None)
            pg.clock.set_fixed_time(now); pg.goto(B + page + "?v=" + str(int(time.time())), wait_until="load", timeout=45000); pg.wait_for_timeout(900)
            v = pg.evaluate("[!!document.getElementById('bh-open')&&!document.getElementById('bh-open').hidden,(document.getElementById('bh-open')||{}).textContent]")
            ok = v[0] == want and not er; wrong += not ok
            print(page, now.strftime("%d %b %H:%M Tehran"), "| badge", v[0], "| wanted", want, "|", (scripts or ["no script"])[0].split("/")[-1], "|", "ok" if ok else "WRONG " + str(er)); c.close()
        c = b.new_context(viewport={"width": 390, "height": 860}); pg = c.new_page(); er = []; pg.on("pageerror", lambda e: er.append(str(e)[:120]))
        if ".en." in page: c.add_init_script("try{localStorage.setItem('ditoman-lang','en')}catch(e){}")
        pg.goto(B + page + "?v=" + str(int(time.time())), wait_until="load", timeout=45000); pg.wait_for_timeout(1500)
        print(page, "as it is now | stamp:", pg.evaluate("(document.getElementById('bh-stamp')||{}).innerText"), "| open", pg.evaluate("!document.getElementById('bh-open').hidden"), "| delayed", pg.evaluate("!document.getElementById('bh-late').hidden"),
              "| overflow", pg.evaluate("document.documentElement.scrollWidth-innerWidth"), "|", er or "no error")
        pg.screenshot(path="shot-" + page.replace(".html", "") + ".jpg", type="jpeg", quality=60); c.close()
    b.close()
print("exchange hours: cases that do not match:", wrong)
