"""One definition of the site menu, written into every page.

Run from the repo root:  python3 scripts/build_menu.py
It rewrites the top menu (nav-links) and the tiles of the full-screen menu on every Persian base page.
The English twins and the other languages are made from these pages by the usual builders.
Labels are English in the markup; lang.js shows the Persian ones.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

MENU = [("learn.html", "Learn"), ("iran.html", "Iran Navigator"), ("companies.html", "Companies"),
        ("prices.html", "Prices"), ("calendar.html", "Calendar"), ("books.html", "Library"),
        ("tmn.html", "TMN"), ("posts.html", "Posts")]

ICON = {
    "iran": '<path d="M12 21s-6.5-5.7-6.5-11a6.5 6.5 0 0 1 13 0c0 5.3-6.5 11-6.5 11z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="12" cy="10" r="2.4" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "companies": '<path d="M4 20V6l8-3v17M12 9l8 3v8M3 20h18M7 9h2M7 13h2M15 15h2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "books": '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z M5 17a3 3 0 0 1 3-3h11 M9 8h6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "whitepaper": '<path d="M7 3h7l4 4v14H7z M14 3v4h4 M10 12h5M10 16h5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
}


def tile(href, icon, en, fa, desc):
    return (f'<a class="menu-tile" href="{href}">\n'
            f'            <span class="mt-icon"><svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg></span>\n'
            f'            <span class="mt-en">{en}</span>\n'
            f'            <span class="mt-fa" lang="fa">{fa}</span>\n'
            f'            <span class="mt-desc">{desc}</span>\n'
            f'          </a>')


# tiles this script owns; the other tiles on the page (lessons, prices, calendar...) are left as they are
OWN = [
    ("iran.html", tile("iran.html", ICON["iran"], "Iran Navigator", "ایران نویگیتر", "Iran in data, in 12 pillars")),
    ("companies.html", tile("companies.html", ICON["companies"], "Companies", "شرکت‌ها", "Records of Iranian companies, with sources")),
    ("books.html", tile("books.html", ICON["books"], "Library", "کتابخانه", "Book summaries: economics, technology, history")),
    ("WP", None),
]


def active_for(name, old):
    if name == "books.html" or name.startswith("book-"):
        return "books.html"
    if name == "companies.html" or (ROOT / "data" / "companies" / (name[:-5] + ".json")).exists():
        return "companies.html"
    if name == "navigator.html":
        return "iran.html"
    if re.match(r"lesson\d+\.html$", name):
        return "learn.html"
    if old and "whitepaper" in old:
        return None
    return old


def nav(name, block):
    m = re.search(r'<a href="([^"]+)"[^>]*class="active"|<a class="active"[^>]*href="([^"]+)"', block)
    old = (m.group(1) or m.group(2)) if m else None
    act = active_for(name, old)
    indent = re.search(r"\n([ \t]*)<a ", block)
    pad = indent.group(1) if indent else ""
    links = "\n".join(f'{pad}<a href="{h}"{" class=\"active\"" if h == act else ""}>{n}</a>' for h, n in MENU)
    return links


def panel(name, html):
    """Update the full-screen menu: rename the Iran tile, add Companies, Library and Whitepaper tiles."""
    m = re.search(r'(<div class="menu-grid">)(.*?)(\n\s*</div>\s*</div>\s*</div>)', html, re.S)
    if not m:
        return html
    grid = m.group(2)
    tiles = re.findall(r'<a class="menu-tile".*?</a>', grid, re.S)
    wp_href = "#whitepapers" if name == "index.html" else "index.html#whitepapers"
    own = dict(OWN)
    own["WP"] = tile(wp_href, ICON["whitepaper"], "Whitepaper", "وایت‌پیپر", "The plan and the token, in two languages")
    out, seen = [], set()
    for t in tiles:
        href = re.search(r'href="([^"]+)"', t).group(1)
        key = "WP" if "whitepaper" in href else href
        if key in own:
            if key not in seen:
                out.append(own[key]); seen.add(key)
            continue
        out.append(t)
        if href == "learn.html" and "iran.html" not in seen and not any('href="iran.html"' in x for x in tiles):
            out.append(own["iran.html"]); seen.add("iran.html")
    # put the new tiles right after the Iran tile, in menu order
    idx = next((i for i, t in enumerate(out) if 'href="iran.html"' in t), len(out) - 1)
    for key in ("books.html", "companies.html"):
        if key not in seen:
            out.insert(idx + 1, own[key]); seen.add(key)
    if "WP" not in seen:
        out.append(own["WP"])
    pad = re.search(r"\n([ \t]*)<a class=\"menu-tile\"", grid)
    pad = pad.group(1) if pad else "          "
    new_grid = "".join("\n" + pad + t for t in out)
    return html[:m.start(2)] + new_grid + html[m.end(2):]


def fix(path):
    s = path.read_text(encoding="utf-8")
    orig = s
    # a few very old pages still carry the menu in a div
    s = re.sub(r'<div class="nav-links">(.*?)</div>', r'<nav class="nav-links">\1</nav>', s, count=1, flags=re.S)
    m = re.search(r'(<nav class="nav-links"[^>]*>)(.*?)(\s*</nav>)', s, re.S)
    if m:
        s = s[:m.start(2)] + "\n" + nav(path.name, m.group(2)) + s[m.end(2):]
    s = panel(path.name, s)
    if s != orig:
        path.write_text(s, encoding="utf-8")
        return True
    return False


def main():
    pages = [p for p in sorted(ROOT.glob("*.html")) if not re.search(r"\.[a-z]{2}\.html$", p.name)]
    n = sum(fix(p) for p in pages)
    print(f"menu written on {n} of {len(pages)} pages")


if __name__ == "__main__":
    main()
