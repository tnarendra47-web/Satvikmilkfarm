#!/usr/bin/env python3
"""Copy Instagram posts to the Satvik Milk Farm Facebook page.

  fb_backlog.py mirror   -> post any NEW Instagram post (after the backlog snapshot) not yet on Facebook
  fb_backlog.py next     -> post the next pending backlog item from fb_queue.json
  fb_backlog.py status   -> show progress

The Graph API key is injected by the cloud proxy (never stored here). Uses curl.
Fresh media URLs are fetched from Instagram at post time (CDN links expire).
Reels mentioning third-party music (e.g. "Panchayat") are NOT mirrored automatically.
"""
import json, subprocess, sys, time
G = "https://graph.facebook.com/v21.0"
IG, PAGE = "17841473536422005", "1418221271367265"
Q = "/home/user/satvik-instagram/fb_queue.json"
SNAPSHOT_END = "2026-12-04T23:59:59+0000"   # backlog covers IG posts up to here
SKIP_WORDS = ("panchayat",)                 # third-party music: handle manually

_PT = None
def page_token():
    """Page access token derived at runtime from the proxy-injected System User token (never printed or stored)."""
    global _PT
    if _PT is None:
        out = subprocess.run(["curl", "-s", f"{G}/{PAGE}?fields=access_token"], capture_output=True, text=True).stdout
        _PT = json.loads(out).get("access_token", "")
    return _PT

def api(path, data=None):
    cmd = ["curl", "-s", f"{G}/{path}"]
    if data:
        cmd = ["curl", "-s", "-X", "POST", f"{G}/{path}"]
        if path.startswith(PAGE + "/"):
            cmd += ["--data-urlencode", f"access_token={page_token()}"]
        for k, v in data.items():
            cmd += ["--data-urlencode", f"{k}={v}"]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    return json.loads(out)

def post(item):
    m = api(f"{item['ig_id']}?fields=media_type,media_url,children%7Bmedia_type,media_url%7D")
    cap = item["caption"]
    if item["type"] == "photo":
        r = api(f"{PAGE}/photos", {"url": m["media_url"], "message": cap})
    elif item["type"] == "video":
        r = api(f"{PAGE}/videos", {"file_url": m["media_url"], "description": cap})
    else:  # album
        ids = []
        for ch in m["children"]["data"]:
            if ch["media_type"] != "IMAGE":
                continue
            ids.append(api(f"{PAGE}/photos", {"url": ch["media_url"], "published": "false"})["id"])
        data = {"message": cap}
        for i, fid in enumerate(ids):
            data[f"attached_media[{i}]"] = json.dumps({"media_fbid": fid})
        r = api(f"{PAGE}/feed", data)
    pid = r.get("post_id") or r.get("id")
    if not pid:
        raise SystemExit(f"FAILED item {item.get('n')}: {r}")
    item["fb_post_id"] = pid
    item["posted_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    return pid

def load():
    return json.load(open(Q))

def save(q):
    json.dump(q, open(Q, "w"), ensure_ascii=False, indent=1)

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    q = load()
    if cmd == "status":
        done = [x for x in q if x["fb_post_id"]]
        print(f"{len(done)}/{len(q)} posted")
        for x in q:
            print(x.get("n"), x["ig_date"], x["type"], "DONE" if x["fb_post_id"] else "pending", x["caption"][:50].replace("\n", " "))
    elif cmd == "next":
        for x in q:
            if not x["fb_post_id"] and not x.get("live"):
                pid = post(x); save(q); print("posted backlog", x["n"], pid); return
        print("backlog complete")
    elif cmd == "mirror":
        known = {x["ig_id"] for x in q}
        media = api(f"{IG}/media?fields=id,media_type,timestamp,caption&limit=25")["data"]
        new = [m for m in media if m["timestamp"] > SNAPSHOT_END and m["id"] not in known]
        for m in reversed(new):
            cap = m.get("caption") or ""
            t = {"IMAGE": "photo", "VIDEO": "video", "CAROUSEL_ALBUM": "album"}[m["media_type"]]
            item = {"n": None, "ig_id": m["id"], "ig_date": m["timestamp"][:10], "type": t,
                    "caption": cap, "fb_post_id": None, "live": True}
            if any(w in cap.lower() for w in SKIP_WORDS):
                item["fb_post_id"] = "SKIPPED_third_party_music"; q.append(item); save(q)
                print("skipped (third-party music):", m["id"]); continue
            q.append(item); save(q)
            pid = post(item); save(q); print("mirrored", m["id"], pid)
        for x in q:  # retry live items that failed earlier
            if x.get("live") and not x["fb_post_id"]:
                pid = post(x); save(q); print("mirrored (retry)", x["ig_id"], pid); new.append(x)
        if not new:
            print("no new Instagram posts")

if __name__ == "__main__":
    main()
