"""Population map and century chart of iran-population-map in the languages of the site (28 Dec 2026).
Same numbers as the Persian page: density by province = 2016 census (Statistical Centre of Iran) over OpenStreetMap areas,
calculated by Ditoman; century = censuses 1956-2016, 1921 historical estimate, 2026 estimate. Shapes: Natural Earth (public domain).
Run: python3 scripts/population/charts.py  -> social/iran-population-map/{map,century}-<lang>.webp"""
import base64
import html
import io
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEO = json.loads((ROOT / "data/iran/provinces-map.json").read_text(encoding="utf-8"))
DENS = {"Tehran": 935, "Alborz": 540, "Gilan": 178, "Mazandaran": 135, "Qom": 110, "Golestan": 91, "Hamadan": 91, "West Azarbaijan": 87,
        "Qazvin": 81, "East Azarbaijan": 80, "Kermanshah": 78, "Khuzestan": 73, "Ardebil": 71, "Chahar Mahall and Bakhtiari": 66,
        "Lorestan": 62, "Kordestan": 56, "Razavi Khorasan": 55, "Markazi": 51, "Bushehr": 49, "Zanjan": 48, "Esfahan": 46,
        "Kohgiluyeh and Buyer Ahmad": 46, "Fars": 38, "North Khorasan": 34, "Ilam": 33, "Hormozgan": 27, "Kerman": 17, "Yazd": 16,
        "Sistan and Baluchestan": 16, "Semnan": 8, "South Khorasan": 5}
CENT = [("1921*", 9.7, 25), ("1956", 18.95, 31), ("1966", 25.8, 38), ("1976", 33.7, 47), ("1986", 49.4, 54), ("1996", 60.1, 61),
        ("2006", 70.5, 68), ("2016", 79.9, 74), ("2026*", 87.1, 77)]
