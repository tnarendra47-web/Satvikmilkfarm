"""Week 3 (Dec 21-27, ghee & butter): 16 awareness carousels (EN/HI/GU) + 5 English quiz/poll singles. Icon cards (no photos available)."""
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
LF = "<style>.src{margin-bottom:16px !important}.li{font-size:28px !important}.gi{mix-blend-mode:multiply}</style></head>"
L = {}
L["d15_0800_check7_ghee_starch"] = (["glass", "drop", "eye", "search"], "ghee_jar", {
 "en": ("PURITY CHECK #7", "Starch", "in your ghee?", ["Take ½ tsp of ghee in a clear glass bowl", "Add 2–3 drops of tincture of iodine", "Look at the colour", "<b>Turns blue:</b> starch (like mashed potato) may be present. No blue: no starch found"], "SRC"),
 "hi": ("शुद्धता जाँच #7", "स्टार्च", "आपके घी में?", ["½ चम्मच घी एक साफ़ काँच की कटोरी में लें", "आयोडीन टिंचर की 2–3 बूँदें डालें", "रंग देखें", "<b>नीला हो जाए:</b> स्टार्च (जैसे मसला आलू) हो सकता है। नीला न हो: स्टार्च नहीं मिला"], "SRC"),
 "gu": ("શુદ્ધતા ચકાસણી #7", "સ્ટાર્ચ", "તમારા ઘીમાં?", ["½ ચમચી ઘી એક સ્વચ્છ કાચની વાટકીમાં લો", "આયોડિન ટિંકચરનાં 2–3 ટીપાં ઉમેરો", "રંગ જુઓ", "<b>વાદળી થાય:</b> સ્ટાર્ચ (જેમ કે છૂંદેલા બટાકા) હોઈ શકે. વાદળી ન થાય: સ્ટાર્ચ મળ્યો નથી"], "SRC")})
L["d16_0800_read_ghee_label"] = (["search", "leaf", "shield", "calendar"], "magnifier", {
 "en": ("READ THE GHEE LABEL", "4 things to check", "before you buy.", ["The name says “ghee”, not “vanaspati”, “blend” or “cooking medium”", "Ingredients: milk fat or butter only", "FSSAI logo and licence number", "Date of manufacture and best-before date"], "Words like “flavour” or “mixed” deserve a second look."),
 "hi": ("घी का लेबल पढ़ें", "खरीदने से पहले", "4 बातें देखें।", ["नाम में “घी” लिखा हो, “वनस्पति”, “ब्लेंड” या “कुकिंग मीडियम” नहीं", "सामग्री: सिर्फ़ दूध की वसा या मक्खन", "FSSAI लोगो और लाइसेंस नंबर", "बनने की तारीख़ और बेस्ट-बिफ़ोर तारीख़"], "“फ़्लेवर” या “मिश्रित” जैसे शब्द दिखें तो दोबारा देखें।"),
 "gu": ("ઘીનું લેબલ વાંચો", "ખરીદતા પહેલાં", "4 વાત જુઓ.", ["નામમાં “ઘી” લખેલું હોય, “વનસ્પતિ”, “બ્લેન્ડ” કે “કુકિંગ મીડિયમ” નહીં", "ઘટકો: ફક્ત દૂધની ચરબી કે માખણ", "FSSAI લોગો અને લાઇસન્સ નંબર", "બનાવ્યાની તારીખ અને બેસ્ટ-બિફોર તારીખ"], "“ફ્લેવર” કે “મિશ્રિત” જેવા શબ્દો દેખાય તો ફરી જુઓ.")})
