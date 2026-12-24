"""One-off live check of the peoples and languages atlas (branch claude/live-check only)."""
import re, urllib.request, urllib.error
S='iran-peoples-languages-atlas'; B='https://ditoman.com/'
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (DitomanLiveCheck)','Cache-Control':'no-cache'})
    try:
        with urllib.request.urlopen(r,timeout=40) as x: return x.status,x.read()
    except urllib.error.HTTPError as e: return e.code,b''
for f,yes,no in ((S+'.html',['bushehr-deylam.webp','isfahan-naqsh-e-jahan.webp','map-fa-2.webp','کلیمیان','از سده هشتم میلادی','شهر زیارت امام رضا','<th>دین</th>'],['کانال‌های ترکی','پایبندی','یهودیان','جامعه‌های مهاجر','fars.webp','مدرسه نرفته']),
                 (S+'.en.html',['bushehr-deylam.webp','isfahan-naqsh-e-jahan.webp','map-en-2.webp','New Persian','shrine of Imam Reza','<th>Religion</th>'],['Turkish channels','observance','migrant communities','never been to school'])):
    c,b=get(B+f+'?check=2'); t=b.decode('utf-8','replace'); print('PAGE',f,c,len(b),'missing:',[x for x in yes if x not in t],'left over:',[x for x in no if x in t])
    P=sorted(set(re.findall(r'(?:src|href|content)="((?:https?://[^"]*?/)?photos/'+S+r'/[^"]+)"',t))); bad=[]
    for p in P:
        u=p if p.startswith('http') else B+p; k,_=get(u)
        if k!=200: bad.append((k,u))
    print('  pictures',len(P),'not 200:',bad)
c,b=get(B+'pdf/'+S+'.pdf?check=2'); print('PDF',c,len(b))
c,b=get('https://t.me/s/Ditoman_tm?q='+S); t=b.decode('utf-8','replace'); ids=re.findall(r'data-post="Ditoman_tm/(\d+)"',t); print('TELEGRAM',c,'posts with this link:',ids)
for w in ('کلیمی','کم‌گویشورترین زبان‌ها','خوزستان، زبان‌های دیرینه'): print('  has',w,w in t)
for w in ('یهودی','به چند صدا بندند'): print('  still has',w,w in t)
