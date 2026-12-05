"""Iran Services Directory (سامانه‌های ایران) — preview builder.

    python3 scripts/build_services.py          # writes preview/services/iran-services(.en).html

Data: data/services/services.json (one record per official system; status, last check, source
and address history per record). The page shell (header, menu, footer, fonts) is taken from the
built guides preview so the look matches the live site exactly; only <main> and the head text
are replaced. Preview pages are noindex. Nothing here touches the live site.
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data/services/services.json").read_text(encoding="utf-8"))
OUT = ROOT / "preview/services"

TXT = {
    "fa": {
        "title": "سامانه‌های ایران | دیتومان",
        "desc": "راهنمای یک‌جای سامانه‌های رسمی و خدمات الکترونیکی ایران: مالیات، بیمه، ثبت، تجارت، بانک و بورس، مجوزها، قوانین و خدمات عمومی.",
        "crumb": '<a href="../../iran.html">ایران نویگیتر</a> › سامانه‌ها و خدمات الکترونیکی',
        "kick": "ایران نویگیتر",
        "h1": "سامانه‌های ایران",
        "lead": "نشانی رسمی، کاربرد و نهاد متولی سامانه‌هایی که کار روزمره‌ی کسب‌وکار، حسابداری و شهروندی به آن‌ها گره خورده است؛ یک‌جا و قابل جست‌وجو.",
        "draft": "پیش‌نمایش فاز اول — منتشر نشده. همه‌ی نشانی‌ها هنوز «در انتظار بررسی»اند تا از داخل ایران یا از سایت نهاد متولی تأیید شوند.",
        "search": "جست‌وجوی سامانه، کاربرد یا نهاد", "ph": "مثلاً: اظهارنامه، کارت بازرگانی، سجام",
        "all": "همه", "aud": "برای", "count": "سامانه", "open": "ورود به سامانه",
        "st": {"verified": "تأییدشده", "unverified": "در انتظار بررسی", "moved": "نشانی تغییر کرده", "down": "خارج از دسترس"},
        "org": "نهاد متولی", "was": "نشانی قبلی",
        "none": "نتیجه‌ای پیدا نشد.",
        "note": "<b>دیتومان هیچ رمز، کد ملی یا اطلاعات ورودی از شما نمی‌گیرد.</b> همه‌ی پیوندها مستقیم به سایت رسمی همان نهاد می‌روند. پیش از وارد کردن اطلاعات، نشانی نوار مرورگر را با نشانی این صفحه مقایسه کنید. بعضی سامانه‌ها فقط از داخل ایران باز می‌شوند.",
        "report": "گزارش پیوند خراب یا نشانی تازه", "dir": "rtl",
    },
    "en": {
        "title": "Iran Services Directory | Ditoman",
        "desc": "One place for Iran's official online systems: tax, insurance, registration, trade, banking and capital market, licences, laws and public services.",
        "crumb": '<a href="../../iran.en.html">Iran Navigator</a> › Online services',
        "kick": "Iran Navigator",
        "h1": "Iran Services Directory",
        "lead": "Official address, purpose and operating body of the systems that everyday business, accounting and citizen tasks in Iran depend on — searchable in one place.",
        "draft": "Phase 1 preview — not published. Every address is still “awaiting check” until confirmed from inside Iran or on the operating body's own site.",
        "search": "Search a system, task or body", "ph": "e.g. tax return, trade card, Sejam",
        "all": "All", "aud": "For", "count": "systems", "open": "Open system",
        "st": {"verified": "Verified", "unverified": "Awaiting check", "moved": "Address changed", "down": "Unavailable"},
        "org": "Operated by", "was": "Former address",
        "none": "No results.",
        "note": "<b>Ditoman never asks for passwords, national ID numbers or login details.</b> Every link goes straight to the operating body's official site. Compare the address bar with the address listed here before entering anything. Some systems open only from inside Iran.",
        "report": "Report a broken link or new address", "dir": "ltr",
    },
}

CSS = """
.gd { max-width: 1080px; margin: 0 auto; }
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
      var ok=(cat==='all'||el.dataset.cat===cat)&&(aud==='all'||(' '+el.dataset.aud+' ').indexOf(' '+aud+' ')>-1)&&(!t||norm(el.dataset.s).indexOf(t)>-1);
      el.hidden=!ok; if(ok)n++;
    });
    document.querySelectorAll('.sv-sec').forEach(function(s){s.hidden=!s.querySelector('.sv-it:not([hidden])');});
    document.getElementById('svn').textContent=n;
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
  q.addEventListener('input',run); run();
})();
"""


def num(n, lang):
    return str(n).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")) if lang == "fa" else str(n)


def esc(s):
    return html.escape(s or "", quote=True)


def build(lang):
    T = TXT[lang]
    o = "fa" if lang == "fa" else "en"
    cats = DATA["categories"]
    svc = DATA["services"]
    chips_c = f'<button type="button" class="sv-chip ca" data-v="all" aria-pressed="true">{T["all"]}</button>' + "".join(
        f'<button type="button" class="sv-chip ca" data-v="{c["id"]}" aria-pressed="false">{esc(c[o])}</button>' for c in cats)
    chips_a = f'<button type="button" class="sv-chip au" data-v="all" aria-pressed="true">{T["aud"]}: {T["all"]}</button>' + "".join(
        f'<button type="button" class="sv-chip au" data-v="{k}" aria-pressed="false">{esc(v[o])}</button>' for k, v in DATA["audiences"].items())
    secs = []
    for c in cats:
        items = [s for s in svc if s["cat"] == c["id"]]
        if not items:
            continue
        rows = []
        for s in items:
            dom = re.sub(r"^https?://", "", s["url"]).rstrip("/")
            search = " ".join([s[o], s["use"][o], s["org"][o], dom] + ([s["en"]] if o == "fa" else []))
            was = "".join(f'<span class="sv-was">{T["was"]}: {esc(re.sub(r"^https?://", "", h["from"]).rstrip("/"))}</span>' for h in s["history"])
            rows.append(
                f'<div class="sv-it" data-cat="{c["id"]}" data-aud="{" ".join(s["audience"])}" data-s="{esc(search)}">'
                f'<b>{esc(s[o])}</b><p>{esc(s["use"][o])}</p>'
                f'<div class="sv-meta"><span>{T["org"]}: {esc(s["org"][o])}</span>'
                f'<em class="sv-st {s["status"]}">{T["st"][s["status"]]}</em>{was}'
                f'<a class="sv-go" href="{esc(s["url"])}" target="_blank" rel="noopener noreferrer nofollow" aria-label="{T["open"]}: {esc(s[o])}">{esc(dom)} ↗</a></div></div>')
        secs.append(f'<section class="sv-sec" id="{c["id"]}"><h2>{esc(c[o])} <small>{num(len(items), lang)}</small></h2><div class="sv-grid">{"".join(rows)}</div></section>')
    contact = "../../contact.html" if lang == "fa" else "../../contact.en.html"
    main = (f'<main class="fp"><style>{CSS}</style><div class="gd">'
            f'<div class="gd-draft">{T["draft"]}</div>'
            f'<div class="gd-hero"><div class="gd-crumb">{T["crumb"]}</div><span class="gd-kick">{T["kick"]}</span>'
            f'<h1>{T["h1"]}</h1><p>{T["lead"]}</p></div>'
            f'<div class="sv-tools"><label for="svq">{T["search"]}</label><input id="svq" type="search" placeholder="{T["ph"]}" autocomplete="off">'
            f'<div class="sv-chips" role="group">{chips_c}</div><div class="sv-chips" role="group">{chips_a}</div>'
            f'<div class="sv-count"><span id="svn">{len(svc)}</span> {T["count"]}</div></div>'
            f'{"".join(secs)}<p class="sv-none" id="svnone" hidden>{T["none"]}</p>'
            f'<div class="gd-note">{T["note"]}<br><a class="sv-report" href="{contact}">{T["report"]}</a></div>'
            f'</div><script>{JS}</script></main>')
    shell = (ROOT / ("preview/guides/guides.html" if lang == "fa" else "preview/guides/guides.en.html")).read_text(encoding="utf-8")
    page = re.sub(r"<main class=\"fp\">.*?</main>", lambda m: main, shell, count=1, flags=re.S)
    page = re.sub(r"<title>.*?</title>", f"<title>{esc(T['title'])}</title>", page, count=1, flags=re.S)
    page = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{esc(T["desc"])}"', page, count=1)
    page = re.sub(r'<link rel="canonical"[^>]*>\s*', "", page)
    page = re.sub(r'<link rel="alternate" hreflang[^>]*>\s*', "", page)
    page = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", page, flags=re.S)
    # the borrowed shell has a few root-relative assets written without ../../ ; point them at the site root
    page = re.sub(r'(\s(?:href|src)=")(?!https?:|\.\./|#|mailto:|data:|/)([^"]+)"', lambda m: m.group(1) + "../../" + m.group(2) + '"', page)
    page = re.sub(r"url\(([\x27\"]?)fonts/", r"url(\1../../fonts/", page)
    page = page.replace('<a href="../../learn.html" class="active">', '<a href="../../learn.html">', 1)
    page = page.replace('<a href="../../learn.en.html" class="active">', '<a href="../../learn.en.html">', 1)
    nav = "../../iran.html" if lang == "fa" else "../../iran.en.html"
    page = page.replace(f'<a href="{nav}">', f'<a href="{nav}" class="active">', 1)
    assert 'name="robots" content="noindex' in page
    OUT.mkdir(parents=True, exist_ok=True)
    name = "iran-services.html" if lang == "fa" else "iran-services.en.html"
    (OUT / name).write_text(page, encoding="utf-8")
    return OUT / name


if __name__ == "__main__":
    for lg in ("fa", "en"):
        print(build(lg))
