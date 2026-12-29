"""Iran Services Directory (سامانه‌های ایران) — iran-services.html and its English twin.

    python3 scripts/build_services.py            # live page + English twin + link blocks
    python3 scripts/build_services.py --draft    # same pages, noindex

Data: data/services/services.json — the single list of official systems (operating body, use,
audience, status, last check, source, address history). Status values: verified (checked from inside
Iran or on the operating body's own site), unverified (address from official sources, not yet
checked from inside Iran), moved, down. The page never asks for or stores any login data.

Link blocks (between services:start / services:end markers) go into iran.html (Iran Navigator) and
navigator.html (starting a business) and are rewritten on every run. build_iran.py keeps the
Iran Navigator block through iran_gateway.top().
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_front as F  # noqa: E402
F.LIVE = "--draft" not in sys.argv
import build_en_pages as E  # noqa: E402
import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)

t, esc = F.t, F.esc
DATA = json.loads((ROOT / "data/services/services.json").read_text(encoding="utf-8"))
NAME = "iran-services.html"
START, END = "<!-- services:start -->", "<!-- services:end -->"
ST = {"verified": ("تأییدشده", "Verified"), "unverified": ("بررسی از داخل ایران: در انتظار", "In-Iran check: pending"),
      "moved": ("نشانی تغییر کرده", "Address changed"), "down": ("خارج از دسترس", "Unavailable")}

CSS = """
.gd { max-width: 1080px; width: 100%; min-width: 0; margin: 0 auto; }
.gd-draft { background: #fff7cc; border: 1px solid #e9d68a; border-radius: 6px; padding: 10px 14px; font-size: .88rem; color: #3b332c; margin-bottom: 18px; }
.gd-hero { padding: 18px 0 6px; }
.gd-crumb { font-size: .84rem; color: #5c5248; margin-bottom: 12px; } .gd-crumb a { color: #192B78; }
.gd-kick { display: inline-block; font-size: .8rem; font-weight: 500; color: #192B78; letter-spacing: .04em; margin-bottom: 8px; }
.gd-hero h1 { font-size: clamp(1.9rem, 4.4vw, 3rem); font-weight: 800; line-height: 1.35; color: #090909; }
html[data-lang="en"] .gd-hero h1 { font-family: "Marcellus", Georgia, serif; font-weight: 400; line-height: 1.15; }
.gd-hero p { color: #3b332c; font-size: 1.08rem; line-height: 1.9; margin-top: 10px; max-width: 62ch; }
.sv-tools { position: sticky; top: 0; z-index: 3; background: #F5EBE1; padding: 16px 0 10px; margin-top: 18px; border-bottom: 1px solid #e2d5c5; }
.sv-tools label { display: block; font-size: .86rem; color: #5c5248; margin-bottom: 6px; }
.sv-tools input { width: 100%; font: inherit; padding: 12px 14px; border: 1px solid #090909; border-radius: 6px; background: #fff; color: #090909; }
.sv-chips { display: flex; gap: 6px; overflow-x: auto; padding: 10px 0 2px; scrollbar-width: none; }
.sv-chips::-webkit-scrollbar { display: none; }
.sv-chip { flex: 0 0 auto; font: 500 .84rem inherit; padding: 6px 12px; border-radius: 999px; border: 1px solid #d6c8b6; background: transparent; color: #3b332c; cursor: pointer; white-space: nowrap; }
.sv-chip[aria-pressed="true"] { background: #090909; color: #fff; border-color: #090909; }
.sv-chip.au[aria-pressed="true"] { background: #192B78; border-color: #192B78; }
.sv-count { font-size: .82rem; color: #5c5248; margin-top: 8px; }
.sv-sec { margin-top: 34px; }
.sv-sec > h2 { font-size: 1.3rem; font-weight: 700; color: #090909; border-top: 2px solid #090909; padding-top: 12px; margin-bottom: 6px; display: flex; align-items: baseline; gap: 10px; }
html[data-lang="en"] .sv-sec > h2 { font-family: "Marcellus", Georgia, serif; font-weight: 400; font-size: 1.55rem; }
.sv-sec > h2 small { font: 500 .78rem "Poppins", sans-serif; color: #6f655b; }
.sv-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 32px; }
.sv-it { padding: 14px 2px; border-bottom: 1px solid #e2d5c5; display: grid; gap: 3px; }
.sv-it b { font-weight: 600; font-size: 1rem; line-height: 1.6; color: #090909; }
.sv-it p { margin: 0; color: #3b332c; font-size: .9rem; line-height: 1.75; }
.sv-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 10px; margin-top: 4px; font-size: .78rem; color: #5c5248; }
.sv-st { font-style: normal; font-weight: 500; border-radius: 999px; padding: 1px 9px; border: 1px solid; white-space: nowrap; }
.sv-st.unverified { color: #7a5b00; border-color: #e9d68a; background: #fff7cc; }
.sv-st.verified { color: #1b6e31; border-color: #9fd3ad; background: #ecf8ef; }
.sv-st.moved, .sv-st.down { color: #9b1b1b; border-color: #e8aaaa; background: #fdeeee; }
.sv-go { margin-inline-start: auto; font: 500 .86rem "Poppins", sans-serif; color: #192B78 !important; direction: ltr; text-decoration: none; }
.sv-go:hover { text-decoration: underline; text-decoration-color: #FFD000; text-decoration-thickness: 2px; text-underline-offset: 4px; }
.sv-was { font-size: .76rem; color: #6f655b; direction: ltr; unicode-bidi: plaintext; }
.sv-none { padding: 30px 0; color: #5c5248; }
.gd-note { background: #fff; border: 1px solid #e2d5c5; border-inline-start: 5px solid #192B78; border-radius: 6px; padding: 14px 16px; font-size: .9rem; line-height: 1.9; color: #3b332c; margin-top: 34px; }
.sv-report { display: inline-block; margin-top: 12px; color: #192B78 !important; font-weight: 500; }
@media (max-width: 760px) { .sv-grid { grid-template-columns: minmax(0, 1fr); } }
"""

JS = """
(function(){
  var q=document.getElementById('svq'), cat='all', aud='all', all=[].slice.call(document.querySelectorAll('.sv-it'));
  function norm(s){return (s||'').toLowerCase().replace(/[يى]/g,'ی').replace(/ك/g,'ک').replace(/\\u200c/g,' ');}
  function run(){
    var t=norm(q.value).trim(), n=0;
    all.forEach(function(el){
      var ok=(cat==='all'||el.dataset.cat===cat)&&(aud==='all'||(' '+el.dataset.aud+' ').indexOf(' '+aud+' ')>-1)&&(!t||norm(el.dataset.s+' '+el.textContent).indexOf(t)>-1);
      el.hidden=!ok; if(ok)n++;
    });
    document.querySelectorAll('.sv-sec').forEach(function(s){s.hidden=!s.querySelector('.sv-it:not([hidden])');});
    document.querySelectorAll('.svn').forEach(function(b){b.textContent=b.dataset.fa?String(n).replace(/\\d/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d];}):n;});
    document.getElementById('svnone').hidden=n>0;
  }
  function chips(sel,set){
    document.querySelectorAll(sel).forEach(function(b){
      b.addEventListener('click',function(){
        document.querySelectorAll(sel).forEach(function(x){x.setAttribute('aria-pressed','false');});
        b.setAttribute('aria-pressed','true'); set(b.dataset.v); run();
      });
    });
  }
  chips('.sv-chip.ca',function(v){cat=v;}); chips('.sv-chip.au',function(v){aud=v;});
  function ph(){q.placeholder=q.getAttribute(document.documentElement.getAttribute('data-lang')==='en'||document.body.getAttribute('data-lang')==='en'?'data-en':'data-fa')||'';}
  ph(); new MutationObserver(ph).observe(document.body,{attributes:true,attributeFilter:['data-lang']});
  q.addEventListener('input',run); run();
})();
"""



def fa_num(n):
    return str(n).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


def dom(url):
    return re.sub(r"^https?://", "", url).rstrip("/")


def page():
    cats, svc = DATA["categories"], DATA["services"]
    chips_c = f'<button type="button" class="sv-chip ca" data-v="all" aria-pressed="true">{t("همه", "All")}</button>' + "".join(
        f'<button type="button" class="sv-chip ca" data-v="{c["id"]}" aria-pressed="false">{t(esc(c["fa"]), esc(c["en"]))}</button>' for c in cats)
    chips_a = f'<button type="button" class="sv-chip au" data-v="all" aria-pressed="true">{t("برای: همه", "For: all")}</button>' + "".join(
        f'<button type="button" class="sv-chip au" data-v="{k}" aria-pressed="false">{t(esc(v["fa"]), esc(v["en"]))}</button>' for k, v in DATA["audiences"].items())
    secs = []
    for c in cats:
        items = [x for x in svc if x["cat"] == c["id"]]
        if not items:
            continue
        rows = []
        for x in items:
            d = dom(x["url"])
            search = " ".join([x["fa"], x["en"], x["use"]["fa"], x["use"]["en"], x["org"]["fa"], x["org"]["en"], d])
            was = "".join(f'<span class="sv-was">{t("نشانی قبلی: " + esc(dom(h["from"])), "Former address: " + esc(dom(h["from"])))}</span>' for h in x["history"])
            rows.append(
                f'<div class="sv-it" id="s-{x["id"]}" data-cat="{c["id"]}" data-aud="{" ".join(x["audience"])}" data-s="{esc(search)}">'
                f'<h3>{t(esc(x["fa"]), esc(x["en"]))}</h3><p>{t(esc(x["use"]["fa"]), esc(x["use"]["en"]))}</p>'
                f'<div class="sv-meta"><span>{t("نهاد متولی: " + esc(x["org"]["fa"]), "Operated by: " + esc(x["org"]["en"]))}</span>'
                f'<em class="sv-st {x["status"]}">{t(*ST[x["status"]])}</em>{was}'
                f'<a class="sv-go" href="{esc(x["url"])}" target="_blank" rel="noopener noreferrer nofollow">{esc(d)} <span aria-hidden="true">↗</span></a></div></div>')
        secs.append(f'<section class="sv-sec" id="{c["id"]}"><h2>{t(esc(c["fa"]), esc(c["en"]))} <small>{t(fa_num(len(items)), str(len(items)))}</small></h2>'
                    f'<div class="sv-grid">{"".join(rows)}</div></section>')
    n = len(svc)
    html_body = (f'<style>{CSS}</style><div class="gd">'
                 f'<div class="gd-hero"><nav class="gd-crumb" aria-label="breadcrumb"><a href="iran.html">{t("ایران نویگیتر", "Iran Navigator")}</a> › <span>{t("سامانه‌ها و خدمات الکترونیکی", "Online services")}</span></nav>'
                 f'<span class="gd-kick">{t("ایران نویگیتر", "Iran Navigator")}</span>'
                 f'<h1>{t("سامانه‌های ایران", "Iran Services Directory")}</h1>'
                 f'<p>{t("نشانی رسمی، کاربرد و نهاد متولی سامانه‌هایی که کار روزمره‌ی کسب‌وکار، حسابداری و شهروندی به آن‌ها گره خورده است؛ یک‌جا و قابل جست‌وجو.", "Official address, purpose and operating body of the systems that everyday business, accounting and citizen tasks in Iran depend on, searchable in one place.")}</p></div>'
                 f'<div class="sv-tools"><label for="svq">{t("جست‌وجوی سامانه، کاربرد یا نهاد", "Search a system, task or body")}</label>'
                 f'<input id="svq" type="search" autocomplete="off" data-fa="مثلاً: اظهارنامه، کارت بازرگانی، سجام" data-en="e.g. tax return, trade card, Sejam">'
                 f'<div class="sv-chips" role="group" aria-label="category">{chips_c}</div><div class="sv-chips" role="group" aria-label="audience">{chips_a}</div>'
                 f'<div class="sv-count">{t(f'<b class="svn" data-fa="1">{fa_num(n)}</b> سامانه', f'<b class="svn">{n}</b> systems')}</div></div>'
                 f'{"".join(secs)}<p class="sv-none" id="svnone" hidden>{t("نتیجه‌ای پیدا نشد.", "No results.")}</p>'
                 f'<div class="gd-note">{t("<b>دیتومان هیچ رمز، کد ملی یا اطلاعات ورودی از شما نمی‌گیرد.</b> همه‌ی پیوندها مستقیم به سایت رسمی همان نهاد می‌روند. پیش از وارد کردن اطلاعات، نشانی نوار مرورگر را با نشانی این صفحه مقایسه کنید. بعضی سامانه‌ها فقط از داخل ایران باز می‌شوند. برچسب «بررسی از داخل ایران» یعنی نشانی از منابع رسمی گرفته شده و بررسی دوره‌ای آن از داخل ایران هنوز ثبت نشده است.", "<b>Ditoman never asks for passwords, national ID numbers or login details.</b> Every link goes straight to the operating body\'s official site. Compare the address bar with the address listed here before entering anything. Some systems open only from inside Iran. The “in-Iran check” label means the address comes from official sources and its periodic check from inside Iran has not been recorded yet.")}'
                 f'<br><a class="sv-report" href="contact.html">{t("گزارش پیوند خراب یا نشانی تازه", "Report a broken link or new address")}</a></div>'
                 f'</div><script>{JS}</script>')
    return F.shell(NAME, "سامانه‌های ایران؛ نشانی رسمی خدمات الکترونیکی | دیتومان", "Iran Services Directory: official online systems | Ditoman",
                   f"نشانی رسمی {fa_num(n)} سامانه‌ی ایران در یک‌جا: مالیات، بیمه، ثبت شرکت، تجارت و گمرک، بانک و بورس، مجوزها، قوانین و خدمات عمومی.",
                   html_body, active="iran",
                   desc_en=f"Official addresses of {n} Iranian online systems in one place: tax, insurance, company registration, trade and customs, banking and capital market, licences, laws and public services.")


def link_block():
    n = len(DATA["services"])
    top = "".join(f'<a href="{NAME}#{c["id"]}">{t(esc(c["fa"]), esc(c["en"]))}</a>' for c in DATA["categories"])
    return (f'{START}<section class="sv-link" aria-label="Iran Services Directory"><style>'
            '.sv-link{max-width:1180px;margin:26px auto;padding:0 20px}.sv-link>a.sv-lk{display:block;background:#fff;border:1px solid #e2d5c5;border-inline-start:5px solid #192B78;border-radius:6px;padding:16px 18px;color:#090909!important;text-decoration:none}'
            '.sv-link>a.sv-lk:hover{border-color:#090909}.sv-link b{display:block;font-weight:700;font-size:1.12rem}.sv-link small{display:block;color:#5c5248;font-size:.92rem;margin-top:3px;line-height:1.8}'
            '.sv-link nav{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}.sv-link nav a{font-size:.82rem;padding:4px 10px;border:1px solid #d6c8b6;border-radius:999px;color:#3b332c!important;text-decoration:none}.sv-link nav a:hover{border-color:#090909}'
            f'</style><a class="sv-lk" href="{NAME}"><b>{t("سامانه‌های ایران", "Iran Services Directory")} <span aria-hidden="true">{t("←", "→")}</span></b>'
            f'<small>{t(f"نشانی رسمی {fa_num(n)} سامانه: مالیات، بیمه، ثبت، تجارت، بانک و بورس، مجوزها، قوانین و خدمات عمومی؛ با جست‌وجو و فیلتر.", f"Official addresses of {n} systems: tax, insurance, registration, trade, banking and capital market, licences, laws and public services; searchable.")}</small></a>'
            f'<nav>{top}</nav></section>{END}')


def put_block(name, anchor_re, after=True):
    p = ROOT / name
    if not p.exists():
        return False
    s = fa_only.restore(p.read_text(encoding="utf-8"))
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    m = re.search(anchor_re, s, re.S)
    if not m:
        print(f"no anchor in {name}")
        return False
    i = m.end() if after else m.start()
    blk = link_block()
    if name.endswith(".en.html"):   # English pages carry no Persian text
        blk = re.sub(r'<span class="i-fa" lang="fa">.*?</span>', "", blk, flags=re.S)
        blk = re.sub(r'<span class="i-en" lang="en">(.*?)</span>', r"\1", blk, flags=re.S)
    p.write_text(s[:i] + "\n" + blk + "\n" + s[i:], encoding="utf-8")
    return True


def check_guides():
    """The guides' agency list (data/guides/agencies.json) must be a subset of this directory."""
    p = ROOT / "data/guides/agencies.json"
    if not p.exists():
        return
    have = {x["url"].rstrip("/").replace("www.", "") for x in DATA["services"]}
    for a in json.loads(p.read_text(encoding="utf-8")):
        if a["url"].rstrip("/").replace("www.", "") not in have:
            print(f"WARNING: guides agency {a['id']} ({a['url']}) is not in data/services/services.json")


def main():
    check_guides()
    src = page()
    names = {p.name for p in ROOT.glob("*.html")} | {NAME}
    (ROOT / NAME).write_text(src, encoding="utf-8")
    (ROOT / NAME.replace(".html", ".en.html")).write_text(E.make_en(src, NAME, names), encoding="utf-8")
    done = [NAME]
    # Iran Navigator hub (one bilingual page): right after the 12 pillars
    if put_block("iran.html", r'<section class="ng-sec" id="compare">', after=False):
        done.append("iran.html")
    # starting a business (navigator.html) and its English twin: before the footer
    for nm in ("navigator.html", "navigator.en.html"):
        if put_block(nm, r"</main>", after=False):
            done.append(nm)
    print(f"{len(DATA['services'])} systems; wrote {', '.join(done)} ({'live' if F.LIVE else 'draft, noindex'})")


if __name__ == "__main__":
    main()
