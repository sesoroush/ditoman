LESSON = {'number': 52,
 'slug': 'lesson52',
 'minutes': 5,
 'badge': ['AI and technology', 'هوش مصنوعی و فناوری'],
 'title': ['Why keep some data away from a model?', 'چرا بخشی از داده را باید از مدل پنهان کرد؟'],
 'subtitle': ['The shutter clicked once. How did the same scene turn up in both training and the exam?',
              'شاتر دوربین یک بار زده شده. چطور عکس هم سر کلاس حاضر است و هم سر امتحان؟'],
 'fig': {'type': 'table',
         'title': ['The car album, a hypothetical sorting exercise', 'آلبوم خودروها، تمرین فرضی دسته‌بندی'],
         'cols': [['What you notice', 'چیزی که می‌بینید'],
                  ['Possible explanation', 'توضیح احتمالی'],
                  ['If the test needs new cars', 'برای آزمون با خودروی تازه']],
         'rows': [[['Same leaf and reflection', 'برگ و بازتاب یکسان'],
                   ['One edited shot', 'ویرایش یک عکس'],
                   ['Keep both together', 'هر دو کنار هم بمانند']],
                  [['Same dent, new angle', 'همان فرورفتگی، زاویه‌ی تازه'],
                   ['One car in two shots', 'دو نما از یک خودرو'],
                   ['Check the car’s identity', 'هویت خودرو بررسی شود']],
                  [['Same colour, different cars', 'رنگ یکسان، دو خودروی متفاوت'],
                   ['Same paint colour', 'شباهت در رنگ بدنه'],
                   ['They may go in separate sets', 'می‌توانند جدا بمانند']]]},
 'sources': [['https://www.mdpi.com/2313-433X/6/6/41', 'Barz & Denzler (2020) · Do We Train on Test Data?'],
             ['https://pub.inf-cv.uni-jena.de/pdf/barz2020train.pdf',
              'University of Jena · Image pairs and test results'],
             ['https://cvjena.github.io/cifair/', 'ciFAIR · The replacement test sets'],
             ['https://scikit-learn.org/stable/modules/cross_validation.html',
              'scikit-learn · Grouped samples and testing']],
 'source_note': ['The counts refer to CIFAR-10. The authors included near-duplicates and very similar images. The car '
                 'and tile exercises are hypothetical.',
                 'شمارش مربوط به سیفار ۱۰ است. پژوهشگران عکس‌های تقریباً تکراری و بسیار شبیه را هم شمرده‌اند. '
                 'مثال‌های خودرو و کاشی فرضی‌اند.'],
 'concepts': [['Unseen examples', 'Near-duplicates', 'Grouping by object'],
              ['نمونه‌ی دیده‌نشده', 'تصویر تقریباً تکراری', 'گروه‌بندی بر پایه‌ی شیء']],
 'objectives': [['Spot clues that two images share an origin.',
                 'Distinguish two kinds of repetition.',
                 'Choose a grouping rule for a fresh test.'],
                ['نشانه‌های منشأ مشترک دو عکس را پیدا کنید.',
                 'دو نوع تکرار در عکس‌های آزمون را از هم تشخیص دهید.',
                 'برای امتحان تازه راهی برای گروه‌بندی پیدا کنید.']],
 'en': 'At Friedrich Schiller University in Jena, Germany, Björn Barz and his colleague Joachim Denzler decided to put '
       'an image recognition exam to the test. How many pictures on the exam paper had already appeared in the machine’s '
       'practice material?\n'
       'They could have asked a computer to find identical files. Barz and Denzler wanted to look further. What if '
       'someone had changed the colours just a little?\n'
       '## Look at the corner of the shutter\n'
       'Go back to the yellow taxi at the start of the lesson. Where is the corner of the white shutter in relation to '
       'the roof of the taxi? If the photographer took a few steps forward, would the gap still look the same?\n'
       'For practice, let’s put two hypothetical pictures of another car side by side. In the first, a yellow leaf lies '
       'by the front wheel. Through the window you can see the corner of a brick wall. In the second, the paintwork '
       'looks brighter and part of the wall is outside the frame.\n'
       'How can we tell whether the photographer pressed the shutter again? If the leaf, the reflection in the glass and '
       'the shadow under the bumper line up perfectly, both pictures might come from one shot. What if the leaf has '
       'moved? It could still be the same car, but we need more evidence to decide whether the picture is a duplicate.\n'
       '## One album for practice, another for the exam\n'
       'Barz and Denzler looked at a collection called CIFAR. In the version with ten categories, a machine practises '
       'with pictures and their labels, such as “automobile”. Then it gets the exam pictures without the answers. Can it '
       'handle a fresh image?\n'
       'If the brighter version of our photograph turns up in the exam, recognising familiar scenery might lead the '
       'machine to the answer. All we see from the outside is a correct response. Would it recognise the car on a '
       'different street with a different wall?\n'
       'For each test picture the researchers found its closest match among the practice images. Then a person took a '
       'look. The reviewer could even inspect a third picture that showed just the differences between the pair.\n'
       '[[fig]]\n'
       '## Where do the 39 pictures belong?\n'
       'In their 2020 paper, the Jena researchers reported that 286 of the 10,000 test pictures had counterparts in the '
       'practice material. Another 39 were duplicates within the test itself. Why count the two separately?\n'
       'Suppose a teacher sets a fresh question several times on one exam. You haven’t seen the answer in advance, but '
       'knowing it earns you marks several times over. That’s the second problem. Add the two groups together and say '
       'the machine saw them all during practice and you’ve told the wrong story.\n'
       '## This time they changed the pictures\n'
       'Barz and Denzler left the practice pictures alone. They chose fresh images to replace 325 duplicates and tested '
       'the models again. The models they tested made more mistakes. Now the exam gave a better idea of what happens '
       'when the scene changes.\n'
       'Today, look in your phone gallery for a burst of pictures of one scene. If the machine has to recognise a new '
       'location in the exam, which photos should stay together? Give each scene a name and keep all pictures with the '
       'same name together.\n'
       'Now try that idea in a hypothetical tile workshop in Isfahan. If tomorrow’s task is to find cracks on a new '
       'tile, keep pictures of the front and back of each tile in the same group. This time it’s the tile itself that '
       'needs to be new to the machine.\n'
       '##! What to take away\n'
       'Two different files can come from one photograph.\n'
       'Familiar scenery can give the answer away.\n'
       'Repeating an exam question gives it extra weight.\n'
       'The aim of the test determines what stays together.\n'
       'A lower score can tell us more about learning.',
 'fa': 'بیورن بارتس در دانشگاه فریدریش شیلر شهر ینا در آلمان، با همکارش یوآخیم دنتسلر تصمیم گرفت از امتحان تشخیص تصویر، '
       'امتحان بگیرد. آن‌ها می‌خواستند بدانند چند عکس از برگه‌ی امتحان، قبلاً لابه‌لای '
       'تمرین‌های ماشین بوده است.\n'
       'می‌شد جست‌وجو را به فایل‌های کاملاً یکسان محدود کرد. اما بارتس و دنتسلر به این راه قانع نشدند. '
       'اگر کسی فقط رنگ عکس را کمی عوض کرده باشد، تکلیف چیست؟\n'
       '## گوشه‌ی کرکره را نگاه کنید\n'
       'به عکس تاکسی زرد اول درس برگردید. گوشه‌ی کرکره‌ی سفید نسبت به سقف تاکسی کجاست؟ حالا تصور کنید عکاس چند '
       'قدم جلوتر رفته باشد. باز هم این دو نشانه همین‌قدر از هم فاصله دارند؟\n'
       'برای تمرین، دو عکس فرضی از یک خودروی دیگر را کنار هم بگذاریم. در اولی، کنار چرخ جلو برگ زردی افتاده و از پشت '
       'شیشه می‌شود گوشه‌ی یک دیوار آجری را دید. در دومی، بدنه روشن‌تر است و بخشی از دیوار بیرون قاب '
       'مانده.\n'
       'از کجا بفهمیم عکاس دوباره دکمه را زده؟ اگر جای برگ، بازتاب شیشه و سایه‌ی زیر سپر درست روی هم بیفتد، احتمال '
       'دارد هر دو از یک عکس آمده باشند. حالا اگر جای برگ عوض شده باشد چطور؟ هنوز ممکن است همان خودرو باشد، ولی برای '
       'تشخیص تکراری بودن عکس به شاهد بیشتری نیاز داریم.\n'
       '## یک آلبوم برای تمرین، یکی برای امتحان\n'
       'بارتس و دنتسلر سراغ مجموعه‌ای به نام سیفار رفتند. در نسخه‌ی ده‌گروهی آن، ماشین با دیدن عکس و اسم '
       'گروهش، مثلاً «خودرو»، تمرین می‌کند. بعد عکس‌های امتحان را بی‌جواب جلوش می‌گذارند تا معلوم '
       'شود از پس تصویر تازه هم برمی‌آید یا نه.\n'
       'اگر نسخه‌ی روشن‌تر همان عکس سر امتحان ظاهر شود، ماشین شاید با شناختن منظره‌ی آشنا به جواب برسد. '
       'ما از بیرون فقط یک جواب درست می‌بینیم. معلوم نیست ماشین در خیابانی دیگر، با دیواری دیگر، باز هم خودرو را '
       'می‌شناسد.\n'
       'پژوهشگران برای هر عکس امتحان، شبیه‌ترین تصویر را از میان تمرین‌ها پیدا کردند. بعد نوبت چشم انسان بود. '
       'کسی که جفت‌ها را می‌دید، حتی می‌توانست تصویر سومی را ببیند که فقط فرق آن دو را نشان می‌داد.\n'
       '[[fig]]\n'
       '## سی‌ونه عکس را کجا حساب کنیم؟\n'
       'در مقاله‌ی سال ۲۰۲۰ گروه ینا، از ۱۰ هزار عکس امتحان، ۲۸۶ عکس همتایی در تمرین‌ها داشتند. ۳۹ مورد دیگر '
       'داخل خود امتحان تکراری بودند. چرا این دو را جدا شمرده‌اند؟\n'
       'فرض کنید معلم یک سؤال تازه را چند بار در امتحان آورده باشد. جوابش از قبل لو نرفته، ولی بلد بودن همان سؤال چند '
       'بار برایتان نمره می‌آورد. این گرفتاری دوم است. اگر هر دو دسته را روی هم بریزیم و بگوییم ماشین قبلاً همه را '
       'دیده، ماجرا را اشتباه تعریف کرده‌ایم.\n'
       '## این بار عکس‌ها عوض شدند\n'
       'بارتس و دنتسلر عکس‌های تمرین را دست‌نخورده گذاشتند. به جای ۳۲۵ مورد تکراری، عکس‌های تازه انتخاب '
       'کردند و دوباره از ماشین‌ها امتحان گرفتند. خطای مدل‌هایی که سنجیده بودند بالا رفت. حالا برگه‌ی '
       'امتحان بهتر نشان می‌داد وقتی صحنه عوض می‌شود چه اتفاقی می‌افتد.\n'
       'امروز در گالری گوشی‌تان چند عکس پشت سر هم از یک صحنه پیدا کنید. اگر قرار است ماشین در امتحان جای '
       'تازه‌ای را بشناسد، کدام عکس‌ها را باید کنار هم نگه دارید؟ به هر صحنه اسمی بدهید و همه‌ی '
       'عکس‌های هم‌نام را یکجا بگذارید.\n'
       'حالا همین کار را در یک کارگاه فرضی کاشی در اصفهان تصور کنید. اگر قرار است فردا ترک روی کاشی تازه را پیدا کنیم، '
       'بهتر است عکس پشت و روی یک کاشی در یک گروه بماند. این بار خود کاشی است که باید برای ماشین تازگی داشته باشد.\n'
       '##! چه برداشتی کنیم\n'
       'دو فایل متفاوت می‌توانند از یک عکس آمده باشند.\n'
       'صحنه‌ی آشنا گاهی جواب را لو می‌دهد.\n'
       'تکرار در امتحان به یک سؤال وزن بیشتری می‌دهد.\n'
       'هدف امتحان مشخص می‌کند چه چیزهایی کنار هم بمانند.\n'
       'نمره‌ی کمتر گاهی تصویر دقیق‌تری از یادگیری می‌دهد.',
 'quiz': [{'q': ['What stayed the same when the Jena team changed the exam?',
                 'گروه ینا موقع عوض کردن امتحان چه چیزی را دست‌نخورده گذاشت؟'],
           'options': [['The pictures used for practice', 'عکس‌های مورد استفاده در تمرین'],
                       ['The scenes repeated in the exam', 'صحنه‌های تکراری در امتحان'],
                       ['The error rates of the models', 'میزان خطای مدل‌های گوناگون']],
           'note': ['They replaced pictures in the test set while keeping the training material.',
                    'پژوهشگران عکس‌های جایگزین را به مجموعه‌ی امتحان بردند و تمرین‌ها را نگه داشتند.'],
           'answer': 0},
          {'q': ['A new picture appears twice on the test. What is the concern?',
                 'یک عکس تازه دو بار در امتحان آمده است. چه اشکالی دارد؟'],
           'options': [['It makes the image harder to identify.', 'تشخیص تصویر برای مدل سخت‌تر می‌شود.'],
                       ['It gives the machine a practice answer.', 'جواب یکی از تمرین‌ها به ماشین می‌رسد.'],
                       ['It gives one scene extra influence.', 'یک صحنه سهم بیشتری در نمره پیدا می‌کند.']],
           'note': ['A single success or failure can count twice, even if the image was absent from training.',
                    'حتی اگر عکس در تمرین نباشد، موفقیت یا اشتباه در تشخیص آن دو بار حساب می‌شود.'],
           'answer': 2},
          {'q': ['What share of the 10,000 test images had a match in training?',
                 'چه سهمی از ۱۰ هزار عکس امتحان، در تمرین‌ها همتا داشت؟'],
           'options': [['3.25%', '۳٫۲۵ درصد'], ['2.86%', '۲٫۸۶ درصد'], ['0.39%', '۰٫۳۹ درصد']],
           'note': ['Divide 286 by 10,000 and multiply by 100. The other 39 were repeats within the exam.',
                    '۲۸۶ را بر ۱۰ هزار تقسیم و در صد ضرب می‌کنیم. آن ۳۹ مورد فقط در خود امتحان تکرار شده بودند.'],
           'answer': 1},
          {'q': ['A program found no identical files. What could it have missed?',
                 'برنامه هیچ فایل کاملاً یکسانی پیدا نکرد. چه چیزی ممکن است از چشمش افتاده باشد؟'],
           'options': [['An edited crop of the original photo', 'برش ویرایش‌شده‌ی همان عکس اصلی'],
                       ['A second untouched copy of the file', 'کپی دست‌نخورده‌ی همان فایل اصلی'],
                       ['A renamed file with identical contents', 'همان فایل با نام تازه و محتوای قبلی']],
           'note': ['Changing the frame alters the image data. Renaming a file leaves its contents intact.',
                    'با برش، داده‌ی تصویر تغییر می‌کند. عوض کردن نام، محتوای فایل را تغییر نمی‌دهد.'],
           'answer': 0},
          {'q': ['A fruit sorter must work in unfamiliar orchards. How would you split the photos?',
                 'دستگاه میوه‌چین باید در باغ‌های تازه کار کند. عکس‌ها را چطور تقسیم می‌کنید؟'],
           'options': [['Keep photos of each branch together.', 'عکس‌های هر شاخه را کنار هم می‌گذاریم.'],
                       ['Keep photos of each tree together.', 'عکس‌های هر درخت را کنار هم می‌گذاریم.'],
                       ['Keep photos of each orchard together.', 'عکس‌های هر باغ را کنار هم می‌گذاریم.']],
           'note': ['Grouping by branch or tree can still put the same orchard on both sides of the test.',
                    'با جداسازی شاخه‌ها یا درخت‌ها، هنوز ممکن است یک باغ هم در تمرین باشد و هم در امتحان.'],
           'answer': 2}],
 'related': {'title': ['What counts as new?', 'تازگی را چطور بسنجیم؟'],
             'text': ['Try the same question with a pistachio or a speaker the program has never encountered.',
                      'این پرسش را درباره‌ی پسته‌ای تازه یا صدای کسی که برنامه تا به حال نشنیده، دنبال کنید.'],
             'links': [['lesson51.html',
                        'How does a machine learn to sort pistachios?',
                        'ماشین چطور پسته‌ی معیوب را تشخیص می‌دهد؟'],
                       ['lesson58.html',
                        'Does voice recognition work equally well for everyone?',
                        'تشخیص گفتار فارسی برای همه یکسان کار می‌کند؟']]},
 'photo': 152,
 'step': 52}
