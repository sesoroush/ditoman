"""python3 scripts/test_tg_utm.py : checks of the Telegram link labels (scripts/tg_utm.py)."""
import tg_utm as U
C = "movers-2026-12-22"
T = "utm_source=telegram&utm_medium=social&utm_campaign=" + C
CASES = [
    ("👈 https://ditoman.com/book-x.html", f"👈 https://ditoman.com/book-x.html?lang=fa&{T}"),
    ("https://ditoman.com/prices\n", f"https://ditoman.com/prices?lang=fa&{T}\n"),
    ("[a](https://ditoman.com/housing.html#market)", f"[a](https://ditoman.com/housing.html?lang=fa&{T}#market)"),
    ("[a](https://ditoman.com/x.html?utm_source=telegram&utm_medium=social&utm_campaign=channel)", f"[a](https://ditoman.com/x.html?lang=fa&{T})"),
    ("[p](https://ditoman.com/pdf/x.pdf)", f"[p](https://ditoman.com/pdf/x.pdf?{T})"),
    ("https://ditoman.com/x.en.html.", f"https://ditoman.com/x.en.html?{T}."),
    ("ditoman.com", f"[ditoman.com](https://ditoman.com/?{T})"),
    ("**https://ditoman.com/x.html**", f"**https://ditoman.com/x.html?lang=fa&{T}**"),
    ("@Ditoman_tm info@ditoman.com https://notditoman.com/x https://ditoman.com.example/x [s](https://example.org/?u=ditoman.com)",) * 2,
]
for src, want in CASES:
    got = U.apply(src, C)
    assert got == want, (src, got, want)
    assert U.apply(got, C) == got, ("twice", got)
for post, text, want in [("telegram/2026-12-22-09-movers-pm.md", "", "movers"), ("telegram/2026-12-22-11-book-the-war-below.md", "", "book"),
                         ("telegram/who-pays-the-tariff.md", "https://ditoman.com/who-pays-the-tariff.html", "tarif"),
                         ("telegram/2026-12-22-04-iran-yeast-industry-export-markets.md", "https://ditoman.com/iran-yeast-industry-export-markets.html", "lights-on"),
                         ("telegram/2026-12-22-10-berlin-housing-rents-150000.md", "https://ditoman.com/berlin-housing-rents-150000.html", "report")]:
    assert U.series(post, text) == want, (post, U.series(post, text))
assert U.original_date("telegram/2026-12-22-09-movers-pm.md") == "2026-12-22"
print("ok")
