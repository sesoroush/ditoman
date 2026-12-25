"""Photo sections of Iran Navigator: hero, nature, ancient Iran, faith and poets, carpets. fa and en."""
import json,html
M=json.load(open('/home/claude/shots/picked.json'))
IMG='img/iran-visual/'
FAAUTH={'Diego Delso':'دیگو دلسو'}
e=html.escape
HERO=[('kharraqan-stars',('برج‌های خرقان، قزوین','نزدیک هزار سال زیر همین آسمان'),('Kharraqan Towers, Qazvin','Nearly a thousand years under this sky')),
('lut-sunset',('کلوت‌های شهداد، کرمان','غروب در دشت لوت'),('Shahdad Kaluts, Kerman','Sunset in the Lut Desert')),
('zanbil',('چغازنبیل، خوزستان','نیایشگاه عیلامی، حدود ۱۲۵۰ پیش از میلاد'),('Chogha Zanbil, Khuzestan','An Elamite temple, about 1250 BC')),
('reza-night',('حرم امام رضا (ع)، مشهد','شب در آستان قدس رضوی'),('Imam Reza Shrine, Mashhad','The shrine at night')),
('damavand',('دماوند، مازندران','بام ایران'),('Mount Damavand, Mazandaran','The roof of Iran'))]
SETS=[('nature',('طبیعت ایران','از ساحل درک تا جنگل‌های شمال؛ یک کشور، چند اقلیم.'),("Iran's nature",'From the Darak coast to the northern forests: one country, many climates.'),[
('darak',('ساحل درک','سیستان و بلوچستان؛ جایی که کویر به دریای عمان می‌رسد'),('Darak coast','Sistan and Baluchestan, where the desert meets the Sea of Oman')),
('lut-stars',('آسمان لوت','کرمان؛ راه شیری بر فراز کلوت‌ها'),('Lut night sky','Kerman; the Milky Way above the kaluts')),
('hara',('جنگل حرا','قشم، هرمزگان؛ درختانی که در آب شور می‌رویند'),('Hara mangroves','Qeshm, Hormozgan; trees that grow in salt water')),
('lorestan-horses',('اسپی‌دشت','لرستان؛ دشت سبز در دل زاگرس'),('Espidasht','Lorestan; green plains in the Zagros')),
('surt',('باداب سورت','مازندران؛ پله‌های رنگی از آب معدنی'),('Badab-e Surt','Mazandaran; coloured terraces built by mineral springs')),
('oman-sea',('دریای بزرگ','چابهار؛ موج‌های دریای عمان'),('Darya Bozorg beach','Chabahar; waves of the Sea of Oman')),
('forest',('جنگل‌های چمستان','مازندران؛ پاییز و مه'),('Chamestan forests','Mazandaran; autumn and mist'))]),
('ancient',('ایران، هزاره به هزاره','پیش از تخت جمشید هم اینجا شهر، هنر و مهندسی بود.'),('Iran, millennium by millennium','There were cities, art and engineering here long before Persepolis.'),[
('sialk',('تپه سیلک، کاشان','از حدود ۶۰۰۰ پ.م'),('Tepe Sialk, Kashan','From about 6000 BC')),
('ibex',('جام بز کوهی، شوش','۴۲۰۰ تا ۳۵۰۰ پ.م؛ موزه‌ی لوور'),('Ibex beaker, Susa','4200–3500 BC; Louvre')),
('sukhteh',('جام شهر سوخته، سیستان','هزاره‌ی سوم پ.م؛ موزه‌ی ملی ایران'),('Shahr-i Sokhta cup, Sistan','3rd millennium BC; National Museum of Iran')),
('zanbil2',('چغازنبیل، خوزستان','حدود ۱۲۵۰ پ.م؛ تمدن عیلام'),('Chogha Zanbil, Khuzestan','About 1250 BC; Elam')),
('luristan',('مفرغ لرستان','آویز با نقش انسان و دو جانور'),('Luristan bronze','Pendant with a human figure and two felines')),
('ganjnameh',('کتیبه‌ی گنج‌نامه، همدان','سده‌های ششم و پنجم پ.م'),('Ganjnameh inscriptions, Hamadan','6th to 5th century BC')),
('shushtar2',('سازه‌های آبی شوشتر','شکل کنونی: سده‌ی سوم میلادی'),('Shushtar water system','Present form: 3rd century AD')),
('bam',('ارگ بم، کرمان','ریشه در دوره‌ی هخامنشی؛ اوج در سده‌های ۷ تا ۱۱ میلادی'),('Bam citadel, Kerman','Achaemenid origins; at its height in the 7th to 11th centuries')),
('babak',('قلعه‌ی بابک، کلیبر','آذربایجان شرقی؛ دژی بر فراز صخره، سده‌ی سوم هجری'),('Babak Castle, Kaleybar','East Azerbaijan; a fortress on the rock, 9th century')),
('soltaniyeh',('گنبد سلطانیه، زنجان','سده‌ی هشتم هجری'),('Soltaniyeh dome, Zanjan','14th century')),
('yazd',('بافت تاریخی یزد','بادگیر؛ خنک‌کردن خانه بدون برق'),('Historic Yazd','Windcatchers: cooling homes without electricity'))]),
('faith',('ایمان و شعر','جاهایی که مردم با دل به آن‌ها می‌روند.'),('Faith and poetry','Places people visit with the heart.'),[
('reza-hall',('حرم امام رضا (ع)','مشهد'),('Imam Reza Shrine','Mashhad')),
('hafez-stars',('آرامگاه حافظ','شیراز؛ رد ستاره‌ها بر فراز حافظیه'),('Tomb of Hafez','Shiraz; star trails above the pavilion')),
('qom',('حرم حضرت معصومه (س)','قم'),('Fatima Masumeh Shrine','Qom')),
('saadi',('آرامگاه سعدی','شیراز'),('Tomb of Saadi','Shiraz')),
('jameh-isfahan',('مسجد جامع اصفهان','اصفهان'),('Jameh Mosque of Isfahan','Isfahan')),
('ferdowsi',('آرامگاه فردوسی','توس، خراسان رضوی'),('Tomb of Ferdowsi','Tus, Razavi Khorasan')),
('khayyam',('آرامگاه خیام','نیشابور'),('Tomb of Khayyam','Nishapur')),
('yazd-mosque',('مسجد جامع یزد','یزد'),('Jameh Mosque of Yazd','Yazd')),
('nasir',('مسجد نصیرالملک','شیراز؛ نور رنگی روی فرش'),('Nasir al-Mulk Mosque','Shiraz; coloured light on carpets'))])]
def credit(n,l):
    x=M[n]; a={'ardabil':'V&A / Google Art Project','weaver':'Julia Maudlin'}.get(n) or x['author'] or ('The Metropolitan Museum of Art' if 'MET' in x['title'] else 'Wikimedia Commons')
    lic=x['lic'] if x['lic']!='Public domain' else ('مالکیت عمومی' if l=='fa' else 'Public domain')
    return f'<a class="iv-cr" href="{e(x["page"])}" target="_blank" rel="noopener">{"عکس" if l=="fa" else "Photo"}: <bdi>{e(a[:44])}</bdi>، <bdi>{e(lic)}</bdi></a>'.replace('،',',' if l=='en' else '،')
