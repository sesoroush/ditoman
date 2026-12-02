# SEO audit for ditoman.com: python3 scripts/seo/audit.py . (writes /tmp/seo-audit.json)
import os,re,json,sys,collections,html
from html.parser import HTMLParser
R=sys.argv[1]; os.chdir(R)
files=[]
for d,ds,fs in os.walk('.'):
    if '.git' in d or d.startswith('./vendor') or d.startswith('./node_modules'): continue
    for f in fs:
        if f.endswith('.html'): files.append(os.path.normpath(os.path.join(d,f)))
sm=set(re.findall(r'<loc>https://ditoman\.com/([^<]*)</loc>',open('sitemap.xml').read()))
def url(p): return '' if p=='index.html' else p
info={}; inbound=collections.Counter(); broken=collections.Counter(); brokenex={}
for p in files:
    s=open(p,encoding='utf-8',errors='ignore').read()
    t=re.search(r'<title[^>]*>(.*?)</title>',s,re.S)
    dsc=re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)',s,re.I)
    can=re.search(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']*)',s,re.I)
    rob=re.search(r'<meta\s+name=["\']robots["\']\s+content=["\']([^"\']*)',s,re.I)
    lang=re.search(r'<html[^>]*\blang=["\']([^"\']*)',s,re.I)
    h1=len(re.findall(r'<h1\b',s,re.I))
    imgs=re.findall(r'<img\b[^>]*>',s,re.I)
    noalt=sum(1 for i in imgs if not re.search(r'\balt=["\'][^"\']+',i))
    ld=re.findall(r'"@type"\s*:\s*"([^"]+)"',s)
    hl=len(re.findall(r'hreflang=',s))
    info[p]=dict(title=html.unescape(t.group(1).strip()) if t else None,desc=dsc.group(1) if dsc else None,canon=can.group(1) if can else None,
      robots=rob.group(1) if rob else None,lang=lang.group(1) if lang else None,h1=h1,imgs=len(imgs),noalt=noalt,ld=sorted(set(ld)),hreflang=hl)
    base=os.path.dirname(p)
    for h in set(re.findall(r'href=["\']([^"\'#?]+)',s)):
        if h.startswith(('http','mailto','tel','javascript','data:','//')):
            if h.startswith('https://ditoman.com/'): h='/'+h[len('https://ditoman.com/'):]
            else: continue
        tgt=os.path.normpath(h.lstrip('/')) if h.startswith('/') else os.path.normpath(os.path.join(base,h))
        if tgt in('.',''): tgt='index.html'
        if os.path.isdir(tgt): tgt=os.path.join(tgt,'index.html')
        if not tgt.endswith('.html'):
            if not os.path.exists(tgt) and '.' not in os.path.basename(tgt): tgt+='.html'
        if os.path.exists(tgt):
            if tgt!=p: inbound[tgt]+=1
        else:
            broken[tgt]+=1; brokenex.setdefault(tgt,p)
n=len(files)
def cnt(f): return sum(1 for p in files if f(info[p]))
print('pages',n,'in sitemap',len(sm))
notin=[p for p in files if url(p) not in sm]
print('not in sitemap',len(notin),notin[:15])
smmiss=[u for u in sm if u and not os.path.exists(u)]
print('sitemap urls missing file',len(smmiss),smmiss[:5])
for k,f in [('no title',lambda i:not i['title']),('no desc',lambda i:not i['desc']),('no canonical',lambda i:not i['canon']),
 ('noindex',lambda i:i['robots'] and 'noindex' in i['robots']),('no lang',lambda i:not i['lang']),('h1!=1',lambda i:i['h1']!=1),('h1==0',lambda i:i['h1']==0),
 ('has imgs without alt',lambda i:i['noalt']>0),('no jsonld',lambda i:not i['ld']),('has hreflang',lambda i:i['hreflang']>0)]:
    print(k,cnt(f))
print('imgs total',sum(i['imgs'] for i in info.values()),'no alt',sum(i['noalt'] for i in info.values()))
badcan=[p for p in files if info[p]['canon'] and info[p]['canon'].rstrip('/')!=('https://ditoman.com/'+url(p)).rstrip('/')]
print('canonical not self',len(badcan),[(p,info[p]['canon']) for p in badcan[:8]])
tc=collections.Counter(i['title'] for i in info.values()); dc=collections.Counter(i['desc'] for i in info.values())
print('dup titles',sum(v for v in tc.values() if v>1),[ (k,v) for k,v in tc.most_common(6) if v>1])
print('dup desc',sum(v for v in dc.values() if v>1),[(k[:60] if k else k,v) for k,v in dc.most_common(6) if v>1])
orph=[p for p in files if inbound[p]==0 and p!='index.html' and not (info[p]['robots'] and 'noindex' in info[p]['robots'])]
print('orphans',len(orph),orph[:25])
print('broken internal targets',len(broken),sum(broken.values()),[(k,v,brokenex[k]) for k,v in broken.most_common(15)])
langs=collections.Counter(i['lang'] for i in info.values()); print('langs',langs)
types=collections.Counter(t for i in info.values() for t in i['ld']); print('ld types',types.most_common(20))
lt=[len(i['title']) for i in info.values() if i['title']]; print('title len>65',sum(1 for x in lt if x>65))
ld_=[len(i['desc']) for i in info.values() if i['desc']]; print('desc len>170',sum(1 for x in ld_ if x>170),'<70',sum(1 for x in ld_ if x<70))
json.dump(dict(info=info,orph=orph,broken={k:[v,brokenex[k]] for k,v in broken.items()},notin=notin,inbound=dict(inbound)),open('/tmp/seo-audit.json','w'),ensure_ascii=False,indent=1)
