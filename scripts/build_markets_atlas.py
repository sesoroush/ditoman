#!/usr/bin/env python3
"""Validate the supplied atlas and build the Persian and English GitHub Pages editions."""

import argparse
from collections import defaultdict
from functools import lru_cache
import html
import json
import math
from pathlib import Path
import re

import build_chrome
from build_iran import chrome

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/iran/ditoman-markets-atlas-v3-2.json"
PHOTO_CREDITS = ROOT / "data/iran/markets-atlas-photos.json"
BASE = "https://ditoman.com/"
INDEX = "markets-atlas"
HERITAGE = "caravanserais"
MARKER = 'data-markets-atlas=""'
VISIT_FIELDS = {
    "price_tier", "tax_free", "bargaining", "nearest_transit", "accessibility",
    "signature_food_cafe", "nearby_landmark", "peak_time_season",
}
MODELS = {
    "B2B": ("عمده‌فروشی", "Wholesale"),
    "B2C": ("خرده‌فروشی", "Retail"),
    "B2B_B2C": ("عمده‌فروشی و خرده‌فروشی", "Wholesale and retail"),
}
INTENTS = {
    "tourism": ("گردشگری", "Sightseeing"),
    "brand_shopping": ("خرید و تفریح", "Shopping and leisure"),
    "wholesale_b2b": ("تأمین تجاری", "Business sourcing"),
}
PRICE = {
    "$": ("اقتصادی", "Budget"),
    "$$": ("متوسط", "Mid-range"),
    "$$$": ("بالا", "Higher-priced"),
    "$$$$": ("لوکس", "Luxury"),
}
COUNTRIES = {
    "آذربایجان": "Azerbaijan", "آلمان": "Germany", "آمریکا": "United States",
    "اتریش": "Austria", "ازبکستان": "Uzbekistan", "استرالیا": "Australia",
    "اسپانیا": "Spain", "امارات متحده عربی": "United Arab Emirates", "ایتالیا": "Italy",
    "ایران": "Iran", "بحرین": "Bahrain", "بریتانیا": "United Kingdom", "تایلند": "Thailand",
    "ترکیه": "Türkiye", "جمهوری چک": "Czechia", "دانمارک": "Denmark", "روسیه": "Russia",
    "سنگاپور": "Singapore", "سوئد": "Sweden", "سوئیس": "Switzerland", "عراق": "Iraq",
    "عربستان سعودی": "Saudi Arabia", "عمان": "Oman", "فرانسه": "France",
    "قرقیزستان": "Kyrgyzstan", "قزاقستان": "Kazakhstan", "قطر": "Qatar",
    "لهستان": "Poland", "مالزی": "Malaysia", "مجارستان": "Hungary", "مصر": "Egypt",
    "مکزیک": "Mexico", "هند": "India", "پرتغال": "Portugal", "چین": "China",
    "چین (هنگ‌کنگ)": "China (Hong Kong)", "ژاپن": "Japan", "کانادا": "Canada",
    "کره جنوبی": "South Korea", "گرجستان": "Georgia",
}
PLACES = {
    # Standard English place names for the source's city and region filters.
    "تهران": "Tehran", "اصفهان": "Isfahan", "شیراز": "Shiraz", "مشهد": "Mashhad",
    "تبریز": "Tabriz", "کرج": "Karaj", "اهواز": "Ahvaz", "کرمان": "Kerman",
    "یزد": "Yazd", "قزوین": "Qazvin", "رشت": "Rasht", "اراک": "Arak",
    "کاشان": "Kashan", "پردیس": "Pardis", "بانه": "Baneh", "جوانرود": "Javanrud",
    "جلفا": "Jolfa", "قشم": "Qeshm", "کیش": "Kish", "چابهار": "Chabahar",
    "بندر انزلی": "Bandar Anzali", "مریوان": "Marivan", "چهاردانگه": "Chahardangeh",
    "قم": "Qom", "آستارا": "Astara", "بندر گناوه": "Bandar Genaveh", "سنندج": "Sanandaj",
    "کرمانشاه": "Kermanshah", "زنجان": "Zanjan", "اردبیل": "Ardabil", "دزفول": "Dezful",
    "لار": "Lar", "همدان": "Hamedan", "ساری": "Sari", "گرگان": "Gorgan",
    "بیرجند": "Birjand", "نیشابور": "Nishapur", "بوشهر": "Bushehr",
    "بندرعباس": "Bandar Abbas", "رامسر": "Ramsar", "مهاباد": "Mahabad", "تایباد": "Taybad",
    "زابل": "Zabol", "مهران": "Mehran", "آبادان": "Abadan", "حسن‌آباد فشافویه": "Hasanabad-e Fashapuyeh",
    "پاکدشت": "Pakdasht", "مهریز": "Mehriz", "شوشتر": "Shushtar", "خوی": "Khoy",
    "دبی": "Dubai", "استانبول": "Istanbul", "بغداد": "Baghdad", "اربیل": "Erbil",
    "دوحه": "Doha", "ریاض": "Riyadh", "جده": "Jeddah", "باکو": "Baku", "تفلیس": "Tbilisi",
    "قاهره": "Cairo", "لیسبون": "Lisbon", "ماتوزینیوس / پورتو": "Matosinhos / Porto",
    "پورتو": "Porto", "مادرید": "Madrid", "بارسلون": "Barcelona", "پاریس": "Paris",
    "لندن": "London", "برلین": "Berlin", "میلان": "Milan", "ونیز": "Venice",
    "وین / ووزندورف": "Vienna / Vösendorf", "وین": "Vienna", "زوریخ": "Zurich",
    "استکهلم": "Stockholm", "کپنهاگ": "Copenhagen", "بوداپست": "Budapest",
    "پراگ": "Prague", "ورشو": "Warsaw", "آنتالیا": "Antalya", "ازمیر": "İzmir",
    "مسقط": "Muscat", "منامه": "Manama", "تاشکند": "Tashkent", "سمرقند": "Samarkand",
    "بیشکک": "Bishkek", "آلماتی": "Almaty", "مسکو": "Moscow", "توکیو": "Tokyo",
    "سئول": "Seoul", "هنگ‌کنگ": "Hong Kong", "کوالالامپور": "Kuala Lumpur",
    "سنگاپور": "Singapore", "بانکوک": "Bangkok", "دهلی نو": "New Delhi", "بمبئی": "Mumbai",
    "ییوو": "Yiwu", "گوانگژو": "Guangzhou", "شنژن": "Shenzhen", "نیویورک": "New York",
    "بلومینگتون (مینه‌سوتا)": "Bloomington (Minnesota)", "لاس‌وگاس": "Las Vegas",
    "تورنتو": "Toronto", "مکزیکو سیتی": "Mexico City", "ملبورن": "Melbourne", "سیدنی": "Sydney",
    "فارس": "Fars", "خراسان رضوی": "Razavi Khorasan", "آذربایجان شرقی": "East Azerbaijan",
    "البرز": "Alborz", "خوزستان": "Khuzestan", "گیلان": "Gilan", "مرکزی": "Markazi",
    "کردستان": "Kurdistan", "هرمزگان": "Hormozgan", "سیستان و بلوچستان": "Sistan and Baluchestan",
    "مازندران": "Mazandaran", "گلستان": "Golestan", "خراسان جنوبی": "South Khorasan",
    "آذربایجان غربی": "West Azerbaijan", "ایلام": "Ilam", "مکه": "Makkah",
    "کاتالونیا": "Catalonia", "ایل-دو-فرانس": "Île-de-France", "لندن بزرگ": "Greater London",
    "لمباردی": "Lombardy", "ونتو": "Veneto", "نیدراسترایش": "Lower Austria",
    "هوودستادن": "Capital Region of Denmark", "ماسوویان": "Masovian",
    "پایتخت": "Capital Governorate", "چوی": "Chüy", "کولون": "Kowloon", "دهلی": "Delhi",
    "ماهاراشترا": "Maharashtra", "ژجیانگ": "Zhejiang", "گوانگدونگ": "Guangdong",
    "مینه‌سوتا": "Minnesota", "نوادا": "Nevada", "انتاریو": "Ontario", "مکزیک": "State of Mexico",
    "ویکتوریا": "Victoria", "نیو ساوت ولز": "New South Wales",
}
SECTORS = {
    "furniture": ("مبلمان و دکوراسیون", "Furniture & décor", r"مبلمان|\bمبل\b|دکوراسیون"),
    "fashion": ("پوشاک و مد", "Fashion & apparel", "پوشاک|مد\\b|کوتور|کیف|کفش|چرم|برند"),
    "food": ("خوراک و ادویه", "Food & spices", "غذایی|خوراک|ادویه|چای|گوشت|ماه[یي]|دریایی|میوه|عسل|زعفران|خشکبار|شیرینی|خرما|نان|پنیر|گلاب|زرشک|عناب"),
    "crafts": ("صنایع دستی و سوغات", "Crafts & souvenirs", "صنایع دستی|سوغات|سفال|خراطی|پته|ترمه|گیوه"),
    "homewares": ("خانه و آشپزخانه", "Homewares & appliances", "خانگی|آشپزخانه|بلور|کریستال|لوازم خانه|طراحی اسکاندیناوی"),
    "textiles": ("پارچه و فرش", "Textiles & carpets", "پارچه|پرده|فرش|منسوجات"),
    "electronics": ("الکترونیک و دیجیتال", "Electronics & digital", "الکترونیک|موبایل|دیجیتال|کامپیوتر|صوتی تصویری|پهپاد|\\bIT\\b"),
    "jewelry": ("طلا و جواهر", "Jewelry & watches", "طلا|جواهر|نقره|فیروزه|ساعت"),
    "industrial": ("مصالح و کالای صنعتی", "Building & industrial goods", "آهن|فولاد|ابزار|مصالح|سنگ|صنعتی|پلاستیک|فلز"),
    "auto": ("خودرو و قطعات", "Auto & parts", "خودرو|یدکی|لاستیک"),
    "flowers": ("گل و گیاه", "Flowers & plants", "\\bگل\\b|گیاه"),
    "beauty": ("آرایشی و عطر", "Beauty & fragrance", "آرایشی|عطر|عود|زیبایی|بخور"),
    "leisure": ("تفریح و خوراک در محل", "Leisure & dining", "سینما|کافه|فودکورت|تفریح|شهربازی|سرگرمی|رستوران|آکواریوم|بولینگ|اسکی|پارک آبی"),
    "general": ("عمومی و چندمنظوره", "General & mixed goods", "عمومی|مصرفی|هایپرمارکت|سوپرمارکت|چندمنظوره"),
    "trade": ("واردات و صادرات", "Import & export", "واردات|صادرات|ترانزیت"),
    "other": ("کالاهای تخصصی دیگر", "Other specialist goods", ""),
}
KINDS = {
    "bazaar": ("بازار سنتی یا تاریخی", "Traditional or historic market"),
    "mall": ("مرکز خرید و مگامال", "Shopping center or mall"),
    "wholesale": ("قطب یا بازار عمده‌فروشی", "Wholesale market or hub"),
    "street": ("خیابان یا ناحیهٔ تجاری", "Shopping street or district"),
    "store": ("فروشگاه یا دپارتمان‌استور", "Store or department store"),
    "specialist": ("بازار یا مرکز تخصصی", "Specialist market or center"),
    "border": ("بازار مرزی یا منطقهٔ آزاد", "Border market or free zone"),
    "caravanserai": ("کاروانسرا", "Caravanserai"),
    "market": ("بازار و سایر مراکز تجاری", "Other market or commercial venue"),
}
CARD_KINDS_EN = {
    "bazaar": "Traditional market", "mall": "Shopping center", "wholesale": "Wholesale market",
    "street": "Shopping district", "store": "Store", "specialist": "Specialist market",
    "border": "Border market", "caravanserai": "Caravanserai", "market": "Market",
}
# Specific merchandise or attractions from the visitor notes where the sector is broad.
CARD_HIGHLIGHTS = {
    "IR-001": ("فروشگاه‌های متنوع، کتابخانه و باغ ماهان", "Shops, a library and Mahan Garden"),
    "IR-002": ("خرید خانوادگی، سرگرمی و کافه‌های تراس", "Family shopping, entertainment and terrace cafés"),
    "IR-003": ("فروشگاه‌های متنوع و بخش‌های سرگرمی", "A wide range of shops and entertainment areas"),
    "IR-004": ("پوشاک، کالاهای روزمره و سوغات", "Clothing, everyday goods and souvenirs"),
    "IR-007": ("پوشاک، سینما و فودکورت", "Clothing, a cinema and a food court"),
    "IR-010": ("فروشگاه‌های تخصصی با طبقه‌بندی بر اساس کالا", "Specialist shops grouped by floor and product"),
    "IR-012": ("هایپرمارکت، فروشگاه‌های زنجیره‌ای و سینما", "A hypermarket, chain stores and a cinema"),
    "IR-016": ("راسته‌های طلا، پارچه، لوازم‌التحریر و پوشاک", "Lanes for gold, textiles, stationery and clothing"),
    "IR-053": ("چاقو، ظروف مسی، ملیله و چاروق", "Knives, copperware, filigree and traditional shoes"),
    "IR-064": ("پوشاک، هایپرمارکت و سینما", "Clothing, a hypermarket and a cinema"),
    "IR-080": ("خرید خانوادگی و شهربازی", "Family shopping and an amusement park"),
    "IR-092": ("کاغذ، مقوا و خدمات چاپ", "Paper, cardboard and printing services"),
    "GLB-001": ("فروشگاه‌های لوکس و رستوران‌های مشرف به آب‌نما", "Luxury shops and restaurants overlooking the fountain"),
    "GLB-008": ("هایپرمارکت و سرگرمی خانوادگی", "A hypermarket and family entertainment"),
    "GLB-026": ("محصولات تازه و غذاهای سنتی", "Fresh produce and traditional dishes"),
    "GLB-042": ("ادویه، خوراکی‌های محلی و بین‌المللی و رستوران", "Spices, local and international foods, and restaurants"),
    "GLB-088": ("کالاهای مصرفی در بخش‌های تخصصی", "Consumer goods grouped in specialist districts"),
}
STATUS = {
    "Yes": ("بله، طبق گزارش منبع", "Reported yes"),
    "No": ("خیر، طبق گزارش منبع", "Reported no"),
    "Partial": ("محدود یا مشروط، طبق گزارش منبع", "Reported limited or conditional"),
    "N/A": ("نامرتبط", "Not applicable"),
    "Full": ("گزارش منبع از دسترسی گسترده حکایت دارد", "Source reports broad access"),
    "Limited": ("محدود، طبق گزارش منبع", "Reported limited"),
    "Unknown": ("نامشخص", "Unknown"),
}
# The source gives the stop, address and landmark for these locations separately.
# Keep the original text and place the relevant field under that location.
LOCATIONS = {
    "IR-071": (
        (("تیراژه ۱", "Tirajeh 1"), ("access_tip", "nearby_landmark")),
        (("تیراژه ۲", "Tirajeh 2"), ("nearest_transit",)),
    ),
    "IR-031": (
        (("بازار شوش", "Shoosh Market"), ("nearest_transit",)),
        (("بازار صالح‌آباد", "Salehabad Market"), ()),
    ),
    "GLB-076": (
        (("مرکز خرید کوئکس", "COEX Mall"), ()),
        (("میونگ‌دونگ", "Myeongdong"), ()),
    ),
}


