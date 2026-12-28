LESSON = {'number': 68,
 'slug': 'lesson68',
 'minutes': 5,
 'badge': ['Entrepreneurship and business', 'کارآفرینی و کسب‌وکار'],
 'title': ['Where is the bottleneck?', 'گلوگاه خط تولید کجاست؟'],
 'subtitle': ['The saw is ahead of schedule. Why is the van still waiting for chairs?',
              'اره از برنامه جلو افتاده است. چرا وانت هنوز منتظر صندلی‌هاست؟'],
 'fig': {'type': 'flow',
         'title': ['A hypothetical chair line at a steady pace · sets per shift',
                   'مسیر فرضی ساخت صندلی در کار پیوسته، بر حسب دست قطعه در شیفت'],
         'steps': [['Cutting can prepare 90 sets. Each set makes one chair.',
                    'برش برای ۹۰ صندلی قطعه آماده می‌کند. سهم هر صندلی یک دست است.'],
                   ['Painting can take 60 sets. The rest wait for space.',
                    'رنگ‌کاری برای ۶۰ دست جا دارد. بقیه منتظر می‌مانند.'],
                   ['Assembly can handle 70 sets if enough painted parts arrive.',
                    'مونتاژ با قطعه‌ی رنگ‌شده‌ی کافی، ۷۰ دست را آماده می‌کند.'],
                   ['At this pace at most 60 chairs can leave per shift on average.',
                    'با این آهنگ، میانگین خروجی هر شیفت حداکثر ۶۰ صندلی است.']]},
 'sources': [['https://mdpi-res.com/d_attachment/processes/processes-07-00816/article_deploy/processes-07-00816.pdf?version=1572941169#page=12',
              'Emad Alzubi and team · Wooden furniture simulation, 2019, tables 7–9']],
 'source_note': ['The waiting times come from table 8 of a simulation study. They measure time in a queue. The chair '
                 'line in Tabriz and all its capacities are hypothetical.',
                 'زمان‌های انتظار از جدول ۸ پژوهش شبیه‌سازی آمده‌اند و مدت ماندن قطعه در صف را نشان '
                 'می‌دهند. خط صندلی تبریز و تمام ظرفیت‌هایش فرضی‌اند.'],
 'concepts': [['Capacity per shift', 'Bottleneck', 'Work waiting in line'],
              ['ظرفیت هر شیفت', 'گلوگاه', 'کار منتظر در صف']],
 'objectives': [['Express all stages in the same unit.',
                 'Locate the step limiting finished output.',
                 'Predict where a queue could move.'],
                ['ظرفیت مرحله‌ها را به واحد مشترک بنویسید.',
                 'مرحله‌ی محدودکننده‌ی خروجی را پیدا کنید.',
                 'جابه‌جایی احتمالی صف را پیش‌بینی کنید.']],
 'en': 'A van waits outside a furniture workshop in Tabriz. The saw has fallen silent and the cutting crew have put '
       'their tools away. An apprentice asks where to pick up the load. Babak looks at the wooden legs lined up by the '
       'paint room. So many parts, so much space left in the van.\n'
       'In this hypothetical workshop, Babak plans the next shift. The cutting crew offer to start early. Babak pulls a '
       'pencil from behind his ear and sketches a chair on a scrap of cardboard. Where does that chair get stuck?\n'
       '## You can’t add legs to chairs\n'
       'The cutting crew count legs and backs. The painter talks in minutes. Assembly counts finished chairs. Babak '
       'points to his sketch. Put all the parts needed for that chair together and you have a set. Now each team can say '
       'how many sets it can send out the door in a normal shift.\n'
       'For the paint room, first subtract equipment setup and routine stops from the shift. When parts are painted '
       'together, share the time for a batch among the sets that fit in that batch.\n'
       'Babak’s hypothetical schedule leaves 420 usable minutes. Each set takes an average of 7 minutes of room time. '
       'Dividing 420 by 7 gives space for 60 sets per shift.\n'
       '[[fig]]\n'
       '## A noisy saw and a quiet van\n'
       'If cutting prepares all 90 sets in this hypothetical shift and painting takes 60, another 30 join the queue. At '
       'the far end of the line, the assembly team could do more but runs short of painted parts.\n'
       'The step limiting the pace of finished chairs is called the bottleneck. Here the line is already running, the '
       'drying racks have space and no other products enter the line. Starting with an empty workshop, we’d have to wait '
       'for the first chair to get through every stage.\n'
       '## Where did parts wait at another factory?\n'
       'In a 2019 study, Emad Alzubi and his team simulated wooden furniture production on a computer. Their table for '
       'cupboards and cladding showed a wait of 59.6 hours for assembly and 6.7 hours for painting. Those hours '
       'represent time spent in the queue. The work itself could be much quicker.\n'
       'In that model, parts waited longest outside assembly. So Babak leaves space on the back of the cardboard to '
       'record arrival and start times separately tomorrow.\n'
       '## What about tomorrow’s queue?\n'
       'In a hypothetical trial, getting the trolleys ready in advance reduces paint room time to 5 minutes per set. Its '
       'new capacity is 84 sets, but assembly still has room for 70. Running the paint room flat out would now create a '
       'queue at assembly.\n'
       'Babak takes the early start for cutting off the schedule. The team will record when finished chairs come out. '
       'That should help them see whether moving the trolleys helped the driver or just moved the queue.\n'
       'As you clear the dishes today, follow them from washing to drying to the cupboard. If the rack has no space for '
       'clean dishes, where would faster washing create a pile?\n'
       '##! What to take away\n'
       'Complete sets gave the workshop a common unit.\n'
       'Waiting time is separate from processing time.\n'
       'More sawing can just extend the queue.\n'
       'The bottleneck can move.\n'
       'Finished chairs fill the van.',
 'fa': 'وانت جلوی کارگاه مبل‌سازی در تبریز منتظر است. صدای اره قطع شده و گروه برش ابزارهایش را جمع کرده است. شاگرد '
       'کارگاه می‌پرسد بار را از کجا بردارد. بابک به ردیف پایه‌های چوبی کنار اتاق رنگ نگاه می‌کند. با این '
       'همه قطعه، وانت هنوز جا دارد.\n'
       'در این کارگاه فرضی، برنامه‌ی شیفت بعد با بابک است. گروه برش پیشنهاد کرده زودتر شروع کند. بابک مدادی از پشت '
       'گوشش برمی‌دارد و روی تکه‌ای مقوا طرح یک صندلی می‌کشد. می‌خواهد ببیند صندلی در کدام قسمت '
       'کارگاه معطل می‌شود.\n'
       '## پایه را با صندلی جمع نکنیم\n'
       'گروه برش از تعداد پایه و پشتی حرف می‌زند. رنگ‌کار از دقیقه و مسئول مونتاژ از صندلی آماده. بابک به '
       'صندلی روی مقوا اشاره می‌کند. اگر همه‌ی قطعه‌های لازم برای ساخت آن را کنار هم بگذاریم، یک دست قطعه '
       'داریم. حالا از هر بخش می‌پرسد در یک شیفت معمولی چند دست را می‌تواند از در بیرون بدهد.\n'
       'برای اتاق رنگ باید زمان آماده‌کردن وسایل و توقف‌های معمول را از وقت شیفت کم کرد. وقتی بیش از یک قطعه '
       'با هم رنگ می‌شوند، زمان یک نوبت را هم باید بین دست‌هایی که در همان نوبت جا می‌گیرند پخش کنیم.\n'
       'در برنامه‌ی فرضی بابک ۴۲۰ دقیقه‌ی قابل‌استفاده می‌ماند. هر دست به‌طور میانگین ۷ دقیقه '
       'از وقت اتاق را می‌گیرد. تقسیم ۴۲۰ بر ۷ یعنی اتاق می‌تواند در هر شیفت ۶۰ دست را بپذیرد.\n'
       '[[fig]]\n'
       '## صدای اره و سکوت وانت\n'
       'اگر در این شیفت فرضی برش هر ۹۰ دست را آماده کند و رنگ‌کاری ۶۰ دست تحویل بگیرد، ۳۰ دست به صف قبلی اضافه '
       'می‌شود. در انتهای خط هم گروه مونتاژ می‌تواند بیشتر کار کند اما قطعه‌ی رنگ‌شده کم دارد.\n'
       'به مرحله‌ای که آهنگ بیرون آمدن صندلی کامل را محدود می‌کند «گلوگاه» می‌گوییم. اینجا خط از قبل راه '
       'افتاده است، قفسه‌ی خشک‌شدن رنگ جا دارد و جنس دیگری وارد خط نمی‌شود. اگر از کارگاهی خالی شروع '
       'کنیم، تا اولین صندلی از همه‌ی مرحله‌ها بگذرد باید صبر کنیم.\n'
       '## در یک کارخانه‌ی دیگر صف کجا بود؟\n'
       'عماد الزعبی و گروهش در پژوهشی در سال ۲۰۱۹ تولید محصولات چوبی را با رایانه شبیه‌سازی کردند. در جدول مربوط به '
       'کمد و دیوارپوش، انتظار برای مونتاژ ۵۹٫۶ ساعت و انتظار برای رنگ‌کاری ۶٫۷ ساعت بود. این ساعت‌ها برای '
       'ایستادن قطعه در صف است. خود کار ممکن است خیلی زودتر تمام شود.\n'
       'پس در آن مدل، قطعه بیش از همه پشت در مونتاژ می‌ماند. بابک به همین دلیل پشت مقوا جای خالی می‌گذارد تا '
       'فردا زمان رسیدن قطعه و زمان شروع کار را جداگانه بنویسد.\n'
       '## با صف فردا چه کنیم؟\n'
       'در آزمایش فرضی بعدی، با آماده کردن چرخ‌دستی‌ها از قبل، سهم اتاق رنگ برای هر دست به ۵ دقیقه '
       'می‌رسد. ظرفیت تازه ۸۴ دست است، ولی مونتاژ هنوز ۷۰ دست جا دارد. حالا اگر رنگ‌کاری تا آخرین حد کار کند، '
       'صف تازه‌ای جلوی مونتاژ شکل می‌گیرد.\n'
       'بابک شروع زودتر برش را از برنامه برمی‌دارد. قرار می‌شود گروه، زمان خروج صندلی‌های آماده را ثبت '
       'کند تا معلوم شود جابه‌جایی چرخ‌دستی کمکی به راننده کرده یا فقط جای صف را عوض کرده است.\n'
       'امروز موقع جمع کردن ظرف‌ها، مسیر شستن تا خشک‌کردن و چیدن را دنبال کنید. اگر ظرف شسته روی آبچکان جا '
       'نگیرد، تندتر شستن کجا را شلوغ می‌کند؟\n'
       '##! چه برداشتی کنیم\n'
       'دست کامل قطعه واحد مشترک کارگاه شد.\n'
       'انتظار با زمان کار فرق دارد.\n'
       'کار بیشتر اره گاهی فقط صف می‌سازد.\n'
       'گلوگاه می‌تواند جابه‌جا شود.\n'
       'صندلی آماده است که وانت را پر می‌کند.',
 'quiz': [{'q': ['Why did Babak sketch a chair?', 'چرا بابک شکل صندلی کشید؟'],
           'options': [['To mark the parts needing fresh paint', 'برای مشخص کردن قطعه‌های نیازمند رنگ تازه'],
                       ['To count complete sets across the line', 'برای شمارش دست‌های کامل در سراسر خط'],
                       ['To plan the order of loading the van', 'برای تعیین ترتیب بارگیری صندلی‌ها در وانت']],
           'answer': 1,
           'note': ['Each team could express capacity in parts for complete chairs.',
                    'همه می‌توانستند ظرفیت را به تعداد دست قطعه‌ی لازم برای صندلی کامل بگویند.']},
          {'q': ['What identifies a bottleneck on a running line?', 'گلوگاه خط در حال کار را از چه می‌شناسیم؟'],
           'options': [['It has the most expensive equipment.', 'گران‌ترین دستگاه‌ها را در اختیار دارد.'],
                       ['It has the largest team on the shift.', 'پرجمعیت‌ترین گروه شیفت را در اختیار دارد.'],
                       ['It limits the rate of finished output.', 'سرعت خروج محصول کامل را محدود می‌کند.']],
           'answer': 2,
           'note': ['The constraint is about how fast the line can deliver.',
                    'ملاک، اثری است که آن مرحله بر آهنگ تحویل خط می‌گذارد.']},
          {'q': ['Hypothetical shift. Painting gets 350 minutes at 7 minutes per set. What fits?',
                 'در شیفت فرضی با ۳۵۰ دقیقه و هر دست ۷ دقیقه، اتاق چند دست می‌پذیرد؟'],
           'options': [['50 sets', '۵۰ دست'], ['60 sets', '۶۰ دست'], ['70 sets', '۷۰ دست']],
           'answer': 0,
           'note': ['In the hypothetical shift, 350 divided by 7 gives 50 sets.',
                    'در شیفت فرضی، ۳۵۰ تقسیم بر ۷ می‌شود ۵۰ دست.']},
          {'q': ['What did 59.6 hours measure in the wood study?', 'عدد ۵۹٫۶ ساعت در پژوهش صنایع چوب چه بود؟'],
           'options': [['Time spent joining parts together', 'مدت انجام کار اتصال قطعه‌ها به هم'],
                       ['Time in line before assembly began', 'مدت انتظار قطعه‌ها پیش از شروع مونتاژ'],
                       ['Time from cutting to final dispatch', 'مدت کل کار از برش تا ارسال محصول']],
           'answer': 1,
           'note': ['Table 8 reports simulated waiting times by process.',
                    'جدول ۸ زمان انتظار شبیه‌سازی‌شده برای هر مرحله را نشان می‌دهد.']},
          {'q': ['A bakery speeds up its oven. Bread now piles up by the bagger. What should it check?',
                 'تنور نانوایی سریع‌تر شده و نان کنار دستگاه بسته‌بندی جمع شده است. چه چیزی را بسنجند؟'],
           'options': [['Flour delivered to storage per day', 'آرد تحویلی به انبار در هر روز'],
                       ['Loaves fitting on each oven tray', 'تعداد نان جاگرفته در هر سینی'],
                       ['Loaves arriving and loaves packed per hour',
                        'تعداد نان ورودی و بسته‌بندی‌شده در ساعت']],
           'answer': 2,
           'note': ['If bread keeps arriving faster than it can be packed, the queue grows.',
                    'اگر نان پیوسته سریع‌تر از توان بسته‌بندی برسد، صف بلندتر می‌شود.']}],
 'related': {'title': ['From the paint room to the order book', 'از اتاق رنگ تا دفتر سفارش'],
             'text': ['Compare the output you need with what the workshop and suppliers can deliver.',
                      'مقدار لازم را با توان کارگاه و تأمین‌کننده‌ها بسنجید.'],
             'links': [['lesson63.html',
                        'How many units cover the rent and payroll?',
                        'کارگاه با فروش چند چراغ سربه‌سر می‌شود؟'],
                       ['lesson69.html',
                        'How dependent are you on one supplier?',
                        'چقدر به یک تأمین‌کننده وابسته‌ایم؟']]},
 'photo': 168,
 'step': 68}