def hero(l,h1,tag):
    i=0 if l=='fa' else 1; s=''
    for k,(n,*c) in enumerate(HERO):
        a,b=c[i]; src='' if k else ''
        at='fetchpriority="high"' if k==0 else 'loading="lazy"'
        p='' if k==0 else 'data-'
        s+=f'<figure class="iv-hs{" on" if k==0 else ""}"><picture><source media="(max-width:700px)" {p}srcset="{IMG}hero-{n}-m.webp" /><img {p}src="{IMG}hero-{n}.webp" width="1920" height="960" alt="{e(a)}" {at} /></picture><figcaption><b>{a}</b><span>{b}</span>{credit(n,l)}</figcaption></figure>'
    dots=''.join(f'<button type="button" aria-label="{e(c[i][0])}"{" class=on" if k==0 else ""}></button>' for k,(n,*c) in enumerate(HERO))
    stop='توقف یا پخش' if l=='fa' else 'Pause or play'
    return f'<section class="iv-hero" aria-label="{e(tag)}">{s}<div class="iv-ht"><span class="iv-k">IRAN NAVIGATOR</span><h1>{h1}</h1><p>{tag}</p></div><div class="iv-dots">{dots}<button type="button" class="iv-stop" aria-label="{stop}"></button></div></section><div class="iv-border" role="presentation"></div>'
