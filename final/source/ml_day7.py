"""Day 7 awareness posts in 3 languages (same icons/images as English)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
from ml_day1 import finish, OUT
NW = lambda s: f'<span style="white-space:nowrap">{s}</span>'
T = {
 "en": dict(tag="1/3 · English",
   r=("FOUND SOMETHING WRONG?", "Report it.", "It takes 2 minutes.",
      ["Call FSSAI’s free helpline: " + NW("1800-11-2100"), "Or use the Food Safety Connect app", "Keep the packet and the bill as proof"],
      "Complaints help food-safety teams know where to check."),
   w=("WEEK 1 RECAP", "What you learned", "this week.",
      ["Water, detergent, starch and urea tests", "How to read a milk packet", "5 red flags to look closer", "How to report adulteration"],
      "Home tests from FSSAI DART. A home test is a first check; only a lab confirms."),
   n=("COMING NEXT WEEK", "Is your paneer", "real paneer?",
      "“Analogue” paneer, starch in paneer and khoa, and how to read the label. <b>Follow so you don’t miss it.</b>", None)),
 "hi": dict(tag="2/3 · हिन्दी",
   r=("कुछ गड़बड़ मिली?", "शिकायत करें।", "बस 2 मिनट लगते हैं।",
      ["FSSAI की मुफ़्त हेल्पलाइन: " + NW("1800-11-2100"), "या Food Safety Connect ऐप इस्तेमाल करें", "पैकेट और बिल सबूत के तौर पर रखें"],
      "शिकायतों से फ़ूड-सेफ़्टी टीमों को पता चलता है कि कहाँ जाँच करनी है।"),
   w=("पहले हफ़्ते का सार", "आपने क्या सीखा", "इस हफ़्ते।",
      ["पानी, डिटर्जेंट, स्टार्च और यूरिया की जाँच", "दूध का पैकेट कैसे पढ़ें", "ध्यान देने लायक 5 चेतावनी संकेत", "मिलावट की शिकायत कैसे करें"],
      "घरेलू जाँचें FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है।"),
   n=("अगले हफ़्ते", "क्या आपका पनीर", "असली पनीर है?",
      "“एनालॉग” पनीर, पनीर और खोये में स्टार्च, और लेबल कैसे पढ़ें। <b>फ़ॉलो करें ताकि छूटे नहीं।</b>", "तस्वीर: AI चित्रण।")),
 "gu": dict(tag="3/3 · ગુજરાતી",
   r=("કંઈક ખોટું મળ્યું?", "ફરિયાદ કરો.", "ફક્ત 2 મિનિટ લાગે છે.",
      ["FSSAIની મફત હેલ્પલાઇન: " + NW("1800-11-2100"), "અથવા Food Safety Connect ઍપ વાપરો", "પેકેટ અને બિલ પુરાવા તરીકે રાખો"],
      "ફરિયાદોથી ફૂડ-સેફ્ટી ટીમોને ખબર પડે છે કે ક્યાં તપાસ કરવી."),
   w=("પહેલા અઠવાડિયાનો સાર", "તમે શું શીખ્યા", "આ અઠવાડિયે.",
      ["પાણી, ડિટર્જન્ટ, સ્ટાર્ચ અને યુરિયાની ચકાસણી", "દૂધનું પેકેટ કેવી રીતે વાંચવું", "ધ્યાન આપવા જેવા 5 ચેતવણી સંકેત", "ભેળસેળની ફરિયાદ કેવી રીતે કરવી"],
      "ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે."),
   n=("આવતા અઠવાડિયે", "શું તમારું પનીર", "અસલી પનીર છે?",
      "“એનાલોગ” પનીર, પનીર અને માવામાં સ્ટાર્ચ, અને લેબલ કેવી રીતે વાંચવું. <b>ફોલો કરો જેથી ચૂકી ન જાઓ.</b>", "ચિત્ર: AI ચિત્રણ.")),
}
FIX = "<style>.stamp{letter-spacing:0 !important}.photo{height:315px !important;margin-top:10px}.src{margin-bottom:16px !important}</style></head>"
LF = "<style>.src{margin-bottom:16px !important}</style></head>"
for k, t in T.items():
    lb, h, g, items, foot = t["r"]
    html = A.lst(lb, h, g, list(zip(["chat", "phone", "bill"], items)), "scale", foot)
    (OUT / f"ml_d07_0800_report_it_{k}.html").write_text(finish(html, t["tag"], []).replace("</head>", LF, 1))
    lb, h, g, items, foot = t["w"]
    html = A.lst(lb, h, g, list(zip(["drop", "search", "shield", "law"], items)), "magnifier", foot)
    (OUT / f"ml_d07_1300_week1_recap_{k}.html").write_text(finish(html, t["tag"], []).replace("</head>", LF, 1))
    lb, h, g, txt, img = t["n"]
    html = A.statement(lb, h, g, None, txt, 300, "paneer")
    rep = [("Image: AI illustration.", img)] if img else []
    (OUT / f"ml_d07_1900_next_week_{k}.html").write_text(finish(html, t["tag"], rep).replace("</head>", FIX, 1))
print("ok")
