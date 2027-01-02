# -*- coding: utf-8 -*-
"""Ditoman article PDF (Persian). One layout for every report: black cover with the logo, RTL body in IRANYekan,
tables, optional extras, glossary and sources taken from the page itself, closing page.

  python3 scripts/make_pdf.py gulf-shared-economic-security [more slugs]

Reads <slug>.html (the #fa-content block, h1, subtitle, badge, hero image, ld+json date), writes pdf/<slug>.pdf.
Optional extras: scripts/pdf_extras/<slug>.html, first line  <!-- before: some opening words of a paragraph -->
puts the rest of the file right before the first <p> that starts with those words (used for charts).
share.js shows the download button only for slugs listed in pdf/index.json, which this script rewrites from the PDFs in pdf/. Needs Playwright with Chromium and pypdf.
The pictures inside are then compressed (media_slim.py: pikepdf, pymupdf, numpy); above 3 MB it warns.
"""
import base64, io, json, pathlib, re, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
import media_slim, pdf_links

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "pdf"


def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(pathlib.Path(p).read_bytes()).decode()


def jpeg_data(path, width, q=80):
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


FONTS = "".join(
    "@font-face{font-family:'IY';font-weight:%d;src:url('%s') format('woff2')}" % (w, b64(ROOT / "fonts/iranyekanx" / f, "font/woff2"))
    for w, f in [(400, "IRANYekanXFaNum-Regular.woff2"), (500, "IRANYekanXFaNum-Medium.woff2"), (700, "IRANYekanXFaNum-Bold.woff2"), (900, "IRANYekanXFaNum-Black.woff2")])

CSS = FONTS + """
@page{size:A4;margin:22mm 20mm 20mm 20mm}
*{box-sizing:border-box}
html{font-family:'IY',Tahoma,sans-serif;color:#222;font-size:10pt;line-height:1.95;font-weight:400}
body{margin:0;direction:rtl}
h2{font-size:13.5pt;font-weight:900;margin:9mm 0 3mm;line-height:1.6;border-bottom:.8px solid #8a8a85;padding-bottom:1.4mm;break-after:avoid;color:#111}
h3{font-size:11.2pt;font-weight:900;margin:6mm 0 2mm;break-after:avoid;color:#111}
.check-number{color:inherit;font-weight:900;margin-left:1.5mm}
p{margin:0 0 3.2mm;text-align:right;orphans:3;widows:3}
.lead{font-size:11pt;font-weight:500;margin:0 0 6mm;line-height:2}
strong,b{font-weight:700}
ul,ol{margin:0 0 4mm;padding-right:5mm}li{margin-bottom:1.5mm;text-align:right}
a{color:#1d3f66;text-decoration:none;border-bottom:.4px solid #aab4c0}
.tw{margin:3mm 0 5mm;break-inside:avoid;overflow:visible}
table{width:100%;border-collapse:collapse;font-size:8.6pt;line-height:1.7}
th{background:#eceae4;color:#111;font-weight:900;padding:1.8mm 2mm;text-align:right;vertical-align:bottom;border-top:.8px solid #6b6b66;border-bottom:.8px solid #6b6b66}
td{padding:1.6mm 2mm;border-bottom:.5px solid #d6d3cb;vertical-align:top;text-align:right}
img{max-width:100%;height:auto}
.charts{display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin:5mm 0 6mm;break-inside:avoid}
.chart{margin:0;padding:4mm;border:.6px solid #d6d3cb;background:#fff}
.chart figcaption b{display:block;font-size:9.6pt}
.chart figcaption span{display:block;font-size:7.6pt;color:#6b665b;line-height:1.5;margin-bottom:3mm}
.row{display:grid;grid-template-columns:17mm 1fr 14mm;align-items:center;gap:2mm;font-size:8.2pt;line-height:2.1}
.bar{display:block;height:3.2mm;background:#e9e6de;position:relative}
.bar i{position:absolute;right:0;top:0;bottom:0;background:#8f9aa3;display:block}
.row.iran .bar i{background:#9a6f00}.row.iran .nm,.row.iran .val{font-weight:900}
.val{text-align:left;direction:ltr}.unit{font-size:7.4pt;color:#6b665b;margin-top:2mm}
.hero{margin:0 0 6mm}.hero img{width:100%;display:block}.hero small{display:block;font-size:7.6pt;color:#6b665b;margin-top:1.4mm}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:0 0 6mm}
.stat{border-top:.8px solid #6b6b66;padding:2mm 0 2mm;break-inside:avoid}
.stat b{display:block;font-size:12pt;font-weight:900}.stat span{display:block;font-size:8pt;color:#55524a;line-height:1.7}
dl{margin:0 0 4mm}dt{font-weight:900;margin-top:2mm}dd{margin:0 0 1mm}
.sources{padding-right:0;list-style:none;columns:2;column-gap:8mm}.sources li{font-size:8.2pt;line-height:1.6;margin-bottom:.6mm;break-inside:avoid;word-break:break-all;text-align:right;direction:rtl}
.end{break-before:page;height:240mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:5mm}
.end img{height:20mm}.end .t{font-size:13pt;font-weight:900}.end .s{font-size:9.6pt;color:#555;max-width:130mm;line-height:1.9;text-align:center}
.end .u{direction:ltr;font-weight:700;letter-spacing:.06em;font-size:9.6pt}
"""
# The cover is its own page, so it needs the brand fonts too. IRANYekanX FaNum draws every digit in Persian, so the Latin
# line and the page address (e.g. iran-top-500-companies) are set in Poppins.
COVER_CSS = FONTS + "@font-face{font-family:'PP';font-weight:500;src:url('%s') format('woff')}" % b64(ROOT / "fonts/poppins/Poppins-Medium.woff", "font/woff") + """
@page{size:A4;margin:0}html,body{margin:0;padding:0;font-family:'IY',Tahoma,sans-serif}
.cover .top span,.cover .meta span:last-child{font-family:'PP',Arial,sans-serif;font-weight:500}
.cover{height:296.5mm;width:210mm;position:relative;color:#fff;background:#0c0c0c;overflow:hidden}
.cover .img{position:absolute;inset:0;background-size:cover;background-position:62% 50%}
.cover .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,8,8,.78) 0%,rgba(8,8,8,.12) 30%,rgba(8,8,8,.12) 50%,rgba(8,8,8,.9) 100%)}
.cover .top{position:absolute;top:16mm;right:16mm;left:16mm;display:flex;justify-content:space-between;align-items:center}
.cover .top img{height:15mm}.cover .top span{font-size:9pt;letter-spacing:.04em;opacity:.85}
.cover .bot{position:absolute;right:16mm;left:16mm;bottom:18mm}
.cover .kick{display:block;color:#fff;font-weight:700;font-size:9.5pt;margin-bottom:4mm;opacity:.92}
.cover h1{font-size:23pt;line-height:1.55;font-weight:900;margin:0 0 4mm}
.cover p{font-size:11pt;line-height:1.9;margin:0;max-width:150mm;opacity:.92;font-weight:400}
.cover .meta{margin-top:9mm;font-size:9pt;opacity:.8;border-top:1px solid rgba(255,255,255,.35);padding-top:3mm;display:flex;justify-content:space-between}
"""


