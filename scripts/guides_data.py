"""Writes data/guides/categories.json and data/guides/topics.json (13 sections, 150 planned topics).
Source: "DITOMAN — Practical Life & Business Guides", v1, 2 Dec 2026. Topic ids are permanent.
Run once; afterwards edit the JSON files (status, slug) as guides are written and reviewed."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CATS = [
 ("01","property","املاک و مسکن","Property & Real Estate","خرید، فروش، اجاره و سند ملک","Buying, selling, renting and title deeds"),
 ("02","vehicles","خودرو و حمل‌ونقل","Vehicles & Ownership","خرید و فروش خودرو، پلاک، بدهی و خسارت","Buying and selling cars, plates, fines and damage"),
 ("03","legal","حقوق و امور قضایی","Legal & Judicial Guides","شکایت، دادخواست، ثنا و پیگیری پرونده","Complaints, lawsuits, Sana and following a case"),
 ("04","banking","بانک، چک، سفته و مطالبات","Banking & Debt Recovery","چک صیادی، چک برگشتی، سفته و طلب","Sayad cheques, bounced cheques, promissory notes and debts"),
 ("05","business","ثبت شرکت و مجوزها","Business & Licensing","ثبت شرکت، جواز کسب، پروانه و کارت بازرگانی","Company registration, business licences and trade cards"),
 ("06","utilities","برق، آب، انرژی و زیرساخت","Utilities & Infrastructure","انشعاب برق، آب و گاز، خورشیدی و پروانه‌ی ساخت","Power, water and gas connections, solar and building permits"),
 ("07","employment","کار، استخدام و اختلافات کاری","Employment & Labour Rights","قرارداد کار، حقوق، سنوات، اخراج و بیمه","Work contracts, pay, severance, dismissal and insurance"),
 ("08","tax","مالیات و عوارض","Tax & Duties","پرونده‌ی مالیاتی، اظهارنامه، اعتراض و تقسیط","Tax files, returns, objections and instalments"),
 ("09","insurance","بیمه و بازنشستگی","Insurance & Pension","سوابق بیمه، بازنشستگی، بیمه‌ی اختیاری و خسارت","Insurance records, retirement, voluntary cover and claims"),
 ("10","contracts","قراردادها و حقوق تجاری","Contracts & Commercial Law","قرارداد، شراکت، فسخ، داوری و مالکیت فکری","Contracts, partnerships, termination, arbitration and IP"),
 ("11","ngo","انجمن‌ها، خیریه‌ها و سازمان‌های مردم‌نهاد","NGOs & Associations","تأسیس سازمان مردم‌نهاد، خیریه، انجمن و تعاونی","Founding NGOs, charities, associations and cooperatives"),
 ("12","consumer","حقوق مصرف‌کننده و امنیت","Consumer Rights & Safety","شکایت از فروشگاه، بانک، بیمه و اپراتور؛ کلاهبرداری","Complaints against shops, banks, insurers and operators; fraud"),
 ("13","emergency","مواجهه با حوادث و اختلافات","Emergency & Legal Response Guides","سرقت، تصادف، درگیری، خسارت ملکی، مالی و کسب‌وکار","Theft, accidents, assault, property damage, money and business disputes"),
]
T = """01|چگونه در ایران خانه بخریم؟|How to buy a home in Iran
01|مراحل قانونی فروش ملک مسکونی|Legal steps to sell a residential property
01|راهنمای خرید و فروش ملک تجاری|Buying and selling commercial property
01|راهنمای خرید و فروش ملک اداری|Buying and selling office property
01|چگونه اصالت سند ملک را استعلام کنیم؟|How to check that a title deed is genuine
01|خرید زمین و ملک قولنامه‌ای چه ریسک‌هایی دارد؟|The risks of buying land or property on a private agreement (qowlnameh)
01|نحوه تنظیم قرارداد اجاره و دریافت کد رهگیری|Drawing up a lease and getting its tracking code
01|چگونه حکم یا دستور تخلیه ملک بگیریم؟|How to get an eviction order
01|سرقفلی و حق کسب و پیشه چیست؟|Key money (sarqofli) and business goodwill explained
01|مالیات و هزینه‌های انتقال سند ملک چگونه محاسبه می‌شوند؟|How property transfer tax and fees are worked out
02|مراحل قانونی خرید خودرو کارکرده|Legal steps to buy a used car
02|چگونه خودرو خود را قانونی بفروشیم؟|How to sell your car legally
02|نحوه دریافت نوبت تعویض پلاک|Booking a number-plate transfer appointment
02|استعلام خلافی، عوارض و بدهی خودرو|Checking a car's fines, tolls and debts
02|مالیات نقل‌وانتقال خودرو چگونه پرداخت می‌شود؟|How car transfer tax is paid
02|برگ سبز، سند خودرو و وکالت فروش چه تفاوتی دارند؟|Green card, car title and power of sale: the differences
02|چگونه خودرو توقیفی یا دارای منع انتقال را تشخیص دهیم؟|How to spot a seized car or one barred from transfer
02|نحوه مطالبه خسارت تصادف و افت قیمت خودرو|Claiming accident damage and loss of value
02|چگونه از فروشنده خودرو معیوب شکایت کنیم؟|Complaining about a seller of a faulty car
02|نکات حقوقی خرید اقساطی خودرو|Legal points when buying a car in instalments
03|چگونه از شخص یا شرکت شکایت کنیم؟|How to file a complaint against a person or company
03|تفاوت شکایت کیفری و دادخواست حقوقی چیست؟|Criminal complaint or civil claim: the difference
03|چگونه در سامانه ثنا ثبت‌نام کنیم؟|How to register in the Sana system
03|اظهارنامه قانونی چیست و چگونه ارسال می‌شود؟|What a formal legal notice (ezharnameh) is and how to send one
03|چگونه پرونده قضایی خود را پیگیری کنیم؟|How to follow your court case
03|چگونه به رأی دادگاه اعتراض کنیم؟|How to appeal a court ruling
03|تأمین خواسته و توقیف اموال چیست؟|Provisional attachment and seizure of assets explained
03|چگونه خسارت مالی خود را مطالبه کنیم؟|How to claim financial damages
03|دادگاه صلح، شورای حل اختلاف و دادگاه عمومی چه تفاوتی دارند؟|Peace court, dispute resolution council and general court: the differences
03|چگونه حکم دادگاه را اجرا کنیم؟|How to enforce a court ruling
04|چگونه چک را برگشت بزنیم و چک برگشتی را پیگیری کنیم؟|How to have a cheque marked as bounced and follow it up
04|چگونه چک صیادی را ثبت و تأیید کنیم؟|How to register and confirm a Sayad cheque
04|چگونه اعتبار صادرکننده چک را استعلام کنیم؟|How to check a cheque issuer's credit status
04|چگونه از صادرکننده چک برگشتی شکایت کنیم؟|How to take action against the issuer of a bounced cheque
04|نحوه درخواست اجراییه چک|Requesting an enforcement order for a cheque
04|چگونه سوءاثر چک برگشتی را رفع کنیم؟|How to clear a bounced-cheque record
04|سفته چیست و چگونه آن را وصول کنیم؟|Promissory notes (safteh) and how to collect them
04|ضمانت بانکی چیست و چگونه عمل می‌کند؟|Bank guarantees and how they work
04|چگونه بدهی بدون قرارداد کتبی را مطالبه کنیم؟|Claiming a debt without a written contract
04|چگونه مطالبات معوق شرکت را پیگیری کنیم؟|Following up a company's overdue receivables
05|چگونه در ایران شرکت ثبت کنیم؟|How to register a company in Iran
05|شرکت سهامی خاص یا مسئولیت محدود؛ کدام مناسب‌تر است؟|Private joint-stock or limited liability: which suits you
05|نحوه دریافت جواز کسب|Getting a business licence (javaz-e kasb)
05|نحوه دریافت جواز تأسیس کارخانه|Getting a factory establishment permit
05|نحوه دریافت پروانه بهره‌برداری|Getting an operating licence
05|چگونه موضوع فعالیت شرکت را تغییر دهیم؟|How to change a company's registered activity
05|چگونه سرمایه ثبت‌شده شرکت را افزایش دهیم؟|How to increase a company's registered capital
05|نحوه ورود و خروج شرکا و انتقال سهام|Admitting and removing partners, and transferring shares
05|چگونه کارت بازرگانی بگیریم؟|How to get a trade card
05|مراحل قانونی انحلال و تصفیه شرکت|Legal steps to dissolve and wind up a company
06|چگونه ظرفیت انشعاب برق کارخانه را افزایش دهیم؟|How to increase a factory's electricity capacity
06|چگونه برق تک‌فاز را به سه‌فاز تبدیل کنیم؟|How to convert single-phase power to three-phase
06|نحوه دریافت انشعاب برق صنعتی|Getting an industrial power connection
06|نحوه دریافت انشعاب برق مسکونی و تجاری|Getting a residential or commercial power connection
06|چگونه انشعاب آب صنعتی دریافت کنیم؟|Getting an industrial water connection
06|نحوه دریافت انشعاب گاز صنعتی|Getting an industrial gas connection
06|چگونه مجوز احداث نیروگاه خورشیدی بگیریم؟|How to get a permit to build a solar plant
06|چگونه برق تولیدشده از پنل خورشیدی را بفروشیم؟|How to sell power from your solar panels
06|نحوه دریافت پروانه ساخت و پایان کار ساختمان|Building permits and completion certificates
06|چگونه بابت خسارت ناشی از قطعی یا نوسان برق درخواست جبران کنیم؟|Claiming for damage from power cuts or surges
07|چگونه از کارفرما شکایت کنیم؟|How to file a complaint against an employer
07|چگونه کارفرما از کارمند یا کارگر شکایت کند؟|How an employer can take action against an employee
07|قرارداد کار استاندارد چه بندهایی دارد؟|What a standard work contract contains
07|نحوه محاسبه حقوق، عیدی و سنوات|How pay, New Year bonus and severance are calculated
07|شرایط قانونی اخراج کارگر چیست؟|Legal conditions for dismissing a worker
07|چگونه حقوق پرداخت‌نشده را مطالبه کنیم؟|How to claim unpaid wages
07|چگونه بابت بیمه‌نشدن شکایت کنیم؟|How to complain about not being insured
07|نحوه دریافت بیمه بیکاری|How to claim unemployment insurance
07|استعفا و تسویه‌حساب قانونی چگونه انجام می‌شود؟|Resigning and final settlement, the legal way
07|نحوه رسیدگی به اختلافات کارگر و کارفرما|How worker–employer disputes are heard
08|چگونه پرونده مالیاتی تشکیل دهیم؟|How to open a tax file
08|نحوه دریافت کد اقتصادی|Getting an economic code
08|چگونه اظهارنامه مالیاتی ارسال کنیم؟|How to file a tax return
08|چگونه به مالیات تعیین‌شده اعتراض کنیم؟|How to object to a tax assessment
08|نحوه دریافت مفاصاحساب مالیاتی|Getting a tax clearance certificate
08|مالیات کارت‌خوان چگونه محاسبه می‌شود؟|How tax on card-reader income is worked out
08|مالیات بر ارزش افزوده چیست؟|Value added tax explained
08|مالیات مشاغل خانگی چگونه است؟|Tax on home businesses
08|مالیات بر ارث چگونه محاسبه می‌شود؟|How inheritance tax is worked out
08|نحوه درخواست تقسیط بدهی مالیاتی|Asking to pay a tax debt in instalments
09|چگونه سوابق بیمه خود را مشاهده کنیم؟|How to see your insurance record
09|چگونه به سوابق ناقص بیمه اعتراض کنیم؟|How to dispute gaps in your insurance record
09|شرایط بازنشستگی در ایران چیست؟|Retirement conditions in Iran
09|چگونه بیمه اختیاری دریافت کنیم؟|How to get voluntary insurance
09|بیمه صاحبان مشاغل آزاد چیست؟|Insurance for the self-employed
09|چگونه سابقه بیمه خدمت سربازی را اضافه کنیم؟|Adding military service to your insurance record
09|نحوه دریافت مفاصاحساب تأمین اجتماعی|Getting a social security clearance certificate
09|نحوه اعتراض به بدهی بیمه کارفرمایان|How employers can dispute an insurance debt
09|چگونه خسارت بیمه را دریافت کنیم؟|How to get an insurance claim paid
09|چگونه افراد تحت تکفل را بیمه کنیم؟|How to insure your dependants
10|چگونه یک قرارداد خرید و فروش تنظیم کنیم؟|How to draw up a sale contract
10|قرارداد شراکت تجاری چه بندهایی باید داشته باشد؟|What a business partnership agreement should contain
10|چگونه از شریک تجاری متخلف شکایت کنیم؟|How to take action against a partner in breach
10|چگونه قرارداد را فسخ کنیم؟|How to terminate a contract
10|وجه التزام و جریمه تأخیر چیست؟|Agreed penalties and late-performance fines explained
10|چگونه قرارداد پیمانکاری تنظیم کنیم؟|How to draw up a contractor agreement
10|داوری تجاری چیست و چگونه انجام می‌شود؟|Commercial arbitration and how it works
10|چگونه برند و علامت تجاری ثبت کنیم؟|How to register a brand or trademark
10|چگونه اختراع و مالکیت فکری خود را ثبت کنیم؟|How to register a patent and intellectual property
10|چگونه خسارت ناشی از انجام‌نشدن تعهدات را مطالبه کنیم؟|Claiming damages when obligations are not met
11|چگونه یک سازمان مردم‌نهاد تأسیس کنیم؟|How to found an NGO
11|نحوه دریافت مجوز فعالیت NGO|Getting an NGO operating permit
11|چگونه مؤسسه خیریه ثبت کنیم؟|How to register a charity
11|چگونه انجمن صنفی تأسیس کنیم؟|How to found a trade association
11|چگونه انجمن علمی یا فرهنگی تشکیل دهیم؟|How to form a scientific or cultural association
11|چگونه شرکت تعاونی ثبت کنیم؟|How to register a cooperative
11|شرایط دریافت کمک مالی برای خیریه‌ها چیست؟|Rules for charities receiving donations
11|تکالیف مالیاتی مؤسسات غیرانتفاعی|Tax duties of non-profit institutions
11|نحوه تغییر اعضای هیئت‌مدیره انجمن‌ها|Changing an association's board members
11|نحوه تمدید مجوز فعالیت سازمان‌های مردم‌نهاد|Renewing an NGO's operating permit
12|چگونه از فروشگاه اینترنتی شکایت کنیم؟|How to complain about an online shop
12|چگونه کلاهبرداری اینترنتی را گزارش کنیم؟|How to report online fraud
12|چگونه بابت کالای معیوب شکایت کنیم؟|How to complain about faulty goods
12|چگونه از بانک شکایت کنیم؟|How to complain about a bank
12|چگونه از شرکت بیمه شکایت کنیم؟|How to complain about an insurance company
12|چگونه از اپراتور تلفن همراه شکایت کنیم؟|How to complain about a mobile operator
12|چگونه از شرکت ساختمانی یا پیمانکار شکایت کنیم؟|How to complain about a builder or contractor
12|چگونه اعتبار و هویت یک شرکت را بررسی کنیم؟|How to check a company's identity and standing
12|چگونه وکالت‌نامه رسمی تنظیم یا باطل کنیم؟|How to draw up or revoke a formal power of attorney
12|چگونه از جعل سند و کلاهبرداری در معاملات جلوگیری کنیم؟|How to avoid forged documents and fraud in deals
13|اگر از خانه‌مان دزدی شد، چه کنیم؟|Our home was burgled: what to do
13|اگر از مغازه یا کارخانه سرقت شد، چه کنیم؟|A shop or factory was robbed: what to do
13|اگر خودرویمان دزدیده شد، چه کنیم؟|Our car was stolen: what to do
13|اگر گوشی موبایلمان را دزدیدند، چه کنیم؟|Our phone was stolen: what to do
13|اگر مدارک هویتی و بانکی گم شدند، چه کنیم؟|ID or bank documents were lost: what to do
13|اگر راننده مقصر فرار کرد، چه کنیم؟|The driver at fault fled: what to do
13|اگر طرف مقابل بیمه نداشت، چه کنیم؟|The other driver had no insurance: what to do
13|چگونه خسارت و افت قیمت خودرو را بگیریم؟|Getting paid for car damage and loss of value
13|اگر به خودروی پارک‌شده ما خسارت زدند، چه کنیم؟|Our parked car was damaged: what to do
13|اگر در تصادف مصدوم شدیم، چه کنیم؟|We were injured in an accident: what to do
13|اگر کسی به ما حمله کرد، چه کنیم؟|Someone attacked us: what to do
13|اگر کسی ما را تهدید کرد، چه کنیم؟|Someone threatened us: what to do
13|اگر مورد توهین یا افترا قرار گرفتیم، چه کنیم؟|We were insulted or defamed: what to do
13|چگونه به پزشکی قانونی مراجعه کنیم؟|How to go to the Legal Medicine Organization
13|در صورت خشونت خانگی به کجا مراجعه کنیم؟|Domestic violence: where to turn
13|اگر همسایه به ملک ما خسارت زد، چه کنیم؟|A neighbour damaged our property: what to do
13|اگر کسی ملک ما را تصرف کرد، چه کنیم؟|Someone occupied our property: what to do
13|اگر مستأجر ملک را تخلیه نکرد، چه کنیم؟|The tenant will not leave: what to do
13|اگر مالک پول پیش را پس نداد، چه کنیم؟|The landlord will not return the deposit: what to do
13|اگر ساختمان مجاور به خانه ما آسیب زد، چه کنیم؟|Building work next door damaged our home: what to do
13|اگر از حساب بانکی ما پول برداشت شد، چه کنیم؟|Money was taken from our bank account: what to do
13|اگر قربانی کلاهبرداری شدیم، چه کنیم؟|We were defrauded: what to do
13|اگر پول را اشتباهی به حساب دیگری واریز کردیم، چه کنیم؟|We paid money into the wrong account: what to do
13|اگر فروشنده پول گرفت و کالا تحویل نداد، چه کنیم؟|The seller took the money and delivered nothing: what to do
13|اگر کسی بدهی خود را پرداخت نکرد، چه کنیم؟|Someone did not pay what they owe: what to do
13|اگر شریک تجاری به تعهداتش عمل نکرد، چه کنیم؟|A business partner broke their commitments: what to do
13|اگر کارمند یا کارفرما مرتکب تخلف شد، چه کنیم؟|An employee or employer broke the rules: what to do
13|اگر پیمانکار کار را نیمه‌تمام رها کرد، چه کنیم؟|A contractor left the job unfinished: what to do
13|اگر اسناد یا اموال شرکت مفقود شدند، چه کنیم؟|Company documents or assets went missing: what to do
13|اگر مشتری کالا را تحویل گرفت و پول نداد، چه کنیم؟|A customer took the goods and did not pay: what to do"""
GROUPS13 = {121:("سرقت و مفقودی","Theft and loss"),126:("تصادف و خسارت خودرو","Accidents and car damage"),131:("درگیری و تهدید","Assault and threats"),
            136:("املاک و همسایگی","Property and neighbours"),141:("مالی و کلاهبرداری","Money and fraud"),146:("اختلافات کسب‌وکار","Business disputes")}
CORE = {1,2,3,4,5,7,11,12,13,32,31,36,21,24,61,93,97,51,52,43,101}
URGENT = {121,126,131,132,134,135,141,142}
SEE = {128: 18, 138: 8, 33: 32}   # one reference guide, two ways in

def main():
    cats = [dict(id=c[0], slug=c[1], fa=c[2], en=c[3], desc=dict(fa=c[4], en=c[5])) for c in CATS]
    topics, group = [], None
    for i, line in enumerate(T.strip().splitlines(), 1):
        cat, fa, en = line.split("|")
        if i in GROUPS13: group = GROUPS13[i]
        t = dict(id=i, cat=cat, fa=fa, en=en, status="planned", slug=None,
                 priority="core" if i in CORE else "urgent" if i in URGENT else None)
        if cat == "13": t["group"] = dict(fa=group[0], en=group[1])
        if i in SEE: t["see"] = SEE[i]
        topics.append(t)
    assert len(topics) == 150, len(topics)
    out = ROOT / "data" / "guides"; out.mkdir(parents=True, exist_ok=True)
    (out / "categories.json").write_text(json.dumps(cats, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tp = out / "topics.json"
    if tp.exists():   # keep status and slug of guides already written
        old = {t["id"]: t for t in json.loads(tp.read_text(encoding="utf-8"))}
        for t in topics:
            if t["id"] in old: t["status"], t["slug"] = old[t["id"]]["status"], old[t["id"]]["slug"]
    tp.write_text(json.dumps(topics, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(cats), "sections,", len(topics), "topics,", sum(1 for t in topics if t["priority"] == "core"), "core,", sum(1 for t in topics if t["priority"] == "urgent"), "urgent")

if __name__ == "__main__":
    main()
