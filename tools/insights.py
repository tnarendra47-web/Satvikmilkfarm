#!/usr/bin/env python3
"""Pull Instagram + Facebook + Threads stats for the Satvik Social Dashboard.
Token is injected by the proxy; nothing secret is stored. Writes dashboard/data/*.json"""
import json, os, re, sys, time, urllib.request, urllib.parse
G="https://graph.facebook.com/v21.0"; IG="17841473536422005"; PAGE="1418221271367265"
OUT=os.path.join(os.path.dirname(__file__),"..","dashboard","data"); os.makedirs(OUT,exist_ok=True)
def get(url,params=None):
    if params: url+="?"+urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url,timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        try: return json.load(e)
        except Exception: return {"error":str(e)}
def topic(cap):
    c=(cap or "").lower()
    rules=[("News","in the news|racket|seized"),("Myth","^myth|myth:"),("Quiz","quiz|^answer"),
           ("Home check","purity check|home test|home check"),("Founders & team","founder|meet the team"),
           ("Announcement","calling creators|milestone|coming soon"),("Product","^.{0,60}(ghee|paneer|curd|chaas|dahi|lassi|sambrani)"),
           ("Awareness","really milk|real milk|adulterat"),("Announcement","calling creators|milestone|coming soon"),
           ("Product","ghee|paneer|curd|chaas|dahi|butter|dhoop|sambrani|lassi"),
           ("Farm life","cow|calf|gir|buffalo|farm|feed|morning|doodh|દૂધ")]
    for name,pat in rules:
        if re.search(pat,c): return name
    return "Other"
def lang(cap): return "3-language" if re.search(r"[ऀ-ॿ]",cap or "") and re.search(r"[઀-૿]",cap or "") else "English"
def main():
    acc=get(f"{G}/{IG}",{"fields":"username,followers_count,follows_count,media_count"})
    media=[]; url=f"{G}/{IG}/media"; p={"fields":"id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count,thumbnail_url,media_url","limit":50}
    while url:
        d=get(url,p); p=None; media+=d.get("data",[]); url=d.get("paging",{}).get("next")
    try: OV=json.load(open(os.path.join(OUT,"..","topic_overrides.json")))
    except Exception: OV={}
    posts=[]
    for m in media:
        reel=m.get("media_product_type")=="REELS"
        mets="reach,saved,shares,total_interactions,views" + (",ig_reels_avg_watch_time" if reel else "")
        ins=get(f"{G}/{m['id']}/insights",{"metric":mets})
        v={x["name"]:x["values"][0]["value"] for x in ins.get("data",[])}
        if "error" in ins and reel:
            ins=get(f"{G}/{m['id']}/insights",{"metric":"reach,saved,shares,total_interactions,views"}); v={x["name"]:x["values"][0]["value"] for x in ins.get("data",[])}
        cap=m.get("caption") or ""
        fmt={"CAROUSEL_ALBUM":"Carousel","VIDEO":"Reel","IMAGE":"Image"}.get(m["media_type"],m["media_type"])
        posts.append({"id":m["id"],"date":m["timestamp"],"format":fmt,"topic":OV.get(m["id"],topic(cap)),"language":lang(cap),
            "hour_ist":(int(m["timestamp"][11:13])*60+int(m["timestamp"][14:16])+330)//60%24,"title":re.sub(r"\s+"," ",cap.split("\n")[0])[:90],"link":m["permalink"],
            "likes":m.get("like_count",0),"comments":m.get("comments_count",0),"reach":v.get("reach",0),"views":v.get("views",0),
            "saves":v.get("saved",0),"shares":v.get("shares",0),"interactions":v.get("total_interactions",0),
            "avg_watch_s":round(v.get("ig_reels_avg_watch_time",0)/1000,1) if v.get("ig_reels_avg_watch_time") else None})
    now=int(time.time()); since=now-29*86400; days={}
    for met in ["reach","follower_count"]:
        d=get(f"{G}/{IG}/insights",{"metric":met,"period":"day","since":since,"until":now})
        for x in (d.get("data") or [{}])[0].get("values",[]):
            days.setdefault(x["end_time"][:10],{})[met]=x["value"]
    tv=get(f"{G}/{IG}/insights",{"metric":"reach,profile_views,accounts_engaged,total_interactions,website_clicks,views","period":"day","metric_type":"total_value","since":now-28*86400,"until":now})
    totals28={x["name"]:x.get("total_value",{}).get("value",0) for x in tv.get("data",[])}
    tv7=get(f"{G}/{IG}/insights",{"metric":"reach,profile_views,accounts_engaged,total_interactions,website_clicks,views","period":"day","metric_type":"total_value","since":now-7*86400,"until":now})
    totals7={x["name"]:x.get("total_value",{}).get("value",0) for x in tv7.get("data",[])}
    cities=[]
    dem=get(f"{G}/{IG}/insights",{"metric":"follower_demographics","period":"lifetime","metric_type":"total_value","breakdown":"city"})
    try:
        cities=sorted(({"city":r["dimension_values"][0],"followers":r["value"]} for r in dem["data"][0]["total_value"]["breakdowns"][0]["results"]),key=lambda r:-r["followers"])
    except Exception: pass
    daily=[{"date":k,"reach":v.get("reach",0),"new_followers":v.get("follower_count",0)} for k,v in sorted(days.items())]
    summary=[{"metric":"followers","value":acc.get("followers_count",0)},{"metric":"posts","value":acc.get("media_count",0)}]
    summary+=[{"metric":k+"_7d","value":v} for k,v in totals7.items()]+[{"metric":k+"_28d","value":v} for k,v in totals28.items()]
    fb=get(f"{G}/{PAGE}",{"fields":"followers_count"})
    summary.append({"metric":"fb_followers","value":fb.get("followers_count",0)})
    th=get("https://graph.threads.net/v1.0/27322674640763079/threads_insights",{"metric":"followers_count,views,likes,replies"})
    for x in th.get("data",[]):
        val=x.get("total_value",{}).get("value") if "total_value" in x else sum(v["value"] for v in x.get("values",[]))
        summary.append({"metric":"threads_"+x["name"].replace("_count",""),"value":val})
    
    for name,rows in [("posts",posts),("daily",daily),("summary",summary),("cities",cities)]:
        with open(os.path.join(OUT,name+".json"),"w") as f: json.dump(rows,f,ensure_ascii=False,separators=(",",":"))
    print(f"posts={len(posts)} daily={len(daily)} cities={len(cities)} followers={acc.get('followers_count')}")
if __name__=="__main__": main()
