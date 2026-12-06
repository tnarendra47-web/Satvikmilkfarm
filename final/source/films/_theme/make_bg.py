import sys, re
sys.path.insert(0, '/home/user/satvik-instagram/source')
import build
from build import PLUM, PLUM2, GOLD, GOLD2, IVORY, WA, TAG, FRAME, icon
# keep only the frame CSS (.fr/.vbp) from build.CSS
frame_css = '\n'.join(l for l in build.CSS.split('\n') if l.startswith('.fr') or l.startswith('.vbp'))
def html(W, H, head_h, med_cy, med_r, card, foot, l1, l2, l1size, l2size, l1y, l2y):
    cx0, cy0, cx1, cy1 = card
    fy0, fy1 = foot
    ch = icon('chat', 30, GOLD, 2.6)
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>
*{{box-sizing:border-box;margin:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Poppins;color:{PLUM}}}
body{{position:relative;background:linear-gradient(180deg,#D9B55F 0%,{GOLD} 18%,#AC8E5C 38%,#7C6996 66%,{PLUM2} 84%,{PLUM} 100%)}}
.wm{{position:absolute;left:50%;top:{(cy0+cy1)//2}px;width:1500px;transform:translate(-50%,-50%);opacity:.22}}
.head{{position:absolute;left:0;right:0;top:0;height:{head_h}px;background:{PLUM};border-bottom:3px solid {GOLD};overflow:hidden}}
.head .c{{position:absolute;width:440px;opacity:.16;top:-150px}}
.l1{{position:absolute;left:0;right:0;top:{l1y}px;text-align:center;font-weight:800;font-size:{l1size}px;letter-spacing:4px;color:{GOLD};line-height:1}}
.l2{{position:absolute;left:0;right:0;top:{l2y}px;text-align:center;font-weight:500;font-size:{l2size}px;letter-spacing:6px;color:{IVORY};line-height:1;opacity:.92}}
.card{{position:absolute;left:{cx0}px;top:{cy0}px;width:{cx1-cx0}px;height:{cy1-cy0}px;background:{IVORY};border-radius:32px;box-shadow:0 18px 40px rgba(40,30,50,.35)}}
.medal{{position:absolute;left:{W//2-med_r*3//2}px;top:{med_cy-med_r*3//2}px;width:{med_r*3}px;height:{med_r*3}px;z-index:3}}
.medal .m{{position:absolute;inset:0;width:100%;height:100%}}
.medal .d{{position:absolute;left:50%;top:50%;width:{med_r*2}px;height:{med_r*2}px;transform:translate(-50%,-50%);border-radius:50%;background:{IVORY};border:4px solid {GOLD};box-shadow:0 8px 20px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center}}
.medal .d img{{width:{int(med_r*1.55)}px}}
.foot{{position:absolute;left:0;right:0;top:{fy0}px;height:{fy1-fy0}px;background:{PLUM};color:{IVORY};display:flex;align-items:center;justify-content:space-between;padding:0 44px;font-size:22px;font-weight:500;white-space:nowrap;border-top:3px solid {GOLD};border-bottom:3px solid {GOLD}}}
.foot b{{color:{GOLD};font-weight:700}}
{frame_css}
</style></head><body>
<img class="wm" src="mandala_b.png">
<div class="head"><img class="c" style="left:-170px" src="mandala_a.png"><img class="c" style="right:-170px" src="mandala_a.png">
<div class="l1">{l1}</div><div class="l2">{l2}</div></div>
<div class="card">{FRAME}</div>
<div class="medal"><img class="m" src="mandala_a.png"><div class="d"><img src="logo.png"></div></div>
<div class="foot"><span style="display:flex;align-items:center">{ch}&nbsp; <b>{WA}</b></span><span style="font-weight:600;opacity:.85">·&nbsp;&nbsp;{TAG}&nbsp;&nbsp;·</span><span>satvikmilkfarm.com</span></div>
</body></html>'''
for day in (1, 2):
    open(f'reel_day{day}.html','w').write(html(1080,1920,300,312,78,(40,312,1040,1590),(1612,1730),'ASLI YA NAKLI?',f'DAY {day} OF 30',46,26,100,162))
    open(f'post_day{day}.html','w').write(html(1080,1350,210,214,64,(40,214,1040,1218),(1232,1350),'ASLI YA NAKLI?',f'DAY {day} OF 30',38,22,34,82))
open('reel_ghee.html','w').write(html(1080,1920,300,312,78,(40,312,1040,1590),(1612,1730),'MILK TO GHEE','SATVIK MILK FARM · VAPI',46,26,100,162))