def build(slug, play):
    page = ROOT / f"{slug}.html"
    pg = play.new_page(viewport={"width": 1000, "height": 900})
    pg.goto("file://" + str(page)); pg.wait_for_timeout(500)
    d = pg.evaluate("""()=>{
      const q=s=>document.querySelector(s), c=q('#fa-content')||q('.lesson-content.fa');
      if(!c) return null;
      const h=q('h1[lang=fa]')||q('h1'), sub=q('p.subtitle[lang=fa]')||q('p.subtitle'), bd=q('.lesson-badge [lang=fa]');
      const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent).join(' ');
      const m=ld.match(/"datePublished"\\s*:\\s*"([^"]+)"/);
      let date=''; if(m){try{date=new Date(m[1]).toLocaleDateString('fa-IR',{day:'numeric',month:'long',year:'numeric'})}catch(e){}}
      c.querySelectorAll('script,style').forEach(e=>e.remove());
      c.querySelectorAll('a[href]').forEach(a=>{a.setAttribute('href',a.href)});
      const img=q('.hero-image img');
      return {title:h?h.innerText.trim():'',sub:sub?sub.innerText.trim():'',badge:bd?bd.innerText.trim():'',date:date,body:c.innerHTML,
              hero:img?img.currentSrc||img.src:'', alt:'', ldDate:m?m[1]:''};
    }""")
    pg.close()
    if not d:
        print("skip (no #fa-content):", slug); return None
    # the page is opened from disk: a link to another Ditoman page gets its public address, one without a page is left as words
    site = lambda m: (lambda u: f'href="{u}"' if u else "")(pdf_links.public(m[1]))
    body = re.sub(r'href="(file:[^"]+)"', site, d["body"])
    body = re.sub(r"<blockquote>(.*?)</blockquote>", r'<p class="lead">\1</p>', body, count=1, flags=re.S)
    body = re.sub(r"≈\s*([۰-۹])", r"حدود \1", body)
    body = re.sub(r'(<span class="check-number">)([0-9۰-۹]+)\.(</span>)', r"\1\2 –\3", body)
    ex = ROOT / "scripts/pdf_extras" / f"{slug}.html"
    if ex.exists():
        t = ex.read_text(encoding="utf-8"); m = re.match(r"<!-- before: (.*?) -->\n", t)
        if m:
            key = "<p>" + m.group(1)
            if key in body: body = body.replace(key, t[m.end():] + key, 1)
            else: print("extras marker not found:", m.group(1))
    cover_src = None
    for c in (ROOT / "editorial" / slug / "16x9-1600.webp", ROOT / "social" / slug / "post.webp", ROOT / "social" / slug / "site-16x9-1600.webp", ROOT / "social" / slug / "card.webp"):
        if c.exists(): cover_src = c; break
    cover = jpeg_data(cover_src, 1600) if cover_src else ""
    pc = ROOT / "editorial" / slug / "pdf-cover.jpg"   # optional portrait cover made for the PDF only
    if pc.exists(): cover = jpeg_data(pc, 1600)
    mid = jpeg_data(cover_src, 1200, 82) if cover_src else ""
    logo_dark = b64(ROOT / "brand/logo/ditoman-fa-v2-dark.png", "image/png")
    logo_light = b64(ROOT / "brand/logo/ditoman-fa-v2-light.png", "image/png")
    title = d["title"]
    try:
        focus = json.loads((ROOT / "data/editorial.json").read_text(encoding="utf-8")).get(slug, {}).get("pdf_focus", "")
    except Exception:
        focus = ""
    pos = f";background-position:{focus}" if focus else ""
    cover_html = (f'<section class="cover"><div class="img" style="background-image:url({cover}){pos}"></div><div class="shade"></div>'
                  f'<div class="top"><img src="{logo_dark}" alt="دیتومان"><span>DITOMAN · LEARN · CONNECT · EVOLVE</span></div>'
                  f'<div class="bot"><span class="kick">{d["badge"] or "گزارش دیتومان"}</span><h1>{title}</h1><p>{d["sub"]}</p>'
                  f'<div class="meta"><span>{d["date"]}</span><span>ditoman.com/{slug}.html</span></div></div></section>')
    try:   # a real or archive photo keeps its own caption and credit; only a drawn cover is called a concept image
        ph = json.loads((ROOT / "data/photos.json").read_text(encoding="utf-8")).get(slug)
    except Exception:
        ph = None
    hero_cap = (f'{ph["caption"]["fa"]} عکس: {ph.get("author", "")}؛ {ph.get("licence", "")}.' if ph and ph.get("caption", {}).get("fa")
                and (ROOT / "editorial" / slug / "16x9-1600.webp") == cover_src else "تصویرسازی مفهومی دیتومان؛ عکس مستند نیست.")
    hero = (f'<div class="hero"><img src="{mid}"><small>{hero_cap}</small></div>' if mid else "")
    first = body.find("</p>") + 4 if '<p class="lead">' in body else 0
    if first and hero:
        i = body.index('<p class="lead">'); j = body.index("</p>", i) + 4
        body = body[:j] + hero + body[j:]
    end = (f'<section class="end"><img src="{logo_light}"><div class="t">{title}</div>'
           f'<div class="s">دیتومان تلاش می‌کند زمینهٔ شناخت، پرسشگری و تصمیم‌گیری آگاهانه‌تر را فراهم کند. نسخهٔ برخط و به‌روز این گزارش در سایت موجود است.</div>'
           f'<div class="u">ditoman.com/{slug}.html</div><div class="s">یادگیری · ارتباط · تکامل</div></section>')
    wrap = lambda css, inner: f'<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><title>{title} | دیتومان</title><base href="file://{ROOT}/"><style>{css}</style></head><body>{inner}</body></html>'
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "c.html").write_text(wrap(COVER_CSS, cover_html), encoding="utf-8")
    (tmp / "b.html").write_text(wrap(CSS, f"<main>{body}</main>{end}"), encoding="utf-8")
    p = play.new_page()
    p.goto("file://" + str(tmp / "c.html")); p.wait_for_timeout(500)
    p.pdf(path=str(tmp / "c.pdf"), width="210mm", height="297mm", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    p.goto("file://" + str(tmp / "b.html")); p.wait_for_timeout(700)
    foot = '<style>@font-face{font-family:IY;font-weight:500;src:url(' + b64(ROOT / "fonts/iranyekanx/IRANYekanXFaNum-Medium.woff2", "font/woff2") + ') format("woff2")}</style><div style="width:100%;font-size:8px;font-family:IY,Tahoma;color:#777;padding:0 20mm;display:flex;justify-content:space-between;direction:ltr"><span>ditoman.com</span><span class="pageNumber"></span></div>'
    p.pdf(path=str(tmp / "b.pdf"), format="A4", print_background=True, display_header_footer=True, header_template="<span></span>", footer_template=foot,
          margin={"top": "22mm", "bottom": "20mm", "left": "20mm", "right": "20mm"})
    p.close()
    w = PdfWriter()
    for f in ("c.pdf", "b.pdf"):
        for x in PdfReader(str(tmp / f)).pages: w.add_page(x)
    w.add_metadata({"/Title": f"{title} | دیتومان", "/Author": "Ditoman", "/Subject": d["badge"], "/Keywords": "ditoman"})
    OUT.mkdir(exist_ok=True)
    dest = OUT / f"{slug}.pdf"; w.write(str(dest))
    print(f"{slug}: {len(w.pages)} pages, {dest.stat().st_size // 1024} KB")
    media_slim.slim_new_pdf(dest)
    return dest


def write_index():
    """pdf/index.json: the slugs that have a PDF; share.js reads it instead of probing each file."""
    OUT.mkdir(exist_ok=True)
    slugs = sorted(p.stem for p in OUT.glob("*.pdf"))
    (OUT / "index.json").write_text(json.dumps(slugs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for s in sys.argv[1:]: build(s, b)
        b.close()
    write_index()
