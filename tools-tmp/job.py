import json,urllib.request,urllib.parse,os,re,time,io,html
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'DitomanBot/1.0 (https://ditoman.com; editorial photo selection)'}
T={'hormuz':['Hormuz Island','Hormuz Iran red'],'jiroft':['Jiroft','chlorite vase Kerman'],'qabus':['Gonbad-e Qabus','Gonbad Kavus'],'rezas':['Imam Reza shrine','Goharshad Mosque'],'qashqai':['Qashqai carpet','gabbeh'],'nowlotus':['Persian Gulf sunset Iran','Lenj Bandar']}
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

P=json.load(open('tools-tmp/picked.json')); fin={}
for n,x in P.items():
    d=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',titles=x['title'],prop='imageinfo',iiprop='url|size|mime',iiurlwidth=2560)))
    ii=list(json.loads(d)['query']['pages'].values())[0]['imageinfo'][0]
    b=get(ii.get('thumburl') or ii['url']); time.sleep(1)
    if b: open(f'out/full-{n}.jpg','wb').write(b)
