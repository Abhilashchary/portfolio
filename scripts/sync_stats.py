import json, os, re, pathlib, datetime, urllib.request
P=pathlib.Path("stats.json")
d=json.loads(P.read_text())
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
def get(url, body=None, token=None):
    h={"User-Agent":"CodeResol-Portfolio/1.0","Accept":"application/json"}
    if token: h["Authorization"]="Bearer "+token
    if body: h["Content-Type"]="application/json"
    with urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(body).encode() if body else None,headers=h),timeout=25) as r:
        return json.load(r)
def update(key,fn):
    try:
        values=fn()
        d[key].update(values,updated=now,status="synced")
    except Exception as exc:
        d[key]["status"]="cached" if d[key].get("updated") else "manual"
        print(key+": unavailable; retained previous values ("+type(exc).__name__+")")
def github():
    user=get("https://api.github.com/users/Abhilashchary",token=os.getenv("GITHUB_TOKEN"))
    public=user["public_repos"]
    assert isinstance(public,int) and public>=0
    return {"public":public,"followers":user["followers"]}
def cf():
    x=get("https://codeforces.com/api/user.info?handles=vadlaabhilashchary3333")["result"][0]
    return {"rating":int(x["rating"]),"maxRating":int(x["maxRating"])}
def lc():
    x=get("https://leetcode.com/graphql",{"query":"query { userContestRanking(username: \"coderesol\") { rating topPercentage } }"})["data"]["userContestRanking"]
    assert 0<=x["topPercentage"]<=100 and x["rating"]>0
    return {"rating":round(x["rating"]),"top":round(x["topPercentage"],2)}
update("github",github)
update("codeforces",cf)
update("leetcode",lc)
for key in ("codechef","smart"): d[key]["status"]="manual"
d["github"]["privateStatus"]="manual"
P.write_text(json.dumps(d,indent=2)+"\n")
p=pathlib.Path("README.md")
if p.exists():
    def stamp(k):
        x=d[k]
        return (x.get("status","manual")+" · "+(x.get("updated") or "not yet synchronized"))
    g=d["github"]; l=d["leetcode"]; c=d["codeforces"]
    block="<!-- SYNC:START -->\n### ⚔ Scheduled statistics\n\n| Platform | Value | Source status |\n|:--|:--|:--|\n"
    for name,value,key in [("GitHub public repositories",g["public"],"github"),("LeetCode",str(l["rating"])+" · top "+str(l["top"])+"%","leetcode"),("Codeforces",c.get("rating","Not yet available"),"codeforces"),("CodeChef",d["codechef"]["rating"],"codechef"),("Smart Interviews",str(d["smart"]["rank"])+" · score "+str(d["smart"]["score"]),"smart")]:
        block+=f"| {name} | {value} | {stamp(key)} |\n"
    block+="\nPrivate repository count remains a manually recorded snapshot.\n<!-- SYNC:END -->"
    s=p.read_text()
    s=re.sub(r"<!-- SYNC:START -->.*?<!-- SYNC:END -->",lambda _:block,s,flags=re.S)
    p.write_text(s)
