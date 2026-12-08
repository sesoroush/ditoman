"""Exercise the built site through a loopback HTTP server in a network-isolated runner."""
import asyncio
import functools
import http.server
import json
import os
import sys
import threading
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

from playwright.async_api import async_playwright

LANGS = "fa en ar de es fr pt ru tr zh".split()
WIDTHS = (390, 768, 1440)
QUERIES = dict(fa="ایران", en="Iran", ar="إيران", de="Iran", es="Irán", fr="Iran",
               pt="Irã", ru="Иран", tr="İran", zh="伊朗")
root, out = map(Path, sys.argv[1:3])
extra = sys.argv[3:]
rows, missing, external = [], [], Counter()


class Quiet(http.server.SimpleHTTPRequestHandler):
    def copyfile(self, source, outputfile):
        try:
            super().copyfile(source, outputfile)
        except (BrokenPipeError, ConnectionResetError):
            pass  # Chromium cancelled a resource during navigation.

    def log_message(self, *args):
        pass


def filename(stem, lang):
    return stem + ("" if lang == "fa" else "." + lang) + ".html"


MEASURE = r"""async () => {
    await document.fonts.ready;
    const visible = e => !!e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
    const styles = e => {
        if (!e) return null;
        const s = getComputedStyle(e);
        return [s.fontFamily, s.fontSize, s.fontWeight, s.color, s.backgroundColor, s.display];
    };
    const pics = [...document.querySelectorAll('img')].filter(visible);
    const broken = await Promise.all(pics.map(async e => {
        e.loading = 'eager';
        try { await e.decode(); } catch {}
        return e.naturalWidth ? null : (e.getAttribute('src') || '(empty)');
    }));
    const logo = [...document.querySelectorAll('header .brand img')].find(visible);
    const h1 = [...document.querySelectorAll('h1')].find(visible);
    const n = performance.getEntriesByType('navigation')[0];
    return {lang: document.documentElement.lang, dir: getComputedStyle(document.body).direction,
        width: document.documentElement.clientWidth, scroll: document.documentElement.scrollWidth,
        title: document.title, heading: h1?.innerText.trim() || '', main: !!document.querySelector('main'),
        images: pics.length, broken: broken.filter(Boolean),
        newsImages: pics.filter(e=>e.closest('main') && /(?:editorial|social|photos)\//.test(e.currentSrc)).length,
        logo: logo?.naturalWidth ? new URL(logo.currentSrc).pathname : null,
        fonts: [...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family).filter((v,i,a)=>a.indexOf(v)===i).sort(),
        style: [document.body,document.querySelector('header'),h1,document.querySelector('main')].map(styles),
        metrics: {...window.qaPerf, loadMs:n.loadEventEnd, domMs:n.domContentLoadedEventEnd}};
}"""

INIT = """window.qaPerf = {lcpMs:null,cls:0,eventMs:null};
for (const [type,key] of [['largest-contentful-paint','lcpMs'],['layout-shift','cls'],['event','eventMs']]){
 if(!PerformanceObserver.supportedEntryTypes.includes(type)) continue;
 let start=0,last=0,score=0;
 new PerformanceObserver(list=>{for(const e of list.getEntries()){
   if(key==='cls'){if(e.hadRecentInput) continue;
     if(!start||e.startTime-last>=1000||e.startTime-start>=5000){start=e.startTime;score=0;}
     last=e.startTime;score+=e.value;window.qaPerf.cls=Math.max(window.qaPerf.cls,score);}
   else if(key==='eventMs'){if(e.interactionId) window.qaPerf[key]=Math.max(window.qaPerf[key]||0,e.duration);}
   else window.qaPerf[key]=e.startTime;
 }}).observe({type,buffered:true,...(type==='event'?{durationThreshold:16}:{})});
}"""