def readable(value):
    # Some source rows store these characters as literal escape sequences.
    return re.sub(r"\\u(200[cdef]|202[abce]|206[6789])",
                  lambda match: chr(int(match[1], 16)), str(value), flags=re.I)


def e(value):
    return html.escape(readable(value), quote=True)


def tr(lang, fa, en):
    return en if lang == "en" else fa


def localized(lang, pair):
    return tr(lang, *pair)


def url(slug, lang):
    return f"{slug}.en.html" if lang == "en" else f"{slug}.html"


def valid_coordinates(lat, lng):
    return (type(lat) in (float, int) and type(lng) in (float, int)
            and math.isfinite(lat) and math.isfinite(lng)
            and -90 <= lat <= 90 and -180 <= lng <= 180)


def verify(data):
    markets, heritage = data["markets"], data["caravanserais"]
    ids = {row["id"] for row in markets}
    expected = {f"{prefix}-{i:03d}" for prefix in ("IR", "GLB") for i in range(1, 101)}
    if len(markets) != 200 or ids != expected:
        raise ValueError("Expected each market ID from IR-001–100 and GLB-001–100 exactly once")
    slugs = [row["slug_en"] for row in markets]
    if (len(set(slugs)) != len(markets) or INDEX in slugs
            or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) for slug in slugs)):
        raise ValueError("Market slugs must be unique, valid paths and distinct from the atlas index")
    shared = defaultdict(list)
    for row in markets:
        identifier = row["id"]
        lat, lng = (row["coordinates"][axis] for axis in ("lat", "lng"))
        if not valid_coordinates(lat, lng):
            raise ValueError(f"{identifier} has invalid coordinates")
        if not VISIT_FIELDS <= row["visit_details"].keys():
            raise ValueError(f"{identifier} lacks visit fields: {VISIT_FIELDS - row['visit_details'].keys()}")
        if row["business_model_code"] not in MODELS or not set(row["travel_intent"]) <= INTENTS.keys():
            raise ValueError(f"{identifier} has an unknown commerce model or purpose")
        shared[lat, lng].append(identifier)
    components = set()
    if len(heritage) != 20 or {r["id"] for r in heritage} != {f"CAR-{i:03d}" for i in range(1, 21)}:
        raise ValueError("Expected each caravanserai ID from CAR-001–020 exactly once")
    for row in heritage:
        identifier = row["id"]
        if row["market_id"] is not None and row["market_id"] not in ids:
            raise ValueError(f"{identifier} links to an unknown market")
        status, component = row["unesco_1668_status"], row["unesco_component_id"]
        if status == "listed_component":
            if (not re.fullmatch(r"1668-\d{3}", component or "") or component in components
                    or not valid_coordinates(row["unesco_latitude"], row["unesco_longitude"])):
                raise ValueError(f"{identifier} has an invalid or repeated UNESCO component")
            components.add(component)
            shared[row["unesco_latitude"], row["unesco_longitude"]].append(identifier)
        elif status != "no_matching_component" or component:
            raise ValueError(f"{identifier} has inconsistent UNESCO status")
    if len(components) != data["meta"]["unesco_1668_matched_components"]:
        raise ValueError("UNESCO component count differs from source metadata")
    return {point: ids for point, ids in shared.items() if len(ids) > 1}


