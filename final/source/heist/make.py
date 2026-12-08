# Satvik "Great Doodh Heist" poster: flat vector illustration, 1080x1350
PLUM, PLUM2, GOLD, IVORY = "#393045", "#504360", "#C9A24B", "#FBF6EA"

def person(x, y, s, skin, shirt, pants, hair, female=False, carry="milk", flip=False):
    """Original cartoon character with a bandana, carrying a crate. (x,y) = feet centre."""
    sx = -s if flip else s
    g = [f'<g transform="translate({x},{y}) scale({sx},{s})">']
    # shadow
    g.append('<ellipse cx="0" cy="4" rx="95" ry="14" fill="#000" opacity=".35"/>')
    # legs + shoes
    g.append(f'<path d="M-46 -190 L-50 -12 L-14 -12 L-6 -150 L6 -150 L14 -12 L50 -12 L46 -190 Z" fill="{pants}"/>')
    g.append('<rect x="-62" y="-18" width="52" height="20" rx="9" fill="#f2efe8"/><rect x="10" y="-18" width="52" height="20" rx="9" fill="#f2efe8"/>')
    g.append('<rect x="-62" y="-6" width="52" height="8" rx="4" fill="#2a2233"/><rect x="10" y="-6" width="52" height="8" rx="4" fill="#2a2233"/>')
    # torso
    if female:
        g.append(f'<path d="M-50 -330 Q0 -350 50 -330 L46 -200 L-46 -200 Z" fill="{shirt}"/>')
        g.append(f'<rect x="-48" y="-205" width="96" height="22" rx="6" fill="{pants}"/>')
    else:
        g.append(f'<path d="M-62 -335 Q0 -356 62 -335 L56 -185 L-56 -185 Z" fill="{shirt}"/>')
    # neck + head
    g.append(f'<rect x="-13" y="-362" width="26" height="30" fill="{skin}"/>')
    g.append(f'<circle cx="0" cy="-400" r="44" fill="{skin}"/>')
    # hair
    if female:
        g.append(f'<path d="M-46 -404 Q-44 -452 0 -452 Q46 -452 46 -404 Q34 -430 0 -432 Q-30 -430 -46 -404 Z" fill="{hair}"/>')
        g.append(f'<path d="M30 -440 Q78 -450 74 -390 Q70 -350 56 -330 Q62 -380 40 -412 Z" fill="{hair}"/>')  # ponytail
        g.append(f'<circle cx="38" cy="-438" r="9" fill="{GOLD}"/>')
    else:
        g.append(f'<path d="M-46 -398 Q-48 -452 0 -454 Q48 -452 46 -398 L40 -416 Q0 -436 -40 -416 Z" fill="{hair}"/>')
        g.append(f'<path d="M-48 -420 Q0 -470 48 -420 L54 -412 L-54 -412 Z" fill="{PLUM}"/>')  # cap
        g.append(f'<path d="M10 -416 L78 -410 Q80 -402 70 -400 L10 -404 Z" fill="{PLUM}"/>')   # cap peak
    # eyes (sly) + brows
    g.append('<ellipse cx="-16" cy="-404" rx="6" ry="7" fill="#1c1622"/><ellipse cx="16" cy="-404" rx="6" ry="7" fill="#1c1622"/>')
    g.append('<path d="M-28 -420 L-6 -414" stroke="#1c1622" stroke-width="5" stroke-linecap="round"/><path d="M6 -414 L28 -420" stroke="#1c1622" stroke-width="5" stroke-linecap="round"/>')
    # bandana over nose and mouth, gold with dots
    g.append(f'<path d="M-46 -394 Q0 -384 46 -394 Q44 -350 0 -338 Q-44 -350 -46 -394 Z" fill="{GOLD}"/>')
    for cx, cy in [(-24, -380), (0, -372), (24, -380), (-12, -358), (12, -358)]:
        g.append(f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="{PLUM}"/>')
    g.append(f'<path d="M-46 -392 L-66 -378 L-58 -366 Z" fill="#a8873c"/>')  # knot tail
    # crate held in front
    g.append('<g transform="translate(0,-236)">')
    g.append('<rect x="-92" y="-48" width="184" height="104" rx="10" fill="#b8834a"/>')
    g.append('<rect x="-92" y="-48" width="184" height="18" rx="6" fill="#9c6c38"/>')
    g.append('<path d="M-92 4 H92" stroke="#9c6c38" stroke-width="4"/>')
    if carry == "milk":
        for bx in (-62, -22, 18, 58):
            g.append(f'<rect x="{bx-14}" y="-86" width="28" height="46" rx="10" fill="#ffffff"/><rect x="{bx-8}" y="-96" width="16" height="14" rx="4" fill="{GOLD}"/>')
    else:
        for bx in (-56, 0, 56):
            g.append(f'<rect x="{bx-24}" y="-84" width="48" height="42" rx="10" fill="#f4c86a"/><rect x="{bx-26}" y="-94" width="52" height="14" rx="5" fill="{PLUM2}"/><rect x="{bx-16}" y="-72" width="32" height="16" rx="4" fill="{IVORY}"/>')
    g.append(f'<g transform="scale({-1 if flip else 1},1)"><image href="logo.png" x="-34" y="-24" width="68" height="61"/></g>')
    g.append('</g>')
    # arms + hands (over crate sides)
    g.append(f'<path d="M-58 -326 Q-112 -280 -94 -226" stroke="{shirt}" stroke-width="34" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="M58 -326 Q112 -280 94 -226" stroke="{shirt}" stroke-width="34" fill="none" stroke-linecap="round"/>')
    g.append(f'<circle cx="-94" cy="-222" r="17" fill="{skin}"/><circle cx="94" cy="-222" r="17" fill="{skin}"/>')
    g.append('</g>')
    return "".join(g)

def palm(x, y, s, flip=False):
    sx = -s if flip else s
    leaves = "".join(f'<path d="M0 0 Q{a*0.6} {b*0.4-40} {a} {b}" stroke="#22152f" stroke-width="16" fill="none" stroke-linecap="round"/>' for a, b in [(-150, 30), (-120, -40), (-40, -90), (60, -80), (140, -20), (150, 50), (-90, 80), (90, 90)])
    return f'<g transform="translate({x},{y}) scale({sx},{s})"><path d="M0 0 Q-30 200 10 420" stroke="#22152f" stroke-width="22" fill="none"/>{leaves}</g>'

def city():
    import random
    random.seed(7)
    out, x = [], 0
    while x < 1080:
        w = random.randint(50, 110); h = random.randint(70, 230)
        out.append(f'<rect x="{x}" y="{700-h}" width="{w}" height="{h}" fill="#3d2656"/>')
        for wy in range(700 - h + 18, 690, 26):
            for wx in range(x + 10, x + w - 14, 22):
                if random.random() < .35:
                    out.append(f'<rect x="{wx}" y="{wy}" width="9" height="12" fill="#f6b25a" opacity=".55"/>')
        x += w + random.randint(4, 14)
    return "".join(out)

truck = f'''
<g>
 <!-- box body -->
 <rect x="70" y="360" width="690" height="330" rx="18" fill="{IVORY}"/>
 <rect x="70" y="672" width="690" height="18" fill="#d9d2c2"/>
 <!-- banner -->
 <rect x="96" y="384" width="638" height="276" rx="14" fill="{PLUM}"/>
 <rect x="106" y="394" width="618" height="256" rx="10" fill="none" stroke="{GOLD}" stroke-width="4"/>
 <circle cx="230" cy="522" r="104" fill="{IVORY}" stroke="{GOLD}" stroke-width="6"/>
 <image href="logo.png" x="132" y="434" width="196" height="175"/>
 <text x="356" y="490" font-size="60" font-weight="800" fill="{GOLD}">Satvik</text>
 <text x="356" y="540" font-size="34" font-weight="700" fill="{IVORY}">Milk &amp; Milk Products</text>
 <text x="356" y="586" font-size="20" font-weight="500" fill="#E3C77E">Milk · Ghee · Paneer · Curd · Chaas</text>
 <text x="356" y="626" font-size="22" font-weight="600" fill="{IVORY}" opacity=".85">Pure. Unadulterated. Satvik.</text>
 <!-- cab -->
 <path d="M770 470 H905 Q935 470 950 500 L1000 600 Q1010 620 1010 640 V690 H770 Z" fill="{PLUM2}"/>
 <path d="M795 492 H895 Q912 492 922 512 L958 588 H795 Z" fill="#9fd3e6" opacity=".9"/>
 <path d="M800 500 L840 500 L800 560 Z" fill="#ffffff" opacity=".35"/>
 <rect x="820" y="610" width="40" height="8" rx="4" fill="{GOLD}"/>
 <rect x="985" y="640" width="30" height="22" rx="6" fill="#ffe7a3"/>
 <rect x="760" y="690" width="260" height="22" rx="8" fill="#2a2233"/>
 <rect x="60" y="690" width="700" height="18" rx="6" fill="#2a2233"/>
 <!-- tail lights -->
 <rect x="56" y="600" width="16" height="50" rx="5" fill="#e2474b"/>
 <!-- wheels -->
 {"".join(f'<circle cx="{wx}" cy="712" r="56" fill="#1c1622"/><circle cx="{wx}" cy="712" r="26" fill="#8c8496"/><circle cx="{wx}" cy="712" r="9" fill="#1c1622"/>' for wx in (210, 350, 880))}
</g>'''

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350" font-family="Poppins">
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2a1c45"/><stop offset=".35" stop-color="#6b3577"/><stop offset=".62" stop-color="#d9577a"/><stop offset=".85" stop-color="#f59a4e"/><stop offset="1" stop-color="#f8c25e"/></linearGradient>
 <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="1" stop-color="#f2733f"/></linearGradient>
 <linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3263"/><stop offset="1" stop-color="#160f20"/></linearGradient>
 <mask id="stripes"><rect width="1080" height="1350" fill="#fff"/>{"".join(f'<rect x="0" y="{y}" width="1080" height="{h}" fill="#000"/>' for y, h in [(560,6),(590,9),(618,12),(644,15),(668,18)])}</mask>
</defs>
<rect width="1080" height="720" fill="url(#sky)"/>
<circle cx="690" cy="600" r="250" fill="url(#sun)" mask="url(#stripes)"/>
{city()}
{palm(40, 330, 0.95)}{palm(1050, 360, 0.85, True)}
<rect y="700" width="1080" height="650" fill="url(#road)"/>

{"".join(f'<rect x="{x}" y="1210" width="90" height="10" rx="5" fill="#f8c25e" opacity=".35"/>' for x in range(30, 1080, 170))}
{truck}
<!-- reflection of truck on wet road -->

{person(300, 1215, 0.9, "#c48a5c", "#504360", "#3f5a7a", "#1c1622", female=True, carry="ghee")}
{person(790, 1222, 0.92, "#8d5a3b", "#C9A24B", "#5b4632", "#1c1622", carry="milk", flip=True)}
<!-- speech bubble -->
<g>
 <path d="M430 800 H720 Q744 800 744 824 V884 Q744 908 720 908 H470 L420 946 L438 908 H430 Q406 908 406 884 V824 Q406 800 430 800 Z" fill="{IVORY}" stroke="{PLUM}" stroke-width="4"/>
 <text x="575" y="845" text-anchor="middle" font-size="27" font-weight="700" fill="{PLUM}">Psst… only the</text>
 <text x="575" y="884" text-anchor="middle" font-size="31" font-weight="800" fill="#AC8E5C">PURE one! 🥛</text>
</g>
<!-- headline -->
<g text-anchor="middle">
 <rect x="330" y="54" width="420" height="56" rx="28" fill="{PLUM}" stroke="{GOLD}" stroke-width="3"/>
 <text x="540" y="94" font-size="30" font-weight="800" fill="{GOLD}" letter-spacing="4">🚨 BREAKING</text>
 <text x="540" y="200" font-size="92" font-weight="800" fill="{IVORY}" stroke="{PLUM}" stroke-width="14" paint-order="stroke">THE GREAT</text>
 <text x="540" y="300" font-size="104" font-weight="800" fill="{GOLD}" stroke="{PLUM}" stroke-width="16" paint-order="stroke">DOODH HEIST</text>
</g>
<!-- bottom band -->
<rect y="1236" width="1080" height="114" fill="{PLUM}"/>
<rect y="1236" width="1080" height="4" fill="{GOLD}"/>
<text x="540" y="1282" text-anchor="middle" font-size="30" font-weight="700" fill="{IVORY}">Everyone's after the real thing. <tspan fill="{GOLD}">No heist needed.</tspan></text>
<text x="540" y="1326" text-anchor="middle" font-size="24" font-weight="600" fill="#E3C77E">WhatsApp 82007 18103 · satvikmilkfarm.com · Vapi &amp; Valsad</text>
<text x="1066" y="1224" text-anchor="end" font-size="16" fill="{IVORY}" opacity=".6">Illustration</text>
</svg>'''
font = "".join(f"@font-face{{font-family:Poppins;font-weight:{w};src:url(../fonts/Poppins-{w}-latin.woff2)}}" for w in (500, 600, 700, 800))
open("heist.html", "w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{font}html,body{{margin:0;background:#000}}</style></head><body>{svg}</body></html>")
print("ok")
