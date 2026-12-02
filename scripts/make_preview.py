"""Copy finished pages into preview/<name>/ so they can be reviewed before going live.

    python3 scripts/make_preview.py iran-navigator iran.html iran.en.html iran.tr.html ...
    python3 scripts/make_preview.py menu-v2 index.html books.html --assets theme.css lang.js

Each copy gets a noindex tag, no canonical, hreflang links that stay inside the preview,
and relative links rewritten: links to other pages of the same preview stay local, every other
link and asset points two folders up to the live site. /preview/ is also disallowed in robots.txt.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BAR = ('<div style="position:sticky;top:0;z-index:9999;background:#FFAD00;color:#101F22;font:800 13px/1.6 system-ui,sans-serif;'
       'text-align:center;padding:5px 10px;direction:ltr">PREVIEW · not public</div>')


# data files the page scripts ask for with relative paths (prices, search index) come from the live site
SHIM = ('<script>(function(){var f=window.fetch;window.fetch=function(u,o){'
        'if(typeof u==="string"&&/^[a-z0-9][a-z0-9_\\-\\/]*\\.json/i.test(u))u="../../"+u;return f.call(this,u,o)}})();</script>')


def rewrite(html, names):
    def fix(url):
        if not url or url.startswith(("#", "http:", "https:", "mailto:", "tel:", "data:", "javascript:", "//", "/", "../")):
            return url
        u = url[2:] if url.startswith("./") else url
        page = u.split("#")[0].split("?")[0]
        if page in names or page == "":
            return u
        return "../../" + u

    def attr(m):
        return f'{m.group(1)}="{fix(m.group(2))}"'
    html = re.sub(r'\b(href|src|action|poster)="([^"]*)"', attr, html)

    def srcset(m):
        parts = [p.strip() for p in m.group(1).split(",")]
        out = []
        for p in parts:
            bits = p.split()
            if bits:
                bits[0] = fix(bits[0])
            out.append(" ".join(bits))
        return 'srcset="' + ", ".join(out) + '"'
    html = re.sub(r'srcset="([^"]*)"', srcset, html)
    return html


def nav_icons():
    """theme.css picks the menu icons by how a link starts (a[href^="learn"]); in the preview those links
    start with ../../, so the same rules are repeated for that form."""
    css = (ROOT / "theme.css").read_text(encoding="utf-8")
    rules = re.findall(r'^\.nav-links a\[href[\^*]="[^"]+"\][^\n]*$', css, flags=re.M)
    out = [re.sub(r'a\[href\^="', 'a[href^="../../', r) for r in rules if 'href^="' in r]
    return "<style>" + "\n".join(out) + "</style>"


def main():
    name, files = sys.argv[1], sys.argv[2:]
    assets = []
    if "--assets" in files:          # changed stylesheets and scripts: copied as they are and used from the preview folder
        i = files.index("--assets")
        files, assets = files[:i], files[i + 1:]
    icons = nav_icons()
    out = ROOT / "preview" / name
    out.mkdir(parents=True, exist_ok=True)
    names = set(files) | set(assets)
    for a in assets:
        data = (ROOT / a).read_bytes()
        if a.endswith(".css"):       # pictures a stylesheet asks for by relative path stay on the live site
            data = re.sub(r'url\((?!["\']?(?:data:|https?:|/|\.\./))(["\']?)', r"url(\1../../", data.decode("utf-8")).encode("utf-8")
        (out / a).parent.mkdir(parents=True, exist_ok=True)   # assets may sit in sub-folders (fonts/...)
        (out / a).write_bytes(data)
    for f in files:
        s = (ROOT / f).read_text(encoding="utf-8")
        s = re.sub(r'\s*<link rel="canonical"[^>]*>', "", s)
        s = re.sub(r'\s*<meta name="robots"[^>]*>', "", s)
        s = s.replace("<head>", '<head>\n  <meta name="robots" content="noindex, nofollow" />\n  ' + SHIM, 1)
        s = s.replace("</head>", icons + "\n</head>", 1)
        # hreflang: keep only alternates that exist in this preview, as local links
        def alt(m):
            page = m.group(2).rsplit("/", 1)[-1] or "index.html"
            return f'<link rel="alternate" hreflang="{m.group(1)}" href="{page}" />' if page in names else ""
        s = re.sub(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)" ?/?>', alt, s)
        s = re.sub(r'<script type="application/ld\+json">.*?</script>', "", s, flags=re.S)
        s = rewrite(s, names)
        s = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + BAR, s, count=1)
        # the price strip is loaded by search.js with a relative path; load it from the live site instead
        s = s.replace("</body>", '<script src="../../ticker.js?v=preview" defer></script>\n</body>', 1)
        (out / f).write_text(s, encoding="utf-8")
    print(f"{len(files)} preview pages in preview/{name}/")


if __name__ == "__main__":
    main()
