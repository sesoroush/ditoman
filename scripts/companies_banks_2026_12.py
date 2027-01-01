"""Records for the 29 banks and credit institutions in Shaparak report 137 (11 Dec 2026).

Writes data/companies/<slug>.json. Inputs:
  data/iran/shaparak/137/*.csv   card-payment statistics, Aban 1405 (official)
  data/iran/wiki/banks.json      Wikipedia intros and Wikidata claims (scripts/wiki/fetch.py, phase 4)
  data/iran/listed.json          TSETMC symbol, market and value, 26 Aban 1405

Rules: business facts only, each with a public source; no politics, sanctions or claims about people;
ownership only where Wikipedia states it; listed status and market value only from TSETMC (listed.json);
the report's row number (bank_report_id) is not shown; the Central Bank is the regulator, not a commercial bank.
Re-runnable: overwrites only the 29 slugs below.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "companies"
SHP = ROOT / "data" / "iran" / "shaparak" / "137"
CHECKED = {"fa": "۲۰ آذر ۱۴۰۵", "en": "11 December 2026"}
SECTOR = {"id": "banking", "fa": "بانک‌ها و مؤسسات اعتباری", "en": "Banks and credit institutions"}
PERIOD = {"fa": "آبان ۱۴۰۵، گزارش شاپرک", "en": "Aban 1405 (Oct–Nov 2026), Shaparak report"}

FA_D = str.maketrans("0123456789.,-", "۰۱۲۳۴۵۶۷۸۹٫٬−")


def fa(s):
    return str(s).translate(FA_D)


def num(x, d=1):
    """(fa, en) strings for a number with d decimals and thousands separators."""
    s = f"{x:,.{d}f}"
    return fa(s), s


def pct(x, d=2):
    a, b = num(x, d)
    return a + "٪", b + "%"


# report row (1..29) -> slug, in the order of scripts/wiki/banks.json
SLUGS = ["bank-eghtesad-novin", "bank-iran-zamin", "bank-parsian", "bank-pasargad", "bank-tejarat",
         "bank-tosee-taavon", "bank-tosee-saderat", "bank-khavarmianeh", "bank-day", "bank-refah",
         "bank-saman", "bank-sepah", "bank-sarmayeh", "bank-sina", "bank-shahr", "bank-saderat",
         "bank-sanat-madan", "bank-resalat", "bank-mehr-iran", "bank-karafarin", "bank-keshavarzi",
         "bank-gardeshgari", "central-bank-of-iran", "bank-maskan", "bank-iran-venezuela", "bank-mellat",
         "bank-melli", "post-bank-iran", "melal-credit"]
CBI = "central-bank-of-iran"
SYM = {"bank-eghtesad-novin": "ونوین", "bank-parsian": "وپارس", "bank-pasargad": "وپاسار", "bank-tejarat": "وتجارت",
       "bank-khavarmianeh": "وخاور", "bank-day": "دی", "bank-saman": "سامان", "bank-sarmayeh": "سمایه",
       "bank-sina": "وسینا", "bank-shahr": "وشهر", "bank-saderat": "وبصادر", "bank-resalat": "وسالت",
       "bank-karafarin": "وکار", "bank-mellat": "وبملت", "post-bank-iran": "وپست", "melal-credit": "وملل"}
MARKET = {"bourse": ("بورس تهران", "Tehran Stock Exchange"),
          "farabourse": ("فرابورس", "Iran Fara Bourse"),
          "base": ("بازار پایه‌ی فرابورس", "Fara Bourse base market")}

# Curated from the Wikipedia intros in data/iran/wiki/banks.json. src: "fa" / "en" = that Wikipedia, "wd" = Wikidata.
# kind: (fa, en, src); founded: (fa, en, src); owners: (fa, en, src) only where Wikipedia names an institution;
# focus: what the bank does; timeline: [(year fa, year en, text fa, text en, src)].
B = {
    "bank-eghtesad-novin": dict(
        name=("بانک اقتصاد نوین", "EN Bank (Eghtesad Novin)"),
        kind=("بانک خصوصی", "Private bank", "en"),
        founded=("۱۳۸۰ خورشیدی", "2001", "fa"),
        focus=("بانکداری خرد، شرکتی و سرمایه‌گذاری", "Retail, commercial and investment banking", "en"),
        timeline=[("۱۳۸۰", "2001", "آغاز کار با سرمایه‌ی ۲۵۰ میلیارد ریال", "Started with capital of 250 billion rials", "fa")]),
    "bank-iran-zamin": dict(
        name=("بانک ایران زمین", "Iran Zamin Bank"),
        kind=("بانک", "Bank", "fa"),
        founded=("۱۳۸۷ خورشیدی، پس از موافقت اصولی بانک مرکزی", "2008, after Central Bank approval in principle", "fa"),
        timeline=[("۱۳۸۷", "2008", "موافقت اصولی بانک مرکزی با ارتقای مؤسسه‌ی مالی و اعتباری مولی‌الموحدین به بانک",
                   "Central Bank approval in principle to upgrade the Mowla al-Movahedin credit institution to a bank", "fa")]),
    "bank-parsian": dict(
        name=("بانک پارسیان", "Parsian Bank"),
        kind=("بانک خصوصی", "Private bank", "fa"),
        founded=("۱۳۸۰ خورشیدی", "2001 (Iranian year 1380)", "fa"),
        focus=("بانکداری، و به گفته‌ی ویکی‌پدیا خدمات بیمه و اجاره‌ی خودرو", "Banking, and according to Wikipedia insurance and car-rental services", "en")),
    "bank-pasargad": dict(
        name=("بانک پاسارگاد", "Bank Pasargad"),
        kind=("بانک خصوصی", "Private bank", "fa"),
        founded=("۱۳۸۴ خورشیدی", "2005", "fa"),
        focus=("بانکداری خرد، شرکتی و سرمایه‌گذاری", "Retail, commercial and investment banking", "en")),
    "bank-tejarat": dict(
        name=("بانک تجارت", "Bank Tejarat"),
        kind=("بانک تجاری", "Commercial bank", "en"),
        founded=("۱۳۵۸ خورشیدی، از ادغام چند بانک", "1979, by merging several banks", "en"),
        timeline=[("۱۳۵۸", "1979", "تشکیل از ادغام چند مؤسسه، از جمله بانک بازرگانی", "Formed by merging several institutions, including Bank Bazargani", "en")]),
    "bank-tosee-taavon": dict(
        name=("بانک توسعه تعاون", "Tose'e Ta'avon Bank (Cooperative Development Bank)"),
        kind=("بانک دولتی، زیرمجموعه‌ی وزارت تعاون، کار و رفاه اجتماعی", "State bank under the Ministry of Cooperatives, Labour and Social Welfare", "fa"),
        founded=("۱۳۸۸ خورشیدی (تبدیل از صندوق تعاون کشور)", "2009 (converted from the national Cooperative Fund)", "fa"),
        timeline=[("۱۳۸۸", "2009", "تبدیل صندوق تعاون کشور به بانک توسعه تعاون", "The national Cooperative Fund became the Cooperative Development Bank", "fa")]),
    "bank-tosee-saderat": dict(
        name=("بانک توسعه صادرات ایران", "Export Development Bank of Iran"),
        kind=("بانک دولتی و توسعه‌ای، تخصصی در تأمین مالی صادرات", "State-owned policy bank for export finance", "en"),
        founded=("۱۹ تیر ۱۳۷۰", "10 July 1991", "fa"),
        focus=("تسهیلات تجاری، بانکداری خرد و شرکتی، مدیریت سرمایه‌گذاری و کارگزاری", "Trade finance, retail and corporate banking, investment management and brokerage", "fa")),
    "bank-khavarmianeh": dict(
        name=("بانک خاورمیانه", "Middle East Bank"),
        kind=("بانک خصوصی", "Private bank", "fa"),
        founded=("۱۳۹۱ خورشیدی", "2012", "fa")),
    "bank-day": dict(
        name=("بانک دی", "Bank Day"),
        kind=("بانک غیردولتی، شرکت سهامی عام", "Non-state bank, public joint-stock company", "fa"),
        founded=("۱۳۸۹ خورشیدی", "2010", "fa")),
    "bank-refah": dict(
        name=("بانک رفاه کارگران", "Refah Kargaran Bank"),
        kind=("بانک تجاری خرد", "Retail commercial bank", "en"),
        founded=("۱۳۳۹ (آغاز کار: ۶ فروردین ۱۳۴۰)", "1960 (operations from 26 March 1961)", "fa"),
        owners=("سازمان تأمین اجتماعی", "Social Security Organization of Iran", "en"),
        focus=("بانکداری خرد، شرکتی و سرمایه‌گذاری، کارت اعتباری و وام مسکن", "Retail, corporate and investment banking, credit cards and mortgages", "fa")),
    "bank-saman": dict(
        name=("بانک سامان", "Saman Bank"),
        kind=("بانک خصوصی", "Private bank", "en"),
        founded=("۱۳۸۱ خورشیدی", "2002", "wd"),
        focus=("بانکداری اختصاصی و شرکتی، کارت اعتباری، مدیریت سرمایه‌گذاری و بیمه", "Private and corporate banking, credit cards, investment management and insurance", "fa")),
    "bank-sepah": dict(
        name=("بانک سپه", "Bank Sepah"),
        kind=("بانک دولتی (سهام کاملاً در اختیار دولت)", "State bank (wholly government-owned)", "fa"),
        founded=("۱۳۰۴ خورشیدی، نخستین بانک ایرانی", "1925, the first modern Iranian-owned bank", "en"),
        owners=("دولت ایران", "Government of Iran", "fa"),
        timeline=[("۱۳۹۹", "2021", "بانک‌های حکمت ایرانیان، قوامین، مهر اقتصاد، کوثر و انصار در بانک سپه ادغام شدند؛ آمار شاپرک از بهمن ۱۳۹۹ زیر نام سپه است",
                   "Hekmat Iranian, Ghavamin, Mehr Eqtesad, Kowsar and Ansar banks were merged into Bank Sepah; Shaparak counts them under Sepah from Bahman 1399", "shp")]),
    "bank-sarmayeh": dict(
        name=("بانک سرمایه", "Sarmayeh Bank"),
        kind=("بانک خصوصی", "Private bank", "fa"),
        founded=("دی ۱۳۸۴", "December 2005", "fa"),
        owners=("اکثریت سهام: صندوق ذخیره‌ی فرهنگیان", "Majority shareholder: the Teachers' Reserve Fund", "fa")),
    "bank-sina": dict(
        name=("بانک سینا", "Sina Bank"),
        kind=("بانک خصوصی", "Private bank", "en"),
        founded=("۱۳۶۴ خورشیدی", "1985", "fa"),
        owners=("سهامداران عمده: بنیاد مستضعفان و صندوق توسعه‌ی ملی", "Major shareholders: Bonyad Mostazafan and the National Development Fund", "fa"),
        timeline=[("۱۳۶۴", "1985", "تأسیس از دارایی‌های مؤسسه‌ی مالی و اعتباری بنیاد", "Founded from the assets of the Bonyad credit institution", "fa"),
                  ("۱۳۸۷", "2008", "واگذاری بخشی از سهام در بورس تهران", "Part of the shares sold on the Tehran exchange", "fa")]),
    "bank-shahr": dict(
        name=("بانک شهر", "Bank Shahr"),
        kind=("بانک خصوصی", "Private bank", "fa"),
        founded=("۲۱ بهمن ۱۳۸۷ (آغاز رسمی)", "9 February 2009 (official start)", "en"),
        owners=("بنیان‌گذار: شهرداری تهران؛ سهام عمدتاً در اختیار شهرداری‌ها", "Founded by Tehran Municipality; shares held mainly by municipalities", "fa"),
        timeline=[("پیش از ۱۳۸۷", "Before 2009", "فعالیت با نام‌های تعاونی هنروران شهر و تعاونی اعتباری شهر", "Operated as the Honarvaran Shahr and Shahr credit cooperatives", "fa")]),
    "bank-saderat": dict(
        name=("بانک صادرات ایران", "Bank Saderat Iran"),
        kind=("بانک تجاری", "Commercial bank", "fa"),
        founded=("۱۵ شهریور ۱۳۳۱", "6 September 1952", "fa"),
        timeline=[("۱۳۳۱", "1952", "آغاز کار در تهران", "Started in Tehran", "fa"),
                  ("پس از ۱۳۵۷", "After 1979", "دولتی شد؛ بعدها بخشی از سهام در بورس واگذار شد", "Became state-owned; part of its shares was later sold on the exchange", "fa")]),
    "bank-sanat-madan": dict(
        name=("بانک صنعت و معدن", "Bank of Industry and Mine"),
        kind=("بانک دولتی و تخصصی", "State-owned specialised bank", "en"),
        founded=("۲ مهر ۱۳۵۸، از ادغام چند نهاد", "24 September 1979, by merger", "fa"),
        focus=("تأمین مالی صنعت و معدن", "Finance for industry and mining", "en"),
        timeline=[("۱۳۵۸", "1979", "تشکیل از ادغام بانک اعتبارات صنعتی، بانک توسعه‌ی صنعتی و معدنی ایران، بانک توسعه و سرمایه‌گذاری ایران، شرکت سرمایه‌گذاری بانک‌های ایران، صندوق ضمانت صنعتی و صندوق معادن",
                   "Formed by merging the Industrial Credit Bank, the Industrial and Mining Development Bank of Iran, the Development and Investment Bank of Iran, the Iranian banks' investment company, the Industrial Guarantee Fund and the Mines Fund", "fa")]),
    "bank-resalat": dict(
        name=("بانک قرض‌الحسنه رسالت", "Resalat Gharz-al-Hasaneh Bank"),
        kind=("بانک قرض‌الحسنه با مجوز بانک مرکزی", "Interest-free (gharz-al-hasaneh) bank licensed by the Central Bank", "fa"),
        focus=("وام قرض‌الحسنه؛ افتتاح حساب و صدور کارت به‌صورت غیرحضوری", "Interest-free loans; accounts and cards opened entirely online", "fa")),
    "bank-mehr-iran": dict(
        name=("بانک قرض‌الحسنه مهر ایران", "Mehr Iran Gharz-al-Hasaneh Bank"),
        kind=("بانک دولتی قرض‌الحسنه", "State interest-free (gharz-al-hasaneh) bank", "fa"),
        founded=("۲۲ آذر ۱۳۸۶", "13 December 2007", "fa"),
        timeline=[("۱۳۸۶", "2007", "افتتاح با سرمایه‌ی اولیه‌ی ۱۵ هزار میلیارد ریال و مشارکت بانک‌های دولتی", "Opened with initial capital of 15,000 billion rials, with state banks taking part", "fa")]),
    "bank-karafarin": dict(
        name=("بانک کارآفرین", "Karafarin Bank"),
        kind=("بانک خصوصی", "Private bank", "fa"),
        founded=("۵ آذر ۱۳۷۹ (بانک)؛ ۱۸ آذر ۱۳۷۸ (شرکت اعتباری)", "26 November 2000 as a bank; 9 December 1999 as a credit company", "fa"),
        timeline=[("۱۳۷۸", "1999", "آغاز کار به‌عنوان شرکت اعتباری کارآفرینان", "Started as the Karafarinan credit company", "fa"),
                  ("۱۳۷۹", "2000", "آغاز کار رسمی به‌عنوان بانک خصوصی", "Began operating as a private bank", "fa"),
                  ("۱۳۸۲", "2003", "پذیرش سهام در بورس تهران (۱۴ مرداد)", "Shares admitted to the Tehran exchange (5 August)", "fa")]),
    "bank-keshavarzi": dict(
        name=("بانک کشاورزی", "Bank Keshavarzi (Agribank)"),
        kind=("بانک دولتی و تخصصی", "State-owned specialised bank", "fa"),
        founded=("۱۳۱۲ خورشیدی", "1933", "fa"),
        focus=("تأمین مالی و خدمات بانکی برای کشاورزی", "Finance and banking for agriculture", "fa")),
    "bank-gardeshgari": dict(
        name=("بانک گردشگری", "Tourism Bank"),
        kind=("بانک خصوصی با تمرکز بر گردشگری", "Private bank focused on tourism", "fa"),
        founded=("۱۳۸۹ خورشیدی", "2010", "en")),
    CBI: dict(
        name=("بانک مرکزی جمهوری اسلامی ایران", "Central Bank of the Islamic Republic of Iran"),
        kind=("بانک مرکزی و نهاد ناظر؛ بانک تجاری نیست", "Central bank and regulator; not a commercial bank", "fa"),
        founded=("۱۸ مرداد ۱۳۳۹", "9 August 1960", "fa"),
        focus=("سیاست پولی و اعتباری، نظارت بر بانک‌ها، انتشار اسکناس و سکه", "Monetary and credit policy, bank supervision, issuing notes and coins", "fa")),
    "bank-maskan": dict(
        name=("بانک مسکن", "Bank Maskan (Housing Bank)"),
        kind=("بانک دولتی", "State bank", "fa"),
        founded=("۱۳۱۷ خورشیدی", "1938", "wd"),
        focus=("تسهیلات مسکن، بانکداری خرد و سرمایه‌گذاری", "Housing finance, retail and investment banking", "fa"),
        timeline=[("پیشینه", "History", "نام پیشین: بانک رهنی", "Former name: Rahni (mortgage) bank", "fa")]),
    "bank-iran-venezuela": dict(
        name=("بانک مشترک ایران و ونزوئلا", "Iran-Venezuela Bi-National Bank"),
        kind=("بانک مشترک دوملیتی", "Bi-national joint bank", "en"),
        founded=("۱۳۸۸ خورشیدی", "1388 in the Iranian calendar (2009/10)", "fa"),
        focus=("تسهیل روابط اقتصادی ایران و ونزوئلا", "Financing trade between Iran and Venezuela", "fa")),
    "bank-mellat": dict(
        name=("بانک ملت", "Bank Mellat"),
        kind=("بانک تجاری", "Commercial bank", "fa"),
        founded=("۱۳۵۹ خورشیدی، از ادغام ده بانک", "1980, by merging ten banks", "en"),
        timeline=[("۱۳۵۹", "1980", "تشکیل از ادغام ده بانک خصوصی پیش از ۱۳۵۷ با سرمایه‌ی پرداخت‌شده‌ی ۳۳٫۵ میلیارد ریال",
                   "Formed from ten pre-1979 private banks with paid-in capital of 33.5 billion rials", "en"),
                  ("۱۳۸۶", "2007", "آغاز روند واگذاری سهام دولت", "Government began selling down its stake", "en")]),
    "bank-melli": dict(
        name=("بانک ملی ایران", "Bank Melli Iran"),
        kind=("بانک دولتی", "State bank", "fa"),
        founded=("۱۳۰۷ خورشیدی", "1928", "fa"),
        timeline=[("۱۳۰۷", "1928", "تأسیس؛ تا ۱۳۳۹ وظیفه‌ی بانک مرکزی را هم داشت", "Founded; served as the central bank until 1960", "en"),
                  ("۱۴۰۲", "2024", "مؤسسه‌ی اعتباری نور در بانک ملی ادغام شد؛ آمار شاپرک از بهمن ۱۴۰۲ زیر نام ملی است",
                   "Noor Credit Institution was merged into Bank Melli; Shaparak counts it under Melli from Bahman 1402", "shp"),
                  ("۱۴۰۴", "2025", "آمار بانک آینده از آبان ۱۴۰۴ در بانک ملی تجمیع شد", "Ayandeh Bank's figures are counted under Bank Melli from Aban 1404", "shp")]),
    "post-bank-iran": dict(
        name=("پست بانک ایران", "Post Bank of Iran"),
        kind=("بانک دولتی", "State bank", "fa"),
        founded=("دی ۱۳۷۵ (آغاز رسمی)", "December 1996 (official start)", "fa"),
        focus=("خدمات بانکی شهری و روستایی و اقتصاد دیجیتال؛ باجه‌های روستایی را بخش خصوصی با مجوز اداره می‌کند",
               "Urban and rural banking and the digital economy; rural counters are run by licensed private operators", "fa")),
    "melal-credit": dict(
        name=("مؤسسه اعتباری ملل", "Melal Credit Institution"),
        kind=("مؤسسه‌ی اعتباری خصوصی با مجوز بانک مرکزی", "Private credit institution licensed by the Central Bank", "fa"),
        timeline=[("۱۳۹۵", "2016", "تغییر نام از مؤسسه‌ی اعتباری عسکریه به ملل (تیر ۱۳۹۵)", "Renamed from Askariyeh Credit Institution to Melal (July 2016)", "fa")]),
}

# Group ties with a source: Wikidata subsidiaries, and company records that already document the tie.
GROUP = {
    "bank-mellat": [("behpardakht-mellat.html", ("به‌پرداخت ملت", "Behpardakht Mellat"),
                     ("شرکت پرداخت الکترونیک زیرمجموعه‌ی بانک ملت (به نقل از پرونده‌ی آن)", "E-payment subsidiary of Bank Mellat (as documented in its record)"), None)],
    "bank-parsian": [("parsian-ecommerce.html", ("تجارت الکترونیک پارسیان", "Parsian e-Commerce"),
                      ("شرکت پرداخت زیرمجموعه‌ی بانک پارسیان (به نقل از پرونده‌ی آن)", "Payment subsidiary of Parsian Bank (as documented in its record)"), None)],
}


def rows(name):
    with open(SHP / name, encoding="utf-8-sig") as f:
        return {int(r["bank_report_id"]): r for r in csv.DictReader(f)}


def main():
    share = rows("bank_transaction_share.csv")
    cards = rows("bank_issuer_card_type_market_share.csv")
    turn = rows("bank_turnover_netflow.csv")
    mix = rows("bank_own_channel_value_mix.csv")
    wiki = json.load(open(ROOT / "data/iran/wiki/banks.json", encoding="utf-8"))
    labels = wiki["labels"]
    listed = {c["sym"]: c for c in json.load(open(ROOT / "data/iran/listed.json", encoding="utf-8"))["companies"]}
    assert len(SLUGS) == 29 and set(B) == set(SLUGS) and all(len(d) == 29 for d in (share, cards, turn, mix))
    by_turn = sorted(turn, key=lambda i: -float(turn[i]["turnover_billion_rial"]))
    rank = {i: by_turn.index(i) + 1 for i in turn}

    for i, slug in enumerate(SLUGS, 1):
        b, w = B[slug], wiki["banks"][slug]
        wd = (w.get("wikidata") or {})
        claims = wd.get("claims", {})
        srcs, sid = [], {}

        def add(key, fa_t, en_t, url):
            if key not in sid:
                sid[key] = len(srcs) + 1
                srcs.append({"id": sid[key], "title": fa_t, "title_en": en_t, "url": url})
            return sid[key]

        add("shp", "شاپرک: گزارش اقتصادی شماره‌ی ۱۳۷، آبان ۱۴۰۵ (فصل ۵، آمار بانک‌ها)",
            "Shaparak economic report no. 137, Aban 1405 (chapter 5, bank statistics)", "https://www.shaparak.ir/")
        if w.get("fa"):
            add("fa", f"ویکی‌پدیای فارسی: {w['fa']['title']}", f"Persian Wikipedia: {w['fa']['title']}", w["fa"]["url"])
        if w.get("en"):
            add("en", f"ویکی‌پدیای انگلیسی: {w['en']['title']}", f"English Wikipedia: {w['en']['title']}", w["en"]["url"])
        if wd.get("id"):
            add("wd", f"ویکی‌داده: {wd['id']}", f"Wikidata: {wd['id']}", f"https://www.wikidata.org/wiki/{wd['id']}")
        S = lambda k: [sid[k]] if k in sid else [sid["fa"] if "fa" in sid else sid["shp"]]

        def F(lf, le, vf, ve, src):
            return {"label": {"fa": lf, "en": le}, "value": {"fa": vf, "en": ve}, "src": src}

        facts = [F("نوع", "Type", b["kind"][0], b["kind"][1], S(b["kind"][2]))]
        if b.get("founded"):
            facts.append(F("تأسیس", "Founded", b["founded"][0], b["founded"][1], S(b["founded"][2])))
        hq = [labels.get(x["v"].get("id"), {}) for x in claims.get("P159", []) if isinstance(x.get("v"), dict)]
        if hq and "wd" in sid:
            hf, he = hq[0].get("fa") or "تهران", hq[0].get("en") or "Tehran"
            if he != "Tehran":
                hf, he = f"تهران، {hf}", f"{he}, Tehran"
            facts.append(F("دفتر مرکزی", "Headquarters", hf, he, S("wd")))
        if b.get("owners"):
            facts.append(F("مالکیت", "Ownership", b["owners"][0], b["owners"][1], S(b["owners"][2])))
        if b.get("focus"):
            facts.append(F("فعالیت", "Business", b["focus"][0], b["focus"][1], S(b["focus"][2])))
        web = [x["v"] for x in claims.get("P856", []) if isinstance(x.get("v"), str)]
        if web and "wd" in sid:
            facts.append(F("وب‌سایت", "Website", web[0], web[0], S("wd")))

        sym = SYM.get(slug)
        if sym:
            L = listed[sym]
            tse = add("tse", "TSETMC: داده‌ی بازار، ۲۶ آبان ۱۴۰۵", "TSETMC market data, 17 November 2026", "https://www.tsetmc.com/")
            m = MARKET[L["market"]]
            facts.append(F("نماد بورسی", "Ticker", f"{sym} ({m[0]})", f"{sym} ({m[1]})", [tse]))
            mf, me = num(L["mcap"] / 1000, 1)
            note_f = "؛ آخرین ارزش ثبت‌شده، نماد در آن تاریخ معامله نداشت" if L.get("stale") else ""
            note_e = "; last recorded value, the stock was not trading on that date" if L.get("stale") else ""
            facts.append(F("ارزش بازار", "Market value", f"{mf} هزار میلیارد تومان (۲۶ آبان ۱۴۰۵){note_f}",
                           f"{me} trillion toman (17 Nov 2026){note_e}", [tse]))

        s, c, tn, mx = share[i], cards[i], turn[i], mix[i]
        shp = [sid["shp"]]
        av, iv = float(s["acquired_value_share"]), float(s["issued_value_share"])
        facts.append(F("سهم از مبلغ تراکنش‌های کارتی", "Share of card-payment value",
                       f"پذیرندگی {pct(av)[0]}، صدور کارت {pct(iv)[0]} (آبان ۱۴۰۵)",
                       f"{pct(av)[1]} as acquirer, {pct(iv)[1]} as card issuer (Aban 1405)", shp))
        facts.append(F("سهم صادرکننده به تفکیک نوع کارت", "Issuer share by card type",
                       f"اعتباری {pct(float(c['credit']))[0]}، برداشت {pct(float(c['debit']))[0]}، هدیه {pct(float(c['gift']))[0]}",
                       f"credit {pct(float(c['credit']))[1]}, debit {pct(float(c['debit']))[1]}, gift {pct(float(c['gift']))[1]}", shp))

        to = float(tn["turnover_billion_rial"]) / 10000
        net = float(tn["net_value_billion_rial"]) / 10000
        tf, te = num(to, 1)
        nf, ne = num(abs(net), 1)
        record = [
            {"value": {"fa": f"{tf} همت", "en": f"{te} trillion toman"},
             "label": {"fa": f"گردش کارتی (صدور + پذیرندگی)؛ رتبه‌ی {fa(rank[i])} از ۲۹ ردیف جدول شاپرک",
                       "en": f"card turnover (issuing + acquiring); rank {rank[i]} of 29 rows in Shaparak's table"},
             "when": PERIOD, "evidence": "official", "src": shp},
            {"value": {"fa": ("+" if net >= 0 else "−") + f"{nf} همت", "en": ("+" if net >= 0 else "−") + f"{ne} trillion toman"},
             "label": {"fa": "خالص جریان: مبلغ پذیرندگی منهای مبلغ کارت‌های صادرشده؛ مثبت یعنی پرداخت کارتی پول بیشتری به حساب‌های این بانک آورده تا از آن برده",
                       "en": "net flow: acquired value minus issued value; positive means card payments brought more money into this bank's accounts than its own cards paid out"},
             "when": PERIOD, "evidence": "official", "src": shp},
            {"value": {"fa": pct(float(mx["pos"]), 1)[0], "en": pct(float(mx["pos"]), 1)[1]},
             "label": {"fa": f"سهم کارت‌خوان از مبلغ تراکنش‌های خود بانک؛ اینترنت {pct(float(mx['internet']), 1)[0]}، موبایل {pct(float(mx['mobile']), 1)[0]}، USSD {pct(float(mx['ussd']), 1)[0]}",
                       "en": f"card terminals' share of the bank's own payment value; internet {pct(float(mx['internet']), 1)[1]}, mobile {pct(float(mx['mobile']), 1)[1]}, USSD {pct(float(mx['ussd']), 1)[1]}"},
             "when": PERIOD, "evidence": "official", "src": shp},
        ]

        timeline = [{"year": {"fa": a, "en": bb}, "text": {"fa": cc, "en": d}, "src": S(k) if k != "shp" else shp}
                    for a, bb, cc, d, k in b.get("timeline", [])]

        related = [{"href": "shaparak.html", "name": {"fa": "شاپرک", "en": "Shaparak"},
                    "note": {"fa": "شبکه‌ی پرداخت کارتی کشور؛ آمار این پرونده از گزارش آن است", "en": "Iran's card-payment switch; this record's payment figures come from its report"}},
                   {"href": "iran-technology.html#banks", "name": {"fa": "جدول ۲۹ بانک در شاپرک", "en": "The 29 banks in Shaparak's figures"},
                    "note": {"fa": "مقایسه‌ی همه‌ی بانک‌ها در اطلس فناوری", "en": "All banks compared in the technology atlas"}},
                   {"href": "shaparak-iran-card-payments-aban-1405.html", "name": {"fa": "گزارش پرداخت کارتی آبان ۱۴۰۵", "en": "Card payments, Aban 1405"},
                    "note": {"fa": "روایت دیتومان از گزارش ۱۳۷ شاپرک", "en": "Ditoman's read of Shaparak report 137"}}]
        for href, nm, note, _ in GROUP.get(slug, []):
            related.insert(0, {"href": href, "name": {"fa": nm[0], "en": nm[1]}, "note": {"fa": note[0], "en": note[1]}})
        n_group = len(GROUP.get(slug, []))
        for x in claims.get("P355", []):
            q = x["v"].get("id") if isinstance(x.get("v"), dict) else None
            sb = labels.get(q, {})
            if sb.get("en"):
                related.insert(n_group, {"href": f"https://www.wikidata.org/wiki/{q}", "name": {"fa": sb.get("fa") or sb["en"], "en": sb["en"]},
                                         "note": {"fa": "زیرمجموعه به گفته‌ی ویکی‌داده", "en": "Subsidiary, according to Wikidata"}, "src": S("wd")})
        if slug == "bank-melli":
            related.insert(0, {"href": "iran-technology.html#banks", "name": {"fa": "بانک آینده و مؤسسه‌ی اعتباری نور", "en": "Ayandeh Bank and Noor Credit Institution"},
                               "note": {"fa": "در آمار شاپرک زیر نام بانک ملی آمده‌اند", "en": "Counted under Bank Melli in Shaparak's figures"}, "src": shp})
        if slug == "bank-sepah":
            related.insert(0, {"href": "iran-technology.html#banks", "name": {"fa": "حکمت ایرانیان، قوامین، مهر اقتصاد، کوثر و انصار", "en": "Hekmat Iranian, Ghavamin, Mehr Eqtesad, Kowsar and Ansar"},
                               "note": {"fa": "بانک‌های ادغام‌شده در سپه؛ در آمار شاپرک زیر نام سپه آمده‌اند", "en": "Banks merged into Sepah; counted under Sepah in Shaparak's figures"}, "src": shp})
        if slug != CBI:
            related.append({"href": "central-bank-of-iran.html", "name": {"fa": "بانک مرکزی", "en": "Central Bank of Iran"},
                            "note": {"fa": "ناظر بانکی و صادرکننده‌ی مجوز", "en": "Bank regulator and licensing authority"}})

        nm = b["name"]
        kind = b["kind"]
        if slug == CBI:
            tag = ("بانک مرکزی و ناظر شبکه‌ی بانکی؛ در آمار پرداخت کارتی هم حضور دارد", "The central bank and banking regulator; also appears in card-payment statistics")
        else:
            tag = (f"{kind[0]}؛ {pct(av)[0]} از مبلغ پذیرندگی کارتی در آبان ۱۴۰۵", f"{kind[1]}; {pct(av)[1]} of card-acquiring value in Aban 1405")
        first_f = f"{nm[0]}: {kind[0]}" + (f"؛ تأسیس {b['founded'][0]}" if b.get("founded") else "") + "."
        first_e = f"{nm[1]}: {kind[1]}" + (f"; founded {b['founded'][1]}" if b.get("founded") else "") + "."
        sum_f = (first_f + f" در گزارش آبان ۱۴۰۵ شاپرک، گردش کارتی آن {tf} همت (رتبه‌ی {fa(rank[i])} در جدول ۲۹ ردیفی) و سهمش از مبلغ پذیرندگی {pct(av)[0]} بوده است."
                 + (f" سهام آن با نماد «{sym}» معامله می‌شود." if sym else ""))
        sum_e = (first_e + f" In Shaparak's Aban 1405 report its card turnover was {te} trillion toman (rank {rank[i]} in the 29-row table) and its share of acquiring value {pct(av)[1]}."
                 + (f" Its shares trade under the ticker {sym}." if sym else ""))
        summary_src = sorted({sid["shp"]} | set(S(kind[2])) | ({sid["tse"]} if sym else set()))

        unconf = {"fa": ["دارایی‌ها، سپرده‌ها و تسهیلات از صورت‌های مالی رسمی (کدال)", "سود و درآمد سال مالی اخیر", "تعداد شعبه‌ها و کارکنان در تاریخ مشخص"],
                  "en": ["Assets, deposits and loans from official statements (Codal)", "Latest annual income and profit", "Branch and staff counts at a stated date"]}
        if not sym and slug != CBI:
            unconf["fa"].append("وضعیت بورسی (در داده‌ی TSETMC دیتومان نیامده است)")
            unconf["en"].append("Exchange listing (not in Ditoman's TSETMC data)")

        rec = {
            "slug": slug, "status": "published", "last_checked": CHECKED,
            "sector": SECTOR, "branch": "technology", "sub": "finance",
            "name": {"fa": nm[0], "en": nm[1]}, "tagline": {"fa": tag[0], "en": tag[1]},
            "facts": facts, "summary": {"fa": sum_f, "en": sum_e}, "summary_src": summary_src,
            "photos": {"main": {"file": None, "art": "office", "alt": {"fa": "تصویرسازی", "en": "Illustration"}}},
            "record": record, "related": related,
            "unconfirmed": unconf,
            "disclosure": {"fa": "این پرونده از گزارش رسمی شاپرک، ویکی‌پدیا، ویکی‌داده و داده‌ی بازار TSETMC ساخته شده و بانک آن را بازبینی نکرده است. آمار پرداخت فقط پرداخت کارتی شبکه‌ی شاپرک است، نه کل عملیات بانک. هر عدد کنار منبع و تاریخش آمده است.",
                           "en": "This record is built from Shaparak's official report, Wikipedia, Wikidata and TSETMC market data, and was not reviewed by the bank. Payment figures cover card payments on the Shaparak network only, not the bank's whole business. Each figure sits next to its source and date."},
            "sources": srcs,
        }
        if timeline:
            rec["timeline"] = [{"year": x["year"], "text": x["text"]} for x in timeline]
            rec["timeline_src"] = sorted({s for x in timeline for s in x["src"]})
        old = OUT / f"{slug}.json"
        if old.exists():   # keep pictures added later by apply_bank_images.py
            prev = json.loads(old.read_text(encoding="utf-8"))
            for k in ("photos", "logo", "logo_fa_only", "logo_credit"):
                if k in prev:
                    rec[k] = prev[k]
        (OUT / f"{slug}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", len(SLUGS), "bank records")


if __name__ == "__main__":
    main()
