import json,urllib.request,urllib.parse,os,re,time,io,html
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'DitomanBot/1.0 (https://ditoman.com; editorial photo selection)'}
T={'jar':['terracotta jar','clay pot unglazed','earthenware jar museum Iran','money box terracotta medieval'],'basket':['market basket vegetables','groceries bag','shopping cart supermarket'],'casio':['Casio DJ-120','Casio electronic calculator desk'],'space':['Iran satellite image MODIS','Persian Gulf from space Iran'],'people':['Tajrish bazaar people','Tehran people street crowd','Iranian people Nowruz park'],'provinces':['Masuleh village','Hormuz island colorful','Palangan village Kurdistan','Turkmen Sahra hills'],'industry':['Mobarakeh steel','South Pars Assaluyeh','Iran steel furnace'],'craft':['Isfahan bazaar shop','Iran saffron harvest','Iran carpet weaving colorful'],'city':['Tehran skyline night','Milad Tower night','Tabiat Bridge Tehran'],'power':['Karun dam Iran','Iran dam spillway','Binalood wind farm','Iran solar power'],'oil':['Iran oil platform Persian Gulf','Kharg oil','gas flare Iran'],'bourse':['Tehran Stock Exchange'],'heritage':['Naqsh-e Jahan Square night','Sheikh Lotfollah Mosque dome','Nasir al-Mulk Mosque colored light']}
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
        p=dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap filew:>1000'+extra,gsrnamespace=6,gsrlimit=20,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=500)
        time.sleep(5); d=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p))
        for pg in sorted((json.loads(d).get('query',{}).get('pages',{}) if d else {}).values(),key=lambda x:x.get('index',99)):
            ii=pg['imageinfo'][0]; m=ii.get('extmetadata',{}); lic=m.get('LicenseShortName',{}).get('value','')
            if not re.match(r'(CC BY(-SA)?|CC0|Public domain|No restrictions)',lic,re.I) or 'NC' in lic: continue
            seen.setdefault(pg['title'],dict(title=pg['title'],w=ii['width'],h=ii['height'],thumb=ii.get('thumburl'),page=ii['descriptionurl'],url=ii['url'],lic=lic,licurl=m.get('LicenseUrl',{}).get('value',''),author=strip(m.get('Artist',{}).get('value',''))[:120],date=strip(m.get('DateTimeOriginal',{}).get('value',''))[:30],desc=strip(m.get('ImageDescription',{}).get('value',''))[:260],q=extra.strip()[:20]))
        if len(seen)>=20: break
    L=list(seen.values())[:14]
    for i,x in enumerate(L):
        b=get(x['thumb']) if x['thumb'] else None
        if b: open(f'out/{k}-{i}.jpg','wb').write(b)
    return k,L
with ThreadPoolExecutor(1) as ex:
    for k,L in ex.map(topic,T.items()): meta[k]=L; print(k,len(L))
json.dump(meta,open('out/meta.json','w'),ensure_ascii=False,indent=1)

