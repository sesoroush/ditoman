import json,os
from PIL import Image,ImageFilter
S='/home/claude/shots/got/full-%s.jpg'
def crop(im,r,fx=.5,fy=.5):
    w,h=im.size
    if w/h>r: nw=int(h*r); x=int((w-nw)*fx); return im.crop((x,0,x+nw,h))
    nh=int(w/r); y=int((h-nh)*fy); return im.crop((0,y,w,y+nh))
tot=0
def save(im,name,w,q):
    global tot
    im=im.convert('RGB'); h=round(im.height*w/im.width); im.resize((w,h),Image.LANCZOS).save(f'img/{name}.webp',quality=q,method=6); tot+=os.path.getsize(f'img/{name}.webp')
# hero: wide for computers, tall for phones
for n,fx,fy,mx in [('kharraqan-stars',.5,.62,.44),('lut-sunset',.5,.75,.62),('damavand',.5,.55,.45),('reza-night',.5,.75,.72),('zanbil',.5,.62,.5)]:
    im=Image.open(S%n).convert('RGB'); save(crop(im,2.0,fx,fy),'hero-'+n,1920,74); save(crop(im,.8,mx,.7),'hero-'+n+'-m',760,70)
for n,fx,fy in [('darak',.55,.5),('lorestan-horses',.5,.6),('hara',.5,.6),('babak',.5,.5),('surt',.5,.6),('forest',.5,.6),('oman-sea',.5,.6),('lut-stars',.5,.8),('sialk',.5,.5),('zanbil2',.5,.5),('luristan',.5,.5),('ganjnameh',.5,.6),('shushtar2',.5,.6),('bam',.6,.5),('soltaniyeh',.5,.4),('yazd-mosque',.5,.5),('yazd',.5,.6),('reza-hall',.5,.5),('qom',.5,.6),('jameh-isfahan',.5,.6),('nasir',.5,.5),('hafez-stars',.5,.6),('saadi',.5,.5),('ferdowsi',.5,.4),('khayyam',.5,.75),('weaver',.5,.8),('loom',.5,.6),('kashan',.5,.5)]:
    im=Image.open(S%n).convert('RGB'); save(crop(im,4/3,fx,fy),n,960,72)
# carpets as backgrounds: the Ardabil field, and its border as a strip
a=Image.open(S%'ardabil').convert('RGB'); W,H=a.size; print(W,H)
save(a.crop((int(W*.04),int(H*.07),int(W*.96),int(H*.93))),'ardabil-field',1800,66)
b=a.crop((int(W*.14),int(H*.047),int(W*.86),int(H*.142))); b.save('border-test.png'); save(b,'ardabil-border',1800,70)
for n in ('ibex','sukhteh'):
    im=Image.open(S%n).convert('RGB'); w,h=im.size
    if n=='sukhteh': im=im.crop((0,int(h*.12),w,int(h*.92)))
    b=crop(im,4/3).resize((960,720)).filter(ImageFilter.GaussianBlur(60)); b=Image.blend(b,Image.new('RGB',b.size,(16,20,22)),.45)
    f=im.copy(); f.thumbnail((960,700)); b.paste(f,((960-f.width)//2,10)); save(b,n,960,76)
print('MB',tot/1e6)
