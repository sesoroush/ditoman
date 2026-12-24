#!/usr/bin/env python3
"""Rebuild the book library on books.html from data/books/catalog.json and data/books/state.json.

Persian and English each get: the table of published summaries and the categorised grid of all
books in the catalog (a card links to its summary once the page exists). Run from the repo root.
"""
import html, re, sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
sys.path.append(__file__.rsplit("/", 1)[0] + "/..")
import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)
from common import ROOT, STATE, catalog, fa_num, load, recent_html  # noqa: E402

# summaries published before the 100-book list (not part of it)
LEGACY = [
    ("book-stop-letting-everything-affect-you", "نگذار هر چیزی روی تو اثر بگذارد", "Stop Letting Everything Affect You", "دنیل چیدیاک، ۲۰۲۵", "Daniel Chidiac, 2025",
     "بیش‌فکری، مرزبندی، خودتخریبی و ربطش به تصمیم‌های مالی", "Overthinking, boundaries, self-sabotage and what it means for money decisions"),
    ("book-absent-superpower", "ابرقدرت غایب", "The Absent Superpower", "پیتر زایهان، ۲۰۱۶", "Peter Zeihan, 2016",
     "انقلاب شیل، جهانی بدون پلیس آمریکا، چین، روسیه و خلیج فارس", "Shale, a world without America as policeman, China, Russia, the Gulf"),
]
CSS = """<style>
.bks{margin:8px 0 26px}.bks h3{display:flex;align-items:center;gap:10px;margin:26px 0 14px}.bks h3 i{width:12px;height:12px;border-radius:50%;display:inline-block}
.bgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(136px,1fr));gap:14px}
.bc{position:relative;min-height:230px;border-radius:6px 12px 12px 6px;padding:14px 12px 12px 18px;background:radial-gradient(ellipse 90% 60% at 70% 20%,rgba(255,255,255,.08),transparent 70%),linear-gradient(160deg,#13283f,#0a1a2b);box-shadow:0 10px 24px rgba(0,0,0,.45),inset 7px 0 0 var(--c);display:flex;flex-direction:column;overflow:hidden;text-decoration:none}
a.bc{transition:transform .15s ease,box-shadow .15s ease}a.bc:hover{transform:translateY(-4px);box-shadow:0 16px 30px rgba(0,0,0,.55),inset 7px 0 0 var(--c)}
.bc .k{font-size:11px;font-weight:700;color:var(--c);letter-spacing:.04em}
.bc .tf{margin-top:8px;font-weight:900;font-size:17px;line-height:1.4;background:linear-gradient(180deg,#FFE7A3,#E9B94A);-webkit-background-clip:text;color:transparent}
.bc .te{margin-top:6px;font-size:11.5px;line-height:1.35;color:#d8dde2;direction:ltr;text-align:left}
.bc .a{margin-top:auto;font-size:12px;font-weight:700;color:#F2F0E9}.bc .ae{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:10.5px;color:#9fb0bd;direction:ltr;text-align:left}
.bc .dm{margin-top:8px;padding-top:6px;border-top:1px solid rgba(255,255,255,.1);font-size:9px;letter-spacing:.25em;color:#57D9C7;direction:ltr;text-align:left;font-family:Inter,sans-serif}
.bc .rd{align-self:flex-start;margin-top:8px;padding:2px 9px;border-radius:20px;background:#57D9C7;color:#0a1a2b;font-size:10.5px;font-weight:800}
.bc .sn{align-self:flex-start;margin-top:8px;padding:2px 9px;border-radius:20px;border:1px solid rgba(255,255,255,.22);color:#9fb0bd;font-size:10.5px;font-weight:600}
div.bc{opacity:.82}
.bks[dir=ltr] .bc .tf{font-size:15px;line-height:1.3}
.lesson-content a.bc,.lesson-content a.bc:hover{text-decoration:none;border-bottom:0}
.bdesc{font-size:12.5px;line-height:1.6;color:#b9c6c9;margin-top:6px}
.bwrap{display:flex;flex-direction:column}
</style>"""
e = lambda t: html.escape(str(t), quote=False)


def card(b, c, ready, en):
    tag, close = (f'<a class="bc" href="{b["slug"]}.html" style="--c:{c["color"]}">', "</a>") if ready else (f'<div class="bc" style="--c:{c["color"]}">', "</div>")
    # one id per card: the Persian card has the plain slug (books.html#book-x), its English copy on the same page -en.
    # In books.en.html build_en_pages.card_ids() turns them round, so the same address works in both languages.
    if en:
        rd = '<span class="rd">Summary ready</span>' if ready else '<span class="sn">Summary soon</span>'
        return (f'<div class="bwrap" id="{b["slug"]}-en">{tag}<span class="k">{e(c["en"])} · {b["year"]}</span><span class="tf">{e(b["en"])}</span>{rd}'
                f'<span class="a">{e(b["authors_en"])}</span><span class="dm">DITOMAN</span>{close}<div class="bdesc">{e(b["note_en"])}</div></div>')
    rd = '<span class="rd">خلاصه آماده است</span>' if ready else '<span class="sn">خلاصه به‌زودی</span>'
    return (f'<div class="bwrap" id="{b["slug"]}">{tag}<span class="k">{e(c["fa"])} · {fa_num(b["year"])}</span><span class="tf">{e(b["fa"])}</span>'
            f'<span class="te">{e(b["en"])}</span>{rd}<span class="a">{e(b["authors_fa"])}</span><span class="ae">{e(b["authors_en"])}</span>'
            f'<span class="dm">DITOMAN</span>{close}<div class="bdesc">{e(b["note_fa"])}</div></div>')


