"""Week 4 (Dec 28 - Jan 3, curd, chaas, lassi & sweets): 13 awareness carousels (EN/HI/GU) + 5 English quiz/poll singles. Reels are built separately (reels_w4.py)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
from ml_day1 import finish, OUT
TAG = {"en": "1/3 · English", "hi": "2/3 · हिन्दी", "gu": "3/3 · ગુજરાતી"}
SRC = {"en": A.SRC,
       "hi": "घरेलू जाँचें FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है।",
       "gu": "ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે."}
MLBL = {"en": "MYTH OR FACT?", "hi": "मिथक या सच?", "gu": "ભ્રમ કે હકીકત?"}
LF = "<style>.src{margin-bottom:16px !important}.li{font-size:28px !important}.gi{mix-blend-mode:multiply}</style></head>"
L = {}
L["d22_0800_check9_curd_starch"] = (["glass", "flask", "drop", "eye"], "curd", {
 "en": ("PURITY CHECK #9", "Starch", "in your curd?", ["Mix 1 tsp of curd with a little water and boil it", "Let it cool down fully", "Add 2–3 drops of tincture of iodine", "<b>Turns blue:</b> starch may be present. No blue: no starch found"], "SRC"),
 "hi": ("शुद्धता जाँच #9", "स्टार्च", "आपके दही में?", ["1 चम्मच दही थोड़े पानी में मिलाकर उबालें", "पूरी तरह ठंडा होने दें", "आयोडीन टिंचर की 2–3 बूँदें डालें", "<b>नीला हो जाए:</b> स्टार्च हो सकता है। नीला न हो: स्टार्च नहीं मिला"], "SRC"),
 "gu": ("શુદ્ધતા ચકાસણી #9", "સ્ટાર્ચ", "તમારા દહીંમાં?", ["1 ચમચી દહીં થોડા પાણીમાં ભેળવીને ઉકાળો", "પૂરેપૂરું ઠંડું થવા દો", "આયોડિન ટિંકચરનાં 2–3 ટીપાં ઉમેરો", "<b>વાદળી થાય:</b> સ્ટાર્ચ હોઈ શકે. વાદળી ન થાય: સ્ટાર્ચ મળ્યો નથી"], "SRC")})
L["d23_0800_check10_silver_vark"] = (["star", "shield", "eye", "search"], "magnifier", {
 "en": ("PURITY CHECK #10", "Is that silver vark", "real silver?", ["Take a small piece of the vark from the sweet", "Hold it with tongs over a flame, away from children", "<b>Real silver:</b> burns away and leaves a small shiny white ball", "<b>Aluminium:</b> leaves a dark grey or black ash"], "SRC"),
 "hi": ("शुद्धता जाँच #10", "मिठाई का चाँदी वर्क", "असली चाँदी है?", ["मिठाई से वर्क का छोटा टुकड़ा लें", "चिमटे से आग पर रखें, बच्चों से दूर", "<b>असली चाँदी:</b> जलकर छोटी चमकदार सफ़ेद गोली छोड़ती है", "<b>एल्युमिनियम:</b> गहरी स्लेटी या काली राख छोड़ता है"], "SRC"),
 "gu": ("શુદ્ધતા ચકાસણી #10", "મીઠાઈનો ચાંદીનો વરખ", "અસલી ચાંદી છે?", ["મીઠાઈમાંથી વરખનો નાનો ટુકડો લો", "ચીપિયાથી આગ પર રાખો, બાળકોથી દૂર", "<b>અસલી ચાંદી:</b> બળીને નાની ચમકતી સફેદ ગોળી છોડે છે", "<b>એલ્યુમિનિયમ:</b> ઘેરી રાખોડી કે કાળી રાખ છોડે છે"], "SRC")})
L["d23_1300_sweet_shop_fssai"] = (["law", "home", "shield", "calendar"], "magnifier", {
 "en": ("BEFORE YOU BUY SWEETS", "Does your sweet shop", "show its FSSAI board?", ["Look for the FSSAI licence or registration on display", "Check the shop and the counters look clean", "Sweets are covered, not open to flies and dust", "Ask when they were made; buy fresh, in small amounts"], "Save this for your New Year sweet shopping 📌"),
 "hi": ("मिठाई खरीदने से पहले", "मिठाई की दुकान पर", "FSSAI बोर्ड है?", ["FSSAI लाइसेंस या रजिस्ट्रेशन दिखाया गया हो", "दुकान और काउंटर साफ़ हों", "मिठाइयाँ ढकी हों, मक्खियों और धूल से बचीं", "पूछें कब बनीं; ताज़ा और थोड़ी मात्रा में खरीदें"], "नए साल की मिठाई की खरीदारी के लिए इसे सेव करें 📌"),
 "gu": ("મીઠાઈ ખરીદતા પહેલાં", "શું તમારી મીઠાઈની દુકાન", "FSSAI બોર્ડ બતાવે છે?", ["FSSAI લાઇસન્સ કે રજિસ્ટ્રેશન દેખાડેલું હોય", "દુકાન અને કાઉન્ટર સ્વચ્છ હોય", "મીઠાઈ ઢાંકેલી હોય, માખી અને ધૂળથી બચેલી", "પૂછો ક્યારે બની; તાજી અને થોડી માત્રામાં ખરીદો"], "નવા વર્ષની મીઠાઈની ખરીદી માટે આ સેવ કરો 📌")})
L["d24_0800_chaas_lassi"] = (["bowl", "drop", "leaf", "star"], "chaas", {
 "en": ("KNOW YOUR GLASS", "Chaas or lassi:", "what goes in?", ["<b>Chaas:</b> curd churned with plenty of water", "Salt, roasted jeera, ginger or coriander for flavour", "<b>Lassi:</b> curd churned with less water, sweet or salted", "Both start with good curd, nothing more is needed"], "Which one do you drink more: chaas or lassi?"),
 "hi": ("अपना गिलास जानिए", "छाछ या लस्सी:", "इसमें क्या होता है?", ["<b>छाछ:</b> दही को ज़्यादा पानी के साथ मथकर", "स्वाद के लिए नमक, भुना जीरा, अदरक या धनिया", "<b>लस्सी:</b> दही को कम पानी के साथ मथकर, मीठी या नमकीन", "दोनों की शुरुआत अच्छे दही से, और कुछ ज़रूरी नहीं"], "आप ज़्यादा क्या पीते हैं: छाछ या लस्सी?"),
 "gu": ("તમારો ગ્લાસ જાણો", "છાશ કે લસ્સી:", "એમાં શું હોય?", ["<b>છાશ:</b> દહીંને વધુ પાણી સાથે વલોવીને", "સ્વાદ માટે મીઠું, શેકેલું જીરું, આદુ કે કોથમીર", "<b>લસ્સી:</b> દહીંને ઓછા પાણી સાથે વલોવીને, મીઠી કે ખારી", "બંનેની શરૂઆત સારા દહીંથી, બીજું કંઈ જરૂરી નથી"], "તમે વધુ શું પીઓ છો: છાશ કે લસ્સી?")})
L["d25_0800_nye_checklist"] = (["gift", "glass", "jar", "home"], "magnifier", {
 "en": ("NEW YEAR'S EVE", "Shopping for the party?", "Check these 4 things.", ["Paneer and sweets: from a licensed shop, made today", "Milk and curd: sealed pack, check the use-by date", "Ghee: label says “ghee”, FSSAI number printed", "Keep dairy cold until you serve it"], "Save this for your party shopping 📌"),
 "hi": ("नए साल की शाम", "पार्टी की खरीदारी?", "ये 4 बातें देखें।", ["पनीर और मिठाई: लाइसेंस वाली दुकान से, आज की बनी", "दूध और दही: सील पैक, एक्सपायरी तारीख़ देखें", "घी: लेबल पर “घी” और FSSAI नंबर छपा हो", "परोसने तक डेयरी चीज़ें ठंडी रखें"], "पार्टी की खरीदारी के लिए इसे सेव करें 📌"),
 "gu": ("નવા વર્ષની સાંજ", "પાર્ટીની ખરીદી?", "આ 4 વાત જુઓ.", ["પનીર અને મીઠાઈ: લાઇસન્સવાળી દુકાનેથી, આજની બનેલી", "દૂધ અને દહીં: સીલ પેક, એક્સપાયરી તારીખ જુઓ", "ઘી: લેબલ પર “ઘી” અને FSSAI નંબર છપાયેલો હોય", "પીરસો ત્યાં સુધી ડેરી વસ્તુ ઠંડી રાખો"], "પાર્ટીની ખરીદી માટે આ સેવ કરો 📌")})
L["d26_1300_ten_tests"] = (["drop", "flask", "glass", "eye", "star"], None, {
 "en": ("SAVE THIS POST", "10 home tests", "we learned in 30 days.", ["<b>Milk:</b> water (drop test) and detergent (shake test)", "<b>Milk:</b> starch (iodine) and urea (red litmus)", "<b>Paneer and khoa:</b> starch, boil, cool, iodine", "<b>Ghee and butter:</b> starch with iodine", "<b>Curd:</b> starch · <b>Sweets:</b> silver vark flame test"], "SRC"),
 "hi": ("यह पोस्ट सेव करें", "10 घरेलू जाँचें", "जो 30 दिनों में सीखीं।", ["<b>दूध:</b> पानी (बूँद जाँच) और डिटर्जेंट (हिलाकर जाँच)", "<b>दूध:</b> स्टार्च (आयोडीन) और यूरिया (लाल लिटमस)", "<b>पनीर और खोया:</b> स्टार्च, उबालें, ठंडा करें, आयोडीन", "<b>घी और मक्खन:</b> आयोडीन से स्टार्च", "<b>दही:</b> स्टार्च · <b>मिठाई:</b> चाँदी वर्क की आग जाँच"], "SRC"),
 "gu": ("આ પોસ્ટ સેવ કરો", "10 ઘરેલુ ચકાસણી", "જે 30 દિવસમાં શીખ્યા.", ["<b>દૂધ:</b> પાણી (ટીપાં ચકાસણી) અને ડિટર્જન્ટ (હલાવીને ચકાસણી)", "<b>દૂધ:</b> સ્ટાર્ચ (આયોડિન) અને યુરિયા (લાલ લિટમસ)", "<b>પનીર અને માવો:</b> સ્ટાર્ચ, ઉકાળો, ઠંડું કરો, આયોડિન", "<b>ઘી અને માખણ:</b> આયોડિનથી સ્ટાર્ચ", "<b>દહીં:</b> સ્ટાર્ચ · <b>મીઠાઈ:</b> ચાંદીના વરખની આગ ચકાસણી"], "SRC")})
L["d27_0800_store_dairy"] = (["home", "drop", "calendar", "eye"], "ghee_jar", {
 "en": ("KEEP IT FRESH", "Milk, paneer, ghee:", "how to store each.", ["<b>Milk:</b> boil, cool, cover and keep in the fridge", "<b>Paneer:</b> in a covered box in the fridge, use soon", "<b>Ghee:</b> clean, dry jar, dry spoon, away from the stove", "Smells sour or looks off? Don’t use it"], "Save this for your kitchen 📌"),
 "hi": ("ताज़ा रखें", "दूध, पनीर, घी:", "कैसे रखें।", ["<b>दूध:</b> उबालें, ठंडा करें, ढककर फ़्रिज में रखें", "<b>पनीर:</b> ढके डिब्बे में फ़्रिज में, जल्दी इस्तेमाल करें", "<b>घी:</b> साफ़, सूखा डिब्बा, सूखा चम्मच, चूल्हे से दूर", "खट्टी गंध आए या ठीक न लगे? इस्तेमाल न करें"], "अपनी रसोई के लिए इसे सेव करें 📌"),
 "gu": ("તાજું રાખો", "દૂધ, પનીર, ઘી:", "કેવી રીતે સાચવવું.", ["<b>દૂધ:</b> ઉકાળો, ઠંડું કરો, ઢાંકીને ફ્રિજમાં રાખો", "<b>પનીર:</b> ઢાંકેલા ડબ્બામાં ફ્રિજમાં, જલ્દી વાપરો", "<b>ઘી:</b> સ્વચ્છ, સૂકો ડબ્બો, સૂકી ચમચી, ચૂલાથી દૂર", "ખાટી ગંધ આવે કે બરાબર ન લાગે? ન વાપરો"], "તમારા રસોડા માટે આ સેવ કરો 📌")})
L["d28_0800_how_to_report"] = (["bill", "news", "phone", "phone"], "magnifier", {
 "en": ("FOUND SOMETHING WRONG?", "How to report it,", "step by step.", ["Keep the pack, the bill and a photo of the label", "Note the shop name, the date and what you saw", "Call the FSSAI helpline: 1800-11-2100", "Or file it in FSSAI’s Food Safety Connect app"], "Reporting helps everyone buy safer food."),
 "hi": ("कुछ गड़बड़ मिली?", "शिकायत कैसे करें,", "एक-एक कदम।", ["पैक, बिल और लेबल की फ़ोटो संभालकर रखें", "दुकान का नाम, तारीख़ और क्या देखा, लिख लें", "FSSAI हेल्पलाइन पर कॉल करें: 1800-11-2100", "या FSSAI के Food Safety Connect ऐप पर दर्ज करें"], "शिकायत करने से सबको सुरक्षित खाना मिलता है।"),
 "gu": ("કંઈક ખોટું મળ્યું?", "ફરિયાદ કેવી રીતે કરવી,", "એક-એક પગલું.", ["પેક, બિલ અને લેબલનો ફોટો સાચવી રાખો", "દુકાનનું નામ, તારીખ અને શું જોયું, લખી લો", "FSSAI હેલ્પલાઇન પર કૉલ કરો: 1800-11-2100", "અથવા FSSAIની Food Safety Connect એપ પર નોંધાવો"], "ફરિયાદ કરવાથી સૌને સુરક્ષિત ખોરાક મળે છે.")})
M = {}
M["d22_1300_myth_thick_curd"] = ("curd", {
 "en": ("Thick curd always means full-cream milk.", "MYTH", "Thickness depends on <b>how long it sets, the warmth and the culture</b>, and thickeners can be added. <b>Thick isn’t proof; a test is.</b>"),
 "hi": ("गाढ़ा दही मतलब हमेशा फ़ुल-क्रीम दूध।", "मिथक", "गाढ़ापन <b>जमने के समय, गर्माहट और जामन</b> पर निर्भर है, और गाढ़ा करने वाली चीज़ें मिलाई भी जा सकती हैं। <b>गाढ़ापन सबूत नहीं; जाँच है।</b>"),
 "gu": ("ઘટ્ટ દહીં એટલે હંમેશા ફુલ-ક્રીમ દૂધ.", "ભ્રમ", "ઘટ્ટપણું <b>જામવાના સમય, ગરમાવો અને મેળવણ</b> પર આધાર રાખે છે, અને ઘટ્ટ કરનારી વસ્તુ ઉમેરી પણ શકાય. <b>ઘટ્ટપણું પુરાવો નથી; ચકાસણી છે.</b>")})
M["d24_1300_myth_creamy_lassi"] = ("lassi", {
 "en": ("Creamy lassi needs a thickener.", "MYTH", "Good curd, <b>churned well with little water</b>, gives a thick, creamy lassi on its own. <b>Nothing extra is needed.</b>"),
 "hi": ("मलाईदार लस्सी के लिए थिकनर ज़रूरी है।", "मिथक", "अच्छा दही, <b>कम पानी के साथ अच्छी तरह मथा जाए</b>, तो अपने आप गाढ़ी, मलाईदार लस्सी बनती है। <b>कुछ और ज़रूरी नहीं।</b>"),
 "gu": ("મલાઈદાર લસ્સી માટે થિકનર જરૂરી છે.", "ભ્રમ", "સારું દહીં, <b>ઓછા પાણી સાથે સારી રીતે વલોવાય</b>, તો આપમેળે ઘટ્ટ, મલાઈદાર લસ્સી બને છે. <b>બીજું કંઈ જરૂરી નથી.</b>")})
M["d25_1300_myth_bright_sweets"] = ("magnifier", {
 "en": ("Brighter colour means better sweets.", "MYTH", "Colour can be <b>added</b>, and bright doesn’t mean fresh. Buy from a <b>licensed shop</b>, ask when it was made, and <b>check the silver vark.</b>"),
 "hi": ("ज़्यादा चटक रंग मतलब बेहतर मिठाई।", "मिथक", "रंग <b>मिलाया</b> जा सकता है, और चटक का मतलब ताज़ा नहीं। <b>लाइसेंस वाली दुकान</b> से खरीदें, पूछें कब बनी, और <b>चाँदी वर्क जाँचें।</b>"),
 "gu": ("વધુ ચટક રંગ એટલે વધુ સારી મીઠાઈ.", "ભ્રમ", "રંગ <b>ઉમેરી</b> શકાય છે, અને ચટક એટલે તાજું નહીં. <b>લાઇસન્સવાળી દુકાને</b>થી ખરીદો, પૂછો ક્યારે બની, અને <b>ચાંદીનો વરખ ચકાસો.</b>")})
M["d27_1300_myth_fridge_week"] = ("calendar", {
 "en": ("Milk in the fridge stays good for a week.", "MYTH", "The fridge <b>slows spoiling, it doesn’t stop it</b>. Follow the <b>use-by date</b> on the pack, keep boiled milk covered, and <b>smell it before use.</b>"),
 "hi": ("फ़्रिज में रखा दूध एक हफ़्ते तक ठीक रहता है।", "मिथक", "फ़्रिज <b>ख़राब होना धीमा करता है, रोकता नहीं</b>। पैक पर <b>एक्सपायरी तारीख़</b> मानें, उबला दूध ढककर रखें, और <b>इस्तेमाल से पहले सूँघें।</b>"),
 "gu": ("ફ્રિજમાં રાખેલું દૂધ એક અઠવાડિયું સારું રહે છે.", "ભ્રમ", "ફ્રિજ <b>બગડવાનું ધીમું કરે છે, અટકાવતું નથી</b>. પેક પરની <b>એક્સપાયરી તારીખ</b> માનો, ઉકાળેલું દૂધ ઢાંકીને રાખો, અને <b>વાપરતા પહેલાં સૂંઘો.</b>")})
S = {}
S["d26_0800_new_year"] = ("cow", {
 "en": ("HAPPY NEW YEAR 2027", "One resolution:", "know what you eat.", "Read the label, try a home test, and ask where your food comes from. <b>Happy New Year from Team Satvik.</b>"),
 "hi": ("नया साल 2027 मुबारक", "एक संकल्प:", "जानें आप क्या खाते हैं।", "लेबल पढ़ें, घरेलू जाँच करें, और पूछें कि खाना कहाँ से आता है। <b>टीम सात्विक की ओर से नए साल की शुभकामनाएँ।</b>"),
 "gu": ("નવું વર્ષ 2027 મુબારક", "એક સંકલ્પ:", "જાણો તમે શું ખાઓ છો.", "લેબલ વાંચો, ઘરેલુ ચકાસણી કરો, અને પૂછો કે ખોરાક ક્યાંથી આવે છે. <b>ટીમ સાત્વિક તરફથી નવા વર્ષની શુભેચ્છા.</b>")})
n = 0
for key, (ics, big, langs) in L.items():
    for k, (lb, h, g, items, foot) in langs.items():
        f = SRC[k] if foot == "SRC" else foot
        html = A.lst(lb, h, g, list(zip(ics, items)), big, f)
        (OUT / f"w4_{key}_{k}.html").write_text(finish(html, TAG[k], []).replace("</head>", LF, 1)); n += 1
for key, (ic, langs) in M.items():
    for k, (c, v, ex) in langs.items():
        html = A.myth(c, v, ex).replace("MYTH OR FACT?", MLBL[k])
        assert ex + "</div>" in html
        html = html.replace(ex + "</div>", ex + f'</div><div style="margin-top:14px;display:flex;justify-content:center;flex-shrink:0">{A.gi(ic, 230)}</div>', 1)
        html = html.replace("</head>", "<style>.gi{mix-blend-mode:multiply}</style></head>", 1)
        (OUT / f"w4_{key}_{k}.html").write_text(finish(html, TAG[k], [])); n += 1
for key, (ic, langs) in S.items():
    for k, (lb, h, g, txt) in langs.items():
        html = A.statement(lb, h, g, ic, txt, 300).replace("</head>", "<style>.gi{mix-blend-mode:multiply}</style></head>", 1)
        (OUT / f"w4_{key}_{k}.html").write_text(finish(html, TAG[k], [])); n += 1
Q7 = "Your curd is very thick. What does that prove?"
Q7o = ["It’s made from full-cream milk", "It’s 100% pure", "Nothing on its own: a test does", "It has no water"]
Q8 = "You burn a piece of real silver vark. What’s left?"
Q8o = ["Dark grey or black ash", "A small shiny white ball", "A sticky brown spot", "Nothing at all"]
Q = {
 "d22_1900_quiz7": A.quiz(Q7, Q7o),
 "d23_1900_quiz7_answer": A.quiz(Q7, Q7o, win=2, hint="Thickness depends on setting time, warmth and the culture. Only a test tells you what’s in it."),
 "d27_1900_quiz8": A.quiz(Q8, Q8o),
 "d28_1900_quiz8_answer": A.quiz(Q8, Q8o, win=1, hint="Real silver leaves a shiny white ball; aluminium leaves dark ash. (Source: FSSAI DART)"),
 "d26_1900_poll_first_test": A.quiz("Which home test will you try first this year?", ["Water in milk (drop test)", "Starch (iodine)", "Detergent (shake test)", "Silver vark (flame test)"],
     hint="Tell us A, B, C or D in the comments.").replace("PURITY QUIZ", "QUICK POLL"),
}
for key, html in Q.items():
    (OUT / f"w4_{key}.html").write_text(html); n += 1
print("files", n)
