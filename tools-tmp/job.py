import json,urllib.request,urllib.parse,os,re,time,io,html
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'DitomanBot/1.0 (https://ditoman.com; editorial photo selection)'}
T={'fx':['US dollar banknotes','Dollar banknotes stack','currency exchange banknotes'],'goldshop':['Gold jewellery bazaar','gold bracelets shop window','Goldsmith Iran'],'coin':['Bahar Azadi coin','gold coins','gold bullion coins'],'ingot':['Gold bars','gold ingot','gold nugget scale'],'remit':['Currency exchange office','money transfer','passport money'],'loan':['house keys','signing contract pen','Bank branch Iran'],'deposit':['coins jar savings','stacked coins','coin stacks'],'rent':['Tehran apartments','Tehran skyline Milad','Tehran residential buildings'],'inflation':['Tajrish Bazaar','fruit market Iran','Tehran Grand Bazaar spices'],'installment':['smartphone shop','mobile phone store','smartphone hand'],'saving':['Piggy bank','piggy bank coins'],'tax':['calculator and pen','calculator documents','accounting calculator'],'worker':['factory worker Iran','Iranian worker factory','welder at work'],'eidi':['Haft-sin','Haft Sin table','Nowruz goldfish'],'trade':['stock market screen','candlestick chart screen','stock exchange trading floor'],'plant':['seedling soil','coins plant growth','sprout'],'treasury':['Central Bank of Iran','Bank Melli Iran building','National Jewelry treasury'],'pen':['fountain pen writing','fountain pen paper','Persian handwriting reed pen'],'port':['Shahid Rajaee Port','container ship port','container terminal cranes'],'cheque':['cheque signing','bank cheque','signing document fountain pen'],'market':['Tehran Bazaar','Vakil Bazaar'],'clock':['pocket watch','antique clock face','astrolabe'],'scale':['balance scale brass','antique weighing scales','weighing scale'],'chart':['stock chart','line chart screen','newspaper financial'],'cal':['desk calendar','calendar page','calendar planner'],'tse':['Tehran Stock Exchange','Tehran Stock Exchange building']}
def get(u,n=7):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: err=e; time.sleep(6*(i+1))
    print('fail',u[:160],err); return None
strip=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s or ''))).strip()
os.makedirs('out',exist_ok=True); meta={}
def topic(kv):
    k,qs=kv; seen={}
    for q,extra in [(q,' incategory:"Quality images"') for q in qs]+[(q,'') for q in qs]:
        p=dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap filew:>1200'+extra,gsrnamespace=6,gsrlimit=20,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=420)
        time.sleep(.6); d=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p))
        for pg in sorted((json.loads(d).get('query',{}).get('pages',{}) if d else {}).values(),key=lambda x:x.get('index',99)):
            ii=pg['imageinfo'][0]; m=ii.get('extmetadata',{}); lic=m.get('LicenseShortName',{}).get('value','')
            if not re.match(r'(CC BY(-SA)?|CC0|Public domain|No restrictions)',lic,re.I) or 'NC' in lic: continue
            seen.setdefault(pg['title'],dict(title=pg['title'],w=ii['width'],h=ii['height'],thumb=ii.get('thumburl'),page=ii['descriptionurl'],url=ii['url'],lic=lic,licurl=m.get('LicenseUrl',{}).get('value',''),author=strip(m.get('Artist',{}).get('value',''))[:120],date=strip(m.get('DateTimeOriginal',{}).get('value',''))[:30],desc=strip(m.get('ImageDescription',{}).get('value',''))[:260],q=extra.strip()[:20]))
        if len(seen)>=14: break
    L=list(seen.values())[:12]
    for i,x in enumerate(L):
        b=get(x['thumb']) if x['thumb'] else None
        if b: open(f'out/{k}-{i}.jpg','wb').write(b)
    return k,L
with ThreadPoolExecutor(2) as ex:
    for k,L in ex.map(topic,T.items()): meta[k]=L; print(k,len(L))
json.dump(meta,open('out/meta.json','w'),ensure_ascii=False,indent=1)

