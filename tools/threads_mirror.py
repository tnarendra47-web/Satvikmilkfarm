#!/usr/bin/env python3
"""Mirror owner-approved Instagram posts from @satvik_milk_farm to Threads.
  threads_mirror.py backfill  -> copy every live IG post (oldest first) not yet on Threads
  threads_mirror.py mirror    -> same, used on schedule; prints "no new posts" if nothing
  threads_mirror.py status
Captions: the cleaned Facebook caption is used when one exists (fb_queue.json), hashtags are
removed and #SatvikMilkFarm is the only tag, trimmed to 500 characters.
Skipped: third-party-music reels (never without asking), posts the owner kept off Facebook.
Tokens come from the proxy (graph.facebook.com and graph.threads.net); never print them."""
import json, re, sys, time, urllib.parse, urllib.request
IG = "17841473536422005"
FB = "https://graph.facebook.com/v21.0"
TH = "https://graph.threads.net/v1.0"
Q = "/home/user/satvik-instagram/threads_queue.json"
FBQ = "/home/user/satvik-instagram/fb_queue.json"
SKIP_WORDS = ()  # owner, 13 Dec 2026: every video goes to all 3 platforms
SKIP_IDS = {"17935467648061352": "dhoop cups post, owner kept it off Facebook (product status unknown)"}
TAG = "#SatvikMilkFarm"

def req(url, data=None):
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=body), timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(e.read().decode()[:400])

def clean(cap):
    cap = (cap or "").replace("%23", "#")
    H = r"#\s?(?=\w*[^\W\d_])([^\s#]+)"
    words = re.findall(H, cap)
    text = re.sub(H, "", cap)
    text = "\n".join(l.rstrip() for l in text.splitlines())
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    if len(text) < 25 and words:  # caption was only hashtags: keep them as plain words
        w = [x for x in words if x.lower() not in ("satvik", "satvikmilkfarm")]
        text = " · ".join(dict.fromkeys([text] * bool(text) + [re.sub(r"(?<=[a-z])(?=[A-Z])", " ", x) for x in w]))
    room = 500 - len(TAG) - 2
    if len(text) > room:
        cut = text[:room]
        p = max(cut.rfind(". "), cut.rfind("\n"), cut.rfind("। "))
        text = (cut[:p + 1] if p > room * 0.5 else cut[:room - 1] + "…").rstrip()
    return (text + "\n\n" + TAG).strip()

def wait(cid):
    for _ in range(40):
        s = req(f"{TH}/{cid}?fields=status,error_message")
        if s.get("status") == "FINISHED": return
        if s.get("status") in ("ERROR", "EXPIRED"): raise RuntimeError(str(s))
        time.sleep(6)
    raise RuntimeError("timeout waiting for " + cid)

def container(kind, url, extra):
    d = {"media_type": kind, ("video_url" if kind == "VIDEO" else "image_url"): url, **extra}
    return req(f"{TH}/me/threads", d)["id"]

def publish(m, text):
    if m["media_type"] == "CAROUSEL_ALBUM":
        kids = req(f"{FB}/{m['id']}/children?fields=media_type,media_url")["data"]
        ids = [container("VIDEO" if k["media_type"] == "VIDEO" else "IMAGE", k["media_url"], {"is_carousel_item": "true"}) for k in kids]
        for i in ids: wait(i)
        cid = req(f"{TH}/me/threads", {"media_type": "CAROUSEL", "children": ",".join(ids), "text": text})["id"]
    else:
        cid = container("VIDEO" if m["media_type"] == "VIDEO" else "IMAGE", m["media_url"], {"text": text})
    wait(cid)
    tid = req(f"{TH}/me/threads_publish", {"creation_id": cid})["id"]
    link = req(f"{TH}/{tid}?fields=permalink").get("permalink", "")
    return tid, link

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    try: q = json.load(open(Q))
    except FileNotFoundError: q = []
    if cmd == "status":
        for x in q: print(x["ig_date"], x["ig_id"], x.get("threads_id") or x.get("skipped"), x.get("permalink", ""))
        return
    # Owner, 8 Dec: Threads blocked posting; wait 48 hours before trying again.
    PAUSE_UNTIL = "2026-12-10T14:00:00Z"
    if time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) < PAUSE_UNTIL:
        print("Threads paused until", PAUSE_UNTIL, "(owner asked to wait 48 hours): nothing posted"); return
    done = {x["ig_id"] for x in q}
    fbcap = {x["ig_id"]: x["caption"] for x in json.load(open(FBQ)) if x.get("caption") and not x["caption"].startswith("(")}
    media = req(f"{FB}/{IG}/media?fields=id,media_type,media_url,timestamp,caption&limit=100")["data"]
    done = {x["ig_id"] for x in q if x.get("threads_id") or not x.get("failed") or x["failed"] >= 3}
    new = [m for m in reversed(media) if m["id"] not in done]
    # Threads blocks new accounts that post many times in a row ("action is blocked", 8 Dec):
    # copy at most 2 per run (3 runs a day), oldest first, and stop the run at the first block.
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    fails = {x["ig_id"]: x for x in q if x.get("failed")}
    n = 0
    for m in new:
        if n >= limit: break
        if fails.get(m["id"], {}).get("failed", 0) >= 3: continue  # gave up: reported to the owner
        cap = fbcap.get(m["id"], m.get("caption") or "")
        item = {"ig_id": m["id"], "ig_date": m["timestamp"][:10]}
        why = SKIP_IDS.get(m["id"]) or ("third-party music: ask the owner" if any(w in (m.get("caption") or "").lower() + cap.lower() for w in SKIP_WORDS) else None)
        if why:
            item["skipped"] = why; q.append(item); json.dump(q, open(Q, "w"), ensure_ascii=False, indent=1)
            print("skipped", m["id"], why); continue
        text = clean(cap)
        try:
            tid, link = publish(m, text)
        except RuntimeError as e:
            err = str(e)
            f = fails.get(m["id"])
            if not f:
                f = dict(item, failed=0); q.append(f); fails[m["id"]] = f
            blocked = "2207051" in err or "action is blocked" in err
            if not blocked: f["failed"] += 1
            f["last_error"] = err[:300]; json.dump(q, open(Q, "w"), ensure_ascii=False, indent=1)
            print("FAILED", m["id"], err[:200])
            if blocked:
                print("BLOCKED by Threads: stopping this run, will try again next run"); return
            continue
        if m["id"] in fails: q.remove(fails[m["id"]])
        item.update(threads_id=tid, permalink=link, text=text)
        q.append(item); json.dump(q, open(Q, "w"), ensure_ascii=False, indent=1)
        print("posted", m["id"], link); n += 1
        time.sleep(60)
    if not new: print("no new posts")

if __name__ == "__main__":
    main()
