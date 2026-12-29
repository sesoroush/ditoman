"""Patterns that need no dictionary entry: dates, reading times and step numbers, per language."""
import re

MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONRE = "|".join(MON)

def _m(s):
    return MON.index(s) + 1

R = {
    "zh": dict(date=lambda d, m: f"{_m(m)}月{d}日", read=lambda n: f"阅读{n}分钟", mins=lambda n: f"{n}分钟", step=lambda n: f"第{n}步"),
    "tr": dict(date=lambda d, m: f"{d} " + ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"][_m(m) - 1],
               read=lambda n: f"{n} dk okuma", mins=lambda n: f"{n} dk", step=lambda n: f"Adım {n}"),
    "ru": dict(date=lambda d, m: f"{d} " + ["янв.", "февр.", "мар.", "апр.", "мая", "июн.", "июл.", "авг.", "сент.", "окт.", "нояб.", "дек."][_m(m) - 1],
               read=lambda n: f"{n} мин чтения", mins=lambda n: f"{n} мин", step=lambda n: f"Шаг {n}"),
    "pt": dict(date=lambda d, m: f"{d} " + ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"][_m(m) - 1],
               read=lambda n: f"{n} min de leitura", mins=lambda n: f"{n} min", step=lambda n: f"Passo {n}"),
    "es": dict(date=lambda d, m: f"{d} " + ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"][_m(m) - 1],
               read=lambda n: f"{n} min de lectura", mins=lambda n: f"{n} min", step=lambda n: f"Paso {n}"),
    "fr": dict(date=lambda d, m: f"{d} " + ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."][_m(m) - 1],
               read=lambda n: f"{n} min de lecture", mins=lambda n: f"{n} min", step=lambda n: f"Étape {n}"),
    "de": dict(date=lambda d, m: f"{d}. " + ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sept.", "Okt.", "Nov.", "Dez."][_m(m) - 1],
               read=lambda n: f"{n} Min. Lesezeit", mins=lambda n: f"{n} Min.", step=lambda n: f"Schritt {n}"),
}


# company tiles of the Iran Navigator branch pages: "Rank 14", "353.2 trn toman", "709 bn toman (1403)".
# trn is 10^12 and bn 10^9: Portuguese, Spanish, French and German name them on the long scale; Chinese counts in 10^12 and 10^8
RANK = {"zh": "第{}位", "tr": "{}. sıra", "ru": "{}-е место", "pt": "{}.º lugar", "es": "Puesto {}", "fr": "Rang {}", "de": "Rang {}"}
TRN = {"zh": "{}万亿土曼", "tr": "{} trilyon tümen", "ru": "{} трлн томанов", "pt": "{} biliões de tomans", "es": "{} billones de tomanes",
       "fr": "{} billions de tomans", "de": "{} Bio. Toman"}
BN = {"zh": "{}亿土曼", "tr": "{} milyar tümen", "ru": "{} млрд томанов", "pt": "{} mil milhões de tomans", "es": "{} mil millones de tomanes",
      "fr": "{} milliards de tomans", "de": "{} Mrd. Toman"}


def tiles(lang, t):
    m = re.match(r"^Rank (\*?\d+)$", t)
    if m:
        return RANK[lang].format(m[1])
    m = re.match(r"^(\d+(?:\.\d+)?) (trn|bn) toman( \(\d{4}\))?$", t)
    if not m:
        return None
    n = m[1]
    if m[2] == "bn" and lang == "zh":
        n = f"{float(n) * 10:g}"
    if lang != "zh":
        n = n.replace(".", ",")
    return (TRN if m[2] == "trn" else BN)[lang].format(n) + (m[3] or "")


def apply(lang, t):
    r = R[lang]
    out = tiles(lang, t)
    if out:
        return out
    m = re.match(rf"^(\d+) ({MONRE}) · (\d+) min read$", t)
    if m:
        return r["date"](m[1], m[2]) + " · " + r["read"](m[3])
    m = re.match(r"^(\d+) min read$", t)
    if m:
        return r["read"](m[1])
    m = re.match(r"^(\d+) min$", t)
    if m:
        return r["mins"](m[1])
    m = re.match(r"^Step (\d+)$", t)
    if m:
        return r["step"](m[1])
    m = re.match(rf"^(\d+) ({MONRE})$", t)
    if m:
        return r["date"](m[1], m[2])
    m = re.match(rf"^(\d+) ({MONRE}) (\d{{4}})$", t)   # home page: 9 Dec 2026
    if m:
        d = r["date"](m[1], m[2])
        return f"{m[3]}年{d}" if lang == "zh" else f"{d} {m[3]}"
    return None


# thousands and decimal marks where a page shows a number without words around it ("171,000 (+18%)", "18.10%", "1.42M"):
# "171,000" on a German page would read as one hundred and seventy-one. Chinese writes numbers as English does.
MARKS = {"tr": (".", ","), "de": (".", ","), "ru": ("\u00a0", ","), "fr": ("\u202f", ","), "es": ("\u00a0", ","), "pt": ("\u00a0", ",")}
NUM = re.compile(r"(?<![\w.,:/])(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+)(?![\d:/.]|,\d)")   # not an ISIC code (C20.1), not "3.1."


def numbers(lang, raw):
    if lang not in MARKS or re.search(r"[^\W\d_]{2}", raw) or not NUM.search(raw):
        return raw
    big, dec = MARKS[lang]

    def one(m):
        whole, _, part = m[0].partition(".")
        if len(whole) == 5 and lang in ("es", "pt", "ru"):   # four figures stay together: 4300
            whole = whole.replace(",", "")
        return whole.replace(",", big) + (dec + part if part else "")
    return NUM.sub(one, raw)


# a space that must not end a line: inside a number (45 500), before a percent sign, and before or inside French marks
GLUE = {"fr": [(r"(?<=\d) (?=\d{3}(?!\d))", "\u202f"), (r"(?<=\d) (?=[%€])", "\u00a0"), (r" (?=[:»])", "\u00a0"), (r" (?=[;!?])", "\u202f"), (r"(?<=«) ", "\u00a0")]}
for _l in ("es", "pt", "ru"):
    GLUE[_l] = [(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0"), (r"(?<=\d) (?=[%€])", "\u00a0")]
GLUE["de"] = [(r"(?<=\d) (?=[%€])", "\u00a0")]


def glue(lang, t):
    for pat, to in GLUE.get(lang, ()):
        t = re.sub(pat, to, t)
    return t


EN_CARD = ('<style>.lesson-card[data-en-only] .lz-step::after { content: "EN"; margin-inline-start: 7px; padding: 0 4px; border: 1px solid currentColor;'
           ' border-radius: 3px; font: 600 .62rem/1.4 Inter, system-ui, sans-serif; opacity: .78; }</style>')


def english_cards(s):
    """Lesson cards that open the English lesson, because this language does not have it yet, say so (as on the home page)."""
    out = re.sub(r'<a (class="lesson-card" href="[a-z0-9\-]+\.en\.html")', r'<a data-en-only \1', s)
    return s if out == s else out.replace("</head>", EN_CARD + "\n</head>", 1)
