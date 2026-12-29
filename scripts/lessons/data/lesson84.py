LESSON = {'number': 84,
 'slug': 'lesson84',
 'minutes': 6,
 'badge': ['Energy, engineering and the future of industry', 'انرژی، مهندسی و آینده\u200cی صنعت'],
 'title': ['How many hours will backup power last?', 'برق پشتیبان چند ساعت دوام می\u200cآورد؟'],
 'subtitle': ['Sepanta plans continuity for library services.',
              'سپنتا برای تداوم خدمات کتابخانه برنامه می\u200cریزد.'],
 'fig': {'type': 'table',
         'title': ['Three hypothetical loads; 3 kWh delivered energy',
                   'سه بار فرضی؛ انرژی قابل تحویل ۳ کیلووات\u200cساعت'],
         'cols': [['Load (kW)', 'بار (کیلووات)'], ['Estimated duration (h)', 'مدت تقریبی (ساعت)']],
         'rows': [[['0.3', '۰٫۳'], ['10', '۱۰']],
                  [['0.6', '۰٫۶'], ['5', '۵']],
                  [['1.2', '۱٫۲'], ['2.5', '۲٫۵']]]},
 'sources': [['https://www.eia.gov/todayinenergy/detail.php?id=46756',
              'EIA, February 12 2021, last paragraph, 2019 weighted average duration']],
 'source_note': ['Lesson 84: narrative data are hypothetical; the cited primary source is separate.',
                 'درس 84: اعداد داستان فرضی هستند؛ منبع اصلی جداگانه مشخص شده است.'],
 'concepts': [['Usable energy', 'Load', 'Duration'], ['انرژی قابل استفاده', 'بار', 'مدت پشتیبانی']],
 'objectives': [['Explain usable energy in context.',
                 'Apply load to a new example.',
                 'Evaluate a decision using duration.'],
                ['مفهوم انرژی قابل استفاده را در متن داستان توضیح دهید.',
                 'از بار در یک مثال تازه استفاده کنید.',
                 'یک تصمیم را با توجه به مدت پشتیبانی ارزیابی کنید.']],
 'en': '## The library needs a plan\n'
       'At a fictional community library in Rasht, Sepanta is preparing a continuity plan for its catalogue '
       'and communications. He has been told that its backup system contains a battery, but the staff do not '
       'know how long essential services can remain available. The manager wants an estimate for planning, '
       'not directions for installing or adjusting electrical equipment. A qualified technician will verify '
       'the equipment, operating conditions and safe limits before any real test.\n'
       '## Energy is the supply, power is the demand\n'
       "A battery's rated energy in kWh tells us something about how much energy it can store. The supported "
       'equipment draws power in kW. An idealised duration is energy divided by power, provided the power '
       'remains constant. A practical estimate needs more information. Batteries may have a restricted '
       'usable range, their capacity can change with age and temperature, and conversion equipment consumes '
       'some energy. The backup system also has maximum power and surge limits that must not be exceeded.\n'
       'Suppose a hypothetical technician has already determined that, after reserve and conversion losses, '
       'a battery can deliver 3 kWh to its connected loads. The hypothetical essential load is a steady 0.6 '
       'kW. At that rate the estimated duration is 3 divided by 0.6, or five hours. That is a mathematical '
       "example, not a guarantee or instruction about how to operate the library's equipment.\n"
       '## Different services, different durations\n'
       '[[fig]]\n'
       'Sepanta compares three hypothetical load scenarios using the same assumed usable delivered energy. '
       'When demand is 1.2 kW, dividing 3 by 1.2 produces 2.5 hours. If demand is 0.3 kW, the same '
       'calculation produces ten hours. These numbers assume steady power, identical usable delivered energy '
       'and operating conditions within the equipment ratings. In reality, a different load can change '
       'system efficiency. Not every device can be excluded safely, and any change to the actual system must '
       'be assessed by the specialist.\n'
       '## A larger-scale example\n'
       'The U.S. Energy Information Administration reported in February 2021 that the weighted average '
       'duration of utility-scale batteries in the United States reached 1.5 hours in 2019. This historical '
       "fleet statistic is not a design rule or an observation of the library's backup system. It "
       'illustrates how energy storage is often characterised by both power and the length of time that '
       'power can be supplied.\n'
       'The common error is to confuse the rated energy capacity with the actual available output, or to '
       'assume that a larger battery can support any load. A capacity figure alone cannot establish '
       'electrical compatibility.\n'
       '## A continuity sheet, not a wiring plan\n'
       'Sepanta writes down which library services need continuity, their priority and the duration '
       'required. He asks the technician for a verified usable-energy estimate, load profile and supervised '
       'test plan. The manager now has a list of priorities instead of an unsupported promise that the '
       'backup will last all day. Today, use paper to calculate the ideal duration of a hypothetical 2 kWh '
       'delivered supply serving a steady 0.5 kW load. Then write down two reasons why actual duration could '
       'differ. Do not open, connect, disconnect or modify electrical equipment for this exercise.\n'
       '##! What to take away\n'
       'Backup duration depends on usable energy and load.\n'
       'Rated capacity is not always deliverable capacity.\n'
       'Higher demand normally shortens duration.\n'
       'Power limits matter as well as storage capacity.\n'
       'Specialists verify backup-system safety and performance.',
 'fa': '## کتابخانه به یک برنامه نیاز دارد\n'
       'سپنتا در یک کتابخانه\u200cی محلی خیالی در رشت مشغول تهیه\u200cی برنامه\u200cای است که در زمان قطع '
       'برق، دسترسی به فهرست کتاب\u200cها و ارتباطات را تا حد امکان حفظ کند. به او گفته\u200cاند '
       'سامانه\u200cی برق پشتیبان باتری دارد، اما کارکنان نمی\u200cدانند خدمات ضروری چه مدت می\u200cتوانند '
       'در دسترس بمانند. مدیر یک برآورد برای برنامه\u200cریزی می\u200cخواهد، نه دستور نصب یا تنظیم تجهیزات '
       'برق. پیش از هر آزمایش واقعی، فرد متخصص باید تجهیزات، شرایط کار و محدودیت\u200cهای ایمنی را بررسی '
       'کند.\n'
       '## انرژی موجود و توان مورد نیاز\n'
       'ظرفیت اسمی انرژی باتری بر حسب کیلووات\u200cساعت اطلاعاتی درباره\u200cی مقدار انرژی قابل ذخیره به ما '
       'می\u200cدهد. وسایل متصل نیز توان الکتریکی بر حسب کیلووات مصرف می\u200cکنند. در حالت ساده، مدت زمان '
       'برابر انرژی تقسیم بر توان است، به شرطی که توان ثابت بماند. برای برآورد عملی به اطلاعات بیشتری نیاز '
       'داریم. باتری\u200cها ممکن است محدوده\u200cی قابل استفاده\u200cی مشخصی داشته باشند؛ سن و دما '
       'می\u200cتوانند ظرفیت آن\u200cها را تغییر دهند و تجهیزات تبدیل برق نیز بخشی از انرژی را مصرف '
       'می\u200cکنند. سیستم برق پشتیبان همچنین محدودیت توان و توان لحظه\u200cای دارد که نباید از آن عبور '
       'کرد.\n'
       'در مثال فرضی ما، متخصص از قبل تعیین کرده است که بعد از در نظر گرفتن ذخیره\u200cی احتیاطی و افت '
       'تبدیل، باتری می\u200cتواند ۳ کیلووات\u200cساعت انرژی به وسایل متصل تحویل دهد. توان ثابت فرضی وسایل '
       'ضروری ۰٫۶ کیلووات است. مدت تقریبی کار برابر ۳ تقسیم بر ۰٫۶ یعنی پنج ساعت می\u200cشود. این یک مثال '
       'ریاضی است، نه تضمین عملکرد یا دستور استفاده از تجهیزات کتابخانه.\n'
       '## خدمات متفاوت، مدت\u200cهای متفاوت\n'
       '[[fig]]\n'
       'سپنتا سه حالت فرضی مصرف برق را با همان مقدار فرضی انرژی قابل تحویل مقایسه می\u200cکند. اگر تقاضا ۱٫۲ '
       'کیلووات باشد، تقسیم ۳ بر ۱٫۲ نتیجه\u200cی ۲٫۵ ساعت می\u200cدهد. اگر تقاضا ۰٫۳ کیلووات باشد، همین '
       'محاسبه ده ساعت را نشان می\u200cدهد. در این عددها توان ثابت، انرژی قابل تحویل یکسان و شرایط کاری در '
       'محدوده\u200cی مجاز تجهیزات فرض شده است. در شرایط واقعی، تغییر بار می\u200cتواند بازده سیستم را تغییر '
       'دهد. هر وسیله\u200cای را نمی\u200cتوان بدون بررسی از خدمات ضروری کنار گذاشت و هر تغییری در '
       'سامانه\u200cی واقعی باید به تأیید متخصص برسد.\n'
       '## یک نمونه در مقیاس بزرگ\u200cتر\n'
       'اداره\u200cی اطلاعات انرژی آمریکا در فوریه\u200cی ۲۰۲۱ گزارش داد که میانگین وزنی مدت باتری\u200cهای '
       'مقیاس شبکه در آن کشور در سال ۲۰۱۹ به ۱٫۵ ساعت رسیده است. این عدد آماری تاریخی درباره\u200cی '
       'مجموعه\u200cی باتری\u200cهاست، نه دستور طراحی یا اندازه\u200cگیری سامانه\u200cی پشتیبان کتابخانه. '
       'چنین نمونه\u200cای روشن می\u200cکند که برای توصیف ذخیره\u200cسازی برق، معمولاً هم توان و هم مدتی که '
       'می\u200cتوان آن توان را تأمین کرد اهمیت دارند.\n'
       'اشتباه رایج این است که انرژی اسمی باتری با مقدار انرژی واقعاً قابل تحویل یکسان فرض شود یا تصور کنیم '
       'باتری بزرگ\u200cتر می\u200cتواند هر باری را پشتیبانی کند. عدد ظرفیت به تنهایی سازگاری الکتریکی '
       'تجهیزات را ثابت نمی\u200cکند.\n'
       '## برگه\u200cی تداوم خدمات، نه نقشه\u200cی سیم\u200cکشی\n'
       'سپنتا خدماتی را که به برق پشتیبان نیاز دارند، اولویت و مدت لازم برای هر کدام را روی کاغذ '
       'می\u200cنویسد. او از متخصص برآورد تأییدشده\u200cی انرژی قابل استفاده، نمای مصرف و برنامه\u200cی '
       'آزمایش تحت نظارت درخواست می\u200cکند. مدیر حالا به جای وعده\u200cای بی\u200cپشتوانه که باتری تمام '
       'روز دوام می\u200cآورد، فهرستی از نیازها دارد. برای تمرین امروز فقط روی کاغذ حساب کنید یک منبع فرضی '
       'با انرژی قابل تحویل ۲ کیلووات\u200cساعت برای باری با توان ثابت ۰٫۵ کیلووات در حالت ساده چند ساعت '
       'دوام دارد. سپس دو علت تفاوت احتمالی نتیجه\u200cی واقعی با این عدد را بنویسید. برای این تمرین تجهیزات '
       'برق را باز، وصل، جدا یا دستکاری نکنید.\n'
       '##! چه برداشتی کنیم\n'
       'مدت کار برق پشتیبان به انرژی قابل استفاده و بار بستگی دارد.\n'
       'ظرفیت اسمی همیشه معادل ظرفیت قابل تحویل نیست.\n'
       'تقاضای بیشتر معمولاً مدت کار را کوتاه می\u200cکند.\n'
       'محدودیت توان نیز در کنار ظرفیت مهم است.\n'
       'ایمنی و عملکرد سامانه\u200cی پشتیبان را متخصص تأیید می\u200cکند.',
 'quiz': [{'q': ['What is Sepanta planning?', 'سپنتا چه چیزی برنامه\u200cریزی می\u200cکند؟'],
           'options': [['Library repainting', 'رنگ\u200cآمیزی کتابخانه'],
                       ['Library service continuity', 'تداوم خدمات کتابخانه'],
                       ['Book purchase timing', 'زمان تهیه\u200cی کتاب']],
           'answer': 1,
           'note': ['He lists services that need backup.', 'او خدمات نیازمند پشتیبان را فهرست می\u200cکند.']},
          {'q': ['What is the simple duration formula?', 'رابطه\u200cی ساده\u200cی مدت پشتیبانی چیست؟'],
           'options': [['Power × energy', 'توان ضربدر انرژی'],
                       ['Power ÷ energy', 'توان تقسیم بر انرژی'],
                       ['Energy ÷ power', 'انرژی تقسیم بر توان']],
           'answer': 2,
           'note': ['kWh divided by kW gives hours.',
                    'تقسیم کیلووات\u200cساعت بر کیلووات ساعت می\u200cدهد.']},
          {'q': ['How long can 4 kWh hypothetically support 1 kW?',
                 '۴ کیلووات\u200cساعت فرضی چند ساعت توان ۱ کیلووات را تأمین می\u200cکند؟'],
           'options': [['4 hours', '۴ ساعت'], ['2 hours', '۲ ساعت'], ['8 hours', '۸ ساعت']],
           'answer': 0,
           'note': ['4 divided by 1 equals 4.', '۴ تقسیم بر ۱ برابر ۴ است.']},
          {'q': ['Which assumption is wrong?', 'کدام فرض نادرست است؟'],
           'options': [['Usable energy may differ from rated energy.',
                        'انرژی قابل استفاده ممکن است متفاوت باشد.'],
                       ['Any load fits a large battery.', 'هر باری با باتری بزرگ سازگار است.'],
                       ['Load affects runtime.', 'بار بر زمان کار اثر دارد.']],
           'answer': 1,
           'note': ['Power and compatibility limits apply.', 'محدودیت توان و سازگاری وجود دارد.']},
          {'q': ['Who verifies the actual backup system?',
                 'چه کسی سامانه\u200cی واقعی را تأیید می\u200cکند؟'],
           'options': [['Any library visitor', 'هر مراجعه\u200cکننده\u200cی کتابخانه'],
                       ['The catalogue designer', 'طراح فهرست کتاب'],
                       ['A qualified specialist', 'فرد متخصص']],
           'answer': 2,
           'note': ['Actual electrical work needs qualified assessment.',
                    'کار واقعی برق به ارزیابی متخصص نیاز دارد.']}],
 'related': {'title': ['Related lessons', 'درس\u200cهای مرتبط'],
             'text': ['Connect these ideas.', 'این مفهوم\u200cها را به هم پیوند دهید.'],
             'links': [['lesson83.html',
                        'Why pump water uphill with electricity to generate electricity again?',
                        'چرا آب را با برق بالا می\u200cبرند تا دوباره برق بسازند؟'],
                       ['lesson85.html',
                        'Where can waste heat from a kiln be used?',
                        'گرمای خروجی کوره کجا به کار می\u200cآید؟']]},
 'photo': 184,
 'step': 84}
