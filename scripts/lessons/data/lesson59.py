LESSON = {'number': 59,
 'slug': 'lesson59',
 'minutes': 5,
 'badge': ['AI and technology', 'هوش مصنوعی و فناوری'],
 'title': ['What does an accepted AI translation cost?',
           'هزینه‌ی واقعی یک ترجمه‌ی قابل‌استفاده چقدر است؟'],
 'subtitle': ['A catalogue editor changes a single zero. How much work went into that keystroke?',
              'ویراستار کاتالوگ فقط یک صفر را پاک کرده است. پشت همین یک حرکت انگشت چقدر کار پنهان مانده؟'],
 'fig': {'type': 'table',
         'title': ['Mina’s desk · hypothetical catalogue checks', 'روی میز مینا، نمونه‌های فرضی بررسی کاتالوگ'],
         'cols': [['Persian sheet', 'برگه‌ی فارسی'],
                  ['What the English says', 'معنی متن انگلیسی'],
                  ['Where the card goes', 'سرنوشت کارت']],
         'rows': [[['Wool pile', 'پرز پشمی'],
                   ['Entirely wool', 'تماماً پشم'],
                   ['Check the other materials', 'بررسی بقیه‌ی اجزا']],
                  [['Handwoven', 'دست‌باف'],
                   ['Handwoven', 'دست‌باف'],
                   ['Weaving method confirmed', 'تأیید روش بافت']],
                  [['150 cm long', 'طول ۱۵۰ سانتی‌متر'],
                   ['1,500 cm long', 'طول ۱۵۰۰ سانتی‌متر'],
                   ['Verify before correction', 'تطبیق پیش از اصلاح']],
                  [['Width left blank', 'عرض نامشخص'],
                   ['One metre wide', 'عرض یک متر'],
                   ['Ask for a measurement', 'درخواست اندازه‌گیری']]]},
 'sources': [['https://aclanthology.org/2014.amta-wptp.5/',
              'Gaspari et al. · Timing machine translation post-editing (2014)'],
             ['https://aclanthology.org/2014.amta-wptp.5.pdf#page=5', 'Gaspari et al. · Table 2 and section 5.1'],
             ['https://aclanthology.org/2021.emnlp-main.801/',
              'Zouhar et al. · Neural translation quality and editing time (2021)']],
 'source_note': ['Gaspari’s team tested statistical machine translation. A 2021 study of neural translation also '
                 'distinguishes edit counts from editing time. Neither study sets a rate for Persian carpet catalogues.',
                 'گروه گاسپاری ترجمه‌ی ماشینی آماری را آزمود. پژوهش ۲۰۲۱ درباره‌ی ترجمه‌ی عصبی هم بین '
                 'تعداد تغییرها و زمان ویرایش تفاوت می‌گذارد. هیچ‌یک نرخ ترجمه‌ی کاتالوگ فرش فارسی را '
                 'تعیین نمی‌کنند.'],
 'concepts': [['Editing time', 'Acceptance criteria', 'Cost per approved description'],
              ['زمان ویرایش', 'شرط تأیید متن', 'هزینه‌ی هر معرفی آماده']],
 'objectives': [['Distinguish a quick correction from the work behind it.',
                 'Set a release rule for a product description.',
                 'Compute the full cost per approved text.'],
                ['کار پشت یک اصلاح کوتاه را شناسایی کنید.',
                 'برای تحویل معرفی محصول شرط بگذارید.',
                 'هزینه‌ی کامل هر متن تأییدشده را حساب کنید.']],
 'en': 'When Federico Gaspari and his colleagues published their findings in the proceedings of a 2014 machine '
       'translation conference in Vancouver, they had two ways of answering a question. Which job took less time, '
       'translating from scratch or correcting a machine translation?\n'
       'The team had decided to ask people what they thought and also record how long the work took. Twenty experienced '
       'media professionals took part. If you were paying for the translation, which answer would you wait for?\n'
       '## An extra zero on a carpet from Kashan\n'
       'To see why Gaspari reached for a clock, meet Mina, the editor of a carpet workshop’s catalogue in Kashan, in '
       'this hypothetical story. The Persian description gives the length of a small rug as 150 centimetres. The English '
       'version says 1,500. How long does it take to delete a zero?\n'
       'First Mina has to establish which number is right. She opens a photograph of the rug, matches the number on the '
       'back to the measurement sheet and calls the weaver. After all that, she presses the delete key just once. If we '
       'estimated the cost of her work by counting the characters she changed, where would the phone call show up?\n'
       '## The moment a translation is ready to leave the workshop\n'
       'Before the other translations arrive, Mina and her colleague agree on a rule. For each rug, they must be able to '
       'find the same material, dimensions and weaving method in the English copy as on the Persian sheet. If anything '
       'is unclear, the card stays on the desk until they resolve it.\n'
       '[[fig]]\n'
       'Now Mina can count the descriptions she sends to the printer. A card might travel back and forth between her and '
       'the translator three times. The printer still needs just one description of that rug.\n'
       '## The missing line on the bill\n'
       'All amounts in this example are hypothetical. Using the tool to translate 80 descriptions cost 180,000 tomans. '
       'At the catalogue deadline, only 60 descriptions are ready. Spread the cost of the tool across those descriptions '
       'and each one accounts for 3,000 tomans.\n'
       'Mina is about to write down that figure when she remembers the timesheet. Checking and correcting all the texts, '
       'including those still on the desk, cost 60,000 tomans. The workshop spent a total of 240,000 tomans to get those '
       '60 descriptions ready. Each printable description cost 4,000 tomans.\n'
       'Here’s the curious part. Divide the full cost by 80 by mistake and you get the original 3,000 tomans again. This '
       'time we included the cost of review but counted 20 unfinished descriptions as delivered work.\n'
       '## What did Gaspari’s clock say?\n'
       'In Gaspari’s experiment, editing machine output was faster from Dutch into English. It saved a little time from '
       'English into German too, even though participants working in that direction thought translating from scratch was '
       'faster. Editing machine output had no time advantage in the other two directions.\n'
       'For the next order, Mina leaves space for two notes beside the name of each rug. How many minutes went into '
       'checking it? Did the card reach the printer? Today, translate one sentence with a machine. Keep the clock '
       'running until you would be willing to put your name on the translation and hand it in.\n'
       '##! What to take away\n'
       'Deleting a zero can take a phone call.\n'
       'A delivery standard is agreed in advance.\n'
       'Each approved description counts once.\n'
       'Checking unfinished work costs money too.\n'
       'Two wrong calculations can give the same answer.',
 'fa': 'وقتی فدریکو گاسپاری و همکارانش نتیجه‌ی کارشان را در سال ۲۰۱۴ در مجموعه‌مقالات همایش ترجمه‌ی '
       'ماشینی در ونکوور منتشر کردند، برای یک پرسش دو جور جواب داشتند. به نظر مترجم‌ها کدام کار زودتر تمام '
       'می‌شد؟ ترجمه از اول یا اصلاح ترجمه‌ی ماشین؟\n'
       'گروه تصمیم گرفته بود هم نظر آدم‌ها را بپرسد و هم زمان واقعی کار را ثبت کند. در این آزمایش ۲۰ نفر از اهالی '
       'باتجربه‌ی رسانه شرکت کردند. شما اگر مسئول پرداخت هزینه‌ی ترجمه بودید، منتظر کدام جواب می‌ماندید؟\n'
       '## رد یک صفر اضافه روی فرش کاشان\n'
       'برای اینکه ببینیم گاسپاری چرا سراغ ساعت رفت، به ماجرای فرضی مینا، ویراستار کاتالوگ یک کارگاه فرش در کاشان، سر '
       'بزنیم. طول یک قالیچه در متن فارسی ۱۵۰ سانتی‌متر است. در ترجمه‌ی انگلیسی عدد ۱۵۰۰ آمده. برداشتن یک صفر '
       'چقدر طول می‌کشد؟\n'
       'مینا اول باید مطمئن شود کدام عدد درست است. عکس قالیچه را باز می‌کند، شماره‌ی پشت آن را با برگه‌ی '
       'اندازه‌گیری تطبیق می‌دهد و به بافنده زنگ می‌زند. بعد از همه‌ی این کارها فقط یک بار کلید پاک '
       'کردن را می‌زند. اگر دستمزد این کار را از روی تعداد حروف عوض‌شده حدس بزنیم، آن تلفن کجای حساب '
       'می‌آید؟\n'
       '## لحظه‌ای که ترجمه قابل تحویل می‌شود\n'
       'قبل از رسیدن بقیه‌ی ترجمه‌ها، مینا با همکارش قراری می‌گذارد. برای هر قالیچه باید بتوانند از روی '
       'متن انگلیسی همان جنس، همان اندازه و همان روش بافت را پیدا کنند که در برگه‌ی فارسی هست. اگر چیزی معلوم نیست، '
       'کارت فرش تا روشن شدن موضوع روی میز می‌ماند.\n'
       '[[fig]]\n'
       'حالا مینا می‌تواند تعداد متن‌هایی را که به چاپخانه می‌فرستد بشمارد. یک کارت شاید سه بار بین او و '
       'مترجم رفت‌وبرگشت داشته باشد. چاپخانه هنوز از آن قالیچه فقط یک معرفی لازم دارد.\n'
       '## صورت‌حسابی که یک سطر کم داشت\n'
       'در این مثال همه‌ی مبلغ‌ها فرضی‌اند. ابزار برای ترجمه‌ی ۸۰ معرفی، ۱۸۰ هزار تومان هزینه داشته '
       'است. موقع بستن کاتالوگ، فقط ۶۰ معرفی آماده است. اگر خرج ابزار را میان آن‌ها پخش کنیم، سهم هر معرفی ۳ هزار '
       'تومان می‌شود.\n'
       'مینا داشت همین عدد را می‌نوشت که یاد برگه‌ی ساعت‌های کار افتاد. هزینه‌ی بررسی و اصلاح '
       'همه‌ی متن‌ها، حتی آن‌هایی که هنوز روی میز مانده‌اند، ۶۰ هزار تومان است. پس برای رسیدن به '
       'همین ۶۰ معرفی در مجموع ۲۴۰ هزار تومان خرج شده است. هر معرفی قابل چاپ ۴ هزار تومان تمام شده.\n'
       'جالب اینجاست که اگر کل خرج را به اشتباه بر ۸۰ تقسیم کنیم، دوباره همان ۳ هزار تومان اول را می‌بینیم. این بار '
       'هزینه‌ی بازبینی را آورده‌ایم ولی ۲۰ معرفی ناتمام را هم جزو کارهای تحویلی شمرده‌ایم.\n'
       '## ساعت گاسپاری چه می‌گفت؟\n'
       'در آزمایش گاسپاری اصلاح ترجمه‌ی ماشین از هلندی به انگلیسی سریع‌تر بود. از انگلیسی به آلمانی هم کمی وقت '
       'ذخیره کرد، با اینکه شرکت‌کنندگان در این مسیر خیال می‌کردند ترجمه از اول سریع‌تر است. در دو جهت '
       'دیگر، اصلاح متن ماشین برتری زمانی نداشت.\n'
       'مینا برای سفارش بعدی کنار نام هر قالیچه جای دو یادداشت می‌گذارد. چند دقیقه صرف بررسی شد؟ کارت به چاپخانه '
       'رسید؟ امروز یک جمله را با کمک ماشین ترجمه کنید. زمان را تا وقتی بگیرید که حاضرید ترجمه را با نام خودتان تحویل '
       'بدهید.\n'
       '##! چه برداشتی کنیم\n'
       'پاک کردن یک صفر شاید یک تماس تلفنی لازم داشته باشد.\n'
       'معیار تحویل از قبل معلوم می‌شود.\n'
       'هر معرفی تأییدشده یک بار شمرده می‌شود.\n'
       'بررسی متن ناتمام هم خرج دارد.\n'
       'دو حساب اشتباه می‌توانند یک جواب بدهند.',
 'quiz': [{'q': ['Why did Mina call the weaver before deleting a zero?',
                 'چرا مینا پیش از پاک کردن صفر به بافنده زنگ زد؟'],
           'options': [['To agree on a price for the rug', 'برای توافق بر سر قیمت قالیچه'],
                       ['To confirm which length was correct', 'برای اطمینان از طول درست قالیچه'],
                       ['To decide which language to print', 'برای انتخاب زبان چاپ کاتالوگ']],
           'answer': 1,
           'note': ['The two texts disagreed. Editing the English first would have assumed the Persian measurement was '
                    'right.',
                    'دو متن با هم فرق داشتند. اصلاح فوری متن انگلیسی یعنی بدون بررسی، اندازه‌ی فارسی را درست فرض '
                    'کنیم.']},
          {'q': ['Which unit did Mina use to measure delivery?', 'مینا برای شمارش کار تحویلی چه واحدی داشت؟'],
           'options': [['Each first draft returned by the tool', 'هر پیش‌نویس اولیه‌ی برگشتی از ابزار'],
                       ['Each card sent back for another edit', 'هر کارت برگشتی برای ویرایش دوباره'],
                       ['Each approved description sent to print', 'هر معرفی تأییدشده‌ی ارسالی به چاپخانه']],
           'answer': 2,
           'note': ['Only the finished description goes into the catalogue, however many times it was edited.',
                    'معرفی نهایی وارد کاتالوگ می‌شود، حتی اگر چند بار ویرایش شده باشد.']},
          {'q': ['Suppose only 48 descriptions were approved for the same total cost of 240,000 tomans. What would one '
                 'cost?',
                 'فرض کنید با همان هزینه‌ی کل ۲۴۰ هزار تومان، فقط ۴۸ معرفی تأیید شود. سهم هر کدام چقدر است؟'],
           'options': [['5,000 tomans', '۵ هزار تومان'],
                       ['4,000 tomans', '۴ هزار تومان'],
                       ['3,000 tomans', '۳ هزار تومان']],
           'answer': 0,
           'note': ['Divide 240,000 by the 48 approved descriptions. Each carries 5,000 tomans of cost.',
                    '۲۴۰ هزار تومان را بر ۴۸ معرفی آماده تقسیم می‌کنیم. سهم هر کدام ۵ هزار تومان است.']},
          {'q': ['Someone divides 240,000 by 80 and reports 3,000 tomans per approved text. What went wrong?',
                 'کسی ۲۴۰ هزار را بر ۸۰ تقسیم کرده و هر متن تأییدشده را ۳ هزار تومان حساب می‌کند. کجا اشتباه کرده؟'],
           'options': [['The review cost was charged twice.', 'هزینه‌ی بازبینی را دو بار حساب کرده است.'],
                       ['The cost of the tool was left out.', 'خرج ابزار را از صورت‌حساب انداخته است.'],
                       ['Unfinished descriptions counted as delivered.',
                        'متن‌های ناتمام را هم تحویل‌شده شمرده است.']],
           'answer': 2,
           'note': ['The total includes both costs. Only 60 descriptions met the delivery rule.',
                    'کل هزینه هر دو بخش را دارد. فقط ۶۰ معرفی شرط تحویل را داشتند.']},
          {'q': ['A museum compares two translation tools for exhibit labels. Which test would make the comparison '
                 'fairest?',
                 'موزه‌ای دو ابزار ترجمه‌ی برچسب آثار را می‌سنجد. کدام آزمایش مقایسه را منصفانه‌تر '
                 'می‌کند؟'],
           'options': [['Use different labels and compare initial fees.',
                        'برچسب‌های متفاوت و مقایسه‌ی هزینه‌ی اولیه'],
                       ['Use the same labels and one approval rule.', 'برچسب‌های یکسان و یک معیار مشترک تأیید'],
                       ['Use the same deadline and count edits alone.',
                        'مهلت یکسان و شمارش تعداد تغییرها به‌تنهایی']],
           'answer': 1,
           'note': ['Using the same material and standard lets the museum compare costs for equally usable work.',
                    'با متن و شرط تحویل یکسان، موزه می‌تواند هزینه‌ی خروجی‌هایی با کاربرد یکسان را '
                    'بسنجد.']}],
 'related': {'title': ['Before the catalogue goes to print', 'پیش از چاپ کاتالوگ'],
             'text': ['Write a clear translation brief and decide when the trial can expand.',
                      'درخواست ترجمه را روشن بنویسید و برای گسترش آزمایش تصمیم بگیرید.'],
             'links': [['lesson54.html',
                        'What makes a useful prompt in Persian?',
                        'برای مدل زبانی چطور دستور فارسی بنویسیم؟'],
                       ['lesson60.html',
                        'When should an AI pilot go live?',
                        'چه وقت یک آزمایش هوش مصنوعی آماده‌ی اجراست؟']]},
 'photo': 159,
 'step': 59}
