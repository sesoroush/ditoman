"""Iran Navigator photo sections: opening photos, nature, ancient Iran, faith and poetry, carpets (25 Dec 2026).

Texts, photo names and credits: data/iran/visual.json. Photos: img/iran-visual/<name>.webp (4:3, 960 px);
opening photos hero-<name>.webp (2:1, 1920 px) and hero-<name>-m.webp (phones). Style and behaviour: iran-visual.css, iran-visual.js.
The other eight languages come from data/i18n/src/*-20261225-iran-visual.json.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
V = json.loads((ROOT / "data" / "iran" / "visual.json").read_text(encoding="utf-8"))
IMG = "img/iran-visual/"
HEAD = '<link rel="stylesheet" href="iran-visual.css?v=20261225c" />'
EMPTY = "data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="   # one clear pixel until the script brings the photo
SCRIPT = '<script src="iran-visual.js?v=20261225" defer></script>'


def _g():
    import iran_gateway
    return iran_gateway


def _credit(n):
    G, p = _g(), V["photos"][n]
    lic = "<span>" + G.t({"fa": "مالکیت عمومی", "en": "Public domain"}) + "</span>" if p["licence"] == "Public domain" else f'<bdi translate="no">{G.keep(G.e(p["licence"]))}</bdi>'
    return (f'<a class="iv-cr" href="{G.e(p["source"])}" target="_blank" rel="noopener"><span>{G.t(G.UI["photo"])}</span>'
            f'<span class="iv-au"><bdi translate="no">{G.keep(G.e(p["author"]))}</bdi></span>{lic}</a>')   # ": " and ", " come from the style sheet: lang.js hides loose text beside a language pair


def _alt(o):
    G = _g()
    return f'alt="{G.e(o["fa"])}" data-en-alt="{G.e(o["en"])}"'


def _sr(fa, en):
    return f'<span class="iv-sr">{_g().t({"fa": fa, "en": en})}</span>'


def _caption(x):
    G = _g()
    return f'<figcaption><b>{G.t(x["t"])}</b>{G.t(x["s"])}{_credit(x["img"])}</figcaption>'


def _card(x):
    return f'<figure class="iv-c"><img src="{IMG}{x["img"]}.webp" width="960" height="720" loading="lazy" {_alt(x["t"])} />{_caption(x)}</figure>'


def hero():
    """The first photo loads with the page; the script fetches the next one shortly before it is shown."""
    G, slides = _g(), []
    for i, x in enumerate(V["hero"]):
        d, first = ("", 'fetchpriority="high"') if i == 0 else ("data-", 'loading="lazy"')
        slides.append(f'<figure class="iv-hs{"" if i else " on"}"><picture><source media="(max-width:700px)" {d}srcset="{IMG}hero-{x["img"]}-m.webp" />'
                      f'<img {f"src={chr(34)}{EMPTY}{chr(34)} " if i else ""}{d}src="{IMG}hero-{x["img"]}.webp" width="1920" height="960" {first} {_alt(x["t"])} /></picture>{_caption(x)}</figure>')
    dots = "".join(f'<button type="button"{"" if i else " class=" + chr(34) + "on" + chr(34)}>{_sr("نمایش عکس", "Show photo")}</button>' for i in range(len(slides)))
    return (f'<section class="iv-hero">{"".join(slides)}<div class="iv-ht"><span class="iv-k" translate="no">{G.keep("IRAN NAVIGATOR")}</span>'
            f'<h1>{G.t(G.NAV["title"])}</h1><p>{G.t(V["tagline"])}</p></div>'
            f'<div class="iv-dots">{dots}<button type="button" class="iv-stop">{_sr("توقف یا پخش عکس‌ها", "Pause or play the photos")}</button></div></section>'
            '<div class="iv-border" role="presentation"></div>')


def rail(key):
    G, s = _g(), next(x for x in V["sets"] if x["id"] == key)
    return (f'<section class="iv-r iv-{key}"><div class="iv-rh"><div><h2>{G.t(s["t"])}</h2><p>{G.t(s["s"])}</p></div><div class="iv-ar">'
            f'<button type="button" data-d="-1">{_sr("قبلی", "Previous")}</button><button type="button" data-d="1">{_sr("بعدی", "Next")}</button></div></div>'
            f'<div class="iv-t" tabindex="0">{"".join(_card(x) for x in s["items"])}</div></section>')


def carpet():
    G, c = _g(), V["carpet"]
    return (f'<section class="iv-carpet"><div class="iv-cb"><h2>{G.t(c["t"])}</h2><p>{G.t(c["s"])}</p>{_credit("ardabil")}</div>'
            f'<div class="iv-c3">{"".join(_card(x) for x in c["items"])}</div></section>')