@lru_cache
def source():
    return json.loads(SOURCE.read_text(encoding="utf-8"))


def classification(market):
    category = readable(market["category"])
    checks = (
        ("caravanserai", "کاروانسرا"),
        ("border", "مرزی|منطقه آزاد"),
        ("wholesale", "عمده‌فروشی"),
        ("street", "خیابان|ناحیه تجاری|ناحیه لوکس|کریدور|بلوار"),
        ("store", "دپارتمان|فروشگاه|مگاستور"),
        ("mall", "مال|مرکز خرید|مرکز خرید و تفریح|مجتمع تجاری|برج تجاری"),
        ("bazaar", "سنتی|تاریخی|بازار شبانه"),
        ("specialist", "تخصصی|بورس|صنعتی"),
    )
    return next((kind for kind, pattern in checks if re.search(pattern, category)), "market")


def sectors(market):
    text = readable(market["primary_sector"])
    return [key for key, (_, _, pattern) in SECTORS.items()
            if pattern and re.search(pattern, text, flags=re.I)] or ["other"]


def fa_text(value):
    return f'<span lang="fa" dir="rtl" data-atlas-source translate="no">{e(value)}</span>'


def country(market, lang):
    value = readable(market["country"])
    return COUNTRIES.get(value, value) if lang == "en" else value


