"""Give every page the one site-wide language switch (lang.js).

Run from the repo root:  python3 scripts/lang_unify.py
It is safe to run again; the page generators call it after they write their pages.

For each page it:
  - loads lang.js (the header EN / فارسی button, remembered across the site),
  - sets the saved language before the page paints, so there is no flash,
  - then runs build_chrome.py, which gives every page the one site header, menu and footer.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = "20261121c"
EARLY = ('<script>try{if(localStorage.getItem("ditoman-lang")==="en")'
         'document.documentElement.setAttribute("data-lang","en")}catch(e){}</script>')
TAG = f'<script src="lang.js?v={VERSION}" defer></script>'


def fix(path):
    s = path.read_text(encoding="utf-8")
    orig = s
    if "lang.js" in s:
        s = re.sub(r'lang\.js\?v=[\w.]+', f"lang.js?v={VERSION}", s)
    else:
        if 'data-lang=' not in s.split("<body", 1)[0]:
            s = s.replace("</head>", f"{EARLY}\n</head>", 1)
        s = s.replace("</body>", f"{TAG}\n</body>", 1)
    if s != orig:
        path.write_text(s, encoding="utf-8")
        return True
    return False


def main():
    changed = [p.name for p in sorted(ROOT.glob("*.html")) if fix(p)]
    print(f"{len(changed)} pages updated")
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_chrome
    build_chrome.main()


if __name__ == "__main__":
    main()