async def rendered_heading_fonts(context, page):
    """Ask Chromium which faces actually drew a visible headline text node."""
    session = await context.new_cdp_session(page)
    try:
        await session.send("DOM.enable")
        await session.send("CSS.enable")
        await session.send("DOM.getDocument",{"depth":1})
        expression = """(() => {
            for (const h of document.querySelectorAll('h1')) {
                const walk = document.createTreeWalker(h, NodeFilter.SHOW_TEXT);
                while (walk.nextNode()) {
                    const text = walk.currentNode;
                    if (!text.textContent.trim()) continue;
                    const range = document.createRange();
                    range.selectNodeContents(text);
                    if (range.getBoundingClientRect().width) return text.parentElement;
                }
            }
        })()"""
        obj = await session.send("Runtime.evaluate", {"expression":expression})
        if "objectId" not in obj["result"]:
            return []
        node = await session.send("DOM.requestNode",{"objectId":obj["result"]["objectId"]})
        result = await session.send("CSS.getPlatformFontsForNode",{"nodeId":node["nodeId"]})
        return sorted({face["familyName"] for face in result["fonts"] if face["glyphCount"]})
    finally:
        await session.detach()


async def check_page(browser, origin, name, lang, width):
    context = await browser.new_context(viewport={"width":width,"height":900}, locale=lang,
                                        timezone_id="Europe/Lisbon", service_workers="block")
    await context.add_init_script(INIT)
    problems = set()
    row = dict(page=name, lang=lang, viewport=width)
    page = await context.new_page()
    page.set_default_timeout(8000)

    async def route(req_route):
        url = urlsplit(req_route.request.url)
        if req_route.request.method not in ("GET", "HEAD"):
            await req_route.abort()
        elif url.netloc == urlsplit(origin).netloc:
            await req_route.continue_()
        elif url.hostname in ("ditoman.com","www.ditoman.com"):
            await req_route.fulfill(status=302,headers={"Location":origin+url.path+("?" + url.query if url.query else "")})
        else:
            external[url.hostname or "unknown"] += 1
            await req_route.abort()

    await context.route("**/*", route)
    page.on("pageerror", lambda e: problems.add("JS " + str(e).splitlines()[0]))
    def response(r):
        if r.url.startswith(origin + "/") and r.status >= 400:
            problems.add(f"HTTP {r.status} {urlsplit(r.url).path}")
    page.on("response",response)
    page.on("console",lambda m: problems.add("console "+m.text) if m.type=="error" and "net::ERR_FAILED" not in m.text and "Failed to load resource" not in m.text else None)
    try:
        r = await page.goto(origin+"/"+name,wait_until="load",timeout=30000)
        if not r or r.status != 200:
            problems.add("document-status")
        await page.evaluate("new Promise(r => requestAnimationFrame(()=>requestAnimationFrame(r)))")
        data = await asyncio.wait_for(page.evaluate(MEASURE),timeout=30)
        row.update(data)
        row["renderedFonts"] = await rendered_heading_fonts(context,page)
        if data["heading"] and not row["renderedFonts"]:
            problems.add("headline-font-observation")
        if data["lang"] != lang or data["dir"] != ("rtl" if lang in ("ar","fa") else "ltr"):
            problems.add("edition-direction-or-language")
        if not data["heading"] or not data["main"] or not data["title"]:
            problems.add("page-content")
        if data["scroll"] > data["width"] + 1:
            problems.add("horizontal-overflow")
        for img in data["broken"]:
            problems.add("image "+img)
        if not data["logo"]:
            problems.add("header-logo")
        if not data["fonts"]:
            problems.add("webfont")
        if name.startswith("index.") and not data["newsImages"]:
            problems.add("home-news-images")
        if (name.startswith("index.") or name.startswith("about.")) and lang in ("fa","en"):
            await page.screenshot(path=out / f"{name}-{width}.png", animations="disabled")
        if name.startswith("index."):
            async def menu():
                await page.locator("#menuBtn").click()
                await page.locator("#menuPanel a:visible").first.wait_for()
                if await page.locator("#menuBtn").get_attribute("aria-expanded") != "true":
                    raise ValueError("aria-expanded")
                await page.keyboard.press("Escape")
                await page.locator("#menuPanel").wait_for(state="hidden")
                row["metrics"]["eventMs"]=await page.evaluate("window.qaPerf.eventMs")
                await page.locator("#menuBtn").click()
                # Follow the real library entry, including each edition's editorial fallback.
                library=page.locator('#menuPanel a[href*="books."]:visible').first
                address=await library.get_attribute("href")
                await library.click()
                await page.wait_for_load_state("load")
                if not page.url.endswith(address) or not await page.locator("main").count():
                    raise ValueError("library route")
                await page.goto(origin+"/"+name,wait_until="load")
            async def search():
                await page.locator(".search-btn").click()
                await page.locator(".sx-q").fill(QUERIES[lang])
                result=page.locator(".sx-list a").first
                await result.wait_for()
                if not await result.get_attribute("href"):
                    raise ValueError("empty result URL")
                await result.click()
                await page.wait_for_load_state("load")
                if not await page.locator("main").count() or page.url.rstrip("/") == origin+"/"+name:
                    raise ValueError("search result navigation")
            async def switch():
                await page.goto(origin+"/"+name,wait_until="load")
                next_lang=LANGS[(LANGS.index(lang)+1)%len(LANGS)]
                await page.locator(".lang-btn:visible").first.click()
                await page.locator(f'.lang-opt[data-code="{next_lang}"]').click()
                await page.wait_for_function("(lang)=>document.documentElement.lang===lang",arg=next_lang)
                if urlsplit(page.url).path not in ("/"+filename("index",next_lang), "/" if next_lang=="fa" else "/"+filename("index",next_lang)):
                    raise ValueError("language URL")
            for label, interaction in (("menu",menu),("search",search),("language-switch",switch)):
                try:
                    await interaction()
                except Exception as e:
                    problems.add(label)
                    row.setdefault("details",{})[label]=str(e).splitlines()[0][:240]
    except Exception as e:
        problems.add("browser-execution")
        row["error"] = repr(e)[:350]
    finally:
        rows.append(dict(row, problems=sorted(problems)))
        await context.close()


