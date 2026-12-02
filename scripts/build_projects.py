import json,re,pathlib,sys
p=pathlib.Path("index.html")
html=p.read_text()
rows=json.loads(pathlib.Path("data/projects.json").read_text())
pattern=r'<article class="project[^"]*"[^>]*>[\s\S]*?</article>'
matches=list(re.finditer(pattern,html))
assert len(matches)==len(rows)==9
assert [x["order"] for x in rows]==list(range(1,10))
it=iter(rows)
out=re.sub(pattern,lambda m:next(it)["html"],html)
if "--check" in sys.argv:
    assert out==html,"Run python3 scripts/build_projects.py"
else:
    p.write_text(out)
