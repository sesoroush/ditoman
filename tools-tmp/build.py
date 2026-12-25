import re,os,shutil,sys
sys.path.insert(0,'/home/claude/iv'); import blocks as B
R='/home/claude/rel/'
for f,l in(('iran.html','fa'),('iran.en.html','en')):
    s=open(R+f,encoding='utf8').read()
    h1,tag=(('ایران نویگیتر','ایران را با داده‌ها و با چشم خودتان بشناسید.') if l=='fa' else ('Iran Navigator','Understand Iran through data, and see it for yourself.'))
    s=s.replace('</head>','<style>'+B.CSS+'</style></head>',1)
    i=s.index('<main class="k-main'); s=s[:i]+B.hero(l,h1,tag)+s[i:]
    # the old text heading: only its introduction stays, the title is on the photo
    a=s.index('<section class="ng-hero">'); b=s.index('</section>',a); o=s[a:b]
    o=re.sub(r'<span class="ng-kicker".*?</h1>','',o,flags=re.S); o=re.sub(r'<p class="ng-tagline">.*?</p>','',o,flags=re.S); s=s[:a]+o+s[b:]
    def before(mark,blk):
        global s
        assert s.count(mark)==1,(mark,s.count(mark)); s=s.replace(mark,blk+mark)
    before('<section class="ng-sec pm" id="map"',B.rail(0,l))
    before('<section class="ng-sec" id="pillars"',B.rail(1,l))
    before('<section class="ng-sec" id="compare"',B.rail(2,l))
    before('<section class="ng-sec" id="updates"',B.carpet(l))
    s=s.replace('</body>','<script>'+B.JS+'</script></body>',1)
    open(R+'pv-'+f,'w',encoding='utf8').write(s)
d=R+'img/iran-visual'; os.makedirs(d,exist_ok=True)
for x in os.listdir('/home/claude/iv/img'): shutil.copy('/home/claude/iv/img/'+x,d)
