LESSON = {'number': 82,
 'slug': 'lesson82',
 'minutes': 6,
 'badge': ['Energy, engineering and the future of industry', 'انرژی، مهندسی و آینده\u200cی صنعت'],
 'title': ["Why doesn't a solar panel deliver its labelled power?",
           'چرا پنل خورشیدی به اندازه\u200cی توان روی برچسب برق نمی\u200cدهد؟'],
 'subtitle': ['Pouya compares a solar rating with the daily record.',
              'پویا توان اسمی را با گزارش روزانه مقایسه می\u200cکند.'],
 'fig': {'type': 'flow',
         'title': ['From sunshine to delivered electricity', 'از نور خورشید تا برق تحویلی'],
         'steps': [['Available sunlight', 'تابش در دسترس'],
                   ['PV cells, DC power', 'سلول خورشیدی، توان مستقیم'],
                   ['System losses and inverter', 'افت سامانه و اینورتر'],
                   ['AC delivery and daily energy', 'خروجی متناوب و انرژی روزانه']]},
 'sources': [['https://www.nrel.gov/docs/fy14osti/62641.pdf#page=6',
              'NREL, PVWatts Version 5 Manual, September 2014, PDF page 6, point 4']],
 'source_note': ['Lesson 82: narrative data are hypothetical; the cited primary source is separate.',
                 'درس 82: اعداد داستان فرضی هستند؛ منبع اصلی جداگانه مشخص شده است.'],
 'concepts': [['PV rating', 'System losses', 'Daily energy'],
              ['توان اسمی خورشیدی', 'افت سامانه', 'انرژی روزانه']],
 'objectives': [['Explain pv rating in context.',
                 'Apply system losses to a new example.',
                 'Evaluate a decision using daily energy.'],
                ['مفهوم توان اسمی خورشیدی را در متن داستان توضیح دهید.',
                 'از افت سامانه در یک مثال تازه استفاده کنید.',
                 'یک تصمیم را با توجه به انرژی روزانه ارزیابی کنید.']],
 'en': '## A sunny roof and a surprising display\n'
       "On the roof of a fictional school in Yazd, Pouya is invited to compare a solar installation's "
       'expected output with its monitoring records. The school wants to plan activities that can benefit '
       'from its daytime generation. A hypothetical array carries a 5 kW DC rating, but its power display at '
       'noon shows only 3.8 kW AC, also hypothetical. Nobody needs to touch the panels or cables. Pouya '
       'wonders whether the lower figure alone proves that something is broken.\n'
       '## The label describes a test\n'
       'The rating is determined under specified laboratory conditions. Real sunlight varies with the time '
       'of day, clouds, season, orientation and shade. Cell temperature can also affect the electrical '
       'output. A bright and hot afternoon is not necessarily the best moment for a panel to deliver its '
       'rated power. Many photovoltaic modules produce less power when their cells become hotter, all else '
       'being equal. Furthermore, the DC rating describes the panels themselves, while the '
       'alternating-current output after an inverter is a different measurement. Comparing those two numbers '
       'without noting the conditions hides several important steps.\n'
       "The installation's total energy over the day is another matter. A graph of power against time shows "
       'why a brief reading at noon cannot establish the daily energy yield.\n'
       '## From sunshine to useful electricity\n'
       '[[fig]]\n'
       "The National Renewable Energy Laboratory's PVWatts Version 5 manual, published in 2014, specified a "
       'default aggregate system-loss assumption of 14 percent, separate from its inverter modelling. That '
       'is a model setting, not a measured loss for every solar installation. It includes several possible '
       "loss categories and can be changed when better information is available. The laboratory's approach "
       'reminds Pouya to track the assumptions in a forecast before comparing it with data.\n'
       'For a simplified hypothetical example, assume 5 kW of DC rated capacity and the equivalent of four '
       'hours of full rated output before a combined illustrative reduction of 20 percent. The simplified '
       'estimate is 5 × 4 × 0.8 = 16 kWh. The four equivalent hours are not necessarily four actual hours of '
       'sunshine. A proper forecast uses local weather, equipment and time-dependent operating conditions.\n'
       '## Comparing like with like\n'
       'If hypothetical monitoring records show 16 kWh on one day and 12 kWh on another, the difference does '
       'not establish a defect. Pouya asks whether the days had comparable sunlight and temperature, whether '
       'monitoring was complete and whether the same measurement boundary was used. Complete records can '
       'then be shown to a specialist to assess persistent deviations. One mistake is to multiply the label '
       'by all daylight hours, as if every hour supplied identical sunlight. Another is to treat the label '
       'as a minimum guaranteed output.\n'
       '## A better school timetable\n'
       'Pouya replaces the single noon reading with a daily energy record and a comparison across similar '
       'conditions. The school will examine its daytime activity schedule using those records, without '
       'changing electrical equipment itself. Today, sketch a hypothetical power graph from morning to '
       'evening. Draw one cloudy interval, then explain why the area under the curve decreases. Label the '
       'vertical axis kW and the accumulated energy kWh. This small drawing helps separate the power '
       'available at a particular moment from what a panel has actually delivered over a longer period.\n'
       '##! What to take away\n'
       'A rating refers to specified conditions.\n'
       'Sunlight and cell temperature affect output.\n'
       'DC capacity differs from AC delivery.\n'
       'Daily energy cannot be inferred from one reading.\n'
       'Comparable conditions make diagnosis more reliable.',
 'fa': '## پشت\u200cبام آفتابی و یک نمایشگر عجیب\n'
       'پویا برای بررسی تولید برق خورشیدی یک مدرسه\u200cی خیالی در یزد دعوت شده است. مدرسه می\u200cخواهد '
       'زمان فعالیت\u200cهایی را تنظیم کند که می\u200cتوانند از تولید برق هنگام روز بهره ببرند. توان اسمی '
       'فرضی مجموعه\u200cی پنل\u200cها ۵ کیلووات جریان مستقیم است، اما نمایشگر در ظهر توان فرضی ۳٫۸ کیلووات '
       'جریان متناوب را نشان می\u200cدهد. برای بررسی عدد، نیازی به دست زدن به تجهیزات نیست. پویا از خودش '
       'می\u200cپرسد آیا همین اختلاف به تنهایی ثابت می\u200cکند که چیزی خراب شده است.\n'
       '## برچسب از یک آزمون خبر می\u200cدهد\n'
       'توان اسمی در شرایط آزمایشگاهی مشخص به دست می\u200cآید. تابش واقعی با ساعت روز، ابر، فصل، جهت '
       'قرارگیری پنل و سایه تغییر می\u200cکند. دمای سلول نیز می\u200cتواند بر خروجی الکتریکی اثر بگذارد. یک '
       'بعدازظهر آفتابی و خیلی گرم لزوماً بهترین زمان برای رسیدن به توان اسمی پنل نیست. بسیاری از '
       'ماژول\u200cهای خورشیدی وقتی سایر شرایط ثابت است، با بالا رفتن دمای سلول توان کمتری تولید '
       'می\u200cکنند. علاوه بر این، توان اسمی جریان مستقیم به خود پنل\u200cها مربوط است، اما خروجی جریان '
       'متناوب پس از عبور از اینورتر اندازه\u200cگیری دیگری است. مقایسه\u200cی این دو عدد بدون توجه به '
       'شرایط، چند مرحله\u200cی مهم را از دید ما پنهان می\u200cکند.\n'
       'انرژی کل تولیدشده در روز موضوع دیگری است. نمودار تغییر توان با گذشت زمان نشان می\u200cدهد چرا یک عدد '
       'کوتاه در ظهر برای تعیین تولید انرژی روزانه کافی نیست.\n'
       '## از نور خورشید تا برق قابل استفاده\n'
       '[[fig]]\n'
       'آزمایشگاه ملی انرژی\u200cهای تجدیدپذیر آمریکا در راهنمای نسخه\u200cی پنجم مدل PVWatts که در سال ۲۰۱۴ '
       'منتشر شد، مقدار پیش\u200cفرض ۱۴ درصد را برای مجموعه\u200cای از افت\u200cهای سامانه در نظر گرفت. '
       'مدل\u200cسازی اینورتر در آن جداگانه انجام می\u200cشود. این مقدار فرض محاسباتی است، نه افت '
       'اندازه\u200cگیری\u200cشده\u200cی همه\u200cی سامانه\u200cها. چند دسته از افت\u200cهای احتمالی در این '
       'عدد در نظر گرفته شده\u200cاند و وقتی اطلاعات بهتری در دسترس باشد می\u200cتوان مقدار آن را تغییر داد. '
       'پویا پیش از مقایسه\u200cی پیش\u200cبینی و داده\u200cها، فرض\u200cهای محاسبه را ثبت می\u200cکند.\n'
       'در یک مثال ساده و فرضی، ظرفیت اسمی جریان مستقیم ۵ کیلووات است و انرژی پیش از افت\u200cها معادل چهار '
       'ساعت تولید با توان کامل در نظر گرفته می\u200cشود. با کاهش ترکیبی فرضی ۲۰ درصد، انرژی برآوردشده برابر '
       '۵ × ۴ × ۰٫۸ یعنی ۱۶ کیلووات\u200cساعت خواهد بود. این چهار ساعت معادل الزاماً چهار ساعت واقعی تابش '
       'آفتاب نیست. پیش\u200cبینی دقیق\u200cتر به آب\u200cوهوای محلی، تجهیزات و شرایط متغیر کار وابسته است.\n'
       '## مقایسه\u200cی شرایط مشابه\n'
       'اگر داده\u200cهای فرضی نمایشگر در یک روز ۱۶ و در روز دیگری ۱۲ کیلووات\u200cساعت را نشان دهند، این '
       'اختلاف هنوز نشانه\u200cی قطعی خرابی نیست. پویا بررسی می\u200cکند تابش و دمای دو روز قابل مقایسه '
       'بوده\u200cاند یا نه، ثبت داده\u200cها کامل بوده و محل اندازه\u200cگیری انرژی در دو گزارش یکسان است '
       'یا نه. سپس اطلاعات کامل برای بررسی اختلاف\u200cهای ماندگار به متخصص داده می\u200cشود. اشتباه رایج '
       'این است که توان برچسب در تمام ساعت\u200cهای روشنایی روز ضرب شود، انگار تابش در همه\u200cی '
       'ساعت\u200cها یکسان است. اشتباه دیگر این است که عدد روی برچسب به عنوان حداقل خروجی تضمین\u200cشده در '
       'نظر گرفته شود.\n'
       '## برنامه\u200cی زمانی بهتر برای مدرسه\n'
       'پویا به جای تکیه بر همان عدد ظهر، ثبت انرژی روزانه و مقایسه\u200cی روزهای دارای شرایط مشابه را '
       'پیشنهاد می\u200cدهد. مدرسه بر اساس این اطلاعات برنامه\u200cی فعالیت\u200cهای روزانه را بررسی خواهد '
       'کرد، بدون آنکه خودش تجهیزات برقی را تغییر دهد. برای تمرین امروز، نمودار فرضی توان از صبح تا غروب را '
       'رسم کنید. یک فاصله\u200cی زمانی ابری روی آن مشخص کنید و توضیح دهید چرا مساحت زیر نمودار کمتر '
       'می\u200cشود. محور توان را با کیلووات و انرژی جمع\u200cشده را با کیلووات\u200cساعت مشخص کنید. این '
       'نقاشی ساده تفاوت توان در یک لحظه با مقدار انرژی تحویل\u200cداده\u200cشده در یک بازه\u200cی طولانی را '
       'روشن می\u200cکند.\n'
       '##! چه برداشتی کنیم\n'
       'توان اسمی برای شرایط مشخص تعریف می\u200cشود.\n'
       'تابش و دمای سلول بر خروجی اثر دارند.\n'
       'ظرفیت جریان مستقیم با خروجی متناوب متفاوت است.\n'
       'یک عدد لحظه\u200cای تولید روزانه را تعیین نمی\u200cکند.\n'
       'شرایط قابل مقایسه تشخیص مشکل را دقیق\u200cتر می\u200cکند.',
 'quiz': [{'q': ['Why did Pouya inspect the monitoring record?', 'پویا چرا گزارش نمایشگر را بررسی کرد؟'],
           'options': [['To choose a panel colour', 'برای انتخاب رنگ پنل'],
                       ['To plan daytime activities', 'برای برنامه\u200cریزی فعالیت\u200cهای روزانه'],
                       ['To measure roof height', 'برای اندازه\u200cگیری ارتفاع بام']],
           'answer': 1,
           'note': ['The school wants to coordinate activities with generation.',
                    'مدرسه می\u200cخواهد فعالیت\u200cها را با تولید هماهنگ کند.']},
          {'q': ['What changes panel output?', 'چه چیزی خروجی پنل را تغییر می\u200cدهد؟'],
           'options': [['Only panel name', 'فقط نام پنل'],
                       ['Only building age', 'فقط سن ساختمان'],
                       ['Sunlight and cell temperature', 'تابش و دمای سلول']],
           'answer': 2,
           'note': ['Output depends on operating conditions.', 'خروجی به شرایط کار وابسته است.']},
          {'q': ['In a hypothetical 4 kW × 3 h × 0.75 example, what energy results?',
                 'در مثال فرضی ۴ × ۳ × ۰٫۷۵ چه انرژی حاصل می\u200cشود؟'],
           'options': [['9 kWh', '۹ کیلووات\u200cساعت'],
                       ['12 kWh', '۱۲ کیلووات\u200cساعت'],
                       ['16 kWh', '۱۶ کیلووات\u200cساعت']],
           'answer': 0,
           'note': ['Multiply capacity, equivalent hours and retained fraction.',
                    'ظرفیت، ساعت معادل و سهم باقی\u200cمانده را ضرب کنید.']},
          {'q': ['Which inference is unsafe scientifically?', 'کدام نتیجه\u200cگیری از نظر علمی نادرست است؟'],
           'options': [['A cloud can reduce output.', 'ابر می\u200cتواند خروجی را کم کند.'],
                       ['A lower reading proves a fault.', 'عدد کمتر خرابی را ثابت می\u200cکند.'],
                       ['DC differs from AC.', 'جریان مستقیم با متناوب فرق دارد.']],
           'answer': 1,
           'note': ['One reading cannot establish a fault.', 'یک خوانش خرابی را ثابت نمی\u200cکند.']},
          {'q': ['What should a technician compare?', 'متخصص چه چیزی را مقایسه کند؟'],
           'options': [['Comparable weather and records', 'آب\u200cوهوا و داده\u200cهای قابل مقایسه'],
                       ['Different seasons without context', 'فصل\u200cهای مختلف بدون توضیح'],
                       ['Only the purchase date', 'فقط تاریخ تهیه']],
           'answer': 0,
           'note': ['Comparison conditions matter.', 'شرایط مقایسه مهم است.']}],
 'related': {'title': ['Related lessons', 'درس\u200cهای مرتبط'],
             'text': ['Connect these ideas.', 'این مفهوم\u200cها را به هم پیوند دهید.'],
             'links': [['lesson81.html',
                        'What is the difference between kilowatts and kilowatt-hours?',
                        'کیلووات و کیلووات\u200cساعت چه فرقی دارند؟'],
                       ['lesson83.html',
                        'Why pump water uphill with electricity to generate electricity again?',
                        'چرا آب را با برق بالا می\u200cبرند تا دوباره برق بسازند؟']]},
 'photo': 182,
 'step': 82}
