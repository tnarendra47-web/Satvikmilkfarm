import json, html
P = json.load(open("posts.json"))
NOTE = {
 "d17_1300_store_ghee": "Replaces “News: adulterated ghee seized”. A news post would need recent, verified reports; this tips card is safer.",
 "d17_1900_ghee_vs_butter": "Replaces “How our ghee is made”. That post needs your real method and photos; send them and I’ll swap it back.",
 "d18_0800_milk_to_ghee": "The general traditional method, not a claim about our ghee. No litre figure until you confirm one.",
 "d19_0800_christmas": "One-offs normally go through Canva, but its credits are out today, so this one is in the house format.",
 "d21_1300_winter_ghee": "Replaces “Meet the founders: Uday”. That post needs a real photo and a short quote from Uday; send them and I’ll swap it back.",
 "d19_1300_check8_butter_starch": "Uses the ghee-jar icon (there’s no butter icon). A butter photo would be better.",
}
KIND = {"carousel": "Carousel · English, Hindi, Gujarati", "single": "Single image · English"}
SLOT = {"08:00": "8 AM", "13:00": "1 PM", "19:00": "7 PM"}
days = {}
for p in P: days.setdefault(p["date"], []).append(p)
out = []
for d, ps in days.items():
    cards = []
    for p in ps:
        fs = [f"web_w3_{p['key']}.jpg"] if p["kind"] == "single" else [f"web_w3_{p['key']}_{l}.jpg" for l in ("en","hi","gu")]
        imgs = "".join(f'<img src="{f}" alt="{html.escape(p["key"])} slide {i+1}" loading="lazy">' for i, f in enumerate(fs))
        note = f'<p class="note">{html.escape(NOTE[p["key"]])}</p>' if p["key"] in NOTE else ""
        n = f'<span class="cnt">{len(fs)} slides, swipe</span>' if len(fs) > 1 else ""
        cards.append(f'''<article class="post"><header><b>{SLOT[p["slot"]]}</b><span>{KIND[p["kind"]]}</span></header>
<div class="sl">{imgs}</div>{n}{note}<pre>{html.escape(p["caption"])}</pre></article>''')
    out.append(f'<section class="day"><h2>{d}</h2><div class="posts">{"".join(cards)}</div></section>')
open("review.html","w").write(open("review_template.html").read().replace("%%DAYS%%","\n".join(out)))
print("ok", len(P))
