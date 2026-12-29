LESSON = {'number': 95,
 'slug': 'lesson95',
 'minutes': 6,
 'badge': ['Life skills and digital literacy', 'مهارت\u200cهای زندگی و سواد دیجیتال'],
 'title': ['Can the backup actually be restored?', 'نسخه\u200cی پشتیبان واقعاً باز می\u200cشود؟'],
 'subtitle': ['Yalda checks a sample restore safely.',
              'یلدا نمونه\u200cی بازیابی را به روش ایمن بررسی می\u200cکند.'],
 'fig': {'type': 'table',
         'title': ['Hypothetical restoration sample', 'نمونه\u200cی فرضی بازیابی'],
         'cols': [['Sample', 'نمونه'], ['Observed result', 'نتیجه\u200cی مشاهده']],
         'rows': [[['Files 1–4', 'فایل\u200cهای ۱ تا ۴'], ['Opened and checked', 'باز و بررسی شدند']],
                  [['File 5', 'فایل ۵'], ['Reference missing', 'فایل مرجع مفقود']],
                  [['Total', 'مجموع'], ['4 of 5 verified', '۴ از ۵ تأیید شد']]]},
 'sources': [['https://www.verizon.com/about/news/2024-data-breach-investigations-report-vulnerability-exploitation-boom',
              'Verizon 2024 DBIR release, opening findings, incidents and confirmed breaches']],
 'source_note': ['Lesson 95: narrative data are hypothetical; the cited primary source is separate.',
                 'درس 95: اعداد داستان فرضی هستند؛ منبع اصلی جداگانه مشخص شده است.'],
 'concepts': [['Backup', 'Restore', 'Version'], ['پشتیبان', 'بازیابی', 'نسخه']],
 'objectives': [['Explain backup in context.',
                 'Apply restore to a new example.',
                 'Evaluate a decision using version.'],
                ['مفهوم پشتیبان را در متن داستان توضیح دهید.',
                 'از بازیابی در یک مثال تازه استفاده کنید.',
                 'یک تصمیم را با توجه به نسخه ارزیابی کنید.']],
 'en': '## The backup that nobody had opened\n'
       'At a fictional architecture office in Tabriz, Yalda sees a green checkmark on the backup dashboard. '
       'The manager wants to delete a folder of earlier drawing revisions to free up space. Before they do '
       'so, Yalda asks whether the saved copies have ever been restored and opened. The manager agrees to '
       'postpone the deletion while the authorised technical team checks a harmless sample in a separate '
       'location. No actual office data or equipment is involved in this story.\n'
       '## A copy is not yet a recovery\n'
       'A backup is intended to provide an earlier copy of information if something goes wrong with the '
       'working copy. A synchronised folder is useful for sharing and keeping devices current, but '
       'synchronisation can also propagate accidental changes or deletions. The exact behaviour depends on '
       'the service and its version retention rules. A backup should have a defined recovery method and '
       'retention policy, not just a reassuring icon.\n'
       'A backup job can finish successfully while a file is incomplete, a required dependency is missing, '
       'or restoration permissions are unavailable. A file that opens may still be the wrong version. For a '
       'project involving multiple files, successful recovery may require more than opening one document. '
       'The appropriate checks depend on the information and the business service it supports.\n'
       '## A small controlled restore\n'
       "Yalda's fictional team chooses five non-sensitive sample files from a hypothetical backup. The "
       'authorised technician restores them to a separate test location, without replacing the active '
       'originals. Four open as expected. One drawing opens but is missing an associated reference file, so '
       'the complete drawing cannot be checked. The team records four successful samples out of five, or 80 '
       'percent in this hypothetical test.\n'
       '[[fig]]\n'
       'This is not proof that exactly 80 percent of the whole backup is recoverable. The sample is small '
       'and deliberately chosen. It demonstrates that a completed backup job and a verified restoration are '
       'different outcomes. The team records the chosen files, their versions, expected content, checks '
       'performed and observed problems.\n'
       '## What incident records tell us\n'
       "Verizon's 2024 Data Breach Investigations Report analysed 30,458 security incidents and 10,626 "
       'confirmed breaches in its dataset. These figures describe incidents included in a research '
       "collection; they are not a count of lost backups and do not estimate the architecture office's risk. "
       'A disruption can have many causes, including ordinary mistakes or equipment failure. Preparing a '
       'recovery procedure remains useful even when there is no malicious activity.\n'
       "A common mistake is to treat backup existence as evidence that the recovery time will meet a team's "
       'needs. Recovery also depends on the size of the data, available equipment, permissions and the '
       'actual restore process.\n'
       '## A new acceptance test\n'
       'Yalda and the manager agree to keep the existing originals while the technician corrects the missing '
       'reference and performs another authorised sample restore. The office adds a periodic review of '
       'important project types and documented recovery times. Today, use a small file you created yourself, '
       'for example a drawing or text document, and make a separate authorised copy. Open that copy and '
       'verify its contents without deleting or overwriting the original. Record the date and result. For '
       "organisational files, follow the administrator's procedures instead of experimenting on shared data. "
       "Yalda's office now has evidence of what was tested and a clear reason not to delete the earlier "
       'revisions yet.\n'
       '##! What to take away\n'
       'Backup completion is not restoration proof.\n'
       'Synchronisation may propagate unwanted changes.\n'
       'Recovery tests should preserve active originals.\n'
       'Small tests cannot guarantee every file.\n'
       'Versions and dependencies matter during recovery.',
 'fa': '## نسخه\u200cای که هیچ\u200cکس باز نکرده بود\n'
       'یلدا در دفتر معماری خیالی در تبریز علامت سبز موفقیت را روی صفحه\u200cی گزارش پشتیبان\u200cگیری '
       'می\u200cبیند. مدیر می\u200cخواهد برای آزاد کردن فضا پوشه\u200cای از نسخه\u200cهای قبلی نقشه\u200cها '
       'را پاک کند. یلدا قبل از این کار می\u200cپرسد آیا تا به حال نسخه\u200cهای ذخیره\u200cشده را بازیابی و '
       'باز کرده\u200cاند یا نه. مدیر موافقت می\u200cکند حذف را عقب بیندازد تا گروه فنی مجاز، یک '
       'نمونه\u200cی بی\u200cخطر را در محلی جداگانه بررسی کند. هیچ داده یا تجهیز واقعی دفتر در این داستان '
       'دخیل نیست.\n'
       '## کپی داشتن هنوز بازیابی نیست\n'
       'نسخه\u200cی پشتیبان برای این تهیه می\u200cشود که اگر مشکلی برای نسخه\u200cی کاری ایجاد شد، '
       'نسخه\u200cای قبلی از اطلاعات در دسترس باشد. پوشه\u200cی همگام\u200cشده برای اشتراک فایل و '
       'به\u200cروز نگه داشتن دستگاه\u200cها مفید است، اما ممکن است تغییر یا حذف اشتباهی را نیز به محل دیگر '
       'منتقل کند. رفتار دقیق به خدمت مورد استفاده و مدت نگهداری نسخه\u200cهای قبلی بستگی دارد. نسخه\u200cی '
       'پشتیبان باید روش بازیابی و رویه\u200cی مشخص نگهداری داشته باشد، نه فقط نمادی که خیال ما را راحت '
       'کند.\n'
       'ممکن است عملیات پشتیبان\u200cگیری با موفقیت پایان یابد اما فایلی ناقص باشد، یکی از فایل\u200cهای '
       'وابسته وجود نداشته باشد یا مجوز لازم برای بازیابی در دسترس نباشد. حتی فایلی که باز می\u200cشود شاید '
       'نسخه\u200cی نادرستی باشد. برای پروژه\u200cای با چند فایل، بازیابی موفق ممکن است به بیش از باز کردن '
       'یک سند نیاز داشته باشد. بررسی مناسب به نوع اطلاعات و خدمتی که از آن استفاده می\u200cکند وابسته است.\n'
       '## بازیابی کوچک در شرایط کنترل\u200cشده\n'
       'گروه خیالی یلدا پنج فایل نمونه\u200cی غیرحساس را از پشتیبان فرضی انتخاب می\u200cکند. متخصص مجاز '
       'آن\u200cها را در محل آزمایش جداگانه بازیابی می\u200cکند، بدون اینکه نسخه\u200cهای اصلی فعال را '
       'جایگزین کند. چهار فایل مطابق انتظار باز می\u200cشوند. یک نقشه باز می\u200cشود اما فایل مرجع '
       'وابسته\u200cی آن موجود نیست، پس نقشه\u200cی کامل قابل بررسی نیست. گروه در این آزمون فرضی چهار '
       'نمونه\u200cی موفق از پنج، یعنی ۸۰ درصد را ثبت می\u200cکند.\n'
       '[[fig]]\n'
       'این نتیجه ثابت نمی\u200cکند دقیقاً ۸۰ درصد کل نسخه\u200cی پشتیبان قابل بازیابی است. نمونه کوچک است و '
       'به شکل هدفمند انتخاب شده است. آنچه نشان می\u200cدهد این است که اتمام عملیات پشتیبان\u200cگیری با '
       'تأیید بازیابی دو نتیجه\u200cی متفاوت هستند. گروه نام فایل\u200cهای انتخابی، نسخه\u200cها، محتوای '
       'مورد انتظار، بررسی\u200cهای انجام\u200cشده و مشکلات مشاهده\u200cشده را ثبت می\u200cکند.\n'
       '## گزارش\u200cهای رخداد چه می\u200cگویند؟\n'
       'گزارش بررسی نقض داده\u200cی شرکت ورایزون در سال ۲۰۲۴، تعداد ۳۰٬۴۵۸ رخداد امنیتی و ۱۰٬۶۲۶ مورد '
       'تأییدشده\u200cی نقض داده را در مجموعه\u200cداده\u200cی خود تحلیل کرد. این عددها مربوط به رخدادهای '
       'موجود در یک مجموعه\u200cی پژوهشی\u200cاند؛ نه تعداد نسخه\u200cهای پشتیبان ازدست\u200cرفته و نه '
       'برآورد ریسک دفتر معماری. اختلال می\u200cتواند علت\u200cهای گوناگون از جمله اشتباه معمول انسانی یا '
       'خرابی تجهیزات داشته باشد. آماده کردن روش بازیابی حتی در نبود فعالیت مخرب نیز مفید است.\n'
       'اشتباه رایج آن است که وجود پشتیبان را تضمینی برای بازیابی در مدت زمان مورد نیاز گروه بدانیم. زمان '
       'بازیابی به حجم اطلاعات، تجهیزات موجود، مجوزها و روند واقعی بازگرداندن اطلاعات هم بستگی دارد.\n'
       '## آزمون تازه\u200cی پذیرش\n'
       'یلدا و مدیر توافق می\u200cکنند نسخه\u200cهای اصلی فعلی را نگه دارند تا متخصص مشکل فایل مرجع را حل '
       'کند و نمونه\u200cی مجاز دیگری را بازیابی کند. دفتر بررسی دوره\u200cای نوع\u200cهای مهم پروژه و ثبت '
       'مدت بازیابی را به روش کاری اضافه می\u200cکند. برای تمرین امروز از یک فایل کوچک که خودتان '
       'ساخته\u200cاید، مانند نقاشی یا سند متنی، کپی مجاز جداگانه\u200cای تهیه کنید. کپی را باز کنید و محتوا '
       'را بدون حذف یا جایگزین کردن نسخه\u200cی اصلی بررسی کنید. تاریخ و نتیجه را ثبت کنید. برای '
       'فایل\u200cهای سازمانی به جای آزمایش روی داده\u200cی مشترک، از دستورالعمل مدیر سامانه پیروی کنید. '
       'دفتر یلدا حالا مدرکی از بررسی انجام\u200cشده و دلیلی روشن برای حذف نکردن نسخه\u200cهای قبلی دارد.\n'
       '##! چه برداشتی کنیم\n'
       'پایان پشتیبان\u200cگیری اثبات بازیابی نیست.\n'
       'همگام\u200cسازی می\u200cتواند تغییر ناخواسته را منتقل کند.\n'
       'آزمون بازیابی باید نسخه\u200cهای فعال را حفظ کند.\n'
       'آزمون کوچک تمام فایل\u200cها را تضمین نمی\u200cکند.\n'
       'نسخه و فایل\u200cهای وابسته در بازیابی مهم\u200cاند.',
 'quiz': [{'q': ['Why did Yalda postpone deletion?', 'یلدا چرا حذف را عقب انداخت؟'],
           'options': [['Storage was unlimited.', 'فضا نامحدود بود.'],
                       ['Recovery had not been tested.', 'بازیابی آزمایش نشده بود.'],
                       ['The office had closed.', 'دفتر تعطیل شده بود.']],
           'answer': 1,
           'note': ['A backup needs a verified restore.', 'پشتیبان به بازیابی تأییدشده نیاز دارد.']},
          {'q': ['What is different from a backup?', 'کدام مورد لزوماً پشتیبان نیست؟'],
           'options': [['An archived version', 'نسخه\u200cی بایگانی\u200cشده'],
                       ['A separate retained copy', 'کپی جداگانه\u200cی نگهداری\u200cشده'],
                       ['A synchronised working folder', 'پوشه\u200cی کاری همگام\u200cشده']],
           'answer': 2,
           'note': ['Sync can propagate changes and deletions.',
                    'همگام\u200cسازی می\u200cتواند حذف و تغییر را منتقل کند.']},
          {'q': ['What share is three verified files out of five?', 'سه فایل تأییدشده از پنج چه سهمی دارد؟'],
           'options': [['60%', '۶۰ درصد'], ['40%', '۴۰ درصد'], ['80%', '۸۰ درصد']],
           'answer': 0,
           'note': ['Three divided by five is 60%.', 'سه تقسیم بر پنج برابر ۶۰ درصد است.']},
          {'q': ['Which claim goes beyond the test?', 'کدام ادعا فراتر از آزمون است؟'],
           'options': [['Four selected files worked.', 'چهار فایل منتخب باز شدند.'],
                       ['Exactly 80% of all backups work.',
                        'دقیقاً ۸۰ درصد کل پشتیبان\u200cها کار می\u200cکنند.'],
                       ['One dependency was missing.', 'یک وابستگی مفقود بود.']],
           'answer': 1,
           'note': ['A small selected sample cannot establish the total.',
                    'نمونه\u200cی کوچک منتخب کل را تعیین نمی\u200cکند.']},
          {'q': ['Where should authorised recovery be tested?', 'بازیابی مجاز کجا آزمایش شود؟'],
           'options': [['Over the active original', 'روی نسخه\u200cی اصلی فعال'],
                       ['In an unrelated account', 'در حساب نامرتبط'],
                       ['In a separate test location', 'در محل آزمایشی جداگانه']],
           'answer': 2,
           'note': ['Preserve the working originals.', 'نسخه\u200cهای اصلی فعال را حفظ کنید.']}],
 'related': {'title': ['Related lessons', 'درس\u200cهای مرتبط'],
             'text': ['Connect these ideas.', 'این مفهوم\u200cها را به هم پیوند دهید.'],
             'links': [['lesson94.html',
                        'What happens to team accounts if a phone is lost?',
                        'اگر گوشی گم شود چه بر سر حساب\u200cهای تیم می\u200cآید؟'],
                       ['lesson96.html',
                        'Six percent growth or six percentage points?',
                        'شش درصد رشد یا شش واحد درصد؟']]},
 'photo': 195,
 'step': 95}
