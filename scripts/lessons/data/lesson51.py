LESSON = {'number': 51,
 'slug': 'lesson51',
 'minutes': 5,
 'badge': ['AI and technology', 'هوش مصنوعی و فناوری'],
 'title': ['How does a machine learn to sort pistachios?', 'ماشین چطور پسته‌ی معیوب را تشخیص می‌دهد؟'],
 'subtitle': ['Can a sorter score 87.5% and miss every defective pistachio?',
              'می‌شود دستگاهی ۸۷٫۵ درصد جواب درست بدهد و حتی یک پسته‌ی معیوب را پیدا نکند؟'],
 'fig': {'type': 'flow',
         'title': ['How the program practised on a pistachio photo', 'تمرین برنامه با عکس یک پسته'],
         'steps': [['It reads the brightness of each point in the photo.',
                    'روشنایی هر نقطه‌ی عکس را می‌خواند.'],
                   ['It describes the picture using fewer numbers.', 'عکس را با عددهای کمتری توصیف می‌کند.'],
                   ['It rebuilds the picture from those numbers.', 'با همان عددها تصویر را دوباره می‌سازد.'],
                   ['It compares the two pictures and adjusts its method for the next attempt.',
                    'دو تصویر را مقایسه می‌کند و روشش را برای تلاش بعدی کمی تغییر می‌دهد.']]},
 'sources': [['https://arxiv.org/abs/1906.11878', 'Abbaszadeh et al. (2019) · Pistachio classification, preprint'],
             ['https://arxiv.org/pdf/1906.11878#page=3', 'Rafsanjan study · Greyscale images, section III and figure 6'],
             ['https://arxiv.org/pdf/1906.11878#page=4',
              'Rafsanjan study · Correct and incorrect classifications, figure 11'],
             ['https://developers.google.com/machine-learning/intro-to-ml/supervised', 'Google · Features and labels'],
             ['https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall',
              'Google · When accuracy can mislead']],
 'source_note': ['The 2019 preprint does not clearly say whether the machine had already seen these 305 images before '
                 'testing. Its 80.3% score may not reflect accuracy on new pistachios. The tray of 48 is hypothetical. '
                 'The study also leaves the benefit of removing colour open.',
                 'مقاله‌ی منتشرشده به صورت پیش‌چاپ در سال ۲۰۱۹ روشن نمی‌گوید ماشین این ۳۰۵ عکس را پیش از '
                 'آزمون دیده بود یا نه. پس ۸۰٫۳ درصد لزوماً دقت دستگاه روی پسته‌ی تازه نیست. سینی ۴۸تایی فرضی است. '
                 'از این پژوهش نمی‌دانیم حذف رنگ نتیجه را بهتر کرده است یا نه.'],
 'concepts': [['Learning from images', 'Class labels', 'Missed defects and false alarms'],
              ['یادگیری از تصویر', 'برچسب هر گروه', 'عیب‌های پنهان‌مانده و هشدارهای اشتباه']],
 'objectives': [['Describe how a program can learn from rebuilding a photo.',
                 'Calculate agreement with a human grader.',
                 'Decide which sorting errors deserve a second look.'],
                ['توضیح دهید بازسازی عکس چطور به یادگیری ماشین کمک می‌کند.',
                 'درصد توافق دستگاه با ارزیاب را به دست بیاورید.',
                 'تعیین کنید کدام خطای دستگاه به بازبینی نیاز دارد.']],
 'en': 'In Rafsanjan, Iran, Mehdi Abbaszadeh and his colleagues wanted to spot stained pistachios with a camera. They '
       'made a surprising choice. They removed the colour from the photos.\n'
       'If I tipped a handful of pistachios into your palm, you’d probably look for a difference in colour to spot a '
       'stain. What did Abbaszadeh’s team have left in those grey pictures?\n'
       '## The dark line in the middle of the photo\n'
       'Look at the open pistachio near the centre of the photo. From a distance, there’s a dark red line between two '
       'pale edges. Look closer and you can see the kernel through the gap. If we counted every dark patch as a stain, '
       'this pistachio would end up in the bowl for inspection too.\n'
       'Even in a greyscale picture, we can see the outline of a dark patch. Is it surrounded by pale shell on all '
       'sides? Or does it follow the opening of the shell? Those are our clues. How does a machine find its own?\n'
       '## What if you had to draw the picture again?\n'
       'Imagine you’ve seen the photo and can draw just a few lines to help a friend recreate the pistachio. Which lines '
       'would you keep? The outline of the opening probably matters more to you than a tiny scratch on the shell.\n'
       'The Rafsanjan team’s neural network did a similar exercise. With practice, this computer program learned to '
       'rebuild a photo from a compact version of it. It measured how far its attempt was from the original and adjusted '
       'how it condensed the picture to get a closer match next time.\n'
       '[[fig]]\n'
       'But which dark patch is a defect? This is where labels help. A label is the answer recorded alongside each '
       'photo, such as “sound” or “defective”. The last part of the network learns which clues tend to go with each '
       'label. Then it can predict a label for a new photo. Here we’re only talking about how the pistachio looks.\n'
       '## A higher score with the camera off\n'
       'Before we look at the team’s results, let’s test two sorters on one hypothetical tray. A grader has examined 48 '
       'pistachios and marked 42 as sound and 6 as defective.\n'
       'The first sorter sets aside all 6 defective nuts, along with 12 sound ones. It correctly lets 30 sound nuts '
       'through and catches 6 defective ones. It agrees with the grader on 36 out of 48 decisions. That gives it a score '
       'of 75%.\n'
       'Now let’s switch off the second sorter’s camera and label every nut “sound”. It gets 42 out of 48 answers right. '
       'That’s 87.5%! All 6 pistachios we were looking for went right past the camera.\n'
       'Suppose we want to catch every one of those 6 and we have time to recheck 18 pistachios. For this tray, we’d '
       'choose the first sorter. We can put the 12 sound pistachios back with the others by hand.\n'
       '## The two 30s in the Rafsanjan results\n'
       'Back to the 2019 preprint by Abbaszadeh and his colleagues. They had 305 photos. Figure 11 shows that 30 of the '
       '214 pictures of defective nuts ended up in the sound group. Of the 91 pictures of sound nuts, 30 went into the '
       'defective group by mistake.\n'
       'Working from greyscale pictures, the machine got 245 decisions right, about 80.3%. But look again at those two '
       '30s. The machine set aside roughly a third of the sound nuts and missed about a seventh of the defective ones. '
       'The same number of errors made up very different shares of the two groups!\n'
       '## Take the colour out yourself\n'
       'Today, save a copy of the opening photo on your phone. Turn the colour saturation down to zero. Trace the '
       'opening of one shell with your finger. Where can you still see the edge? Where do you wish you had the colour '
       'back?\n'
       '##! What to take away\n'
       'The gap in a shell can look dark.\n'
       'Rebuilding photos helped the machine find clues.\n'
       'An agreement score can fool us.\n'
       'The second sorter missed all six defective nuts.\n'
       'The first sorter set aside twelve sound nuts by mistake.',
 'fa': 'مهدی عباس‌زاده و همکارانش در رفسنجان می‌خواستند با دوربین، پسته‌های لکه‌دار را جدا کنند. اول '
       'یک تصمیم عجیب گرفتند. رنگ را از عکس‌ها حذف کردند.\n'
       'اگر یک مشت پسته کف دستتان بریزم، برای پیدا کردن لکه احتمالاً اول دنبال تفاوت رنگ می‌گردید. پس برای گروه '
       'عباس‌زاده در عکس‌های خاکستری چه ماند؟\n'
       '## آن خط تیره روی پسته‌ی وسط عکس\n'
       'به پسته‌ی خندان وسط عکس نگاه کنید. از دور، بین دو لبه‌ی روشن پوستش خطی سرخ و تیره می‌بینیم. از '
       'نزدیک، مغز پسته از لای شکاف پیداست. اگر هر تیرگی را لکه حساب کنیم، همین پسته هم سر از ظرف مشکوک‌ها '
       'درمی‌آورد.\n'
       'وقتی رنگ را می‌گیریم، مرز این تیرگی هنوز پیداست. دورتادورش را پوست روشن گرفته؟ یا درست در امتداد '
       'دهانه‌ی پسته است؟ ما به این سرنخ‌ها دقت می‌کنیم. ماشین چطور؟\n'
       '## اگر مجبور باشید عکس را از نو بکشید\n'
       'فرض کنید با چند خط باید طرحی بکشید که دوستتان بتواند از روی آن شکل پسته را بازسازی کند. کدام خط را نگه '
       'می‌دارید؟ احتمالاً مرز شکاف برایتان مهم‌تر از خراش ریزی روی پوست است.\n'
       'شبکه‌ی عصبی گروه رفسنجان هم تمرینی شبیه این داشت. این برنامه یاد می‌گرفت عکس را از روی خلاصه‌اش '
       'بازسازی کند. بعد اختلاف تصویر تازه با اصل عکس را می‌سنجید و روش خلاصه کردن را کمی تغییر می‌داد تا '
       'دفعه‌ی بعد تصویر دقیق‌تری بسازد.\n'
       '[[fig]]\n'
       'اما کدام تیرگی عیب است؟ اینجا «برچسب» به کار می‌آید، یعنی جوابی که کنار عکس می‌نویسیم، مثلاً «سالم» یا '
       '«معیوب». بخش آخر شبکه یاد می‌گیرد کدام سرنخ‌ها بیشتر با هر برچسب همراه‌اند. آن‌وقت برای عکس '
       'تازه هم می‌تواند یک برچسب حدس بزند. اینجا فقط از ظاهر پسته حرف می‌زنیم.\n'
       '## نمره‌ی بالاتر با دوربین خاموش\n'
       'پیش از دیدن نتیجه‌ی گروه، دو دستگاه را با یک سینی فرضی بسنجیم. از ۴۸ پسته‌ی سینی، ارزیاب ۴۲ تا را سالم '
       'و ۶ تا را معیوب تشخیص داده است.\n'
       'دستگاه اول هر ۶ پسته‌ی معیوب را کنار می‌گذارد، ولی ۱۲ پسته‌ی سالم هم لابه‌لای آن‌هاست. '
       'پس ۳۰ پسته‌ی سالم را به‌درستی عبور داده و ۶ پسته‌ی معیوب را گرفته است. یعنی ۳۶ جواب درست از ۴۸ '
       'تا، یا ۷۵ درصد توافق با ارزیاب.\n'
       'حالا دوربین دستگاه دوم را خاموش کنیم و به همه برچسب «سالم» بزنیم. از ۴۸ جواب، ۴۲ تا درست درمی‌آید. شد ۸۷٫۵ '
       'درصد! هر ۶ پسته‌ی معیوب از جلوی دوربین رد شدند.\n'
       'اگر می‌خواهیم هر ۶ پسته‌ی معیوب را بگیریم و فرصت بازبینی ۱۸ پسته را داریم، دستگاه اول را انتخاب '
       'می‌کنیم. آن ۱۲ پسته‌ی سالم را هم با دست به جمع بقیه برمی‌گردانیم.\n'
       '## دو عدد ۳۰ در کارنامه‌ی رفسنجان\n'
       'حالا برگردیم به گزارش اولیه‌ی عباس‌زاده و همکارانش در سال ۲۰۱۹. آن‌ها ۳۰۵ عکس داشتند. در شکل ۱۱ '
       'مقاله، از ۲۱۴ عکس پسته‌ی معیوب، ۳۰ عکس در گروه سالم‌ها افتاده است. از ۹۱ عکس پسته‌ی سالم هم ۳۰ '
       'عکس به اشتباه به گروه معیوب‌ها رفته است.\n'
       'یعنی ماشین با عکس‌های خاکستری ۲۴۵ جواب درست داده بود، حدود ۸۰٫۳ درصد. اما به آن دو عدد ۳۰ نگاه کنید. ماشین '
       'حدود یک‌سوم سالم‌ها را بی‌دلیل کنار گذاشته و تقریباً یک‌هفتم معیوب‌ها را ندیده بود. '
       'تعداد اشتباه‌ها برابر بود. سهمشان در هر گروه چقدر فرق داشت!\n'
       '## یک بار هم شما رنگ را بگیرید\n'
       'همین امروز از عکس اول درس روی گوشی‌تان یک کپی بگیرید. در ویرایشگر، اشباع رنگ را به صفر برسانید. با انگشت '
       'مسیر شکاف یک پسته را دنبال کنید. کجا هنوز لبه را می‌بینید و کجا برای پیدا کردنش دلتان رنگ می‌خواهد؟\n'
       '##! چه برداشتی کنیم\n'
       'شکاف پوست هم گاهی تیره دیده می‌شود.\n'
       'ماشین با بازسازی عکس سرنخ پیدا کرد.\n'
       'درصد توافق می‌تواند گولمان بزند.\n'
       'دستگاه دوم هر شش پسته‌ی معیوب را از دست داد.\n'
       'دستگاه اول دوازده پسته‌ی سالم را بی‌دلیل کنار گذاشت.',
 'quiz': [{'q': ['What did Abbaszadeh’s team do before the network saw the pictures?',
                 'گروه عباس‌زاده پیش از دادن عکس‌ها به شبکه چه کرد؟'],
           'options': [['They cropped the pictures to show only the kernels.',
                        'عکس‌ها را بریدند تا فقط مغز پسته دیده شود.'],
                       ['They converted the colour pictures to greyscale.', 'عکس‌ها را به طیف خاکستری تبدیل کردند.'],
                       ['They outlined each stain on the colour pictures.',
                        'دور هر لکه روی عکس‌های رنگی خط کشیدند.']],
           'note': ['Figure 6 shows the same pistachios in colour and in shades of grey. The network received the '
                    'greyscale versions.',
                    'شکل ۶ مقاله هر پسته را در دو حالت رنگی و خاکستری نشان می‌دهد. گروه، نسخه‌ی خاکستری را به '
                    'شبکه داد.'],
           'answer': 1},
          {'q': ['Which entry in a photo record is the class label?', 'در مشخصات یک عکس، کدام مورد نقش برچسب را دارد؟'],
           'options': [['The brightness at the centre of the shell.', 'میزان روشنایی در مرکز پوست پسته'],
                       ['The length of the gap in the shell.', 'اندازه‌ی شکاف روی پوست پسته'],
                       ['The grade “defective” beside the photo.', 'واژه‌ی «معیوب» در کنار عکس پسته']],
           'note': ['Brightness and length describe what we see. The label names the group the photo belongs to.',
                    'روشنایی و طول، ویژگی‌های تصویرند. برچسب می‌گوید عکس در کدام گروه قرار می‌گیرد.'],
           'answer': 2},
          {'q': ['On the hypothetical tray, what fraction of the nuts set aside by the first sorter were sound?',
                 'در مثال فرضی، چه سهمی از پسته‌هایی که دستگاه اول کنار گذاشت سالم بودند؟'],
           'options': [['12 out of 18 nuts', '۱۲ پسته از ۱۸ پسته'],
                       ['12 out of 42 nuts', '۱۲ پسته از ۴۲ پسته'],
                       ['12 out of 48 nuts', '۱۲ پسته از ۴۸ پسته']],
           'note': ['Look inside the inspection bowl. It holds 12 sound nuts and 6 defective ones, so the total is 18.',
                    'در ظرف بازبینی ۱۲ پسته‌ی سالم و ۶ پسته‌ی معیوب داریم. پس کل این گروه ۱۸ پسته است.'],
           'answer': 0},
          {'q': ['There were 30 errors in each group in the study. Which group had the higher error rate?',
                 'در پژوهش، هر گروه ۳۰ خطا داشت. سهم خطا در کدام گروه بیشتر بود؟'],
           'options': [['It was the same in both groups.', 'در هر دو گروه به یک اندازه بود.'],
                       ['It was higher among the 91 sound nuts.', 'در گروه ۹۱تایی سالم‌ها بیشتر بود.'],
                       ['It was higher among the 214 defective nuts.', 'در گروه ۲۱۴تایی معیوب‌ها بیشتر بود.']],
           'note': ['The same 30 errors take up a larger share of 91 than of 214. Equal counts can hide different rates.',
                    'برای هر گروه باید ۳۰ را بر تعداد عکس‌های همان گروه تقسیم کنیم. سهم ۳۰ از ۹۱ بیشتر از سهم ۳۰ از '
                    '۲۱۴ است.'],
           'answer': 1},
          {'q': ['Imagine a tile workshop wants fewer cracked tiles to reach the packing table. Which count should it '
                 'check first on a trial batch?',
                 'کارگاه کاشی می‌خواهد کاشی‌های ترک‌دار کمتری به میز بسته‌بندی برسد. در یک نوبت '
                 'آزمایشی فرضی، اول کدام کاشی‌ها را بشمارد؟'],
           'options': [['Sound tiles the sorter sent for review.', 'کاشی‌های سالمی که دستگاه کنار گذاشت'],
                       ['All tiles the sorter sent for review.', 'همه‌ی کاشی‌هایی که دستگاه کنار گذاشت'],
                       ['Cracked tiles the sorter let through.', 'کاشی‌های ترک‌داری که دستگاه عبور داد']],
           'note': ['Inspect the tiles that reached packing. Cracks in that group are the defects the sorter missed.',
                    'کاشی‌های روی میز بسته‌بندی را وارسی کنید. هر ترک در این گروه عیبی است که از چشم دستگاه '
                    'دور مانده است.'],
           'answer': 2}],
 'related': {'title': ['From the orchard to the model', 'از باغ پسته تا آموزش ماشین'],
             'text': ['Visit an Iranian sorting line, then explore how a model learns from examples.',
                      'اول سری به خط جداسازی پسته در ایران بزنید و بعد ببینید یک مدل چگونه از مثال‌ها یاد '
                      'می‌گیرد.'],
             'links': [['pistachio-ai.html', 'An Iranian eye on the pistachio line', 'چشم ایرانی در خط پسته'],
                       ['book-hands-on-machine-learning-with-scikit-learn-keras-and-tensorflow.html',
                        'Hands-On Machine Learning',
                        'یادگیری ماشین عملی']]},
 'photo': 151,
 'step': 51}
