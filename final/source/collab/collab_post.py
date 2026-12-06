import sys
sys.path.insert(0,'/home/user/satvikmilkfarm/final/source/films/_theme')
import importlib.util
spec=importlib.util.spec_from_file_location('mb','/home/user/satvikmilkfarm/final/source/films/_theme/make_bg.py')
src=open('/home/user/satvikmilkfarm/final/source/films/_theme/make_bg.py').read().split('for day in')[0]
ns={};exec(src,ns)
from build import PLUM, PLUM2, GOLD, GOLD2, IVORY, icon
base=ns['html'](1080,1350,210,214,64,(40,214,1040,1218),(1232,1350),'CALLING CREATORS','VAPI · VALSAD · PARDI',38,22,34,82)
feat=[('home','Visit our farm','Kumbhariya, Pardi'),('sprout','Meet our cows','Gir & HF, up close'),('people','Plan it with us','date & idea, with you'),('star','Get featured','on our page')]
cells=''.join(f'<div class="f"><div class="ic">{icon(i,52,PLUM,2.6)}</div><b>{a}</b><span>{b}</span></div>' for i,a,b in feat)
WAICON='<svg width="58" height="58" viewBox="0 0 48 48"><path d="M24 4C13 4 4 12.9 4 23.9c0 3.6 1 7 2.7 9.9L4 44l10.5-2.7c2.8 1.5 6.1 2.4 9.5 2.4 11 0 20-8.9 20-19.9S35 4 24 4z" fill="#25D366"/><path d="M17.3 14.5c-.5-1.1-1-1.1-1.5-1.1h-1.3c-.4 0-1.2.2-1.8.8-.6.7-2.3 2.3-2.3 5.6s2.4 6.4 2.7 6.9c.3.5 4.6 7.3 11.4 10 5.6 2.2 6.8 1.8 8 1.7 1.2-.1 3.9-1.6 4.5-3.1.6-1.5.6-2.8.4-3.1-.2-.3-.6-.5-1.3-.8l-4.3-2.1c-.6-.2-1-.3-1.5.3-.4.7-1.7 2.1-2 2.6-.4.4-.7.5-1.4.2-.7-.3-2.8-1-5.3-3.3-2-1.7-3.3-3.9-3.7-4.5-.4-.7 0-1 .3-1.4l1-1.2c.3-.4.4-.7.7-1.1.2-.5.1-.9-.1-1.2l-1.9-4.4z" fill="#fff"/></svg>'
content=f'''<style>
.ct{{position:absolute;left:40px;top:214px;width:1000px;height:1004px;text-align:center;z-index:2}}
.t1{{position:absolute;top:150px;left:0;right:0;font-size:66px;font-weight:800;color:{PLUM};line-height:1.05}}
.t1 i{{font-style:normal;color:{GOLD2}}}
.t2{{position:absolute;top:285px;left:90px;right:90px;font-size:27px;font-weight:500;color:{PLUM2};line-height:1.4}}
.t2 b{{color:{PLUM};font-weight:700}}
.fs{{position:absolute;top:420px;left:70px;right:70px;display:flex;justify-content:space-between}}
.f{{width:215px;display:flex;flex-direction:column;align-items:center}}
.f .ic{{width:104px;height:104px;border-radius:50%;background:#F1E3BE;border:3px solid {GOLD};display:flex;align-items:center;justify-content:center;margin-bottom:14px}}
.f b{{font-size:23px;font-weight:700;color:{PLUM};line-height:1.2}}
.f span{{font-size:19px;font-weight:500;color:{PLUM2};margin-top:4px;line-height:1.25}}
.cta{{position:absolute;top:670px;left:60px;right:60px;height:150px;display:flex;align-items:center;justify-content:center;gap:22px}}
.btn{{flex:1;height:140px;background:{PLUM};border:3px solid {GOLD};border-radius:28px;display:flex;align-items:center;justify-content:center;gap:20px;color:{IVORY};text-align:left}}
.btn small{{display:block;font-size:24px;font-weight:500;opacity:.9}}
.btn em{{display:block;font-style:normal;font-size:38px;font-weight:800;color:{GOLD};letter-spacing:1px;line-height:1.15}}
.orc{{width:62px;height:62px;border-radius:50%;background:{GOLD};color:{PLUM};font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center;flex:none}}
.wa{{position:absolute;top:852px;left:0;right:0;font-size:25px;font-weight:500;color:{PLUM2}}}
</style>
<div class="ct">
<div class="t1">Inviting <i>Collaborators!</i></div>
<div class="t2">Food, family &amp; lifestyle creators of <b>Vapi and Valsad</b>: come make a reel with us at <b>Satvik Milk Farm</b>.</div>
<div class="fs">{cells}</div>
<div class="cta"><div class="btn">{icon('chat',50,GOLD,2.8)}<div><small>Comment</small><em>COLLAB</em></div></div><div class="orc">OR</div><div class="btn">{WAICON}<div><small>WhatsApp us</small><em>82007 18103</em></div></div></div>
<div class="wa">Message “Satvik Collab” and we'll plan your farm visit together.</div>
</div>'''
open('html/collab_post.html','w').write(base.replace('</body>',content+'</body>'))
