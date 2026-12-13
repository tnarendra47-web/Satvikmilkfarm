"""Week 2 (Dec 14-20, paneer & khoa): 16 awareness carousels (EN/HI/GU) + 5 English quiz/poll singles."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
from ml_day1 import finish, OUT
NW = lambda s: f'<span style="white-space:nowrap">{s}</span>'
TAG = {"en": "1/3 · English", "hi": "2/3 · हिन्दी", "gu": "3/3 · ગુજરાતી"}
SRC = {"en": A.SRC,
       "hi": "घरेलू जाँचें FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है।",
       "gu": "ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે."}
MLBL = {"en": "MYTH OR FACT?", "hi": "मिथक या सच?", "gu": "ભ્રમ કે હકીકત?"}
PHOTO = {"d08_0800_check5_paneer_starch": "w2p_test.jpg", "d08_1300_know_analogue": "w2p_paneer.jpg",
         "d10_0800_check6_khoa_starch": "w2p_khoa.jpg", "d10_1300_store_paneer": "w2p_store.jpg",
         "d13_0800_make_paneer": "w2p_make.jpg", "d09_1300_myth_cheap_paneer": "w2p_paneer.jpg",
         "d11_1300_myth_crumbles": "w2p_make.jpg", "d12_1300_myth_never_caught": "w2p_test.jpg", "d13_1300_soft_paneer": "w2p_soft.jpg"}
PCSS = ("<style>.ph{position:relative;flex-shrink:0;box-sizing:border-box;width:100%;height:330px;margin:4px auto 18px;border-radius:22px;overflow:hidden;"
        "border:4px solid #C9A24B;box-shadow:0 0 0 7px #FBF6EA,0 0 0 8.5px #C9A24B88}.ph img{width:100%;height:100%;object-fit:cover;display:block}"
        ".ph .ai{position:absolute;right:12px;bottom:10px;background:rgba(57,48,69,.82);color:#FBF6EA;font-size:17px;font-weight:600;"
        "padding:5px 12px;border-radius:14px}</style></head>")
def photo(f, h=250, w="100%"): return f'<div class="ph" style="height:{h}px;width:{w}"><img src="../ai/{f}"><span class="ai">AI-generated, for illustration</span></div>'
LF = "<style>.src{margin-bottom:16px !important}.li{font-size:28px !important}</style></head>"

# ---- list posts: key -> (icons, big icon, {lang: (label, h, g, items, foot)})
L = {}
L["d08_0800_check5_paneer_starch"] = (["flask", "drop", "search", "eye"], "paneer_test", {
 "en": ("PURITY CHECK #5", "Starch", "in your paneer?", ["Crumble a little paneer into 5 ml of water; boil it", "Let it cool", "Add 2–3 drops of tincture of iodine", "<b>Turns blue:</b> starch may be present. No blue: no starch found"], "SRC"),
 "hi": ("शुद्धता जाँच #5", "स्टार्च", "आपके पनीर में?", ["थोड़ा पनीर 5 ml पानी में मसलकर उबालें", "ठंडा होने दें", "आयोडीन टिंचर की 2–3 बूँदें डालें", "<b>नीला हो जाए:</b> स्टार्च हो सकता है। नीला न हो: स्टार्च नहीं मिला"], "SRC"),
 "gu": ("શુદ્ધતા ચકાસણી #5", "સ્ટાર્ચ", "તમારા પનીરમાં?", ["થોડું પનીર 5 ml પાણીમાં ભાંગીને ઉકાળો", "ઠંડું થવા દો", "આયોડિન ટિંકચરનાં 2–3 ટીપાં ઉમેરો", "<b>વાદળી થાય:</b> સ્ટાર્ચ હોઈ શકે. વાદળી ન થાય: સ્ટાર્ચ મળ્યો નથી"], "SRC")})
L["d08_1300_know_analogue"] = (["leaf", "shield", "search", "glass"], "paneer", {
 "en": ("KNOW IT", "What is", "“analogue” paneer?", ["Made with vegetable fat or oil instead of milk fat", "Legal to sell, but only when the label says so", "Look for “analogue” or “non-dairy” on the pack", "It isn’t milk paneer, so it shouldn’t be sold as one"], "Eating out? It’s okay to ask: “Is this milk paneer?”"),
 "hi": ("जानिए", "“एनालॉग” पनीर", "क्या होता है?", ["दूध की वसा की जगह वनस्पति वसा या तेल से बनता है", "बेचना कानूनी है, पर तभी जब लेबल पर लिखा हो", "पैक पर “एनालॉग” या “नॉन-डेयरी” शब्द देखें", "यह दूध का पनीर नहीं है, इसे पनीर बताकर नहीं बेचना चाहिए"], "बाहर खा रहे हैं? पूछना ठीक है: “क्या यह दूध का पनीर है?”"),
 "gu": ("જાણો", "“એનાલોગ” પનીર", "શું છે?", ["દૂધની ચરબીને બદલે વનસ્પતિ ચરબી કે તેલથી બને છે", "વેચવું કાયદેસર છે, પણ ફક્ત લેબલ પર લખ્યું હોય ત્યારે", "પેક પર “એનાલોગ” કે “નોન-ડેરી” શબ્દ જુઓ", "આ દૂધનું પનીર નથી, તેને પનીર કહીને ન વેચવું જોઈએ"], "બહાર જમો છો? પૂછવામાં વાંધો નથી: “શું આ દૂધનું પનીર છે?”")})
L["d09_0800_read_paneer_label"] = (["search", "leaf", "shield", "calendar"], "magnifier", {
 "en": ("READ THE PANEER LABEL", "4 things to check", "before you buy.", ["The words “analogue” or “non-dairy”", "Ingredients: milk, or vegetable fat / oil?", "FSSAI logo and licence number", "Date of manufacture and use-by date"], "No label, no licence number? Ask why."),
 "hi": ("पनीर का लेबल पढ़ें", "खरीदने से पहले", "4 बातें देखें।", ["“एनालॉग” या “नॉन-डेयरी” शब्द", "सामग्री: दूध, या वनस्पति वसा / तेल?", "FSSAI लोगो और लाइसेंस नंबर", "बनने की तारीख़ और इस्तेमाल की आख़िरी तारीख़"], "लेबल या लाइसेंस नंबर नहीं? कारण पूछें।"),
 "gu": ("પનીરનું લેબલ વાંચો", "ખરીદતા પહેલાં", "4 વાત જુઓ.", ["“એનાલોગ” કે “નોન-ડેરી” શબ્દ", "ઘટકો: દૂધ, કે વનસ્પતિ ચરબી / તેલ?", "FSSAI લોગો અને લાઇસન્સ નંબર", "બનાવ્યાની તારીખ અને વાપરવાની છેલ્લી તારીખ"], "લેબલ કે લાઇસન્સ નંબર નથી? કારણ પૂછો.")})
L["d10_0800_check6_khoa_starch"] = (["flask", "drop", "search", "eye"], "paneer_test", {
 "en": ("PURITY CHECK #6", "Starch", "in your khoa / mawa?", ["Mix a little khoa into 5 ml of water and boil it", "Let it cool", "Add 2–3 drops of tincture of iodine", "<b>Turns blue:</b> starch may be present. No blue: no starch found"], "SRC"),
 "hi": ("शुद्धता जाँच #6", "स्टार्च", "आपके खोये / मावे में?", ["थोड़ा खोया 5 ml पानी में मिलाकर उबालें", "ठंडा होने दें", "आयोडीन टिंचर की 2–3 बूँदें डालें", "<b>नीला हो जाए:</b> स्टार्च हो सकता है। नीला न हो: स्टार्च नहीं मिला"], "SRC"),
 "gu": ("શુદ્ધતા ચકાસણી #6", "સ્ટાર્ચ", "તમારા માવામાં?", ["થોડો માવો 5 ml પાણીમાં ભેળવીને ઉકાળો", "ઠંડું થવા દો", "આયોડિન ટિંકચરનાં 2–3 ટીપાં ઉમેરો", "<b>વાદળી થાય:</b> સ્ટાર્ચ હોઈ શકે. વાદળી ન થાય: સ્ટાર્ચ મળ્યો નથી"], "SRC")})
L["d10_1300_store_paneer"] = (["home", "drop", "calendar", "eye"], "paneer", {
 "en": ("KEEP IT FRESH", "Store paneer", "the right way.", ["Keep it in the fridge, in a closed box", "Or keep it covered in water; change the water daily", "Use fresh paneer within 2–3 days", "Sour smell or slimy surface? Don’t use it"], "Freezing it? Thaw it in the fridge, not on the counter."),
 "hi": ("ताज़ा रखें", "पनीर सही तरीके से", "रखें।", ["फ़्रिज में, बंद डिब्बे में रखें", "या पानी में डुबोकर रखें; पानी रोज़ बदलें", "ताज़ा पनीर 2–3 दिन में इस्तेमाल करें", "खट्टी गंध या चिपचिपी सतह? इस्तेमाल न करें"], "फ़्रीज़ किया है? फ़्रिज में ही पिघलाएँ, बाहर नहीं।"),
 "gu": ("તાજું રાખો", "પનીર સાચી રીતે", "સાચવો.", ["ફ્રિજમાં, બંધ ડબ્બામાં રાખો", "અથવા પાણીમાં ડુબાડીને રાખો; પાણી રોજ બદલો", "તાજું પનીર 2–3 દિવસમાં વાપરો", "ખાટી ગંધ કે ચીકણી સપાટી? ન વાપરો"], "ફ્રીઝ કર્યું છે? ફ્રિજમાં જ પીગળાવો, બહાર નહીં.")})
L["d10_1900_our_paneer"] = (["sprout", "flask", "cube", "home"], "cow", {
 "en": ("FROM OUR FARM", "How we make", "our paneer.", ["Milk from our own Gir and HF cows", "Heated and curdled, the traditional way", "Pressed into fresh blocks", "Delivered fresh in Vapi and Valsad"], "Questions? WhatsApp us on 82007 18103."),
 "hi": ("हमारे फ़ार्म से", "हम अपना पनीर", "कैसे बनाते हैं।", ["हमारी अपनी गिर और HF गायों का दूध", "पारंपरिक तरीके से गर्म करके फाड़ा जाता है", "दबाकर ताज़ा ब्लॉक बनाए जाते हैं", "वापी और वलसाड में ताज़ा डिलीवरी"], "सवाल? हमें 82007 18103 पर WhatsApp करें।"),
 "gu": ("અમારા ફાર્મમાંથી", "અમે અમારું પનીર", "કેવી રીતે બનાવીએ છીએ.", ["અમારી પોતાની ગીર અને HF ગાયોનું દૂધ", "પરંપરાગત રીતે ગરમ કરીને ફાડવામાં આવે છે", "દબાવીને તાજા બ્લોક બનાવાય છે", "વાપી અને વલસાડમાં તાજી ડિલિવરી"], "પ્રશ્ન? અમને 82007 18103 પર WhatsApp કરો.")})
L["d11_0800_loose_paneer"] = (["eye", "calendar", "leaf", "bill"], "magnifier", {
 "en": ("BUYING LOOSE PANEER?", "4 checks", "before you buy.", ["Kept cool and covered, not out in the open", "Ask when it was made", "Smells fresh and milky, not sour or oily", "Ask for a bill"], "Then try the starch test at home."),
 "hi": ("खुला पनीर खरीद रहे हैं?", "खरीदने से पहले", "4 जाँचें।", ["ठंडा और ढका हुआ रखा हो, खुले में नहीं", "पूछें कि कब बना था", "ताज़ी दूधिया गंध हो, खट्टी या तेल जैसी नहीं", "बिल ज़रूर माँगें"], "फिर घर पर स्टार्च जाँच करें।"),
 "gu": ("છૂટું પનીર ખરીદો છો?", "ખરીદતા પહેલાં", "4 ચકાસણી.", ["ઠંડું અને ઢાંકેલું રાખ્યું હોય, ખુલ્લામાં નહીં", "પૂછો કે ક્યારે બન્યું હતું", "તાજી દૂધ જેવી ગંધ હોય, ખાટી કે તેલ જેવી નહીં", "બિલ જરૂર માગો"], "પછી ઘરે સ્ટાર્ચ ચકાસણી કરો.")})
L["d12_0800_cheat_sheet_paneer"] = (["search", "shield", "leaf", "bill", "flask"], None, {
 "en": ("SAVE THIS POST", "Paneer and khoa:", "checks on one card.", ["<b>Starch:</b> boil, cool, add iodine; blue = starch", "<b>Label:</b> look for “analogue” or “non-dairy”", "<b>Ingredients:</b> milk, or vegetable fat?", "<b>Loose:</b> ask when it was made; keep the bill", "<b>Vegetable fat:</b> only a lab can confirm"], "SRC"),
 "hi": ("यह पोस्ट सेव करें", "पनीर और खोया:", "सारी जाँचें एक कार्ड पर।", ["<b>स्टार्च:</b> उबालें, ठंडा करें, आयोडीन डालें; नीला = स्टार्च", "<b>लेबल:</b> “एनालॉग” या “नॉन-डेयरी” देखें", "<b>सामग्री:</b> दूध, या वनस्पति वसा?", "<b>खुला:</b> पूछें कब बना; बिल रखें", "<b>वनस्पति वसा:</b> पुष्टि सिर्फ़ लैब करती है"], "SRC"),
 "gu": ("આ પોસ્ટ સેવ કરો", "પનીર અને માવો:", "બધી ચકાસણી એક કાર્ડ પર.", ["<b>સ્ટાર્ચ:</b> ઉકાળો, ઠંડું કરો, આયોડિન ઉમેરો; વાદળી = સ્ટાર્ચ", "<b>લેબલ:</b> “એનાલોગ” કે “નોન-ડેરી” જુઓ", "<b>ઘટકો:</b> દૂધ, કે વનસ્પતિ ચરબી?", "<b>છૂટું:</b> પૂછો ક્યારે બન્યું; બિલ રાખો", "<b>વનસ્પતિ ચરબી:</b> પુષ્ટિ ફક્ત લેબ કરે છે"], "SRC")})
L["d13_0800_make_paneer"] = (["glass", "drop", "bowl", "cube"], "paneer", {
 "en": ("TRY THIS AT HOME", "Make paneer", "in about 30 minutes.", ["Boil 1 litre of full-cream milk, then turn off the heat", "Stir in 2 tbsp lemon juice mixed with 2 tbsp water", "When the milk splits and the whey looks clear, strain it through a muslin cloth", "Rinse, then press it under a weight for 20–30 minutes"], "Made at home, you know exactly what’s in it."),
 "hi": ("घर पर बनाएँ", "पनीर बनाएँ", "लगभग 30 मिनट में।", ["1 लीटर फ़ुल-क्रीम दूध उबालें, फिर आँच बंद करें", "2 चम्मच नींबू का रस 2 चम्मच पानी में मिलाकर डालें और चलाएँ", "दूध फट जाए और पानी साफ़ दिखे, तो मलमल के कपड़े से छान लें", "धोकर किसी वज़न के नीचे 20–30 मिनट दबाएँ"], "घर पर बना हो, तो पता रहता है कि उसमें क्या है।"),
 "gu": ("ઘરે બનાવો", "પનીર બનાવો", "લગભગ 30 મિનિટમાં.", ["1 લિટર ફુલ-ક્રીમ દૂધ ઉકાળો, પછી ગેસ બંધ કરો", "2 ચમચી લીંબુનો રસ 2 ચમચી પાણીમાં ભેળવીને ઉમેરો અને હલાવો", "દૂધ ફાટી જાય અને પાણી સ્વચ્છ દેખાય, ત્યારે મલમલના કપડાથી ગાળી લો", "ધોઈને કોઈ વજન નીચે 20–30 મિનિટ દબાવો"], "ઘરે બનાવેલું હોય, તો ખબર રહે કે તેમાં શું છે.")})
L["d13_1300_soft_paneer"] = (["drop", "bowl", "cube", "eye"], "paneer", {
 "en": ("COOKING TIP", "Keep paneer soft", "4 simple tips.", ["Soak paneer cubes in warm water for 10 minutes", "Add paneer near the end of cooking", "Simmer for 2–3 minutes; don’t overcook", "Cut thicker cubes; thin pieces dry out"], "Fresh paneer stays softer than old paneer."),
 "hi": ("कुकिंग टिप", "पनीर नरम रखें", "4 आसान टिप्स।", ["पनीर के टुकड़े 10 मिनट गुनगुने पानी में भिगोएँ", "पनीर पकाने के आखिर में डालें", "2–3 मिनट धीमी आँच पर पकाएँ; ज़्यादा न पकाएँ", "मोटे टुकड़े काटें; पतले टुकड़े सूख जाते हैं"], "ताज़ा पनीर पुराने पनीर से ज़्यादा नरम रहता है।"),
 "gu": ("કુકિંગ ટિપ", "પનીર નરમ રાખો", "4 સરળ ટિપ્સ.", ["પનીરના ટુકડા 10 મિનિટ નવશેકા પાણીમાં પલાળો", "પનીર રસોઈના અંતે ઉમેરો", "2–3 મિનિટ ધીમા તાપે પકાવો; વધુ ન પકાવો", "જાડા ટુકડા કાપો; પાતળા ટુકડા સુકાઈ જાય છે"], "તાજું પનીર જૂના પનીર કરતાં વધુ નરમ રહે છે.")})
L["d14_0800_week2_recap"] = (["search", "shield", "bill", "bowl"], "magnifier", {
 "en": ("WEEK 2 RECAP", "What you learned", "this week.", ["Starch test for paneer and khoa", "What “analogue” paneer means", "4 checks for loose paneer", "How to make paneer at home"], "SRC"),
 "hi": ("दूसरे हफ़्ते का सार", "आपने क्या सीखा", "इस हफ़्ते।", ["पनीर और खोये की स्टार्च जाँच", "“एनालॉग” पनीर का मतलब", "खुले पनीर की 4 जाँचें", "घर पर पनीर कैसे बनाएँ"], "SRC"),
 "gu": ("બીજા અઠવાડિયાનો સાર", "તમે શું શીખ્યા", "આ અઠવાડિયે.", ["પનીર અને માવાની સ્ટાર્ચ ચકાસણી", "“એનાલોગ” પનીરનો અર્થ", "છૂટા પનીરની 4 ચકાસણી", "ઘરે પનીર કેવી રીતે બનાવવું"], "SRC")})
L["d14_1300_talk_to_us"] = (["chat", "home", "eye", "star"], "house", {
 "en": ("WE’RE HERE TO HELP", "Questions about", "your milk or paneer?", ["WhatsApp us: " + NW("82007 18103"), "Visit satvikmilkfarm.com", "Want to see the farm? Ask us about a visit", "We read every comment and message"], ""),
 "hi": ("हम मदद के लिए हैं", "दूध या पनीर के बारे में", "कोई सवाल?", ["हमें WhatsApp करें: " + NW("82007 18103"), "satvikmilkfarm.com पर आएँ", "फ़ार्म देखना है? विज़िट के बारे में पूछें", "हम हर कमेंट और मैसेज पढ़ते हैं"], ""),
 "gu": ("અમે મદદ માટે છીએ", "દૂધ કે પનીર વિશે", "કોઈ પ્રશ્ન?", ["અમને WhatsApp કરો: " + NW("82007 18103"), "satvikmilkfarm.com ની મુલાકાત લો", "ફાર્મ જોવું છે? મુલાકાત વિશે પૂછો", "અમે દરેક કમેન્ટ અને મેસેજ વાંચીએ છીએ"], "")})

# ---- myths: key -> {lang: (claim, verdict, ex)}
M = {}
M["d09_1300_myth_cheap_paneer"] = {
 "en": ("Cheaper paneer is the same thing.", "MYTH", "Some low-priced packs are <b>analogue paneer</b>, made with vegetable fat instead of milk. That’s legal when labelled, but it isn’t milk paneer. <b>Read the label.</b>"),
 "hi": ("सस्ता पनीर भी वही चीज़ है।", "मिथक", "कुछ कम दाम वाले पैक <b>एनालॉग पनीर</b> होते हैं, जो दूध की जगह वनस्पति वसा से बनते हैं। लेबल पर लिखा हो तो यह कानूनी है, पर यह दूध का पनीर नहीं है। <b>लेबल पढ़ें।</b>"),
 "gu": ("સસ્તું પનીર પણ એ જ વસ્તુ છે.", "ભ્રમ", "કેટલાક ઓછી કિંમતના પેક <b>એનાલોગ પનીર</b> હોય છે, જે દૂધને બદલે વનસ્પતિ ચરબીથી બને છે. લેબલ પર લખ્યું હોય તો તે કાયદેસર છે, પણ તે દૂધનું પનીર નથી. <b>લેબલ વાંચો.</b>")}
M["d11_1300_myth_crumbles"] = {
 "en": ("Paneer that crumbles is always fake.", "MYTH", "Texture depends on the <b>milk, its fat and how the paneer is made and stored</b>. Fresh milk paneer can crumble too. <b>Texture isn’t proof; a test is.</b>"),
 "hi": ("जो पनीर भुरभुरा हो, वह हमेशा नकली होता है।", "मिथक", "बनावट <b>दूध, उसकी वसा और पनीर बनाने व रखने के तरीके</b> पर निर्भर करती है। दूध का ताज़ा पनीर भी भुरभुरा हो सकता है। <b>बनावट सबूत नहीं है; जाँच है।</b>"),
 "gu": ("જે પનીર ભૂકો થઈ જાય, તે હંમેશા નકલી હોય છે.", "ભ્રમ", "બનાવટ <b>દૂધ, તેની ચરબી અને પનીર બનાવવાની તથા સાચવવાની રીત</b> પર આધાર રાખે છે. દૂધનું તાજું પનીર પણ ભૂકો થઈ શકે. <b>બનાવટ પુરાવો નથી; ચકાસણી છે.</b>")}
M["d12_1300_myth_never_caught"] = {
 "en": ("Fake paneer can never be caught at home.", "MYTH", "<b>Starch</b> can be spotted at home with iodine. <b>Vegetable fat</b> can’t: that needs a lab. So a home test helps, but it isn’t the final word."),
 "hi": ("नकली पनीर घर पर कभी पकड़ा नहीं जा सकता।", "मिथक", "<b>स्टार्च</b> घर पर आयोडीन से पकड़ा जा सकता है। <b>वनस्पति वसा</b> नहीं: उसके लिए लैब चाहिए। घरेलू जाँच मदद करती है, पर आख़िरी फ़ैसला नहीं।"),
 "gu": ("નકલી પનીર ઘરે ક્યારેય પકડી શકાતું નથી.", "ભ્રમ", "<b>સ્ટાર્ચ</b> ઘરે આયોડિનથી પકડી શકાય છે. <b>વનસ્પતિ ચરબી</b> નહીં: તેના માટે લેબ જોઈએ. ઘરેલુ ચકાસણી મદદ કરે છે, પણ અંતિમ નિર્ણય નથી.")}

# ---- statement: coming next
S = {"d14_1900_next_week_ghee": {
 "en": ("COMING NEXT WEEK", "Is your ghee", "real ghee?", "Starch in ghee and butter, what the label should say, and 3 ghee myths. <b>Follow so you don’t miss it.</b>"),
 "hi": ("अगले हफ़्ते", "क्या आपका घी", "असली घी है?", "घी और मक्खन में स्टार्च, लेबल पर क्या लिखा होना चाहिए, और घी के 3 मिथक। <b>फ़ॉलो करें ताकि छूटे नहीं।</b>"),
 "gu": ("આવતા અઠવાડિયે", "શું તમારું ઘી", "અસલી ઘી છે?", "ઘી અને માખણમાં સ્ટાર્ચ, લેબલ પર શું લખેલું હોવું જોઈએ, અને ઘીના 3 ભ્રમ. <b>ફોલો કરો જેથી ચૂકી ન જાઓ.</b>")}}

n = 0
for key, (ics, big, langs) in L.items():
    for k, (lb, h, g, items, foot) in langs.items():
        f = SRC[k] if foot == "SRC" else foot
        html = A.lst(lb, h, g, list(zip(ics, items)), None if key in PHOTO else big, f)
        if key in PHOTO:
            html = html.replace('<div class="hero" style="gap:30px">', '<div class="hero" style="gap:30px">' + photo(PHOTO[key], 360, "300px"), 1).replace("</head>", PCSS.replace("</style>", ".hero{flex-direction:row !important;align-items:center !important;gap:24px !important}.hero .lst{flex:1;min-width:0}.h{font-size:58px !important}.li{padding:6px 2px !important;font-size:25px !important}.ph{margin:0 !important}.ph .ai{font-size:14px;right:8px;left:8px;text-align:center}</style>"), 1)
        (OUT / f"w2_{key}_{k}.html").write_text(finish(html, TAG[k], []).replace("</head>", LF, 1)); n += 1
for key, langs in M.items():
    for k, (c, v, ex) in langs.items():
        html = A.myth(c, v, ex).replace("MYTH OR FACT?", MLBL[k])
        assert ex + "</div>" in html
        html = html.replace(ex + "</div>", ex + '</div><div style="margin-top:16px;display:flex;justify-content:center;flex-shrink:0">' + photo(PHOTO[key], 300, "620px") + "</div>", 1).replace("</head>", PCSS, 1)
        (OUT / f"w2_{key}_{k}.html").write_text(finish(html, TAG[k], [])); n += 1
for key, langs in S.items():
    for k, (lb, h, g, txt) in langs.items():
        html = A.statement(lb, h, g, "ghee", txt, 300).replace("</head>", "<style>.gi{mix-blend-mode:multiply}</style></head>", 1)
        (OUT / f"w2_{key}_{k}.html").write_text(finish(html, TAG[k], [])); n += 1
# ---- English-only quiz / poll singles
Q = {
 "d08_1900_quiz3": A.quiz("Which word on a pack means it isn’t milk paneer?", ["Fresh", "Malai", "Analogue", "Soft"]),
 "d09_1900_quiz3_answer": A.quiz("Which word on a pack means it isn’t milk paneer?", ["Fresh", "Malai", "Analogue", "Soft"], win=2,
     hint="“Analogue” or “non-dairy” means it’s made with vegetable fat, not milk."),
 "d11_1900_poll_loose_packed": A.quiz("Do you buy loose or packed paneer?", ["Loose, from a shop", "Packed", "I make it at home", "I don’t buy paneer"],
     hint="Tell us A, B, C or D in the comments.").replace("PURITY QUIZ", "QUICK POLL"),
 "d12_1900_quiz4": A.quiz("Iodine turns your paneer sample blue. What does it show?", ["Water", "Starch", "Urea", "Detergent"]),
 "d13_1900_quiz4_answer": A.quiz("Iodine turns your paneer sample blue. What does it show?", ["Water", "Starch", "Urea", "Detergent"], win=1,
     hint="Blue means starch may be present. A home test is a first check; only a lab confirms."),
}
for key, html in Q.items():
    (OUT / f"w2_{key}.html").write_text(html); n += 1
print("files", n)