def grid(cat, ready, en):
    out = f'<div class="bks" dir="{"ltr" if en else "rtl"}">'
    for c in cat["categories"]:
        books = [b for b in cat["books"] if b["cat"] == c["key"]]
        small = "" if en else f' <small style="color:#9fb0bd;font-weight:500">{e(c["en"])}</small>'
        out += f'<h3><i style="background:{c["color"]}"></i>{e(c["en"] if en else c["fa"])}{small}</h3><div class="bgrid">' + "".join(card(b, c, b["slug"] in ready, en) for b in books) + "</div>"
    return out + "</div>"


def table(cat, state, en):
    rows = sorted((b for b in cat["books"] if state.get(b["slug"], {}).get("prepared")), key=lambda b: state[b["slug"]]["prepared"], reverse=True)
    link = lambda slug, text: f'<a href="https://ditoman.com/{slug}.html" target="_blank" rel="noopener" style="color:#57D9C7">{e(text)}</a>'
    if en:
        t = "<div class=\"tw\"><table><tr><th>Book</th><th>Author</th><th>Subject</th></tr>"
        t += "".join(f'<tr><td>{link(b["slug"], b["en"])}</td><td>{e(b["authors_en"])}, {b["year"]}</td><td>{e(b["note_en"])}</td></tr>' for b in rows)
        t += "".join(f"<tr><td>{link(s, te)}</td><td>{e(ae)}</td><td>{e(de)}</td></tr>" for s, tf, te, af, ae, df, de in LEGACY)
    else:
        t = "<div class=\"tw\"><table><tr><th>کتاب</th><th>نویسنده</th><th>موضوع</th></tr>"
        t += "".join(f'<tr><td>{link(b["slug"], b["fa"] + "؛ " + b["en"])}</td><td>{e(b["authors_fa"])}، {fa_num(b["year"])}</td><td>{e(b["note_fa"])}</td></tr>' for b in rows)
        t += "".join(f"<tr><td>{link(s, tf + '؛ ' + te)}</td><td>{e(af)}</td><td>{e(df)}</td></tr>" for s, tf, te, af, ae, df, de in LEGACY)
    return t + "</table></div>"


def block(name, body):
    return f"<!-- {name}:start -->\n{body}\n<!-- {name}:end -->"


def put(s, name, body, first_time):
    a, z = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if a in s:
        return s[:s.index(a)] + block(name, body) + s[s.index(z) + len(z):]
    start, end = first_time(s)
    return s[:start] + block(name, body) + s[end:]


def relink(ready):
    """Pages that point at a library card (books.html#<slug>) go straight to the summary once it exists."""
    changed = []
    for p in sorted(ROOT.glob("*.html")):
        if re.search(r"\.[a-z]{2}\.html$", p.name) or p.name == "books.html":   # language twins are rebuilt by the workflows
            continue
        s = fa_only.restore(p.read_text(encoding="utf-8"))
        if "books.html#book-" not in s:
            continue
        t = re.sub(r'href="books\.html#(book-[a-z0-9-]+)"', lambda m: f'href="{m.group(1)}.html"' if m.group(1) in ready else m.group(0), s)
        if t != s:
            p.write_text(fa_only.media_site.served(t, p.name), encoding="utf-8")
            changed.append(p.name)
    if changed:
        print("relinked to summaries:", ", ".join(changed))


