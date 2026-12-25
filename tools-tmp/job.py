import json,urllib.request,urllib.parse,os,re,time,io,html
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'DitomanBot/1.0 (https://ditoman.com; editorial photo selection)'}
T={'ring':['gold ring white background','gold ring diamond jewellery','gold bracelet white background'],'dollar':['100 dollar bills stack','dollar banknotes stack money','US dollar bundle'],'globe':['terrestrial globe white background','desk globe'],'envelope':['envelope letter airmail','paper plane white background'],'safe':['safe box steel strongbox','small safe white background','cash box'],'coins':['stack of coins white background','stacked coins'],'house':['house scale model miniature','model house wooden toy','birdhouse'],'basket':['shopping basket','shopping cart white background','grocery bag'],'fruit':['pomegranate white background','watermelon white background','bread loaf white background'],'phone':['smartphone front white background','smartphone back isolated'],'helmet':['hard hat','safety helmet yellow construction'],'fishbowl':['goldfish isolated','goldfish bowl'],'egg':['painted easter egg single','hyacinth flower pot'],'bull':['bull figurine','bull statuette bronze'],'plant':['potted plant white background','succulent pot white background'],'cert':['wax seal stamp','rubber stamp','scroll document'],'container':['shipping container','cargo container blue','wooden crate'],'hourglass':['hourglass','sand clock'],'abacus':['abacus','Russian schoty abacus'],'magnifier':['magnifying glass','binoculars white background'],'astrolabe':['astrolabe Persian','astrolabe brass'],'bell':['brass bell white background','hand bell','table bell'],'piggy':['piggy bank white background','piggy bank']}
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
        p=dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap filew:>1200'+extra,gsrnamespace=6,gsrlimit=20,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=500)
        time.sleep(1.6); d=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p))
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