L["d17_0800_vanaspati_lab"] = (["leaf", "eye", "shield", "flask"], "magnifier", {
 "en": ("KNOW IT", "Vanaspati in ghee?", "Leave it to a lab.", ["Vanaspati is hydrogenated vegetable oil", "Mixed into ghee, you can’t reliably see or smell it", "Tests shared online use strong acid: don’t try them in the kitchen", "Only a food testing lab can confirm it"], "Worried about a sample? A food testing lab can check it."),
 "hi": ("जानिए", "घी में वनस्पति?", "यह लैब का काम है।", ["वनस्पति हाइड्रोजनेटेड वनस्पति तेल है", "घी में मिला हो, तो देखकर या सूँघकर पक्का पता नहीं चलता", "ऑनलाइन बताई जाँचों में तेज़ एसिड लगता है: इन्हें रसोई में न करें", "पुष्टि सिर्फ़ फ़ूड टेस्टिंग लैब कर सकती है"], "किसी सैंपल पर शक है? फ़ूड टेस्टिंग लैब उसकी जाँच कर सकती है।"),
 "gu": ("જાણો", "ઘીમાં વનસ્પતિ?", "આ લેબનું કામ છે.", ["વનસ્પતિ હાઇડ્રોજનેટેડ વનસ્પતિ તેલ છે", "ઘીમાં ભેળવ્યું હોય, તો જોઈને કે સૂંઘીને પાકી ખબર પડતી નથી", "ઓનલાઇન બતાવાતી ચકાસણીમાં તેજ એસિડ વપરાય છે: રસોડામાં ન કરો", "પુષ્ટિ ફક્ત ફૂડ ટેસ્ટિંગ લેબ કરી શકે છે"], "કોઈ સેમ્પલ પર શંકા છે? ફૂડ ટેસ્ટિંગ લેબ તેની ચકાસણી કરી શકે છે.")})
L["d17_1300_store_ghee"] = (["home", "drop", "eye", "calendar"], "ghee_pot", {
 "en": ("KEEP IT FRESH", "Store ghee", "the right way.", ["Keep it in a clean, dry jar with a tight lid", "Always use a dry spoon; water spoils ghee", "Keep it away from the stove and direct sunlight", "Smells sour or stale? Don’t use it"], "Buy a size you’ll use up, so it stays fresh."),
 "hi": ("ताज़ा रखें", "घी सही तरीके से", "रखें।", ["साफ़, सूखे और कसकर बंद डिब्बे में रखें", "हमेशा सूखा चम्मच इस्तेमाल करें; पानी से घी ख़राब होता है", "चूल्हे और सीधी धूप से दूर रखें", "खट्टी या बासी गंध आए? इस्तेमाल न करें"], "उतना ही खरीदें जितना इस्तेमाल कर सकें, ताकि घी ताज़ा रहे।"),
 "gu": ("તાજું રાખો", "ઘી સાચી રીતે", "સાચવો.", ["સ્વચ્છ, સૂકા અને ચુસ્ત ઢાંકણવાળા ડબ્બામાં રાખો", "હંમેશા સૂકી ચમચી વાપરો; પાણીથી ઘી બગડે છે", "ચૂલા અને સીધા તડકાથી દૂર રાખો", "ખાટી કે વાસી ગંધ આવે? ન વાપરો"], "એટલું જ ખરીદો જેટલું વાપરી શકો, જેથી ઘી તાજું રહે.")})
L["d17_1900_ghee_vs_butter"] = (["bowl", "drop", "home", "star"], "ghee", {
 "en": ("KNOW THE DIFFERENCE", "Ghee vs butter:", "what’s the difference?", ["<b>Butter</b> is churned from cream or curd", "<b>Ghee</b> is butter heated slowly until the water is gone", "The milk solids are then strained out", "Butter needs the fridge; ghee keeps in a sealed jar"], "Same milk, two very different kitchen staples."),
 "hi": ("फ़र्क जानिए", "घी और मक्खन:", "क्या फ़र्क है?", ["<b>मक्खन</b> मलाई या दही को मथकर बनता है", "<b>घी</b> मक्खन को धीमी आँच पर पानी उड़ने तक गर्म करके बनता है", "फिर दूध के ठोस हिस्से छान लिए जाते हैं", "मक्खन फ़्रिज में रखना होता है; घी बंद डिब्बे में रहता है"], "एक ही दूध, रसोई की दो अलग चीज़ें।"),
 "gu": ("ફરક જાણો", "ઘી અને માખણ:", "શું ફરક છે?", ["<b>માખણ</b> મલાઈ કે દહીં વલોવીને બને છે", "<b>ઘી</b> માખણને ધીમા તાપે પાણી ઊડી જાય ત્યાં સુધી ગરમ કરીને બને છે", "પછી દૂધના ઘન ભાગ ગાળી લેવાય છે", "માખણ ફ્રિજમાં રાખવું પડે; ઘી બંધ ડબ્બામાં રહે છે"], "એક જ દૂધ, રસોડાની બે અલગ વસ્તુ.")})
