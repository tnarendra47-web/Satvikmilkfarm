import sys
sys.path.insert(0,'/home/user/satvikmilkfarm/final/source/films/_theme')
import importlib.util
spec=importlib.util.spec_from_file_location('mb','/home/user/satvikmilkfarm/final/source/films/_theme/make_bg.py')
src=open('/home/user/satvikmilkfarm/final/source/films/_theme/make_bg.py').read().split('for day in')[0]
ns={};exec(src,ns)
from build import PLUM, PLUM2, GOLD, GOLD2, IVORY, icon
base=ns['html'](1080,1350,210,214,64,(40,214,1040,1218),(1232,1350),'CALLING CREATORS','VAPI · VALSAD · PARDI',38,22,34,82)
feat=[('home','Visit our farm','Kumbhariya, Pardi'),('sprout','Meet our cows','Gir & HF, up close'),('glass','Taste it fresh','milk, curd & paneer'),('star','Get featured','on our page')]
cells=''.join(f'<div class="f"><div class="ic">{icon(i,52,PLUM,2.6)}</div><b>{a}</b><span>{b}</span></div>' for i,a,b in feat)
content=f'''<style>
.ct{{position:absolute;left:40px;top:214px;width:1000px;height:1004px;text-align:center;z-index:2}}
.t1{{position:absolute;top:150px;left:0;right:0;font-size:66px;font-weight:800;color:{PLUM};line-height:1.05}}
.t1 i{{font-style:normal;color:{GOLD2}}}
.t2{{position:absolute;top:285px;left:90px;right:90px;font-size:27px;font-weight:500;color:{PLUM2};line-height:1.4}}
.t2 b{{color:{PLUM};font-weight:700}}
.fs{{position:absolute;top:420px;left:70px;right:70px;display:flex;justify-content:space-between}}
.f{{width:200px;display:flex;flex-direction:column;align-items:center}}
.f .ic{{width:104px;height:104px;border-radius:50%;background:#F1E3BE;border:3px solid {GOLD};display:flex;align-items:center;justify-content:center;margin-bottom:14px}}
.f b{{font-size:23px;font-weight:700;color:{PLUM};line-height:1.2}}
.f span{{font-size:19px;font-weight:500;color:{PLUM2};margin-top:4px;line-height:1.25}}
.cta{{position:absolute;top:680px;left:110px;right:110px;height:118px;background:{PLUM};border-radius:60px;border:3px solid {GOLD};display:flex;align-items:center;justify-content:center;gap:20px;color:{IVORY};font-size:34px;font-weight:600}}
.cta em{{font-style:normal;background:{GOLD};color:{PLUM};padding:4px 22px;border-radius:30px;font-weight:800}}
.or{{position:absolute;top:822px;left:0;right:0;font-size:22px;font-weight:700;color:{GOLD2};letter-spacing:4px}}
.wa{{position:absolute;top:862px;left:0;right:0;font-size:27px;font-weight:600;color:{PLUM}}}
.wa b{{color:{GOLD2}}}
</style>
<div class="ct">
<div class="t1">Inviting <i>Collaborators!</i></div>
<div class="t2">Food, family &amp; lifestyle creators of <b>Vapi and Valsad</b>: come make a reel with us at <b>Satvik Milk Farm</b>.</div>
<div class="fs">{cells}</div>
<div class="cta">{icon('chat',46,GOLD,2.8)}<span>Comment <em>COLLAB</em> &amp; DM us</span></div>
<div class="or">OR</div>
<div class="wa">WhatsApp <b>82007 18103</b> with “Satvik Collab”</div>
</div>'''
open('html/collab_post.html','w').write(base.replace('</body>',content+'</body>'))
