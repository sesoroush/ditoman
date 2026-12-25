"""What a reader gets on the published pages of CL-2026-12-24-06, 10 and 12 (read-only)."""
import re, time
from playwright.sync_api import sync_playwright
B = "https://ditoman.com/"
SOON = ["به‌زودی", "به زودی", "در حال تکمیل", "هنوز تأیید نشده", "در دست آماده", "Coming soon", "Being gathered", "Not yet confirmed"]
P = ["calendar", "fact-check", "iran", "navigator", "books", "prices", "automotive", "housing", "markets", "account", "who-owns-the-news", "iran-trees",
     "iran-industry-companies", "iran-energy", "nobitex", "kalleh", "digikala", "usd-price", "bitcoin-price", "eur-price", "index", "authors", "culture", "learn", "book-factfulness"]
COUNT = {"calendar": "#cal .ev", "fact-check": "main .fp-card", "iran": "#compare a", "books": "main details.bq", "prices": "main .pc-tile, main .px-tile, main .hub-tile", "usd-price": "main table tr"}
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for lang in ("fa", "en"):
        for w in (390, 1440):
            c = b.new_context(viewport={"width": w, "height": 860}, locale="fa-IR" if lang == "fa" else "en-GB")
            c.route("**/*", lambda r: r.abort() if re.search(r"google-analytics|googletagmanager|doubleclick", r.request.url) else r.continue_())
            if lang == "en": c.add_init_script("try{localStorage.setItem('ditoman-lang','en')}catch(e){}")
            for n in P:
                f = n + (".en" if lang == "en" else "") + ".html"; pg = c.new_page(); er = []
                pg.on("pageerror", lambda e: er.append(str(e)[:120]))
                try:
                    r = pg.goto(B + f + "?v=" + str(int(time.time())), wait_until="load", timeout=45000); pg.wait_for_timeout(900)
                    t = pg.evaluate("document.querySelector('main')?document.querySelector('main').innerText:''")
                    soon = [k for k in SOON if k in t]
                    ov = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
                    acc = pg.evaluate("[...document.querySelectorAll('header a, footer a, nav a, .menu-panel a')].filter(a=>/account(\\.en)?\\.html/.test(a.href)).length")
                    img = pg.evaluate("[...document.images].filter(i=>i.offsetWidth>0&&i.complete&&i.naturalWidth===0).map(i=>i.currentSrc||i.src).slice(0,3)")
                    h1 = pg.evaluate("(([...document.querySelectorAll('h1')].find(e=>e.getClientRects().length)||{}).innerText||'').replace(/\\s+/g,' ').slice(0,60)")
                    nn = pg.evaluate("s=>document.querySelectorAll(s).length", COUNT[n]) if n in COUNT else ""
                    rob = pg.evaluate("(document.querySelector('meta[name=robots]')||{}).content||''")
                    flag = "" if r.status == 200 and not er and ov <= 0 and not img and not soon else " <<<"
                    bad += bool(flag)
                    print(f"{f} {w} {r.status} | {h1} | text {len(t)} | count {nn} | account links {acc} | {('robots ' + rob) if 'noindex' in rob else ''} {soon or ''} {('overflow ' + str(ov)) if ov > 0 else ''} {er or ''} {img or ''}{flag}")
                    if w == 390 and lang == "fa" and n in ("calendar", "fact-check", "prices", "iran", "nobitex", "index"): pg.screenshot(path=f"shot-{n}.jpg", type="jpeg", quality=60)
                except Exception as e:
                    bad += 1; print(f"{f} {w} FAILED {str(e)[:160]} <<<")
                pg.close()
            c.close()
    b.close()
print(f"\npages with something to look at: {bad}")
