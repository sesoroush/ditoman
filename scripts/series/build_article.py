# -*- coding: utf-8 -*-
"""Build one Ditoman bilingual article page from a folder holding meta.json, article-fa.md and article-en.md.

Usage: python3 scripts/series/build_article.py data/series/<series>/<NN-slug>
Writes <slug>.html at the repo root (Persian page with the English text inside it). Then run the
normal build chain (build_chrome, build_nav, build_en_pages, build_seo, build_search, build_front --live,
nav_v2) to make the English twin, SEO, search and sitemap. See data/series/README.md.

Markdown rules: '# ' title line is skipped; first paragraph becomes the lead quote; '## ' / '### ' headings;
'- ' lists; '|' tables; **bold** for key words; [text](https://...) external links (collected into
"Direct sources", unless meta.json gives "sources": [[title, url], ...]); [text](page.html) or (page.html#id) internal links; a line "@@FIG <image path>|<caption>" inserts a figure. No other markdown.
"""
import re, sys, json, pathlib, html as H
ROOT = pathlib.Path(__file__).resolve().parents[2]
SC = pathlib.Path(sys.argv[1]).resolve()
M = json.loads((SC / "meta.json").read_text(encoding="utf-8"))
OLD = M.get("template", "hope-cost-of-living-history-lessons"); S = M["slug"]
GLOSS_FA = [tuple(x) for x in M["gloss_fa"]]; GLOSS_EN = [tuple(x) for x in M["gloss_en"]]
FA_MORE = [tuple(x) for x in M["more_fa"]]; EN_MORE = [tuple(x) for x in M["more_en"]]
SKIP_PREFIX = ("پرونده", "Ditoman file", "![", "دیتومان |", "Ditoman |", "یادگیری", "Learn", "[تازه‌ها]", "[Latest")

def inline(t, fa):
    t = H.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" rel="noopener">\1</a>', t)
    t = re.sub(r"\[([^\]]+)\]\(([a-z0-9-]+(?:\.en)?\.html(?:#[a-z0-9-]+)?)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return t

def conv(md, fa):
    lines = md.split("\n"); out = []; i = 0; lead_done = False
    while i < len(lines):
        L = lines[i].rstrip()
        if not L: i += 1; continue
        if L.startswith("# "): i += 1; continue
        if L.startswith(SKIP_PREFIX): i += 1; continue
        if L.startswith("@@FIG "):
            src, _, cap = L[6:].partition("|")
            out.append(f'<figure style="margin:18px 0"><img src="{src.strip()}" loading="lazy" alt="{H.escape(re.sub(r"[\[\]()*]", "", cap)[:140], quote=True)}" style="width:100%;height:auto;border-radius:8px"><figcaption style="font-size:.85rem;opacity:.8;margin-top:6px">{inline(cap, fa)}</figcaption></figure>'); i += 1; continue
        if L.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], rows[2:]
            h = "".join(f"<th>{inline(c, fa)}</th>" for c in head)
            b = "".join("<tr>" + "".join(f"<td>{inline(c, fa)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'); continue
        if L.startswith("### "):
            out.append(f"<h3>{inline(L[4:], fa)}</h3>"); i += 1; continue
        if L.startswith("## "):
            t = L[3:]; m = re.match(r"([0-9۰-۹]+)\.\s+(.*)", t)
            out.append(f'<h2 data-sh id="{"" if fa else "en-"}s{m.group(1).translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789"))}"><span class="check-number">{m.group(1)}.</span> {inline(m.group(2), fa)}</h2>' if m else f"<h2 data-sh>{inline(t, fa)}</h2>"); i += 1; continue
        if L.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "): items.append(lines[i][2:].rstrip()); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x, fa)}</li>" for x in items) + "</ul>"); continue
        if not lead_done:
            lead_done = True; out.append(f"<blockquote>{inline(L, fa)}</blockquote>"); i += 1; continue
        out.append(f"<p>{inline(L, fa)}</p>"); i += 1
    return out

def ext_sources(md, fa):
    seen = {};
    for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", md):
        u0 = u.split("#")[0].rstrip("/")
        if "ditoman.com" in u0: continue
        seen.setdefault(u0, (t, u))
    return seen

def tail(fa, md):
    gl = GLOSS_FA if fa else GLOSS_EN
    g = "<dl>" + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in gl) + "</dl>"
    more = FA_MORE if fa else EN_MORE
    m = "<ul>" + "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in more) + "</ul>"
    srcs = [tuple(x) for x in (M.get("sources_en") if (not fa and M.get("sources_en")) else M["sources"])] if M.get("sources") else list(ext_sources(md, fa).values())
    s = '<ul class="sources">' + "".join((f'<li><a href="{u}" target="_blank" rel="noopener">{H.escape(t)}</a></li>' if u else f'<li>{H.escape(t)}</li>') for t, u in srcs) + "</ul>"
    note = (f"<p>{M['note_fa']}</p>" if fa else f"<p>{M['note_en']}</p>")
    return (f"<h2 data-sh>{'واژه‌نامه کوتاه' if fa else 'Short glossary'}</h2>{g}\n<h2 data-sh>{'بیشتر بخوانید' if fa else 'Read more'}</h2>{m}\n"
            f"<h2 data-sh>{'منابع مستقیم' if fa else 'Direct sources'}</h2>{s}\n{note}\n")

