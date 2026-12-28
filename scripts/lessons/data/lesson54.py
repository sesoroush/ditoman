LESSON = {'number': 54,
 'slug': 'lesson54',
 'minutes': 5,
 'badge': ['AI and technology', 'هوش مصنوعی و فناوری'],
 'title': ['What makes a useful prompt in Persian?', 'برای مدل زبانی چطور دستور فارسی بنویسیم؟'],
 'subtitle': ['A guest arrives at ten on the dot. Does “after ten” include her?',
              'مسافر دقیقاً ساعت ده شب از راه می‌رسد. آیا «بعد از ده» شامل او می‌شود؟'],
 'fig': {'type': 'table',
         'title': ['Mina’s test guests, all hypothetical', 'مسافران فرضی مینا برای آزمودن پیام'],
         'cols': [['Arrival', 'زمان ورود'],
                  ['What the note requires', 'تکلیف طبق یادداشت'],
                  ['What the first draft says', 'تکلیف طبق پیام اول']],
         'rows': [[['21:59', '۲۱ و ۵۹ دقیقه'],
                   ['No call needed', 'تماس لازم نیست'],
                   ['No call needed', 'تماس لازم نیست']],
                  [['22:00', 'دقیقاً ساعت ۲۲'],
                   ['No call needed', 'تماس لازم نیست'],
                   ['Call before leaving', 'تماس پیش از حرکت']],
                  [['22:01', '۲۲ و یک دقیقه'],
                   ['Call before leaving', 'تماس پیش از حرکت'],
                   ['Call before leaving', 'تماس پیش از حرکت']],
                  [['After 22:00, time unknown', 'بعد از ۲۲، ساعت نامعلوم'],
                   ['Call before leaving', 'تماس پیش از حرکت'],
                   ['Call before leaving', 'تماس پیش از حرکت']]]},
 'sources': [['https://arxiv.org/abs/2311.07911', 'Zhou et al. (2023) · Instruction-Following Evaluation'],
             ['https://arxiv.org/pdf/2311.07911#page=2', 'IFEval · 541 prompts and 25 types of instruction'],
             ['https://arxiv.org/pdf/2311.07911#page=5', 'IFEval · Strict prompt-level scoring'],
             ['https://www.yale.edu/about-yale', 'Yale University · New Haven']],
 'source_note': ['The 2023 study describes a way to test instructions. Mina, the guesthouse policy and the sample '
                 'replies are fictional. The model’s performance in Persian remains unmeasured in this exercise.',
                 'پیش‌چاپ سال ۲۰۲۳ روش سنجش اجرای دستورها را توضیح می‌دهد. مینا، مقررات مهمان‌پذیر و '
                 'پاسخ‌های نمونه فرضی‌اند. این تمرین برای زبان فارسی طراحی شده و عملکرد مدل خاصی را در فارسی '
                 'اندازه نگرفته است.'],
 'concepts': [['Checkable instructions', 'Boundary cases', 'Meaning in context'],
              ['شرط قابل‌بررسی', 'حالت مرزی', 'معنی در بافت جمله']],
 'objectives': [['Separate instructions from source material.',
                 'Test phrases on either side of a time limit.',
                 'Check what a reader would actually do.'],
                ['دستور را از اطلاعات ورودی جدا کنید.',
                 'تعبیرهای زمانی را در دو سوی مرز بسنجید.',
                 'برداشت عملی خواننده را بررسی کنید.']],
 'en': 'Jeffrey Zhou of Yale University in New Haven, Connecticut, and his colleagues at Google needed a way to grade '
       'language models. If we ask a model to write something beautiful, how can we get two people to agree on a score?\n'
       'Zhou’s team chose requests that people could check. If a word was supposed to appear in an answer, for instance, '
       'we could look for it. Let’s see how that idea might help at the front desk of an Iranian guesthouse.\n'
       '## The guest who arrives on the hour\n'
       'In this hypothetical story, Mina runs the front desk at a guesthouse in Rasht. She wants to send the passengers '
       'a welcome message before the coach leaves. A note by the phone says guests arriving after 22:00 must call '
       'reception before setting out.\n'
       'Mina gives the model the text and writes, “Make this short and friendly.” Read this possible reply.\n'
       '“Welcome! If you arrive from 22:00 onwards, please call reception before you set out.”\n'
       'Does a guest arriving at exactly 22:00 need to call? Read the note by the phone again. By replacing “after” with '
       '“from” and moving “onwards” to the end of the phrase, we’ve put one more traveller in the queue to call.\n'
       '## Write the answers before the message\n'
       'Mina borrows an idea from Zhou’s team. First she invents a few travellers. On paper, beside each name, she '
       'writes whether the original note requires that person to call. Now she has something to check the proposed '
       'message against.\n'
       '[[fig]]\n'
       'The table also exposes another problem. If the model says “call on arrival”, the late guest will eventually make '
       'the call, but too late for reception to make arrangements. Searching for the word “call” alone won’t help here.\n'
       '## Mina’s prompt in Persian\n'
       'This time Mina writes the instructions separately from the guesthouse information. That makes clear which part '
       'the guest should receive. Here is her prompt in English translation.\n'
       '“Write a friendly message in Persian for a coach passenger in two sentences. Start with a welcome. In the second '
       'sentence keep the phrase ‘after 22:00’ unchanged and say when to call and whom to contact. Use only the note '
       'below. If the time to call is missing, ask me before drafting the message.”\n'
       'She puts the note from beside the phone below the prompt. A suitable response could now read like this.\n'
       '“Welcome to Rasht! If you arrive after 22:00, please call reception before you set out.”\n'
       '## Counting sentences and understanding a message\n'
       'In their 2023 preprint, Zhou and his team presented 541 prompts with 25 types of checkable instruction. Under '
       'one scoring method, a prompt passed only when the response met every instruction it contained.\n'
       'Before sending her message, Mina asks a colleague to read it and explain what each guest should do, without '
       'seeing the note. Once the colleague’s answers match the table, she sends the message.\n'
       'Today, look at an old message you wrote. Suppose someone arrives in the very last minute before a deadline. Can '
       'they tell what to do from your wording? If you hesitate, make that boundary clear in your next prompt.\n'
       '##! What to take away\n'
       'A good prompt has a particular reader in mind.\n'
       'Arrival time and call time are different.\n'
       'One preposition can change a condition.\n'
       'Finding a word doesn’t guarantee the meaning is right.\n'
       'The guest arriving on the hour gave us the best test.',
 'fa': 'جفری ژو از دانشگاه ییل در شهر نیوهیون آمریکا و همکارانش در گوگل به راهی برای نمره دادن به مدل‌های زبانی '
       'احتیاج داشتند. اگر از مدل بخواهیم متنی زیبا بنویسد، چطور دو نفر را درباره‌ی نمره‌اش به توافق برسانیم؟\n'
       'گروه ژو تصمیم گرفت به سراغ خواسته‌هایی برود که می‌شود انجام شدنشان را بررسی کرد. مثلاً اگر قرار بوده '
       'کلمه‌ای در جواب بیاید، می‌توانیم بگردیم و ببینیم آمده یا نه. بیایید ببینیم این فکر پشت میز پذیرش یک '
       'مهمان‌پذیر ایرانی به چه درد می‌خورد.\n'
       '## مسافری که سر ساعت می‌رسد\n'
       'در این داستان فرضی، مینا مسئول پذیرش مهمان‌پذیری در رشت است. می‌خواهد پیش از حرکت اتوبوس برای مسافرها '
       'پیام خوشامد بفرستد. روی برگه‌ی کنار تلفن نوشته‌اند که مسافران برای ورود بعد از ساعت ۲۲ باید پیش از '
       'حرکت به پذیرش زنگ بزنند.\n'
       'مینا متن را به مدل می‌دهد و می‌نویسد «این را کوتاه و خودمانی کن.» جواب پیشنهادی را بخوانید.\n'
       '«خوش آمدید! اگر از ساعت ۲۲ به بعد می‌رسید، لطفاً پیش از حرکت با پذیرش تماس بگیرید.»\n'
       'فکر می‌کنید کسی که درست ساعت ۲۲ می‌رسد باید تماس بگیرد؟ برگه‌ی کنار تلفن را دوباره بخوانید. با '
       'اضافه شدن «از» و جابه‌جایی «بعد»، یک مسافر دیگر هم به صف تماس‌گیرندگان پیوسته است.\n'
       '## پیش از نوشتن پیام، جواب‌ها را بنویسیم\n'
       'مینا کاری را می‌کند که از ایده‌ی ژو یاد گرفتیم. اول برای خودش چند مسافر خیالی می‌سازد. روی کاغذ '
       'جلوی نام هر نفر می‌نویسد که طبق یادداشت اصلی، برای او تماس لازم است یا نه. حالا چیزی دارد که می‌تواند '
       'پیام پیشنهادی را با آن بسنجد.\n'
       '[[fig]]\n'
       'همین جدول یک مشکل دیگر را هم نشان می‌دهد. اگر مدل بنویسد «هنگام رسیدن تماس بگیرید»، مسافر دیرهنگام بالاخره '
       'زنگ می‌زند، اما وقتی که برای هماهنگی دیر شده است. اینجا پیدا کردن کلمه‌ی «تماس» به‌تنهایی '
       'فایده‌ای ندارد.\n'
       '## دستور فارسی مینا\n'
       'مینا این بار دستور و اطلاعات مهمان‌پذیر را جدا می‌نویسد تا مشخص باشد کدام بخش باید به مسافر برسد.\n'
       '«برای مسافر اتوبوس یک پیام فارسی صمیمی در دو جمله بنویس. جمله‌ی اول خوشامد باشد. در جمله‌ی دوم عبارت '
       '‹بعد از ساعت ۲۲› را بی‌تغییر بیاور و بگو مسافر باید چه زمانی به کجا زنگ بزند. فقط از یادداشت زیر استفاده '
       'کن. اگر زمان تماس معلوم نیست، قبل از نوشتن پیام از من بپرس.»\n'
       'زیر دستور، یادداشت کنار تلفن را می‌گذارد. حالا یک پاسخ مناسب می‌تواند این باشد.\n'
       '«به رشت خوش آمدید! اگر بعد از ساعت ۲۲ می‌رسید، لطفاً پیش از حرکت به پذیرش زنگ بزنید.»\n'
       '## فرق شمارش جمله با فهمیدن پیام\n'
       'گروه ژو در پیش‌چاپ سال ۲۰۲۳ خود، ۵۴۱ درخواست با ۲۵ نوع شرط قابل‌بررسی معرفی کرد. در یکی از '
       'روش‌های نمره‌دهی، یک درخواست وقتی قبول می‌شد که پاسخ همه‌ی شرط‌هایش را رعایت کرده '
       'باشد.\n'
       'مینا هم پیش از فرستادن پیام، آن را به همکارش می‌دهد تا بدون دیدن برگه، تکلیف مسافرها را بگوید. وقتی '
       'جواب‌های همکارش با جدول جور درمی‌آید، پیام را می‌فرستد.\n'
       'امروز یک پیام قدیمی خودتان را بردارید. ببینید اگر کسی درست در آخرین دقیقه‌ی مهلت برسد، از روی نوشته‌ی '
       'شما می‌فهمد باید چه کند؟ اگر مردد شدید، همان مرز را در دستور بعدی‌تان روشن کنید.\n'
       '##! چه برداشتی کنیم\n'
       'دستور خوب به یک خواننده‌ی مشخص فکر می‌کند.\n'
       'زمان رسیدن با زمان تماس فرق دارد.\n'
       'یک حرف اضافه می‌تواند شرط را عوض کند.\n'
       'حضور کلمه، درستی معنی را تضمین نمی‌کند.\n'
       'مسافر سر ساعت بهترین محک این پیام بود.',
 'quiz': [{'q': ['Whose instructions changed in Mina’s first draft?', 'در پیام اول مینا، تکلیف کدام مسافر تغییر کرد؟'],
           'options': [['A guest arriving a minute before ten', 'مسافری که یک دقیقه به ده رسید'],
                       ['A guest arriving a minute after ten', 'مسافری که یک دقیقه از ده گذشته رسید'],
                       ['A guest arriving exactly at ten', 'مسافری که درست ساعت ده رسید']],
           'note': ['Only the first draft included the exact hour in the group required to call.',
                    'فقط پیش‌نویس اول، خود ساعت ده را هم در محدوده‌ی تماس اجباری قرار داده بود.'],
           'answer': 2},
          {'q': ['Which request can two readers check by counting?',
                 'کدام خواسته را دو خواننده می‌توانند با شمارش بررسی کنند؟'],
           'options': [['Use the arrival time exactly once.', 'زمان ورود را دقیقاً یک بار بیاور.'],
                       ['Make the welcome a little warmer.', 'خوشامد را کمی صمیمی‌تر بنویس.'],
                       ['Make the sentence sound more natural.', 'جمله را قدری طبیعی‌تر بنویس.']],
           'note': ['Readers can count how many times the time appears. Warmth and naturalness take judgement.',
                    'دفعات آمدن ساعت قابل‌شمارش است. درباره‌ی صمیمیت و طبیعی بودن باید نظر بدهیم.'],
           'answer': 0},
          {'q': ['The note gives the arrival condition and whom to call but omits when to call. What should the model do '
                 'under Mina’s revised prompt?',
                 'یادداشت شرط ورود و مقصد تماس را دارد، اما زمان زنگ زدن را نگفته است. طبق دستور تازه‌ی مینا، مدل '
                 'چه کند؟'],
           'options': [['Assume guests should call on arrival.', 'فرض کند مسافر موقع ورود زنگ می‌زند.'],
                       ['Ask Mina when the guest should call.', 'زمان تماس مسافر را از مینا بپرسد.'],
                       ['Ask Mina only for the reception number.', 'فقط شماره‌ی پذیرش را از مینا بخواهد.']],
           'note': ['The revised prompt says to ask before writing if the note lacks that detail.',
                    'در دستور تازه اگر ساعت یا زمان تماس مشخص نباشد، مدل باید پیش از نوشتن سؤال کند.'],
           'answer': 1},
          {'q': ['“If you arrive after 22:00, call reception at the door.” What changed from the note?',
                 '«اگر بعد از ساعت ۲۲ می‌رسید، دم در به پذیرش زنگ بزنید.» چه چیزی نسبت به یادداشت عوض شده است؟'],
           'options': [['Which guests need to call', 'اینکه کدام مسافران باید زنگ بزنند'],
                       ['Who should receive the phone call', 'اینکه مسافر باید به چه کسی زنگ بزند'],
                       ['When the guest needs to call', 'اینکه مسافر چه زمانی باید زنگ بزند']],
           'note': ['The condition and recipient stayed the same. The call moved from before departure to arrival.',
                    'شرط ورود و مقصد تماس حفظ شده‌اند. زمان زنگ زدن از پیش از حرکت به هنگام رسیدن تغییر کرده است.'],
           'answer': 2},
          {'q': ['A pool admits children aged 12 and over. Which ages best expose a change to “over 12”?',
                 'استخر کودکان ۱۲ ساله و بزرگ‌تر را می‌پذیرد. برای پیدا کردن خطای «بالاتر از ۱۲ سال» کدام '
                 'سن‌ها بهترند؟'],
           'options': [['11, 12 and 13', '۱۱، ۱۲ و ۱۳ سال'],
                       ['10, 11 and 13', '۱۰، ۱۱ و ۱۳ سال'],
                       ['11, 13 and 14', '۱۱، ۱۳ و ۱۴ سال']],
           'note': ['The two rules differ for a child who is exactly 12. The other sets skip that case.',
                    'دو عبارت برای کودک دقیقاً ۱۲ ساله جواب متفاوت دارند. دو گروه دیگر همین مورد را جا '
                    'انداخته‌اند.'],
           'answer': 0}],
 'related': {'title': ['What survives a rewrite?', 'در بازنویسی چه چیزی باقی می‌ماند؟'],
             'text': ['Track a reference through a draft or follow a phrase into another language.',
                      'رد یک منبع را در پیش‌نویس بگیرید یا ببینید یک عبارت در ترجمه چه تغییری می‌کند.'],
             'links': [['lesson53.html',
                        'Why can an AI invent a convincing reference?',
                        'چرا هوش مصنوعی یک منبع باورپذیر می‌سازد؟'],
                       ['lesson59.html',
                        'What does an accepted AI translation cost?',
                        'هزینه‌ی واقعی یک ترجمه‌ی قابل‌استفاده چقدر است؟']]},
 'photo': 154,
 'step': 54}
