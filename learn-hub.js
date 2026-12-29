(function(){
var hub=document.querySelector('.lh');if(!hub)return;
var fa=document.documentElement.lang!=='en';
var input=hub.querySelector('.lh-search'),all=hub.querySelector('.lh-all'),none=hub.querySelector('.lh-none');
var cats=[].slice.call(hub.querySelectorAll('.lh-cat'));
var secs=cats.map(function(c){return document.getElementById(c.getAttribute('href').slice(1))}).filter(Boolean);
function norm(s){return (s||'').toLowerCase().replace(/ي/g,'ی').replace(/ك/g,'ک').replace(/\u200c/g,' ')
.replace(/[۰-۹]/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'.indexOf(d)}).replace(/[٠-٩]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'.indexOf(d)}).replace(/\s+/g,' ').trim()}
input.placeholder=fa?'جست‌وجو در درس‌ها و موضوعات…':'Search lessons and topics…';
input.setAttribute('aria-label',input.placeholder);input.hidden=false;
var toggles=secs.map(function(s){
 var b=document.createElement('button');b.type='button';b.className='lh-tog';
 s.querySelector('.topic-head').appendChild(b);
 b.addEventListener('click',function(){open(s,s.classList.contains('lh-closed'))});return b});
function label(s,o){var b=toggles[secs.indexOf(s)];b.textContent=fa?(o?'بستن درس‌ها':'دیدن درس‌ها'):(o?'Hide lessons':'Show lessons');b.setAttribute('aria-expanded',o)}
function open(s,o){s.classList.toggle('lh-closed',!o);label(s,o)}
var picked=null;
function show(s){picked=s;input.value='';
 secs.forEach(function(x){x.hidden=!!s&&x!==s;open(x,x===s);[].forEach.call(x.querySelectorAll('.lesson-card'),function(c){c.hidden=false})});
 cats.forEach(function(c){c.setAttribute('aria-current',!!s&&c.getAttribute('href')==='#'+s.id)});
 all.hidden=!s;none.hidden=true}
function search(){
 var q=norm(input.value);if(!q){show(picked);return}
 var total=0,num=/^\d+$/.test(q);
 secs.forEach(function(s){var n=0,head=norm(s.querySelector('.topic-head').textContent);
  [].forEach.call(s.querySelectorAll('.lesson-card'),function(c){
   var hit=num?(c.getAttribute('href').replace(/\D/g,'')*1)===q*1:(norm(c.textContent).indexOf(q)>-1||head.indexOf(q)>-1);
   c.hidden=!hit;if(hit)n++});
  s.hidden=!n;open(s,true);total+=n});
 cats.forEach(function(c){c.setAttribute('aria-current',false)});
 all.hidden=false;none.hidden=!!total}
input.addEventListener('input',search);
all.addEventListener('click',function(){show(null)});
cats.forEach(function(c){c.addEventListener('click',function(){var s=document.getElementById(c.getAttribute('href').slice(1));if(s)show(s)})});
function fromHash(){var s=document.getElementById(location.hash.slice(1));if(secs.indexOf(s)>-1){show(s);s.scrollIntoView()}}
show(null);fromHash();window.addEventListener('hashchange',fromHash);
})();