BINS = [(10, "#e9dcc6", "≤ 10"), (30, "#cfd9c4", "11–30"), (60, "#8fbfb0", "31–60"), (100, "#3f9488", "61–100"), (400, "#0f5f5c", "101–200"), (9999, "#e2571e", "> 500")]
LAB = ["Gilan", "Mazandaran", "Semnan", "Razavi Khorasan", "South Khorasan", "Yazd", "Esfahan", "Kerman", "Fars", "Khuzestan", "Sistan and Baluchestan", "East Azarbaijan", "Hormozgan"]
# title | what the numbers are | Tehran and Alborz | 12 densest | five emptiest | century title | urban | rural and nomadic | millions | note map | note century | names in LAB order
T = {
 "en": ["Half of Iran lives on a fifth of its land", "People per km²", "Tehran and Alborz: 20% of people on 1.2% of the land", "The 12 densest provinces: 50% of people on 19% of the land", "The five emptiest: 11% of people on 42% of the land",
        "A century of Iran's population: nine times larger", "Urban", "Rural and nomadic", "Total population, millions; share of urban residents",
        "Ditoman's calculation from the 2016 census, Statistical Centre of Iran. Shapes: Natural Earth", "Censuses 1956–2016, Statistical Centre of Iran. * 1921 is a historical estimate and 2026 is the Centre's estimate.",
        "Gilan|Mazandaran|Semnan|Razavi Khorasan|South Khorasan|Yazd|Isfahan|Kerman|Fars|Khuzestan|Sistan-Baluchestan|East Azerbaijan|Hormozgan"],
 "tr": ["İran'ın yarısı topraklarının beşte birinde yaşıyor", "Kilometrekareye düşen kişi", "Tahran ve Elburz: toprağın %1,2'sinde nüfusun %20'si", "En yoğun 12 eyalet: toprağın %19'unda nüfusun %50'si", "En boş beş eyalet: toprağın %42'sinde nüfusun %11'i",
        "İran nüfusunun yüz yılı: dokuz kat artış", "Kentli", "Köylü ve göçebe", "Toplam nüfus, milyon; kentli payı",
        "Ditoman'ın 2016 sayımına (İran İstatistik Merkezi) dayanan hesabı. Sınırlar: Natural Earth", "1956–2016 sayımları, İran İstatistik Merkezi. * 1921 tarihsel tahmin, 2026 Merkez'in tahminidir.",
        "Gilan|Mazenderan|Simnan|Rezevi Horasan|Güney Horasan|Yezd|İsfahan|Kirman|Fars|Huzistan|Sistan-Beluçistan|Doğu Azerbaycan|Hürmüzgan"],
 "ru": ["Половина Ирана живёт на пятой части его земли", "Человек на км²", "Тегеран и Альборз: 20% людей на 1,2% земли", "12 самых плотных провинций: 50% людей на 19% земли", "Пять самых пустынных: 11% людей на 42% земли",
        "Население Ирана за сто лет выросло в девять раз", "Горожане", "Сельские жители и кочевники", "Всё население, млн; доля горожан",
        "Расчёт Ditoman по переписи 2016 года (Статистический центр Ирана). Границы: Natural Earth", "Переписи 1956–2016 годов, Статистический центр Ирана. * 1921 — историческая оценка, 2026 — оценка Центра.",
        "Гилян|Мазендеран|Семнан|Хорасан-Резави|Южный Хорасан|Йезд|Исфахан|Керман|Фарс|Хузестан|Систан и Белуджистан|Вост. Азербайджан|Хормозган"],
 "zh": ["一半伊朗人住在五分之一的国土上", "每平方公里人数", "德黑兰省与厄尔布尔士省：20%的人口，1.2%的土地", "人口最密的12个省：50%的人口，19%的土地", "人口最稀的五个省：11%的人口，42%的土地",
        "伊朗人口一百年：增长到九倍", "城市人口", "农村与游牧人口", "总人口（百万）；城市人口比例",
        "Ditoman 根据2016年人口普查（伊朗统计中心）计算。边界：Natural Earth", "1956–2016年人口普查，伊朗统计中心。* 1921年为历史估计，2026年为该中心估计。",
        "吉兰|马赞德兰|塞姆南|礼萨呼罗珊|南呼罗珊|亚兹德|伊斯法罕|克尔曼|法尔斯|胡齐斯坦|锡斯坦-俾路支斯坦|东阿塞拜疆|霍尔木兹甘"],
 "pt": ["Metade do Irão vive num quinto do seu território", "Pessoas por km²", "Teerão e Alborz: 20% das pessoas em 1,2% do território", "As 12 províncias mais densas: 50% das pessoas em 19% do território", "As cinco mais vazias: 11% das pessoas em 42% do território",
        "Um século da população do Irão: nove vezes maior", "Urbana", "Rural e nómada", "População total, em milhões; percentagem urbana",
        "Cálculo da Ditoman a partir do censo de 2016 (Centro de Estatística do Irão). Limites: Natural Earth", "Censos de 1956–2016, Centro de Estatística do Irão. * 1921 é uma estimativa histórica e 2026 uma estimativa do Centro.",
        "Gilan|Mazandaran|Semnan|Razavi Khorasan|Khorasan do Sul|Yazd|Isfahan|Kerman|Fars|Khuzistão|Sistão-Baluchistão|Azerbaijão Oriental|Hormozgan"],
 "es": ["La mitad de Irán vive en una quinta parte de su territorio", "Personas por km²", "Teherán y Alborz: 20 % de la gente en el 1,2 % del territorio", "Las 12 provincias más densas: 50 % de la gente en el 19 % del territorio", "Las cinco más vacías: 11 % de la gente en el 42 % del territorio",
        "Un siglo de la población de Irán: nueve veces mayor", "Urbana", "Rural y nómada", "Población total, en millones; porcentaje urbano",
        "Cálculo de Ditoman a partir del censo de 2016 (Centro de Estadística de Irán). Límites: Natural Earth", "Censos de 1956–2016, Centro de Estadística de Irán. * 1921 es una estimación histórica y 2026 una estimación del Centro.",
        "Guilán|Mazandarán|Semnán|Jorasán Razaví|Jorasán del Sur|Yazd|Isfahán|Kermán|Fars|Juzestán|Sistán y Baluchistán|Azerbaiyán Oriental|Hormozgán"],
 "fr": ["La moitié de l'Iran vit sur un cinquième de son territoire", "Habitants au km²", "Téhéran et Alborz : 20 % des habitants sur 1,2 % du territoire", "Les 12 provinces les plus denses : 50 % des habitants sur 19 % du territoire", "Les cinq plus vides : 11 % des habitants sur 42 % du territoire",
        "Un siècle de population iranienne : neuf fois plus d'habitants", "Citadins", "Ruraux et nomades", "Population totale, en millions ; part des citadins",
        "Calcul de Ditoman d'après le recensement de 2016 (Centre de statistique d'Iran). Limites : Natural Earth", "Recensements 1956–2016, Centre de statistique d'Iran. * 1921 est une estimation historique et 2026 une estimation du Centre.",
        "Guilan|Mazandéran|Semnan|Khorassan-e Razavi|Khorassan du Sud|Yazd|Ispahan|Kerman|Fars|Khouzistan|Sistan-et-Baloutchistan|Azerbaïdjan oriental|Hormozgan"],
 "de": ["Halb Iran lebt auf einem Fünftel seiner Fläche", "Menschen je km²", "Teheran und Alborz: 20 % der Menschen auf 1,2 % der Fläche", "Die 12 dichtesten Provinzen: 50 % der Menschen auf 19 % der Fläche", "Die fünf leersten: 11 % der Menschen auf 42 % der Fläche",
        "Hundert Jahre Bevölkerung Irans: neunmal so viele Menschen", "Städtisch", "Ländlich und nomadisch", "Gesamtbevölkerung in Millionen; Anteil der Stadtbewohner",
        "Berechnung von Ditoman nach dem Zensus 2016 (Statistisches Zentrum Irans). Grenzen: Natural Earth", "Zensus 1956–2016, Statistisches Zentrum Irans. * 1921 ist eine historische Schätzung, 2026 eine Schätzung des Zentrums.",
        "Gilan|Mazandaran|Semnan|Razavi-Chorasan|Süd-Chorasan|Yazd|Isfahan|Kerman|Fars|Chuzestan|Sistan und Belutschistan|Ost-Aserbaidschan|Hormozgan"],
 "ar": ["نصف إيران يعيش على خُمس أرضها", "عدد السكان في الكيلومتر المربع", "طهران وألبرز: 20% من السكان على 1.2% من الأرض", "المحافظات الـ12 الأكثف: 50% من السكان على 19% من الأرض", "المحافظات الخمس الأقل كثافة: 11% من السكان على 42% من الأرض",
        "مئة عام من سكان إيران: تسعة أضعاف", "سكان المدن", "سكان الريف والعشائر", "إجمالي السكان بالملايين؛ ونسبة سكان المدن",
        "حساب ديتومان بناءً على تعداد 2016، مركز الإحصاء الإيراني. الحدود: Natural Earth", "تعدادات 1956–2016، مركز الإحصاء الإيراني. * رقم 1921 تقدير تاريخي ورقم 2026 تقدير المركز.",
        "غيلان|مازندران|سمنان|خراسان الرضوية|خراسان الجنوبية|يزد|أصفهان|كرمان|فارس|خوزستان|سيستان وبلوشستان|أذربيجان الشرقية|هرمزغان"],
}


