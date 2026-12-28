LESSON = {'number': 55,
 'slug': 'lesson55',
 'minutes': 5,
 'badge': ['AI and technology', 'هوش مصنوعی و فناوری'],
 'title': ['Can you trust an alert?', 'چقدر می‌شود به هشدار دستگاه اعتماد کرد؟'],
 'subtitle': ['A camera stops on a hillside. What would it take to learn how often it was right?',
              'دوربین روی دامنه‌ی کوه می‌ایستد. از کجا بفهمیم چند بار درست دیده است؟'],
 'fig': {'type': 'table',
         'title': ['An imaginary week on watch', 'یک هفته‌ی فرضی در دیده‌بانی'],
         'cols': [['Outcome', 'نتیجه‌ی بررسی'],
                  ['Alerts', 'تعداد هشدار'],
                  ['Log entry', 'در دفتر چه می‌نویسیم؟']],
         'rows': [[['Fire', 'آتش'], ['18', '۱۸'], ['Confirmed alert', 'هشدار درست']],
                  [['Mist', 'مه'], ['5', '۵'], ['False alarm', 'هشدار بی‌جا']],
                  [['Dust', 'گردوخاک'], ['3', '۳'], ['False alarm', 'هشدار بی‌جا']],
                  [['Awaiting review', 'در انتظار بررسی'], ['4', '۴'], ['Leave open', 'پرونده باز بماند']]]},
 'sources': [['https://www.cbsnews.com/sanfrancisco/news/cal-fire-scores-successes-using-ai-spot-wildfires/',
              'CBS / CNN · Scott Slumpff and the Cleveland National Forest fire, 2023'],
             ['https://today.ucsd.edu/story/alertcalifornia-and-cal-fires-fire-detection-ai-program-named-one-of-times-best-inventions-of-2023',
              'UC San Diego · How a fire alert is checked, 2023'],
             ['https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall',
              'Google · Precision and recall']],
 'source_note': ['The forest incident is documented. The logbook is fictional and gives no estimate of the California '
                 'system’s precision.',
                 'ماجرای جنگل مستند است. دفتر کشیک فرضی است و از روی آن نمی‌شود دقت سامانه‌ی کالیفرنیا را '
                 'برآورد کرد.'],
 'concepts': [['Alert precision', 'False alarms', 'Pending reviews'],
              ['دقت هشدار', 'هشدار بی‌جا', 'پرونده‌ی باز']],
 'objectives': [['Count confirmed alerts.',
                 'Allow for cases still under review.',
                 'Find an independent record of missed events.'],
                ['هشدارهای درست را بشمارید.',
                 'اثر پرونده‌های باز را بسنجید.',
                 'برای اتفاق‌های جاافتاده مدرکی مستقل پیدا کنید.']],
 'en': 'One night in July 2023, Scott Slumpff, a California fire battalion chief, noticed something unusual on his '
       'screen. A camera watching the Cleveland National Forest in San Diego County had turned, stopped and zoomed in on '
       'a distant spot.\n'
       'The dispatch centre had yet to hear of a fire. Slumpff was testing a new system. Now he had to decide whether '
       'that tiny spot was worth sending crews to investigate.\n'
       '## Something moved across the valley\n'
       'Take the camera’s place for a moment. You have two pictures of a hillside. In the new one, a pale patch has '
       'appeared above the trees. It wasn’t there in the previous picture. How many explanations can you think of, just '
       'from that glimpse?\n'
       'Brian Norton of the team behind the system explained that mist or dust can sometimes look like smoke. The system '
       'picks up a change and draws the attention of the person at the screen to that particular patch of landscape. The '
       'work of figuring out what it is has just begun.\n'
       '## How do you score a night like that?\n'
       'Slumpff checked the picture, recognised a fire and sent crews straight away. In a report published by CBS, he '
       'recalled that the crews had kept the fire within an area roughly three metres long and three metres wide.\n'
       'Now imagine you’re reviewing the cameras’ performance. A report of this success is on your desk. The first thing '
       'missing from your assessment of the alerts is an account of the nights when someone pulled up the picture and '
       'saw nothing but mist hanging over the trees.\n'
       '## Four blanks in the logbook\n'
       'Our logbook is hypothetical. Each entry in the original log stands for a separate alert. At the end of the week, '
       'we group the outcomes of 30 alerts. Slumpff’s incident is outside these figures.\n'
       '[[fig]]\n'
       'A colleague reports 18 fires out of 26 alerts, about 69%. The arithmetic works for the cases that are closed. '
       'Pencil in the words “among alerts with a known outcome” next to that figure. If we sent the report right now to '
       'someone too busy to read the table, those few words would make a big difference.\n'
       'If all four remaining cases turn out to be mist, the share of correct alerts will be 18 out of 30, or 60%. If '
       'all four turn out to be fires, it will be 22 out of 30, about 73%. For now, the final answer lies somewhere in '
       'that range.\n'
       '## Where would we find a missing case?\n'
       'In machine learning, this share is called precision. Of all the times the alarm went off, how often did the '
       'event we were looking for actually happen? To work it out, divide the number of correct alerts by the total '
       'number of alerts.\n'
       'But what if the camera had never stopped on that distant spot and a passer-by had noticed the fire? The camera '
       'log wouldn’t have a single line about it. To find omissions like that, we’d need another record, such as reports '
       'from crews on the ground.\n'
       '## An experiment in the spam folder\n'
       'Today, glance through a few items in your spam folder using just the sender names and subject lines. Leave the '
       'messages unopened. Count a receipt as a false alarm only if you already know from an independent check that it '
       'is genuine. A familiar name alone is not enough. Put a question mark next to anything you’re unsure about. '
       'Remember the four blanks in the log?\n'
       'Slumpff settled one of those question marks that night. The camera’s value to him was that it showed him which '
       'corner of the forest deserved a second look.\n'
       '##! What to take away\n'
       'Mist can catch a camera’s attention too.\n'
       'Each alert needs checking.\n'
       'An open case is still undecided.\n'
       'Precision counts all alerts in its denominator.\n'
       'Missed fires call for a different log.',
 'fa': 'شبی در ژوئیه‌ی ۲۰۲۳، اسکات اسلامف، از فرماندهان آتش‌نشانی کالیفرنیا، روی صفحه‌ی نمایش اتفاقی عجیب '
       'دید. دوربینی که جنگل ملی کلیولند در شهرستان سن‌دیگو را می‌پایید، چرخیده بود، ایستاده بود و روی '
       'نقطه‌ای دور زوم کرده بود.\n'
       'مرکز اعزام هنوز از آتش‌سوزی خبر نداشت. اسلامف داشت سامانه‌ی تازه‌ای را آزمایش می‌کرد. حالا '
       'باید تصمیم می‌گرفت برای آن نقطه‌ی کوچک نیروی امدادی بفرستد یا نه.\n'
       '## آن سوی دره چیزی تکان خورد\n'
       'برای لحظه‌ای کار دوربین را به عهده بگیرید. دو عکس از یک دامنه دارید. در عکس تازه، بالای درخت‌ها '
       'لکه‌ای روشن پیدا شده که در عکس قبلی نبود. اگر فقط همین را می‌دیدید، چند توضیح برایش داشتید؟\n'
       'به گفته‌ی برایان نورتون از گروه راه‌اندازی سامانه، گاهی مه یا گردوخاک شبیه دود به نظر می‌رسد. '
       'دستگاه تغییر را پیدا می‌کند و توجه کسی را که پای نمایشگر نشسته به همان تکه از منظره می‌کشاند. اینجاست '
       'که تازه کار تشخیص شروع می‌شود.\n'
       '## به چنین شبی چه نمره‌ای بدهیم؟\n'
       'اسلامف تصویر را بررسی کرد، آتش را تشخیص داد و همان موقع نیرو فرستاد. او در گزارشی که شبکه‌ی '
       'سی‌بی‌اس منتشر کرد، گفت گروه توانسته بود آتش را در محدوده‌ای به طول و عرض حدود سه متر مهار کند.\n'
       'حالا فکر کنید مسئول بررسی عملکرد دوربین‌ها هستید. خبر این موفقیت روی میزتان است. برای ارزیابی هشدارها، چیزی '
       'که کم دارید گزارش شب‌هایی است که کسی تصویر را باز کرد و دید بالای درخت‌ها فقط مه نشسته است.\n'
       '## چهار خانه‌ی خالی در دفتر کشیک\n'
       'این دفتر فرضی را برای تمرین ساخته‌ایم. هر ردیف دفتر اصلی مربوط به یک هشدار جداگانه است. در پایان هفته، '
       'نتیجه‌ی بررسی ۳۰ هشدار را دسته‌بندی می‌کنیم. ماجرای اسلامف جزو این اعداد نیست.\n'
       '[[fig]]\n'
       'همکارتان می‌گوید ۱۸ آتش‌سوزی از ۲۶ هشدار، یعنی حدود ۶۹ درصد. حسابش برای پرونده‌های بسته درست است. '
       'کنار عددش با مداد بنویسید «از بین هشدارهای بررسی‌شده». اگر همین الان گزارش را برای کسی بفرستیم که فرصت '
       'خواندن جدول را ندارد، این چند کلمه خیلی به کارش می‌آید.\n'
       'اگر هر چهار مورد باقیمانده مه باشند، سهم هشدارهای درست می‌شود ۱۸ از ۳۰، یعنی ۶۰ درصد. اگر هر چهار مورد آتش '
       'باشند، می‌شود ۲۲ از ۳۰، یعنی حدود ۷۳ درصد. فعلاً جواب نهایی جایی بین این دو سرِ بازه است.\n'
       '## پرونده‌ی گمشده را کجا پیدا کنیم؟\n'
       'اسم این سهم در یادگیری ماشین «دقت هشدار» است. از بین دفعاتی که دستگاه زنگ زده، چند بار همان اتفاقی افتاده که '
       'دنبالش بودیم؟ برای حساب کردنش، تعداد هشدارهای درست را بر تعداد کل هشدارها تقسیم می‌کنیم.\n'
       'اما اگر آن شب دوربین روی نقطه‌ی دور نمی‌ایستاد و رهگذری آتش را می‌دید چه؟ در دفتر هشدارهای دوربین '
       'حتی یک سطر هم به آن آتش نمی‌رسید. برای پیدا کردن چنین جاافتادگی‌هایی باید سراغ پرونده‌های دیگری '
       'مثل گزارش گروه‌های حاضر در محل برویم.\n'
       '## یک آزمایش در پوشه‌ی هرزنامه\n'
       'امروز فقط از روی نام فرستنده و عنوان، چند پیام پوشه‌ی هرزنامه را مرور کنید. پیامی را باز نکنید. فقط اگر از '
       'راه دیگری مطمئنید که رسیدی واقعی به این پوشه رفته، آن را هشدار بی‌جا حساب کنید. نام آشنا به‌تنهایی '
       'کافی نیست. هر جا مطمئن نیستید علامت سؤال بگذارید. آن چهار خانه‌ی خالی دفتر را یادتان هست؟\n'
       'اسلامف آن شب یکی از همین علامت سؤال‌ها را به جواب رساند. ارزش کار دوربین برای او این بود که نشان داد کدام '
       'گوشه‌ی جنگل را دوباره نگاه کند.\n'
       '##! چه برداشتی کنیم\n'
       'مه هم می‌تواند توجه دوربین را جلب کند.\n'
       'هر هشدار به یک بررسی نیاز دارد.\n'
       'پرونده‌ی باز هنوز جواب ندارد.\n'
       'دقت هشدار را از روی همه‌ی هشدارها می‌سنجیم.\n'
       'آتش‌های دیده‌نشده دفتر دیگری می‌خواهند.',
 'quiz': [{'q': ['What did Slumpff do after the camera stopped?', 'اسلامف پس از توقف دوربین چه کرد؟'],
           'options': [['He waited for a call from a passer-by.', 'منتظر تماس یک رهگذر ماند.'],
                       ['He asked dispatch to confirm the first report.', 'از مرکز خواست گزارش اولیه را تأیید کند.'],
                       ['He checked the image and sent crews.', 'تصویر را بررسی کرد و نیرو فرستاد.']],
           'note': ['Dispatch had no report yet. Slumpff saw the fire in the image and acted.',
                    'مرکز هنوز خبری نداشت. خود اسلامف با بررسی تصویر، آتش را تشخیص داد.'],
           'answer': 2},
          {'q': ['Which group gives us the denominator for alert precision?',
                 'برای محاسبه‌ی دقت هشدار، کدام تعداد را در مخرج کسر می‌گذاریم؟'],
           'options': [['Every alert the system raised', 'همه‌ی هشدارهای سامانه'],
                       ['Every fire in the region', 'همه‌ی آتش‌سوزی‌های منطقه'],
                       ['Every image the camera captured', 'همه‌ی تصویرهای دوربین']],
           'note': ['The question starts with the times the alarm went off. Some prove correct and others prove false.',
                    'از دفعاتی شروع می‌کنیم که دستگاه زنگ زده است. هشدارهای درست و بی‌جا هر دو در این '
                    'جمع‌اند.'],
           'answer': 0},
          {'q': ['Two open cases prove to be fires and two are mist. What is the final precision?',
                 'در دفتر فرضی، دو مورد باز آتش و دو مورد دیگر مه بوده‌اند. دقت نهایی چقدر است؟'],
           'options': [['18 of 30, about 60%', '۱۸ از ۳۰، حدود ۶۰ درصد'],
                       ['20 of 30, about 67%', '۲۰ از ۳۰، حدود ۶۷ درصد'],
                       ['22 of 30, about 73%', '۲۲ از ۳۰، حدود ۷۳ درصد']],
           'note': ['Two new confirmations bring 18 up to 20. The log still contains 30 alerts.',
                    'دو تأیید تازه تعداد هشدارهای درست را از ۱۸ به ۲۰ می‌رساند. کل هشدارها همچنان ۳۰ تاست.'],
           'answer': 1},
          {'q': ['What is wrong with calling 69% the final result?',
                 'چرا نمی‌توانیم ۶۹ درصد را نتیجه‌ی قطعی هفته بدانیم؟'],
           'options': [['The calculation counts dust as a fire.', 'گردوخاک را آتش به حساب آورده‌ایم.'],
                       ['The calculation leaves open cases out.',
                        'پرونده‌های باز را از حساب بیرون گذاشته‌ایم.'],
                       ['The calculation counts the same mist twice.', 'هشدارهای مه را دو بار شمرده‌ایم.']],
           'note': ['The fraction 18 out of 26 covers the closed cases alone. Four more outcomes could change the share.',
                    'کسر ۱۸ از ۲۶ فقط برای پرونده‌های بسته است. نتیجه‌ی چهار پرونده‌ی دیگر ممکن است سهم '
                    'را تغییر دهد.'],
           'answer': 1},
          {'q': ['A factory wants to find faulty motors that never triggered an alert. Which record would help?',
                 'کارخانه‌ای دنبال موتورهای خرابی است که هشداری نداشته‌اند. کدام مدرک کمک می‌کند؟'],
           'options': [['A count of each day’s automatic alerts', 'تعداد هشدارهای خودکار هر روز'],
                       ['Pictures of all the motors that triggered alerts', 'عکس همه‌ی موتورهای هشدارگرفته'],
                       ['Independent inspection results for every motor',
                        'نتیجه‌ی بازرسی مستقل همه‌ی موتورها']],
           'note': ['Inspecting every motor also covers the ones that stayed off the alert list.',
                    'بازرسی همه‌ی موتورها، موارد بیرون فهرست هشدار را هم در بر می‌گیرد.'],
           'answer': 2}],
 'related': {'title': ['Beyond the alert log', 'بیرون از دفتر هشدارها'],
             'text': ['Check a sorter’s output, then investigate the faults a camera missed.',
                      'نتیجه‌ی جداسازی پسته را ببینید و بعد سراغ عیب‌هایی بروید که دوربین ندیده است.'],
             'links': [['lesson51.html',
                        'How does a machine learn to sort pistachios?',
                        'ماشین چطور پسته‌ی معیوب را تشخیص می‌دهد؟'],
                       ['lesson56.html', 'Which faults did the system miss?', 'سامانه چند عیب را از دست داده است؟']]},
 'photo': 155,
 'step': 55}
