"""Audit all indexed articles, including published language twins. Reports only; no mass deletion."""
import json,re,datetime,subprocess,sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from image_quality import problem
import fa_only
ROOT=Path(__file__).resolve().parent.parent
LANGS=("en","ar","zh","tr","ru","pt","es","fr","de")
class MainImages(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.main=False; self.images=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="main":self.main=True
        if tag=="img" and self.main:
            src=a.get("src","")
            if src and not src.startswith(("brand/","data:")) and "logo" not in src.lower():
                self.images.append(src)
    def handle_endtag(self,tag):
        if tag=="main":self.main=False
def check(path):
    parser=MainImages(); parser.feed(path.read_text(encoding="utf-8"))
    if not parser.images:return "no in-article image",[]
    good=[]; bad=[]
    for src in dict.fromkeys(parser.images):
        url=urlsplit(src)
        if url.scheme or url.netloc:
            bad.append(f"{src}: external/unverified");continue
        rel=url.path.lstrip("/")
        if rel=="og-site.jpg" or rel.startswith("editorial/_desk-"):
            bad.append(f"{src}: generic placeholder");continue
        err=problem(rel)
        if err:bad.append(f"{src}: {err}")
        else:good.append(rel)
    if not good:return "no verified article-specific cover",bad
    return None,bad
def audit():
    index=json.loads((ROOT/"search-index.json").read_text(encoding="utf-8"))
    rows=[]; total=0; invalid=0
    for e in index:
        if e.get("k")!="story":continue
        stem=e["u"][:-5]
        for name in (e["u"],*(stem+"."+l+".html" for l in LANGS)):
            p=ROOT/name
            if not p.exists():continue
            total+=1
            err,details=check(p)
            if err or details:
                invalid+=bool(err)
                rows.append(dict(page=name,problem=err,details=details))
    result=dict(checked=datetime.datetime.now(datetime.timezone.utc).isoformat(),article_pages=total,no_verified_cover=invalid,flagged_pages=len(rows),issues=rows)
    (ROOT/"data/editorial-image-audit.json").write_text(json.dumps(result,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
    print(f"Audited {total} article editions; {invalid} lack a verified cover; {len(rows)} flagged. Visual relevance still needs editorial review.")
def article_gate(base):
    """Stop new reports or changed article image sets when no specific local cover passes.
    Existing unchanged legacy images are audited separately, so metadata-only maintenance is not blocked.
    """
    paths=subprocess.check_output(["git","diff","--name-only","--diff-filter=AM",base,"HEAD","--","*.html"],cwd=ROOT,text=True).splitlines()
    index=json.loads((ROOT/"search-index.json").read_text(encoding="utf-8"))
    stories={e["u"] for e in index if e.get("k")=="story"}
    def is_article(name,s):
        canonical=re.sub(r"\.(en|ar|zh|tr|ru|pt|es|fr|de)\.html$",".html",name)
        return canonical in stories or bool(re.search(r'"@type"\s*:\s*"(?:NewsArticle|Article)"',s))
    def images(s):
        p=MainImages();p.feed(s);return p.images
    failed=[]
    for name in paths:
        path=ROOT/name
        if not path.is_file() or "/" in name:continue
        src=path.read_text(encoding="utf-8")
        if not is_article(name,src):continue
        old=subprocess.run(["git","show",base+":"+name],cwd=ROOT,text=True,capture_output=True)
        if old.returncode==0 and is_article(name,old.stdout) and images(fa_only.restore(old.stdout))==images(fa_only.restore(src)):
            continue
        err,details=check(path)
        if err:failed.append((name,err,details))
    for name,err,details in failed:print("STOP:",name,err,details)
    if failed:raise SystemExit(1)
    print("New articles and modified article image sets passed the technical cover check.")
if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--gate":article_gate(sys.argv[2])
    else:audit()
