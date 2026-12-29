LESSON = {'number': 98,
 'slug': 'lesson98',
 'minutes': 6,
 'badge': ['Life skills and digital literacy', 'مهارت\u200cهای زندگی و سواد دیجیتال'],
 'title': ['Can your colleague reproduce the result?', 'همکارتان می\u200cتواند نتیجه را بازسازی کند؟'],
 'subtitle': ['Kiana shares a checkable calculation method.',
              'کیانا روش قابل بررسی محاسبه را به اشتراک می\u200cگذارد.'],
 'fig': {'type': 'table',
         'title': ['Hypothetical packaging comparison', 'مقایسه\u200cی فرضی بسته\u200cبندی'],
         'cols': [['Period', 'بازه'],
                  ['Mass (kg)', 'وزن (کیلوگرم)'],
                  ['Shipments', 'سفارش ارسال\u200cشده'],
                  ['kg per shipment', 'کیلوگرم بر سفارش']],
         'rows': [[['First', 'اول'], ['24', '۲۴'], ['12', '۱۲'], ['2', '۲']],
                  [['Second', 'دوم'], ['18', '۱۸'], ['12', '۱۲'], ['1.5', '۱٫۵']]]},
 'sources': [['https://www.nist.gov/publications/interlaboratory-study-assessing-repeatability-and-reproducibility-data-generated',
              'Tondare et al., NIST 2024 interlaboratory study, Abstract']],
 'source_note': ['Lesson 98: narrative data are hypothetical; the cited primary source is separate.',
                 'درس 98: اعداد داستان فرضی هستند؛ منبع اصلی جداگانه مشخص شده است.'],
 'concepts': [['Reproducibility', 'Inputs', 'Method'], ['بازتولیدپذیری', 'ورودی', 'روش']],
 'objectives': [['Explain reproducibility in context.',
                 'Apply inputs to a new example.',
                 'Evaluate a decision using method.'],
                ['مفهوم بازتولیدپذیری را در متن داستان توضیح دهید.',
                 'از ورودی در یک مثال تازه استفاده کنید.',
                 'یک تصمیم را با توجه به روش ارزیابی کنید.']],
 'en': '## A number nobody can reproduce\n'
       'At a fictional tile showroom in Kashan, Kiana prepares a report comparing the amount of packaging '
       'material used per shipment. Her colleague asks how the displayed saving was calculated. Kiana '
       'realises that her spreadsheet contains a final number but does not show which rows were excluded or '
       'which units were used. She must decide whether to circulate the report immediately or prepare enough '
       'information for a colleague to check the result. All data in the showroom story are hypothetical.\n'
       '## The recipe behind a result\n'
       'Reproducibility means that another person can obtain the same result using the described data and '
       'methods under the stated conditions. This is not a guarantee that the data are correct or that the '
       'conclusion applies everywhere. It means the path to the number can be followed and checked. A '
       'calculation should make its inputs, definitions, transformations and exclusions visible. If software '
       'performs the calculation, the relevant version, formula or procedure may be needed.\n'
       'A related idea is repeatability: obtaining consistent results when a measurement is repeated under '
       'defined similar conditions. Reproducing a spreadsheet calculation differs from repeating a physical '
       'experiment. The required documentation depends on the type of task.\n'
       '## Rebuilding the calculation\n'
       'Kiana creates a clean hypothetical example. The completed shipments in one period used 24 kilograms '
       'of packaging across 12 shipments. In a second hypothetical period, 18 kilograms were used across 12 '
       'shipments. The two averages are 2 and 1.5 kilograms per shipment. The percentage reduction is (2 − '
       '1.5) divided by 2, multiplied by 100, or 25 percent.\n'
       '[[fig]]\n'
       'She saves the input records, defines a completed shipment and makes it clear that partially packed '
       'orders are excluded from both the numerator and denominator. She records the units, date range and '
       'formula. For authorised internal collaborators she provides the relevant data without exposing '
       'customer names or other unnecessary information. Her colleague recalculates the result independently '
       'and confirms the arithmetic. They can now discuss whether the measurement covers comparable '
       'shipments.\n'
       '## A laboratory study\n'
       'Vipin Tondare and colleagues reported in a 2024 NIST interlaboratory study that thirteen '
       'laboratories participated in an investigation of repeatability and reproducibility for data from '
       'rotating-drum powder rheometers. The study involved three types of alloy powder. These numbers '
       'describe the participating laboratories and tested material groups, not a required sample size for '
       'every experiment. Their work illustrates why differences between materials, test conditions and '
       'participants need to be identified explicitly in measurement studies.\n'
       'A frequent mistake is to assume that a screenshot of a result is enough evidence of the method. A '
       'screenshot cannot normally show every operation that produced the result.\n'
       '## Making the report useful\n'
       'Kiana sends the report with a short methods note and the permitted input file, while documenting '
       'which information is restricted. Her colleague can calculate the numbers again and raise meaningful '
       'questions about the original assumptions. Today, make a small hypothetical table with three item '
       'weights of 2, 4 and 6 kilograms. Write the formula and result for their average, which is 4 '
       'kilograms. Ask a friend to calculate it from the table without seeing your answer, or do the check '
       'yourself later. Note any ambiguity they encounter. Kiana learns that a reproducible number is easier '
       'to improve, not merely easier to defend.\n'
       '##! What to take away\n'
       'Reproducibility requires accessible methods and inputs.\n'
       'Consistent arithmetic does not guarantee correct data.\n'
       'Exclusions and units should be explicit.\n'
       'Private information can remain protected.\n'
       'Transparent methods enable useful criticism.',
 'fa': '## عددی که کسی نمی\u200cتواند دوباره حساب کند\n'
       'کیانا در نمایشگاه خیالی کاشی در کاشان گزارشی درباره\u200cی مقایسه\u200cی مقدار مواد بسته\u200cبندی '
       'مصرفی برای هر سفارش ارسال\u200cشده تهیه می\u200cکند. همکارش می\u200cپرسد عدد صرفه\u200cجویی روی '
       'گزارش چگونه حساب شده است. کیانا متوجه می\u200cشود فایل محاسباتی او عدد نهایی دارد، ولی معلوم نیست '
       'کدام ردیف\u200cها کنار گذاشته شده\u200cاند یا از چه واحدی استفاده کرده است. او باید تصمیم بگیرد '
       'گزارش را همین حالا منتشر کند یا اطلاعات کافی آماده کند تا همکار بتواند نتیجه را بررسی کند. '
       'همه\u200cی داده\u200cهای داستان نمایشگاه فرضی\u200cاند.\n'
       '## دستور محاسبه\u200cی پشت یک نتیجه\n'
       'بازتولیدپذیری یعنی فرد دیگری بتواند با استفاده از داده\u200cها و روش توضیح داده\u200cشده، در شرایط '
       'مشخص\u200cشده به همان نتیجه برسد. این موضوع تضمین نمی\u200cکند داده\u200cها درست هستند یا نتیجه در '
       'همه\u200cجا کاربرد دارد. مفهوم آن این است که مسیر رسیدن به عدد قابل دنبال کردن و بررسی است. در یک '
       'محاسبه باید ورودی\u200cها، تعریف\u200cها، تغییرات انجام\u200cشده و موارد کنارگذاشته\u200cشده روشن '
       'باشند. اگر نرم\u200cافزاری محاسبه را انجام می\u200cدهد، شاید نسخه\u200cی مربوط نرم\u200cافزار، فرمول '
       'یا روش کار هم لازم باشد.\n'
       'تکرارپذیری مفهوم مرتبط دیگری است؛ یعنی وقتی اندازه\u200cگیری در شرایط مشابه تعریف\u200cشده دوباره '
       'انجام می\u200cشود، نتایج سازگار به دست بیایند. بازتولید محاسبه\u200cی یک فایل با تکرار آزمایش فیزیکی '
       'متفاوت است. مدارک لازم به نوع کار وابسته\u200cاند.\n'
       '## ساختن دوباره\u200cی محاسبه\n'
       'کیانا یک مثال فرضی تمیز آماده می\u200cکند. در یک بازه برای ۱۲ سفارش ارسال\u200cشده\u200cی کامل، ۲۴ '
       'کیلوگرم مواد بسته\u200cبندی مصرف شده است. در بازه\u200cی فرضی دوم برای ۱۲ سفارش ۱۸ کیلوگرم مصرف شده '
       'است. دو میانگین برابر ۲ و ۱٫۵ کیلوگرم برای هر سفارش هستند. درصد کاهش برابر اختلاف ۲ و ۱٫۵ تقسیم بر ۲ '
       'و ضرب در ۱۰۰، یعنی ۲۵ درصد می\u200cشود.\n'
       '[[fig]]\n'
       'او داده\u200cهای ورودی را ذخیره می\u200cکند، سفارش ارسال\u200cشده\u200cی کامل را تعریف می\u200cکند و '
       'روشن می\u200cسازد سفارش\u200cهای نیمه\u200cبسته از صورت و مخرج هر دو دوره کنار گذاشته شده\u200cاند. '
       'واحدها، بازه\u200cی تاریخی و فرمول را ثبت می\u200cکند. برای همکاران داخلی مجاز، داده\u200cی مربوط را '
       'بدون افشای نام مشتریان یا اطلاعات غیرضروری دیگر فراهم می\u200cکند. همکارش محاسبه را مستقل انجام '
       'می\u200cدهد و درستی حساب را تأیید می\u200cکند. حالا می\u200cتوانند درباره\u200cی قابل مقایسه بودن '
       'سفارش\u200cها بحث کنند.\n'
       '## مطالعه\u200cای در آزمایشگاه\n'
       'ویپین تونداره و همکاران در پژوهش بین\u200cآزمایشگاهی مؤسسه\u200cی ملی استاندارد و فناوری آمریکا که '
       'در سال ۲۰۲۴ منتشر شد، گزارش کردند سیزده آزمایشگاه در بررسی تکرارپذیری و بازتولیدپذیری داده\u200cهای '
       'رئومترهای پودر با استوانه\u200cی چرخان شرکت داشتند. سه نوع پودر آلیاژ در مطالعه بررسی شدند. این '
       'اعداد درباره\u200cی آزمایشگاه\u200cهای شرکت\u200cکننده و گروه مواد آزمایش\u200cشده هستند، نه '
       'اندازه\u200cی نمونه\u200cی لازم برای هر آزمایش. پژوهش نشان می\u200cدهد چرا لازم است تفاوت میان مواد، '
       'شرایط آزمون و شرکت\u200cکنندگان در مطالعات اندازه\u200cگیری به طور روشن مشخص شوند.\n'
       'یکی از اشتباه\u200cهای رایج این است که عکس صفحه\u200cی نتیجه را برای توضیح روش کافی بدانیم. تصویر '
       'صفحه معمولاً همه\u200cی کارهایی را که به آن نتیجه رسیده\u200cاند نشان نمی\u200cدهد.\n'
       '## گزارشی که بتوان از آن استفاده کرد\n'
       'کیانا گزارش را همراه توضیح کوتاه روش و فایل ورودی مجاز می\u200cفرستد و مشخص می\u200cکند کدام اطلاعات '
       'محدودیت دسترسی دارند. همکار می\u200cتواند اعداد را دوباره حساب کند و درباره\u200cی فرض\u200cهای '
       'اولیه سؤال\u200cهای معناداری بپرسد. برای تمرین امروز جدولی فرضی از سه وزن ۲، ۴ و ۶ کیلوگرم بسازید. '
       'فرمول و نتیجه\u200cی میانگین آن\u200cها را بنویسید که ۴ کیلوگرم است. از دوستی بخواهید بدون دیدن پاسخ '
       'شما میانگین را از روی جدول حساب کند یا خودتان مدتی بعد این بررسی را انجام دهید. هر ابهامی را یادداشت '
       'کنید. کیانا یاد می\u200cگیرد عددی که می\u200cتوان آن را بازتولید کرد، فقط آسان\u200cتر دفاع '
       'نمی\u200cشود؛ بهبود آن نیز آسان\u200cتر است.\n'
       '##! چه برداشتی کنیم\n'
       'بازتولیدپذیری به داده و روش قابل دسترس نیاز دارد.\n'
       'درستی حساب تضمین\u200cکننده\u200cی درستی داده نیست.\n'
       'موارد حذف\u200cشده و واحدها باید روشن باشند.\n'
       'اطلاعات خصوصی می\u200cتوانند محافظت\u200cشده بمانند.\n'
       'روش شفاف امکان نقد مفید را فراهم می\u200cکند.',
 'quiz': [{'q': ["What was missing in Kiana's report?", 'چه چیزی در گزارش کیانا کم بود؟'],
           'options': [["The building's address", 'نشانی ساختمان'],
                       ['A company logo', 'لوگوی شرکت'],
                       ['A traceable calculation method', 'روش محاسبه\u200cی قابل پیگیری']],
           'answer': 2,
           'note': ['The exclusions and units were unclear.', 'حذف\u200cها و واحدها روشن نبودند.']},
          {'q': ['What helps reproduce a calculation?', 'چه چیزی به بازتولید محاسبه کمک می\u200cکند؟'],
           'options': [['Inputs and formulas', 'ورودی\u200cها و فرمول\u200cها'],
                       ['Only the screenshot', 'فقط عکس صفحه'],
                       ['Only the conclusion', 'فقط نتیجه']],
           'answer': 0,
           'note': ['The method and inputs reveal the path.', 'روش و ورودی مسیر را نشان می\u200cدهند.']},
          {'q': ['What is the average weight of 3, 6, 9 kg?', 'میانگین ۳، ۶ و ۹ کیلوگرم چقدر است؟'],
           'options': [['3 kg', '۳ کیلوگرم'], ['6 kg', '۶ کیلوگرم'], ['9 kg', '۹ کیلوگرم']],
           'answer': 1,
           'note': ['The total 18 divided by 3 is 6.', 'جمع ۱۸ تقسیم بر ۳ برابر ۶ است.']},
          {'q': ['Which claim is mistaken?', 'کدام ادعا اشتباه است؟'],
           'options': [['Units should be recorded.', 'واحدها باید ثبت شوند.'],
                       ['Exclusions should be explained.', 'حذف\u200cها باید توضیح داده شوند.'],
                       ['Matching arithmetic proves all data correct.',
                        'محاسبه\u200cی یکسان درستی همه\u200cی داده\u200cها را ثابت می\u200cکند.']],
           'answer': 2,
           'note': ['Reproducibility does not establish data validity.',
                    'بازتولیدپذیری اعتبار داده را ثابت نمی\u200cکند.']},
          {'q': ['What may be shared for authorised checking?', 'برای بررسی مجاز چه چیزی قابل اشتراک است؟'],
           'options': [['Relevant de-identified data and method', 'داده\u200cی مرتبط بدون هویت و روش'],
                       ['Unnecessary customer identities', 'هویت غیرضروری مشتریان'],
                       ['Private credentials', 'اطلاعات خصوصی ورود']],
           'answer': 0,
           'note': ['Share what is necessary and permitted.', 'اطلاعات لازم و مجاز را ارائه کنید.']}],
 'related': {'title': ['Related lessons', 'درس\u200cهای مرتبط'],
             'text': ['Connect these ideas.', 'این مفهوم\u200cها را به هم پیوند دهید.'],
             'links': [['lesson97.html',
                        'Does a channel poll represent the whole city?',
                        'نظرسنجی یک کانال نظر کل شهر است؟'],
                       ['lesson99.html',
                        'How much time does the cheaper route take?',
                        'مسیر ارزان\u200cتر چقدر وقت می\u200cگیرد؟']]},
 'photo': 198,
 'step': 98}
