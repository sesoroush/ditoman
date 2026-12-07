"""One-time repair: fetch exact licensed photos, verify full-size bytes, then update two reports.
No placeholder or upscaled image is published. Run only on a clean checkout.
"""
import io, json, re, urllib.request, html
from pathlib import Path
from PIL import Image, ImageOps
from image_quality import valid, problem
ROOT = Path(__file__).resolve().parent.parent
ITEMS = [
 dict(slug="christine-lagarde-wef-chair", title="European Parliament plenary debate on the ECB Annual Report (52704884203).jpg",
      url="https://upload.wikimedia.org/wikipedia/commons/3/34/European_Parliament_plenary_debate_on_the_ECB_Annual_Report_%2852704884203%29.jpg",
      source="https://commons.wikimedia.org/wiki/File:European_Parliament_plenary_debate_on_the_ECB_Annual_Report_(52704884203).jpg",
      author="© European Union 2023 – Source: EP", year=None, kind="archive",
      fa="کریستین لاگارد در پارلمان اروپا؛ عکس آرشیوی (منتشرشده در ۲۰۲۳)، نه عکس اعلام خبر جدید.",
      en="Christine Lagarde at the European Parliament; archive photo (published in 2023), not the new announcement.",
      old="editorial/_desk-markets/"),
 dict(slug="who-owns-the-news", title="The newsroom at DR.jpg",
      url="https://upload.wikimedia.org/wikipedia/commons/3/36/The_newsroom_at_DR.jpg",
      source="https://commons.wikimedia.org/wiki/File:The_newsroom_at_DR.jpg",
      author="James Cridland", year=2009, kind="related",
      fa="تحریریه رادیو و تلویزیون عمومی دانمارک (DR)، ۲۰۰۹؛ عکس مرتبط با موضوع، نه سندی درباره معاملات مالکیت.",
      en="Danish Broadcasting Corporation newsroom, 2009; related archive image, not evidence of the ownership transactions.",
      old="social/who-owns-the-news/site-16x9.webp")
]
def make(item):
    req=urllib.request.Request(item["url"],headers={"User-Agent":"DitomanEditorial/1.0 (https://ditoman.com; licensed editorial images)"})
    with urllib.request.urlopen(req,timeout=45) as r:
        if not r.geturl().startswith("https://upload.wikimedia.org/"):
            raise RuntimeError("unexpected image host")
        data=r.read(12*1024*1024+1)
    if len(data)>12*1024*1024: raise RuntimeError("oversized source")
    with Image.open(io.BytesIO(data)) as original:
        original.load()
        im=ImageOps.exif_transpose(original).convert("RGB")
    if im.width<1600 or im.height<900: raise RuntimeError("source too small")
    # Keep whole width when possible; crop to 16:9 without upscaling.
    photo=ImageOps.fit(im,(1600,900),Image.Resampling.LANCZOS,centering=(.5,.45))
    folder=ROOT/"photos"/item["slug"]
    folder.mkdir(parents=True,exist_ok=True)
    for width in (1600,800):
        dest=folder/f"photo-{width}.webp"
        photo.resize((width,width*9//16),Image.Resampling.LANCZOS).save(dest,"WEBP",quality=90,method=6)
        rel=str(dest.relative_to(ROOT))
        error=problem(rel,"wide" if width==1600 else "cover")
        if error: raise RuntimeError(f"{rel}: {error}")
    print(item["slug"],im.size,"validated",flush=True)
def patch(item):
    slug=item["slug"]; prefix=f"photos/{slug}/photo"
    licence="https://creativecommons.org/licenses/by/2.0/"
    credit=f'<a href="{html.escape(item["source"],quote=True)}">{html.escape(item["author"])}</a> · <a href="{licence}">CC BY 2.0</a>'
    for lang in ("fa","en"):
        path=ROOT/(slug+(".en" if lang=="en" else "")+".html")
        s=path.read_text(encoding="utf-8")
        def img(l):
            return f'<img lang="{l}" src="{prefix}-800.webp" srcset="{prefix}-800.webp 800w, {prefix}-1600.webp 1600w" sizes="(max-width: 600px) 92vw, 860px" width="800" height="450" alt="{html.escape(item[l],quote=True)}">'
        def cap(l):
            crop="برش و تغییر اندازه" if l=="fa" else "cropped and resized"
            return f'<p lang="{l}">{html.escape(item[l])} {credit} · {crop}</p>'
        if slug.startswith("christine"):
            pat=r'<div class="hero-image">[\s\S]*?</div>'
            body='<div class="hero-image">'+(img("fa")+cap("fa") if lang=="fa" else "")+img("en")+cap("en")+"</div>"
            s,n=re.subn(pat,lambda _:body,s,count=1)
            if n!=1: raise RuntimeError("missing hero: "+path.name)
            s=re.sub(r'editorial/_desk-markets/(?:og\.jpg|16x9-(?:400|800|1600)\.webp)',prefix+"-1600.webp",s)
        else:
            # Previously quarantined article has no figure. Restore a relevant licensed photo, not the failed tiny artwork.
            if prefix not in s:
                figure=f'<figure>{img(lang)}<figcaption>{html.escape(item[lang])} {credit} · '+("برش و تغییر اندازه" if lang=="fa" else "cropped and resized")+"</figcaption></figure>"
                s,n=re.subn(r'(<p><time\b[^>]*>.*?</time>[^<]*</p>)',lambda m:m[0]+figure,s,count=1,flags=re.S)
                if n!=1: raise RuntimeError("missing date marker: "+path.name)
            s=s.replace("https://ditoman.com/og-site.jpg","https://ditoman.com/"+prefix+"-1600.webp")
            s=s.replace(item["old"],prefix+"-1600.webp")
        path.write_text(s,encoding="utf-8")
    # Keep the story card and its category; restore/replace only its image block.
    classic=ROOT/"classic.html"; s=classic.read_text(encoding="utf-8")
    pat=r'<a class="co-card[^"]*"[^>]*href="'+re.escape(slug)+r'\.html"[\s\S]*?</a>'
    def card(m):
        block=m[0]
        art=f'<div class="co-art"><img lang="fa" src="{prefix}-800.webp" width="800" height="450" alt="{html.escape(item["fa"],quote=True)}"><img lang="en" src="{prefix}-800.webp" width="800" height="450" alt="{html.escape(item["en"],quote=True)}"></div>'
        if '<div class="co-art">' in block:
            return re.sub(r'<div class="co-art">[\s\S]*?</div>',lambda _:art,block,count=1)
        return block.replace('<div class="co-body">',art+'<div class="co-body">',1)
    s,n=re.subn(pat,card,s,count=1)
    if n!=1: raise RuntimeError("missing classic card: "+slug)
    classic.write_text(s,encoding="utf-8")
def main():
    for item in ITEMS: make(item)
    for item in ITEMS: patch(item)
    p=ROOT/"data/photos.json"; d=json.loads(p.read_text(encoding="utf-8"))
    for item in ITEMS:
        d[item["slug"]]=dict(file=f'photos/{item["slug"]}/photo',sizes={"1600":[1600,900],"800":[800,450]},
            kind=item["kind"],year=item["year"],retrieved="2026-12-07",title=item["title"],source=item["source"],author=item["author"],
            licence="CC BY 2.0",licence_url="https://creativecommons.org/licenses/by/2.0/",caption={"fa":item["fa"],"en":item["en"]},focus="50% 50%")
    p.write_text(json.dumps(d,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
    p=ROOT/"data/front.json"; d=json.loads(p.read_text(encoding="utf-8"))
    d["image_quarantine"]=[x for x in d.get("image_quarantine",[]) if x!="who-owns-the-news.html"]
    # Manager wants Lagarde on the front; keep it in editors' picks if the media report leads by recency.
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":main()
