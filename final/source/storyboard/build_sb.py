import sys
sys.path.insert(0,'/home/user/satvik-instagram/source')
from build import PLUM, PLUM2, GOLD, GOLD2, IVORY, icon
P=[
 ("0.0 – 2.0 s","HOOK · Macro pour",'<div class="th" style="background-image:url(ghee_ref.png);background-size:auto 100%;background-position:52% 0"></div>',
  "Slow-motion: a spoon lifts thick ghee and it falls back into the open jar. Warm morning light.",
  "Asli desi ghee aisa dikhta hai 👀","Soft sizzle, gentle music starts"),
 ("2.0 – 4.0 s","PRODUCT · Hero jars",'<div class="th" style="background:#2b2433"><div class="bl" style="background-image:url(ghee_ref.png)"></div><img class="fit" src="ghee_ref.png"></div>',
  "Wide, slow push-in on three jars with the splash. End on the centre jar's label.","Satvik Desi Ghee","Music swells, light whoosh"),
 ("4.0 – 6.5 s","PRESENTER · To camera",'<div class="th" style="background-image:url(presenter_ref.jpg);background-size:cover;background-position:50% 20%"></div>',
  "Presenter at the farm or a kitchen, holding the jar at chest height, smiles and speaks.",
  "From our farm in Pardi, Valsad","VO: “Hamare farm ka doodh, hamare ghar ka ghee.”"),
 ("6.5 – 8.5 s","USE · Ghee on paratha",'<div class="th" style="background-image:url(ghee_ref.png);background-size:auto 100%;background-position:100% 0"></div>',
  "Top-down: a spoon of ghee melting on a hot paratha. Steam rising.","Pure. Unadulterated. Satvik.","Sizzle sound"),
 ("8.5 – 10.0 s","END CARD · Order",'<div class="th end"><img class="lg" src="../logo.png"><div class="e1">Order on WhatsApp</div><div class="e2">82007 18103</div><div class="e3">satvikmilkfarm.com</div></div>',
  "Plum and gold end card with the real logo. Hold for 1.5 s.","WhatsApp 82007 18103","Music resolves"),
]
cells=''
for i,(t,h,th,act,txt,snd) in enumerate(P,1):
    cells+=f'''<div class="pn"><div class="hd"><span class="n">{i}</span><span class="t">{t}</span></div>{th}
<div class="h">{h}</div>
<div class="r"><b>Shot</b>{act}</div><div class="r"><b>On screen</b>“{txt}”</div><div class="r"><b>Sound</b>{snd}</div></div>'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../fonts.css"><style>
*{{box-sizing:border-box;margin:0}}body{{width:2400px;height:1350px;font-family:Poppins;background:{IVORY};color:{PLUM};position:relative}}
.top{{height:150px;background:{PLUM};border-bottom:5px solid {GOLD};display:flex;align-items:center;padding:0 60px;gap:30px}}
.top img{{height:104px;background:{IVORY};border-radius:50%;padding:10px;border:4px solid {GOLD}}}
.top h1{{color:{GOLD};font-size:52px;font-weight:800;letter-spacing:2px}}.top p{{color:{IVORY};font-size:24px;opacity:.9}}
.top .sp{{margin-left:auto;text-align:right;color:{IVORY};font-size:22px;line-height:1.5}}.top .sp b{{color:{GOLD}}}
.row{{display:flex;gap:28px;padding:36px 50px 0}}
.pn{{flex:1;background:#fff;border:3px solid {GOLD};border-radius:22px;padding:16px;box-shadow:0 8px 20px rgba(57,48,69,.12)}}
.hd{{display:flex;align-items:center;gap:12px;margin-bottom:12px}}.n{{width:44px;height:44px;border-radius:50%;background:{PLUM};color:{GOLD};font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center}}
.t{{font-size:24px;font-weight:700;color:{GOLD2}}}
.th{{width:100%;aspect-ratio:9/16;border-radius:14px;background-repeat:no-repeat;position:relative;overflow:hidden;border:2px solid {PLUM2}}}
.th .bl{{position:absolute;inset:-40px;background-size:cover;background-position:center;filter:blur(24px) brightness(.7)}}
.th .fit{{position:absolute;left:0;top:50%;width:100%;transform:translateY(-50%)}}
.end{{background:linear-gradient(180deg,{PLUM2},{PLUM});display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}}
.end .lg{{width:62%;background:{IVORY};border-radius:50%;padding:14px;border:5px solid {GOLD}}}
.e1{{color:{IVORY};font-size:26px;font-weight:500;margin-top:20px}}.e2{{color:{GOLD};font-size:40px;font-weight:800}}.e3{{color:{IVORY};font-size:22px;opacity:.85}}
.h{{font-size:23px;font-weight:800;margin:14px 0 8px;letter-spacing:.5px}}
.r{{font-size:18px;line-height:1.38;color:{PLUM2};margin-top:6px}}.r b{{display:block;font-size:14px;letter-spacing:2px;text-transform:uppercase;color:{GOLD2}}}
.ft{{position:absolute;bottom:0;left:0;right:0;height:64px;background:{PLUM};border-top:4px solid {GOLD};color:{IVORY};font-size:21px;display:flex;align-items:center;justify-content:center;gap:40px}}
.ft b{{color:{GOLD}}}
</style></head><body>
<div class="top"><img src="../logo.png"><div><h1>SATVIK DESI GHEE · 10-SECOND REEL</h1><p>Storyboard draft for review</p></div>
<div class="sp"><b>Format</b> 9:16 · 1080×1920 · 30 fps<br><b>Length</b> 10 s · 5 shots</div></div>
<div class="row">{cells}</div>
<div class="ft"><span>Frames use your reference images as mood only</span><span>·</span><span><b>Final shoot:</b> your real jar &amp; label</span><span>·</span><span>No health claims</span></div>
</body></html>'''
open('/home/user/satvik-instagram/source/storyboard/storyboard.html','w').write(html)
