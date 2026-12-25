import json,urllib.request,urllib.parse,os,re,time,io,html
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'DitomanBot/1.0 (https://ditoman.com; editorial photo selection)'}
T={'sky':'Milky Way desert Iran','stars':'night sky Iran desert stars','kalut':'Kalut Lut desert Shahdad','lut':'Dasht-e Lut yardang','darak':'Darak beach Chabahar','martian':'Chabahar miniature mountains Martian','oman':'Chabahar coast sea Oman','hormuz':'Hormuz island Iran landscape','hara':'Hara mangrove forest Qeshm','qeshm':'Qeshm Chahkooh Stars valley','bisheh':'Bisheh waterfall Lorestan','lorestan':'Lorestan landscape mountain','falak':'Falak-ol-Aflak castle','babak':'Babak castle Kaleybar','reza':'Imam Reza shrine Mashhad','ganjnameh':'Ganjnameh inscription Hamadan','yazd':'Yazd old city windcatcher skyline','bam':'Bam citadel Arg-e Bam','zanbil':'Chogha Zanbil ziggurat','sukhteh':'Shahr-e Sukhteh','jiroft':'Jiroft chlorite vessel','susa':'Elamite Susa artifact Louvre','sialk':'Tepe Sialk','hafez':'Tomb of Hafez Shiraz','saadi':'Tomb of Saadi Shiraz','ferdowsi':'Tomb of Ferdowsi Tus','khayyam':'Khayyam mausoleum Nishapur','carpet':'Persian carpet Safavid Metropolitan Museum','ardabil':'Ardabil Carpet','rug':'Persian rug detail medallion','weaver':'carpet weaving Iran woman loom','damavand':'Mount Damavand','hyrcan':'Hyrcanian forest Iran autumn','nasir':'Nasir ol Molk mosque interior light','lotf':'Sheikh Lotfollah Mosque dome interior','soltan':'Soltaniyeh dome','qabus':'Gonbad-e Qabus tower','meymand':'Meymand cave village Kerman','shushtar':'Shushtar Historical Hydraulic System','jameh':'Jameh Mosque of Isfahan','jyazd':'Jameh Mosque of Yazd','qom':'Fatima Masumeh Shrine','surt':'Badab-e Surt','uraman':'Uraman Takht Kurdistan village','soleyman':'Takht-e Soleyman','masuleh':'Masuleh village','urmia':'Lake Urmia','lipar':'Lipar pink lake Chabahar'}
def get(u,n=4):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: err=e; time.sleep(3*(i+1))
    print('fail',u[:120],err); return None
strip=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s or ''))).strip()
os.makedirs('out',exist_ok=True); meta={}
def topic(kv):
    k,q=kv; seen={}
    for extra in (' incategory:"Quality images"',' hastemplate:"Assessments"',''):
        p=dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap filew:>1900'+extra,gsrnamespace=6,gsrlimit=16,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=420)
        d=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p))
        for pg in sorted((json.loads(d).get('query',{}).get('pages',{}) if d else {}).values(),key=lambda x:x.get('index',99)):
            ii=pg['imageinfo'][0]; m=ii.get('extmetadata',{}); lic=m.get('LicenseShortName',{}).get('value','')
            if not re.match(r'(CC BY(-SA)?|CC0|Public domain|No restrictions)',lic,re.I) or 'NC' in lic: continue
            seen.setdefault(pg['title'],dict(title=pg['title'],w=ii['width'],h=ii['height'],thumb=ii.get('thumburl'),page=ii['descriptionurl'],url=ii['url'],lic=lic,licurl=m.get('LicenseUrl',{}).get('value',''),author=strip(m.get('Artist',{}).get('value',''))[:120],date=strip(m.get('DateTimeOriginal',{}).get('value',''))[:30],desc=strip(m.get('ImageDescription',{}).get('value',''))[:260],q=extra.strip()[:20]))
        if len(seen)>=12: break
    L=list(seen.values())[:12]
    for i,x in enumerate(L):
        b=get(x['thumb']) if x['thumb'] else None
        if b: open(f'out/{k}-{i}.jpg','wb').write(b)
    return k,L
with ThreadPoolExecutor(3) as ex:
    for k,L in ex.map(topic,T.items()): meta[k]=L; print(k,len(L))
json.dump(meta,open('out/meta.json','w'),ensure_ascii=False,indent=1)
