#!/usr/bin/env python3
"""Phase 1 samples (5 Dec 2026): 10 artists and 20 works checked against their sources, plus the museums that hold the
works. Merges the checked facts into the database records and marks them "verified". Run once; afterwards the
records are edited by hand. Each fact here was read in the source listed with it on 5 Dec 2026.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
CHECKED = {"fa": "۱۴ آذر ۱۴۰۵", "en": "5 December 2026"}
DISC = {"fa": "این پرونده بر پایه‌ی منابع عمومی نوشته شده و فرد یا نهاد موضوع آن پیش از انتشار آن را بازبینی نکرده است.",
        "en": "This record is based on public sources and was not reviewed by its subject before publication."}


def S(title, url):
    return {"title": title, "url": url}


WIKI = lambda page, label=None: S(f"Wikipedia: {label or page.replace('_', ' ')}", f"https://en.wikipedia.org/wiki/{page}")

ARTISTS = {
 "A178": dict(
  born=1964, life="living", periods=["contemporary"], styles=["persian-classical-music"],
  tagline={"fa": "نوازنده‌ی کمانچه و آهنگساز؛ پلی میان موسیقی دستگاهی ایرانی و همنوازی با نوازندگان جهان",
           "en": "Kamancheh player and composer, bridging Persian classical music and collaborations with musicians worldwide"},
  summary={"fa": "کیهان کلهر سال ۱۹۶۴ به دنیا آمد و نوازنده‌ی کمانچه و سه‌تار است. با گروه «غزل» در کنار شجاعت حسین خان و سوپان چودری نواخته و از اعضای پیشین گروه جاده‌ی ابریشم بوده است. آلبوم‌هایش با هنرمندانی از ایران، ترکیه، آمریکا و مالی ضبط شده‌اند، از «شب، سکوت، کویر» با محمدرضا شجریان (۲۰۰۰) تا «آسمان همه‌جا یک رنگ است» با تومانی دیاباته (۲۰۲۳)، و چند بار نامزد جایزه‌ی گرمی شده‌اند.",
           "en": "Kayhan Kalhor was born in 1964 and plays the kamancheh and setar. He has performed with the group Ghazal alongside Shujaat Husain Khan and Swapan Chaudhuri, and is a former member of the Silk Road Ensemble. His albums have been recorded with artists from Iran, Türkiye, the United States and Mali, from Night, Silence, Desert with Mohammad Reza Shajarian (2000) to The Sky Is the Same Colour Everywhere with Toumani Diabaté (2023), and have received several Grammy nominations."},
  summary_src=[1],
  highlights_title={"fa": "چند آلبوم", "en": "Selected albums"},
  highlights=[
   {"title": {"fa": "شب، سکوت، کویر (۲۰۰۰)", "en": "Night, Silence, Desert (2000)"}, "text": {"fa": "با محمدرضا شجریان", "en": "With Mohammad Reza Shajarian"}, "src": [1]},
   {"title": {"fa": "باد (۲۰۰۶)", "en": "The Wind (2006)"}, "text": {"fa": "با اردال ارزنجان", "en": "With Erdal Erzincan"}, "src": [1]},
   {"title": {"fa": "شهر خاموش (۲۰۰۸)", "en": "Silent City (2008)"}, "text": {"fa": "با گروه بروکلین رایدر", "en": "With Brooklyn Rider"}, "src": [1]},
   {"title": {"fa": "آسمان همه‌جا یک رنگ است (۲۰۲۳)", "en": "The Sky Is the Same Colour Everywhere (2023)"}, "text": {"fa": "با تومانی دیاباته", "en": "With Toumani Diabaté"}, "src": [1]}],
  sources=[WIKI("Kayhan_Kalhor"), S("Boston Symphony Orchestra: Kayhan Kalhor", "https://www.bso.org/profiles/kayhan-kalhor")],
  meta={"fa": "کیهان کلهر، نوازنده‌ی کمانچه و آهنگساز ایرانی متولد ۱۹۶۴: زندگی، گروه‌ها، آلبوم‌ها و همکاری‌های جهانی، با منبع.",
        "en": "Kayhan Kalhor, Iranian kamancheh player and composer born in 1964: life, ensembles, albums and collaborations, with sources."}),
 "A179": dict(
  born=1951, born_place={"fa": "تهران", "en": "Tehran"}, born_src=[1], life="living", periods=["post-war", "contemporary"], styles=["persian-classical-music"],
  tagline={"fa": "آهنگساز و نوازنده‌ی تار و سه‌تار؛ از چهره‌های اصلی موسیقی ایرانی معاصر",
           "en": "Composer and tar and setar player, one of the leading figures of contemporary Persian music"},
  summary={"fa": "حسین علیزاده سال ۱۹۵۱ در تهران به دنیا آمد. تار، سه‌تار، سلانه و شورانگیز می‌نوازد. «نی‌نوا» (۱۹۸۳) به آهنگسازی او از آثار شناخته‌شده‌ی موسیقی ارکسترال ایرانی است. برای فیلم‌هایی چون «گبه» (۱۹۹۵)، «زمانی برای مستی اسب‌ها» (۲۰۰۰) و «لاک‌پشت‌ها هم پرواز می‌کنند» (۲۰۰۴) موسیقی ساخته و آلبوم «بی‌پایان» با جیوان گاسپاریان (۲۰۰۶) نامزد جایزه‌ی گرمی شد.",
           "en": "Hossein Alizadeh was born in Tehran in 1951. He plays the tar, setar, sallaneh and shurangiz. His Neynava (1983) is one of the best-known works of Iranian orchestral music. He has scored films including Gabbeh (1995), A Time for Drunken Horses (2000) and Turtles Can Fly (2004), and The Endless Vision with Djivan Gasparyan (2006) received a Grammy nomination."},
  summary_src=[1],
  highlights_title={"fa": "چند اثر", "en": "Selected works"},
  highlights=[
   {"title": {"fa": "نی‌نوا (۱۹۸۳)", "en": "Neynava (1983)"}, "text": {"fa": "آهنگسازی برای نی و ارکستر زهی", "en": "Composition for ney and string orchestra"}, "src": [1]},
   {"title": {"fa": "ترکمن (۱۹۸۹)", "en": "Torkaman (1989)"}, "text": {"fa": "سه‌تار", "en": "Setar"}, "src": [1]},
   {"title": {"fa": "بی‌پایان (۲۰۰۶)", "en": "The Endless Vision (2006)"}, "text": {"fa": "با جیوان گاسپاریان؛ نامزد گرمی", "en": "With Djivan Gasparyan; Grammy nomination"}, "src": [1]}],
  sources=[WIKI("Hossein_Alizadeh")],
  meta={"fa": "حسین علیزاده، آهنگساز و نوازنده‌ی تار متولد ۱۹۵۱ تهران: نی‌نوا، موسیقی فیلم و آلبوم‌ها، با منبع.",
        "en": "Hossein Alizadeh, composer and tar player born in Tehran in 1951: Neynava, film scores and albums, with sources."}),
 "A192": dict(
  born=1972, born_place={"fa": "همایون‌شهر، استان اصفهان", "en": "Homayoun Shahr, Isfahan province"}, born_src=[1], life="living", periods=["contemporary"], styles=[],
  tagline={"fa": "فیلم‌ساز و نویسنده؛ برنده‌ی دو جایزه‌ی اسکار بهترین فیلم بین‌المللی",
           "en": "Film-maker and writer, winner of two Academy Awards for best international film"},
  summary={"fa": "اصغر فرهادی سال ۱۹۷۲ در همایون‌شهر اصفهان به دنیا آمد. کارشناسی هنرهای نمایشی را از دانشگاه تهران و کارشناسی ارشد کارگردانی تئاتر را از دانشگاه تربیت مدرس گرفت. «جدایی نادر از سیمین» (۲۰۱۱) خرس طلایی برلین و اسکار بهترین فیلم خارجی‌زبان (۲۰۱۲) را برد و «فروشنده» (۲۰۱۶) دومین اسکار او را در ۲۰۱۷ به دست آورد.",
           "en": "Asghar Farhadi was born in Homayoun Shahr, Isfahan province, in 1972. He holds a BA in dramatic arts from the University of Tehran and an MA in stage direction from Tarbiat Modares University. A Separation (2011) won the Golden Bear in Berlin and the Academy Award for best foreign language film (2012), and The Salesman (2016) brought his second Academy Award in 2017."},
  summary_src=[1],
  highlights_title={"fa": "چند فیلم", "en": "Selected films"},
  highlights=[
   {"title": {"fa": "چهارشنبه‌سوری (۲۰۰۶)", "en": "Fireworks Wednesday (2006)"}, "text": {"fa": "", "en": ""}, "src": [1]},
   {"title": {"fa": "درباره‌ی الی (۲۰۰۹)", "en": "About Elly (2009)"}, "text": {"fa": "", "en": ""}, "src": [1]},
   {"title": {"fa": "جدایی نادر از سیمین (۲۰۱۱)", "en": "A Separation (2011)"}, "text": {"fa": "خرس طلایی برلین؛ اسکار ۲۰۱۲", "en": "Golden Bear, Berlin; Academy Award 2012"}, "src": [1]},
   {"title": {"fa": "فروشنده (۲۰۱۶)", "en": "The Salesman (2016)"}, "text": {"fa": "اسکار ۲۰۱۷", "en": "Academy Award 2017"}, "src": [1]}],
  sources=[WIKI("Asghar_Farhadi")],
  meta={"fa": "اصغر فرهادی، فیلم‌ساز ایرانی متولد ۱۹۷۲: تحصیلات، فیلم‌ها، خرس طلایی و دو اسکار، با منبع.",
        "en": "Asghar Farhadi, Iranian film-maker born in 1972: education, films, the Golden Bear and two Academy Awards, with sources."}),
 "A081": dict(
  born=1937, born_place={"fa": "تهران", "en": "Tehran"}, born_src=[1], life="living", periods=["post-war", "contemporary"], styles=["saqqakhaneh"],
  tagline={"fa": "پیکرتراش و پیشگام جنبش سقاخانه؛ خالق مجموعه‌ی «هیچ»",
           "en": "Sculptor and pioneer of the Saqqakhaneh movement, creator of the Heech series"},
  summary={"fa": "پرویز تناولی سال ۱۹۳۷ در تهران به دنیا آمد و از ۱۹۸۹ تابعیت ایران و کانادا را دارد. از پیشگامان جنبش «سقاخانه» است که نقش‌مایه‌های سنتی ایرانی را به هنر مدرن آورد. مجموعه‌ی «هیچ» او واژه‌ی فارسی «هیچ» را با حروف نستعلیق به حجم سه‌بعدی تبدیل می‌کند. آثارش در مجموعه‌ی موزه‌ی بریتانیا، موزه‌ی متروپولیتن و موزه‌ی آقاخان نگهداری می‌شود.",
           "en": "Parviz Tanavoli was born in Tehran in 1937 and has held Iranian and Canadian citizenship since 1989. He is a pioneer of the Saqqakhaneh movement, which brought traditional Iranian motifs into modern art. His Heech series turns the Persian word for \"nothing\", written in nasta'liq letters, into three-dimensional form. His work is held by the British Museum, the Metropolitan Museum of Art and the Aga Khan Museum."},
  summary_src=[1, 2],
  sources=[WIKI("Parviz_Tanavoli"), S("Tate: Parviz Tanavoli", "https://tate.org.uk/art/artists/parviz-tanavoli-15957")],
  meta={"fa": "پرویز تناولی، پیکرتراش ایرانی متولد ۱۹۳۷: جنبش سقاخانه، مجموعه‌ی هیچ و آثار در موزه‌های جهان، با منبع.",
        "en": "Parviz Tanavoli, Iranian sculptor born in 1937: the Saqqakhaneh movement, the Heech series and works in world museums, with sources."}),
 "A128": dict(
  born=1935, born_place={"fa": "منچستر", "en": "Manchester"}, born_src=[1], life="living", periods=["post-war", "contemporary"], styles=[],
  tagline={"fa": "معمار؛ برنده‌ی جایزه‌ی پریتزکر ۱۹۹۹ و بنیان‌گذار فاستر و همکاران",
           "en": "Architect, 1999 Pritzker Prize laureate and founder of Foster + Partners"},
  summary={"fa": "نورمن فاستر سال ۱۹۳۵ در منچستر به دنیا آمد و سال ۱۹۶۷ دفتر فاستر و همکاران را در لندن بنیان گذاشت. جایزه‌ی پریتزکر ۱۹۹۹ را برد. از کارهای شناخته‌شده‌اش ساختمان تازه‌ی پارلمان آلمان در رایشستاگ برلین، فرودگاه بین‌المللی چک‌لپ‌کاک هنگ‌کنگ، ساختمان بانک HSBC در هنگ‌کنگ و برج کامرتس‌بانک فرانکفورت است.",
           "en": "Norman Foster was born in Manchester in 1935 and founded Foster + Partners in London in 1967. He received the 1999 Pritzker Prize. His best-known works include the new German Parliament in the Reichstag in Berlin, Chek Lap Kok International Airport and the HSBC building in Hong Kong, and the Commerzbank headquarters in Frankfurt."},
  summary_src=[1],
  sources=[S("Pritzker Architecture Prize: biography of Norman Foster", "https://www.pritzkerprize.com/biography-norman-foster"), WIKI("Reichstag_dome")],
  meta={"fa": "نورمن فاستر، معمار بریتانیایی متولد ۱۹۳۵ و برنده‌ی پریتزکر ۱۹۹۹: گنبد رایشستاگ و دیگر آثار، با منبع.",
        "en": "Norman Foster, British architect born in 1935 and 1999 Pritzker laureate: the Reichstag dome and other works, with sources."}),
 "A142": dict(
  born=1933, born_place={"fa": "ماتوزینیوش، کنار پورتو", "en": "Matosinhos, near Porto"}, born_src=[1], life="living", periods=["post-war", "contemporary"], styles=[],
  tagline={"fa": "معمار پرتغالی؛ برنده‌ی جایزه‌ی پریتزکر ۱۹۹۲", "en": "Portuguese architect, 1992 Pritzker Prize laureate"},
  summary={"fa": "آلوارو سیزا ۲۵ ژوئن ۱۹۳۳ در ماتوزینیوش، شهری ساحلی در شمال پورتو، به دنیا آمد و جایزه‌ی پریتزکر ۱۹۹۲ را برد. از نخستین کارهایش رستوران و چای‌خانه‌ی بوآ نوا روی صخره‌های ساحل ماتوزینیوش است. موزه‌ی هنر معاصر سرالوش در پورتو (۱۹۹۹)، مجتمع مسکونی بوسا و دانشکده‌ی معماری دانشگاه پورتو از دیگر آثار اوست.",
           "en": "Álvaro Siza was born on 25 June 1933 in Matosinhos, a coastal town just north of Porto, and received the 1992 Pritzker Prize. One of his first works is the Boa Nova restaurant and tea house on the rocks of the Matosinhos shore. The Serralves Museum of Contemporary Art in Porto (1999), the Bouça housing complex and the Faculty of Architecture of the University of Porto are among his other works."},
  summary_src=[1, 2],
  sources=[S("Pritzker Architecture Prize: Álvaro Siza, 1992 laureate", "https://pritzkerprize.com/laureates/1992"), WIKI("Serralves")],
  meta={"fa": "آلوارو سیزا، معمار پرتغالی متولد ۱۹۳۳ و برنده‌ی پریتزکر ۱۹۹۲: چای‌خانه‌ی بوآ نوا، موزه‌ی سرالوش و دیگر آثار.",
        "en": "Álvaro Siza, Portuguese architect born in 1933 and 1992 Pritzker laureate: the Boa Nova tea house, Serralves Museum and other works."}),
 "A143": dict(
  born=1952, born_place={"fa": "پورتو", "en": "Porto"}, born_src=[1], life="living", periods=["contemporary"], styles=[],
  tagline={"fa": "معمار پرتغالی؛ برنده‌ی جایزه‌ی پریتزکر ۲۰۱۱", "en": "Portuguese architect, 2011 Pritzker Prize laureate"},
  summary={"fa": "ادواردو سوتو د مورا سال ۱۹۵۲ در پورتو به دنیا آمد و جایزه‌ی پریتزکر ۲۰۱۱ را برد. ورزشگاه شهرداری براگا (۲۰۰۳) که در دل یک معدن سنگ ساخته شده، از شناخته‌شده‌ترین کارهای اوست. موزه‌ی پائولا رگو در کاشکایش (۲۰۰۸)، برج بورگو در پورتو و تبدیل صومعه‌ی سانتا ماریا دو بورو به هتل از دیگر آثار اوست.",
           "en": "Eduardo Souto de Moura was born in Porto in 1952 and received the 2011 Pritzker Prize. The Braga Municipal Stadium (2003), carved into a rock quarry, is one of his best-known works. The Paula Rego Museum in Cascais (2008), the Burgo Tower in Porto and the conversion of the Santa Maria do Bouro monastery are among his other works."},
  summary_src=[1, 2],
  sources=[S("Pritzker Architecture Prize: Eduardo Souto de Moura, 2011 laureate", "https://www.pritzkerprize.com/laureates/2011"), WIKI("Est%C3%A1dio_Municipal_de_Braga", "Estádio Municipal de Braga")],
  meta={"fa": "ادواردو سوتو د مورا، معمار پرتغالی متولد ۱۹۵۲ و برنده‌ی پریتزکر ۲۰۱۱: ورزشگاه براگا و دیگر آثار، با منبع.",
        "en": "Eduardo Souto de Moura, Portuguese architect born in 1952 and 2011 Pritzker laureate: the Braga stadium and other works."}),
 "A130": dict(
  born=1941, born_place={"fa": "اوساکا", "en": "Osaka"}, born_src=[2], life="living", periods=["contemporary"], styles=[],
  tagline={"fa": "معمار ژاپنی خودآموخته؛ برنده‌ی جایزه‌ی پریتزکر ۱۹۹۵", "en": "Self-taught Japanese architect, 1995 Pritzker Prize laureate"},
  summary={"fa": "تادائو آندو در منطقه‌ی اوساکا به دنیا آمد، بزرگ شد و همان‌جا کار می‌کند. معماری خودآموخته است، بی‌مدرک دانشگاهی و بی‌شاگردی نزد استادی، و جایزه‌ی پریتزکر ۱۹۹۵ را برد. کلیسای نور در ایباراکی اوساکا (۱۹۸۹)، کلیسای روی آب در هوکایدو (۱۹۸۸) و موزه‌ی هنر معاصر ناوشیما (۱۹۹۲) از کارهای شناخته‌شده‌ی اوست.",
           "en": "Tadao Ando was born, raised and works in the Osaka area. He is a self-taught architect, with no architectural degree or training under a master, and received the 1995 Pritzker Prize. The Church of the Light in Ibaraki, Osaka (1989), the Church on the Water in Hokkaido (1988) and the Naoshima Contemporary Art Museum (1992) are among his best-known works."},
  summary_src=[1],
  sources=[S("Pritzker Architecture Prize: Tadao Ando, 1995 laureate", "https://www.pritzkerprize.com/laureates/1995"),
           S("Britannica: Tadao Andō", "https://www.britannica.com/biography/Ando-Tadao")],
  meta={"fa": "تادائو آندو، معمار خودآموخته‌ی ژاپنی و برنده‌ی پریتزکر ۱۹۹۵: کلیسای نور و دیگر آثار، با منبع.",
        "en": "Tadao Ando, self-taught Japanese architect and 1995 Pritzker laureate: the Church of the Light and other works."}),
 "A089": dict(
  born=1950, born_place={"fa": "همپستد، لندن", "en": "Hampstead, London"}, born_src=[1], life="living", periods=["contemporary"], styles=["contemporary-sculpture"],
  tagline={"fa": "پیکرتراش بریتانیایی؛ برنده‌ی جایزه‌ی ترنر ۱۹۹۴ و خالق «فرشته‌ی شمال»",
           "en": "British sculptor, 1994 Turner Prize winner and creator of the Angel of the North"},
  summary={"fa": "آنتونی گورملی ۳۰ اوت ۱۹۵۰ در همپستد لندن به دنیا آمد. جایزه‌ی ترنر ۱۹۹۴ را برای «میدانی برای جزایر بریتانیا» برد و سال ۲۰۱۴ لقب شوالیه گرفت. «فرشته‌ی شمال» (۱۹۹۸) در گیتس‌هد و «جایی دیگر»، صد پیکره‌ی چدنی در ساحل کرازبی، از شناخته‌شده‌ترین آثار عمومی اوست.",
           "en": "Antony Gormley was born on 30 August 1950 in Hampstead, London. He won the 1994 Turner Prize for Field for the British Isles and was knighted in 2014. The Angel of the North (1998) in Gateshead and Another Place, a hundred cast-iron figures on Crosby Beach, are among his best-known public works."},
  summary_src=[1],
  sources=[WIKI("Antony_Gormley"), S("Royal Academy: Sir Antony Gormley RA", "https://royalacademy.org.uk:443/art-artists/name/53")],
  meta={"fa": "آنتونی گورملی، پیکرتراش بریتانیایی متولد ۱۹۵۰: جایزه‌ی ترنر، فرشته‌ی شمال و جایی دیگر، با منبع.",
        "en": "Antony Gormley, British sculptor born in 1950: the Turner Prize, the Angel of the North and Another Place, with sources."}),
 "A127": dict(
  born=1950, died=2016, born_place={"fa": "بغداد", "en": "Baghdad"}, born_src=[1], died_src=[1], life="deceased", periods=["contemporary"], styles=[],
  tagline={"fa": "معمار؛ نخستین زن برنده‌ی جایزه‌ی پریتزکر (۲۰۰۴)", "en": "Architect, the first woman to receive the Pritzker Prize (2004)"},
  summary={"fa": "زها حدید سال ۱۹۵۰ در بغداد به دنیا آمد و در ۲۰۱۶ درگذشت. سال ۲۰۰۴ نخستین زنی شد که جایزه‌ی پریتزکر را برد. ایستگاه آتش‌نشانی ویترا در آلمان (۱۹۹۳)، پرش اسکی برگیزل در اینسبروک (۲۰۰۲)، مرکز علمی فائنو در ولفسبورگ (۲۰۰۵) و مرکز ورزش‌های آبی لندن که برای المپیک ۲۰۱۲ ساخته شد، از کارهای اوست.",
           "en": "Zaha Hadid was born in Baghdad in 1950 and died in 2016. In 2004 she became the first woman to receive the Pritzker Prize. The Vitra Fire Station in Germany (1993), the Bergisel Ski Jump in Innsbruck (2002), the Phaeno Science Center in Wolfsburg (2005) and the London Aquatics Centre built for the 2012 Olympics are among her works."},
  summary_src=[1, 2],
  sources=[S("Pritzker Architecture Prize: Zaha Hadid, 2004 laureate", "https://www.pritzkerprize.com/laureates/2004"), WIKI("London_Aquatics_Centre")],
  meta={"fa": "زها حدید (۱۹۵۰–۲۰۱۶)، نخستین زن برنده‌ی پریتزکر: آثار و مرکز ورزش‌های آبی لندن، با منبع.",
        "en": "Zaha Hadid (1950–2016), the first woman to receive the Pritzker Prize: her works and the London Aquatics Centre, with sources."}),
}

MUSEUMS = {
 "M-louvre": dict(slug="louvre", name={"fa": "موزه‌ی لوور", "en": "Louvre Museum"}, city={"fa": "پاریس", "en": "Paris"}, country="fr", founded=1793,
   tagline={"fa": "از پربازدیدترین موزه‌های جهان، در کاخ سلطنتی سابق پاریس", "en": "One of the world's most visited museums, in a former royal palace in Paris"},
   summary={"fa": "لوور در کاخ سلطنتی سابق فرانسه در مرکز پاریس است و سال ۱۷۹۳ به‌عنوان موزه گشوده شد. مجموعه‌اش از آثار باستانی مصر و میان‌رودان و ایران تا نقاشی اروپایی را در بر می‌گیرد.",
            "en": "The Louvre occupies the former French royal palace in central Paris and opened as a museum in 1793. Its collection runs from the antiquities of Egypt, Mesopotamia and Iran to European painting."},
   sources=[WIKI("Louvre")]),
 "M-met": dict(slug="metropolitan-museum-of-art", name={"fa": "موزه‌ی هنر متروپولیتن", "en": "The Metropolitan Museum of Art"}, city={"fa": "نیویورک", "en": "New York"}, country="us", founded=1870,
   tagline={"fa": "بزرگ‌ترین موزه‌ی هنر آمریکا، با بخش بزرگ هنر ایرانی و اسلامی", "en": "The largest art museum in the United States, with a major Iranian and Islamic art collection"},
   summary={"fa": "موزه‌ی متروپولیتن سال ۱۸۷۰ در نیویورک بنیان گذاشته شد. بخش هنر اسلامی و بخش خاور نزدیک باستان آن آثار مهمی از ایران، از هخامنشی و ساسانی تا صفوی، دارند و تصویر بسیاری از آثار مالکیت عمومی آن آزادانه منتشر شده است.",
            "en": "The Metropolitan Museum of Art was founded in New York in 1870. Its Islamic and Ancient Near Eastern departments hold important works from Iran, from the Achaemenid and Sasanian eras to the Safavids, and images of its public-domain works are released openly."},
   sources=[WIKI("Metropolitan_Museum_of_Art"), S("The Met: Open Access", "https://www.metmuseum.org/about-the-met/policies-and-documents/open-access")]),
 "M-khm": dict(slug="kunsthistorisches-museum", name={"fa": "موزه‌ی تاریخ هنر وین", "en": "Kunsthistorisches Museum"}, city={"fa": "وین", "en": "Vienna"}, country="at", founded=1891,
   tagline={"fa": "مجموعه‌ی هنری خاندان هابسبورگ و بزرگ‌ترین مجموعه‌ی آثار بروگل", "en": "The Habsburg art collections and the largest group of Bruegel paintings"},
   summary={"fa": "موزه‌ی تاریخ هنر وین سال ۱۸۹۱ گشوده شد و مجموعه‌های هنری خاندان هابسبورگ را نگه می‌دارد. «شکارچیان در برف» پیتر بروگل در گالری نقاشی آن است.",
            "en": "The Kunsthistorisches Museum in Vienna opened in 1891 and holds the art collections of the Habsburgs. Pieter Bruegel's Hunters in the Snow hangs in its picture gallery."},
   sources=[WIKI("Kunsthistorisches_Museum"), S("Kunsthistorisches Museum: Hunters in the Snow (Winter)", "https://khm.at/en/object/327")]),
 "M-prado": dict(slug="museo-del-prado", name={"fa": "موزه‌ی پرادو", "en": "Museo del Prado"}, city={"fa": "مادرید", "en": "Madrid"}, country="es", founded=1819,
   tagline={"fa": "موزه‌ی ملی اسپانیا و خانه‌ی «ندیمه‌ها»ی ولاسکز", "en": "Spain's national art museum and home of Velázquez's Las Meninas"},
   summary={"fa": "پرادو سال ۱۸۱۹ در مادرید گشوده شد و از مهم‌ترین مجموعه‌های نقاشی اروپایی را دارد، از جمله آثار ولاسکز، گویا و ال گرکو.",
            "en": "The Prado opened in Madrid in 1819 and holds one of the most important collections of European painting, including works by Velázquez, Goya and El Greco."},
   sources=[WIKI("Museo_del_Prado")]),
 "M-national-gallery": dict(slug="national-gallery-london", name={"fa": "نشنال گالری لندن", "en": "The National Gallery, London"}, city={"fa": "لندن", "en": "London"}, country="gb", founded=1824,
   tagline={"fa": "گنجینه‌ی نقاشی اروپایی در میدان ترافالگار", "en": "European painting on Trafalgar Square"},
   summary={"fa": "نشنال گالری سال ۱۸۲۴ در لندن بنیان گذاشته شد و نقاشی اروپایی از قرن سیزدهم تا آغاز قرن بیستم را نگه می‌دارد. ورود به آن رایگان است.",
            "en": "The National Gallery was founded in London in 1824 and holds European painting from the 13th to the early 20th century. Admission is free."},
   sources=[WIKI("National_Gallery"), S("The National Gallery: The Arnolfini Portrait", "https://www.nationalgallery.org.uk/paintings/jan-van-eyck-the-arnolfini-portrait")]),
 "M-va": dict(slug="victoria-and-albert-museum", name={"fa": "موزه‌ی ویکتوریا و آلبرت", "en": "Victoria and Albert Museum"}, city={"fa": "لندن", "en": "London"}, country="gb", founded=1852,
   tagline={"fa": "بزرگ‌ترین موزه‌ی هنر و طراحی کاربردی جهان؛ خانه‌ی فرش اردبیل", "en": "The world's largest museum of applied arts and design, home of the Ardabil Carpet"},
   summary={"fa": "موزه‌ی ویکتوریا و آلبرت سال ۱۸۵۲ در لندن بنیان گذاشته شد و هنرهای کاربردی و طراحی را نگه می‌دارد. فرش اردبیل را سال ۱۸۹۳ خرید.",
            "en": "The Victoria and Albert Museum was founded in London in 1852 and collects the applied arts and design. It bought the Ardabil Carpet in 1893."},
   sources=[WIKI("Victoria_and_Albert_Museum"), S("V&A: The Ardabil Carpet", "https://www.vam.ac.uk/articles/the-ardabil-carpet")]),
 "M-golestan": dict(slug="golestan-palace", name={"fa": "کاخ گلستان", "en": "Golestan Palace"}, city={"fa": "تهران", "en": "Tehran"}, country="ir", founded=None,
   tagline={"fa": "مجموعه‌ی کاخ‌های قاجاری تهران؛ میراث جهانی یونسکو", "en": "Tehran's Qajar palace complex, a UNESCO World Heritage site"},
   summary={"fa": "کاخ گلستان، از قدیمی‌ترین بناهای تهران، مجموعه‌ای از کاخ‌ها و تالارهای دوره‌ی قاجار است که در فهرست میراث جهانی یونسکو ثبت شده و امروز موزه است. تابلوی «تالار آینه» کمال‌الملک در آن نگهداری می‌شود.",
            "en": "Golestan Palace, among Tehran's oldest buildings, is a complex of Qajar-era palaces and halls inscribed on the UNESCO World Heritage List and now a museum. Kamal-ol-Molk's painting of the Hall of Mirrors is kept here."},
   sources=[WIKI("Golestan_Palace"), S("UNESCO World Heritage Centre: Golestan Palace", "https://whc.unesco.org/en/list/1422")]),
 "M-serralves": dict(slug="serralves", name={"fa": "بنیاد و موزه‌ی سرالوش", "en": "Serralves Foundation and Museum"}, city={"fa": "پورتو", "en": "Porto"}, country="pt", founded=1999,
   tagline={"fa": "موزه‌ی هنر معاصر پورتو، طراحی آلوارو سیزا", "en": "Porto's museum of contemporary art, designed by Álvaro Siza"},
   summary={"fa": "موزه‌ی هنر معاصر سرالوش با طراحی آلوارو سیزا ۶ ژوئن ۱۹۹۹ در پورتو گشوده شد. پارک و خانه‌ی سرالوش، نمونه‌ای از سبک آرت دکو، در همان مجموعه است.",
            "en": "The Serralves Museum of Contemporary Art, designed by Álvaro Siza, opened in Porto on 6 June 1999. The Serralves park and house, an example of Art Deco, are part of the same estate."},
   sources=[WIKI("Serralves")]),
}

# Works: facts, where they are, sources. Met objects are filled in from the Met record after review (met id).
WORKS = {
 "W323": dict(creator_person="Sultan Muhammad", title={"fa": "دربار کیومرث", "en": "The Court of Gayumars"}, creator_label={"fa": "منسوب به سلطان محمد", "en": "Attributed to Sultan Muhammad"},
   date={"fa": "حدود ۱۵۲۴–۱۵۲۵، تبریز", "en": "c. 1524–25, Tabriz"}, location={"fa": "موزه‌ی آقاخان، تورنتو (AKM165)", "en": "Aga Khan Museum, Toronto (AKM165)"},
   countries=["ca", "ir"], period="early-modern", style="safavid", medium={"fa": "آبرنگ مات، مرکب و طلا روی کاغذ", "en": "Opaque watercolour, ink and gold on paper"},
   dimensions={"fa": "۴۵ × ۳۰ سانتی‌متر", "en": "45 × 30 cm"},
   tagline={"fa": "برگی از شاهنامه‌ی شاه‌تهماسبی؛ از اوج‌های نگارگری ایرانی", "en": "A folio from the Shahnameh of Shah Tahmasp, a high point of Persian painting"},
   summary={"fa": "این نگاره برگی از شاهنامه‌ی شاه‌تهماسبی است که در تبریز برای شاه اسماعیل آغاز و در زمان شاه تهماسب کامل شد؛ نسخه‌ای با ۲۵۸ نگاره. کیومرث، نخستین شاه شاهنامه، بر تختی سنگی بر کوه نشسته و درباریانش پوست پلنگ پوشیده‌اند؛ آسمان طلایی و منظره تا حاشیه‌ی برگ پیش رفته است. نگاره به سلطان محمد نسبت داده می‌شود و در موزه‌ی آقاخان تورنتو است.",
            "en": "This painting is a folio from the Shahnameh of Shah Tahmasp, begun in Tabriz for Shah Ismail and completed under Shah Tahmasp; the manuscript has 258 paintings. Gayumars, the first king of the Shahnameh, sits on a rocky mountain throne among courtiers dressed in leopard skins, and the gold sky and landscape run into the margins. It is attributed to Sultan Muhammad and kept at the Aga Khan Museum in Toronto."},
   sources=[S("Aga Khan Museum: The Court of Kayumars (AKM165)", "https://collections.agakhanmuseum.org/collection/artifact/court-of-kayumars-akm165"), S("Smarthistory: The Court of Gayumars", "https://smarthistory.org/the-court-of-gayumars")]),
 "W333": dict(title={"fa": "فرش امپراتور", "en": "The Emperor's Carpet"}, creator_label={"fa": "کارگاه‌های دربار صفوی", "en": "Safavid court workshops"},
   date={"fa": "نیمه‌ی دوم قرن شانزدهم", "en": "Second half of the 16th century"}, museum="M-met", countries=["us", "ir"], period="early-modern", style="safavid",
   medium={"fa": "تار و پود ابریشم، پرز پشم، گره نامتقارن", "en": "Silk warp and weft, wool pile, asymmetrical knots"}, dimensions={"fa": "۷۵۹٫۵ × ۳۳۹٫۱ سانتی‌متر", "en": "759.5 × 339.1 cm"},
   tagline={"fa": "فرش باغ بهشتی صفوی که به کاخ امپراتور هابسبورگ رسید", "en": "A Safavid paradise-garden carpet that reached a Habsburg emperor's palace"},
   summary={"fa": "این فرش از بهترین آثار کارگاه‌های دربار صفوی در نیمه‌ی دوم قرن شانزدهم است. زمینه‌اش پر از گل و برگ پیچان، شاه‌عباسی و جانوران واقعی و افسانه‌ای است و کتیبه‌ای در حاشیه‌ی درونی، باغی بهاری را به باغ بهشت مانند می‌کند. ۷۵۹٫۵ در ۳۳۹٫۱ سانتی‌متر است و پس از ۱۶۹۸ به لئوپولد یکم، امپراتور هابسبورگ، رسید. موزه‌ی متروپولیتن آن را سال ۱۹۴۳ به دست آورد (شماره‌ی ۴۳.۱۲۱.۱).",
            "en": "This carpet is one of the finest works of the Safavid court workshops of the second half of the 16th century. Its field is filled with floral scrolls, palmettes and real and mythical animals, and an inscription in the inner border likens a spring garden to the Garden of Paradise. It measures 759.5 by 339.1 cm and, after 1698, belonged to the Habsburg emperor Leopold I. The Met acquired it in 1943 (43.121.1)."},
   sources=[S("The Met: The Emperor's Carpet (43.121.1)", "https://metmuseum.org/toah/works-of-art/43.121.1")]),
 "W320": dict(title={"fa": "بشقاب نقره با شکار قوچ به دست شاه", "en": "Plate with a king hunting rams"}, creator_label={"fa": "هنرمندان ساسانی", "en": "Sasanian artists"},
   date={"fa": "حدود میانه‌ی قرن پنجم تا میانه‌ی قرن ششم میلادی", "en": "c. mid-5th to mid-6th century CE"}, museum="M-met", countries=["us", "ir"], period="ancient", style="sasanian",
   medium={"fa": "نقره، زراندود با جیوه، مرصع با نیلو", "en": "Silver, mercury gilding, niello inlay"}, dimensions={"fa": "قطر ۲۱٫۹ سانتی‌متر", "en": "21.9 cm in diameter"},
   tagline={"fa": "نمونه‌ای از ظروف شاهانه‌ی نقره‌ی ساسانی", "en": "An example of Sasanian royal silverware"},
   summary={"fa": "این بشقاب نقره‌ی زراندود از دوره‌ی ساسانی، حدود میانه‌ی قرن پنجم تا میانه‌ی قرن ششم میلادی، شاهی را در حال شکار قوچ نشان می‌دهد. قطرش ۲۱٫۹ سانتی‌متر است و با زراندود جیوه‌ای و نیلو آراسته شده. موزه‌ی متروپولیتن آن را سال ۱۹۳۴ به دست آورد (شماره‌ی ۳۴.۳۳) و تصویرش مالکیت عمومی است.",
            "en": "This gilded silver plate from the Sasanian era, around the mid-5th to mid-6th century CE, shows a king hunting rams. It is 21.9 cm across and decorated with mercury gilding and niello. The Met acquired it in 1934 (34.33), and its image is in the public domain."},
   sources=[S("The Met: Plate with king hunting rams (34.33)", "https://www.metmuseum.org/art/collection/search/322973")]),
 "W335": dict(title={"fa": "کاسه با پیکره‌ی بر تخت و سواران", "en": "Bowl with Enthroned Figure and Horsemen"}, creator_label={"fa": "سفالگران ایرانی", "en": "Iranian potters"},
   date={"fa": "اواخر قرن دوازدهم تا اوایل قرن سیزدهم", "en": "Late 12th to early 13th century"}, museum="M-met", countries=["us", "ir"], period="medieval", style="seljuk",
   medium={"fa": "خمیر سنگ، لعاب سفید مات و نقاشی روی لعاب (مینایی)", "en": "Stonepaste, opaque white glaze, overglaze painting (mina'i)"}, dimensions={"fa": "قطر ۲۰ سانتی‌متر", "en": "20 cm in diameter"},
   tagline={"fa": "سفال مینایی ایران؛ نقاشی چندرنگ روی لعاب", "en": "Iranian mina'i ware: many-coloured painting over the glaze"},
   summary={"fa": "این کاسه از اواخر قرن دوازدهم تا اوایل قرن سیزدهم در ایران ساخته شده است. روی لعاب سفید مات آن پیکره‌ای بر تخت و سوارانی نقاشی شده، به روشی که مینایی نامیده می‌شود. قطرش ۲۰ سانتی‌متر است و در موزه‌ی متروپولیتن نگهداری می‌شود (شماره‌ی ۵۷.۳۶.۳).",
            "en": "This bowl was made in Iran in the late 12th to early 13th century. An enthroned figure and horsemen are painted over its opaque white glaze, in the technique known as mina'i. It is 20 cm across and held by The Met (57.36.3)."},
   sources=[S("The Met: Bowl with Enthroned Figure and Horsemen (57.36.3)", "https://www.metmuseum.org/art/collection/search/451378"), WIKI("Mina%27i_ware", "Mina'i ware")]),
 "W303": dict(title={"fa": "ریتون زرین با پیش‌تنه‌ی شیر", "en": "Gold rhyton with a lion forepart"}, creator_label={"fa": "زرگران هخامنشی", "en": "Achaemenid goldsmiths"},
   date={"fa": "حدود قرن پنجم پیش از میلاد", "en": "c. 5th century BCE"}, museum="M-met", countries=["us", "ir"], period="ancient", style="achaemenid",
   medium={"fa": "طلا", "en": "Gold"}, dimensions={"fa": "۱۷ × ۱۳٫۸ × ۹٫۲ سانتی‌متر، حدود ۱ کیلوگرم", "en": "17 × 13.8 × 9.2 cm, about 1 kg"},
   tagline={"fa": "جام آیینی طلای هخامنشی به شکل جانوری افسانه‌ای", "en": "An Achaemenid gold drinking vessel ending in a fantastic lion-like creature"},
   summary={"fa": "این ریتون، جامی که به پیش‌تنه‌ی جانوری افسانه‌ای شبیه شیر ختم می‌شود، از طلا و متعلق به دوره‌ی هخامنشی، حدود قرن پنجم پیش از میلاد، است. حدود یک کیلوگرم وزن دارد و موزه‌ی متروپولیتن آن را سال ۱۹۵۴ به دست آورد (شماره‌ی ۵۴.۳.۳).",
            "en": "This rhyton, a vessel ending in the forepart of a fantastic lion-like creature, is made of gold and dates from the Achaemenid period, around the 5th century BCE. It weighs about one kilogram, and The Met acquired it in 1954 (54.3.3)."},
   sources=[S("The Met: Vessel terminating in the forepart of a fantastic leonine creature (54.3.3)", "https://www.metmuseum.org/art/collection/search/324291")]),
 "W287": dict(title={"fa": "گنبد رایشستاگ", "en": "Reichstag Dome"}, date={"fa": "طرح برنده ۱۹۹۳", "en": "Design commission 1993"},
   location={"fa": "برلین، آلمان", "en": "Berlin, Germany"}, countries=["de"], period="contemporary", medium={"fa": "شیشه و فولاد، با مخروط آینه‌ای در مرکز", "en": "Glass and steel, with a mirrored cone at the centre"},
   tagline={"fa": "گنبد شیشه‌ای ساختمان پارلمان آلمان، باز به روی بازدیدکنندگان", "en": "The glass dome of the German parliament building, open to visitors"},
   summary={"fa": "نورمن فاستر پس از مسابقه‌ی ۱۹۹۲ و گرفتن سفارش طراحی در ۱۹۹۳، گنبدی شیشه‌ای بر بام ساختمان بازسازی‌شده‌ی رایشستاگ برلین ساخت. مخروطی آینه‌ای در مرکز آن نور روز را به پایین می‌برد و دو سطح شیب‌دار مارپیچ فولادی بازدیدکنندگان را تا بالای گنبد و چشم‌انداز ۳۶۰ درجه‌ی برلین می‌رساند.",
            "en": "After a 1992 competition and a design commission in 1993, Norman Foster built a glass dome on the roof of the rebuilt Reichstag building in Berlin. A mirrored cone at its centre carries daylight down, and two spiralling steel ramps take visitors to the top for a 360-degree view of Berlin."},
   sources=[WIKI("Reichstag_dome")]),
 "W294": dict(title={"fa": "موزه‌ی هنر معاصر سرالوش", "en": "Serralves Museum of Contemporary Art"}, date={"fa": "گشایش ۶ ژوئن ۱۹۹۹", "en": "Opened 6 June 1999"},
   museum="M-serralves", countries=["pt"], period="contemporary",
   tagline={"fa": "موزه‌ی سفید سیزا در باغ سرالوش پورتو", "en": "Siza's white museum in the Serralves park in Porto"},
   summary={"fa": "بنیاد سرالوش در مارس ۱۹۹۱ طراحی ساختمان موزه را به آلوارو سیزا سپرد و موزه ۶ ژوئن ۱۹۹۹ گشوده شد. ساختمان در باغ سرالوش و کنار خانه‌ی آرت دکوی سرالوش قرار دارد.",
            "en": "The Serralves Foundation commissioned Álvaro Siza to design the museum building in March 1991, and the museum opened on 6 June 1999. It stands in the Serralves park beside the Art Deco Casa de Serralves."},
   sources=[WIKI("Serralves")]),
 "W295": dict(title={"fa": "رستوران و چای‌خانه‌ی بوآ نوا", "en": "Boa Nova Tea House and Restaurant"}, date={"fa": "۱۹۶۳ (به گزارش بنیاد پریتزکر)", "en": "1963 (per the Pritzker Prize)"},
   location={"fa": "ساحل ماتوزینیوش، کنار پورتو، پرتغال", "en": "Matosinhos shore, near Porto, Portugal"}, countries=["pt"], period="post-war",
   tagline={"fa": "بنایی روی صخره‌های ساحل اقیانوس اطلس؛ بنای ملی پرتغال از ۲۰۱۱", "en": "A building on the Atlantic shore rocks; a Portuguese national monument since 2011"},
   summary={"fa": "چای‌خانه‌ی بوآ نوا از نخستین کارهای آلوارو سیزا است و روی صخره‌ها، حدود دو متر بالاتر از دریا، ساخته شده است. سیزا سال ۱۹۹۱ معماری، مبلمان و تزئین آن را نوسازی کرد و بنا از مارس ۲۰۱۱ بنای ملی پرتغال است.",
            "en": "The Boa Nova tea house is one of Álvaro Siza's first works, built on the rocks about two metres above the sea. Siza renewed its architecture, furniture and decoration in 1991, and it has been a Portuguese national monument since March 2011."},
   sources=[S("Pritzker Architecture Prize: Álvaro Siza, works", "https://pritzkerprize.com/laureates/1992"), S("Casa da Arquitectura: Casa de Chá da Boa Nova", "https://casadaarquitectura.pt/en/visitas-guiadas/itinerarios/casa-de-cha-da-boa-nova")]),
 "W296": dict(title={"fa": "ورزشگاه شهرداری براگا", "en": "Braga Municipal Stadium"}, date={"fa": "گشایش ۳۰ دسامبر ۲۰۰۳", "en": "Opened 30 December 2003"},
   location={"fa": "براگا، پرتغال", "en": "Braga, Portugal"}, countries=["pt"], period="contemporary",
   tagline={"fa": "ورزشگاهی که در دل معدن سنگ مونته دو کاسترو تراشیده شد", "en": "A stadium carved into the Monte do Castro quarry"},
   summary={"fa": "ورزشگاه شهرداری براگا با طراحی ادواردو سوتو د مورا ۳۰ دسامبر ۲۰۰۳ گشوده شد. در دل معدن سنگ مونته دو کاسترو ساخته شده و دیواره‌ی سنگی معدن پشت یکی از دروازه‌ها مانده است. ظرفیت آن ۳۰٬۲۸۶ نفر است و در جام ملت‌های اروپا ۲۰۰۴ میزبان دو بازی بود.",
            "en": "The Braga Municipal Stadium, designed by Eduardo Souto de Moura, opened on 30 December 2003. It was carved into the Monte do Castro quarry, and the quarry's rock wall remains behind one goal. It seats 30,286 and hosted two matches at Euro 2004."},
   sources=[WIKI("Est%C3%A1dio_Municipal_de_Braga", "Estádio Municipal de Braga"), S("Pritzker Architecture Prize: Eduardo Souto de Moura", "https://www.pritzkerprize.com/laureates/2011")]),
 "W289": dict(title={"fa": "کلیسای نور", "en": "Church of the Light"}, date={"fa": "۱۹۸۹", "en": "1989"},
   location={"fa": "ایباراکی، اوساکا، ژاپن", "en": "Ibaraki, Osaka, Japan"}, countries=["jp"], period="contemporary", medium={"fa": "بتن مسلح", "en": "Reinforced concrete"},
   tagline={"fa": "صلیبی از نور که در دیوار بتنی بریده شده است", "en": "A cross of light cut into a concrete wall"},
   summary={"fa": "تادائو آندو کلیسای نور را سال ۱۹۸۹ در ایباراکی اوساکا ساخت. پوسته‌ی اصلی بتن مسلح ۳۸ سانتی‌متری است و صلیبی که در دیوار پشت محراب بریده شده، در روز با نور خورشید روشن می‌شود. ساختمان مدرسه‌ی یکشنبه سال ۱۹۹۹ به آن افزوده شد.",
            "en": "Tadao Ando built the Church of the Light in Ibaraki, Osaka, in 1989. Its main shell is 38 cm of reinforced concrete, and a cross cut into the wall behind the altar is lit by daylight. A Sunday school building was added in 1999."},
   sources=[WIKI("Church_of_the_Light"), S("Pritzker Architecture Prize: Tadao Ando, works", "https://www.pritzkerprize.com/laureates/1995")]),
 "W157": dict(title={"fa": "فرشته‌ی شمال", "en": "Angel of the North"}, date={"fa": "۱۵ فوریه‌ی ۱۹۹۸", "en": "15 February 1998"},
   location={"fa": "گیتس‌هد، انگلستان", "en": "Gateshead, England"}, countries=["gb"], period="contemporary", style="contemporary-sculpture",
   medium={"fa": "فولاد هوازده (کورتن)", "en": "Weathering steel (COR-TEN)"}, dimensions={"fa": "ارتفاع ۲۰ متر، طول بال‌ها ۵۴ متر، ۲۰۸ تن", "en": "20 m high, 54 m wingspan, 208 tonnes"},
   tagline={"fa": "پیکره‌ای فولادی با بال‌های ۵۴ متری بر تپه‌ای در شمال انگلستان", "en": "A steel figure with 54-metre wings on a hill in northern England"},
   summary={"fa": "فرشته‌ی شمال اثر آنتونی گورملی ۱۵ فوریه‌ی ۱۹۹۸ بر تپه‌ای در گیتس‌هد برپا شد. ۲۰ متر ارتفاع و ۵۴ متر طول بال دارد و از ۲۰۸ تن فولاد هوازده ساخته شده است.",
            "en": "Antony Gormley's Angel of the North was raised on a hill in Gateshead on 15 February 1998. It stands 20 metres high with a 54-metre wingspan and is made of 208 tonnes of weathering steel."},
   sources=[WIKI("Angel_of_the_North")]),
 "W158": dict(title={"fa": "جایی دیگر", "en": "Another Place"}, date={"fa": "نخستین نمایش ۱۹۹۷؛ کرازبی از ۲۰۰۵", "en": "First shown 1997; at Crosby since 2005"},
   location={"fa": "ساحل کرازبی، مرسی‌ساید، انگلستان", "en": "Crosby Beach, Merseyside, England"}, countries=["gb"], period="contemporary", style="contemporary-sculpture",
   medium={"fa": "۱۰۰ پیکره‌ی چدنی", "en": "100 cast-iron figures"},
   tagline={"fa": "صد پیکره‌ی چدنی رو به دریا در سه کیلومتر ساحل", "en": "A hundred cast-iron figures facing the sea along three kilometres of beach"},
   summary={"fa": "«جایی دیگر» از ۱۰۰ پیکره‌ی چدنی آنتونی گورملی ساخته شده که رو به دریا ایستاده‌اند. نخستین بار ۱۹۹۷ در کوکسهاون آلمان نمایش داده شد، از ۱ ژوئیه‌ی ۲۰۰۵ در ساحل کرازبی است و مارس ۲۰۰۷ اجازه‌ی ماندن دائمی گرفت. پیکره‌ها در حدود ۳٫۲ کیلومتر از ساحل پخش شده‌اند.",
            "en": "Another Place is made of 100 cast-iron figures by Antony Gormley, all facing the sea. First shown in Cuxhaven, Germany, in 1997, it has stood on Crosby Beach since 1 July 2005 and was allowed to stay permanently in March 2007. The figures are spread along about 3.2 km of shore."},
   sources=[WIKI("Another_Place_(sculpture)", "Another Place (sculpture)")]),
 "W282": dict(title={"fa": "مرکز ورزش‌های آبی لندن", "en": "London Aquatics Centre"}, date={"fa": "تکمیل ژوئیه‌ی ۲۰۱۱", "en": "Completed July 2011"},
   location={"fa": "پارک المپیک ملکه الیزابت، لندن", "en": "Queen Elizabeth Olympic Park, London"}, countries=["gb"], period="contemporary",
   tagline={"fa": "استخر المپیک ۲۰۱۲ با بام موج‌دار زها حدید", "en": "The 2012 Olympic pool under Zaha Hadid's wave-shaped roof"},
   summary={"fa": "مرکز ورزش‌های آبی لندن با طراحی زها حدید ژوئیه‌ی ۲۰۱۱ تکمیل شد. در المپیک ۲۰۱۲ گنجایش ۱۷٬۵۰۰ تماشاگر داشت و از ۱ مارس ۲۰۱۴ به روی عموم باز است. مجموعه ۱۶۰ متر طول، ۸۰ متر عرض و ۴۵ متر ارتفاع دارد.",
            "en": "The London Aquatics Centre, designed by Zaha Hadid, was completed in July 2011. It held 17,500 spectators during the 2012 Olympics and has been open to the public since 1 March 2014. The site is 160 metres long, 80 metres wide and 45 metres high."},
   sources=[WIKI("London_Aquatics_Centre")]),
 "W331": dict(title={"fa": "فرش اردبیل", "en": "The Ardabil Carpet"}, date={"fa": "۹۴۶ هجری قمری (۱۵۳۹–۱۵۴۰ میلادی)", "en": "AH 946 (AD 1539–40)"},
   museum="M-va", countries=["gb", "ir"], period="early-modern", style="safavid", medium={"fa": "پرز پشمی؛ حدود ۵٬۳۰۰ گره در هر ده سانتی‌متر مربع", "en": "Wool pile; about 5,300 knots per 10 cm²"},
   tagline={"fa": "از کهن‌ترین فرش‌های تاریخ‌دار جهان، بافته‌شده برای آرامگاه شیخ صفی", "en": "One of the world's oldest dated carpets, woven for the shrine of Shaykh Safi"},
   summary={"fa": "فرش اردبیل در کتیبه‌اش تاریخ ۹۴۶ هجری (۱۵۳۹–۱۵۴۰ میلادی) و نام مقصود کاشانی را دارد. احتمالاً به سفارش دربار صفوی برای آرامگاه شیخ صفی‌الدین اردبیلی بافته شد. پرز آن پشمی است، حدود ۵٬۳۰۰ گره در هر ده سانتی‌متر مربع دارد و موزه‌ی ویکتوریا و آلبرت آن را سال ۱۸۹۳ خرید.",
            "en": "The Ardabil Carpet's inscription gives the date AH 946 (AD 1539–40) and the name Maqsud Kashani. It was probably commissioned by the Safavid court for the shrine of Shaykh Safi al-Din Ardabili. Its pile is wool, with about 5,300 knots per ten square centimetres, and the Victoria and Albert Museum bought it in 1893."},
   sources=[S("V&A: The Ardabil Carpet", "https://www.vam.ac.uk/articles/the-ardabil-carpet"), WIKI("Ardabil_Carpet")]),
 "W015": dict(creator_person="Kamal-ol-Molk", title={"fa": "تالار آینه", "en": "The Hall of Mirrors"}, creator_label={"fa": "کمال‌الملک (۱۸۴۸–۱۹۴۰)", "en": "Kamal-ol-Molk (1848–1940)"},
   date={"fa": "دهه‌ی ۱۸۹۰؛ بیش از پنج سال کار", "en": "1890s; over five years' work"}, museum="M-golestan", countries=["ir"], period="modern", style="qajar",
   medium={"fa": "رنگ روغن روی بوم", "en": "Oil on canvas"}, dimensions={"fa": "۹۰ × ۱۰۰ سانتی‌متر", "en": "90 × 100 cm"},
   tagline={"fa": "شاهکار واقع‌گرای کمال‌الملک از تالار آینه‌ی کاخ گلستان", "en": "Kamal-ol-Molk's realist masterpiece of the Hall of Mirrors at Golestan Palace"},
   summary={"fa": "کمال‌الملک (محمد غفاری، ۱۸۴۸ کاشان – ۱۹۴۰ نیشابور) تالار آینه‌ی کاخ گلستان را در بیش از پنج سال با رنگ روغن روی بوم کشید. منابع سال پایان کار را یکسان نمی‌گویند؛ ویکی‌پدیا پایان آن را هم‌زمان با سال ۱۸۹۶ آورده است. تابلو در کاخ گلستان تهران نگهداری می‌شود.",
            "en": "Kamal-ol-Molk (Mohammad Ghaffari, Kashan 1848 – Nishapur 1940) painted the Hall of Mirrors of Golestan Palace in oil on canvas over more than five years. Sources do not agree on the year it was finished; Wikipedia ties its completion to 1896. The painting is kept at Golestan Palace in Tehran."},
   sources=[WIKI("Mirror_Hall", "Mirror Hall (painting)"), WIKI("Kamal-ol-molk")]),
 "W305": dict(title={"fa": "نقش‌برجسته‌های پلکان آپادانا، تخت جمشید", "en": "Apadana staircase reliefs, Persepolis"}, creator_label={"fa": "هنرمندان هخامنشی", "en": "Achaemenid artists"},
   date={"fa": "دوره‌ی هخامنشی", "en": "Achaemenid period"}, location={"fa": "تخت جمشید، فارس، ایران", "en": "Persepolis, Fars, Iran"}, countries=["ir"], period="ancient", style="achaemenid",
   medium={"fa": "نقش‌برجسته‌ی سنگی", "en": "Stone relief"},
   tagline={"fa": "صف نمایندگان ۲۳ سرزمین با هدیه‌هایشان", "en": "Delegations of 23 peoples bringing their gifts"},
   summary={"fa": "روی پلکان شرقی کاخ آپادانا در تخت جمشید، و همانندش روی پلکان شمالی، نمایندگان ۲۳ سرزمین با جامه و آرایش موی خاص خود دیده می‌شوند که هر کدام هدیه‌ای از سرزمینشان، از جانور تا پارچه و ظرف، می‌آورند. هر گروه را راهنمایی پارسی به سوی شاه می‌برد.",
            "en": "On the east staircase of the Apadana at Persepolis, and matched on the north staircase, delegations of 23 peoples appear in their own dress and hairstyles, each bringing gifts from their land, from animals to garments and vessels. A Persian usher leads each group towards the king."},
   sources=[S("University of Oxford, Cabinet: Apadana tribute reliefs", "https://www.cabinet.ox.ac.uk/node/5844"), S("Livius: Persepolis, Apadana, East Stairs", "https://livius.org/articles/place/persepolis/persepolis-photos/persepolis-apadana-east-stairs")]),
 "W017": dict(creator_person="Leonardo da Vinci", title={"fa": "مونالیزا", "en": "Mona Lisa"}, creator_label={"fa": "لئوناردو داوینچی", "en": "Leonardo da Vinci"}, date={"fa": "حدود ۱۵۰۳–۱۵۱۹", "en": "c. 1503–19"},
   museum="M-louvre", countries=["fr"], period="early-modern", style="renaissance", medium={"fa": "رنگ روغن روی تخته‌ی صنوبر", "en": "Oil on poplar panel"}, dimensions={"fa": "۷۷ × ۵۳ سانتی‌متر", "en": "77 × 53 cm"},
   tagline={"fa": "شناخته‌شده‌ترین چهره‌نگاره‌ی جهان", "en": "The world's best-known portrait"},
   summary={"fa": "لئوناردو داوینچی چهره‌ی لیزا گراردینی را حدود ۱۵۰۳ تا ۱۵۱۹ با رنگ روغن روی تخته‌ی صنوبر کشید. تابلو ۷۷ در ۵۳ سانتی‌متر است و در موزه‌ی لوور پاریس نگهداری می‌شود.",
            "en": "Leonardo da Vinci painted Lisa Gherardini in oil on a poplar panel between about 1503 and 1519. The painting measures 77 by 53 cm and is kept at the Louvre in Paris."},
   sources=[S("Smarthistory: Leonardo, Mona Lisa", "https://smarthistory.org/heni-mona-lisa")]),
 "W030": dict(creator_person="Pieter Bruegel the Elder", title={"fa": "شکارچیان در برف", "en": "The Hunters in the Snow"}, creator_label={"fa": "پیتر بروگل بزرگ", "en": "Pieter Bruegel the Elder"}, date={"fa": "۱۵۶۵", "en": "1565"},
   museum="M-khm", countries=["at"], period="early-modern", style="northern-renaissance", medium={"fa": "رنگ روی تخته‌ی بلوط", "en": "Oil on oak panel"}, dimensions={"fa": "۱۱۶٫۵ × ۱۶۲ سانتی‌متر", "en": "116.5 × 162 cm"},
   tagline={"fa": "منظره‌ی زمستانی بروگل، امضاشده در ۱۵۶۵", "en": "Bruegel's winter landscape, signed in 1565"},
   summary={"fa": "پیتر بروگل بزرگ این منظره‌ی زمستانی را سال ۱۵۶۵ روی تخته‌ی بلوط کشید و پایین تابلو امضا کرد. اندازه‌ی آن ۱۱۶٫۵ در ۱۶۲ سانتی‌متر است و در گالری نقاشی موزه‌ی تاریخ هنر وین نگهداری می‌شود.",
            "en": "Pieter Bruegel the Elder painted this winter landscape on oak in 1565 and signed it at the bottom. It measures 116.5 by 162 cm and hangs in the picture gallery of the Kunsthistorisches Museum in Vienna."},
   sources=[S("Kunsthistorisches Museum: Hunters in the Snow (Winter)", "https://khm.at/en/object/327")]),
 "W036": dict(creator_person="Diego Velázquez", title={"fa": "ندیمه‌ها (لاس منیناس)", "en": "Las Meninas"}, creator_label={"fa": "دیگو ولاسکز", "en": "Diego Velázquez"}, date={"fa": "۱۶۵۶", "en": "1656"},
   museum="M-prado", countries=["es"], period="early-modern", style="baroque", medium={"fa": "رنگ روغن روی بوم", "en": "Oil on canvas"}, dimensions={"fa": "۳۱۸ × ۲۷۶ سانتی‌متر", "en": "318 × 276 cm"},
   tagline={"fa": "پرسش‌برانگیزترین تابلوی ولاسکز درباره‌ی نگاه و بازنمایی", "en": "Velázquez's most questioned painting, about looking and representation"},
   summary={"fa": "ولاسکز «ندیمه‌ها» را سال ۱۶۵۶ کشید. شاهزاده مارگاریتا ترزای پنج‌ساله در مرکز است و ندیمه‌ها، همراهان و سگی گردش‌اند؛ خود نقاش پشت بومی بزرگ دیده می‌شود و تصویر شاه و ملکه در آینه‌ای در دیوار پشت. تابلو ۳۱۸ در ۲۷۶ سانتی‌متر است و در موزه‌ی پرادو است.",
            "en": "Velázquez painted Las Meninas in 1656. The five-year-old Infanta Margaret Theresa stands at the centre with her ladies-in-waiting, attendants and a dog; the painter himself stands at a large canvas, and the king and queen appear in a mirror on the back wall. It measures 318 by 276 cm and is in the Prado."},
   sources=[WIKI("Las_Meninas")]),
 "W026": dict(creator_person="Jan van Eyck", title={"fa": "چهره‌نگاره‌ی آرنولفینی", "en": "The Arnolfini Portrait"}, creator_label={"fa": "یان فان آیک", "en": "Jan van Eyck"}, date={"fa": "۱۴۳۴", "en": "1434"},
   museum="M-national-gallery", countries=["gb"], period="early-modern", style="early-netherlandish", medium={"fa": "رنگ روغن روی تخته (احتمالاً بلوط)", "en": "Oil on wood (probably oak)"}, dimensions={"fa": "۸۲٫۲ × ۶۰ سانتی‌متر", "en": "82.2 × 60 cm"},
   tagline={"fa": "شاهکار رنگ روغن یان فان آیک، با آینه‌ای که کل اتاق را نشان می‌دهد", "en": "Jan van Eyck's oil masterpiece, with a mirror that shows the whole room"},
   summary={"fa": "یان فان آیک این چهره‌نگاره را سال ۱۴۳۴ با رنگ روغن روی تخته کشید. اندازه‌ی آن ۸۲٫۲ در ۶۰ سانتی‌متر است و نشنال گالری لندن آن را سال ۱۸۴۲ خرید.",
            "en": "Jan van Eyck painted this portrait in oil on wood in 1434. It measures 82.2 by 60 cm, and the National Gallery in London bought it in 1842."},
   sources=[S("The National Gallery: The Arnolfini Portrait", "https://www.nationalgallery.org.uk/paintings/jan-van-eyck-the-arnolfini-portrait")]),
}


def merge(path, extra, status="verified"):
    r = json.loads(path.read_text(encoding="utf-8"))
    for k, v in extra.items():
        if k == "life":
            r["life"] = {"status": v, "checked": CHECKED["en"]}
        else:
            r[k] = v
    r["status"] = status
    r["last_checked"] = CHECKED
    r.setdefault("disclosure", DISC)
    path.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    for rid, extra in ARTISTS.items():
        merge(ROOT / "data" / "artists" / f"{rid}.json", extra)
    mdir = ROOT / "data" / "museums"
    mdir.mkdir(exist_ok=True)
    for rid, m in MUSEUMS.items():
        rec = {"id": rid, "status": "verified", "last_checked": CHECKED, "disclosure": DISC, **m,
               "meta": {"fa": f'{m["name"]["fa"]} در {m["city"]["fa"]}: ' + m["tagline"]["fa"] + "؛ آثاری از دانشنامه‌ی هنر دیتومان که این‌جا نگهداری می‌شوند.",
                        "en": f'{m["name"]["en"]}, {m["city"]["en"]}: ' + m["tagline"]["en"] + "; the works from Ditoman's art encyclopedia kept here."}}
        (mdir / f"{rid}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for rid, extra in WORKS.items():
        extra = dict(extra)
        extra.setdefault("meta", {"fa": extra["title"]["fa"] + ": " + extra["tagline"]["fa"] + "؛ تاریخ، محل نگهداری و منبع.",
                                  "en": extra["title"]["en"] + ": " + extra["tagline"]["en"] + "; date, where it is kept and sources."})
        merge(ROOT / "data" / "artworks" / f"{rid}.json", extra)
    print("verified:", len(ARTISTS), "artists,", len(WORKS), "works,", len(MUSEUMS), "museums")


if __name__ == "__main__":
    main()
