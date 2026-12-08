"""Regression check for independently translated pages and article metadata."""
import json,re
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[2]
class Main(HTMLParser):
    def __init__(self):
        super().__init__();self.inside=False;self.text=[]
    def handle_starttag(self,tag,attrs):
        if tag=="main":self.inside=True
    def handle_endtag(self,tag):
        if tag=="main":self.inside=False
    def handle_data(self,data):
        if self.inside:self.text.append(data)
def check():
    for stem in ("who-owns-the-news","fact-check","account"):
        for lang in ("fa","en"):
            name=stem+(".en" if lang=="en" else "")+".html"
            s=(ROOT/name).read_text(encoding="utf-8")
            # A native-language switch label is intentional, not untranslated article content.
            # Exempt only the exact Persian switch to this page; all other Persian text still fails.
            text_source=s.replace(f'<a href="{stem}.html" hreflang="fa">فارسی</a>', f'<a href="{stem}.html" hreflang="fa">Persian</a>') if lang=="en" else s
            parser=Main();parser.feed(text_source)
            body=" ".join(parser.text)
            assert len(body)>100,name
            if lang=="en":
                assert not re.search(r"[\u0600-\u06ff]",body), f"Persian in English article body: {name}"
            pairs=re.findall(r'<link\b[^>]*hreflang="([^"]+)"[^>]*href="([^"]+)"',s)
            expected={"fa":"https://ditoman.com/"+stem+".html","en":"https://ditoman.com/"+stem+".en.html","x-default":"https://ditoman.com/"+stem+".html"}
            assert len(pairs)==3 and dict(pairs)==expected,(name,pairs)
            if stem=="who-owns-the-news":
                articles=[]
                for raw in re.findall(r'<script\b[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',s,re.S):
                    obj=json.loads(raw)
                    for x in obj.get("@graph",[obj]):
                        if x.get("@type") in ("Article","NewsArticle"):articles.append(x)
                assert len(articles)==1,(name,len(articles))
                assert articles[0]["inLanguage"]==lang,name
                assert articles[0]["mainEntityOfPage"]==expected[lang],name
                assert "photos/who-owns-the-news/photo-800.webp" in s,name
    print("Independent FA/EN content, hreflang, article schema and repaired photo passed.")
if __name__=="__main__":check()
