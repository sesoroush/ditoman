"""Iran Services Directory (سامانه‌های ایران) — iran-services.html and its English twin.

    python3 scripts/build_services.py            # live page + English twin + link blocks
    python3 scripts/build_services.py --draft    # same pages, noindex

Data: data/services/services.json — the single list of official systems (operating body, use,
audience, status, last check, source, address history). Status values: verified (checked from inside
Iran or on the operating body's own site), unverified (address from official sources, not yet
checked from inside Iran), moved, down. The page never asks for or stores any login data.

Link blocks (between services:start / services:end markers) go into iran.html (Iran Navigator) and
navigator.html (starting a business) and are rewritten on every run. build_iran.py keeps the
Iran Navigator block through iran_gateway.top().
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_front as F  # noqa: E402
F.LIVE = "--draft" not in sys.argv
import build_en_pages as E  # noqa: E402

t, esc = F.t, F.esc
DATA = json.loads((ROOT / "data/services/services.json").read_text(encoding="utf-8"))
NAME = "iran-services.html"
START, END = "<!-- services:start -->", "<!-- services:end -->"
ST = {"verified": ("تأییدشده", "Verified"), "unverified": ("بررسی از داخل ایران: در انتظار", "In-Iran check: pending"),
      "moved": ("نشانی تغییر کرده", "Address changed"), "down": ("خارج از دسترس", "Unavailable")}

CSS = """
.gd { max-width: 1080px; width: 100%; min-width: 0; margin: 0 auto; }
.gd-draft { background: #fff7cc; border: 1px solid #e9d68a; border-radius: 6px; padding: 10px 14px; font-size: .88rem; color: #3b332c; margin-bottom: 18px; }
.gd-hero { padding: 18px 0 6px; }
.gd-crumb { font-size: .84rem; color: #5c5248; margin-bottom: 12px; } .gd-crumb a { color: #192B78; }
.gd-kick { display: inline-block; font-size: .8rem; font-weight: 500; color: #192B78; letter-spacing: .04em; margin-bottom: 8px; }
.gd-hero h1 { font-size: clamp(1.9rem, 4.4vw, 3rem); font-weight: 800; line-height: 1.35; color: #090909; }
html[data-lang="en"] .gd-hero h1 { font-family: "Marcellus", Georgia, serif; font-weight: 400; line-height: 1.15; }
.gd-hero p { color: #3b332c; font-size: 1.08rem; line-height: 1.9; margin-top: 10px; max-width: 62ch; }
.sv-tools { position: sticky; top: 0; z-index: 6; background: #F5EBE1; padding: 16px 0 10px; margin-top: 18px; border-bottom: 1px solid #e2d5c5; }
.sv-tools label { display: block; font-size: .95rem; font-weight: 700; color: #090909; margin-bottom: 8px; }
.sv-qw { position: relative; }
.sv-qw svg { position: absolute; inset-inline-start: 16px; top: 50%; width: 20px; height: 20px; transform: translateY(-50%); color: #192B78; pointer-events: none; }
.sv-tools input { width: 100%; font: inherit; font-size: 1.05rem; font-weight: 500; padding: 15px 16px; padding-inline-start: 46px; border: 2px solid #090909; border-radius: 10px; background: #fff; color: #090909; box-shadow: 0 2px 0 #090909; }
.sv-tools input:focus { outline: none; border-color: #192B78; box-shadow: 0 0 0 4px rgba(25, 43, 120, .15); }
body:not(#_) main .sv-tools input#svq { min-height: 54px; padding: 0 16px; padding-inline-start: 46px; border: 2px solid #090909 !important; border-radius: 10px !important; font-size: 1.05rem !important; font-weight: 500; box-shadow: 0 2px 0 #090909 !important; }
body:not(#_) main .sv-tools input#svq:focus { border-color: #192B78 !important; box-shadow: 0 0 0 4px rgba(25, 43, 120, .15) !important; }
.sv-sug { position: absolute; inset-inline: 0; top: calc(100% + 6px); background: #fff; border: 1px solid #090909; border-radius: 10px; box-shadow: 0 14px 34px rgba(9, 9, 9, .16); max-height: min(62vh, 460px); overflow-y: auto; padding: 6px; z-index: 7; }
.sv-sug[hidden] { display: none; }
.sv-sug .sg-h { font-size: .74rem; font-weight: 700; color: #6f655b; padding: 8px 10px 4px; letter-spacing: .03em; }
.sv-sug .sg { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 2px 12px; align-items: center; padding: 9px 10px; border-radius: 8px; cursor: pointer; color: #090909; }
.sv-sug .sg.is-act, .sv-sug .sg:hover { background: #F5EBE1; }
.sv-sug .sg i { grid-row: 1 / span 2; align-self: center; width: 34px; height: 34px; border-radius: 8px; background: #192B78; color: #fff; font: 700 .9rem "Poppins", sans-serif; font-style: normal; display: grid; place-items: center; }
.sv-sug .sg b { font-weight: 700; font-size: .98rem; line-height: 1.5; min-width: 0; }
.sv-sug .sg span { grid-column: 2; font-size: .82rem; color: #5c5248; line-height: 1.6; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.sv-sug .sg small { grid-row: 1 / span 2; grid-column: 3; align-self: center; font: 500 .72rem "Poppins", sans-serif; color: #6f655b; direction: ltr; }
.sv-sug .sg.q i { background: #F5EBE1; color: #192B78; }
.sv-sug .sg.ct i { background: #FFD000; color: #090909; }
.sv-sug mark { background: #FFE680; color: inherit; border-radius: 3px; padding: 0 1px; }
.sv-sug .sg-fix { font-size: .82rem; color: #3b332c; padding: 8px 10px; border-bottom: 1px dashed #e2d5c5; margin-bottom: 4px; }
.sv-sug .sg-fix b { color: #192B78; }
.sv-chips { display: flex; gap: 6px; overflow-x: auto; padding: 10px 0 2px; scrollbar-width: none; }
.sv-chips::-webkit-scrollbar { display: none; }
.sv-chip { flex: 0 0 auto; font: 500 .84rem inherit; padding: 6px 12px; border-radius: 999px; border: 1px solid #d6c8b6; background: transparent; color: #3b332c; cursor: pointer; white-space: nowrap; }
.sv-chip[aria-pressed="true"] { background: #090909; color: #fff; border-color: #090909; }
.sv-chip.au[aria-pressed="true"] { background: #192B78; border-color: #192B78; }
.sv-count { font-size: .82rem; color: #5c5248; margin-top: 8px; }
.sv-count .svfix { color: #192B78; }
.sv-list { display: flex; flex-direction: column; }
.sv-sec { margin-top: 38px; }
.sv-sec > h2 { font-size: 1.45rem; font-weight: 800; color: #090909; border-top: 3px solid #090909; padding-top: 12px; margin-bottom: 14px; display: flex; align-items: baseline; gap: 10px; }
html[data-lang="en"] .sv-sec > h2 { font-family: "Marcellus", Georgia, serif; font-weight: 400; font-size: 1.6rem; }
.sv-sec > h2 small { font: 600 .78rem "Poppins", sans-serif; color: #fff; background: #090909; border-radius: 999px; padding: 2px 9px; }
.sv-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
.sv-it { background: #fff; border: 1px solid #e2d5c5; border-radius: 12px; padding: 16px 18px; display: flex; flex-direction: column; gap: 8px; transition: border-color .15s, box-shadow .15s; scroll-margin-top: 220px; }
.sv-it:hover { border-color: #090909; box-shadow: 0 6px 20px rgba(9, 9, 9, .08); }
.sv-it.is-hit { border-color: #192B78; box-shadow: 0 0 0 4px rgba(25, 43, 120, .2); }
.sv-hd { display: flex; align-items: flex-start; gap: 12px; }
.sv-ic { flex: 0 0 auto; width: 42px; height: 42px; border-radius: 10px; background: #192B78; color: #fff; display: grid; place-items: center; font: 700 1.05rem "Poppins", sans-serif; }
.sv-hd > div { min-width: 0; flex: 1; }
.sv-it h3 { font-weight: 800; font-size: 1.1rem; line-height: 1.55; color: #090909; margin: 0; }
.sv-org { display: block; font-size: .8rem; color: #6f655b; margin-top: 2px; }
.sv-use { margin: 0; color: #3b332c; font-size: .92rem; line-height: 1.75; }
.sv-can { background: #F9F3EC; border-radius: 8px; padding: 10px 12px; }
.sv-can > b { display: block; font-size: .78rem; font-weight: 700; color: #192B78; margin-bottom: 4px; }
.sv-can ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 3px; }
.sv-can li { font-size: .9rem; line-height: 1.7; color: #090909; padding-inline-start: 20px; position: relative; }
.sv-can li::before { content: "✓"; position: absolute; inset-inline-start: 0; color: #1b6e31; font-weight: 700; }
.sv-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; margin-top: auto; padding-top: 4px; font-size: .78rem; color: #5c5248; }
.sv-st { font-style: normal; font-weight: 500; border-radius: 999px; padding: 1px 9px; border: 1px solid; white-space: nowrap; }
.sv-st.unverified { color: #7a5b00; border-color: #e9d68a; background: #fff7cc; }
.sv-st.verified { color: #1b6e31; border-color: #9fd3ad; background: #ecf8ef; }
.sv-st.moved, .sv-st.down { color: #9b1b1b; border-color: #e8aaaa; background: #fdeeee; }
.sv-go { margin-inline-start: auto; display: inline-flex; align-items: center; gap: 8px; font-weight: 700; font-size: .88rem; color: #fff !important; background: #090909; border-radius: 8px; padding: 8px 14px; text-decoration: none; }
.sv-go small { font: 500 .74rem "Poppins", sans-serif; opacity: .75; direction: ltr; }
.sv-go:hover { background: #192B78; }
.sv-was { font-size: .76rem; color: #6f655b; direction: ltr; unicode-bidi: plaintext; }
.sv-none { padding: 30px 0; color: #3b332c; line-height: 1.9; }
.sv-none button { font: inherit; font-size: .86rem; margin: 6px 0 0 6px; padding: 5px 12px; border-radius: 999px; border: 1px solid #d6c8b6; background: #fff; cursor: pointer; }
.gd-note { background: #fff; border: 1px solid #e2d5c5; border-inline-start: 5px solid #192B78; border-radius: 6px; padding: 14px 16px; font-size: .9rem; line-height: 1.9; color: #3b332c; margin-top: 34px; }
.sv-report { display: inline-block; margin-top: 12px; color: #192B78 !important; font-weight: 500; }
@media (max-width: 760px) { .sv-grid { grid-template-columns: minmax(0, 1fr); } .sv-sug .sg small { display: none; } }
"""

# Smart search (11 Dec 2026): ranks while typing from the first letter, matches word beginnings,
# names, tasks, aliases, operating body and domain; forgives one typo; fixes a query typed with the
# wrong keyboard layout (English keys for Persian and back); suggests systems in a drop-down.
JS = r"""
(function(){
  var q=document.getElementById('svq'), box=document.getElementById('svsug'), list=document.getElementById('svlist');
  var cat='all', aud='all', act=-1, opts=[], fixed='';
  var POP=JSON.parse(document.getElementById('svpop').textContent);
  function en(){return document.documentElement.getAttribute('data-lang')==='en'||document.body.getAttribute('data-lang')==='en';}
  function T(fa,e){return en()?e:fa;}
  function fd(n){return en()?String(n):String(n).replace(/\d/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d];});}
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  // one character in, zero or one out: keeps a map back to the raw text for highlighting
  function cn(ch){
    ch=ch.toLowerCase();
    if(/[يى]/.test(ch))return 'ی'; if(ch==='ك')return 'ک'; if(/[ةۀ]/.test(ch))return 'ه'; if(/[آأإ]/.test(ch))return 'ا'; if(ch==='ؤ')return 'و';
    if(/[ً-ٰٟـ‌‍‎‏]/.test(ch))return '';
    if(/[۰-۹]/.test(ch))return String(ch.charCodeAt(0)-1776); if(/[٠-٩]/.test(ch))return String(ch.charCodeAt(0)-1632);
    if(/[\s«»"'“”()\[\]:;,.!?؟،؛|\/\\\-–—_+]/.test(ch))return ' ';
    return ch;
  }
  function norm(s){var o='';s=String(s||'');for(var i=0;i<s.length;i++)o+=cn(s[i]);return o.replace(/\s+/g,' ').trim();}
  // wrong keyboard layout: English keys pressed on a Persian layout, and the reverse
  var E2F={q:'ض',w:'ص',e:'ث',r:'ق',t:'ف',y:'غ',u:'ع',i:'ه',o:'خ',p:'ح','[':'ج',']':'چ',a:'ش',s:'س',d:'ی',f:'ب',g:'ل',h:'ا',j:'ت',k:'ن',l:'م',';':'ک',"'":'گ',z:'ظ',x:'ط',c:'ز',v:'ر',b:'ذ',n:'د',m:'پ',',':'و','\\':'پ','`':'پ',C:'ژ'};
  var F2E={}; for(var k in E2F){if(k!=='\\'&&k!=='`'&&k!=='C')F2E[E2F[k]]=k;} F2E['ي']='d';F2E['ك']=';';F2E['ئ']='m';F2E['ژ']='C';
  function swap(s,m){var o='',hit=0;for(var i=0;i<s.length;i++){var c=s[i],r=m[c]||m[c.toLowerCase()];if(r){o+=r;hit++;}else o+=c;}return hit?o:'';}
  function variants(raw){
    var v=[raw];
    if(/[a-z]/i.test(raw)&&!/[؀-ۿ]/.test(raw)){var f=swap(raw,E2F);if(f)v.push(f);}
    else if(/[؀-ۿ]/.test(raw)&&!/[a-z]/i.test(raw)){var e=swap(raw,F2E);if(e)v.push(e.toLowerCase());}
    return v;
  }
  function lev1(a,b){ // edit distance <= 1
    if(a===b)return true; var la=a.length,lb=b.length; if(Math.abs(la-lb)>1)return false;
    var i=0,j=0,d=0; while(i<la&&j<lb){ if(a[i]===b[j]){i++;j++;continue;} if(++d>1)return false;
      if(la>lb)i++; else if(lb>la)j++; else{ if(a[i+1]===b[j]&&a[i]===b[j+1]){i+=2;j+=2;continue;} i++;j++; } }
    return d+(la-i)+(lb-j)<=1;
  }
  function field(s){var n=norm(s);return {s:' '+n,w:n.split(' '),c:n.replace(/ /g,'')};}
  var W={n:10,k:7,c:6,u:5,o:4,d:4};
  var items=[].slice.call(document.querySelectorAll('.sv-it')).map(function(el){
    var f={}; for(var k in W)f[k]=field(el.getAttribute('data-'+k));
    return {el:el,f:f,sec:el.closest('.sv-sec'),fa:el.getAttribute('data-tfa'),en:el.getAttribute('data-ten'),
      cfa:(el.getAttribute('data-cfa')||'').split('|'),cen:(el.getAttribute('data-cen')||'').split('|'),
      ufa:el.getAttribute('data-ufa'),uen:el.getAttribute('data-uen'),dom:el.getAttribute('data-dom'),ic:el.querySelector('.sv-ic').textContent};
  });
  var cats=[].slice.call(document.querySelectorAll('.sv-chip.ca')).filter(function(b){return b.dataset.v!=='all';}).map(function(b){
    return {b:b,v:b.dataset.v,fa:b.querySelector('[lang=fa]')?b.querySelector('[lang=fa]').textContent:b.textContent,en:b.querySelector('[lang=en]')?b.querySelector('[lang=en]').textContent:b.textContent};
  });
  function toks(n){var t=n.split(' ').filter(Boolean),last=t.length-1;return t.filter(function(w,i){return w.length>1||i===last||/\d/.test(w);});}
  function scoreTok(f,w){
    var best=0,k,x,i,s;
    for(k in W){x=f[k];
      if(x.s.indexOf(' '+w)>-1)s=W[k]*((x.s+' ').indexOf(' '+w+' ')>-1?2:1.6);
      else if(w.length>1&&x.s.indexOf(w)>-1)s=W[k];
      else s=0;
      if(s>best)best=s;}
    if(best||w.length<4)return best;
    for(k in W){x=f[k];for(i=0;i<x.w.length;i++){var y=x.w[i];if(lev1(w,y.slice(0,w.length))||lev1(w,y.slice(0,w.length+1))||lev1(w,y.slice(0,w.length-1))){var s2=W[k]*.55;if(s2>best)best=s2;break;}}}
    return best;
  }
  function score(it,ts,whole){
    var sum=0,miss=0;
    for(var j=0;j<ts.length;j++){var s=scoreTok(it.f,ts[j]);if(s)sum+=s;else miss++;}
    if(whole.length>1&&it.f.n.c.indexOf(whole)===0)sum+=8;
    if(whole.length>2&&ts.length>1)for(var k in W){if(it.f[k].c.indexOf(whole)>-1){sum+=W[k];break;}}
    return {s:sum,miss:miss};
  }
  function rank(raw){
    var best=null;
    variants(raw).forEach(function(v,vi){
      var n=norm(v),ts=toks(n); if(!ts.length)return;
      var whole=n.replace(/ /g,''),res=[];
      items.forEach(function(it){var r=score(it,ts,whole);if(r.s>0)res.push({it:it,s:r.s-r.miss*100,miss:r.miss});});
      res.sort(function(a,b){return b.s-a.s;});
      var full=res.filter(function(r){return !r.miss;});
      var top=full.length?full[0].s:-1e9;
      var cand={v:v,vi:vi,ts:ts,res:full.length?full:res.filter(function(r){return r.miss<ts.length;}).slice(0,12),loose:!full.length,top:top};
      // the other keyboard layout only when the text as typed finds nothing in full
      if(!best||(best.top<0&&(cand.top>0||cand.res.length>best.res.length)))best=cand;
    });
    return best;
  }
  function hl(text,ts){
    var n='',map=[];for(var i=0;i<text.length;i++){var c=cn(text[i]);for(var j=0;j<c.length;j++){n+=c[j];map.push(i);}}
    var marks=[];ts.forEach(function(w){var p=n.indexOf(w),pp=-1;while(p>-1){if(p===0||n[p-1]===' '){pp=p;break;}p=n.indexOf(w,p+1);}if(pp<0)pp=n.indexOf(w);if(pp>-1)marks.push([map[pp],map[pp+w.length-1]+1]);});
    marks.sort(function(a,b){return a[0]-b[0];});var o='',at=0;
    marks.forEach(function(m){if(m[0]<at)return;o+=esc(text.slice(at,m[0]))+'<mark>'+esc(text.slice(m[0],m[1]))+'</mark>';at=m[1];});
    return o+esc(text.slice(at));
  }
  function bestLine(it,ts){
    var lines=en()?it.cen:it.cfa,b='',bs=0;
    lines.forEach(function(l){var n=' '+norm(l),s=0;ts.forEach(function(w){if(n.indexOf(' '+w)>-1)s+=2;else if(n.indexOf(w)>-1)s++;});if(s>bs){bs=s;b=l;}});
    return b||(en()?it.uen:it.ufa);
  }
  function passes(it){return (cat==='all'||it.el.dataset.cat===cat)&&(aud==='all'||(' '+it.el.dataset.aud+' ').indexOf(' '+aud+' ')>-1);}
  var last=null;
  function run(){
    var raw=q.value.trim(),n=0,r=raw?rank(raw):null,sc={};
    if(r)r.res.forEach(function(x){sc[x.it.el.id]=x.s;});
    last=r; fixed=r&&r.vi>0?r.v:'';
    items.forEach(function(it){
      var ok=passes(it)&&(!r||sc[it.el.id]!==undefined);
      it.el.hidden=!ok; it.el.style.order=ok&&r?String(-Math.round(sc[it.el.id]*10)):''; if(ok)n++;
    });
    document.querySelectorAll('.sv-sec').forEach(function(s){
      var vis=[].slice.call(s.querySelectorAll('.sv-it:not([hidden])'));s.hidden=!vis.length;
      s.style.order=r&&vis.length?String(Math.min.apply(null,vis.map(function(e){return +e.style.order||0;}))):'';
    });
    document.querySelectorAll('.svn').forEach(function(b){b.textContent=b.dataset.fa?String(n).replace(/\d/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d];}):n;});
    var fx=document.getElementById('svfix'); fx.innerHTML=fixed?' · '+esc(T('نتیجه‌ها برای «','Results for “'))+'<b>'+esc(fixed)+'</b>'+esc(T('»','”')):(r&&r.loose&&n?' · '+esc(T('نزدیک‌ترین نتیجه‌ها','Closest matches')):'');
    var none=document.getElementById('svnone');none.hidden=n>0;
    if(!n)none.innerHTML=esc(raw?T('برای «'+raw+'» سامانه‌ای پیدا نشد. یکی از این‌ها را امتحان کنید:','No system found for “'+raw+'”. Try one of these:'):T('سامانه‌ای با این فیلتر نیست.','No system matches this filter.'))+'<br>'+POP.map(function(p){var w=T(p[0],p[1]);return '<button type="button" data-q="'+esc(w)+'">'+esc(w)+'</button>';}).join('');
    suggest();
  }
  function suggest(){
    if(document.activeElement!==q){box.hidden=true;return;}
    var raw=q.value.trim(),h='';opts=[];act=-1;
    if(!raw){
      h='<div class="sg-h">'+esc(T('بیشترین جست‌وجوها','Popular searches'))+'</div>';
      POP.forEach(function(p){var w=T(p[0],p[1]);opts.push({q:w});h+='<div class="sg q" role="option" data-i="'+(opts.length-1)+'"><i>↖</i><b>'+esc(w)+'</b><span></span></div>';});
    }else if(last){
      if(fixed)h+='<div class="sg-fix">'+esc(T('شاید منظورتان این بود: ','Did you mean: '))+'<b>'+esc(fixed)+'</b></div>';
      var ts=last.ts;
      var cs=cats.filter(function(c){var n=' '+norm(c.fa+' '+c.en);return ts.every(function(w){return n.indexOf(' '+w)>-1;});}).slice(0,2);
      var ss=last.res.filter(function(x){return passes(x.it);}).slice(0,7);
      if(ss.length)h+='<div class="sg-h">'+esc(T('سامانه‌ها','Systems'))+'</div>';
      ss.forEach(function(x){var it=x.it;opts.push({it:it});h+='<div class="sg" role="option" data-i="'+(opts.length-1)+'"><i>'+esc(it.ic)+'</i><b>'+hl(en()?it.en:it.fa,ts)+'</b><span>'+hl(bestLine(it,ts),ts)+'</span><small>'+esc(it.dom)+'</small></div>';});
      if(cs.length)h+='<div class="sg-h">'+esc(T('دسته‌ها','Categories'))+'</div>';
      cs.forEach(function(c){opts.push({c:c});h+='<div class="sg ct" role="option" data-i="'+(opts.length-1)+'"><i>#</i><b>'+hl(en()?c.en:c.fa,ts)+'</b><span></span></div>';});
    }
    box.innerHTML=h; box.hidden=!opts.length; q.setAttribute('aria-expanded',opts.length?'true':'false');
  }
  function mv(d){var el=box.querySelectorAll('.sg');if(!el.length)return;if(act>-1&&el[act])el[act].classList.remove('is-act');act=(act+d+el.length)%el.length;el[act].classList.add('is-act');el[act].scrollIntoView({block:'nearest'});}
  function pick(i){
    var o=opts[i]; if(!o)return;
    if(o.q!==undefined){q.value=o.q;run();q.focus();return;}
    if(o.c){o.c.b.click();q.value='';run();box.hidden=true;document.getElementById(o.c.v).scrollIntoView({behavior:'smooth',block:'start'});return;}
    box.hidden=true; var el=o.it.el; el.hidden=false;
    el.scrollIntoView({behavior:'smooth',block:'center'}); el.classList.add('is-hit'); setTimeout(function(){el.classList.remove('is-hit');},1800);
    var a=el.querySelector('.sv-go'); if(a)a.focus({preventScroll:true});
  }
  box.addEventListener('mousedown',function(e){e.preventDefault();var s=e.target.closest('.sg');if(s)pick(+s.dataset.i);});
  q.addEventListener('keydown',function(e){
    if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(box.hidden)suggest();mv(e.key==='ArrowDown'?1:-1);}
    else if(e.key==='Enter'){e.preventDefault();pick(act>-1?act:0);}
    else if(e.key==='Escape'){box.hidden=true;}
  });
  q.addEventListener('focus',suggest); q.addEventListener('blur',function(){box.hidden=true;});
  q.addEventListener('input',run);
  document.getElementById('svnone').addEventListener('click',function(e){var b=e.target.closest('[data-q]');if(b){q.value=b.dataset.q;q.focus();run();}});
  function chips(sel,set){
    document.querySelectorAll(sel).forEach(function(b){
      b.addEventListener('click',function(){
        document.querySelectorAll(sel).forEach(function(x){x.setAttribute('aria-pressed','false');});
        b.setAttribute('aria-pressed','true'); set(b.dataset.v); run();
      });
    });
  }
  chips('.sv-chip.ca',function(v){cat=v;}); chips('.sv-chip.au',function(v){aud=v;});
  function ph(){q.placeholder=q.getAttribute(en()?'data-en':'data-fa')||'';}
  ph(); new MutationObserver(function(){ph();run();}).observe(document.body,{attributes:true,attributeFilter:['data-lang']});
  var pq=new URLSearchParams(location.search).get('q'); if(pq)q.value=pq;
  run();
})();
"""

# shown in the drop-down before typing, and when nothing is found
POPULAR = [["اظهارنامه مالیاتی", "tax return"], ["صورتحساب الکترونیکی", "e-invoice"], ["لیست بیمه", "insurance list"],
           ["ثبت شرکت", "company registration"], ["کارت بازرگانی", "trade card"], ["کد بورسی", "trading code"],
           ["ابلاغیه ثنا", "court notice"], ["مجوز کسب‌وکار", "business licence"], ["نوبت گذرنامه", "passport appointment"]]
TASKS = {k: v for k, v in json.loads((ROOT / "data/services/tasks.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}


def initial(x):
    """Latin letters for the card badge: the acronym in brackets, or the domain's main label."""
    m = re.search(r"\(([A-Za-z]{2,6})\)", x["en"])
    if m:
        return m.group(1)[:3].upper()
    labs = [p for p in dom(x["url"]).split(".") if p not in ("www", "my", "es", "tp", "qr", "nobatdehi", "rc", "epl")]
    return labs[0][:3].upper()


def fa_num(n):
    return str(n).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


def dom(url):
    return re.sub(r"^https?://", "", url).rstrip("/")


def page():
    cats, svc = DATA["categories"], DATA["services"]
    chips_c = f'<button type="button" class="sv-chip ca" data-v="all" aria-pressed="true">{t("همه", "All")}</button>' + "".join(
        f'<button type="button" class="sv-chip ca" data-v="{c["id"]}" aria-pressed="false">{t(esc(c["fa"]), esc(c["en"]))}</button>' for c in cats)
    chips_a = f'<button type="button" class="sv-chip au" data-v="all" aria-pressed="true">{t("برای: همه", "For: all")}</button>' + "".join(
        f'<button type="button" class="sv-chip au" data-v="{k}" aria-pressed="false">{t(esc(v["fa"]), esc(v["en"]))}</button>' for k, v in DATA["audiences"].items())
    secs = []
    for c in cats:
        items = [x for x in svc if x["cat"] == c["id"]]
        if not items:
            continue
        rows = []
        for x in items:
            d = dom(x["url"])
            tk = TASKS.get(x["id"], {})
            can = tk.get("can", [])
            search = {"n": f'{x["fa"]} {x["en"]}', "k": tk.get("kw", ""), "c": " ".join(f"{a} {b}" for a, b in can),
                      "u": f'{x["use"]["fa"]} {x["use"]["en"]}', "o": f'{x["org"]["fa"]} {x["org"]["en"]}', "d": d}
            attrs = "".join(f' data-{k}="{esc(v)}"' for k, v in search.items())
            attrs += (f' data-tfa="{esc(x["fa"])}" data-ten="{esc(x["en"])}" data-ufa="{esc(x["use"]["fa"])}" data-uen="{esc(x["use"]["en"])}"'
                      f' data-cfa="{esc("|".join(a for a, _ in can))}" data-cen="{esc("|".join(b for _, b in can))}" data-dom="{esc(d)}"')
            was = "".join(f'<span class="sv-was">{t("نشانی قبلی: " + esc(dom(h["from"])), "Former address: " + esc(dom(h["from"])))}</span>' for h in x["history"])
            can_html = (f'<div class="sv-can"><b>{t("اینجا می‌توانید:", "Here you can:")}</b><ul>'
                        + "".join(f"<li>{t(esc(a), esc(b))}</li>" for a, b in can) + "</ul></div>") if can else ""
            rows.append(
                f'<article class="sv-it" id="s-{x["id"]}" data-cat="{c["id"]}" data-aud="{" ".join(x["audience"])}"{attrs}>'
                f'<div class="sv-hd"><span class="sv-ic" aria-hidden="true">{esc(initial(x))}</span><div>'
                f'<h3>{t(esc(x["fa"]), esc(x["en"]))}</h3><span class="sv-org">{t(esc(x["org"]["fa"]), esc(x["org"]["en"]))}</span></div></div>'
                f'<p class="sv-use">{t(esc(x["use"]["fa"]), esc(x["use"]["en"]))}</p>{can_html}'
                f'<div class="sv-meta"><em class="sv-st {x["status"]}">{t(*ST[x["status"]])}</em>{was}'
                f'<a class="sv-go" href="{esc(x["url"])}" target="_blank" rel="noopener noreferrer nofollow">{t("ورود به سامانه", "Open")} <small>{esc(d)}</small> <span aria-hidden="true">↗</span></a></div></article>')
        secs.append(f'<section class="sv-sec" id="{c["id"]}"><h2>{t(esc(c["fa"]), esc(c["en"]))} <small>{t(fa_num(len(items)), str(len(items)))}</small></h2>'
                    f'<div class="sv-grid">{"".join(rows)}</div></section>')
    n = len(svc)
    html_body = (f'<style>{CSS}</style><div class="gd">'
                 f'<div class="gd-hero"><nav class="gd-crumb" aria-label="breadcrumb"><a href="iran.html">{t("ایران نویگیتر", "Iran Navigator")}</a> › <span>{t("سامانه‌ها و خدمات الکترونیکی", "Online services")}</span></nav>'
                 f'<span class="gd-kick">{t("ایران نویگیتر", "Iran Navigator")}</span>'
                 f'<h1>{t("سامانه‌های ایران", "Iran Services Directory")}</h1>'
                 f'<p>{t("کاری که دارید را بنویسید؛ از همان حرف اول، سامانه‌ی درست را پیشنهاد می‌دهیم. برای هر سامانه نوشته‌ایم چه کارهایی می‌توانید در آن انجام دهید، نهاد متولی‌اش کیست و نشانی رسمی‌اش چیست.", "Type what you need to do: from the first letter we suggest the right system. Each one lists what you can do there, who runs it and its official address.")}</p></div>'
                 f'<div class="sv-tools"><label for="svq">{t("جست‌وجوی سامانه، کاربرد یا نهاد", "Search a system, task or body")}</label>'
                 f'<div class="sv-qw"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="m16 16 4.5 4.5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg><input id="svq" type="search" autocomplete="off" spellcheck="false" enterkeyhint="search" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="svsug" data-fa="چه کاری دارید؟ مثلاً: اظهارنامه، لیست بیمه، کارت بازرگانی، سجام" data-en="What do you need? e.g. tax return, insurance list, trade card"><div class="sv-sug" id="svsug" role="listbox" hidden></div></div>'
                 f'<div class="sv-chips" role="group" aria-label="category">{chips_c}</div><div class="sv-chips" role="group" aria-label="audience">{chips_a}</div>'
                 f'<div class="sv-count">{t(f'<b class="svn" data-fa="1">{fa_num(n)}</b> سامانه', f'<b class="svn">{n}</b> systems')}<span id="svfix" class="svfix"></span></div></div>'
                 f'<div class="sv-list" id="svlist">{"".join(secs)}</div><p class="sv-none" id="svnone" hidden>{t("نتیجه‌ای پیدا نشد.", "No results.")}</p>'
                 f'<div class="gd-note">{t("<b>دیتومان هیچ رمز، کد ملی یا اطلاعات ورودی از شما نمی‌گیرد.</b> همه‌ی پیوندها مستقیم به سایت رسمی همان نهاد می‌روند. پیش از وارد کردن اطلاعات، نشانی نوار مرورگر را با نشانی این صفحه مقایسه کنید. بعضی سامانه‌ها فقط از داخل ایران باز می‌شوند. برچسب «بررسی از داخل ایران» یعنی نشانی از منابع رسمی گرفته شده و بررسی دوره‌ای آن از داخل ایران هنوز ثبت نشده است.", "<b>Ditoman never asks for passwords, national ID numbers or login details.</b> Every link goes straight to the operating body\'s official site. Compare the address bar with the address listed here before entering anything. Some systems open only from inside Iran. The “in-Iran check” label means the address comes from official sources and its periodic check from inside Iran has not been recorded yet.")}'
                 f'<br><a class="sv-report" href="contact.html">{t("گزارش پیوند خراب یا نشانی تازه", "Report a broken link or new address")}</a></div>'
                 f'</div><script type="application/json" id="svpop">{json.dumps(POPULAR, ensure_ascii=False)}</script><script>{JS}</script>')
    return F.shell(NAME, "سامانه‌های ایران؛ نشانی رسمی خدمات الکترونیکی | دیتومان", "Iran Services Directory: official online systems | Ditoman",
                   f"نشانی رسمی {fa_num(n)} سامانه‌ی ایران در یک‌جا: مالیات، بیمه، ثبت شرکت، تجارت و گمرک، بانک و بورس، مجوزها، قوانین و خدمات عمومی.",
                   html_body, active="iran",
                   desc_en=f"Official addresses of {n} Iranian online systems in one place: tax, insurance, company registration, trade and customs, banking and capital market, licences, laws and public services.")


def link_block():
    n = len(DATA["services"])
    top = "".join(f'<a href="{NAME}#{c["id"]}">{t(esc(c["fa"]), esc(c["en"]))}</a>' for c in DATA["categories"])
    return (f'{START}<section class="sv-link" aria-label="Iran Services Directory"><style>'
            '.sv-link{max-width:1180px;margin:26px auto;padding:0 20px}.sv-link>a.sv-lk{display:block;background:#fff;border:1px solid #e2d5c5;border-inline-start:5px solid #192B78;border-radius:6px;padding:16px 18px;color:#090909!important;text-decoration:none}'
            '.sv-link>a.sv-lk:hover{border-color:#090909}.sv-link b{display:block;font-weight:700;font-size:1.12rem}.sv-link small{display:block;color:#5c5248;font-size:.92rem;margin-top:3px;line-height:1.8}'
            '.sv-link nav{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}.sv-link nav a{font-size:.82rem;padding:4px 10px;border:1px solid #d6c8b6;border-radius:999px;color:#3b332c!important;text-decoration:none}.sv-link nav a:hover{border-color:#090909}'
            f'</style><a class="sv-lk" href="{NAME}"><b>{t("سامانه‌های ایران", "Iran Services Directory")} <span aria-hidden="true">{t("←", "→")}</span></b>'
            f'<small>{t(f"نشانی رسمی {fa_num(n)} سامانه: مالیات، بیمه، ثبت، تجارت، بانک و بورس، مجوزها، قوانین و خدمات عمومی؛ با جست‌وجو و فیلتر.", f"Official addresses of {n} systems: tax, insurance, registration, trade, banking and capital market, licences, laws and public services; searchable.")}</small></a>'
            f'<nav>{top}</nav></section>{END}')


def put_block(name, anchor_re, after=True):
    p = ROOT / name
    if not p.exists():
        return False
    s = p.read_text(encoding="utf-8")
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    m = re.search(anchor_re, s, re.S)
    if not m:
        print(f"no anchor in {name}")
        return False
    i = m.end() if after else m.start()
    blk = link_block()
    if name.endswith(".en.html"):   # English pages carry no Persian text
        blk = re.sub(r'<span class="i-fa" lang="fa">.*?</span>', "", blk, flags=re.S)
        blk = re.sub(r'<span class="i-en" lang="en">(.*?)</span>', r"\1", blk, flags=re.S)
    p.write_text(s[:i] + "\n" + blk + "\n" + s[i:], encoding="utf-8")
    return True


def check_guides():
    """The guides' agency list (data/guides/agencies.json) must be a subset of this directory."""
    p = ROOT / "data/guides/agencies.json"
    if not p.exists():
        return
    have = {x["url"].rstrip("/").replace("www.", "") for x in DATA["services"]}
    for a in json.loads(p.read_text(encoding="utf-8")):
        if a["url"].rstrip("/").replace("www.", "") not in have:
            print(f"WARNING: guides agency {a['id']} ({a['url']}) is not in data/services/services.json")


def main():
    check_guides()
    src = page()
    names = {p.name for p in ROOT.glob("*.html")} | {NAME}
    (ROOT / NAME).write_text(src, encoding="utf-8")
    (ROOT / NAME.replace(".html", ".en.html")).write_text(E.make_en(src, NAME, names), encoding="utf-8")
    done = [NAME]
    # Iran Navigator hub (one bilingual page): right after the 12 pillars
    if put_block("iran.html", r'<section class="ng-sec" id="compare">', after=False):
        done.append("iran.html")
    # starting a business (navigator.html) and its English twin: before the footer
    for nm in ("navigator.html", "navigator.en.html"):
        if put_block(nm, r"</main>", after=False):
            done.append(nm)
    print(f"{len(DATA['services'])} systems; wrote {', '.join(done)} ({'live' if F.LIVE else 'draft, noindex'})")


if __name__ == "__main__":
    main()