L["d18_0800_milk_to_ghee"] = (["glass", "bowl", "drop", "home"], "ghee_pot", {
 "en": ("THE TRADITIONAL WAY", "From milk to ghee", "in 4 steps.", ["Boil the milk, cool it and set it into curd", "Churn the curd to separate the butter (makhan)", "Heat the butter slowly until it turns golden and clear", "Strain it into a clean, dry jar"], "It takes a lot of milk to make a little ghee."),
 "hi": ("पारंपरिक तरीका", "दूध से घी", "4 चरणों में।", ["दूध उबालें, ठंडा करें और दही जमाएँ", "दही मथकर मक्खन अलग करें", "मक्खन को धीमी आँच पर सुनहरा और साफ़ होने तक गर्म करें", "साफ़, सूखे डिब्बे में छान लें"], "थोड़ा-सा घी बनाने में बहुत दूध लगता है।"),
 "gu": ("પરંપરાગત રીત", "દૂધથી ઘી", "4 પગલાંમાં.", ["દૂધ ઉકાળો, ઠંડું કરો અને દહીં જમાવો", "દહીં વલોવીને માખણ છૂટું પાડો", "માખણને ધીમા તાપે સોનેરી અને ચોખ્ખું થાય ત્યાં સુધી ગરમ કરો", "સ્વચ્છ, સૂકા ડબ્બામાં ગાળી લો"], "થોડું ઘી બનાવવામાં ઘણું દૂધ લાગે છે.")})
L["d19_1300_check8_butter_starch"] = (["glass", "drop", "eye", "search"], "ghee", {
 "en": ("PURITY CHECK #8", "Starch", "in your butter?", ["Take ½ tsp of butter in a clear glass bowl", "Add 2–3 drops of tincture of iodine", "Look at the colour", "<b>Turns blue:</b> starch may be present. No blue: no starch found"], "SRC"),
 "hi": ("शुद्धता जाँच #8", "स्टार्च", "आपके मक्खन में?", ["½ चम्मच मक्खन एक साफ़ काँच की कटोरी में लें", "आयोडीन टिंचर की 2–3 बूँदें डालें", "रंग देखें", "<b>नीला हो जाए:</b> स्टार्च हो सकता है। नीला न हो: स्टार्च नहीं मिला"], "SRC"),
 "gu": ("શુદ્ધતા ચકાસણી #8", "સ્ટાર્ચ", "તમારા માખણમાં?", ["½ ચમચી માખણ એક સ્વચ્છ કાચની વાટકીમાં લો", "આયોડિન ટિંકચરનાં 2–3 ટીપાં ઉમેરો", "રંગ જુઓ", "<b>વાદળી થાય:</b> સ્ટાર્ચ હોઈ શકે. વાદળી ન થાય: સ્ટાર્ચ મળ્યો નથી"], "SRC")})
L["d20_0800_cheat_sheet_ghee"] = (["search", "shield", "leaf", "eye", "flask"], None, {
 "en": ("SAVE THIS POST", "Ghee and butter:", "checks on one card.", ["<b>Starch:</b> ½ tsp + iodine; blue = starch", "<b>Label:</b> “ghee”, not “vanaspati” or “blend”", "<b>Ingredients:</b> milk fat or butter only", "<b>Liquid or grainy:</b> depends on temperature, not proof", "<b>Vanaspati:</b> only a lab can confirm"], "SRC"),
 "hi": ("यह पोस्ट सेव करें", "घी और मक्खन:", "सारी जाँचें एक कार्ड पर।", ["<b>स्टार्च:</b> ½ चम्मच + आयोडीन; नीला = स्टार्च", "<b>लेबल:</b> “घी”, “वनस्पति” या “ब्लेंड” नहीं", "<b>सामग्री:</b> सिर्फ़ दूध की वसा या मक्खन", "<b>पिघला या दानेदार:</b> तापमान पर निर्भर, सबूत नहीं", "<b>वनस्पति:</b> पुष्टि सिर्फ़ लैब करती है"], "SRC"),
 "gu": ("આ પોસ્ટ સેવ કરો", "ઘી અને માખણ:", "બધી ચકાસણી એક કાર્ડ પર.", ["<b>સ્ટાર્ચ:</b> ½ ચમચી + આયોડિન; વાદળી = સ્ટાર્ચ", "<b>લેબલ:</b> “ઘી”, “વનસ્પતિ” કે “બ્લેન્ડ” નહીં", "<b>ઘટકો:</b> ફક્ત દૂધની ચરબી કે માખણ", "<b>પીગળેલું કે દાણાદાર:</b> તાપમાન પર આધાર, પુરાવો નહીં", "<b>વનસ્પતિ:</b> પુષ્ટિ ફક્ત લેબ કરે છે"], "SRC")})