def rail(k,l):
    i=0 if l=='fa' else 1; key,*h,items=SETS[k]; t,sub=h[i]
    c=''.join(f'<figure class="iv-c"><img src="{IMG}{n}.webp" width="960" height="720" alt="{e(x[i][0])}" loading="lazy" /><figcaption><b>{x[i][0]}</b><span>{x[i][1]}</span>{credit(n,l)}</figcaption></figure>' for n,*x in items)
    pv,nx=('قبلی','بعدی') if l=='fa' else ('Previous','Next')
    return f'<section class="iv-r iv-{key}"><div class="iv-rh"><div><h2>{t}</h2><p>{sub}</p></div><div class="iv-ar"><button type="button" data-d="-1" aria-label="{pv}"></button><button type="button" data-d="1" aria-label="{nx}"></button></div></div><div class="iv-t" tabindex="0" role="region" aria-label="{e(t)}">{c}</div></section>'
def carpet(l):
    fa=l=='fa'
    t='فرش ایرانی؛ نقشه‌ای که با گره نوشته می‌شود' if fa else 'The Persian carpet: a map written in knots'
    p='زمینه‌ی این بخش فرش اردبیل است. تاریخ ۹۴۶ هجری و نام مقصود کاشانی روی خود فرش بافته شده و قدیمی‌ترین فرش تاریخ‌دار جهان شناخته می‌شود.' if fa else "The background here is the Ardabil Carpet. The date 946 AH (1539–40) and the name Maqsud Kashani are woven into it; it is known as the world's oldest dated carpet."
    it=[('kashan','فرش ابریشمی کاشان','سده‌ی دهم هجری؛ موزه‌ی متروپولیتن'),('weaver','بافنده‌ی اصفهانی','خواندن نقشه، گره به گره'),('loom','دار قالی','تار، پود و گره')] if fa else [('kashan','Silk Kashan carpet','16th century; The Met'),('weaver','A weaver in Isfahan','Reading the pattern, knot by knot'),('loom','The loom','Warp, weft and knot')]
    c=''.join(f'<figure class="iv-c"><img src="{IMG}{n}.webp" width="960" height="720" alt="{e(a)}" loading="lazy" /><figcaption><b>{a}</b><span>{d}</span>{credit(n,l)}</figcaption></figure>' for n,a,d in it)
    return f'<section class="iv-carpet"><div class="iv-cb"><h2>{t}</h2><p>{p}</p>{credit("ardabil",l)}</div><div class="iv-c3">{c}</div></section>'