def place(page, lang):
    """iran-population-map.<lang>.html: the map and the chart in the page language, instead of the Persian or English pictures."""
    import re
    if lang not in T:
        return page
    t = T[lang]
    img = lambda n, h, alt, extra="": (f'<img {extra}lang="{lang}" src="social/iran-population-map/{n}-{lang}.webp" width="1200" height="{h}" '
                                       f'alt="{html.escape(alt)}" style="width:100%;height:auto;border-radius:14px;display:block">')
    fig = lambda n, h, alt: f'<figure style="margin:18px 0">{img(n, h, alt, "loading=\"lazy\" ")}</figure>'
    seen = []

    def top(m):   # the top slot can hold a Persian and an English picture: one picture stays
        seen.append(1)
        return img("map", 1420, t[0]) if len(seen) == 1 else ""
    page = re.sub(r'<img (?:(?!>).)*social/iran-population-map/(?:post|(?:[a-z]{2}-)?card)\.webp(?:(?!>).)*>', top, page, flags=re.S)
    if lang == "ar":   # the Persian report also has a map and a chart inside the text: the map is already at the top
        page = re.sub(r'<figure[^>]*>(?:(?!</figure>).)*iran-population-map/map\.webp.*?</figure>', "", page, flags=re.S)
        page = re.sub(r'<figure[^>]*>(?:(?!</figure>).)*iran-population-map/century\.webp.*?</figure>', lambda m: fig("century", 1200, t[5]), page, flags=re.S)
    else:              # after the heading of section 3, a century in four acts
        heads = [m for m in re.finditer(r"<h2[^>]*>.*?</h2>", page, flags=re.S) if re.search(r"(?<![\d.])3\.(?!\d)", re.sub(r"<[^>]+>", "", m[0]))]
        if heads:
            page = page[:heads[0].end()] + fig("century", 1200, t[5]) + page[heads[0].end():]
    if not seen or f"century-{lang}.webp" not in page:
        raise ValueError("population map: a picture is missing, " + lang)
    return page


def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode((ROOT / p).read_bytes()).decode()


