import json, html
P = json.load(open("posts.json"))
NOTE = {
 "d24_1900_reel_herd": "Replaces “Our chaas and lassi, made from our own curd”. That needs your real chaas and lassi photos; send them and I’ll swap it back.",
 "d28_1300_reel_calves": "Replaces “Meet the founders: Soni on the farm”. That needs a real photo and a short quote from Soni; send them and I’ll swap it back.",
 "d25_1300_myth_bright_sweets": "Replaces “Myth quick-fire: 3 myths in one carousel”, to keep the 3-language format.",
 "d23_0800_check10_silver_vark": "The DART test uses a flame, so the slide says to use tongs and keep children away.",
}
KIND = {"carousel": "Carousel · English, Hindi, Gujarati", "single": "Single image · English", "reel": "Reel · about 15 s · IG, FB, Threads, YouTube"}
SLOT = {"08:00": "8 AM", "13:00": "1 PM", "19:00": "7 PM"}
days = {}
for p in P: days.setdefault(p["date"], []).append(p)
out = []
for d, ps in days.items():
    cards = []
    for p in ps:
        if p["kind"] == "reel":
            media = f'<video src="web_w4_{p["key"]}.mp4" poster="web_w4_{p["key"]}_cover.jpg" controls playsinline preload="none"></video>'; n = ""
        else:
            fs = [f"web_w4_{p['key']}.jpg"] if p["kind"] == "single" else [f"web_w4_{p['key']}_{l}.jpg" for l in ("en","hi","gu")]
            media = '<div class="sl">' + "".join(f'<img src="{f}" alt="{html.escape(p["key"])} slide {i+1}" loading="lazy">' for i, f in enumerate(fs)) + '</div>'
            n = f'<span class="cnt">{len(fs)} slides, swipe</span>' if len(fs) > 1 else ""
        note = f'<p class="note">{html.escape(NOTE[p["key"]])}</p>' if p["key"] in NOTE else ""
        cards.append(f'''<article class="post"><header><b>{SLOT[p["slot"]]}</b><span>{KIND[p["kind"]]}</span></header>
{media}{n}{note}<pre>{html.escape(p["caption"])}</pre></article>''')
    out.append(f'<section class="day"><h2>{d}</h2><div class="posts">{"".join(cards)}</div></section>')
open("review.html","w").write(open("review_template.html").read().replace("%%DAYS%%","\n".join(out)))
print("ok", len(P))
