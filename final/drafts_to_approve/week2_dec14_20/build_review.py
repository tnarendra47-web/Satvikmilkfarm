import json, html, glob
P = json.load(open("posts.json"))
NOTE = {
 "d10_1300_store_paneer": "Replaces “News: fake paneer seized in raids”. A news post would need recent, verified reports; this tips card is safer.",
 "d10_1900_our_paneer": "Please confirm: is this how you make your paneer, and is paneer on sale now?",
 "d13_1300_report_paneer": "Same idea as last Sunday’s report-it post, now for paneer.",
 "d14_1300_talk_to_us": "Replaces “Meet the founders: Charmi”. That post needs a real photo and a short quote from Charmi; send them and I’ll swap it back.",
}
KIND = {"carousel": "Carousel · English, Hindi, Gujarati", "single": "Single image · English"}
SLOT = {"08:00": "8 AM", "13:00": "1 PM", "19:00": "7 PM"}
days = {}
for p in P: days.setdefault(p["date"], []).append(p)
def slides(p):
    if p["kind"] == "single":
        fs = [f"web_w2_{p['key']}.jpg"]
    else:
        fs = [f"web_w2_{p['key']}_{l}.jpg" for l in ("en", "hi", "gu")]
    return fs
out = []
for d, ps in days.items():
    cards = []
    for p in ps:
        fs = slides(p)
        imgs = "".join(f'<img src="{f}" alt="{html.escape(p["key"])} slide {i+1}" loading="lazy">' for i, f in enumerate(fs))
        note = f'<p class="note">{html.escape(NOTE[p["key"]])}</p>' if p["key"] in NOTE else ""
        n = f'<span class="cnt">{len(fs)} slides, swipe</span>' if len(fs) > 1 else ""
        cards.append(f'''<article class="post"><header><b>{SLOT[p["slot"]]}</b><span>{KIND[p["kind"]]}</span></header>
<div class="sl">{imgs}</div>{n}{note}<pre>{html.escape(p["caption"])}</pre></article>''')
    extra = ""
    if d.startswith("Sun 20"):
        extra = '<p class="also">Also on Sun 20 Dec: the Christmas Sambrani reel at 9 AM, already approved and scheduled.</p>'
    out.append(f'<section class="day"><h2>{d}</h2>{extra}<div class="posts">{"".join(cards)}</div></section>')
page = open("review_template.html").read().replace("%%DAYS%%", "\n".join(out))
open("review.html", "w").write(page)
print("ok", len(P))
