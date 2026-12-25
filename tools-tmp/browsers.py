import subprocess,sys,time,os
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8799'],cwd='site',stdout=-3,stderr=-3); time.sleep(1.5); prob=n=0; os.makedirs('out',exist_ok=True)
IV=['iran.html','iran.en.html','iran.ar.html','iran.de.html','iran.zh.html']; MENU=['index.html','index.en.html','tools.html','prices.en.html','book-freakonomics.html','iran.html','iran.en.html']
with sync_playwright() as p:
    D=p.devices
    runs=[('chrome-pc',p.chromium,dict(viewport=dict(width=1440,height=860))),('firefox-pc',p.firefox,dict(viewport=dict(width=1440,height=860))),('safari-mac',p.webkit,dict(viewport=dict(width=1440,height=860))),
          ('android-chrome',p.chromium,D['Pixel 7']),('iphone',p.webkit,D['iPhone 13']),('iphone-se',p.webkit,D['iPhone SE']),('ipad',p.webkit,D['iPad (gen 7)']),('firefox-small',p.firefox,dict(viewport=dict(width=390,height=780)))]
    for name,eng,opt in runs:
        opt={k:v for k,v in opt.items() if k!='default_browser_type'}; br=eng.launch(); cx=br.new_context(**opt)
        cx.route('**/*',lambda r: r.continue_() if 'localhost' in r.request.url else r.abort())
        def tap(pg,s): (pg.tap if opt.get('has_touch') else pg.click)(s)
        for f in IV:
            pg=cx.new_page(); er=[]; miss=[]; pg.on('pageerror',lambda e:er.append(str(e)[:120])); pg.on('response',lambda r: miss.append(r.url[-60:]) if r.status>=400 and 'iran-visual' in r.url else 0)
            pg.goto('http://localhost:8799/'+f,wait_until='domcontentloaded'); pg.wait_for_timeout(900)
            if f in('iran.html','iran.en.html'): pg.screenshot(path=f'out/{name}-{f}-0.jpg',type='jpeg',quality=70)
            tap(pg,'.iv-dots button:nth-child(3)'); pg.wait_for_timeout(1700)
            on=pg.evaluate("(()=>{const a=[...document.querySelectorAll('.iv-hs')],i=a.findIndex(x=>x.classList.contains('on')),m=a[i].querySelector('img');return [i,m.naturalWidth,getComputedStyle(a[i]).opacity]})()")
            for q in('.iv-nature','.iv-ancient','.iv-faith','.iv-carpet'):
                pg.evaluate(f"document.querySelector('{q}').scrollIntoView({{block:'center'}})"); pg.wait_for_timeout(450)
                if f=='iran.html': pg.screenshot(path=f'out/{name}-{q[4:]}.jpg',type='jpeg',quality=70)
            pg.evaluate("document.querySelector('.iv-nature').scrollIntoView({block:'center'})"); tap(pg,'.iv-nature [data-d="1"]'); pg.wait_for_timeout(1100)
            r=pg.evaluate("({s:Math.abs(document.querySelector('.iv-nature .iv-t').scrollLeft),o:document.documentElement.scrollWidth-document.documentElement.clientWidth,c:[...document.querySelectorAll('.iv-c')].length,first:document.querySelector('.iv-nature img').naturalWidth,bg:getComputedStyle(document.querySelector('.iv-carpet')).backgroundImage.includes('ardabil')})")
            bad=on[0]!=2 or not on[1] or float(on[2])<.95 or r['s']<80 or r['o']>0 or r['c']!=30 or not r['first'] or not r['bg'] or er or miss
            n+=1; prob+=bool(bad); print('BAD' if bad else 'ok',name,f,on,r,er[:2],miss[:2]); pg.close()
        for f in MENU:
            pg=cx.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:120])); pg.goto('http://localhost:8799/'+f,wait_until='domcontentloaded'); pg.wait_for_timeout(500)
            tap(pg,'#menuBtn'); pg.wait_for_timeout(600)
            r=pg.evaluate("(()=>{const b=document.getElementById('menuBtn').getBoundingClientRect(),e=document.getElementById('menuPanel'),m=e.getBoundingClientRect(),W=innerWidth,c=x=>x.left+x.width/2,h=getComputedStyle(e.querySelector('.mp-h'));return{same:(c(b)<W/2)===(c(m)<W/2),below:m.top>=b.bottom-1,inside:m.left>=-1&&m.right<=W+1&&m.bottom<=innerHeight+1,scrolls:e.scrollHeight>e.clientHeight,col:h.color,line:h.borderBottomWidth}})()")
            if f=='iran.html': pg.screenshot(path=f'out/{name}-menu.jpg',type='jpeg',quality=70)
            tap(pg,'#menuBtn'); pg.wait_for_timeout(500); shut=pg.evaluate("document.getElementById('menuPanel').hidden")
            bad=not(r['same'] and r['below'] and r['inside'] and shut and '255, 208, 0' in r['col'] and r['line']=='2px') or er
            n+=1; prob+=bool(bad); print('BAD' if bad else 'ok','menu',name,f,r,shut,er[:2]); pg.close()
        br.close()
print('checks',n,'problems',prob)