def place(market, lang):
    city = readable(market["city"])
    city_name = PLACES.get(city) if lang == "en" else city
    city_label = e(city_name) if city_name else fa_text(city)
    return f'{city_label} · {e(country(market, lang))}'


def atlas_title(lang):
    return tr(lang, "اطلس بازارهای ایران و جهان", "Iran and World Markets Atlas")


def market_name(market, lang):
    return readable(market[f"name_{lang}"])


def native_name(market, lang, compact=False):
    native = readable(market["name_local"])
    title = market_name(market, lang)
    if not native or native == title:
        return ""
    if compact:
        def normalize(name):
            return " ".join(name.casefold().replace("\u200c", " ").split())

        if normalize(native) in {normalize(part) for part in re.split(r"[()]", title)}:
            return ""
    return f'<bdi class="ma-native" translate="no">{e(native)}</bdi>'


def status_label(value, lang):
    return localized(lang, STATUS.get(value, STATUS["Unknown"]))


def price_label(market, lang):
    value = market["visit_details"]["price_tier"]
    return f'{value} · {localized(lang, PRICE[value])}' if value in PRICE else status_label(None, lang)


def page(slug, lang, title, description, body, identifier="", image=""):
    header, footer = chrome()
    direction = tr(lang, "rtl", "ltr")
    href = BASE + url(slug, lang)
    alternates = "\n".join(f'<link rel="alternate" hreflang="{tag}" href="{BASE}{url(slug, edition)}" />'
                           for tag, edition in (("fa", "fa"), ("en", "en"), ("x-default", "fa")))
    other = tr(lang, "en", "fa")
    lang_link = tr(lang, "English", "فارسی")
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{direction}" data-lang="{lang}" data-lang-lock="{lang}" {MARKER}>
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{e(title)} | {tr(lang, "دیتومان", "Ditoman")}</title>
<meta name="description" content="{e(description)}" />
<link rel="canonical" href="{href}" />
{alternates}
{f'<meta property="og:image" content="{BASE}{image}" />' if image else ''}
<link rel="stylesheet" href="fonts.css?v=1" />
<link rel="stylesheet" href="site.css?v=20261203" />
<link rel="stylesheet" href="theme.css?v=20261203b" />
<link rel="stylesheet" href="markets-atlas.css?v={3 if slug == INDEX else 2}" />
<script src="lang.js?v=20261208ma" defer></script>
<script src="search.js?v=20261203" defer></script>
<script src="markets-atlas.js?v=1" defer></script>
</head>
<body data-lang="{lang}">
{header}
<main class="ma-shell" data-atlas-id="{e(identifier)}">
<nav class="ma-trail" aria-label="{tr(lang, 'مسیر صفحه', 'Breadcrumb')}">
  <a href="{url('iran-tourism', lang)}">{tr(lang, 'گردشگری ایران', 'Iran tourism')}</a>
  {f'<a href="{url(INDEX, lang)}">{atlas_title(lang)}</a>' if identifier else ''}
  <a class="ma-edition" href="{url(slug, other)}" lang="{other}" hreflang="{other}">{lang_link}</a>
