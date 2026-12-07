"""Day 2 awareness posts in 3 languages (same images)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
from ml_day1 import finish, OUT
SRC = {"hi": "घरेलू जाँचें FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है। तस्वीरें: AI चित्रण।",
       "gu": "ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે. ચિત્રો: AI ચિત્રણ."}
T = {
 "hi": dict(tag="2/3 · हिन्दी", lbl="शुद्धता जाँच #2", ok="शुद्ध लगता है", wo="सावधान",
   c=("आपके दूध में", "डिटर्जेंट?", ["5–10 ml दूध में उतना ही पानी मिलाएँ।", "अच्छी तरह हिलाएँ।"],
      "बस हल्का-सा झाग।", "गाढ़ा, देर तक टिकने वाला झाग: डिटर्जेंट हो सकता है।"),
   mlbl="मिथक या सच?", m=("गाढ़ा दूध हमेशा शुद्ध होता है।", "मिथक",
      "गाढ़ापन <b>फैट और नस्ल</b> पर निर्भर करता है: भैंस का दूध गाय के दूध से स्वाभाविक रूप से गाढ़ा होता है। गाढ़ा करने वाली चीज़ें भी यह नकली रूप से कर सकती हैं। <b>अंदाज़ा नहीं, जाँच करें।</b>"),
   img="तस्वीर: AI चित्रण।"),
 "gu": dict(tag="3/3 · ગુજરાતી", lbl="શુદ્ધતા ચકાસણી #2", ok="શુદ્ધ લાગે છે", wo="ધ્યાન રાખો",
   c=("તમારા દૂધમાં", "ડિટર્જન્ટ?", ["5–10 ml દૂધમાં એટલું જ પાણી ઉમેરો.", "બરાબર હલાવો."],
      "ફક્ત થોડું પાતળું ફીણ.", "ઘટ્ટ, લાંબો સમય ટકતું ફીણ: ડિટર્જન્ટ હોઈ શકે."),
   mlbl="ભ્રમ કે હકીકત?", m=("ઘટ્ટ દૂધ હંમેશા શુદ્ધ હોય છે.", "ભ્રમ",
      "ઘટ્ટપણું <b>ફેટ અને જાત</b> પર આધાર રાખે છે: ભેંસનું દૂધ ગાયના દૂધ કરતાં કુદરતી રીતે ઘટ્ટ હોય છે. ઘટ્ટ બનાવનારી વસ્તુઓથી પણ તે બનાવટી રીતે ઘટ્ટ થઈ શકે. <b>અંદાજ નહીં, ચકાસણી કરો.</b>"),
   img="ચિત્ર: AI ચિત્રણ."),
}
for k, t in T.items():
    h, g, steps, pure, warn = t["c"]
    html = A.check(2, h, g, "detergent", steps, pure, warn, "flask")
    (OUT / f"ml_d02_0800_check2_detergent_{k}.html").write_text(finish(html, t["tag"], [
        ("PURITY CHECK #2", t["lbl"]), ("LOOKS PURE", t["ok"]), ("WATCH OUT", t["wo"]),
        (A.SRC + " Images: AI illustration.", SRC[k])]))
    claim, verdict, ex = t["m"]
    html = A.myth(claim, verdict, ex, art="cow_buffalo.jpg")
    (OUT / f"ml_d02_1300_myth_thick_{k}.html").write_text(finish(html, t["tag"], [
        ("MYTH OR FACT?", t["mlbl"]), ("Image: AI illustration.", t["img"])]).replace("</head>", "<style>.stamp{letter-spacing:0 !important}</style></head>", 1))
for name in ["d02_0800_check2_detergent", "d02_1300_myth_thick"]:
    html = (OUT / f"aw_{name}.html").read_text()
    (OUT / f"ml_{name}_en.html").write_text(finish(html, "1/3 · English", []))
print("ok")
