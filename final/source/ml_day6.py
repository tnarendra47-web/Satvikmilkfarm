"""Day 6 awareness posts in 3 languages (same icons/images as English)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
from ml_day1 import finish, OUT
T = {
 "hi": dict(tag="2/3 · हिन्दी",
   c=("यह पोस्ट सेव करें", "दूध: 4 घरेलू जाँच", "एक कार्ड पर।",
      ["<b>पानी:</b> ढलान वाली सतह पर एक बूँद", "<b>डिटर्जेंट:</b> पानी के साथ हिलाएँ",
       "<b>स्टार्च:</b> आयोडीन से नीला रंग", "<b>यूरिया:</b> दाल पाउडर + लाल लिटमस"],
      "घरेलू जाँचें FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है।"),
   m=("मिथक या सच?", "सफ़ेद दिखता है, तो दूध शुद्ध है।", "मिथक",
      "स्टार्च, यूरिया और डिटर्जेंट <b>दूध का रंग नहीं बदलते</b>। मिलावट दिखती नहीं, इसलिए जाँच करें।",
      "तस्वीर: AI चित्रण।")),
 "gu": dict(tag="3/3 · ગુજરાતી",
   c=("આ પોસ્ટ સેવ કરો", "દૂધ: 4 ઘરેલુ ચકાસણી", "એક કાર્ડ પર.",
      ["<b>પાણી:</b> ઢાળવાળી સપાટી પર એક ટીપું", "<b>ડિટર્જન્ટ:</b> પાણી સાથે હલાવો",
       "<b>સ્ટાર્ચ:</b> આયોડિનથી વાદળી રંગ", "<b>યુરિયા:</b> દાળ પાવડર + લાલ લિટમસ"],
      "ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે."),
   m=("ભ્રમ કે હકીકત?", "સફેદ દેખાય છે, તો દૂધ શુદ્ધ છે.", "ભ્રમ",
      "સ્ટાર્ચ, યુરિયા અને ડિટર્જન્ટ <b>દૂધનો રંગ બદલતા નથી</b>. ભેળસેળ દેખાતી નથી, એટલે ચકાસણી કરો.",
      "ચિત્ર: AI ચિત્રણ.")),
}
ICONS = ["drop", "flask", "search", "cube"]
for k, t in T.items():
    lbl, h, g, items, foot = t["c"]
    html = A.lst(lbl, h, g, list(zip(ICONS, items)), None, foot)
    (OUT / f"ml_d06_0800_cheat_sheet_milk_{k}.html").write_text(finish(html, t["tag"], []))
    ml, claim, verdict, ex, img = t["m"]
    html = A.myth(claim, verdict, ex, art="white.jpg")
    (OUT / f"ml_d06_1300_myth_white_{k}.html").write_text(finish(html, t["tag"], [
        ("MYTH OR FACT?", ml), ("Image: AI illustration.", img)]).replace("</head>", "<style>.stamp{letter-spacing:0 !important}</style></head>", 1))
for name in ["d06_0800_cheat_sheet_milk", "d06_1300_myth_white"]:
    html = (OUT / f"aw_{name}.html").read_text()
    (OUT / f"ml_{name}_en.html").write_text(finish(html, "1/3 · English", []))
print("ok")