CSS='''
.iv-hero{position:relative;height:min(78vh,720px);min-height:440px;overflow:hidden;background:#0b0d10;color:#fff}
.iv-hs{position:absolute;inset:0;margin:0;opacity:0;transition:opacity 1.4s ease;pointer-events:none}.iv-hs.on{opacity:1;pointer-events:auto}
.iv-hs img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:none}.iv-hs.on img{animation:iv-z 9s ease-out both}
@keyframes iv-z{from{transform:scale(1)}to{transform:scale(1.05)}}
.iv-hs::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.78) 0,rgba(0,0,0,.28) 45%,rgba(0,0,0,.12) 100%)}
.iv-hs figcaption{position:absolute;z-index:2;inset-inline-end:max(20px,calc((100vw - 1180px)/2));bottom:30px;text-align:end;display:grid;gap:2px;font-size:.92rem;max-width:44%;text-shadow:0 1px 6px rgba(0,0,0,.7)}
.iv-hs figcaption b{font-size:1.02rem}.iv-ht{position:absolute;z-index:3;inset-inline-start:max(20px,calc((100vw - 1180px)/2));bottom:64px;max-width:min(760px,64%);text-shadow:0 2px 14px rgba(0,0,0,.6);pointer-events:none}
.iv-k{color:#FFD000;font:700 .82rem/1 var(--en,sans-serif);letter-spacing:.2em}
body:not(#_) .iv-ht h1{color:#fff!important;font-size:clamp(2.6rem,7vw,5.4rem)!important;line-height:1.2!important;margin:8px 0 4px!important;font-weight:800!important}
body:not(#_) .iv-ht p{color:#fff!important;font-size:clamp(1.1rem,2vw,1.5rem);margin:0;font-weight:600}
.iv-dots{position:absolute;z-index:4;inset-inline-start:max(20px,calc((100vw - 1180px)/2));bottom:26px;display:flex;align-items:center;gap:2px}
.iv-dots button{width:34px;height:24px;border:0;background:none;padding:0;cursor:pointer;position:relative}.iv-dots button::before{content:"";position:absolute;inset:10px 3px;height:4px;border-radius:2px;background:rgba(255,255,255,.5)}.iv-dots button.on::before{background:#FFD000}
.iv-dots .iv-stop::before{inset:5px 11px;width:10px;height:13px;border-radius:0;background:none;border-inline:3.5px solid #fff}.iv-hero.off .iv-stop::before{border:0;border-block:7px solid transparent;border-left:12px solid #fff;height:0;width:0}
.iv-cr bdi{font-family:Poppins,Arial,sans-serif}.iv-cr{color:inherit!important;opacity:.85;font-size:.74rem;text-decoration:underline;text-decoration-color:rgba(255,255,255,.4);text-underline-offset:2px}
.iv-border{height:46px;background:#1a1216 url(IMGardabil-border.webp) center/auto 100% repeat-x;border-block:3px solid #FFD000}
.iv-r{margin:46px 0}.iv-rh{display:flex;justify-content:space-between;align-items:end;gap:16px;margin-bottom:14px}
body:not(#_) .iv-rh h2{font-size:clamp(1.6rem,3vw,2.2rem)!important;margin:0!important;padding:0!important;color:#090909!important}.iv-rh p{margin:4px 0 0;color:#5c5248}
.iv-ar{display:flex;gap:8px;flex:none}.iv-ar button{width:44px;height:44px;border-radius:50%;border:1px solid #090909;background:#090909;cursor:pointer;position:relative}
.iv-ar button::before{content:"";position:absolute;top:16px;left:15px;width:9px;height:9px;border-top:2.4px solid #FFD000;border-right:2.4px solid #FFD000;transform:rotate(45deg)}
.iv-ar button[data-d="-1"]::before{left:18px;transform:rotate(-135deg)}[dir=rtl] .iv-ar button::before{left:18px;transform:rotate(-135deg)}[dir=rtl] .iv-ar button[data-d="-1"]::before{left:15px;transform:rotate(45deg)}
.iv-t{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain}.iv-t::-webkit-scrollbar{display:none}
.iv-c{position:relative;margin:0;border-radius:10px;overflow:hidden;background:#101f22;color:#fff}.iv-t .iv-c{flex:0 0 min(78%,520px);scroll-snap-align:start}
.iv-c img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}
.iv-c figcaption{position:absolute;inset:auto 0 0;padding:64px 16px 12px;display:grid;gap:1px;background:linear-gradient(0deg,rgba(0,0,0,.86),rgba(0,0,0,.55) 55%,transparent);font-size:.93rem;line-height:1.6}.iv-c figcaption b{font-size:1.16rem}
.iv-ancient{background:#0f2a2f;margin-inline:-20px;padding:28px 20px 30px;border-radius:14px;border-top:5px solid #FFD000}body:not(#_) .iv-ancient h2{color:#fff!important}.iv-ancient .iv-rh p{color:#c9dcda}.iv-ancient .iv-ar button{background:#FFD000;border-color:#FFD000}.iv-ancient .iv-ar button::before{border-color:#090909}.iv-ancient figcaption span{color:#FFD000}
.iv-carpet{position:relative;margin:46px 0;padding:34px 24px 26px;border-radius:14px;color:#fff;background:linear-gradient(rgba(16,10,14,.12),rgba(16,10,14,.3)),url(IMGardabil-field.webp) center/cover;border:6px solid #1a1216;outline:2px solid #FFD000;outline-offset:-8px}
.iv-cb{background:rgba(12,8,12,.84);padding:16px 20px;border-radius:8px;margin-bottom:18px}body:not(#_) .iv-carpet h2{color:#fff!important;margin:0 0 6px!important;font-size:clamp(1.5rem,3vw,2.1rem)!important}body:not(#_) .iv-cb p{color:#fff!important;margin:0 0 6px;line-height:1.95}
.iv-c3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
@media(max-width:700px){.iv-hero{height:76vh;height:76svh;min-height:430px}.iv-ht{bottom:150px;max-width:calc(100% - 40px)}.iv-hs figcaption{inset-inline:20px;bottom:54px;max-width:none;text-align:start}.iv-border{height:34px}.iv-c3{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}.iv-c3 .iv-c{flex:0 0 80%;scroll-snap-align:start}.iv-ancient{margin-inline:-10px;padding-inline:14px}.iv-carpet{padding:24px 14px 18px}.iv-ar button{width:40px;height:40px}.iv-ar button::before{top:14px!important;margin-left:-2px}}
@media(prefers-reduced-motion:reduce){.iv-hs,.iv-hs.on img{transition:none;animation:none}}
'''.replace('IMG',IMG)
JS='''(function(){var h=document.querySelector(".iv-hero");if(h){var s=[].slice.call(h.querySelectorAll(".iv-hs")),d=[].slice.call(h.querySelectorAll(".iv-dots button:not(.iv-stop)")),n=0,off=matchMedia("(prefers-reduced-motion:reduce)").matches,vis=true;
function load(i){[].forEach.call(s[i].querySelectorAll("[data-src],[data-srcset]"),function(x){["src","srcset"].forEach(function(k){if(x.dataset[k]){x[k]=x.dataset[k];x.removeAttribute("data-"+k)}})})}
function go(i){n=(i+s.length)%s.length;load(n);s.forEach(function(x,j){x.classList.toggle("on",j===n);d[j].classList.toggle("on",j===n)});load((n+1)%s.length)}
d.forEach(function(b,i){b.onclick=function(){go(i);off=true;h.classList.add("off")}});h.querySelector(".iv-stop").onclick=function(){off=!off;h.classList.toggle("off",off)};h.classList.toggle("off",off);
if("IntersectionObserver" in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(h);
setTimeout(function(){load(1)},2500);setInterval(function(){if(!off&&vis&&!document.hidden)go(n+1)},7000)}
[].forEach.call(document.querySelectorAll(".iv-r"),function(r){var t=r.querySelector(".iv-t");[].forEach.call(r.querySelectorAll(".iv-ar button"),function(b){b.onclick=function(){var c=t.firstElementChild.offsetWidth+14,x=getComputedStyle(t).direction==="rtl"?-1:1;t.scrollBy({left:x*b.dataset.d*c,behavior:"smooth"})}})})})();'''
