LESSON = {'number': 57,
 'slug': 'lesson57',
 'minutes': 5,
 'badge': ['AI and technology', 'هوش مصنوعی و فناوری'],
 'title': ['What should stay out of an AI request?', 'کدام داده را به ابزار هوش مصنوعی ندهیم؟'],
 'subtitle': ['A receptionist needs help with a sentence. How much of the booking form does the writing tool need to '
              'see?',
              'کارمند پذیرش برای نوشتن یک جمله کمک می‌خواهد. ابزار نویسندگی چقدر از فرم نوبت را باید ببیند؟'],
 'fig': {'type': 'flow',
         'title': ['The journey of Sara’s reminder', 'مسیر یادآوری نوبت سارا'],
         'steps': [['On paper, Sara chooses which details the reader needs.',
                    'سارا روی کاغذ نیازهای خواننده را مشخص می‌کند.'],
                   ['She sends only the wording with empty slots to the tool.',
                    'فقط متن دارای جای خالی را به ابزار می‌دهد.'],
                   ['She checks the slots and any new promises in the reply.',
                    'جای خالی‌ها و قول‌های تازه‌ی متن را بررسی می‌کند.'],
                   ['Staff fill the slots in the clinic’s approved system.',
                    'همکارانش جای خالی‌ها را در سامانه‌ی مجاز درمانگاه پر می‌کنند.']]},
 'sources': [['https://academic.oup.com/jamia/article/25/3/230/4098271',
              'Walonoski et al. · Synthea, published online in 2017'],
             ['https://synthetichealth.github.io/about.html', 'SyntheticMass · Fictional residents of Massachusetts'],
             ['https://it.umd.edu/security-privacy-audit-risk-and-compliance-services-sparcs/topic-week/comments-data-types-and-ai',
              'University of Maryland · Personal information and placeholders in AI prompts'],
             ['https://synthetichealth.github.io/downloads.html', 'Synthea · One million synthetic records per archive']],
 'source_note': ['Synthea is a documented simulation project. Sara, the clinic and all messages are hypothetical. The '
                 'exercise concerns drafting only.',
                 'سینتیا پروژه‌ای واقعی برای شبیه‌سازی است. سارا، درمانگاه و همه‌ی پیام‌ها '
                 'فرضی‌اند. این تمرین فقط به نوشتن پیش‌نویس می‌پردازد.'],
 'concepts': [['Synthetic records', 'Personal information', 'Placeholders'],
              ['پرونده‌ی ساختگی', 'اطلاعات شخصی', 'جای خالی مشخص']],
 'objectives': [['Separate the purpose of the draft from the source record.',
                 'Write a request using placeholders.',
                 'Check a revision for promises nobody made.'],
                ['نیاز متن را از محتوای پرونده جدا کنید.',
                 'با جای خالی مشخص درخواست بنویسید.',
                 'قول‌های بی‌پشتوانه را در بازنویسی پیدا کنید.']],
 'en': 'In Bedford, Massachusetts, Jason Walonoski and his colleagues wanted to give people who build software for '
       'clinics some records to practise with. A developer needed to be able to scroll through years of a patient’s '
       'life.\n'
       'The team made an intriguing choice. What if the patient, too, came from a computer? They created a record for an '
       'imaginary person starting at birth, in place of pulling a file from an archive and erasing the owner’s name.\n'
       '## The imaginary residents of Massachusetts\n'
       'Using public statistics and patterns of visits to health services, the team built a program called Synthea. It '
       'could lay out the events and appointments in the life of each imaginary resident in sequence. In a paper '
       'published online in 2017, the researchers reported that one million synthetic records were available.\n'
       'Imagine testing an appointment search screen. You need to know whether selecting a date brings up the '
       'appointments for that day. What difference does it make to your test whether the person with the appointment '
       'really lives around the corner?\n'
       '## From Bedford to a reception desk in Yazd\n'
       'Come with me to a hypothetical clinic in Yazd, Iran. Sara, a receptionist, wants a public AI tool to help her '
       'make an appointment reminder sound warmer. A colleague shows her the booking form. It has 14 fields.\n'
       'Sara lays a blank sheet over the form and writes a message she hopes even someone riding a bus could read at a '
       'glance on a phone.\n'
       '“Hello, your appointment at [clinic name] is booked for [day] at [time]. If you can’t make it, please let us '
       'know via [contact method].”\n'
       'Four blanks remain. Of the 14 fields, 10 have no place in the message at all. More importantly, even for those '
       'four blanks, we don’t need to copy a thing from the form while we’re drafting the text. Sara can give the tool '
       'the unfinished sentence just as it stands.\n'
       '## One small condition in Sara’s request\n'
       'Under the sentence, Sara writes this hypothetical prompt. “Make this reminder short and friendly. Keep '
       'everything in square brackets exactly as written. If any information is missing, leave it out.”\n'
       '[[fig]]\n'
       'Now suppose the tool adds, “You have until tomorrow to change your appointment.” It sounds polite, but who set '
       'that deadline? Sara crosses it out. Then, on paper, she inserts a long, invented clinic name in the blank to see '
       'whether the message is still easy to read.\n'
       '## What else travels with a screenshot?\n'
       'To save time, we might be tempted to send a picture of the form with the name covered. A colleague’s note or the '
       'next person’s file number could still be visible in a corner. Sometimes a handful of small details taken '
       'together can be enough to identify someone.\n'
       'Sara now has a template her colleagues can fill in within the clinic’s approved internal system. Here’s where '
       'her work resembles Walonoski’s decision. Both began by asking which part of the task had to feel real for the '
       'test to work.\n'
       'Today, draft an imaginary invitation to a neighbourhood party. Leave the host’s name, address and time blank. '
       'Hand it to someone and see whether they know what goes into each space without asking you.\n'
       '##! What to take away\n'
       'Imaginary people can make useful test cases.\n'
       'Removing a name may leave other clues.\n'
       'A blank can carry meaning too.\n'
       'A new deadline needs confirmation.\n'
       'Real details stay in the approved system.',
 'fa': 'در بدفوردِ ماساچوست، جیسون والونوسکی و همکارانش می‌خواستند به کسانی که برای درمانگاه‌ها نرم‌افزار '
       'می‌سازند، پرونده‌ی تمرینی بدهند. قرار بود برنامه‌نویس بتواند سال‌ها از زندگی یک بیمار را ورق '
       'بزند.\n'
       'گروه یک تصمیم جالب گرفت. اگر خود بیمار هم ساخته‌ی کامپیوتر باشد، چه؟ به‌جای اینکه پرونده‌ای از '
       'بایگانی بردارند و نام صاحبش را پاک کنند، برای آدمی خیالی از روز تولدش پرونده ساختند.\n'
       '## ساکنان خیالی ماساچوست\n'
       'این گروه با استفاده از آمار عمومی و الگوهای مراجعه به مراکز درمانی، برنامه‌ای به نام «سینتیا» ساخت. برنامه '
       'می‌توانست برای هر ساکن خیالی، رویدادهای زندگی و نوبت‌های مراجعه را پشت سر هم بچیند. در مقاله‌ای '
       'که سال ۲۰۱۷ به‌صورت آنلاین منتشر شد، پژوهشگران از آماده بودن یک میلیون پرونده‌ی ساختگی خبر دادند.\n'
       'تصور کنید قرار است صفحه‌ی جست‌وجوی نوبت را امتحان کنید. برایتان مهم است که با انتخاب یک تاریخ، '
       'نوبت‌های همان روز روی صفحه بیایند. اینکه صاحب آن نوبت واقعاً در خیابان کناری زندگی کند چه فرقی در کار شما '
       'دارد؟\n'
       '## از بدفورد تا میز پذیرش یزد\n'
       'این بار شما را به یک درمانگاه فرضی در یزد دعوت می‌کنم. سارا در بخش پذیرش می‌خواهد با کمک یک ابزار '
       'عمومی هوش مصنوعی، پیام یادآوری نوبت را صمیمی‌تر بنویسد. همکارش فرم نوبت را نشانش می‌دهد. فرم ۱۴ خانه '
       'دارد.\n'
       'سارا کاغذ سفیدی روی فرم می‌گذارد و جمله‌ای را که دوست دارد مسافرِ اتوبوس هم با یک نگاه روی گوشی '
       'بخواند، می‌نویسد.\n'
       '«سلام، نوبت شما در [نام مرکز] برای [روز] ساعت [زمان] ثبت شده است. اگر نمی‌رسید، از [راه تماس] خبرمان '
       'کنید.»\n'
       'چهار جای خالی مانده است. از ۱۴ خانه، ۱۰ خانه اصلاً در پیام جایی ندارند. نکته‌ی مهم‌تر این است که حتی '
       'برای آن چهار جا هم لازم نیست موقع نوشتن متن، چیزی از روی فرم برداریم. سارا می‌تواند همین جمله‌ی ناتمام '
       'را به ابزار بدهد.\n'
       '## دستور سارا یک شرط کوچک دارد\n'
       'سارا زیر جمله‌اش این دستور فرضی را می‌نویسد. «این یادآوری را کوتاه و دوستانه کن. نوشته‌های میان '
       'کروشه‌ها را عیناً نگه دار. اگر اطلاعاتی کم است، چیزی از خودت اضافه نکن.»\n'
       '[[fig]]\n'
       'حالا فرض کنید ابزار در پایان پیام نوشته باشد «تا فردا فرصت دارید نوبتتان را تغییر دهید». عبارت مؤدبانه است، ولی '
       'چه کسی چنین مهلتی تعیین کرده؟ سارا آن را خط می‌زند. بعد روی کاغذ نام بلند یک مرکز خیالی را در جای خالی '
       'می‌گذارد تا ببیند خواندن پیام هنوز آسان است یا نه.\n'
       '## یک عکس از صفحه چه چیزهایی با خودش می‌برد؟\n'
       'ممکن است برای صرفه‌جویی در وقت بخواهیم از فرم عکس بگیریم و فقط اسم را بپوشانیم. در گوشه‌ی تصویر شاید '
       'یادداشت همکار یا شماره‌ی پرونده‌ی نفر بعدی مانده باشد. گاهی هم کنار هم گذاشتن چند نشانه‌ی کوچک '
       'برای شناختن فرد کافی است.\n'
       'سارا در پایان یک متن آماده دارد که همکارانش می‌توانند در سامانه‌ی داخلی مجاز درمانگاه کاملش کنند. '
       'شباهت کار او به تصمیم والونوسکی همین‌جاست. هر دو اول پرسیدند برای امتحان کردن کارشان، کدام قسمت باید شبیه '
       'واقعیت باشد.\n'
       'امروز یک دعوت‌نامه‌ی خیالی برای جشن محله بنویسید. نام میزبان، نشانی و زمان را خالی بگذارید. آن را به '
       'کسی بدهید و ببینید بدون پرسیدن از شما می‌فهمد هر جای خالی را با چه چیزی پر کند.\n'
       '##! چه برداشتی کنیم\n'
       'برای تمرین می‌شود آدم‌ها را خیالی ساخت.\n'
       'پاک کردن اسم همیشه کافی نیست.\n'
       'جای خالی هم به متن معنی می‌دهد.\n'
       'مهلت تازه به تأیید نیاز دارد.\n'
       'اطلاعات واقعی در سامانه‌ی مجاز می‌ماند.',
 'quiz': [{'q': ['How did Walonoski’s team create practice records?', 'گروه والونوسکی چطور پرونده‌ی تمرینی ساخت؟'],
           'options': [['They changed the names on archived files.',
                        'اسم‌های پرونده‌های بایگانی را عوض کردند.'],
                       ['They simulated lives using public statistics.', 'با آمار عمومی زندگی افراد خیالی را ساختند.'],
                       ['They removed the dates from clinic files.',
                        'تاریخ‌ها را از پرونده‌های درمانگاه برداشتند.']],
           'note': ['Synthea builds histories for fictional residents, drawing on patterns in public data.',
                    'سینتیا از الگوهای داده‌های عمومی برای ساختن پیشینه‌ی ساکنان خیالی استفاده می‌کند.'],
           'answer': 1},
          {'q': ['What does [day] tell the tool in Sara’s draft?',
                 'در پیش‌نویس سارا، نشانه‌ی [روز] به ابزار چه می‌گوید؟'],
           'options': [['Where a day belongs in the message', 'روز در کجای متن قرار می‌گیرد'],
                       ['Which day the patient has booked', 'مراجع برای چه روزی نوبت گرفته است'],
                       ['When the booking will expire', 'اعتبار نوبت چه روزی تمام می‌شود']],
           'note': ['The blank shows the job of that part of the sentence while leaving the actual day open.',
                    'جای خالی نقش آن بخش از جمله را نشان می‌دهد و روز واقعی را مشخص نمی‌کند.'],
           'answer': 0},
          {'q': ['For a 14-field form with four slots in the reminder, how many fields drop out and how many real values '
                 'must go to the public tool?',
                 'از فرم ۱۴ خانه‌ای، چهار جای خالی در پیام مانده است. چند خانه حذف می‌شود و چند مقدار واقعی '
                 'باید به ابزار عمومی برود؟'],
           'options': [['10 drop out and 4 real values go in.', '۱۰ خانه حذف و ۴ مقدار واقعی فرستاده می‌شود.'],
                       ['4 drop out and 10 real values go in.', '۴ خانه حذف و ۱۰ مقدار واقعی فرستاده می‌شود.'],
                       ['10 drop out and no real values go in.', '۱۰ خانه حذف و هیچ مقدار واقعی فرستاده نمی‌شود.']],
           'note': ['Fourteen minus four leaves ten unused fields. The remaining four appear as placeholders.',
                    '۱۴ منهای ۴ یعنی ۱۰ خانه‌ی بی‌استفاده. برای چهار مورد دیگر فقط جای خالی می‌گذاریم.'],
           'answer': 2},
          {'q': ['A colleague covers the name on a screenshot. What concern remains?',
                 'همکار سارا نام را روی عکس فرم پوشانده است. چه نگرانی‌ای باقی می‌ماند؟'],
           'options': [['The corners may still reveal personal details.',
                        'گوشه‌های عکس شاید هنوز اطلاعات شخصی داشته باشند.'],
                       ['The tool may need a name to improve the tone.',
                        'ابزار شاید برای بهبود لحن به نام نیاز داشته باشد.'],
                       ['The file may need a date to keep its layout.',
                        'فایل شاید برای حفظ چیدمان به تاریخ نیاز داشته باشد.']],
           'note': ['A file number or a note in the background can still disclose information about someone.',
                    'یک شماره‌ی پرونده یا یادداشت در پس‌زمینه ممکن است اطلاعات فردی را آشکار کند.'],
           'answer': 0},
          {'q': ['A sports club wants help drafting a reminder about returning kit. What should it send to a public '
                 'writing tool?',
                 'باشگاهی برای نوشتن یادآوری تحویل لباس کمک می‌خواهد. چه چیزی را به ابزار عمومی بدهد؟'],
           'options': [['A list of members with names shortened', 'فهرست اعضا با نام‌های کوتاه‌شده'],
                       ['A sample with slots for the item and date', 'نمونه‌ای با جای خالی برای لباس و تاریخ'],
                       ['A photo of the list with phone numbers covered', 'عکس فهرست با شماره‌های تماس پوشیده']],
           'note': ['The club can test the wording without sending information about any member.',
                    'با نمونه‌ی خالی می‌توان لحن را سنجید و اطلاعات اعضا هم در باشگاه می‌ماند.'],
           'answer': 1}],
 'related': {'title': ['Before a message goes out', 'پیش از فرستادن پیام'],
             'text': ['Write a more precise request and decide how to test the result.',
                      'درخواست دقیق‌تری بنویسید و برای آزمایش نتیجه تصمیم بگیرید.'],
             'links': [['lesson54.html',
                        'What makes a useful prompt in Persian?',
                        'برای مدل زبانی چطور دستور فارسی بنویسیم؟'],
                       ['lesson60.html',
                        'When should an AI pilot go live?',
                        'چه وقت یک آزمایش هوش مصنوعی آماده‌ی اجراست؟']]},
 'photo': 157,
 'step': 57}