fa_md = (SC / "article-fa.md").read_text(encoding="utf-8"); en_md = (SC / "article-en.md").read_text(encoding="utf-8")
FA = conv(fa_md, True); EN = conv(en_md, False)
fa_body = "\n".join(FA) + "\n" + tail(True, fa_md); en_body = "\n".join(EN) + "\n" + tail(False, en_md)

T_FA, T_EN = M['title_fa'], M['title_en']
D_FA, D_EN = M['desc_fa'], M['desc_en']
SUB_FA, SUB_EN = M['sub_fa'], M['sub_en']
sys.path.insert(0, str(ROOT / "scripts"))
import fa_only  # noqa: E402
src = fa_only.restore((ROOT / f"{OLD}.html").read_text(encoding="utf-8")); html = src   # the template with its English half
html = html.replace(".hero-image img {\nwidth: 100%;\ndisplay: block;\n}", ".hero-image img {\nwidth: 100%;\nheight: auto;\naspect-ratio: 16 / 9;\ndisplay: block;\n}", 1)
html = re.sub(r"<title>.*?</title>", f"<title>{T_FA} | دیتومان</title>", html, count=1, flags=re.S)
html = re.sub(r'<meta name="description" content=".*?" />', f'<meta name="description" content="{D_FA}" />', html, count=1, flags=re.S)
for a, b in (("<!-- seo:start -->", "<!-- seo:end -->"), ("<!-- hreflang:start -->", "<!-- hreflang:end -->"), ("<!-- tags:start -->", "<!-- tags:end -->"), ("<!-- storynav:start -->", "<!-- storynav:end -->")):
    html = re.sub(re.escape(a) + ".*?" + re.escape(b), a + b, html, count=1, flags=re.S)
def _img(lang, alt):
    return (f'<img lang="{lang}" src="editorial/{S}/16x9-800.webp" srcset="editorial/{S}/16x9-400.webp 400w, editorial/{S}/16x9-800.webp 800w, editorial/{S}/16x9-1600.webp 1600w" '
            f'sizes="(max-width: 600px) 92vw, 760px" width="1600" height="900" alt="{alt}" onerror="this.parentElement.style.display=\'none\'">')
hero = ('<div class="hero-image">' + _img("fa", M["alt_fa"])
        + _img("en", M["alt_en"])
        + (f'<p style="font-size:.82rem;opacity:.75;margin:6px 2px 0"><span lang="fa">{M["caption_fa"]}</span><span lang="en">{M["caption_en"]}</span></p>' if M.get("caption_fa") else "") + '</div>')
html = re.sub(r'<div class="hero-image">.*?</div>\n', lambda m: hero + "\n", html, count=1, flags=re.S)
html = re.sub(r'<div class="lesson-badge">.*?</div>', f'<div class="lesson-badge"><span lang="en">{M["badge_en"]}</span><span lang="fa">{M["badge_fa"]}</span></div>', html, count=1, flags=re.S)
html = re.sub(r'<h1 lang="fa".*?</h1>', f'<h1 lang="fa" dir="rtl" style="text-align:right">{T_FA}</h1>', html, count=1, flags=re.S)
html = re.sub(r'<div data-h1 lang="en">.*?</div><!--/h1-->', f'<div data-h1 lang="en">{T_EN}</div><!--/h1-->', html, count=1, flags=re.S)
html = re.sub(r'<p class="subtitle" lang="fa".*?</p>', f'<p class="subtitle" lang="fa" dir="rtl" style="text-align:right">{SUB_FA}</p>', html, count=1, flags=re.S)
html = re.sub(r'<p class="subtitle" lang="en">.*?</p>', f'<p class="subtitle" lang="en">{SUB_EN}</p>', html, count=1, flags=re.S)
stats = '<div class="stats">\n' + ''.join(f'<div class="stat"><b lang="fa">{x["fa_b"]}</b><b lang="en">{x["en_b"]}</b><span lang="fa">{x["fa"]}</span><span lang="en">{x["en"]}</span></div>\n' for x in M['stats']) + '</div>'
html = re.sub(r'<div class="stats">.*?</div>\n</div>\n</section>', lambda m: stats + "\n</div>\n</section>", html, count=1, flags=re.S)
html = re.sub(r'(<div class="lesson-content fa" id="fa-content"[^>]*>\n).*?(</div>\n<div class="lesson-content en")', lambda m: m.group(1) + fa_body + m.group(2), html, count=1, flags=re.S)
html = re.sub(r'(<div class="lesson-content en" id="en-content"[^>]*>\n).*?(</div>\n</section>)', lambda m: m.group(1) + en_body + m.group(2), html, count=1, flags=re.S)
html = html.replace(OLD, S)
(ROOT / f"{S}.html").write_text(html, encoding="utf-8")
print(S, len(html), "sections fa/en:", len(FA), len(EN), "template left:", html.count(OLD))
