"""Day 4 awareness posts in 3 languages (same images/icons)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
from ml_day1 import finish, OUT
SRC = {"hi": "घरेलू जाँचें FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है। तस्वीरें: AI चित्रण।",
       "gu": "ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે. ચિત્રો: AI ચિત્રણ."}
T = {
 "hi": dict(tag="2/3 · हिन्दी", lbl="शुद्धता जाँच #4", ok="शुद्ध लगता है", wo="सावधान",
   c=("आपके दूध में", "यूरिया?", ["एक छोटे गिलास में एक चम्मच दूध लें।", "उसमें आधा चम्मच सोयाबीन या अरहर दाल का पाउडर मिलाएँ।", "5 मिनट बाद लाल लिटमस पेपर 30 सेकंड के लिए डुबोएँ।"],
      "पेपर लाल ही रहता है।", "पेपर नीला हो जाए: यूरिया हो सकता है।"),
   mlbl="मिथक या सच?", m=("दूध उबालने से मिलावट निकल जाती है।", "मिथक",
      "उबालने से कीटाणु मरने में मदद मिलती है, लेकिन <b>यूरिया, डिटर्जेंट और स्टार्च दूध में ही रहते हैं</b>। उबालना दूध को पीने के लिए सुरक्षित बनाता है, शुद्ध नहीं।"),
   img="तस्वीर: AI चित्रण।",
   q=("हमें बताइए", "क्या कभी अपने", "दूध पर शक हुआ?", "स्वाद, गंध या बहुत कम लगने वाली कीमत? <b>कमेंट में बताइए।</b> हम हर जवाब पढ़ते हैं।")),
 "gu": dict(tag="3/3 · ગુજરાતી", lbl="શુદ્ધતા ચકાસણી #4", ok="શુદ્ધ લાગે છે", wo="ધ્યાન રાખો",
   c=("તમારા દૂધમાં", "યુરિયા?", ["નાના ગ્લાસમાં એક ચમચી દૂધ લો.", "તેમાં અડધી ચમચી સોયાબીન કે તુવેર દાળનો પાઉડર ભેળવો.", "5 મિનિટ પછી લાલ લિટમસ પેપર 30 સેકન્ડ માટે ડુબાડો."],
      "પેપર લાલ જ રહે છે.", "પેપર વાદળી થઈ જાય: યુરિયા હોઈ શકે."),
   mlbl="ભ્રમ કે હકીકત?", m=("દૂધ ઉકાળવાથી ભેળસેળ નીકળી&nbsp;જાય&nbsp;છે.", "ભ્રમ",
      "ઉકાળવાથી જીવાણુ મરવામાં મદદ મળે છે, પણ <b>યુરિયા, ડિટર્જન્ટ અને સ્ટાર્ચ દૂધમાં જ રહે છે</b>. ઉકાળવાથી દૂધ પીવા માટે સુરક્ષિત બને છે, શુદ્ધ નહીં."),
   img="ચિત્ર: AI ચિત્રણ.",
   q=("અમને કહો", "શું ક્યારેય તમારા", "દૂધ પર શંકા થઈ?", "સ્વાદ, ગંધ કે ખૂબ ઓછી લાગતી કિંમત? <b>કોમેન્ટમાં કહો.</b> અમે દરેક જવાબ વાંચીએ છીએ.")),
}
for k, t in T.items():
    h, g, steps, pure, warn = t["c"]
    html = A.check(4, h, g, "urea", steps, pure, warn, "flask")
    (OUT / f"ml_d04_0800_check4_urea_{k}.html").write_text(finish(html, t["tag"], [
        ("PURITY CHECK #4", t["lbl"]), ("LOOKS PURE", t["ok"]), ("WATCH OUT", t["wo"]),
        (A.SRC + " Images: AI illustration.", SRC[k])]))
    claim, verdict, ex = t["m"]
    html = A.myth(claim, verdict, ex, art="boiling.jpg")
    (OUT / f"ml_d04_1300_myth_boiling_{k}.html").write_text(finish(html, t["tag"], [
        ("MYTH OR FACT?", t["mlbl"]), ("Image: AI illustration.", t["img"])]).replace("</head>", "<style>.stamp{letter-spacing:0 !important}</style></head>", 1))
    lb, h, g, txt = t["q"]
    for v in ["doubt", "doubt_b"]:
        sfx = "" if v == "doubt" else "_b"
        (OUT / f"ml_d04_1900_question{sfx}_{k}.html").write_text(finish(A.statement(lb, h, g, None, txt, img=v), t["tag"], [("Image: AI illustration.", t["img"])]))
for v in ["doubt", "doubt_b"]:
    sfx = "" if v == "doubt" else "_b"
    (OUT / f"ml_d04_1900_question{sfx}_en.html").write_text(finish(A.statement("TELL US", "Ever doubted", "your milk?", None,
        "Was it the taste, the smell or a price that seemed too good? <b>Tell us in the comments.</b> We read every reply.", img=v), "1/3 · English", []).replace("</head>", "<style>.photo{height:320px !important;margin-top:16px !important}.ex{font-size:27px !important;margin-bottom:4px !important}</style></head>", 1))
for name in ["d04_0800_check4_urea", "d04_1300_myth_boiling"]:
    html = (OUT / f"aw_{name}.html").read_text()
    (OUT / f"ml_{name}_en.html").write_text(finish(html, "1/3 · English", []))
print("ok")
