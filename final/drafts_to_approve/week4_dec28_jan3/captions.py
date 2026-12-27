import json
LOC = "#Vapi #Valsad #Pardi #Navsari #Daman #SouthGujarat #Gujarat"
def tags(*t): return " ".join(["#SatvikMilkFarm", *t]) + " " + LOC
SW = "Swipe for Hindi and Gujarati 👉"
LAB = "A home test is a first check; only a lab confirms. (Source: FSSAI DART)"
P = []
def add(day, date, slot, key, kind, cap): P.append(dict(day=day, date=date, slot=slot, key=key, kind=kind, caption=cap.strip()))
add(22,"Mon 28 Dec","08:00","d22_0800_check9_curd_starch","carousel",f"""
Is there starch in your curd? 🥣
Mix 1 tsp of curd with a little water and boil it. Let it cool fully, then add 2–3 drops of tincture of iodine. Blue means starch may be present.
{LAB}

शुद्धता जाँच #9: दही में स्टार्च? आयोडीन से नीला हो तो सावधान।
શુદ્ધતા ચકાસણી #9: દહીંમાં સ્ટાર્ચ? આયોડિનથી વાદળી થાય તો ધ્યાન રાખો.

{SW}
Will you try it this week? Reply YES or NO 👇
{tags("#30DaysOfPurity","#Curd","#Dahi","#PurityCheck")}""")
add(22,"Mon 28 Dec","13:00","d22_1300_myth_thick_curd","carousel",f"""
Myth or fact: “Thick curd always means full-cream milk.” ❌ MYTH
Thickness depends on how long it sets, the warmth and the culture, and thickeners can be added. Thick isn’t proof; a test is.

मिथक: गाढ़ा दही मतलब हमेशा फ़ुल-क्रीम दूध। गाढ़ापन सबूत नहीं है।
ભ્રમ: ઘટ્ટ દહીં એટલે હંમેશા ફુલ-ક્રીમ દૂધ. ઘટ્ટપણું પુરાવો નથી.

{SW}
Did you believe this one? Reply 👍 or 👎
{tags("#30DaysOfPurity","#MythOrFact","#Curd")}""")
add(22,"Mon 28 Dec","19:00","d22_1900_quiz7","single",f"""
Purity Quiz 🧠 Your curd is very thick. What does that prove?
A) It’s made from full-cream milk  B) It’s 100% pure  C) Nothing on its own: a test does  D) It has no water
Comment your answer 👇 We reveal it tomorrow at 7 PM.
Tag someone who sets curd at home.
{tags("#30DaysOfPurity","#PurityQuiz","#Dahi")}""")
add(23,"Tue 29 Dec","08:00","d23_0800_check10_silver_vark","carousel",f"""
Is the silver vark on your sweets real silver? ✨
Take a small piece of vark and hold it with tongs over a flame, away from children. Real silver burns away and leaves a small shiny white ball. Aluminium leaves dark grey or black ash.
{LAB}

शुद्धता जाँच #10: मिठाई का चाँदी वर्क असली है? असली चाँदी सफ़ेद चमकदार गोली छोड़ती है।
શુદ્ધતા ચકાસણી #10: મીઠાઈનો ચાંદીનો વરખ અસલી છે? અસલી ચાંદી સફેદ ચમકતી ગોળી છોડે છે.

{SW}
Save this for your New Year sweets 📌 Have you ever checked vark? YES or NO 👇
{tags("#30DaysOfPurity","#Mithai","#SilverVark","#PurityCheck")}""")
add(23,"Tue 29 Dec","13:00","d23_1300_sweet_shop_fssai","carousel",f"""
Does your sweet shop show its FSSAI board? 🏪
Before you buy: look for the FSSAI licence or registration on display, a clean shop and counters, sweets kept covered, and ask when they were made.

मिठाई की दुकान पर FSSAI बोर्ड है? खरीदने से पहले 4 बातें देखें।
મીઠાઈની દુકાન FSSAI બોર્ડ બતાવે છે? ખરીદતા પહેલાં 4 વાત જુઓ.

{SW}
Save this for your New Year sweet shopping 📌 Which sweet are you buying? 👇
{tags("#30DaysOfPurity","#Mithai","#FSSAI","#NewYear2027")}""")
add(23,"Tue 29 Dec","19:00","d23_1900_quiz7_answer","single",f"""
Quiz answer: C, Nothing on its own ✅
Thickness depends on setting time, warmth and the culture, and thickeners can be added. Only a test tells you what’s in it. Did you get it right? 👇
{tags("#30DaysOfPurity","#PurityQuiz","#Curd")}""")
add(24,"Wed 30 Dec","08:00","d24_0800_chaas_lassi","carousel",f"""
Chaas or lassi: what really goes in the glass? 🥛
Chaas is curd churned with plenty of water, with salt, roasted jeera, ginger or coriander. Lassi is curd churned with less water, sweet or salted. Both start with good curd, nothing more is needed.

छाछ या लस्सी: दोनों अच्छे दही से बनती हैं, और कुछ ज़रूरी नहीं।
છાશ કે લસ્સી: બંને સારા દહીંથી બને છે, બીજું કંઈ જરૂરી નથી.

{SW}
Team chaas or team lassi? Reply 🥛 or 🍹
{tags("#Chaas","#Lassi","#GujaratiFood","#30DaysOfPurity")}""")
add(24,"Wed 30 Dec","13:00","d24_1300_myth_creamy_lassi","carousel",f"""
Myth or fact: “Creamy lassi needs a thickener.” ❌ MYTH
Good curd, churned well with little water, gives a thick, creamy lassi on its own. Nothing extra is needed.

मिथक: मलाईदार लस्सी के लिए थिकनर ज़रूरी है। अच्छा दही काफ़ी है।
ભ્રમ: મલાઈદાર લસ્સી માટે થિકનર જરૂરી છે. સારું દહીં પૂરતું છે.

{SW}
Sweet lassi or salted? Tell us 👇
{tags("#30DaysOfPurity","#MythOrFact","#Lassi")}""")
add(24,"Wed 30 Dec","19:00","d24_1900_reel_herd","reel",f"""
Breakfast time at our farm 🌾 Can you spot the buffalo?
Real clips from our farm in Kumbhariya, Pardi, where our Gir and HF cows and our buffaloes live.
Comment 1, 2, 3 or 4 👇
🛒 satvikmilkfarm.com · 📲 WhatsApp 82007 18103
{tags("#FarmLife","#Cows","#Buffalo","#DairyFarm")}""")
add(25,"Thu 31 Dec","08:00","d25_0800_nye_checklist","carousel",f"""
Shopping for tonight’s party? Check these 4 things 🎉
Paneer and sweets from a licensed shop, made today. Milk and curd in a sealed pack, within the use-by date. Ghee labelled “ghee” with an FSSAI number. And keep dairy cold until you serve it.

पार्टी की खरीदारी? ये 4 बातें देखें।
પાર્ટીની ખરીદી? આ 4 વાત જુઓ.

{SW}
Save this for your party shopping 📌 What’s on your menu tonight? 👇
{tags("#NewYearsEve","#PartyFood","#30DaysOfPurity")}""")
add(25,"Thu 31 Dec","13:00","d25_1300_myth_bright_sweets","carousel",f"""
Myth or fact: “Brighter colour means better sweets.” ❌ MYTH
Colour can be added, and bright doesn’t mean fresh. Buy from a licensed shop, ask when it was made, and check the silver vark.

मिथक: ज़्यादा चटक रंग मतलब बेहतर मिठाई। रंग मिलाया जा सकता है।
ભ્રમ: વધુ ચટક રંગ એટલે વધુ સારી મીઠાઈ. રંગ ઉમેરી શકાય છે.

{SW}
Did you believe this one? Reply 👍 or 👎
{tags("#30DaysOfPurity","#MythOrFact","#Mithai")}""")
add(25,"Thu 31 Dec","19:00","d25_1900_reel_newyear","reel",f"""
Our herd has a message for you 🐄🎉
Thank you for being with us in 2026. See you in 2027! Happy New Year from our herd and our team in Kumbhariya, Pardi.
Send a 🐄 if you’re saying hi back 👇
🛒 satvikmilkfarm.com · 📲 WhatsApp 82007 18103
{tags("#HappyNewYear","#NewYear2027","#FarmLife","#Cows")}""")
add(26,"Fri 1 Jan","08:00","d26_0800_new_year","carousel",f"""
Happy New Year 2027! 🎆 One resolution: know what you eat.
Read the label, try a home test, and ask where your food comes from. Happy New Year from Team Satvik.

नया साल मुबारक! एक संकल्प: जानें आप क्या खाते हैं।
નવું વર્ષ મુબારક! એક સંકલ્પ: જાણો તમે શું ખાઓ છો.

{SW}
What’s your food resolution this year? 👇
{tags("#HappyNewYear","#NewYear2027","#30DaysOfPurity")}""")
add(26,"Fri 1 Jan","13:00","d26_1300_ten_tests","carousel",f"""
10 home tests we learned in 30 days 📋
Milk: water (drop test), detergent (shake test), starch (iodine) and urea (red litmus). Paneer and khoa: starch. Ghee and butter: starch. Curd: starch. Sweets: the silver vark flame test.
{LAB}

30 दिनों की 10 घरेलू जाँचें, एक पोस्ट में।
30 દિવસની 10 ઘરેલુ ચકાસણી, એક પોસ્ટમાં.

{SW}
Save this and share it with your family group 📌 How many have you tried? 👇
{tags("#30DaysOfPurity","#MilkTest","#PureMilk","#FoodSafety")}""")
add(26,"Fri 1 Jan","19:00","d26_1900_poll_first_test","single",f"""
Quick poll 🗳️ Which home test will you try first this year?
A) Water in milk (drop test)  B) Starch (iodine)  C) Detergent (shake test)  D) Silver vark (flame test)
Tell us A, B, C or D in the comments 👇
{tags("#30DaysOfPurity","#PurityQuiz","#NewYear2027")}""")
add(27,"Sat 2 Jan","08:00","d27_0800_store_dairy","carousel",f"""
Milk, paneer, ghee: are you storing them right? 🧊
Milk: boil, cool, cover and keep in the fridge. Paneer: in a covered box in the fridge, use it soon. Ghee: a clean, dry jar, a dry spoon, away from the stove. Smells sour or looks off? Don’t use it.

दूध, पनीर, घी: सही तरीके से कैसे रखें।
દૂધ, પનીર, ઘી: સાચી રીતે કેવી રીતે સાચવવું.

{SW}
Save this for your kitchen 📌 Which tip was new for you? 👇
{tags("#KitchenTips","#Paneer","#Ghee","#30DaysOfPurity")}""")
add(27,"Sat 2 Jan","13:00","d27_1300_myth_fridge_week","carousel",f"""
Myth or fact: “Milk in the fridge stays good for a week.” ❌ MYTH
The fridge slows spoiling, it doesn’t stop it. Follow the use-by date on the pack, keep boiled milk covered, and smell it before use.

मिथक: फ़्रिज में रखा दूध एक हफ़्ते तक ठीक रहता है। एक्सपायरी तारीख़ मानें।
ભ્રમ: ફ્રિજમાં રાખેલું દૂધ એક અઠવાડિયું સારું રહે છે. એક્સપાયરી તારીખ માનો.

{SW}
Did you believe this one? Reply 👍 or 👎
{tags("#30DaysOfPurity","#MythOrFact","#PureMilk")}""")
add(27,"Sat 2 Jan","19:00","d27_1900_quiz8","single",f"""
Purity Quiz 🧠 You burn a piece of real silver vark. What’s left?
A) Dark grey or black ash  B) A small shiny white ball  C) A sticky brown spot  D) Nothing at all
Comment your answer 👇 We reveal it tomorrow at 7 PM.
Tag someone who loves kaju katli.
{tags("#30DaysOfPurity","#PurityQuiz","#Mithai")}""")
add(28,"Sun 3 Jan","08:00","d28_0800_how_to_report","carousel",f"""
Found something wrong with your food? Here’s how to report it 📞
Keep the pack, the bill and a photo of the label. Note the shop, the date and what you saw. Call the FSSAI helpline 1800-11-2100, or file it in FSSAI’s Food Safety Connect app.

कुछ गड़बड़ मिली? FSSAI हेल्पलाइन 1800-11-2100 पर शिकायत करें।
કંઈક ખોટું મળ્યું? FSSAI હેલ્પલાઇન 1800-11-2100 પર ફરિયાદ કરો.

{SW}
Save this, you may need it one day 📌 Have you ever reported a food problem? YES or NO 👇
{tags("#30DaysOfPurity","#FSSAI","#FoodSafety")}""")
add(28,"Sun 3 Jan","13:00","d28_1300_reel_calves","reel",f"""
Meet our calves 🐮 Which one is the cutest?
Real clips from our farm in Kumbhariya, Pardi.
Comment 1, 2, 3 or 4 👇 Tag someone who needs a calf video today.
🛒 satvikmilkfarm.com · 📲 WhatsApp 82007 18103
{tags("#FarmLife","#Calves","#CuteAnimals","#DairyFarm")}""")
add(28,"Sun 3 Jan","19:00","d28_1900_quiz8_answer","single",f"""
Quiz answer: B, A small shiny white ball ✅
Real silver burns away and leaves a shiny white ball; aluminium leaves dark ash. {LAB} Did you get it right? 👇
{tags("#30DaysOfPurity","#PurityQuiz","#SilverVark")}""")
json.dump(P, open("posts.json","w"), ensure_ascii=False, indent=1)
for p in P:
    open(f"cap_{p['key']}.txt","w").write(p["caption"]+"\n")
    n=len(p["caption"].split("#SatvikMilkFarm")[1].split())+1
    assert 8<=n<=15 and "#Vapi" in p["caption"] and "#Valsad" in p["caption"], (p["key"],n)
    assert len(p["caption"])<2200
assert len(P) == 21
print(len(P))