</nav>
{body}
</main>
{footer}
</body>
</html>
'''


def options(lang, key, label, values):
    choices = "".join(
        f'<option value="{e(value)}">{e(text)}</option>' for value, text in values)
    return (f'<label><span>{e(label)}</span><select name="{key}">'
            f'<option value="">{tr(lang, "همه", "All")}</option>{choices}</select></label>')


def filters(markets, lang):
    countries = {readable(m["country"]): country(m, lang) for m in markets}
    areas = {}
    area_types = {"city": ("شهر", "City"), "province_or_state": ("استان یا ایالت", "Province or state")}
    for market in markets:
        for field, labels in area_types.items():
            value = readable(market[field])
            name = PLACES.get(value, value) if lang == "en" else value
            areas[f"{field}:{value}"] = f"{name} · {localized(lang, labels)}"

    def sorted_items(values):
        return sorted(values.items(), key=lambda item: item[1])
    reported = [(s, status_label(s, lang)) for s in ("Unknown", "Yes", "No", "Partial", "N/A")]
    return "".join((
        options(lang, "country", tr(lang, "کشور", "Country"), sorted_items(countries)),
        options(lang, "area", tr(lang, "شهر یا استان", "City or province"), sorted_items(areas)),
        options(lang, "kind", tr(lang, "نوع بازار", "Market type"),
                [(k, localized(lang, v)) for k, v in KINDS.items()]),
        options(lang, "sector", tr(lang, "حوزهٔ کالا", "Product category"),
                [(k, localized(lang, v[:2])) for k, v in SECTORS.items()]),
        options(lang, "intent", tr(lang, "هدف سفر یا خرید", "Visit purpose"),
                [(k, localized(lang, v)) for k, v in INTENTS.items()]),
        options(lang, "trade", tr(lang, "مدل معامله", "Trade model"), [
            ("wholesale", tr(lang, "خرید عمده", "Wholesale buying")),
            ("retail", tr(lang, "خرید خرده", "Retail buying")),
            ("B2B", tr(lang, "فقط عمده‌فروشی", "Wholesale only")),
            ("B2C", tr(lang, "فقط خرده‌فروشی", "Retail only")),
            ("B2B_B2C", localized(lang, MODELS["B2B_B2C"])),
        ]),
        options(lang, "price", tr(lang, "سطح قیمت", "Price tier"),
                [(k, localized(lang, v)) for k, v in PRICE.items()]),
        options(lang, "tax", tr(lang, "استرداد مالیات", "Tax refund"), reported),
        options(lang, "bargain", tr(lang, "چانه‌زنی", "Bargaining"), reported),
    ))


@lru_cache(maxsize=1)
def market_photos():
    if not PHOTO_CREDITS.exists():
        return {}
    return json.loads(PHOTO_CREDITS.read_text(encoding="utf-8"))


def market_photo(market, lang, hero=False):
    identifier = market["id"]
    photo = market_photos().get(identifier)
    if not photo:
        # a page without a sourced photo shows a Ditoman illustration, labelled as such (9 Dec 2026); cards stay text-only
        drawn = f"img/markets-atlas/ill/{identifier.lower()}.webp"
        if not hero or not (ROOT / drawn).is_file():
            return ""
        label = tr(lang, "طرح دیتومان؛ تصویر مستند نیست", "Ditoman illustration; not a documentary image")
        return f'''<figure class="ma-photo ma-hero ma-drawn">
    <img src="{drawn}" width="720" height="480" loading="eager" decoding="async" fetchpriority="high" alt="" />
    <figcaption>{label}</figcaption>
  </figure>'''
    filename = f"img/markets-atlas/{identifier.lower()}.webp"
    caption = photo.get("caption", {}).get(lang, "")
    description = caption or tr(lang, f"عکس {market_name(market, lang)}", f"Photo of {market_name(market, lang)}")
    loading = "eager" if hero or identifier in {"IR-001", "IR-002", "IR-003"} else "lazy"
    priority = ' fetchpriority="high"' if hero or identifier == "IR-001" else ""
    return f'''<figure class="ma-photo{' ma-hero' if hero else ''}">
    <img src="{filename}" width="720" height="480" loading="{loading}" decoding="async"{priority} alt="{e(description)}" />
    <figcaption>{f'<span class="ma-photo-caption">{e(caption)}</span>' if caption else ''}
      <a href="{e(photo["source"])}"><bdi>{e(photo["author"])}</bdi></a> ·
      <a href="{e(photo["license_url"])}"><bdi>{e(photo["license"])}</bdi></a>
      <span class="ma-photo-edit"> · {tr(lang, "برش عکس", "Cropped")}</span>
    </figcaption>
  </figure>'''


def card_highlight(market, lang):
    if market["id"] in CARD_HIGHLIGHTS:
        return localized(lang, CARD_HIGHLIGHTS[market["id"]])
    if lang == "fa":
        sector = readable(market["primary_sector"])
        specific = [part for part in sector.split(" و ") if part != "عمومی"]
        return " و ".join(specific) or sector
    labels = sectors(market)
    return " · ".join(SECTORS[key][1] for key in labels if key != "general" or len(labels) == 1)


def market_card(market, lang):
    details = market["visit_details"]
    highlight = card_highlight(market, lang)
    labels = " ".join(
        text for key in sectors(market) for text in SECTORS[key][:2])
    search = " ".join(str(value or "") for value in (
        market["name_fa"], market["name_en"], market["name_local"], market["slug_en"],
        market["country"], country(market, "en"), market["city"], market["province_or_state"],
        PLACES.get(readable(market["city"])), PLACES.get(readable(market["province_or_state"])),
        market["primary_sector"], labels, highlight))
    coords = market["coordinates"]
    attributes = {
        "id": market["id"], "search": search, "country": market["country"],
        "city": market["city"], "province": market["province_or_state"], "kind": classification(market),
        "sector": " ".join(sectors(market)), "intent": " ".join(market["travel_intent"]),
        "trade": market["business_model_code"], "price": details["price_tier"],
        "tax": details["tax_free"], "bargain": details["bargaining"],
        "lat": coords["lat"], "lng": coords["lng"],
    }
    attrs = " ".join(f'data-{key}="{e(value if value is not None else "")}"' for key, value in attributes.items())
    kind = market["category"] if lang == "fa" else CARD_KINDS_EN[classification(market)]
    photo = market_photo(market, lang)
    card_class = "ma-card ma-card--photo" if photo else "ma-card"
    return f'''<li class="{card_class}" {attrs}>
  {photo}
  <div class="ma-card-content">
    <p class="ma-place">{place(market, lang)}</p>
    <h2><a href="{url(market['route_slug'], lang)}">{e(market_name(market, lang))}</a></h2>
    {native_name(market, lang, compact=True)}
    <p class="ma-type">{e(kind)}</p>
    <p class="ma-sector">{e(highlight)}</p>
  </div>
