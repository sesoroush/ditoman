LESSON = {'number': 56,
 'slug': 'lesson56',
 'minutes': 5,
 'badge': ['AI and technology', 'هوش مصنوعی و فناوری'],
 'title': ['Which faults did the system miss?', 'سامانه چند عیب را از دست داده است؟'],
 'subtitle': ['A screw lands in the right bin for the wrong reason. Does the camera get a mark?',
              'پیچ به دلیل اشتباهی در جعبه‌ی درست افتاده است. به دوربین نمره می‌دهید؟'],
 'fig': {'type': 'table',
         'title': ['The screw category in MVTec AD, 2019', 'گروه پیچ‌ها در مجموعه‌ی ام‌وی‌تک، ۲۰۱۹'],
         'cols': [['What was counted', 'چه چیزی شمرده شد؟'], ['Count', 'تعداد'], ['Why keep it?', 'کاربرد در آزمایش']],
         'rows': [[['Sound training images', 'عکس سالم برای آموزش'],
                   ['320', '۳۲۰'],
                   ['Learn usual shapes', 'یادگیری شکل‌های معمول']],
                  [['Sound test images', 'عکس سالم در آزمون'],
                   ['41', '۴۱'],
                   ['Check false rejections', 'بررسی رد بی‌دلیل']],
                  [['Defective test images', 'عکس معیوب در آزمون'],
                   ['119', '۱۱۹'],
                   ['Check missed pictures', 'بررسی عکس‌های جاافتاده']],
                  [['Marked defect regions', 'ناحیه‌ی معیوب علامت‌خورده'],
                   ['135', '۱۳۵'],
                   ['Check fault locations', 'بررسی محل عیب‌ها']]]},
 'sources': [['https://openaccess.thecvf.com/content_CVPR_2019/papers/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.pdf',
              'Bergmann et al. · CVPR 2019, table 1 and section 3'],
             ['https://link.springer.com/article/10.1007/s11263-020-01400-4',
              'International Journal of Computer Vision · MVTec AD, Munich'],
             ['https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall',
              'Google · Counting missed positives and measuring recall']],
 'source_note': ['The table gives dataset counts. The two bins, the glint and the printer are hypothetical and do not '
                 'describe the performance of any tested MVTec model.',
                 'جدول مشخصات مجموعه‌ی عکس‌ها را نشان می‌دهد. ماجرای جعبه‌ها، برق سر پیچ و چاپخانه '
                 'فرضی‌اند. نمره‌های تمرین مربوط به دستگاه‌های آزمایش‌شده در مقاله نیستند.'],
 'concepts': [['Recall', 'Missed faults', 'Units of inspection'], ['بازیابی', 'خرابی‌های جاافتاده', 'واحد بازرسی']],
 'objectives': [['Distinguish a part from its damaged regions.',
                 'Calculate recall using an independent count.',
                 'Design a check of the parts that passed.'],
                ['قطعه را از ناحیه‌های آسیب‌دیده‌اش تفکیک کنید.',
                 'با شمارش مستقل، بازیابی را حساب کنید.',
                 'برای قطعه‌های پذیرفته‌شده آزمونی طراحی کنید.']],
 'en': 'At MVTec Software in Munich, Paul Bergmann and his colleagues decided to set an exam for machines. One question '
       'on their paper was whether the metal screw in front of the camera had a defect.\n'
       'For practice, the team supplied pictures of sound parts only. For the exam they slipped pictures of damaged '
       'screws in among the good ones. There was another twist. The tip of the screw could point in a different '
       'direction in every picture.\n'
       '## Show me the scratch in the picture\n'
       'At school, a teacher usually knows the answers before marking the papers. Bergmann’s group had an answer ready '
       'for each photograph, too. They had marked the damaged area so precisely that you could tell which individual '
       'points in the picture belonged to it.\n'
       'Why go to all that trouble? Imagine a screw with a broken tip. A camera rejects it because of a glint on the '
       'head. If the table holds just two bins, “sound” and “defective”, the screw has landed in the right one. If a '
       'repair technician wants to know where the fault is, the camera has sent them to the opposite end of the screw.\n'
       '## Why are there two counts for the screws?\n'
       'Let’s turn to the answer sheet in Bergmann’s 2019 paper. In the row for screws, we find the number 119 close to '
       'the number 135. The difference looks almost like a typing mistake. Reading the column headings tells us what the '
       'team counted.\n'
       '[[fig]]\n'
       'One photograph can contain several damaged areas. Even if we pick out every picture with a defect, we still '
       'don’t know whether we found every damaged area. To count the defective pictures we missed, we start from 119. To '
       'count missed regions, we start from 135.\n'
       '## Two bins in Qazvin\n'
       'In a hypothetical workshop in Qazvin, an inspector called Narges wants to know which screws the machine '
       'overlooks. She asks her colleague to keep both bins. She’s as interested in the one marked “sound” as in the one '
       'full of rejects.\n'
       'She inspects every screw in that run without looking at the machine’s verdict. She finds 24 faulty screws in '
       'all. When she uncovers the labels on the bins, she sees that 18 faulty screws landed in the reject bin and 6 in '
       'the bin for sound parts.\n'
       'The share of actual faults that a system finds is called recall. For Narges, the unit in this test is one screw. '
       'The machine caught 18 of the 24 damaged screws, giving it a recall of 75%. Those other 6 are more interesting to '
       'Narges than the score itself. All 6 have broken tips.\n'
       'Narges proposes a test for the next run. Photograph the same screws at different angles and see how a tip '
       'pointing towards the camera compares with other positions. She has yet to find evidence that the angle caused '
       'the errors.\n'
       '## Bergmann’s exam on a scrap of paper\n'
       'Today, draw some circles and leave a small gap in the outline of a few. Give one circle two separate gaps. Ask a '
       'friend to ring the circles with gaps and then put a dot on each individual gap they noticed.\n'
       'Mark the paper twice. The first time, score the circles. The second time, score the gaps. You’ve made a pocket '
       'version of the answer key the Munich team built so people could compare inspection methods.\n'
       '##! What to take away\n'
       'A single part can have several faults.\n'
       'We choose what to count first.\n'
       'The bin for sound parts needs inspection too.\n'
       'Recall measures the share of real faults found.\n'
       'The location of a defect can suggest the next test.',
 'fa': 'پل برگمان و همکارانش در شرکت نرم‌افزاری ام‌وی‌تک در مونیخ تصمیم گرفتند برای ماشین‌ها امتحان '
       'طراحی کنند. یکی از سؤال‌های امتحانشان این بود که آیا پیچ فلزی جلوی دوربین عیبی دارد؟\n'
       'برای تمرین، فقط عکس قطعه‌های سالم را در اختیار برنامه می‌گذاشتند. برای آزمون، عکس پیچ‌های خراب را '
       'هم لابه‌لای عکس‌های سالم می‌گذاشتند. یک دردسر دیگر هم بود. نوک پیچ در هر عکس ممکن بود به طرف '
       'دیگری باشد.\n'
       '## جای خراش را روی عکس نشانم بده\n'
       'معلم معمولاً پیش از تصحیح برگه‌ها جواب سؤال‌ها را می‌داند. گروه برگمان هم برای هر عکس پاسخ آماده '
       'کرده بود. حتی دور قسمت آسیب‌دیده را چنان دقیق مشخص کرده بودند که می‌شد فهمید کدام نقطه‌های تصویر '
       'به آن قسمت تعلق دارند.\n'
       'این زحمت چه فایده‌ای داشت؟ یک پیچ فرضی را در نظر بگیرید که نوکش شکسته است. دوربین به‌خاطر برق افتادن '
       'سر پیچ آن را کنار می‌گذارد. اگر روی میز فقط دو جعبه‌ی «سالم» و «معیوب» داشته باشیم، پیچ در جعبه‌ی '
       'درست افتاده است. اگر تعمیرکار بخواهد بداند کجای پیچ ایراد دارد، دوربین او را به سرِ دیگر قطعه فرستاده است.\n'
       '## چرا دو عدد برای عیب‌های پیچ داریم؟\n'
       'بیایید صفحه‌ی جواب‌ها را در مقاله‌ی سال ۲۰۱۹ برگمان ورق بزنیم. در ردیف پیچ‌ها، عدد ۱۱۹ نزدیک '
       'عدد ۱۳۵ است. این اختلاف در نگاه اول شبیه اشتباه تایپی است. بالای هر ستون را بخوانیم تا ببینیم چه '
       'شمرده‌اند.\n'
       '[[fig]]\n'
       'ممکن است یک عکس چند ناحیه‌ی معیوب داشته باشد. حتی اگر همه‌ی عکس‌های خراب را درست جدا کنیم، هنوز '
       'معلوم نیست همه‌ی آن ناحیه‌ها را پیدا کرده باشیم. اگر بخواهیم تعداد عکس‌های خرابِ پیدانشده را حساب '
       'کنیم، باید از ۱۱۹ شروع کنیم. برای شمردن ناحیه‌ها باید از ۱۳۵ شروع کنیم.\n'
       '## دو جعبه از قزوین\n'
       'در یک کارگاه فرضی در قزوین، نرگس، بازرس کارگاه، می‌خواهد بفهمد کدام پیچ‌ها از چشم دستگاه دور '
       'می‌مانند. به همکارش می‌گوید هر دو جعبه را نگه دارد. جعبه‌ی سالم‌ها هم برای او به '
       'اندازه‌ی جعبه‌ی مردودی‌ها دیدنی است.\n'
       'او بدون نگاه کردن به نظر دستگاه، تک‌تک پیچ‌های آن نوبت را بررسی می‌کند. در مجموع ۲۴ پیچ خراب پیدا '
       'می‌کند. وقتی برچسب جعبه‌ها را می‌خواند، می‌بیند ۱۸ پیچ خراب در جعبه‌ی مردودی‌ها '
       'بوده‌اند و ۶ تا در جعبه‌ی سالم‌ها.\n'
       'به سهم عیب‌هایی که دستگاه پیدا کرده «بازیابی» می‌گویند. واحد نرگس در این آزمایش یک پیچ است. دستگاهش ۱۸ '
       'پیچ از ۲۴ پیچ خراب را گرفته، یعنی بازیابی ۷۵ درصد است. آن ۶ تای دیگر برای نرگس از خود نمره جالب‌ترند. نوک '
       'هر ۶ پیچ شکسته است.\n'
       'نرگس برای نوبت بعد آزمایشی پیشنهاد می‌کند. از همان پیچ‌ها در جهت‌های مختلف عکس بگیرند تا ببینند '
       'وقتی نوک پیچ رو به دوربین است چه فرقی با حالت‌های دیگر دارد. هنوز مدرکی ندارد که جهت پیچ علت اشتباه بوده '
       'باشد.\n'
       '## امتحان برگمان روی یک تکه کاغذ\n'
       'امروز چند دایره بکشید و روی حاشیه‌ی بعضی از آن‌ها شکاف کوچکی بگذارید. روی یکی از دایره‌ها دو شکاف '
       'جدا از هم بگذارید. از دوستی بخواهید دور دایره‌های شکاف‌دار خط بکشد، بعد روی تک‌تک شکاف‌هایی '
       'که دیده نقطه بگذارد.\n'
       'دو بار برگه را تصحیح کنید. بار اول به دایره‌ها نمره بدهید و بار دوم به شکاف‌ها. حالا خودتان یک '
       'نمونه‌ی کوچک از همان پاسخ‌نامه‌ای دارید که گروه مونیخ برای مقایسه‌ی روش‌های بازرسی '
       'ساخت.\n'
       '##! چه برداشتی کنیم\n'
       'یک قطعه ممکن است چند عیب داشته باشد.\n'
       'اول واحد شمارش را انتخاب می‌کنیم.\n'
       'جعبه‌ی سالم‌ها هم بازرسی می‌خواهد.\n'
       'بازیابی سهم خرابی‌های پیداشده است.\n'
       'جای عیب می‌تواند سرنخ آزمایش بعدی باشد.',
 'quiz': [{'q': ['Which pictures did Bergmann’s team supply for practice?',
                 'گروه برگمان کدام عکس‌ها را برای تمرین در اختیار برنامه گذاشت؟'],
           'options': [['Only pictures of undamaged parts', 'فقط عکس قطعه‌های سالم'],
                       ['Only pictures of damaged parts', 'فقط عکس قطعه‌های معیوب'],
                       ['Matched pairs of sound and damaged parts', 'جفت عکس از قطعه‌های سالم و معیوب']],
           'note': ['The program saw what a sound part looked like before facing a mix of items in the test.',
                    'برنامه اول شکل قطعه‌ی سالم را می‌دید. عکس‌های معیوب در آزمون به جمع اضافه شدند.'],
           'answer': 0},
          {'q': ['To measure recall by screw, what should Narges count first?',
                 'برای سنجش بازیابی بر اساس تعداد پیچ، نرگس اول چه چیزی را بشمارد؟'],
           'options': [['All screws the machine rejected', 'همه‌ی پیچ‌هایی که دستگاه رد کرد'],
                       ['All damaged spots in the pictures', 'همه‌ی ناحیه‌های آسیب‌دیده در عکس‌ها'],
                       ['All faulty screws in both bins', 'همه‌ی پیچ‌های معیوب هر دو جعبه']],
           'note': ['Each damaged screw counts once, including any that the machine let through.',
                    'هر پیچ خراب یک بار شمرده می‌شود، از جمله پیچ‌هایی که دستگاه عبور داده است.'],
           'answer': 2},
          {'q': ['In another hypothetical run, a camera catches 21 of 24 faulty screws. What is its recall?',
                 'در نوبت فرضی دیگری، دوربین ۲۱ پیچ از ۲۴ پیچ خراب را می‌گیرد. بازیابی چقدر است؟'],
           'options': [['12.5 per cent', '۱۲٫۵ درصد'], ['87.5 per cent', '۸۷٫۵ درصد'], ['75.0 per cent', '۷۵٫۰ درصد']],
           'note': ['Divide 21 by 24. The 3 missed screws account for the remaining 12.5%.',
                    '۲۱ را بر ۲۴ تقسیم می‌کنیم. سهم آن ۳ پیچ جاافتاده، ۱۲٫۵ درصد باقیمانده است.'],
           'answer': 1},
          {'q': ['The machine rejects a screw with a broken tip because its head shines. What can we confirm?',
                 'دستگاه پیچ نوک‌شکسته را به‌خاطر برق سرش کنار می‌گذارد. چه چیزی را می‌دانیم؟'],
           'options': [['The bin is right but the location is wrong.', 'جعبه درست است و جای عیب اشتباه است.'],
                       ['The bin and the location are both right.', 'جعبه و محل عیب هر دو درست‌اند.'],
                       ['The bin is wrong but the location is right.', 'جعبه اشتباه است و جای عیب درست است.']],
           'note': ['Rejecting that screw gets the sorting decision right. The glint is at the other end from the break.',
                    'پیچ باید کنار می‌رفت، اما برق سر پیچ در انتهای مخالف شکستگی است.'],
           'answer': 0},
          {'q': ['A printer wants to count every ink spot a scanner misses. What answer key should the team prepare?',
                 'چاپخانه می‌خواهد تک‌تک لکه‌های جوهری را که پویشگر نمی‌بیند بشمارد. کدام '
                 'پاسخ‌نامه لازم است؟'],
           'options': [['A list of pages with at least one spot', 'فهرست صفحه‌هایی که دست‌کم یک لکه دارند'],
                       ['A list of sheets the scanner rejected', 'فهرست برگه‌هایی که پویشگر رد کرده است'],
                       ['A map of every spot on each page', 'نقشه‌ی جای همه‌ی لکه‌های هر صفحه']],
           'note': ['A page can carry several spots. A map lets the team check each one against the scan.',
                    'ممکن است روی یک صفحه چند لکه باشد. با نقشه می‌توان هر لکه را جداگانه با نتیجه‌ی پویش '
                    'مقایسه کرد.'],
           'answer': 2}],
 'related': {'title': ['Two more tests for a camera', 'دو آزمایش دیگر برای دوربین'],
             'text': ['Examine the pictures held back from training and the alerts that followed.',
                      'عکس‌هایی را که برای آزمون کنار مانده‌اند و هشدارهای بعدی را بررسی کنید.'],
             'links': [['lesson52.html',
                        'Why keep some data away from a model?',
                        'چرا بخشی از داده را باید از مدل پنهان کرد؟'],
                       ['lesson55.html', 'Can you trust an alert?', 'چقدر می‌شود به هشدار دستگاه اعتماد کرد؟']]},
 'photo': 156,
 'step': 56}