L["d21_0800_week3_recap"] = (["search", "shield", "bowl", "eye"], "magnifier", {
 "en": ("WEEK 3 RECAP", "What you learned", "this week.", ["Starch test for ghee and butter", "How to read a ghee label", "Ghee vs butter, and milk to ghee", "Why smell, grains and colour aren’t proof"], "SRC"),
 "hi": ("तीसरे हफ़्ते का सार", "आपने क्या सीखा", "इस हफ़्ते।", ["घी और मक्खन की स्टार्च जाँच", "घी का लेबल कैसे पढ़ें", "घी और मक्खन का फ़र्क, दूध से घी", "गंध, दाने और रंग सबूत क्यों नहीं"], "SRC"),
 "gu": ("ત્રીજા અઠવાડિયાનો સાર", "તમે શું શીખ્યા", "આ અઠવાડિયે.", ["ઘી અને માખણની સ્ટાર્ચ ચકાસણી", "ઘીનું લેબલ કેવી રીતે વાંચવું", "ઘી અને માખણનો ફરક, દૂધથી ઘી", "ગંધ, દાણા અને રંગ પુરાવો કેમ નથી"], "SRC")})
L["d21_1300_winter_ghee"] = (["bowl", "drop", "star", "home"], "ghee_diya", {
 "en": ("WINTER KITCHEN", "4 ways to use ghee", "this winter.", ["A spoon of ghee on hot rotis or bajra rotla", "Tadka for dal and khichdi", "Roasting flour and dry fruits for winter sweets like adadiya pak", "Slow-cooking gajar halwa"], "What’s your favourite winter dish with ghee?"),
 "hi": ("सर्दियों की रसोई", "घी के 4 इस्तेमाल", "इन सर्दियों में।", ["गरम रोटी या बाजरे की रोटी पर एक चम्मच घी", "दाल और खिचड़ी का तड़का", "सर्दियों की मिठाइयों के लिए आटा और सूखे मेवे भूनना", "धीमी आँच पर गाजर का हलवा"], "घी वाली आपकी पसंदीदा सर्दियों की डिश कौन-सी है?"),
 "gu": ("શિયાળાનું રસોડું", "ઘીના 4 ઉપયોગ", "આ શિયાળામાં.", ["ગરમ રોટલી કે બાજરીના રોટલા પર એક ચમચી ઘી", "દાળ અને ખીચડીનો વઘાર", "અડદિયા પાક જેવી શિયાળુ મીઠાઈ માટે લોટ અને સૂકો મેવો શેકવો", "ધીમા તાપે ગાજરનો હલવો"], "ઘીવાળી તમારી મનપસંદ શિયાળુ વાનગી કઈ છે?")})
M = {}
M["d15_1300_myth_smell"] = ("ghee_jar", {
 "en": ("A strong smell means pure ghee.", "MYTH", "Aroma depends on <b>how the ghee is made and heated</b>, and flavour can be added. <b>Smell isn’t proof; a test is.</b>"),
 "hi": ("तेज़ खुशबू का मतलब शुद्ध घी।", "मिथक", "खुशबू <b>घी बनाने और गर्म करने के तरीके</b> पर निर्भर करती है, और फ़्लेवर मिलाया भी जा सकता है। <b>गंध सबूत नहीं है; जाँच है।</b>"),
 "gu": ("તેજ સુગંધ એટલે શુદ્ધ ઘી.", "ભ્રમ", "સુગંધ <b>ઘી બનાવવાની અને ગરમ કરવાની રીત</b> પર આધાર રાખે છે, અને ફ્લેવર ઉમેરી પણ શકાય. <b>ગંધ પુરાવો નથી; ચકાસણી છે.</b>")})
