"""Twenty new company records (5 Dec 2026, growth plan with ChatGPT).

Writes data/companies/<slug>.json. Business facts only, each with a public source;
no politics, no claims about people, no unconfirmed figures stated as fact.
Run once; the records are then edited by hand like every other record.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "companies"
CHECKED = {"fa": "۱۴ آذر ۱۴۰۵", "en": "5 December 2026"}

SECT = {
    "tech": ({"id": "knowledge", "fa": "شرکت‌های دانش‌بنیان و فناور", "en": "Knowledge-based and technology companies"}, "technology"),
    "auto": ({"id": "auto", "fa": "خودروسازی", "en": "Carmakers"}, "industry"),
    "mining": ({"id": "mining", "fa": "معدن، فولاد و مس", "en": "Mining, steel and copper"}, "resources"),
    "equipment": ({"id": "equipment", "fa": "تجهیزات صنعتی", "en": "Industrial equipment"}, "industry"),
    "pharma": ({"id": "pharma", "fa": "دارو", "en": "Pharmaceuticals"}, "industry"),
}

DISC = {
    "fa": "این پرونده بر پایه‌ی منابع عمومی نوشته شده و شرکت پیش از انتشار آن را بازبینی نکرده است. هر عدد کنار منبع و سالش آمده؛ عددهای قدیمی را با گزارش تازه‌ی شرکت به‌روز می‌کنیم.",
    "en": "This record is based on public sources and was not reviewed by the company before publication. Each figure sits next to its source and year; older figures will be updated from the company's latest reports.",
}
OPEN = {
    "fa": ["ارقام مالی تازه (فروش و سود) از صورت‌های مالی رسمی", "تعداد کارکنان و آمار تازه‌ی عملیات"],
    "en": ["Current financial figures (sales and profit) from official statements", "Current headcount and operating figures"],
}


def F(fa_l, en_l, fa_v, en_v, src=(1,)):
    return {"label": {"fa": fa_l, "en": en_l}, "value": {"fa": fa_v, "en": en_v}, "src": list(src)}


def S(i, fa, en, url):
    return {"id": i, "title": fa, "title_en": en, "url": url}


def rec(slug, sect, sub, name, tagline, facts, summary, sources, art="office", timeline=None, summary_src=(1,)):
    s, branch = SECT[sect]
    r = {
        "slug": slug, "status": "published", "last_checked": CHECKED,
        "sector": s, "branch": branch, "sub": sub,
        "name": {"fa": name[0], "en": name[1]},
        "tagline": {"fa": tagline[0], "en": tagline[1]},
        "facts": facts,
        "summary": {"fa": summary[0], "en": summary[1]}, "summary_src": list(summary_src),
        "photos": {"main": {"file": None, "art": art, "alt": {"fa": "تصویرسازی", "en": "Illustration"}}},
        "unconfirmed": OPEN, "disclosure": DISC, "sources": sources,
    }
    if timeline:
        r["timeline"] = [{"year": {"fa": a, "en": b}, "text": {"fa": c, "en": d}} for a, b, c, d in timeline]
        r["timeline_src"] = [1]
    return r


WIKI = lambda i, page, fa: S(i, f"ویکی‌پدیا (انگلیسی): {fa}", f"Wikipedia: {fa}", f"https://en.wikipedia.org/wiki/{page}")

R = [
    rec("alibaba-travel", "tech", "platforms", ("علی‌بابا", "Alibaba Travels"),
        ("بلیت هواپیما، قطار، اتوبوس، هتل و تور در یک اپ؛ از ۲۰۱۴", "Flights, trains, buses, hotels and tours in one app; since 2014"),
        [F("تأسیس", "Founded", "۲۰۱۴ میلادی", "2014"), F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("خدمات", "Services", "بلیت هواپیما، قطار و اتوبوس، هتل، تور و اجاره‌ی خودرو", "Flight, train and bus tickets, hotels, tours and car rental"),
         F("اندازه‌ی تیم", "Team size", "۵۰۰ تا ۱٬۰۰۰ نفر", "500 to 1,000 people")],
        ("علی‌بابا آژانس سفر آنلاین ایرانی است که از ۲۰۱۴ در تهران کار می‌کند. خرید بلیت هواپیما، قطار و اتوبوس، رزرو هتل، تور و اجاره‌ی خودرو را در یک وب‌سایت و اپلیکیشن جمع کرده و از نمونه‌های شناخته‌شده‌ی تبدیل یک صنعت سنتی به خدمت دیجیتال در ایران است.",
         "Alibaba Travels is an Iranian online travel agency that has operated from Tehran since 2014. It brings flight, train and bus tickets, hotel booking, tours and car rental into one website and app, and is a well-known example of a traditional industry moving online in Iran."),
        [S(1, "دیل‌روم: پرونده‌ی Alibaba.ir", "Dealroom: Alibaba.ir profile", "https://dealroom.co/companies/alibaba-ir/"),
         S(2, "تک‌رسا: استارتاپ‌های سفر ایران (۲۰۱۶)", "TechRasa: Iranian flight and travel startups (2016)", "https://techrasa.com/2016/05/26/iranian-startups-flight-travel/")]),

    rec("flightio", "tech", "platforms", ("فلایتیو", "Flightio"),
        ("آژانس سفر آنلاین برای پرواز، قطار، اتوبوس و هتل", "Online travel agency for flights, trains, buses and hotels"),
        [F("تأسیس", "Founded", "۲۰۱۵ میلادی (آغاز فعالیت سایت: ژوئن ۲۰۱۶)", "2015 (site operating from June 2016)", (1, 2)),
         F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("خدمات", "Services", "بلیت هواپیما، قطار و اتوبوس، هتل و اقامتگاه", "Flight, train and bus tickets, hotels and stays", (1, 2)),
         F("اندازه‌ی تیم", "Team size", "۱۰۱ تا ۲۵۰ نفر", "101 to 250 people")],
        ("فلایتیو آژانس سفر آنلاین ایرانی در تهران است که فروش بلیت پروازهای داخلی و خارجی، قطار و اتوبوس و رزرو هتل را ارائه می‌کند. سال تأسیس را منابع ۲۰۱۵ و آغاز فعالیت سایت را ژوئن ۲۰۱۶ گفته‌اند.",
         "Flightio is an Iranian online travel agency in Tehran selling domestic and international flights, train and bus tickets and hotel stays. Sources give 2015 as its founding year and June 2016 as the start of the site's operations."),
        [S(1, "کرانچ‌بیس: Flightio", "Crunchbase: Flightio", "https://www.crunchbase.com/organization/flightio"),
         S(2, "تهران ایندکس: Flightio", "Tehran Index: Flightio", "https://tehranindex.com/companies/flightio")], summary_src=(1, 2)),

    rec("hamrah-aval", "tech", "telecom", ("همراه اول (ارتباطات سیار ایران)", "Hamrah-e Aval (MCI)"),
        ("نخستین اپراتور تلفن همراه ایران؛ در بورس تهران", "Iran's first mobile operator; listed in Tehran"),
        [F("آغاز شبکه‌ی موبایل", "Mobile network", "۱۹۹۴ میلادی", "1994"), F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("بورس", "Listed", "بورس تهران از اوت ۲۰۱۳ (همراه)", "Tehran Stock Exchange since August 2013 (HMRZ1)"),
         F("مشترکان", "Subscribers", "بیش از ۴۳ میلیون (۲۰۲۳)", "More than 43 million (2023)"),
         F("کارکنان", "Employees", "بیش از ۵٬۰۰۰ نفر", "More than 5,000")],
        ("همراه اول، با نام رسمی شرکت ارتباطات سیار ایران، نخستین اپراتور تلفن همراه ایران است و شبکه‌اش از ۱۹۹۴ کار می‌کند. سهام آن از ۲۰۱۳ در بورس تهران معامله می‌شود و بیشترش متعلق به شرکت مخابرات ایران است. خدمات نسل سوم و چهارم را از ۲۰۱۵ ارائه کرده است.",
         "Hamrah-e Aval, officially the Mobile Communication Company of Iran, is Iran's first mobile operator, with a network running since 1994. Its shares have traded on the Tehran Stock Exchange since 2013, and most are held by the Telecommunication Company of Iran. It began 3G and 4G services in 2015."),
        [WIKI(1, "Mobile_Communications_of_Iran", "Mobile Communications of Iran")], art="office"),

    rec("irancell", "tech", "telecom", ("ایرانسل", "Irancell"),
        ("دومین اپراتور موبایل ایران؛ پیشگام اینترنت نسل چهارم", "Iran's second mobile operator; first with 4G"),
        [F("آغاز رسمی", "Launched", "۲۱ اکتبر ۲۰۰۶", "21 October 2006"), F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("سهامداران", "Shareholders", "MTN ۴۹٪، کوثر ساین پنیز ۵۱٪", "MTN Group 49%, Kowsar Sign Paniz 51%"),
         F("مشترکان فعال", "Active subscriptions", "۶۶ میلیون سیم‌کارت (۲۰۲۳)", "66 million SIMs (2023)"),
         F("کارکنان", "Employees", "۲٬۲۷۲ نفر تمام‌وقت، حدود ۳۵٪ زن", "2,272 full-time, about 35% women")],
        ("ایرانسل دومین اپراتور تلفن همراه ایران است که اکتبر ۲۰۰۶ در تهران، تبریز و مشهد شروع به کار کرد. اینترنت نسل چهارم را ۳ دسامبر ۲۰۱۴ در نه شهر راه انداخت و در ۲۰۲۴ حدود ۴۳ درصد بازار موبایل ایران را داشت. ۴۹ درصد سهامش متعلق به گروه MTN آفریقای جنوبی است.",
         "Irancell is Iran's second mobile operator, launched in October 2006 in Tehran, Tabriz and Mashhad. It started 4G on 3 December 2014 in nine cities, and held about 43 percent of Iran's mobile market in 2024. South Africa's MTN Group owns 49 percent."),
        [WIKI(1, "MTN_Irancell", "MTN Irancell")]),

    rec("rightel", "tech", "telecom", ("رایتل", "RighTel"),
        ("سومین اپراتور موبایل و نخستین اپراتور نسل سوم ایران", "Iran's third mobile operator and its first 3G network"),
        [F("تأسیس", "Founded", "۲۰۱۱؛ آغاز خدمات ۲۰۱۲", "2011; service from 2012"), F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("مالکیت", "Owner", "شرکت سرمایه‌گذاری سازمان تأمین اجتماعی", "Investment company of the Social Security Organization"),
         F("کارکنان", "Employees", "بیش از ۱٬۰۰۰ نفر", "More than 1,000")],
        ("رایتل سومین اپراتور تلفن همراه ایران و نخستین اپراتوری است که اینترنت نسل سوم را در کشور ارائه کرد. سال ۲۰۱۱ تأسیس شد، از ۲۰۱۲ خدمات می‌دهد و تا ۲۰۱۷ پوشش سراسری، بیشتر با نسل سوم، داشت. سهم آن از مشترکان موبایل ایران حدود ۵ درصد گزارش شده است.",
         "RighTel is Iran's third mobile operator and the first to offer 3G in the country. Founded in 2011, it has offered service since 2012 and had nationwide coverage, mostly 3G, by 2017. Its share of Iran's mobile subscribers has been reported at about 5 percent."),
        [WIKI(1, "Rightel", "RighTel")]),

    rec("shatel", "tech", "telecom", ("شاتل", "Shatel"),
        ("اینترنت ثابت، فیبر نوری و تلفن اینترنتی", "Fixed broadband, fibre and internet telephony"),
        [F("آغاز", "Started", "۲۰۰۲ میلادی، با مجوز ISP و ICP", "2002, with ISP and ICP licences"), F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("خدمات", "Services", "ADSL، VDSL، فیبر نوری، TD-LTE، تلفن ثابت و VoIP، میزبانی سرور", "ADSL, VDSL, fibre, TD-LTE, fixed phone and VoIP, colocation"),
         F("کارکنان", "Employees", "حدود ۱٬۲۰۰ نفر در کشور", "About 1,200 nationwide")],
        ("شاتل از بزرگ‌ترین شرکت‌های خصوصی اینترنت ثابت ایران است که سال ۲۰۰۲ با گرفتن مجوزهای ISP و ICP کار را شروع کرد. امروز اینترنت ADSL و VDSL، فیبر نوری، اینترنت بی‌سیم TD-LTE، تلفن ثابت و اینترنتی و خدمات مرکز داده ارائه می‌کند.",
         "Shatel is one of Iran's largest private fixed-internet companies. It started in 2002 after obtaining ISP and ICP licences, and today offers ADSL and VDSL, fibre, TD-LTE wireless internet, fixed and internet telephony, and data-centre services."),
        [WIKI(1, "Shatel", "Shatel")]),

    rec("tapsi", "tech", "platforms", ("تپسی", "Tapsi"),
        ("درخواست خودرو با اپلیکیشن؛ پیش‌تر تپ‌سی", "Ride hailing by app; formerly Tap30"),
        [F("تأسیس", "Founded", "۲۰۱۶ میلادی", "2016"), F("نام پیشین", "Former name", "تپ‌سی (Tap30)", "Tap30"),
         F("پوشش", "Coverage", "۱۵ شهر ایران", "15 Iranian cities"),
         F("امکانات اپ", "App features", "برآورد هزینه پیش از سفر، امتیاز راننده و سفر، امکانات ایمنی سفر", "Fare estimate, driver and ride ratings, trip safety features")],
        ("تپسی دومین سرویس بزرگ درخواست خودروی اینترنتی در ایران است که سال ۲۰۱۶ با نام تپ‌سی شروع کرد. مسافر هزینه را پیش از سفر می‌بیند و راننده و سفر امتیاز می‌گیرند؛ این سرویس در ۱۵ شهر ایران فعال است.",
         "Tapsi is one of Iran's two large ride-hailing apps, launched in 2016 under the name Tap30. Riders see the fare before the trip, drivers and trips are rated, and the service runs in 15 Iranian cities."),
        [WIKI(1, "Tapsi_(ridehailing)", "Tapsi (ridehailing)")]),

    rec("behpardakht-mellat", "tech", "fintech", ("به‌پرداخت ملت", "Behpardakht Mellat"),
        ("شرکت پرداخت الکترونیک گروه بانک ملت؛ در بورس تهران", "Bank Mellat group's e-payment company; listed in Tehran"),
        [F("گروه", "Group", "زیرمجموعه‌ی بانک ملت", "Subsidiary of Bank Mellat"),
         F("بورس", "Listed", "عرضه‌ی اولیه ۱۸ ژوئیه‌ی ۲۰۱۷، حدود ۵٪ سهام", "IPO on 18 July 2017, about 5% of shares"),
         F("فعالیت", "Activity", "کارت‌خوان، درگاه پرداخت اینترنتی و پرداخت موبایلی", "Card terminals, online payment gateways and mobile payments")],
        ("به‌پرداخت ملت شرکت ارائه‌دهنده‌ی خدمات پرداخت الکترونیک و زیرمجموعه‌ی بانک ملت است. سهام آن ۱۸ ژوئیه‌ی ۲۰۱۷ در بورس تهران عرضه شد و خودش را از نظر تعداد تراکنش کارت‌خوان در رتبه‌ی نخست ایران معرفی می‌کند.",
         "Behpardakht Mellat is an electronic payment provider and a subsidiary of Bank Mellat. Its shares were first offered on the Tehran Stock Exchange on 18 July 2017, and it describes itself as Iran's leader in card-terminal transactions."),
        [S(1, "موندو ویژن: عرضه‌ی سهام به‌پرداخت ملت (۲۰۱۷)", "Mondo Visione: Behpardakht Mellat listing (2017)", "https://mondovisione.com/news/e-payment-company-listed-on-tehran-stock-exchange-2017719")]),

    rec("saman-kish-payment", "tech", "fintech", ("پرداخت الکترونیک سامان کیش (سپ)", "Saman Kish Electronic Payment (SEP)"),
        ("کارت‌خوان، درگاه اینترنتی و پرداخت موبایلی؛ از ۲۰۰۳", "Card terminals, online gateways and mobile payment; since 2003"),
        [F("آغاز فعالیت", "Started", "ژوئیه‌ی ۲۰۰۳", "July 2003", (1, 2)),
         F("مجوز نهایی بانک مرکزی", "Central Bank licence", "۲۸ سپتامبر ۲۰۰۵", "28 September 2005", (2,)),
         F("بورس", "Listed", "عرضه‌ی ۱۰٪ سهام در بورس تهران، ۳ ژوئن ۲۰۱۸", "10% of shares listed in Tehran, 3 June 2018"),
         F("سهم بازار", "Market share", "حدود ۱۷٪ تراکنش‌های شرکت‌های پرداخت (۲۰۱۸)", "About 17% of payment-provider transactions (2018)")],
        ("سپ از نخستین شرکت‌های ارائه‌دهنده‌ی خدمات پرداخت در ایران است که ژوئیه‌ی ۲۰۰۳ کار را شروع کرد و سال ۲۰۰۵ مجوز نهایی بانک مرکزی را گرفت. شبکه‌ی کارت‌خوان، درگاه پرداخت اینترنتی و پرداخت موبایلی دارد و ۱۰ درصد سهامش ژوئن ۲۰۱۸ در بورس تهران عرضه شد.",
         "SEP is one of Iran's first payment service providers. It started in July 2003, received its final Central Bank licence in 2005, and runs card terminals, online payment gateways and mobile payments. Ten percent of its shares were listed on the Tehran Stock Exchange in June 2018."),
        [S(1, "موندو ویژن: عرضه‌ی سهام سپ (۲۰۱۸)", "Mondo Visione: SEP listing (2018)", "https://mondovisione.com/news/e-payment-company-lists-at-tehran-stock-exchange-201863"),
         S(2, "ایران تلنت: معرفی پرداخت الکترونیک سامان", "IranTalent: Saman Electronic Payment overview", "https://www.irantalent.com/en/company/saman-electronic-payment/49f25764-809d-4d24-923b-95557f3baa63/overview")], summary_src=(1, 2)),

    rec("parsian-ecommerce", "tech", "fintech", ("تجارت الکترونیک پارسیان (تاپ)", "Parsian E-Commerce (TOP)"),
        ("نخستین شرکت ارائه‌دهنده‌ی خدمات پرداخت ایران", "Iran's first payment service provider"),
        [F("تأسیس", "Founded", "۲۰۰۰ میلادی", "2000"), F("گروه", "Group", "زیرمجموعه‌ی بانک پارسیان", "Subsidiary of Parsian Bank"),
         F("شبکه", "Network", "۱٫۲ میلیون کارت‌خوان در ۱٬۰۹۱ شهر", "1.2 million card terminals in 1,091 cities"),
         F("رتبه‌ی جهانی", "World ranking", "شانزدهمین PSP جهان (گزارش نیلسون ۲۰۲۱)", "16th PSP worldwide (Nilson Report, 2021)")],
        ("تجارت الکترونیک پارسیان، با نام تجاری تاپ، زیرمجموعه‌ی بانک پارسیان است و خودش را نخستین شرکت ارائه‌دهنده‌ی خدمات پرداخت ایران معرفی می‌کند. به بیش از ۲۰ بانک و مؤسسه‌ی مالی خدمت می‌دهد و ۱٫۲ میلیون کارت‌خوان در ۱٬۰۹۱ شهر دارد.",
         "Parsian E-Commerce, known by its brand TOP, is a subsidiary of Parsian Bank and describes itself as Iran's first payment service provider. It serves more than 20 banks and financial institutions through 1.2 million card terminals in 1,091 cities."),
        [S(1, "ایرولیدز: پرونده‌ی تجارت الکترونیک پارسیان", "AeroLeads: Parsian e-Commerce profile", "https://aeroleads.com/c/pec-ir")]),

    rec("iran-khodro", "auto", "auto", ("ایران‌خودرو", "Iran Khodro (IKCO)"),
        ("بزرگ‌ترین خودروساز ایران؛ از پیکان تا تارا", "Iran's largest carmaker, from Paykan to Tara"),
        [F("تأسیس", "Founded", "۲۹ اوت ۱۹۶۲، با نام ایران ناسیونال", "29 August 1962, as Iran National"),
         F("بورس", "Listed", "بورس تهران (خودرو)", "Tehran Stock Exchange (IKCO1)"),
         F("تولید", "Output", "۵۵۶٬۴۴۲ خودروی سواری و تجاری (۲۰۲۳)", "556,442 cars and commercial vehicles (2023)"),
         F("کارکنان", "Employees", "۷۲٬۰۰۰ نفر (۲۰۲۲)", "72,000 (2022)"),
         F("محصولات شناخته‌شده", "Known models", "پیکان، سمند، دنا، تارا", "Paykan, Samand, Dena, Tara")],
        ("ایران‌خودرو سال ۱۹۶۲ با نام ایران ناسیونال تأسیس شد و با پیکان، که از ۱۹۶۷ تا ۲۰۰۵ تولید شد، شناخته شد. امروز بزرگ‌ترین خودروساز ایران است، در ۲۰۲۳ بیش از ۵۵۶ هزار خودرو ساخت و زیرمجموعه‌هایی مثل ایران‌خودرو دیزل، ساپکو (تأمین قطعه) و ایساکو (خدمات پس از فروش) دارد.",
         "Iran Khodro was founded in 1962 as Iran National and became known for the Paykan, built from 1967 to 2005. Today it is Iran's largest carmaker, built more than 556,000 vehicles in 2023, and has subsidiaries such as Iran Khodro Diesel, SAPCO (parts supply) and ISACO (after-sales service)."),
        [WIKI(1, "Iran_Khodro", "Iran Khodro")], art="plant",
        timeline=[("۱۹۶۲", "1962", "تأسیس با نام ایران ناسیونال", "Founded as Iran National"),
                  ("۱۹۶۷", "1967", "آغاز تولید پیکان", "Paykan production begins"),
                  ("۲۰۰۱", "2001", "آغاز تولید سمند", "Samand production begins"),
                  ("۲۰۲۰", "2020", "آغاز تولید تارا", "Tara production begins")]),

    rec("saipa", "auto", "auto", ("سایپا", "SAIPA"),
        ("دومین خودروساز بزرگ ایران؛ از پراید تا شاهین", "Iran's second-largest carmaker, from Pride to Shahin"),
        [F("تأسیس", "Founded", "۱۹۶۵؛ نام سایپا از ۱۹۷۵", "1965; named SAIPA since 1975"),
         F("بورس", "Listed", "بورس تهران", "Tehran Stock Exchange"),
         F("زیرمجموعه‌ها", "Subsidiaries", "پارس‌خودرو (۵۱٪ از ۲۰۰۰)، زامیاد (از ۱۹۹۸)", "Pars Khodro (51% since 2000), Zamyad (since 1998)"),
         F("محصولات شناخته‌شده", "Known models", "پراید، تیبا، ساینا، کوییک، شاهین", "Pride, Tiba, Saina, Quik, Shahin")],
        ("سایپا سال ۱۹۶۵ برای تولید خودروهای سیتروئن در ایران تأسیس شد و از ۱۹۷۵ این نام را دارد. با پراید، که از ۱۹۹۳ تولید شد، به یکی از دو خودروساز بزرگ کشور تبدیل شد و بعدها تیبا، ساینا، کوییک و شاهین را عرضه کرد. پارس‌خودرو و زامیاد از زیرمجموعه‌های آن‌اند.",
         "SAIPA was founded in 1965 to build Citroën cars in Iran and has carried its current name since 1975. With the Pride, built from 1993, it became one of the country's two largest carmakers, later adding the Tiba, Saina, Quik and Shahin. Pars Khodro and Zamyad are among its subsidiaries."),
        [WIKI(1, "SAIPA", "SAIPA")], art="plant"),

    rec("bahman-group", "auto", "auto", ("گروه بهمن", "Bahman Group"),
        ("خودرو، وانت، کامیون و موتورسیکلت؛ از ۱۹۵۳", "Cars, pickups, trucks and motorcycles; since 1953"),
        [F("آغاز", "Started", "۵ فوریه‌ی ۱۹۵۳، با نام ایران خلیج", "5 February 1953, as Iran Khalij"),
         F("نخستین محصول", "First product", "وانت سه‌چرخ مزدا (۱۹۵۹)", "Mazda three-wheel pickup (1959)"),
         F("زیرمجموعه‌ها", "Subsidiaries", "بهمن موتور، بهمن دیزل", "Bahman Motors, Bahman Diesel"),
         F("محصولات", "Products", "خودرو، اتوبوس، کامیون، موتورسیکلت و موتور", "Cars, buses, trucks, motorcycles and engines")],
        ("گروه بهمن از قدیمی‌ترین خودروسازان خصوصی ایران است که ۱۹۵۳ شروع شد و ۱۹۵۹ نخستین وانت سه‌چرخ مزدا را ساخت. وانت مزدا سال‌ها محصول شاخص آن بود؛ بهمن دیزل از ۲۰۰۴ خودروهای تجاری ایسوزو تولید می‌کند و گروه با چند خودروساز آسیایی همکاری داشته است.",
         "Bahman Group is one of Iran's oldest private vehicle makers. It began in 1953 and built its first Mazda three-wheel pickup in 1959. The Mazda pickup was long its signature product; Bahman Diesel has built Isuzu commercial vehicles since 2004, and the group has worked with several Asian carmakers."),
        [WIKI(1, "Bahman_Group", "Bahman Group")], art="plant"),

    rec("kerman-motor", "auto", "auto", ("کرمان موتور", "Kerman Motor"),
        ("بزرگ‌ترین خودروساز خصوصی ایران؛ کارخانه‌ها در کرمان و بم", "Iran's largest private carmaker; plants in Kerman and Bam"),
        [F("ساختار", "Structure", "هلدینگ: کرمان موتور، مدیران خودرو، راین خودرو، بم خودرو", "Holding: Kerman Motor, Modiran Khodro, Rayen Khodro, Bam Khodro"),
         F("کارکنان", "Employees", "۶٬۵۰۰ نفر (۲۰۱۷)", "6,500 (2017)"),
         F("سهم تولید", "Production share", "حدود ۷٪ خودروهای ساخت ایران (۲۰۱۷)", "About 7% of vehicles built in Iran (2017)"),
         F("برندها", "Brands", "جک و لیفان (۲۰۱۷)", "JAC and Lifan (2017)")],
        ("کرمان موتور هلدینگی خودروسازی در جنوب شرق ایران است که در ۲۰۱۷ سومین خودروساز کشور پس از ایران‌خودرو و سایپا و بزرگ‌ترین خودروساز بخش خصوصی معرفی شد. در آن سال ۶٬۵۰۰ نفر کارمند داشت و حدود ۷ درصد خودروهای ساخت ایران را تولید می‌کرد.",
         "Kerman Motor is a vehicle-making holding in southeast Iran. In 2017 it was described as the country's third-largest carmaker after Iran Khodro and SAIPA, and its largest private one, with 6,500 staff and about 7 percent of the vehicles built in Iran."),
        [S(1, "ترند: کرمان موتور (۲۸ مه ۲۰۱۷)", "Trend: Kerman Motor (28 May 2017)", "https://www.trend.az/iran/business/2760029.html")], art="plant"),

    rec("mapna", "equipment", "machinery", ("گروه مپنا", "MAPNA Group"),
        ("نیروگاه، توربین، لوکوموتیو و نفت و گاز", "Power plants, turbines, locomotives, oil and gas"),
        [F("تأسیس", "Founded", "فوریه‌ی ۱۹۹۳", "February 1993"), F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("نیروگاه‌های داخلی", "Domestic power projects", "۳۵٬۵۳۰ مگاوات؛ ۴۶٪ شبکه‌ی برق ایران", "35,530 MW; 46% of Iran's grid"),
         F("شرکت‌های زیرمجموعه", "Subsidiaries", "۴۰ شرکت (۲۰۱۵)", "40 (2015)"),
         F("کارکنان", "Employees", "۱۵٬۰۰۰ نفر (۲۰۱۶)", "15,000 (2016)")],
        ("مپنا سال ۱۹۹۳ با نام شرکت مدیریت پروژه‌های نیروگاهی ایران تأسیس شد و امروز نیروگاه حرارتی و تجدیدپذیر می‌سازد، توربین گاز و بخار، ژنراتور، بویلر و لوکوموتیو تولید می‌کند و در نفت و گاز و حمل‌ونقل ریلی پروژه دارد. نیروگاه‌های داخلی ساخت آن ۳۵٬۵۳۰ مگاوات، حدود ۴۶ درصد شبکه‌ی برق کشور، گزارش شده است.",
         "MAPNA was founded in 1993 as Iran Power Plants Management Company. Today it builds thermal and renewable power plants, makes gas and steam turbines, generators, boilers and locomotives, and works in oil, gas and rail. Its domestic power projects have been reported at 35,530 MW, about 46 percent of Iran's grid."),
        [WIKI(1, "MAPNA_Group", "MAPNA Group")], art="reactor"),

    rec("mobarakeh-steel", "mining", "steel", ("فولاد مبارکه", "Mobarakeh Steel"),
        ("بزرگ‌ترین فولادساز منطقه‌ی خاورمیانه و شمال آفریقا", "The largest steelmaker in the Middle East and North Africa"),
        [F("آغاز بهره‌برداری", "Operating since", "۱۹۹۳ میلادی", "1993"),
         F("مکان", "Location", "حدود ۶۵ کیلومتری جنوب غربی اصفهان", "About 65 km south-west of Isfahan"),
         F("بورس", "Listed", "بورس تهران (فولاد)", "Tehran Stock Exchange (FOLD1)"),
         F("ظرفیت", "Capacity", "۷٫۲ میلیون تن فولاد در سال (پس از توسعه‌ی ۲۰۰۹–۲۰۱۰)", "7.2 million tonnes of steel a year (after 2009–2010 upgrades)"),
         F("کارکنان", "Employees", "بیش از ۱۴٬۰۰۰ نفر (۲۰۲۲)", "More than 14,000 (2022)")],
        ("فولاد مبارکه نزدیک مبارکه در استان اصفهان از ۱۹۹۳ کار می‌کند و بزرگ‌ترین فولادساز منطقه‌ی خاورمیانه و شمال آفریقا معرفی می‌شود. ورق گرم و سرد، ورق قلع‌اندود، گالوانیزه و رنگی و تختال تولید می‌کند و درآمد سالانه‌اش در ۲۰۲۲ بیش از ۵٫۵ میلیارد دلار گزارش شده است.",
         "Mobarakeh Steel, near Mobarakeh in Isfahan province, has operated since 1993 and is described as the largest steelmaker in the Middle East and North Africa. It makes hot and cold rolled sheet, tinplate, galvanised and pre-painted coil and slab, and its yearly revenue was reported at more than 5.5 billion dollars in 2022."),
        [WIKI(1, "Mobarakeh_Steel_Company", "Mobarakeh Steel Company")], art="plant"),

    rec("nicico", "mining", "metals", ("ملی صنایع مس ایران", "National Iranian Copper Industries (NICICO)"),
        ("بزرگ‌ترین تولیدکننده‌ی مس ایران", "Iran's largest copper producer"),
        [F("تأسیس", "Founded", "۱۹۷۱ میلادی", "1971"), F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("نوع شرکت", "Type", "سهامی عام، در بورس تهران", "Public company, traded in Tehran"),
         F("فروش", "Sales", "بیش از ۲۲۰ هزار میلیارد ریال، حدود ۵٫۲ میلیارد دلار (۲۰۲۰)", "More than 220 trillion rials, about 5.2 billion dollars (2020)"),
         F("محصولات", "Products", "کاتد مس و کنسانتره‌ی مس", "Copper cathode and copper concentrate")],
        ("شرکت ملی صنایع مس ایران سال ۱۹۷۱ تأسیس شد و بزرگ‌ترین تولیدکننده‌ی مس کشور است؛ مجتمع‌هایی مثل سونگون در آذربایجان شرقی و شهربابک در کرمان دارد و کاتد و کنسانتره‌ی مس تولید می‌کند. فروشش در ۲۰۲۰ بیش از ۲۲۰ هزار میلیارد ریال، حدود ۵٫۲ میلیارد دلار، گزارش شده است.",
         "The National Iranian Copper Industries Company was founded in 1971 and is the country's largest copper producer, with complexes such as Sungun in East Azerbaijan and Shahr-e Babak in Kerman, producing copper cathode and concentrate. Its 2020 sales were reported at more than 220 trillion rials, about 5.2 billion dollars."),
        [WIKI(1, "National_Iranian_Copper_Industries_Company", "National Iranian Copper Industries Company")], art="pellets"),

    rec("chadormalu", "mining", "minerals", ("معدنی و صنعتی چادرملو", "Chadormalu Mining and Industrial"),
        ("کنسانتره‌ی سنگ آهن از کویر یزد", "Iron ore concentrate from the Yazd desert"),
        [F("تأسیس", "Founded", "ژوئن ۱۹۹۲", "June 1992"),
         F("بورس", "Listed", "بورس تهران (کچاد)", "Tehran Stock Exchange (CHML1)"),
         F("تولید", "Output", "۷ میلیون تن کنسانتره‌ی سنگ آهن در سال", "7 million tonnes of iron ore concentrate a year"),
         F("محصول دیگر", "Other product", "تا ۱ میلیون تن سنگ آهن دانه‌بندی در سال", "Up to 1 million tonnes of crushed iron ore a year")],
        ("چادرملو سال ۱۹۹۲ تأسیس شد و معدن سنگ آهن چادرملو در استان یزد را اداره می‌کند. سالانه ۷ میلیون تن کنسانتره‌ی سنگ آهن برای احیای مستقیم و تا یک میلیون تن سنگ آهن دانه‌بندی تولید می‌کند و سهامش در بورس تهران معامله می‌شود.",
         "Chadormalu was founded in 1992 and runs the Chadormalu iron ore mine in Yazd province. It produces 7 million tonnes a year of iron ore concentrate for direct reduction and up to one million tonnes of crushed ore, and its shares trade on the Tehran Stock Exchange."),
        [WIKI(1, "Chadormalu_Mining_and_Industrial_Company", "Chadormalu Mining and Industrial Company")], art="pellets"),

    rec("golgohar", "mining", "minerals", ("معدنی و صنعتی گل‌گهر", "Golgohar Mining and Industrial"),
        ("سنگ آهن و کنسانتره از سیرجان", "Iron ore and concentrate from Sirjan"),
        [F("تأسیس", "Founded", "۱۹۹۱، سیرجان", "1991, Sirjan"),
         F("سرمایه‌ی اولیه", "Initial capital", "۱۰۰ میلیارد ریال", "100 billion rials"),
         F("بورس", "Listed", "بورس تهران از ۲۰۰۴ (کگل)", "Tehran Stock Exchange since 2004 (GOLG1)"),
         F("مکان", "Location", "سیرجان، استان کرمان", "Sirjan, Kerman province")],
        ("گل‌گهر سال ۱۹۹۱ در سیرجان استان کرمان با سرمایه‌ی ۱۰۰ میلیارد ریال ثبت شد، سال ۲۰۰۳ سهامی عام شد و از ۲۰۰۴ در بورس تهران است. معدن سنگ آهن گل‌گهر را اداره می‌کند و از بزرگ‌ترین تأمین‌کنندگان سنگ آهن و کنسانتره‌ی فولادسازی ایران است.",
         "Golgohar was registered in Sirjan, Kerman province, in 1991 with capital of 100 billion rials, became a public company in 2003 and has been listed in Tehran since 2004. It runs the Gol Gohar iron ore mine and is one of the main suppliers of iron ore and concentrate to Iran's steel industry."),
        [WIKI(1, "Golgohar_Mining_and_Industrial_Company", "Golgohar Mining and Industrial Company"),
         WIKI(2, "Gol_Gohar_mine", "Gol Gohar mine")], art="pellets", summary_src=(1, 2)),

    rec("darou-pakhsh", "pharma", "pharma", ("داروپخش", "Darou Pakhsh"),
        ("از قدیمی‌ترین داروسازان ایران؛ از ۱۹۵۶", "One of Iran's oldest drug makers; since 1956"),
        [F("تأسیس", "Founded", "۱۹۵۶؛ کارخانه‌ی دارو ۱۹۶۳", "1956; drug plant 1963"),
         F("دفتر مرکزی", "Headquarters", "تهران", "Tehran"),
         F("بورس", "Listed", "بورس تهران (دارو)", "Tehran Stock Exchange (DARO1)"),
         F("محصولات", "Products", "داروی عمومی و تخصصی، دامپزشکی، دیابت، داروی بدون نسخه، تصویربرداری تشخیصی", "General and specialty medicines, veterinary, diabetes care, OTC, diagnostic imaging")],
        ("داروپخش سال ۱۹۵۶ تأسیس شد و از قدیمی‌ترین گروه‌های دارویی ایران است؛ کارخانه‌ی دارویش از ۱۹۶۳ کار می‌کند و در آغاز ۲۰ نوع دارو، از قرص و شربت تا تزریقی، می‌ساخت. امروز هلدینگی با داروی عمومی و تخصصی، دامپزشکی، محصولات دیابت و تصویربرداری تشخیصی است و در بورس تهران معامله می‌شود.",
         "Darou Pakhsh was founded in 1956 and is one of Iran's oldest pharmaceutical groups. Its drug plant has run since 1963 and first made 20 types of medicine, from tablets and syrups to injections. Today it is a holding with general and specialty medicines, veterinary products, diabetes care and diagnostic imaging, traded on the Tehran Stock Exchange."),
        [WIKI(1, "Darou_Pakhsh", "Darou Pakhsh")], art="bottles"),
]

assert len(R) == 20, len(R)
for r in R:
    p = OUT / f'{r["slug"]}.json'
    if p.exists():
        raise SystemExit(f"{p} already exists")
for r in R:
    (OUT / f'{r["slug"]}.json').write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", len(R))