async def run():
    server = http.server.ThreadingHTTPServer(("127.0.0.1",0), functools.partial(Quiet,directory=str(root)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    origin = f"http://127.0.0.1:{server.server_port}"
    jobs = []
    for stem in ("index","prices","learn","iran","books","navigator","about"):
        for lang in LANGS:
            name = filename(stem,lang)
            if not (root/name).is_file():
                if stem in ("index","prices","learn","iran") or lang in ("fa","en"):
                    missing.append(name)
                continue
            jobs.extend((name,lang,width) for width in WIDTHS)
    for name in extra:
        if (root/name).is_file() and (name,"fa",WIDTHS[0]) not in jobs:
            parts=Path(name).name.split(".")
            lang=parts[-2] if len(parts)>2 and parts[-2] in LANGS else "fa"
            jobs.extend((name,lang,w) for w in WIDTHS if (name,lang,w) not in jobs)
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=os.getenv("QA_CHROMIUM"),
                    args=["--disable-dev-shm-usage","--disable-gpu","--no-proxy-server"])
        version = browser.version
        sem=asyncio.Semaphore(3)
        async def job(args):
            async with sem:
                await check_page(browser,origin,*args)
        await asyncio.gather(*(job(j) for j in jobs))
        retry = [row for row in rows if any(p in {"menu","search","language-switch","browser-execution"} for p in row["problems"])]
        for first in retry:
            rows.remove(first)
            await check_page(browser,origin,first["page"],first["lang"],first["viewport"])
            rows[-1]["first_attempt"] = {"problems":first["problems"],"details":first.get("details",{}),"error":first.get("error")}
        await browser.close()
    server.shutdown()
    rows.sort(key=lambda r:(r["page"],r["viewport"]))
    (out/"browser.json").write_text(json.dumps(dict(chromium=version,missing=missing, rows=rows,
            external_blocked=dict(external)),ensure_ascii=False))
    print("browser cases",len(rows),"cases with findings",sum(bool(r["problems"]) for r in rows),"missing",missing)

asyncio.run(run())