M["d16_1300_myth_granules"] = ("ghee_pot", {
 "en": ("Granules (daana) always mean pure ghee.", "MYTH", "Grains form as ghee <b>cools slowly</b>, and depend on temperature. Mixtures can form grains too. <b>Grains aren’t proof.</b>"),
 "hi": ("दानेदार घी हमेशा शुद्ध होता है।", "मिथक", "दाने तब बनते हैं जब घी <b>धीरे-धीरे ठंडा</b> होता है, और यह तापमान पर निर्भर है। मिलावटी घी में भी दाने बन सकते हैं। <b>दाने सबूत नहीं हैं।</b>"),
 "gu": ("દાણાદાર ઘી હંમેશા શુદ્ધ હોય છે.", "ભ્રમ", "દાણા ત્યારે બને છે જ્યારે ઘી <b>ધીમે ધીમે ઠંડું</b> થાય, અને તે તાપમાન પર આધાર રાખે છે. ભેળસેળવાળા ઘીમાં પણ દાણા બની શકે. <b>દાણા પુરાવો નથી.</b>")})
M["d18_1300_myth_liquid"] = ("ghee", {
 "en": ("Ghee that stays liquid is fake.", "MYTH", "Ghee <b>melts in warmth and sets when it’s cool</b>. Liquid on a warm day is normal. <b>It’s temperature, not purity.</b>"),
 "hi": ("जो घी पिघला रहे, वह नकली है।", "मिथक", "घी <b>गर्मी में पिघलता है और ठंड में जमता है</b>। गर्म दिन में पिघला रहना सामान्य है। <b>यह तापमान है, शुद्धता नहीं।</b>"),
 "gu": ("જે ઘી પીગળેલું રહે, તે નકલી છે.", "ભ્રમ", "ઘી <b>ગરમીમાં પીગળે છે અને ઠંડીમાં જામે છે</b>. ગરમ દિવસે પીગળેલું રહેવું સામાન્ય છે. <b>આ તાપમાન છે, શુદ્ધતા નહીં.</b>")})
M["d20_1300_myth_unlabelled"] = ("ghee_jar", {
 "en": ("Ghee in a plain, unlabelled jar is always homemade and pure.", "MYTH", "A plain jar tells you <b>nothing about what’s inside</b>. Buy from someone you trust, ask how it was made, and <b>try the starch test at home.</b>"),
 "hi": ("बिना लेबल वाले डिब्बे का घी हमेशा घर का और शुद्ध होता है।", "मिथक", "सादा डिब्बा <b>अंदर की चीज़ के बारे में कुछ नहीं बताता</b>। भरोसेमंद जगह से खरीदें, पूछें कि कैसे बना, और <b>घर पर स्टार्च जाँच करें।</b>"),
 "gu": ("લેબલ વગરના ડબ્બાનું ઘી હંમેશા ઘરનું અને શુદ્ધ હોય છે.", "ભ્રમ", "સાદો ડબ્બો <b>અંદરની વસ્તુ વિશે કંઈ કહેતો નથી</b>. ભરોસાપાત્ર જગ્યાએથી ખરીદો, પૂછો કે કેવી રીતે બન્યું, અને <b>ઘરે સ્ટાર્ચ ચકાસણી કરો.</b>")})
