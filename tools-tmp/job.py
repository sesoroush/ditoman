import json,re,time,os,urllib.request as u
P=json.load(open('tools-tmp/pick.json')); os.makedirs('out',exist_ok=True); log={}
for k,x in P.items():
    name=x['thumb'].split('/')[-1].split('?')[0]; ok=''
    for w in (3840,2560,1920,1280,960,500):
        url=re.sub(r'/\d+px-','/%dpx-'%w,x['thumb'].split('?')[0])
        for a in range(4):
            try:
                d=u.urlopen(u.Request(url,headers={'User-Agent':'DitomanBot/1.0 (https://ditoman.com; contact@ditoman.com)'}),timeout=60).read()
                open('out/%s.jpg'%x['file'],'wb').write(d); ok=w; break
            except Exception as e: log[k]=str(e); time.sleep(6*(a+1) if '429' in str(e) else 1)
        if ok: break
    log[k]=ok or log.get(k); time.sleep(1.5)
json.dump(log,open('out/log.json','w'),indent=1)
