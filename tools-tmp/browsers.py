import os; os.makedirs('out',exist_ok=True); open('out/x','w').write('x')
import subprocess,sys,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-c','import http.server as h;h.ThreadingHTTPServer(("",8799),h.SimpleHTTPRequestHandler).serve_forever()'],cwd='site',stdout=-3,stderr=-3); time.sleep(1.5); prob=n=0
P=['index.html','index.en.html','index.ar.html','index.de.html','index.zh.html','culture.html','culture.en.html','culture.ar.html','culture.de.html','tools.html','iran.html','prices.html','books.html','learn.html','digital-euro-europe-payments-iran.html','about.html']
J='''()=>{var f=document.querySelector('footer.fo'),c=f&&getComputedStyle(f),nv=document.querySelector('.fp > #navigator'),h=document.querySelector('.fp > .hub-hero'),e=document.getElementById('encyclopedia');return {band:!!f&&c.backgroundImage.indexOf('carpet-band')>0&&parseFloat(c.paddingTop)>=24,over:document.documentElement.scrollWidth-document.documentElement.clientWidth,nav:nv?getComputedStyle(nv).backgroundImage.indexOf('carpet-band')>0:null,hero:h&&e?[getComputedStyle(h).backgroundImage.indexOf('carpet-field')>0,getComputedStyle(h.querySelector('h1')).color]:null}}'''
with sync_playwright() as p:
    D=p.devices; pc=dict(viewport=dict(width=1440,height=860))
    for name,eng,opt in [('chrome-pc',p.chromium,pc),('firefox-pc',p.firefox,pc),('safari-mac',p.webkit,pc),('android',p.chromium,D['Pixel 7']),('iphone',p.webkit,D['iPhone 13']),('iphone-se',p.webkit,D['iPhone SE'])]:
        opt={k:v for k,v in opt.items() if k!='default_browser_type'}; br=eng.launch(); cx=br.new_context(locale='fa-IR',**opt); cx.route('**/*',lambda r: r.continue_() if 'localhost' in r.request.url else r.abort())
        for f in P:
            if not os.path.exists('site/'+f): print('missing page',f) if name=='chrome-pc' else 0; continue
            pg=cx.new_page(); lost=[]; pg.on('response',lambda r: lost.append(r.url) if 'carpet' in r.url and r.status>=400 else None); pg.goto('http://localhost:8799/'+f,wait_until='domcontentloaded'); pg.wait_for_timeout(900); r=pg.evaluate(J); n+=1
            bad=not r['band'] or r['over']>0 or lost or r['nav'] is False or (r['hero'] and (not r['hero'][0] or r['hero'][1]!='rgb(255, 255, 255)')); prob+=bool(bad)
            if bad: print('BAD',name,f,r,lost[:1])
            pg.close()
        br.close()
print('checks',n,'problems',prob)