def num(v, lang):
    s = f"{v:g}"
    return s.replace(".", ",") if lang in ("tr", "ru", "pt", "es", "fr", "de") else s


def pct(v, lang):
    return f"%{v}" if lang == "tr" else f"{v} %" if lang in ("es", "fr", "de") else f"{v}%"


def centre(d):
    pts = [tuple(map(float, p.split(","))) for p in d.replace("M", " ").replace("Z", " ").replace("L", " ").split() if "," in p]
    a = cx = cy = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        k = x0 * y1 - x1 * y0
        a += k; cx += (x0 + x1) * k; cy += (y0 + y1) * k
    return cx / (3 * a), cy / (3 * a)


def page(lang, title, body, note, tall=1200):
    rtl = lang == "ar"
    fam = {"ar": "PlexAr", "zh": "'Noto Sans CJK SC'", "ru": "Inter"}.get(lang, "Poppins")
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><style>
@font-face{{font-family:PlexAr;font-weight:400;src:url({b64('assets/brand-src/fonts/IBMPlexSansArabic-Regular.ttf','font/ttf')})}}
@font-face{{font-family:PlexAr;font-weight:600 900;src:url({b64('assets/brand-src/fonts/IBMPlexSansArabic-Bold.ttf','font/ttf')})}}
*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:{tall}px;background:#f5ebe0;font-family:{fam},Inter,sans-serif;color:#0b0b0b;position:relative}}
header{{background:#0a0a0a;height:92px;display:flex;align-items:center;justify-content:space-between;padding:0 48px;border-bottom:4px solid #ffd100;direction:ltr}}header img{{height:42px}}header span{{color:#f5ebe0;font:500 22px Poppins}}
h1{{font-size:{46 if len(title) < 46 else 40}px;line-height:1.25;font-weight:700;padding:30px 48px 0}}.sub{{padding:8px 48px 0;font-size:24px;color:#4a4038}}
.note{{position:absolute;bottom:22px;inset-inline:48px;font-size:20px;line-height:1.45;color:#5c5248}}</style>
<header><img src="{b64('brand/web/ditoman-en-live-h108.webp','image/webp')}"><span>ditoman.com</span></header><h1>{html.escape(title)}</h1>{body}<p class="note">{html.escape(note)}</p></html>"""


def the_map(lang):
    t = T[lang]
    vb = [float(x) for x in GEO["viewBox"]]
    MH = 860
    k = MH / vb[3]
    w = vb[2] * k
    names = dict(zip(LAB, t[11].split("|")))
    shapes = labels = ""
    fs = 27 / k
    for p in GEO["provinces"]:
        v = DENS[p["en"]]
        col = next(c for top, c, _ in BINS if v <= top)
        shapes += f'<path d="{p["d"]}" fill="{col}" stroke="#f5ebe0" stroke-width="{1.6 / k}"/>'
        if p["en"] in names or p["en"] == "Tehran":
            x, y = centre(p["d"])
            dark = v > 60
            if p["en"] == "Tehran":
                labels += f'<text x="{x}" y="{y + fs * .35}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="#fff">{v}</text>'
                continue
            if p["en"] in ("Gilan", "Mazandaran"):   # narrow coast provinces: name on the sea side, number on the land
                g = p["en"] == "Gilan"
                labels += (f'<text x="{x}" y="{y + fs * .35}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="#fff">{v}</text>'
                           f'<text x="{x + (fs * .6 if g else fs * .4)}" y="{y - fs * (1.75 if g else 1.45)}" direction="ltr" text-anchor="{"start" if g else "middle"}" font-size="{fs * .86}" font-weight="500" fill="#0b0b0b">{html.escape(names[p["en"]])}</text>')
                continue
            ws = names[p["en"]].split(" ")
            if p["en"] == "Sistan and Baluchestan" and "-" in names[p["en"]] and lang != "zh":
                ws = names[p["en"]].replace("-et-", "-et- ").replace("-B", "- B").replace("- - ", "- ").split(" ")
            if lang in ("de", "ru") and "-" in names[p["en"]]:
                ws = names[p["en"]].replace("-", "- ").split(" ")
            rows = [names[p["en"]]] if len(names[p["en"]]) < 9 or len(ws) < 2 else [" ".join(ws[:-1]), ws[-1]]
            for i, r in enumerate(rows + [str(v)]):
                labels += (f'<text x="{x}" y="{y + (i - len(rows) / 2 + .35) * fs * 1.12}" text-anchor="middle" font-size="{fs * (.72 if p["en"] == "Khuzestan" and i < len(rows) else .86 if i < len(rows) else 1)}" '
                           f'font-weight="{700 if i == len(rows) else 500}" fill="{"#fff" if dark else "#0b0b0b"}">{html.escape(r)}</text>')
    leg = "".join(f'<i style="background:{c}"></i><b dir="ltr">{r}</b>' for _, c, r in BINS)
    body = f"""<style>.m{{position:absolute;top:258px;left:{(1200 - w) / 2}px}}.lg{{display:flex;align-items:center;gap:9px;padding:14px 48px 0;font-size:24px;direction:ltr;{'justify-content:flex-end' if lang == 'ar' else ''}}}.lg i{{width:30px;height:20px;border-radius:4px;border:1px solid #cdbfae}}.lg b{{font-weight:500;margin-right:12px}}
.st{{position:absolute;top:1140px;inset-inline:48px;font-size:{28 if lang in ('zh', 'ar', 'en') else 25}px;line-height:1.3}}.st p{{padding:12px 18px;border-inline-start:8px solid var(--c);background:#fff;margin-bottom:9px;font-weight:600;border-radius:4px}}</style>
<p class="sub" style="padding-top:6px">{html.escape(t[1])}</p><div class="lg">{leg}</div><svg class="m" style="overflow:visible" width="{w}" height="{MH}" viewBox="{' '.join(map(str, vb))}" direction="{'rtl' if lang == 'ar' else 'ltr'}">{shapes}{labels}</svg>
<div class="st"><p style="--c:#e2571e">{html.escape(t[2])}</p><p style="--c:#0f5f5c">{html.escape(t[3])}</p><p style="--c:#d9c7a6">{html.escape(t[4])}</p></div>"""
    return page(lang, t[0], body, t[9], 1420)


def century(lang):
    t = T[lang]
    top, H = 330, 640
    bars = ""
    for i, (y, v, u) in enumerate(CENT):
        h = v / 87.1 * H; x = 54 + i * 122
        bars += (f'<div style="left:{x}px;bottom:{1200 - top - H}px;height:{h}px" class="b"><em style="height:{u}%"></em><s style="bottom:{u}%{";transform:none;color:#0b0b0b" if i == 0 else ""}">{pct(u, lang)}</s><b>{num(v, lang)}</b></div>'
                 f'<span class="y" style="left:{x}px;top:{top + H + 12}px">{y}</span>')
    body = f"""<style>.b{{position:absolute;width:104px;background:#cbbda9;border-radius:6px 6px 0 0;direction:ltr}}.b em{{position:absolute;bottom:0;left:0;right:0;background:#0f5f5c}}.b b{{position:absolute;top:-42px;width:100%;text-align:center;font-size:31px}}
.b s{{position:absolute;width:100%;text-align:center;color:#fff;text-decoration:none;font-size:26px;font-weight:600;transform:translateY(100%)}}.y{{position:absolute;width:104px;text-align:center;font-size:28px;direction:ltr;font-weight:500}}
.k{{display:flex;gap:12px;align-items:center;padding:14px 48px 0;font-size:25px}}.k i{{width:26px;height:20px;border-radius:4px}}.k span{{margin-inline-end:22px}}</style>
<p class="sub">{html.escape(t[8])}</p><div class="k"><i style="background:#0f5f5c"></i><span>{html.escape(t[6])}</span><i style="background:#cbbda9"></i><span>{html.escape(t[7])}</span></div>{bars}"""
    return page(lang, t[5], body, t[10])


if __name__ == "__main__":
    from PIL import Image
    from playwright.sync_api import sync_playwright
    out = ROOT / "social/iran-population-map"
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); g = b.new_page(viewport={"width": 1200, "height": 1200})
        for lang in T:
            for name, fn in (("map", the_map), ("century", century)):
                g.set_viewport_size({"width": 1200, "height": 1420 if name == "map" else 1200}); g.set_content(fn(lang))
                g.evaluate("document.fonts.ready.then(() => { const h = document.querySelector('h1'); let z = 46; h.style.whiteSpace = 'nowrap'; h.style.display = 'inline-block'; h.style.fontSize = z + 'px'; while (h.getBoundingClientRect().width > 1200 && z > 28) h.style.fontSize = --z + 'px'; })")
                g.wait_for_timeout(250)
                Image.open(io.BytesIO(g.screenshot())).convert("RGB").save(out / f"{name}-{lang}.webp", quality=88, method=6)
        b.close()
