"""Company map of the Iran Navigator (iran-map.js): its names and labels in the page language (27 Dec 2026).
The map is drawn by script from a JSON block, so the page translators never saw this text."""
import json
import re

BLOCK = re.compile(r'(<script type="application/json" id="ir-map-data">)(.*?)(</script>)', re.S)
# one company | several companies ({} = number) | rank | same family | same sub-branch | open branch | close
LABELS = {
    "tr": ["{} şirket", "{} şirket", "{}. sıra", "Aynı grup · {}", "Aynı alt dal", "{} dalını aç →", "Kapat"],
    "ru": ["{} компания", "компаний: {}", "{}-е место", "Та же группа · {}", "Та же подотрасль", "Открыть отрасль «{}» →", "Закрыть"],
    "zh": ["{}家公司", "{}家公司", "第{}位", "同一集团 · {}", "同一子行业", "打开“{}”行业 →", "关闭"],
    "pt": ["{} empresa", "{} empresas", "{}.º lugar", "Mesmo grupo · {}", "Mesmo sub-ramo", "Abrir o ramo {} →", "Fechar"],
    "es": ["{} empresa", "{} empresas", "Puesto {}", "Mismo grupo · {}", "Misma subrama", "Abrir la rama {} →", "Cerrar"],
    "fr": ["{} entreprise", "{} entreprises", "Rang {}", "Même groupe · {}", "Même sous-branche", "Ouvrir la branche {} →", "Fermer"],
    "de": ["{} Unternehmen", "{} Unternehmen", "Rang {}", "Gleiche Gruppe · {}", "Gleicher Teilzweig", "Zweig {} öffnen →", "Schließen"],
    "ar": ["شركة واحدة", "عدد الشركات: {}", "المرتبة {}", "المجموعة نفسها · {}", "الفرع نفسه", "افتح فرع {} ←", "إغلاق"],
}


def localise(page, lang, tr, name, pages):
    """tr(text) gives the translation or None; name(text) the same for company names; pages = pages of this language."""
    side = "fa" if lang == "ar" else "en"   # the copy of the text that this edition shows

    def put(o, f=tr):
        # "بله" alone is the Bale messenger in the Arabic word list; in the company facts it means yes
        o[side] = "نعم" if side == "fa" and o[side] == "بله" else f(o[side]) or o[side]

    def one(m):
        d = json.loads(m[2])
        if "z" not in d:
            return m[0]
        for x in [*d["K"], *d["B"].values(), *d["U"].values(), *d["M"].values(), *d["F"].values()]:
            put(x)
        for z in d["z"]:
            z[side] = name(z[side]) or z[side]
            put(z["v"]) if z.get("v") else None
            for f in z.get("x", []):
                put(f[1])
        d["T"] = LABELS[lang]
        d["H"] = {b: f"iran-{b}.{lang if f'iran-{b}' in pages else 'en'}.html" for b in d["B"]}
        return m[1] + json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + m[3]
    return BLOCK.sub(one, page)


def fit_names(s):
    """Company tiles without a logo carry the name of their field in small type: a long translation is set smaller, so
    that it stays inside the tile (companies page, 29 Dec 2026)."""
    return re.sub(r'(<text x="200" y="64"[^>]*? font-size=")17("[^>]*>)([^<]{35,})(</text>)',
                  lambda m: f"{m[1]}{17 * 34 / len(m[3]):.1f}{m[2]}{m[3]}{m[4]}", s)
