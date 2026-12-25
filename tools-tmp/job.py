import json,urllib.request,urllib.parse,os,re,time,io,html
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'DitomanBot/1.0 (https://ditoman.com; editorial photo selection)'}
T={'sky':['Milky Way Iran','astrophotography Iran desert','night sky Iran'],'desert':['Maranjab desert','Mesr desert Iran','Varzaneh desert','Dasht-e Kavir dunes'],'kalut':['Kaluts Shahdad','Shahdad desert','Kalut'],'lut':['Lut desert','Dasht-e Lut'],'darak':['Darak Beach','Darak Iran','Darak Sistan'],'martian':['Martian Mountains Chabahar','miniature mountains Chabahar','Merrikh mountains'],'oman':['Chabahar beach','Makran coast Iran','Gwatr'],'hormuz':['Hormuz Island','Hormoz Island'],'hara':['Hara forest Qeshm','mangrove Qeshm','Hara marine forests'],'qeshm':['Valley of Stars Qeshm','Chahkooh','Qeshm Island'],'bisheh':['Bisheh Waterfall','Bishe waterfall'],'lorestan':['Lorestan Province nature','Gahar Lake','Khorramabad'],'falak':['Falak-ol-Aflak','Falakolaflak'],'babak':['Babak Fort','Babak Castle','Kaleybar castle'],'reza':['Imam Reza shrine','Imam Reza Holy Shrine Mashhad'],'ganjnameh':['Ganjnameh','Ganj Nameh Hamadan'],'yazd':['Yazd old town','Yazd windcatchers','Yazd skyline'],'bam':['Arg-e Bam','Bam Citadel'],'zanbil':['Chogha Zanbil','Tchogha Zanbil'],'sukhteh':['Shahr-e Sukhteh','Shahr-i Sokhta'],'jiroft':['Jiroft culture','Jiroft chlorite','Konar Sandal'],'susa':['Susa Elamite','Elam Louvre Susa','Susa vase Louvre'],'carpet':['Persian carpet','Safavid carpet'],'rug':['Kashan carpet','Persian rug','Tabriz carpet','Isfahan rug'],'weaver':['carpet weaving Iran','carpet weaver Iran','Qashqai weaving'],'damavand':['Damavand','Mount Damavand'],'hyrcan':['Hyrcanian forests','Golestan National Park Iran','Mazandaran forest'],'nasir':['Nasir al-Mulk Mosque','Nasir ol Molk'],'lotf':['Sheikh Lotfollah Mosque ceiling','Sheikh Lotfollah Mosque'],'qabus':['Gonbad-e Qabus','Gonbad-e Qabus Tower'],'meymand':['Meymand','Maymand Kerman'],'shushtar':['Shushtar water mills','Shushtar'],'jyazd':['Jameh Mosque of Yazd'],'qom':['Fatima Masumeh Shrine'],'surt':['Badab-e Surt','Badab Soort'],'uraman':['Uraman Takht','Hawraman Iran','Palangan village'],'masuleh':['Masuleh'],'lipar':['Lipar lake','Lipar'],'qanat':['Qanat Iran','Zarch qanat'],'nomad':['Bakhtiari nomads','Qashqai nomads'],'hafezin':['Tomb of Hafez ceiling'],'alisadr':['Ali Sadr Cave','Alisadr'],'rudkhan':['Rudkhan Castle'],'burnt2':['Bronze Lorestan','Luristan bronze']}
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
        p=dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap filew:>1800'+extra,gsrnamespace=6,gsrlimit=20,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=420)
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
