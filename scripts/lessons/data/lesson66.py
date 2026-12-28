LESSON = {'number': 66,
 'slug': 'lesson66',
 'minutes': 5,
 'badge': ['Entrepreneurship and business', 'کارآفرینی و کسب‌وکار'],
 'title': ['When should the warehouse reorder?', 'انبار چه وقت به سفارش تازه نیاز دارد؟'],
 'subtitle': ['A shelf can look full on the very day a fresh order is due.',
              'همان روزی که باید سفارش بدهیم، ممکن است قفسه هنوز پُر به نظر برسد.'],
 'fig': {'type': 'table',
         'title': ['Darya’s hypothetical checklist before placing an order', 'فهرست بررسی فرضی دریا پیش از سفارش'],
         'cols': [['Check', 'موضوع بررسی'],
                  ['What Darya finds', 'نتیجه‌ی بررسی'],
                  ['What it means', 'معنی برای انبار']],
         'rows': [[['Stock on the shelf', 'موجودی قفسه'],
                   ['80 less 8 on hold', '۸۰ منهای ۸ در انتظار بررسی'],
                   ['72 ready to issue', '۷۲ آماده‌ی تحویل']],
                  [['Incoming stock', 'بار در راه'],
                   ['No open order', 'سفارش باز ندارد'],
                   ['No delivery expected', 'بار تازه‌ای نمی‌رسد']],
                  [['Demand while waiting', 'نیاز تا رسیدن بار'],
                   ['6 daily for 10 days', 'روزی ۶ برای ۱۰ روز'],
                   ['60 packs needed', '۶۰ بسته لازم است']],
                  [['Reorder point', 'نقطه‌ی سفارش'],
                   ['60 plus 12 in reserve', '۶۰ به اضافه‌ی ۱۲ ذخیره'],
                   ['Order at 72 packs', 'ثبت سفارش در ۷۲ بسته']]]},
 'sources': [['https://pure.uvt.nl/ws/files/530651/135.pdf#page=5',
              'Strijbosch et al. · Spare parts at a Dutch plant, table 1'],
             ['https://research.tilburguniversity.edu/en/publications/improved-spare-parts-inventory-management-a-case-study/',
              'Tilburg University · Research record, 1998']],
 'source_note': ['The Dutch figures concern a particular part at one plant. The hypothetical warehouse assumes steady '
                 'daily demand, continuous checks and no open orders at the start.',
                 'ارقام هلند برای قطعه‌ی مشخصی در یک کارخانه است. انبار فرضی در آغاز سفارش باز ندارد و مصرف ثابت و '
                 'بررسی پیوسته را در نظر می‌گیرد.'],
 'concepts': [['Lead time', 'Safety stock', 'Reorder point'],
              ['زمان تأمین', 'ذخیره‌ی احتیاطی', 'نقطه‌ی سفارش']],
 'objectives': [['Count only packs that can be issued.',
                 'Include the inspection period in lead time.',
                 'Distinguish when to order from how much to order.'],
                ['بسته‌های قابل تحویل را بشمارید.',
                 'مهلت بازرسی را در زمان تأمین بیاورید.',
                 'زمان سفارش را از مقدار آن جدا کنید.']],
 'en': 'Someone has pulled a carton to the edge of the shelf to make room in the warehouse. From the aisle, Darya can’t '
       'see a gap. Behind the carton, yellow tape runs across several boxes of washers.\n'
       'Picture this hypothetical spare parts warehouse in Bandar Abbas. The order clerk is waiting for Darya’s answer. '
       'Should they start replenishing the washers now or wait until the shelf looks emptier?\n'
       '## Behind the yellow tape\n'
       'The washers look alike. But on the taped packs, the size of the central hole disagrees with the delivery slip. '
       'Darya can’t release them to a mechanic until someone checks them.\n'
       'Her hypothetical count turns up 80 packs on the shelf. With 8 behind the yellow tape, only 72 are available for '
       'fresh requests. So far, no packs are on their way and nobody is waiting for an earlier request.\n'
       '## How long must the stock last?\n'
       'Darya pulls out the last delivery record. There’s the truck’s arrival time, a warehouse stamp and, further down, '
       'the signature of the person who checked the dimensions. If a mechanic is waiting at the door, at what point can '
       'the warehouse hand over the washers?\n'
       'In the hypothetical schedule, 10 days pass between placing the order and getting clearance to issue the packs. '
       'That interval is the lead time. At 6 packs a day, 60 packs will leave the shelf before the new shipment is '
       'ready.\n'
       '## A shelf that still looks full\n'
       'The warehouse wants room for surprises. Let’s set a hypothetical safety stock of 12 packs. Add that to the 60 '
       'packs needed while waiting and we have the reorder point. When available stock falls to 72 packs, it’s time to '
       'order.\n'
       '[[fig]]\n'
       'Darya places the order now. Where in the table did she find the size of the next shipment? Nowhere. The reorder '
       'point told her when to act. To settle the quantity, she still needs the workshops’ schedules, available storage '
       'space and her supplier’s pack sizes.\n'
       '## A washer that isn’t needed every day\n'
       'In a 1998 Tilburg University working paper, Strijbosch’s team studied spare parts at a Dutch confectionery '
       'plant. The paper’s first table gives a lead time of 42 days for one part. Yet the average interval between '
       'occasions when that same part was used was 204 days.\n'
       'Those intervals tell very different stories. If we need the part today, a long average gap between uses won’t '
       'help with today’s repair. For a part in occasional demand, Darya needs to know how many packs people request at '
       'a time and which job would stop without them.\n'
       '## Another date beside the signature\n'
       'The boxes are still there next morning. Darya puts the open order number and expected release date beside the '
       'shelf record. The next shift won’t place a duplicate order based on the same count.\n'
       'Today, look at the last pack of paper or ball of yarn at home. If you arranged a replacement right now, when '
       'would it arrive? Write down how much you’d use before then and how much you’d set aside for a delay.\n'
       '##! What to take away\n'
       'Packs awaiting inspection can’t go out yet.\n'
       'Lead time runs until the part is ready.\n'
       'Safety stock buys time.\n'
       'Order timing and quantity are separate decisions.\n'
       'Recording incoming stock helps prevent duplicate orders.',
 'fa': 'کارتن را تا لب قفسه جلو کشیده‌اند تا در انبار جا باز شود. دریا از راهرو که نگاه می‌کند، جای خالی '
       'نمی‌بیند. پشت کارتن، روی چند جعبه‌ی واشر، نوار زرد کشیده‌اند.\n'
       'صحنه را در یک انبار فرضی قطعات یدکی در بندرعباس تصور کنید. مسئول ثبت سفارش منتظر جواب دریاست. آیا باید همین حالا '
       'برای تأمین دوباره‌ی واشرها اقدام کند یا می‌شود تا خلوت شدن قفسه صبر کرد؟\n'
       '## پشت نوار زرد چه خبر است؟\n'
       'واشرها شبیه هم‌اند. اما روی بسته‌های نوارخورده، اندازه‌ی سوراخ وسط با چیزی که روی برگه‌ی '
       'تحویل نوشته‌اند جور درنمی‌آید. تا پایان بررسی، دریا حق ندارد آن‌ها را برای تعمیرکار بفرستد.\n'
       'دریا در این شمارش فرضی ۸۰ بسته در قفسه پیدا می‌کند. از این میان ۸ بسته پشت نوار زرد می‌ماند. برای پاسخ '
       'دادن به درخواست‌های تازه فقط ۷۲ بسته داریم. فعلاً بسته‌ای هم در راه نیست و کسی از قبل منتظر تحویل '
       'نمانده است.\n'
       '## تا کدام لحظه باید دوام بیاوریم؟\n'
       'دریا سراغ آخرین برگه‌ی ورود بار می‌رود. ساعت ورود کامیون را نوشته‌اند. کنار آن مهر تحویل به انبار '
       'خورده و پایین‌تر، امضای کسی است که اندازه‌ها را بررسی کرده. اگر تعمیرکار دم در منتظر باشد، کدام لحظه '
       'می‌شود واشر را به او داد؟\n'
       'در برنامه‌ی فرضی، از ثبت سفارش تا اجازه‌ی تحویل به تعمیرکار ۱۰ روز طول می‌کشد. این را زمان تأمین '
       'می‌نامیم. روزی ۶ بسته لازم است. پیش از آماده شدن بار تازه، ۶۰ بسته از قفسه بیرون می‌رود.\n'
       '## قفسه‌ای که هنوز پُر به نظر می‌رسد\n'
       'انبار می‌خواهد کمی جا برای غافلگیری بگذارد. ذخیره‌ی احتیاطی فرضی را ۱۲ بسته در نظر می‌گیریم. با '
       'افزودن آن به ۶۰ بسته‌ی موردنیاز، به نقطه‌ی سفارش می‌رسیم. یعنی وقتی موجودی در دسترس به ۷۲ بسته '
       'رسید، موقع ثبت سفارش است.\n'
       '[[fig]]\n'
       'دریا حالا سفارش را ثبت می‌کند. مقدار بار بعدی را از کجای جدول خواند؟ هیچ جا. نقطه‌ی سفارش به او گفته '
       'چه وقت اقدام کند. برای اندازه‌ی سفارش هنوز باید برنامه‌ی تعمیرگاه‌ها، جای انبار و اندازه‌ی '
       'بسته‌بندی تأمین‌کننده را بداند.\n'
       '## واشری که هر روز لازم نیست\n'
       'در مقاله‌ی پژوهشی سال ۱۹۹۸ دانشگاه تیلبورخ، گروه استرایبوس قطعات یدکی یک کارخانه‌ی شیرینی‌سازی در '
       'هلند را بررسی کرد. در جدول نخست مقاله، زمان تأمین یکی از قطعه‌ها ۴۲ روز بود. اما فاصله‌ی میان '
       'نوبت‌های مصرف همان قطعه به‌طور میانگین ۲۰۴ روز بود.\n'
       'این فاصله‌ها فرق بزرگی دارند. اگر امروز آن قطعه را لازم داشته باشیم، میانگین بلند بین مصرف‌ها کمکی به '
       'تعمیر امروز نمی‌کند. برای قطعه‌ای که هر از گاهی لازم می‌شود، دریا باید ببیند هر بار چند بسته '
       'می‌خواهند و اگر قطعه نباشد کدام کار می‌خوابد.\n'
       '## کنار امضا، یک تاریخ دیگر\n'
       'صبح بعد، جعبه‌ها هنوز همان‌جا هستند. دریا این بار شماره‌ی سفارش باز و تاریخ آماده شدنش را کنار '
       'برگه‌ی قفسه می‌گذارد تا همکار شیفت بعدی از روی همان تعداد، دوباره سفارش ندهد.\n'
       'امروز در خانه به آخرین بسته‌ی کاغذ یا آخرین کلاف نخ نگاه کنید. اگر همین حالا برای جایگزینی‌اش اقدام '
       'کنید، چه روزی به دستتان می‌رسد؟ روی کاغذ بنویسید تا آن روز چه مقدار مصرف دارید و چه مقدار برای تأخیر کنار '
       'می‌گذارید.\n'
       '##! چه برداشتی کنیم\n'
       'بسته‌ی در انتظار بررسی فعلاً قابل تحویل نیست.\n'
       'زمان تأمین تا آماده شدن قطعه ادامه دارد.\n'
       'ذخیره‌ی احتیاطی فرصت می‌دهد.\n'
       'زمان سفارش و مقدارش جداگانه تعیین می‌شوند.\n'
       'ثبت بار در راه جلوی سفارش تکراری را می‌گیرد.',
 'quiz': [{'q': ['Why did Darya leave some packs out of her count?', 'دریا چرا بعضی بسته‌ها را در شمارش نیاورد؟'],
           'options': [['A workshop had already reserved them', 'تعمیرگاهی آن‌ها را رزرو کرده بود'],
                       ['They were still on the delivery truck', 'هنوز در کامیون تحویل بار بودند'],
                       ['Their dimensions needed checking', 'اندازه‌ی واشرها باید بررسی می‌شد']],
           'answer': 2,
           'note': ['The tape marked packs that were on site but could not yet be issued.',
                    'نوار روی بسته‌هایی بود که در انبار بودند و هنوز اجازه‌ی تحویل نداشتند.']},
          {'q': ['What ends lead time here?', 'در این انبار زمان تأمین کجا تمام می‌شود؟'],
           'options': [['The truck enters the yard', 'کامیون وارد محوطه می‌شود'],
                       ['The packs are cleared for use', 'اجازه‌ی استفاده از بسته‌ها صادر می‌شود'],
                       ['The supplier confirms shipment', 'تأمین‌کننده ارسال را تأیید می‌کند']],
           'answer': 1,
           'note': ['The workshop needs an inspected part it can take away.',
                    'تعمیرگاه قطعه‌ای می‌خواهد که بررسی شده باشد و بتواند با خود ببرد.']},
          {'q': ['Hypothetical case. With 6 packs a day, 12 days to wait and 12 in reserve, when do we reorder?',
                 'مثال فرضی با مصرف روزانه‌ی ۶ بسته، انتظار ۱۲ روزه و ذخیره‌ی ۱۲ بسته. نقطه‌ی سفارش '
                 'کجاست؟'],
           'options': [['At 84 packs', 'در ۸۴ بسته'], ['At 72 packs', 'در ۷۲ بسته'], ['At 60 packs', 'در ۶۰ بسته']],
           'answer': 0,
           'note': ['Hypothetical demand is 6 times 12, or 72 packs. Adding 12 gives 84.',
                    'مصرف فرضی ۶ ضرب در ۱۲ یعنی ۷۲ بسته است. با ۱۲ ذخیره به ۸۴ می‌رسیم.']},
          {'q': ['What mistake could the next shift make?', 'اشتباه احتمالی شیفت بعدی چیست؟'],
           'options': [['Checking the washer size before release', 'بررسی اندازه پیش از تحویل واشر'],
                       ['Checking the release date of the shipment', 'بررسی زمان آماده شدن محموله'],
                       ['Ordering again without checking open orders', 'سفارش دوباره بدون دیدن سفارش‌های باز']],
           'answer': 2,
           'note': ['The shelf alone says nothing about a delivery already arranged.',
                    'از روی قفسه نمی‌شود فهمید کدام بار در راه است.']},
          {'q': ['A rare belt can stop a bakery line. What should the baker check alongside average usage?',
                 'نبود تسمه‌ای کم‌مصرف خط نانوایی را می‌خواباند. کنار میانگین مصرف چه چیزی مهم است؟'],
           'options': [['The average weight of each shipment', 'میانگین وزن هر بار تحویلی'],
                       ['Replacement time and impact of a stoppage', 'زمان جایگزینی و پیامد توقف خط'],
                       ['The number of shelves in the store', 'تعداد قفسه‌های موجود در انبار']],
           'answer': 1,
           'note': ['A long gap between uses cannot rule out an urgent need today.',
                    'فاصله‌ی زیاد بین مصرف‌ها احتمال نیاز فوری امروز را از بین نمی‌برد.']}],
 'related': {'title': ['What can delay a delivery?', 'چه چیزی رسیدن بار را عقب می‌اندازد؟'],
             'text': ['Look inside the production line and trace the origin of a critical part.',
                      'به خط تولید سر بزنید و مبدأ یک قطعه‌ی حساس را دنبال کنید.'],
             'links': [['lesson68.html', 'Where is the bottleneck?', 'گلوگاه خط تولید کجاست؟'],
                       ['lesson69.html',
                        'How dependent are you on one supplier?',
                        'چقدر به یک تأمین‌کننده وابسته‌ایم؟']]},
 'photo': 166,
 'step': 66}