S = {}
S["d19_0800_christmas"] = ("cow", {
 "en": ("MERRY CHRISTMAS", "Warm wishes", "from our farm family.", "Thank you for learning with us this month. Wishing you and your family a joyful Christmas. <b>Team Satvik</b>"),
 "hi": ("मेरी क्रिसमस", "हार्दिक शुभकामनाएँ", "फ़ार्म परिवार की ओर से।", "इस महीने हमारे साथ सीखने के लिए धन्यवाद। आपको और आपके परिवार को क्रिसमस की ढेरों खुशियाँ। <b>टीम सात्विक</b>"),
 "gu": ("મેરી ક્રિસમસ", "હાર્દિક શુભેચ્છા", "અમારા ફાર્મ પરિવાર તરફથી.", "આ મહિને અમારી સાથે શીખવા બદલ આભાર. તમને અને તમારા પરિવારને ક્રિસમસની ખૂબ ખુશીઓ. <b>ટીમ સાત્વિક</b>")})
S["d21_1900_next_week_curd"] = ("magnifier", {
 "en": ("COMING NEXT WEEK", "Curd, lassi", "and sweets.", "Home checks for curd, setting thick curd at home, and myths about sweets. <b>Follow so you don’t miss it.</b>"),
 "hi": ("अगले हफ़्ते", "दही, लस्सी", "और मिठाइयाँ।", "दही की घरेलू जाँच, घर पर गाढ़ा दही जमाना, और मिठाइयों के मिथक। <b>फ़ॉलो करें ताकि छूटे नहीं।</b>"),
 "gu": ("આવતા અઠવાડિયે", "દહીં, લસ્સી", "અને મીઠાઈ.", "દહીંની ઘરેલુ ચકાસણી, ઘરે ઘટ્ટ દહીં જમાવવું, અને મીઠાઈના ભ્રમ. <b>ફોલો કરો જેથી ચૂકી ન જાઓ.</b>")})
n = 0
for key, (ics, big, langs) in L.items():
    for k, (lb, h, g, items, foot) in langs.items():
        f = SRC[k] if foot == "SRC" else foot
        html = A.lst(lb, h, g, list(zip(ics, items)), big, f)
        (OUT / f"w3_{key}_{k}.html").write_text(finish(html, TAG[k], []).replace("</head>", LF, 1)); n += 1
for key, (ic, langs) in M.items():
    for k, (c, v, ex) in langs.items():
        html = A.myth(c, v, ex).replace("MYTH OR FACT?", MLBL[k])
        assert ex + "</div>" in html
        html = html.replace(ex + "</div>", ex + f'</div><div style="margin-top:14px;display:flex;justify-content:center;flex-shrink:0">{A.gi(ic, 230)}</div>', 1)
        html = html.replace("</head>", "<style>.gi{mix-blend-mode:multiply}</style></head>", 1)
        (OUT / f"w3_{key}_{k}.html").write_text(finish(html, TAG[k], [])); n += 1
for key, (ic, langs) in S.items():
    for k, (lb, h, g, txt) in langs.items():
        html = A.statement(lb, h, g, ic, txt, 300).replace("</head>", "<style>.gi{mix-blend-mode:multiply}</style></head>", 1)
        (OUT / f"w3_{key}_{k}.html").write_text(finish(html, TAG[k], [])); n += 1
Q5 = "Iodine turns your ghee sample blue. What can it point to?"
Q5o = ["Water", "Starch, like mashed potato", "Salt", "Sugar"]
Q6 = "Ghee stays liquid on a warm day. What does it mean?"
Q6o = ["It’s fake", "Normal: it depends on temperature", "It has water in it", "It has gone bad"]
Q = {
 "d15_1900_quiz5": A.quiz(Q5, Q5o),
 "d16_1900_quiz5_answer": A.quiz(Q5, Q5o, win=1, hint="Blue means starch may be present. A home test is a first check; only a lab confirms."),
 "d18_1900_quiz6": A.quiz(Q6, Q6o),
 "d19_1900_quiz6_answer": A.quiz(Q6, Q6o, win=1, hint="Ghee melts in warmth and sets in the cold. Liquid or solid isn’t proof of purity."),
 "d20_1900_poll_ghee": A.quiz("Where do you usually get your ghee?", ["Made at home", "Packed, from a shop", "Loose, from a dairy", "Straight from a farm"],
     hint="Tell us A, B, C or D in the comments.").replace("PURITY QUIZ", "QUICK POLL"),
}
for key, html in Q.items():
    (OUT / f"w3_{key}.html").write_text(html); n += 1
print("files", n)