</li>'''


def unesco_status(row, lang):
    if row["unesco_1668_status"] == "listed_component" and row["unesco_component_id"]:
        return (f'<a class="ma-unesco" href="{e(row["unesco_source"])}">'
                f'{tr(lang, "جزء ثبت‌شدهٔ یونسکو", "UNESCO-listed component")} '
                f'<bdi>{e(row["unesco_component_id"])}</bdi></a>')
    return f'<span class="ma-muted">{tr(lang, "بدون تطبیق در پروندهٔ ۱۶۶۸", "No match in UNESCO property 1668")}</span>'


def heritage_section(caravanserais, markets, lang):
    items = []
    for row in caravanserais:
        match = markets.get(row["market_id"])
        related = (f'<p><a href="{url(match["route_slug"], lang)}">{e(market_name(match, lang))}</a></p>'
                   if match else "")
        display_name = row["unesco_component_name"] if lang == "en" else row["name_fa"]
        name = e(display_name) if display_name else fa_text(row["name_fa"])
        geography = " · ".join(dict.fromkeys((row["province_fa"], row["locality_fa"])))
        items.append(f'''<article class="ma-heritage-card" id="{e(row['id'])}">
  <h3>{name}</h3>
  <p>{fa_text(geography)}</p>
  <p>{unesco_status(row, lang)}</p>
  <dl><dt>{tr(lang, 'مسیر تجاری گزارش‌شده', 'Reported trade route')}</dt>
    <dd>{fa_text(row['reported_historic_trade_route_fa'])}</dd>
    <dt>{tr(lang, 'کاربری گزارش‌شده', 'Reported current use')}</dt>
    <dd>{fa_text(row['reported_current_use_fa'])}</dd></dl>
  {related}
</article>''')
    return f'''<section id="{HERITAGE}" class="ma-heritage">
<h2>{tr(lang, '۲۰ کاروانسرای منتخب', '20 selected caravanserais')}</h2>
<p>{tr(lang, 'نشان یونسکو بر اساس تطبیق جزء در پروندهٔ ۱۶۶۸ است. مسیر تجاری و کاربری از دادهٔ گزارش‌شده آمده‌اند.',
       'UNESCO badges reflect matches within property 1668. Trade routes and uses are source reports in Persian.')}</p>
<div class="ma-heritage-grid">{''.join(items)}</div>
</section>'''


def catalogue(data, lang):
    markets = data["markets"]
    title = atlas_title(lang)
    description = tr(lang,
        "۲۰۰ بازار ایران و جهان را بر اساس کالا، مقصد و خرید عمده یا خرده پیدا کنید.",
        "Find 200 markets in Iran and around the world by product, destination and wholesale or retail trade.")
    deck = tr(lang, "برای خرید، تأمین کالا یا بازدید، بازار مناسب را پیدا کنید.",
              "Find a market for shopping, sourcing or sightseeing.")
    count = tr(lang, "۲۰۰ بازار", "200 markets")
    controls = filters(markets, lang)
    cards = "\n".join(market_card(row, lang) for row in markets)
    heritage = heritage_section(data["caravanserais"], {m["id"]: m for m in markets}, lang)
    body = f'''
<section class="ma-intro">
  <h1>{title}</h1>
  <p>{deck}</p>
  <a href="#{HERITAGE}">{tr(lang, '۲۰ کاروانسرای منتخب', '20 selected caravanserais')} <span aria-hidden="true">↓</span></a>
</section>
<form class="ma-filters" hidden>
  <label class="ma-search"><span>{tr(lang, 'جست‌وجوی بازار یا کالا', 'Search markets or products')}</span>
    <input type="search" name="q" maxlength="160" placeholder="{tr(lang, 'مثلاً مبلمان در تهران', 'For example, furniture in Tehran')}" /></label>
  <details class="ma-refine">
    <summary>{tr(lang, 'فیلترهای بازار', 'Market filters')}</summary>
    <div class="ma-filter-grid">{controls}</div>
    <p class="ma-filter-note">{tr(lang, 'در فیلترهای استرداد مالیات و چانه‌زنی، «نامشخص» موارد تأییدنشده را هم شامل می‌شود.',
                                    'For tax refunds and bargaining, Unknown includes unverified reports.')}</p>
  </details>
  <button type="reset" class="ma-reset">{tr(lang, 'پاک‌کردن فیلترها', 'Clear filters')}</button>
</form>
<section class="ma-results" aria-label="{tr(lang, 'نتیجهٔ جست‌وجو', 'Search results')}">
  <div class="ma-toolbar">
    <p id="ma-count" role="status">{count}</p>
    <div class="ma-view" hidden>
      <button type="button" aria-controls="ma-list" aria-pressed="true" data-view="list">{tr(lang, 'فهرست', 'List')}</button>
      <button type="button" aria-controls="ma-map" aria-pressed="false" data-view="map">{tr(lang, 'نقشه', 'Map')}</button>
    </div>
  </div>
  <p id="ma-empty" hidden>{tr(lang, 'بازاری با این جست‌وجو و فیلترها پیدا نشد.', 'No markets match this search and these filters.')}</p>
  <section id="ma-map" hidden aria-label="{tr(lang, 'نقشهٔ بازارها', 'Market map')}">
    <div class="ma-map-zoom">
      <button type="button" data-zoom="in" aria-label="{tr(lang, 'بزرگ‌نمایی نقشه', 'Zoom in')}">+</button>
      <button type="button" data-zoom="out" aria-label="{tr(lang, 'کوچک‌نمایی نقشه', 'Zoom out')}">−</button>
    </div>
    <svg id="ma-map-svg" viewBox="0 0 720 360" role="group" aria-label="{tr(lang, 'نقاط نتیجه روی نقشه', 'Matching market locations')}">
      <image href="data/iran/markets-atlas-world.svg" width="720" height="360" />
      <g id="ma-pins"></g>
    </svg>
    <div id="ma-map-picked" aria-live="polite"></div>
    <p class="ma-map-credit">{tr(lang, 'نقشهٔ پایه', 'Basemap')} <a href="https://www.naturalearthdata.com/">Natural Earth</a></p>
  </section>
  <ul id="ma-list" class="ma-grid">{cards}</ul>
