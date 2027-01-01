(function(){
var hub=document.querySelector('.lh');if(!hub)return;
var T={fa:['جست‌وجو در درس‌ها و موضوعات…','دیدن درس‌ها','بستن درس‌ها'],en:['Search lessons and topics…','Show lessons','Hide lessons'],
ar:['ابحث في الدروس والموضوعات…','عرض الدروس','إخفاء الدروس'],tr:['Ders ve konu ara…','Dersleri göster','Dersleri gizle'],
ru:['Поиск уроков и тем…','Показать уроки','Скрыть уроки'],de:['Lektionen und Themen suchen…','Lektionen anzeigen','Lektionen ausblenden'],
fr:['Chercher une leçon ou un thème…','Afficher les leçons','Masquer les leçons'],es:['Buscar lecciones y temas…','Ver lecciones','Ocultar lecciones'],
pt:['Procurar lições e temas…','Ver lições','Ocultar lições'],zh:['搜索课程和主题…','查看课程','收起课程']};
var t=T[document.documentElement.lang.slice(0,2)]||T.en;
var input=hub.querySelector('.lh-search'),all=hub.querySelector('.lh-all'),none=hub.querySelector('.lh-none');
var cats=[].slice.call(hub.querySelectorAll('.lh-cat'));
var secs=cats.map(function(c){return document.getElementById(c.getAttribute('href').slice(1))}).filter(Boolean);
/* what the reader types is compared without spaces, half-spaces, hyphens, the ezafe "ye" or Arabic letter forms */
function norm(s){return (s||'').toLowerCase().replace(/[يى]/g,'ی').replace(/ك/g,'ک').replace(/[أإآ]/g,'ا').replace(/[ةۀ]/g,'ه').replace(/ؤ/g,'و').replace(/[\u064b-\u0655]/g,'')
.replace(/[\s\u200c]ی(?=[\s\u200c،؛؟:.)»]|$)/g,'')
.replace(/[۰-۹]/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'.indexOf(d)}).replace(/[٠-٩]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'.indexOf(d)}).replace(/[\s\u200b-\u200f\-–،؛؟:«»()'’"“”.,?]+/g,'')}
var keys={};
function loadKeys(){if(loadKeys.on||!/^(fa|en)/.test(document.documentElement.lang))return;loadKeys.on=1;
 fetch('learn-keys.json').then(function(r){return r.json()}).then(function(d){var k=d[document.documentElement.lang.slice(0,2)]||{};Object.keys(k).forEach(function(n){keys[n]=norm(k[n])});if(input.value)search()}).catch(function(){})}
input.addEventListener('focus',loadKeys);
input.placeholder=t[0];
input.setAttribute('aria-label',input.placeholder);input.hidden=false;
var toggles=secs.map(function(s){
 var b=document.createElement('button');b.type='button';b.className='lh-tog';
 s.querySelector('.topic-head').appendChild(b);
 b.addEventListener('click',function(){open(s,s.classList.contains('lh-closed'))});return b});
function label(s,o){var b=toggles[secs.indexOf(s)];b.textContent=o?t[2]:t[1];b.setAttribute('aria-expanded',o)}
function open(s,o){s.classList.toggle('lh-closed',!o);label(s,o)}
var picked=null;
var extra=[].slice.call(document.querySelectorAll('#topics .topic')).filter(function(x){return secs.indexOf(x)<0});
function show(s){picked=s;input.value='';extra.forEach(function(x){x.hidden=!!s});
 secs.forEach(function(x){x.hidden=!!s&&x!==s;open(x,x===s);[].forEach.call(x.querySelectorAll('.lesson-card'),function(c){c.hidden=false})});
 cats.forEach(function(c){c.setAttribute('aria-current',!!s&&c.getAttribute('href')==='#'+s.id)});
 all.hidden=!s;none.hidden=true}
function search(){
 var q=norm(input.value);if(!q){show(picked);return}
 var total=0,num=/^\d+$/.test(q);
 secs.forEach(function(s){var n=0,head=norm(s.querySelector('.topic-head').textContent);
  [].forEach.call(s.querySelectorAll('.lesson-card'),function(c){
   var no=c.getAttribute('href').replace(/\D/g,'')*1;
   var hit=num?no===q*1:(norm(c.textContent).indexOf(q)>-1||head.indexOf(q)>-1||(keys[no]||'').indexOf(q)>-1);
   c.hidden=!hit;if(hit)n++});
  s.hidden=!n;open(s,true);total+=n});
 extra.forEach(function(x){var hit=!num&&norm(x.textContent).indexOf(q)>-1;x.hidden=!hit;if(hit)total++});
 cats.forEach(function(c){c.setAttribute('aria-current',false)});
 all.hidden=false;none.hidden=!!total}
input.addEventListener('input',search);
all.addEventListener('click',function(){show(null)});
cats.forEach(function(c){c.addEventListener('click',function(){var s=document.getElementById(c.getAttribute('href').slice(1));if(s)show(s)})});
function fromHash(){var s=document.getElementById(location.hash.slice(1));if(secs.indexOf(s)>-1){show(s);s.scrollIntoView()}}
show(null);fromHash();window.addEventListener('hashchange',fromHash);
/* Reading progress, kept in this browser only (written by lesson.js); a first-time visitor sees nothing of it */
(function(){
var en=document.documentElement.lang==='en',fa=document.documentElement.lang==='fa';if(!en&&!fa)return;
var KEY='ditoman-learn',st;try{st=JSON.parse(localStorage.getItem(KEY))}catch(e){}
if(!st)return;
var done=(Array.isArray(st.d)?st.d:[]).filter(function(x,i,a){return x>=1&&x<=100&&a.indexOf(x)===i}),last=+st.l||0;
if(!done.length&&!last)return;
function num(x){return en?''+x:(''+x).replace(/\d/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d]})}
var L=en?['Your progress',' of 100 lessons read','Continue: ','You have read all 100 lessons. Try the Learning Lab.','Clear','Saved on this device only','Read',' read']
 :['پیشرفت شما',' درس از ۱۰۰ درس','ادامه‌ی یادگیری: ','هر ۱۰۰ درس را خوانده‌اید. حالا نوبت آزمایشگاه یادگیری است.','پاک کردن','فقط روی همین دستگاه ذخیره می‌شود','خوانده شد',' خوانده شده'];
var cards=[].slice.call(document.querySelectorAll('.topic .lesson-card[href^="lesson"]'));
function no(c){return c.getAttribute('href').replace(/\D/g,'')*1}
var order=cards.map(no),at=order.indexOf(last),next=null;
if(last&&done.indexOf(last)<0)next=cards[at];
for(var i=1;!next&&i<=cards.length;i++){var c=cards[(at+i)%cards.length];if(done.indexOf(no(c))<0)next=c}
var box=document.createElement('div');box.className='lh-prog';
function el(t,cls,txt,p){var e=document.createElement(t);if(cls)e.className=cls;if(txt)e.textContent=txt;(p||box).appendChild(e);return e}
var top=el('div','lh-prog-top');el('b','',L[0],top);el('span','',num(done.length)+L[1],top);
var bar=el('div','lh-bar');bar.setAttribute('role','progressbar');bar.setAttribute('aria-valuemin',0);bar.setAttribute('aria-valuemax',100);bar.setAttribute('aria-valuenow',done.length);bar.setAttribute('aria-label',L[0]);
el('i','','',bar).style.width=done.length+'%';
var go=el('a','lh-go');
if(next){go.href=next.getAttribute('href');var h=next.querySelector('h4');h=(fa&&h.querySelector('[lang="fa"]'))||h;go.textContent=L[2]+h.textContent.trim()}
else{var lab=hub.querySelector('.lh-lab');go.href=lab?lab.getAttribute('href'):'#topics';go.textContent=L[3]}
var foot=el('p','lh-prog-foot',L[5]);var clear=el('button','',L[4],foot);clear.type='button';
clear.addEventListener('click',function(){try{localStorage.removeItem(KEY)}catch(e){}location.reload()});
input.parentNode.insertBefore(box,input);
cards.forEach(function(c){if(done.indexOf(no(c))>-1){var s=c.querySelector('.lz-step');if(s)el('span','lh-read',' · ✓ '+L[6],s)}});
cats.forEach(function(c){var s=document.getElementById(c.getAttribute('href').slice(1));if(!s)return;
 var all=[].map.call(s.querySelectorAll('.lesson-card'),no),n=all.filter(function(x){return done.indexOf(x)>-1}).length;
 if(n)el('span','lh-read',' · '+num(n)+L[7],c.querySelector('small'))});
})();
})();
