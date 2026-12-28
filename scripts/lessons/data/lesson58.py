LESSON = {'number': 58,
 'slug': 'lesson58',
 'minutes': 5,
 'badge': ['AI and technology', 'هوش مصنوعی و فناوری'],
 'title': ['Does voice recognition work equally well for everyone?', 'تشخیص گفتار فارسی برای همه یکسان کار می‌کند؟'],
 'subtitle': ['Why might a caller get the wrong bus ticket even when the phone transcribes nearly every word correctly?',
              'اگر گوشی تقریباً همه‌ی کلمه‌ها را درست نوشته، چرا ممکن است بلیت اتوبوس را برای روز دیگری '
              'بگیرد؟'],
 'fig': {'type': 'table',
         'title': ['A hypothetical trip on Tuesday', 'سفر فرضی روز سه‌شنبه'],
         'cols': [['What appeared on screen', 'آنچه روی صفحه آمد'],
                  ['Where to look first', 'اول کجا را ببینیم؟'],
                  ['What to check', 'چه چیزی را بررسی کنیم؟']],
         'rows': [[['Tuesday ticket, Saturday', 'بلیت سه‌شنبه، شنبه'],
                   ['Transcript', 'متن گفتار'],
                   ['The missing “not”', 'افتادن «نه»']],
                  [['Tuesday, not Saturday. Booking says Saturday.', 'سه‌شنبه، نه شنبه. رزرو برای شنبه.'],
                   ['Date selection', 'انتخاب روز'],
                   ['Which day was ruled out?', 'کدام روز رد شده بود؟']],
                  [['Tuesday selected, Saturday printed', 'انتخاب سه‌شنبه، چاپ شنبه'],
                   ['Ticket printing', 'چاپ بلیت'],
                   ['Which booking was printed?', 'کدام رزرو چاپ شد؟']]]},
 'sources': [['https://arxiv.org/abs/2505.21230', 'Sedghiyeh et al. · Persian Speech Recognition Benchmark (2025)'],
             ['https://arxiv.org/pdf/2505.21230#page=20', 'PSRB · Regional accents, table 8'],
             ['https://arxiv.org/pdf/2505.21230#page=8', 'PSRB · Weighting errors when words are replaced']],
 'source_note': ['The 2025 preprint measures transcription errors in its own recordings. The Ahvaz calls and the tickets '
                 'are hypothetical. The figures do not rank speakers or cities.',
                 'پیش‌چاپ ۲۰۲۵ خطای تبدیل صدا به متن را روی نمونه‌های خودش سنجیده است. تماس‌های اهواز و '
                 'بلیت‌ها فرضی‌اند. این اعداد رتبه‌بندی افراد یا شهرها نیستند.'],
 'concepts': [['Speech transcription', 'Booking success by group', 'Background noise'],
              ['تبدیل گفتار به متن', 'موفقیت رزرو در هر گروه', 'صدای محیط']],
 'objectives': [['Identify the stage at which a travel date changed.',
                 'Compare completion rates for two groups.',
                 'Plan a repeat test that accounts for noise.'],
                ['مرحله‌ی عوض شدن روز سفر را پیدا کنید.',
                 'سهم رزروهای درست دو گروه را مقایسه کنید.',
                 'آزمایشی بچینید که اثر شلوغی را هم بسنجد.']],
 'en': 'At the Part AI Research Center in Tehran, a research team wanted to know how well software could '
       'hear spoken Persian. When choosing voices, they decided to go beyond scripts read in quiet rooms. Telephone '
       'conversations made it into their test too.\n'
       'Another decision matters to anyone stuck on the line repeating the same request. The researchers broke down the '
       'results for different groups of voices. Let’s see what we would have lost if they had rolled them all into one '
       'number.\n'
       '## What did the phone hear, and what did the traveller want?\n'
       'A small favour first. Read this hypothetical request aloud. “I’d like a ticket for Tuesday, not Saturday.” Now '
       'say it as if you were making plans with a friend on the phone. Do you still mention Tuesday first? You might '
       'say, “I can’t make Saturday. Let’s do Tuesday.”\n'
       'You picked the same day both times. But first, a speech recognition program has to turn the sounds into words. '
       'Then another part of the system has to work out which day to enter on the booking form. If the transcript is '
       'right but the ticket says Saturday, where would you look for the problem?\n'
       '## Three ways to get the travel date wrong\n'
       'In the hypothetical examples below, the traveller spoke the first sentence each time. Pause at each row and '
       'think about who should hear about the problem.\n'
       '[[fig]]\n'
       'Dropping a little word like “not” can matter more than moving several other words around. Just try booking a '
       'ticket for your friend using the transcript in the first row.\n'
       '## Whose voice disappeared into the overall score?\n'
       'In a 2025 preprint, the team reported results for 10 systems. Table 8 shows samples from 12 '
       'accents alongside standard Persian. They used a measure of word errors that can give a smaller penalty when the '
       'program substitutes a similar word.\n'
       'Across the systems, the mean weighted error rate was 20% for the standard Persian samples and 41% for samples '
       'labelled as having a southern accent. These scores describe how the words were transcribed. They cannot tell us '
       'how many travellers got the right ticket. We can’t even predict how two people from the same city will fare.\n'
       'Now suppose a hypothetical call centre in Ahvaz tests two groups of travellers with different ways of speaking. '
       'Each group makes 40 booking attempts. The correct day is recorded 32 times in the first group and 24 times in '
       'the second. Of 80 requests, 56 succeeded. The manager writes down 70%.\n'
       'Follow the researchers’ lead and split the voices into groups. One group reached 80% and the other 60%. The '
       'manager’s brief note hid a gap of 20 percentage points.\n'
       '## One phone, two settings\n'
       'It turns out that one group called from a quiet office and the other from a busy terminal. It’s too soon to '
       'attribute the difference to accent. Both groups could take turns calling from both places on the same handset. '
       'Meanwhile, the manager keeps the option to correct the day using the phone keypad.\n'
       'Today, try dictating both travel requests into your own phone. Underline the day you want to travel. If you have '
       'to listen to yourself again to find it, you can see why separating the results mattered in the Tehran team’s '
       'work.\n'
       '##! What to take away\n'
       'One missing “not” can change the travel date.\n'
       'An accurate transcript can still lead to a wrong booking.\n'
       'An overall average hides differences between groups.\n'
       'Background noise can distort a comparison.\n'
       'Travellers need a way to correct a request.',
 'fa': 'گروهی از پژوهشگران مرکز تحقیقات هوش مصنوعی پارت در تهران می‌خواستند بدانند نرم‌افزارها فارسی را '
       'چقدر خوب می‌شنوند. برای انتخاب صداها تصمیم گرفتند از اتاق ساکت و متن آماده فراتر بروند. صدای مکالمه‌ی '
       'تلفنی هم به آزمونشان راه پیدا کرد.\n'
       'یک تصمیم دیگرشان به درد کسی می‌خورد که پشت خط مانده و مدام حرفش را تکرار می‌کند. پژوهشگران '
       'نتیجه‌ی صداهای مختلف را از هم جدا کردند. بیایید ببینیم اگر همه را در یک عدد خلاصه می‌کردند، چه چیزی از '
       'دست می‌رفت.\n'
       '## گوشی چه شنید، مسافر چه خواست؟\n'
       'اول از شما یک خواهش دارم. این جمله‌ی فرضی را یک بار بلند بخوانید. «برای سه‌شنبه بلیت می‌خوام، نه '
       'شنبه.» حالا همان حرف را طوری بزنید که انگار دارید با دوستی تلفنی قرار می‌گذارید. هنوز سه‌شنبه را اول '
       'می‌گویید؟ شاید بگویید «شنبه نمی‌رسم، بذار سه‌شنبه».\n'
       'در هر دو حالت یک روز را انتخاب کرده‌اید. اما برنامه‌ی تبدیل گفتار به متن باید اول از دل صدا، '
       'کلمه‌ها را بیرون بکشد. بعد نوبت بخش دیگری از سامانه است که بفهمد کدام روز را باید در برگه‌ی رزرو '
       'بنویسد. اگر متن درست باشد و بلیت شنبه صادر شود، اشکال را کجا می‌گردید؟\n'
       '## سه راه برای اشتباه گرفتن روز سفر\n'
       'در نمونه‌های فرضی زیر، مسافر همان جمله‌ی اول را گفته است. روی هر ردیف کمی مکث کنید و ببینید به چه کسی '
       'باید خبر بدهیم.\n'
       '[[fig]]\n'
       'گاهی حذف یک کلمه‌ی کوچک مثل «نه» از جابه‌جایی چند کلمه‌ی دیگر مهم‌تر است. کافی است خودتان '
       'سعی کنید از روی متن ردیف اول برای دوستتان بلیت بگیرید.\n'
       '## صدای چه کسی در عدد کل گم شد؟\n'
       'این گروه در پیش‌چاپ سال ۲۰۲۵ نتیجه‌ی بررسی ۱۰ سامانه را منتشر کرد. در جدول ۸، نمونه‌های '
       '۱۲ لهجه را در کنار فارسی معیار می‌بینیم. برای خطای کلمه‌ها از روشی استفاده کردند که اگر برنامه '
       'واژه‌ای را با واژه‌ی شبیه به آن عوض کند، می‌تواند جریمه‌ی کمتری بدهد.\n'
       'میانگین این خطا در نمونه‌های فارسی معیار ۲۰ درصد و در نمونه‌های با لهجه‌ی جنوبی ۴۱ درصد بود. این '
       'عددها درباره‌ی نوشتن کلمه‌هاست. از آن‌ها نمی‌شود فهمید چند مسافر بلیت درست گرفته‌اند. '
       'حتی برای دو نفر از یک شهر هم نمی‌شود از پیش نمره تعیین کرد.\n'
       'حالا در یک مرکز تماس فرضی در اهواز، دو گروه مسافر با شیوه‌های گفتار متفاوت، هر کدام ۴۰ بار برای رزرو تلاش '
       'می‌کنند. در گروه اول ۳۲ بار روز درست ثبت می‌شود و در گروه دوم ۲۴ بار. از ۸۰ درخواست، ۵۶ تا به نتیجه '
       'رسیده‌اند. مسئول مرکز روی کاغذ می‌نویسد ۷۰ درصد.\n'
       'اگر شما هم مثل پژوهشگران صداها را جدا کنید، یک گروه به ۸۰ درصد رسیده و دیگری به ۶۰ درصد. فاصله‌ی ۲۰ واحد '
       'درصدی در آن یادداشت کوتاه پیدا نبود.\n'
       '## یک گوشی، دو محیط\n'
       'بعد معلوم می‌شود یک گروه از دفتر آرام تماس گرفته و دیگری از سالن شلوغ پایانه. هنوز زود است فرق نتیجه را به '
       'لهجه نسبت بدهیم. می‌شود از هر دو گروه خواست با همان گوشی، در هر دو جا نوبتی تماس بگیرند. مسئول مرکز هم تا '
       'روشن شدن نتیجه، امکان اصلاح روز سفر را با کلیدهای تلفن نگه می‌دارد.\n'
       'امروز با صدای خودتان هر دو جمله‌ی سفر را در بخش تایپ صوتی گوشی امتحان کنید. زیر روزی که می‌خواهید '
       'بروید خط بکشید. اگر برای پیدا کردن آن مجبورید دوباره صدایتان را بشنوید، حالا می‌دانید چرا جدا کردن '
       'نتیجه‌ها در کار گروه تهران ارزش داشت.\n'
       '##! چه برداشتی کنیم\n'
       'گاهی یک «نه» روز سفر را عوض می‌کند.\n'
       'متن درست هم ممکن است به رزرو اشتباه برسد.\n'
       'میانگین کل، تجربه‌ی هر گروه را نشان نمی‌دهد.\n'
       'سروصدای محیط می‌تواند مقایسه را به هم بزند.\n'
       'مسافر به راهی برای اصلاح درخواست نیاز دارد.',
 'quiz': [{'q': ['What did the Ahvaz manager leave out by reporting only 70%?',
                 'مسئول مرکز اهواز با نوشتن ۷۰ درصد چه چیزی را از قلم انداخت؟'],
           'options': [['A difference of 20 percentage points', 'فاصله‌ی ۲۰ واحد درصدی دو گروه'],
                       ['A difference of 20 correct bookings', 'فاصله‌ی ۲۰ رزرو درست بین دو گروه'],
                       ['A difference of 20 people per group', 'تفاوت ۲۰ نفر در اندازه‌ی دو گروه']],
           'answer': 0,
           'note': ['The two rates were 80% and 60%. The difference in correct bookings was eight.',
                    '۸۰ و ۶۰ درصد، ۲۰ واحد درصد فاصله دارند. اختلاف تعداد رزروهای درست ۸ بود.']},
          {'q': ['What does the 41% in the Tehran study describe?',
                 '۴۱ درصد در پژوهش تهران چه چیزی را نشان می‌دهد؟'],
           'options': [['The share of callers who tried again', 'سهم افرادی که دوباره تماس گرفتند'],
                       ['The share of tickets issued incorrectly', 'سهم بلیت‌هایی که اشتباه صادر شدند'],
                       ['A weighted rate of transcription errors', 'نرخ وزن‌دار خطا در نوشتن گفتار']],
           'answer': 2,
           'note': ['The team compared words in transcripts. They did not track ticket sales.',
                    'گروه تهران کلمه‌های متن را مقایسه کرده بود. فروش بلیت جزو پژوهش نبود.']},
          {'q': ['How many more correct bookings would the second group need to reach 80% in the same 40 attempts?',
                 'گروه دوم برای رسیدن به ۸۰ درصد در همان ۴۰ تلاش، چند رزرو درست بیشتر لازم داشت؟'],
           'options': [['Four more bookings', '۴ رزرو دیگر'],
                       ['Eight more bookings', '۸ رزرو دیگر'],
                       ['Sixteen more bookings', '۱۶ رزرو دیگر']],
           'answer': 1,
           'note': ['The target is 32 correct bookings. Starting from 24 leaves eight to fix.',
                    'هدف ۳۲ رزرو درست است. از ۲۴ تا ۳۲، هشت رزرو فاصله داریم.']},
          {'q': ['Why can’t the manager blame the gap on accent yet?',
                 'چرا هنوز نمی‌شود فاصله‌ی دو گروه را به لهجه نسبت داد؟'],
           'options': [['The groups made equal numbers of calls.', 'تعداد تماس‌های دو گروه برابر بوده است.'],
                       ['The groups called from different sound environments.',
                        'دو گروه در محیط‌هایی با سروصدای متفاوت بوده‌اند.'],
                       ['Both groups asked to book travel by phone.', 'هر دو گروه با تلفن درخواست رزرو داده‌اند.']],
           'answer': 1,
           'note': ['Noise changed along with the group. Repeating the test in both places helps separate their effects.',
                    'همراه با تغییر گروه، شلوغی محیط هم عوض شده است. تکرار آزمون در هر دو جا کمک می‌کند اثرها را '
                    'جدا کنیم.']},
          {'q': ['A bakery’s screen correctly reads “two loaves, not three”, but the order says three. What should the '
                 'team check first?',
                 'در نانوایی متن «دو نان، نه سه نان» درست ثبت شده ولی سفارش سه نان است. اول کجا را بررسی کنند؟'],
           'options': [['How the order quantity is picked from the text', 'روش انتخاب تعداد نان از روی متن'],
                       ['How the microphone filters street sounds', 'روش حذف صدای خیابان توسط میکروفن'],
                       ['How the app stores the speaker’s recording', 'روش ذخیره‌ی فایل صوتی گوینده']],
           'answer': 0,
           'note': ['The words reached the screen intact. Trace how the ordering software chose between the two numbers.',
                    'همه‌ی واژه‌ها درست روی صفحه آمده‌اند. باید دید برنامه چطور بین دو عدد انتخاب کرده '
                    'است.']}],
 'related': {'title': ['Look beyond the average', 'پشت میانگین چه می‌گذرد؟'],
             'text': ['Check the test sample, then look for the cases that escaped notice.',
                      'نمونه‌ی آزمون را بشناسید و موارد از قلم افتاده را پیدا کنید.'],
             'links': [['lesson52.html',
                        'Why keep some data away from a model?',
                        'چرا بخشی از داده را باید از مدل پنهان کرد؟'],
                       ['lesson56.html', 'Which faults did the system miss?', 'سامانه چند عیب را از دست داده است؟']]},
 'photo': 158,
 'step': 58}