</section>
{heritage}
'''
    return page(INDEX, lang, title, description, body)


def term(label, value):
    return f"<dt>{e(label)}</dt><dd>{value}</dd>"


def location_fields(market, lang):
    details = market["visit_details"]
    guide = market["visitor_guide"]
    labels = {
        "access_tip": (("مسیر دسترسی", "Getting there"), guide["access_tip"]),
        "nearest_transit": (("حمل‌ونقل نزدیک", "Nearby public transport"), details["nearest_transit"]),
        "nearby_landmark": (("دیدنی نزدیک", "Nearby landmark"), details["nearby_landmark"]),
    }
    assigned = set()
    parts = []
    for name, keys in LOCATIONS.get(market["id"], ()):
        assigned.update(keys)
        rows = "".join(term(localized(lang, labels[key][0]), fa_text(labels[key][1])) for key in keys)
        missing = tr(lang, "جزئیات جداگانه در منبع نیامده است.", "The source gives no separate details.")
        parts.append(f'<section class="ma-location"><h3>{e(localized(lang, name))}</h3>'
                     + (f"<dl>{rows}</dl>" if rows else f"<p>{missing}</p>") + "</section>")
    common = "".join(term(localized(lang, label), fa_text(value))
                     for key, (label, value) in labels.items() if key not in assigned and value)
    if common:
        parts.append(f'<dl class="ma-location-common">{common}</dl>')
    return "".join(parts)


def source_line(data, lang):
    notes = tr(lang, "راهنمای بازدید از منبع گزارش شده و اطلاعات متغیر آن نیازمند تأیید است.",
               "Visit guidance comes from the source. Its Persian text is retained and variable details are unverified.")
    return (f'<p class="ma-provenance">{notes} '
            f'<a href="{e(data["meta"]["visit_details_source"])}">{tr(lang, "منبع راهنمای بازدید", "Visit guidance source")}</a>'
            f' · <a href="{e(data["meta"]["source_url"])}">{tr(lang, "منبع دادهٔ بازار", "Market data source")}</a></p>')


def detail(market, data, lang, heritage):
    details, guide = market["visit_details"], market["visitor_guide"]
    name = market_name(market, lang)
    country_name = readable(market["country"])
    category = localized(lang, KINDS[classification(market)])
    sector = (e(market["primary_sector"]) if lang == "fa" else
              " · ".join(e(SECTORS[key][1]) for key in sectors(market)) + f'<br>{fa_text(market["primary_sector"])}')
    model = localized(lang, MODELS[market["business_model_code"]])
    title = market["seo"]["title_en"] if lang == "en" else f'{name}؛ راهنمای خرید و بازدید'
    description = (market["seo"]["description_en"] if lang == "en" else
                   f'راهنمای خرید و بازدید {name} در {readable(market["city"])}، {country_name}. '
                   f'کالاهای اصلی، {model}، سطح قیمت، مسیر دسترسی و زمان مراجعه.')
    timing = term(tr(lang, "زمان پیشنهادی در راهنمای اولیه", "Suggested visit time"),
                  fa_text(guide["best_season_time"]))
    timing += term(tr(lang, "زمان یا فصل گزارش‌شده در راهنمای خرید", "Reported timing or season"),
                   fa_text(details["peak_time_season"]))
    intent = " · ".join(localized(lang, INTENTS[value]) for value in market["travel_intent"])
    conditions = "".join((
        term(tr(lang, "استرداد مالیات", "Tax refund"), e(status_label(details["tax_free"], lang))),
        term(tr(lang, "چانه‌زنی", "Bargaining"), e(status_label(details["bargaining"], lang))),
        term(tr(lang, "دسترسی ویلچر", "Wheelchair access"), e(status_label(details["accessibility"], lang))),
        term(tr(lang, "غذا یا کافهٔ شاخص", "Food or café"), fa_text(details["signature_food_cafe"])),
    ))
    more = [(("نوع دقیق در منبع", "Specific market type in the source"), market["category"]),
            (("دوره", "Era"), market["era"]),
            (("مقیاس، راسته‌ها و بخش‌ها", "Scale, lanes and sections"), market["scale_or_subunits"]),
            (("ویژگی گزارش‌شده", "Reported distinction"), market["special_status"])]
    info = "".join(term(localized(lang, label), fa_text(value)) for label, value in more if value)
    heritage_links = "".join(
        f'<p><a href="{url(INDEX, lang)}#{e(row["id"])}">{fa_text(row["name_fa"])}</a> · {unesco_status(row, lang)}</p>'
        for row in heritage)
    if market["id"] == "IR-017":
        label = tr(lang, "پروندهٔ بازار تبریز در راهنمای میراث ایران", "Tabriz Bazaar in Iran’s heritage guide")
        heritage_links += f'<p><a href="{url("iran-unesco", lang)}#tabriz-bazaar">{label}</a></p>'
    related = (f'<section class="ma-panel"><h2>{tr(lang, "پیوندهای میراث", "Heritage links")}</h2>'
               f'{heritage_links}</section>' if heritage_links else "")
    coords = market["coordinates"]
    lat, lng = coords["lat"], coords["lng"]
    osm = f"https://www.openstreetmap.org/?mlat={lat}&amp;mlon={lng}#map=16/{lat}/{lng}"
    body = f'''