def refresh():
    cat, state = catalog(), load(STATE, {})
    ready = {slug for slug, v in state.items() if v.get("prepared") and (ROOT / f"{slug}.html").exists()}
    relink(ready)
    n, k = len(cat["books"]), len(cat["categories"])
    p = ROOT / "books.html"
    s = fa_only.restore(p.read_text(encoding="utf-8"))
    en_at = lambda t: t.index('<div class="lesson-content en"')
    more = more_en = ""   # the heading and the intro carry the live count, so the text stays right as books are added
    fa_lib = (f'<h3><span class="check-number">2.</span> کتابخانه‌ی دیتومان؛ {fa_num(n)} کتاب در {fa_num(k)} حوزه</h3>\n'
              f"<p>{fa_num(n)} کتاب برای شناخت اقتصاد، پول، فناوری و آینده‌ی جهان، در {fa_num(k)} حوزه: از رمزارز و فین‌تک تا اقتصاد، سرمایه‌گذاری، توسعه، اقتصاد سیاسی، هوش مصنوعی، اقتصاد رفتاری، تجارت و آینده‌ی جهان.{more} "
              "هر روز خلاصه‌ی یک کتاب در کانال دیتومان منتشر می‌شود؛ کارت‌هایی که برچسب «خلاصه آماده است» دارند به صفحه‌ی خلاصه‌ی کامل می‌روند؛ خلاصه‌ی بقیه به‌نوبت آماده می‌شود و برچسب «خلاصه به‌زودی» دارند.</p>\n"
              f"{CSS}\n{grid(cat, ready, False)}\n"
              "<blockquote>کارت‌ها طراحی دیتومان‌اند، نه جلد اصلی کتاب‌ها. عنوان فارسی، ترجمه‌ی دیتومان از عنوان اصلی است و ممکن است با نام ترجمه‌های منتشرشده در ایران فرق داشته باشد. این فهرست انتخاب تحریریه است، نه رتبه‌بندی فروش.</blockquote>")
    en_lib = (f'<h3><span class="check-number">2.</span> The Ditoman library: {n} books in {k} fields</h3>\n'
              f"<p>{n} books to understand the economy, money, technology and the future, in {k} fields: from crypto and fintech to economics, investing, development, political economy, AI, behavioural economics, trade and the future of the world economy.{more_en} "
              "One book summary goes out on the Ditoman channel every day; cards marked “Summary ready” open the full summary; the rest are marked “Summary soon” and are being prepared in turn.</p>\n"
              f"{grid(cat, ready, True)}\n"
              "<blockquote>The cards are Ditoman designs, not the books' jackets. The list is an editorial selection, not a sales ranking.</blockquote>")

    def fa_first(t):
        start = t.index('<h3><span class="check-number">2.</span>')
        note = t.index("</blockquote>", t.index("کارت‌ها طراحی دیتومان‌اند", start)) + len("</blockquote>")
        return start, note

    def en_first(t):
        start = t.index('<h3><span class="check-number">2.</span>', en_at(t))
        return start, t.index("</p>", start) + len("</p>")

    def table_first(lang_en):
        def f(t):
            head = "<div class=\"tw\"><table><tr><th>Book</th>" if lang_en else "<div class=\"tw\"><table><tr><th>کتاب</th>"
            start = t.index(head)
            return start, t.index("</table></div>", start) + len("</table></div>")
        return f

    s = put(s, "books-lib-fa", fa_lib, fa_first)
    s = put(s, "books-lib-en", en_lib, en_first)
    s = put(s, "books-table-fa", table(cat, state, False), table_first(False))
    s = put(s, "books-table-en", table(cat, state, True), table_first(True))
    s = re.sub(r'<div class="stat"><b lang="fa">[^<]*</b><b lang="en">[^<]*</b><span lang="fa">کتاب در کتابخانه</span>',
               f'<div class="stat"><b lang="fa">{fa_num(n)}</b><b lang="en">{n}</b><span lang="fa">کتاب در کتابخانه</span>', s, count=1)
    # the twelve newest summaries as plain links at the top of the page (common.recent_html), right under the hero
    top = '<section class="section"><div class="container">\n<div class="language-toggle">'
    if "<!-- books-new:start -->" not in s:
        s = s.replace(top, "\n" + top, 1)   # first run: the block gets a line of its own

    def books_top(t):
        i = t.index(top) - 1
        return i, i
    s = put(s, "books-new", f'<section class="bk-new-sec"><div class="container">{recent_html(12, tag="h2")}</div></section>', books_top)
    p.write_text(fa_only.media_site.served(s, p.name), encoding="utf-8")   # moved pictures: media_site.py
    learn_new()
    print(f"library: {n} books, {k} fields, {len(ready)} summaries ready")


def learn_new():
    """The same list at the top of learn.html, after the hero (learn.en.html is made from it by build_en_pages.py)."""
    p = ROOT / "learn.html"
    if not p.exists():
        return
    s = fa_only.restore(p.read_text(encoding="utf-8"))

    def first(t):
        i = t.index("</section>", t.index('<section class="page-hero">')) + len("</section>")
        return i, i
    body = f'<section class="bk-new-sec" style="padding:0 0 26px"><div class="wrap">{recent_html(12, tag="h2")}</div></section>'
    if "<!-- books-new:start -->" not in s:
        i = first(s)[0]
        s = s[:i] + "\n\n" + s[i:]   # first run: the block gets a line of its own
        first = lambda t: (t.index("</section>", t.index('<section class="page-hero">')) + len("</section>") + 1,) * 2
    t = put(s, "books-new", body, first)
    if t != s:
        p.write_text(fa_only.media_site.served(t, p.name), encoding="utf-8")


if __name__ == "__main__":
    refresh()
