"""3-language carousel pilot: Day 1 7 PM quiz (EN, HI, GU)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    from awareness import P, gi
OUT = pathlib.Path(__file__).parent / "html"
EXTRA = """<style>.lang{position:absolute;right:150px;top:330px;z-index:5;background:#C9A24B;color:#393045;font-weight:700;font-size:22px;border-radius:30px;padding:6px 18px}
.qo{padding:30px 24px !important;font-size:36px !important}.gu .hint{font-weight:700}.qz{gap:22px !important}</style>"""
L = {
 "en": ("English", "PURITY QUIZ", "Which of these can be hidden in milk?", ["Water", "Detergent", "Urea", "All of these"], "Answer in the comments. We reveal it tomorrow at 7 PM.", "1/3"),
 "hi": ("हिन्दी", "शुद्धता क्विज़", "इनमें से क्या दूध में छिपा हो सकता है?", ["पानी", "डिटर्जेंट", "यूरिया", "ये सभी"], "कमेंट में जवाब दें। जवाब कल शाम 7 बजे।", "2/3"),
 "gu": ("ગુજરાતી", "શુદ્ધતા ક્વિઝ", "આમાંથી શું દૂધમાં છુપાયેલું હોઈ શકે?", ["પાણી", "ડિટર્જન્ટ", "યુરિયા", "આ બધું જ"], "કમેન્ટમાં જવાબ આપો. જવાબ કાલે સાંજે 7 વાગ્યે.", "3/3"),
}
for k, (lang, lbl, q, opts, hint, n) in L.items():
    o = "".join(f'<div class="qo"><div class="n">{"ABCD"[i]}</div>{t}</div>' for i, t in enumerate(opts))
    cls = ' class="gu"' if k == "gu" else ""
    html = P(f'''<div{cls} style="display:contents"><div class="lbl">{lbl}</div>
<div class="h" style="font-size:60px !important">{q}</div>
<div class="hero" style="flex-direction:column;gap:34px">{gi("magnifier",130)}<div class="qz">{o}</div><div class="hint">{hint}</div></div></div>''')
    html = html.replace("</head>", EXTRA + "</head>", 1).replace("<body>", f'<body><div class="lang">{n} · {lang}</div>', 1)
    (OUT / f"ml_d01_1900_quiz1_{k}.html").write_text(html)