<section class="ma-intro ma-detail-intro">
  <p class="ma-place">{place(market, lang)} <span aria-hidden="true">·</span> {e(category)}</p>
  <h1>{e(name)}</h1>
  {native_name(market, lang)}
  {f'<p class="ma-lead" lang="en">{e(market["seo"]["description_en"])}</p>' if lang == 'en' else ''}
</section>
{market_photo(market, lang, hero=True)}
<div class="ma-summary">
  <dl><dt>{tr(lang, 'کالای اصلی', 'Main products')}</dt><dd>{sector}</dd></dl>
  <dl><dt>{tr(lang, 'مدل معامله', 'Trade model')}</dt><dd>{e(model)}</dd></dl>
  <dl><dt>{tr(lang, 'سطح قیمت گزارش‌شده', 'Reported price tier')}</dt><dd><bdi>{e(price_label(market, lang))}</bdi></dd></dl>
</div>
{source_line(data, lang)}
<div class="ma-visit-grid">
  <section class="ma-panel">
    <h2>{tr(lang, 'مسیر دسترسی', 'Getting there')}</h2>
    {location_fields(market, lang)}
    <p><a href="{osm}">{tr(lang, 'دیدن نقطهٔ گزارش‌شده روی نقشه', 'Open reported location on map')}</a></p>
  </section>
  <section class="ma-panel">
    <h2>{tr(lang, 'زمان مراجعه', 'When to visit')}</h2>
    <dl>{timing}</dl>
  </section>
</div>
<section class="ma-panel ma-guide">
  <h2>{tr(lang, 'راهنمای بازدید و خرید', 'Visiting and shopping')}</h2>
  <p>{fa_text(guide['visitor_business_tip'])}</p>
  <dl>{term(tr(lang, 'هدف بازدید', 'Visit purpose'), e(intent))}{conditions}</dl>
</section>
<section class="ma-panel ma-guide">
  <h2>{tr(lang, 'دربارهٔ بازار', 'About the market')}</h2>
  <dl>{info}</dl>
</section>
{related}
'''
    image = (f"img/markets-atlas/{market['id'].lower()}.webp" if market["id"] in market_photos()
             else f"img/markets-atlas/ill/{market['id'].lower()}.webp")
    return page(market["route_slug"], lang, title, description, body, market["id"], image)


@lru_cache
def markets_by_route():
    if not SOURCE.is_file():
        return {}
    # Reuse an existing generated route matched by ID, even after a source slug changes.
    old = {}
    for path in ROOT.glob("*.html"):
        if "." in path.stem:
            continue
        with path.open(encoding="utf-8") as file:
            if MARKER not in file.read(512):
                continue
            match = re.search(r'data-atlas-id="((?:IR|GLB)-\d{3})"', file.read())
        if match:
            old[match[1]] = path.stem
    records = {old.get(row["id"], row["slug_en"]):
               {**row, "route_slug": old.get(row["id"], row["slug_en"])}
               for row in source()["markets"]}
    if len(records) != len(source()["markets"]):
        raise ValueError("An existing market URL collides with another market")
    return records


def structured_market(row, lang, address):
    if row["id"] in LOCATIONS:
        kind = "Place"
    else:
        kind = {"mall": "ShoppingCenter", "store": "Store"}.get(classification(row), "Place")
    city, region = (readable(row[key]) for key in ("city", "province_or_state"))
    if lang == "en":
        city, region = PLACES.get(city, city), PLACES.get(region, region)
    return {
        "@type": kind, "@id": address + "#market", "url": address,
        "identifier": row["id"], "name": market_name(row, lang), "alternateName": readable(row["name_local"]),
        "geo": {"@type": "GeoCoordinates", "latitude": row["coordinates"]["lat"],
                "longitude": row["coordinates"]["lng"]},
        "address": {"@type": "PostalAddress", "addressCountry": country(row, lang),
                    "addressLocality": city, "addressRegion": region},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate the source and report coordinate overlaps")
    args = parser.parse_args()
    data = source()
    shared = verify(data)
    photos = market_photos()
    if not photos.keys() <= {market["id"] for market in data["markets"]}:
        raise ValueError("Photo credits reference an unknown market")
    for identifier, credit in photos.items():
        if not (ROOT / f"img/markets-atlas/{identifier.lower()}.webp").is_file():
            raise ValueError(f"{identifier} has photo credits but no local image")
        if not all(credit.get(key) for key in ("author", "license", "license_url", "source")):
            raise ValueError(f"{identifier} has incomplete photo attribution")
    for (lat, lng), ids in shared.items():
        print(f"Shared coordinates {lat}, {lng}: {', '.join(ids)}")
    if args.check:
        print(f"{len(data['markets'])} markets, {len(data['caravanserais'])} caravanserais and all visit fields validated")
        print(f"{data['meta']['unesco_1668_matched_components']} matching UNESCO components")
        print(f"{len(photos)} market photos with attribution")
        return
    records = markets_by_route()
    markets = list(records.values())
    data = {**data, "markets": markets}
    by_market = defaultdict(list)
    for row in data["caravanserais"]:
        by_market[row["market_id"]].append(row)
    rendered = {}
    for lang in ("fa", "en"):
        rendered[url(INDEX, lang)] = catalogue(data, lang)
        for slug, market in records.items():
            rendered[url(slug, lang)] = detail(market, data, lang, by_market[market["id"]])
    for filename in rendered:
        path = ROOT / filename
        if path.exists() and MARKER not in path.read_text(encoding="utf-8"):
            raise ValueError(f"{filename} is owned by an existing site page")
    desk = build_chrome.desks()
    for filename, content in rendered.items():
        path = ROOT / filename
        path.write_text(content, encoding="utf-8")
        build_chrome.fix(path, desk)
        normalized = "\n".join(line.rstrip() for line in path.read_text(encoding="utf-8").splitlines())
        path.write_text(normalized + "\n", encoding="utf-8")
    print(f"Built {len(rendered)} atlas pages in Persian and English")


if __name__ == "__main__":
    main()
