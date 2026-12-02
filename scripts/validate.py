import pathlib,re,json
from html.parser import HTMLParser
class Check(HTMLParser):
    def __init__(self): super().__init__(); self.ids=[]; self.anchors=[]; self.frames=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:self.ids.append(a["id"])
        if tag=="a" and a.get("href","").startswith("#"):self.anchors.append(a["href"][1:])
        if tag=="iframe":
            assert a.get("title"),"Missing iframe title"
            self.frames+=bool(a.get("data-live-src"))
        for key in ("src","href","data-src"):
            v=a.get(key,"").split("?")[0]
            if v.startswith(("assets/","css/","js/")):assert pathlib.Path(v).is_file(),v
p=Check();p.feed(pathlib.Path("index.html").read_text())
assert len(p.ids)==len(set(p.ids))
assert set(p.anchors)-{""}<=set(p.ids)
assert p.frames==8
projects=json.loads(pathlib.Path("data/projects.json").read_text())
assert len(projects)==9 and [x["order"] for x in projects]==list(range(1,10))
print("Static validation passed")
