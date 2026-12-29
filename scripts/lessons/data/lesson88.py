LESSON = {'number': 88,
 'slug': 'lesson88',
 'minutes': 6,
 'badge': ['Energy, engineering and the future of industry', 'انرژی، مهندسی و آینده\u200cی صنعت'],
 'title': ['What percentage of the shift was the machine available?',
           'ماشین چند درصد شیفت آماده\u200cی کار بوده است؟'],
 'subtitle': ['Afshin separates stoppages from running speed.',
              'افشین توقف\u200cها را از سرعت کار جدا می\u200cکند.'],
 'fig': {'type': 'table',
         'title': ['Hypothetical shift time', 'زمان فرضی شیفت'],
         'cols': [['Category', 'دسته'], ['Minutes', 'دقیقه']],
         'rows': [[['Whole shift', 'کل شیفت'], ['480', '۴۸۰']],
                  [['Scheduled break', 'استراحت برنامه\u200cریزی\u200cشده'], ['30', '۳۰']],
                  [['Planned production', 'تولید برنامه\u200cریزی\u200cشده'], ['450', '۴۵۰']],
                  [['Unplanned stops', 'توقف پیش\u200cبینی\u200cنشده'], ['45', '۴۵']],
                  [['Running time', 'زمان کارکرد'], ['405', '۴۰۵']]]},
 'sources': [['https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-34.pdf#page=7',
              'NIST AMS 100-34 (2020), PDF page 7, Executive Summary, Preventable Losses']],
 'source_note': ['Lesson 88: narrative data are hypothetical; the cited primary source is separate.',
                 'درس 88: اعداد داستان فرضی هستند؛ منبع اصلی جداگانه مشخص شده است.'],
 'concepts': [['Availability', 'Planned production', 'Downtime'],
              ['آمادگی', 'تولید برنامه\u200cریزی\u200cشده', 'زمان توقف']],
 'objectives': [['Explain availability in context.',
                 'Apply planned production to a new example.',
                 'Evaluate a decision using downtime.'],
                ['مفهوم آمادگی را در متن داستان توضیح دهید.',
                 'از تولید برنامه\u200cریزی\u200cشده در یک مثال تازه استفاده کنید.',
                 'یک تصمیم را با توجه به زمان توقف ارزیابی کنید.']],
 'en': '## The machine that was available for most of the day\n'
       'At a fictional packaging workshop in Karaj, Afshin receives a complaint that the packing machine did '
       'not complete as many boxes as expected. He is asked whether the problem is that the machine stopped '
       'too often, or that it ran slowly when it was operating. He decides to start with a time record '
       'rather than treating every shortfall in output as the same problem.\n'
       '## Start with the planned time\n'
       'Availability is a ratio of operating time to planned production time under a stated definition. For '
       'this lesson, planned production time excludes a scheduled break during which production was never '
       'intended to run. Stops during the planned production period are counted as lost time. This '
       'definition is useful only when the team records it and applies it in the same way across '
       'comparisons.\n'
       'An equipment report might use a different availability definition for maintenance or reliability '
       'purposes. The label alone is insufficient; the report must state what is included in the denominator '
       'and what kinds of stoppages are excluded. Here, we are examining production availability as one '
       'component of overall equipment effectiveness.\n'
       '## The shift in minutes\n'
       'Afshin uses a fictional eight-hour shift, equivalent to 480 minutes. A scheduled break occupies 30 '
       'minutes. That leaves a hypothetical planned production time of 450 minutes. Unplanned stops during '
       'that period consume 45 minutes, so recorded running time is 405 minutes. Availability is 405 divided '
       'by 450, or 90 percent. Counting the whole shift as the denominator would give 84.375 percent, but it '
       'answers a different question.\n'
       '[[fig]]\n'
       'This ratio says nothing by itself about the speed of the machine while it runs, nor about the number '
       'of good boxes. A machine can have a high availability figure and still produce little because it '
       'runs below its expected speed or creates defects. Keeping availability, performance and quality '
       'separate helps point towards different kinds of investigation.\n'
       '## The broader cost of stops\n'
       'A NIST research report on maintenance economics, published in 2020, analysed manufacturing survey '
       'data for 2016. Its executive summary estimated that preventable maintenance-related downtime '
       'accounted for 18.1 billion US dollars in losses in the covered U.S. discrete manufacturing sectors. '
       'This is a survey-based sector estimate, not the cost of downtime at the packaging workshop. It '
       'covers specified manufacturing industries and does not establish how much money any one minute of '
       "stoppage costs in Afshin's case.\n"
       'The figure highlights why consistent downtime records matter. Planned stops, faults and '
       'interruptions for lack of materials can require very different responses.\n'
       '## Recording what happens tomorrow\n'
       'Afshin asks the team to log start and end times and a reason category for each stop, while keeping '
       'production speed and defect records separately. The supervisor agrees to investigate categories with '
       'repeated losses rather than assuming a particular cause. Today, take a hypothetical 300 minutes of '
       'planned production. If stops take 30 minutes, operating time is 270 minutes and availability is 90 '
       'percent. Then imagine all 270 minutes were spent running at half the expected output rate. '
       'Availability is unchanged, but production is affected. Afshin finishes his report by separating the '
       'time problem from the speed problem.\n'
       '##! What to take away\n'
       'Availability uses a clearly defined time denominator.\n'
       'Planned exclusions must be recorded consistently.\n'
       'Operating speed differs from availability.\n'
       'Quality is another distinct production measure.\n'
       'Stop categories support targeted investigation.',
 'fa': '## ماشینی که بیشتر روز در دسترس بوده است\n'
       'افشین در یک کارگاه خیالی بسته\u200cبندی در کرج گزارشی دریافت می\u200cکند که نشان می\u200cدهد دستگاه '
       'بسته\u200cبندی به تعداد مورد انتظار جعبه تحویل نداده است. از او می\u200cپرسند مشکل این است که دستگاه '
       'بارها متوقف شده یا اینکه در زمان روشن بودن با سرعت کمتر کار کرده است. او تصمیم می\u200cگیرد ابتدا '
       'گزارشی از زمان\u200cهای کار و توقف تهیه کند، به جای اینکه تمام موارد کاهش خروجی را یک مشکل یکسان '
       'بداند.\n'
       '## شروع از زمان برنامه\u200cریزی\u200cشده\n'
       'آمادگی ماشین در این درس نسبت زمان کارکرد به زمان برنامه\u200cریزی\u200cشده\u200cی تولید است؛ البته '
       'با تعریفی که از قبل مشخص می\u200cکنیم. زمان برنامه\u200cریزی\u200cشده\u200cی تولید در مثال ما شامل '
       'یک استراحت تعیین\u200cشده نیست، چون قرار نبوده در آن زمان تولید انجام شود. توقف\u200cهایی که در '
       'بازه\u200cی برنامه\u200cریزی\u200cشده\u200cی تولید اتفاق می\u200cافتند به عنوان زمان ازدست\u200cرفته '
       'محسوب می\u200cشوند. این تعریف زمانی مفید است که گروه آن را ثبت کند و در مقایسه\u200cهای مختلف به یک '
       'روش ثابت به کار ببرد.\n'
       'گزارش دیگری درباره\u200cی نگهداری تجهیزات یا قابلیت اطمینان ممکن است تعریف متفاوتی از آمادگی داشته '
       'باشد. تنها دیدن نام شاخص کافی نیست؛ باید بدانیم مخرج شامل چه زمان\u200cهایی است و چه نوع '
       'توقف\u200cهایی از محاسبه کنار گذاشته می\u200cشوند. در اینجا آمادگی تولید را به عنوان یکی از اجزای '
       'اثربخشی کلی تجهیزات بررسی می\u200cکنیم.\n'
       '## شیفت بر حسب دقیقه\n'
       'افشین از یک شیفت فرضی هشت\u200cساعته، معادل ۴۸۰ دقیقه، استفاده می\u200cکند. استراحت '
       'برنامه\u200cریزی\u200cشده ۳۰ دقیقه طول می\u200cکشد. پس زمان فرضی برنامه\u200cریزی\u200cشده\u200cی '
       'تولید ۴۵۰ دقیقه است. توقف\u200cهای پیش\u200cبینی\u200cنشده در این بازه ۴۵ دقیقه طول کشیده\u200cاند و '
       'زمان ثبت\u200cشده\u200cی کارکرد ۴۰۵ دقیقه است. آمادگی برابر ۴۰۵ تقسیم بر ۴۵۰، یعنی ۹۰ درصد است. اگر '
       'تمام شیفت را در مخرج بگذاریم به ۸۴٫۳۷۵ درصد می\u200cرسیم، اما این عدد به سؤال دیگری پاسخ '
       'می\u200cدهد.\n'
       '[[fig]]\n'
       'این نسبت به تنهایی چیزی درباره\u200cی سرعت ماشین در حالی که کار می\u200cکند یا تعداد جعبه\u200cهای '
       'سالم نمی\u200cگوید. ممکن است دستگاه آمادگی بالایی داشته باشد اما به دلیل کار با سرعت کمتر از مقدار '
       'مورد انتظار یا تولید قطعات معیوب، خروجی کمی تحویل دهد. جدا نگه داشتن آمادگی، عملکرد و کیفیت کمک '
       'می\u200cکند برای هر مسئله مسیر متفاوتی برای بررسی پیدا کنیم.\n'
       '## هزینه\u200cی توقف در مقیاسی بزرگ\u200cتر\n'
       'گزارش پژوهشی مؤسسه\u200cی ملی استاندارد و فناوری آمریکا درباره\u200cی اقتصاد نگهداری ماشین\u200cآلات '
       'که در سال ۲۰۲۰ منتشر شد، داده\u200cهای گردآوری\u200cشده از صنایع تولیدی سال ۲۰۱۶ را بررسی کرد. '
       'خلاصه\u200cی گزارش، زیان توقف\u200cهای قابل پیشگیری مرتبط با نگهداری را در صنایع تولید گسسته\u200cی '
       'تحت پوشش مطالعه، ۱۸٫۱ میلیارد دلار آمریکا برآورد کرد. این عدد یک برآورد مبتنی بر پیمایش صنایع است و '
       'هزینه\u200cی توقف در کارگاه بسته\u200cبندی داستان ما نیست. گزارش بعضی صنایع مشخص را پوشش می\u200cدهد '
       'و نمی\u200cتوان از روی آن هزینه\u200cی هر دقیقه توقف ماشین افشین را حساب کرد.\n'
       'عدد گزارش نشان می\u200cدهد چرا ثبت منظم زمان\u200cهای توقف اهمیت دارد. برای توقف '
       'برنامه\u200cریزی\u200cشده، خرابی و توقف ناشی از نرسیدن مواد اولیه ممکن است پاسخ\u200cهای بسیار '
       'متفاوتی لازم باشد.\n'
       '## فردا چه چیزی ثبت می\u200cشود؟\n'
       'افشین از گروه می\u200cخواهد زمان شروع و پایان هر توقف و دسته\u200cی علت آن را ثبت کنند و گزارش سرعت '
       'و عیب محصول نیز جدا باقی بماند. سرپرست موافقت می\u200cکند دسته\u200cهایی را که بارها اتلاف ایجاد '
       'کرده\u200cاند بررسی کند و از ابتدا علت خاصی را قطعی نداند. برای تمرین امروز ۳۰۰ دقیقه زمان فرضی '
       'برنامه\u200cریزی تولید را در نظر بگیرید. اگر توقف\u200cها ۳۰ دقیقه باشند، زمان کارکرد ۲۷۰ دقیقه و '
       'آمادگی ۹۰ درصد است. سپس تصور کنید دستگاه تمام این ۲۷۰ دقیقه را با نصف نرخ مورد انتظار تولید کرده '
       'باشد. آمادگی عوض نشده، اما خروجی تولید تغییر کرده است. افشین گزارشش را با تفکیک مشکل زمان و مشکل '
       'سرعت به پایان می\u200cرساند.\n'
       '##! چه برداشتی کنیم\n'
       'مخرج شاخص آمادگی باید تعریف روشنی داشته باشد.\n'
       'زمان\u200cهای کنارگذاشته\u200cشده باید به طور یکسان ثبت شوند.\n'
       'سرعت کار با آمادگی ماشین متفاوت است.\n'
       'کیفیت شاخص جداگانه\u200cای در تولید محسوب می\u200cشود.\n'
       'دسته\u200cبندی توقف\u200cها به بررسی هدفمند کمک می\u200cکند.',
 'quiz': [{'q': ['What problem did Afshin investigate?', 'افشین چه مشکلی را بررسی کرد؟'],
           'options': [['Lower than expected production', 'تولید کمتر از انتظار'],
                       ['Higher material prices', 'قیمت بالاتر مواد'],
                       ['Longer customer invoices', 'فاکتورهای طولانی\u200cتر']],
           'answer': 0,
           'note': ['He examines stoppages and speed.', 'او توقف و سرعت را بررسی می\u200cکند.']},
          {'q': ['Which denominator is used in this lesson?', 'مخرج شاخص در این درس چیست؟'],
           'options': [['Total calendar time', 'کل زمان تقویمی'],
                       ['Planned production time', 'زمان برنامه\u200cریزی\u200cشده\u200cی تولید'],
                       ['Machine age', 'عمر دستگاه']],
           'answer': 1,
           'note': ['The definition excludes the scheduled break.',
                    'این تعریف استراحت برنامه\u200cریزی\u200cشده را کنار می\u200cگذارد.']},
          {'q': ['What is availability for 360 planned and 36 stopped minutes?',
                 'آمادگی برای ۳۶۰ دقیقه برنامه و ۳۶ دقیقه توقف چیست؟'],
           'options': [['80%', '۸۰ درصد'], ['85%', '۸۵ درصد'], ['90%', '۹۰ درصد']],
           'answer': 2,
           'note': ['324 divided by 360 equals 90%.', '۳۲۴ تقسیم بر ۳۶۰ برابر ۹۰ درصد است.']},
          {'q': ['Which claim is mistaken?', 'کدام ادعا اشتباه است؟'],
           'options': [['High availability guarantees high output.',
                        'آمادگی بالا خروجی بالا را تضمین می\u200cکند.'],
                       ['Speed affects output.', 'سرعت بر خروجی اثر دارد.'],
                       ['Quality affects good output.', 'کیفیت بر خروجی سالم اثر دارد.']],
           'answer': 0,
           'note': ['Speed and quality may still be low.', 'سرعت و کیفیت ممکن است پایین باشند.']},
          {'q': ['What helps find recurring losses?', 'چه چیزی به شناخت اتلاف تکراری کمک می\u200cکند؟'],
           'options': [['Machine colour list', 'فهرست رنگ دستگاه\u200cها'],
                       ['Stop times and reasons', 'زمان و علت توقف\u200cها'],
                       ['Only final sales', 'فقط فروش نهایی']],
           'answer': 1,
           'note': ['Categories identify repeated interruptions.',
                    'دسته\u200cها وقفه\u200cهای تکراری را مشخص می\u200cکنند.']}],
 'related': {'title': ['Related lessons', 'درس\u200cهای مرتبط'],
             'text': ['Connect these ideas.', 'این مفهوم\u200cها را به هم پیوند دهید.'],
             'links': [['lesson87.html',
                        'How many parts passed the first time?',
                        'چند قطعه بار اول سالم بیرون آمد؟'],
                       ['lesson89.html',
                        'Did the farm produce more with less land?',
                        'مزرعه با زمین کمتر محصول بیشتری داده است؟']]},
 'photo': 188,
 'step': 88}
