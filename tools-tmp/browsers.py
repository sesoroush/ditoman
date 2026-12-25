import os; os.makedirs('out',exist_ok=True); open('out/x','w').write('x')
import subprocess,sys,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-c','import http.server as h;h.ThreadingHTTPServer(("",8799),h.SimpleHTTPRequestHandler).serve_forever()'],cwd='site',stdout=-3,stderr=-3); time.sleep(1.5); prob=n=0
with sync_playwright() as p:
    D=p.devices; pc=dict(viewport=dict(width=1440,height=860))
    for name,eng,opt in [('chrome-pc',p.chromium,pc),('firefox-pc',p.firefox,pc),('safari-mac',p.webkit,pc),('android',p.chromium,D['Pixel 7']),('iphone',p.webkit,D['iPhone 13']),('iphone-se',p.webkit,D['iPhone SE']),('ipad',p.webkit,D['iPad (gen 7)'])]:
        opt={k:v for k,v in opt.items() if k!='default_browser_type'}; br=eng.launch(); cx=br.new_context(**opt); cx.route('**/*',lambda r: r.continue_() if 'localhost' in r.request.url else r.abort())
        for l in ['','en.','ar.','de.','es.','fr.','pt.','ru.','tr.','zh.']:
            pg=cx.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:120])); pg.goto('http://localhost:8799/iran.'+l+'html',wait_until='domcontentloaded'); pg.wait_for_timeout(700); pg.locator('#glance').scroll_into_view_if_needed()
            for y in range(26): pg.evaluate('scrollBy(0,250)'); pg.wait_for_timeout(80)
            for _ in range(20):
                if pg.evaluate("[...document.querySelectorAll('.ng-bg')].every(i=>i.complete&&i.naturalWidth)"): break
                pg.wait_for_timeout(400)
            r=pg.evaluate("({n:[...document.querySelectorAll('.ng-bg')].filter(i=>i.naturalWidth&&i.offsetHeight>100).length,over:document.documentElement.scrollWidth-document.documentElement.clientWidth,names:[...document.querySelectorAll('.pm-names text')].filter(t=>getComputedStyle(t).display!='none'&&t.getBoundingClientRect().width>3).length,out:[...document.querySelectorAll('.pm-names text')].filter(t=>{var a=t.getBoundingClientRect(),b=t.ownerSVGElement.getBoundingClientRect();return a.width&&(a.left<b.left-1||a.right>b.right+1)}).length})")
            bad=r['n']!=10 or r['over']>0 or r['names']!=(31 if l in('','en.') else 0) or r['out'] or er; n+=1; prob+=bool(bad)
            if bad: print('BAD',name,l,r,er[:2])
            pg.close()
        br.close()
print('checks',n,'problems',prob)
