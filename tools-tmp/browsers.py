import subprocess,sys,time,os
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-c','import http.server as h;h.ThreadingHTTPServer(("",8799),h.SimpleHTTPRequestHandler).serve_forever()'],cwd='site',stdout=-3,stderr=-3); time.sleep(1.5); prob=n=0; os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    D=p.devices; pc=dict(viewport=dict(width=1440,height=860))
    for name,eng,opt in [('chrome-pc',p.chromium,pc),('firefox-pc',p.firefox,pc),('safari-mac',p.webkit,pc),('android',p.chromium,D['Pixel 7']),('iphone',p.webkit,D['iPhone 13']),('iphone-se',p.webkit,D['iPhone SE']),('ipad',p.webkit,D['iPad (gen 7)']),('firefox-small',p.firefox,dict(viewport=dict(width=390,height=780)))]:
        opt={k:v for k,v in opt.items() if k!='default_browser_type'}; br=eng.launch(); cx=br.new_context(locale='fa-IR',**opt); cx.route('**/*',lambda r: r.continue_() if 'localhost' in r.request.url else r.abort())
        for f,q in(('tools.html','طلا'),('tools.en.html','gold')):
            pg=cx.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:120])); pg.goto('http://localhost:8799/'+f,wait_until='domcontentloaded'); pg.wait_for_timeout(900)
            H=pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0,H,400): pg.evaluate('y=>window.scrollTo(0,y)',y); pg.wait_for_timeout(110)
            pg.wait_for_timeout(500)
            for _ in range(20):
                if pg.evaluate("[...document.querySelectorAll('.tl-p img')].every(i=>i.complete&&i.naturalWidth)"): break
                pg.wait_for_timeout(500)
            r=pg.evaluate("({lost:[...document.querySelectorAll('.tl-p img')].filter(i=>!i.naturalWidth).length,n:document.querySelectorAll('.tl-c').length,over:document.documentElement.scrollWidth-document.documentElement.clientWidth,out:document.getElementById('tlOut').textContent,flat:[...document.querySelectorAll('.tl-p')].filter(e=>e.offsetHeight<60).length})")
            pg.evaluate('scrollTo(0,600)'); pg.wait_for_timeout(300); pg.screenshot(path=f'out/{name}-{f}.jpg',type='jpeg',quality=70)
            pg.fill('#tlFind',q); pg.wait_for_timeout(200); k=pg.evaluate("[...document.querySelectorAll('.tl-c')].filter(e=>e.offsetWidth).length"); pg.fill('#tlFind','')
            b='.tl-chips button[data-g=market]'; (pg.tap if opt.get('has_touch') else pg.click)(b); pg.wait_for_timeout(200); m=pg.evaluate("[...document.querySelectorAll('.tl-c')].filter(e=>e.offsetWidth).length")
            bad=r['lost'] or r['n']!=26 or r['over']>0 or r['flat'] or len(r['out'])<6 or not 3<=k<=14 or m!=3 or er
            n+=1; prob+=bool(bad); print('BAD' if bad else 'ok',name,f,r,k,m,er[:2]); pg.close()
        br.close()
print('checks',n,'problems',prob)
