import os, json, pathlib, urllib.request, datetime
rows=[]
for page in range(1,21):
    req=urllib.request.Request(f"https://api.github.com/users/Abhilashchary/repos?per_page=100&page={page}",headers={"User-Agent":"Portfolio", **({"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"]} if os.getenv("GITHUB_TOKEN") else {})})
    with urllib.request.urlopen(req,timeout=25) as response:
        batch=json.load(response)
    if not isinstance(batch,list): raise ValueError("Invalid repository response")
    rows.extend({k:r[k] for k in ("name","description","language","stargazers_count","forks_count","created_at","pushed_at")} for r in batch if r.get("private") is False and r["owner"]["login"].lower()=="abhilashchary")
    if len(batch)<100: break
rows.sort(key=lambda r:r["pushed_at"],reverse=True)
pathlib.Path("data/repositories.json").write_text(json.dumps({"updated":datetime.datetime.now(datetime.timezone.utc).isoformat(),"repositories":rows},indent=2)+"\n")
