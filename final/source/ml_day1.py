"""Hindi + Gujarati slides for Day 1 awareness posts (same images as English)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
OUT = pathlib.Path(__file__).parent / "html"
EXTRA = """<style>.lang{position:absolute;right:150px;top:330px;z-index:5;background:#C9A24B;color:#393045;font-weight:700;font-size:22px;border-radius:30px;padding:6px 18px}
.lbl,.pc b{letter-spacing:0 !important}</style>"""
def finish(html, tag, rep):
    for a, b in rep: 
        assert a in html, a
        html = html.replace(a, b)
    return html.replace("</head>", EXTRA + "</head>", 1).replace("<body>", f'<body><div class="lang">{tag}</div>', 1)
T = {
 "hi": dict(tag="2/3 · हिन्दी",
   s=("शुद्धता के 30 दिन", "असली या नकली?", "जाँचना सीखें।", "30 दिन तक: हर सुबह एक घरेलू जाँच, हर दोपहर एक मिथक का सच, हर शाम एक क्विज़। <b>पहले दूध</b>, फिर पनीर, घी और दही।"),
   img="तस्वीर: AI चित्रण।",
   c=("आपके दूध में", "पानी?", ["दूध की एक बूँद साफ़, चिकनी, ढलान वाली सतह पर डालें।", "देखें कि वह कैसे बहती है।"],
      "धीरे बहता है और सफ़ेद निशान छोड़ता है।", "बिना निशान के तेज़ी से बह जाए: पानी मिला हो सकता है।"),
   lbl="शुद्धता जाँच #1", ok="शुद्ध लगता है", wo="सावधान",
   src="घरेलू जाँचें FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है। तस्वीरें: AI चित्रण।"),
 "gu": dict(tag="3/3 · ગુજરાતી",
   s=("શુદ્ધતાના 30 દિવસ", "અસલી કે નકલી?", "ચકાસતા શીખો.", "30 દિવસ સુધી: દરરોજ સવારે એક ઘરેલુ ચકાસણી, બપોરે એક માન્યતાનું સત્ય, સાંજે એક ક્વિઝ. <b>પહેલાં દૂધ</b>, પછી પનીર, ઘી અને દહીં."),
   img="ચિત્ર: AI ચિત્રણ.",
   c=("તમારા દૂધમાં", "પાણી?", ["દૂધનું એક ટીપું સ્વચ્છ, લીસી, ઢાળવાળી સપાટી પર મૂકો.", "જુઓ કે તે કેવી રીતે વહે છે."],
      "ધીમે વહે છે અને સફેદ નિશાન છોડે છે.", "નિશાન વગર ઝડપથી વહી જાય: પાણી ભેળવેલું હોઈ શકે."),
   lbl="શુદ્ધતા ચકાસણી #1", ok="શુદ્ધ લાગે છે", wo="ધ્યાન રાખો",
   src="ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે. ચિત્રો: AI ચિત્રણ."),
}
for k, t in T.items():
    lb, h, g, txt = t["s"]
    html = A.statement(lb, h, g, None, txt)
    html = finish(html, t["tag"], [("Image: AI illustration.", t["img"])]).replace("</head>", "<style>.ex{font-size:29px !important;line-height:1.38 !important}</style></head>", 1)
    (OUT / f"ml_d01_0800_series_launch_{k}.html").write_text(html)
    h, g, steps, pure, warn = t["c"]
    html = A.check(1, h, g, "water", steps, pure, warn, "drop")
    (OUT / f"ml_d01_1300_check1_water_{k}.html").write_text(finish(html, t["tag"], [
        ("PURITY CHECK #1", t["lbl"]), ("LOOKS PURE", t["ok"]), ("WATCH OUT", t["wo"]),
        (A.SRC + " Images: AI illustration.", t["src"])]))
# English slide 1 with the 1/3 tag
for name in ["d01_0800_series_launch", "d01_1300_check1_water"]:
    html = (OUT / f"aw_{name}.html").read_text()
    (OUT / f"ml_{name}_en.html").write_text(finish(html, "1/3 · English", []))
print("ok")
