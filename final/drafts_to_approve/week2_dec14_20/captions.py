import json
LOC = "#Vapi #Valsad #Pardi #Navsari #Daman #SouthGujarat #Gujarat"
def tags(*t): return " ".join(["#SatvikMilkFarm", *t]) + " " + LOC
SW = "Swipe for Hindi and Gujarati 👉"
LAB = "A home test is a first check; only a lab confirms. (Source: FSSAI DART)"
P = []
def add(day, date, slot, key, kind, cap): P.append(dict(day=day, date=date, slot=slot, key=key, kind=kind, caption=cap.strip()))
add(8,"Mon 14 Dec","08:00","d08_0800_check5_paneer_starch","carousel",f"""
Purity Check #5: is there starch in your paneer? 🧀
Crumble a little paneer into 5 ml of water, boil, let it cool and add 2–3 drops of tincture of iodine. Blue means starch may be present.
{LAB}

शुद्धता जाँच #5: पनीर में स्टार्च? आयोडीन से नीला रंग हो तो सावधान।
શુદ્ધતા ચકાસણી #5: પનીરમાં સ્ટાર્ચ? આયોડિનથી વાદળી રંગ થાય તો ધ્યાન રાખો.

{SW}
Fresh paneer from our own farm milk in Vapi and Valsad.
{tags("#30DaysOfPurity","#Paneer","#PaneerTest","#PureMilk")}""")
add(8,"Mon 14 Dec","13:00","d08_1300_know_analogue","carousel",f"""
What is “analogue” paneer? 🤔
It’s made with vegetable fat or oil instead of milk fat. It’s legal to sell when the label says so, but it isn’t milk paneer.
Eating out? It’s okay to ask: “Is this milk paneer?”

“एनालॉग” पनीर: दूध की जगह वनस्पति वसा से बनता है। लेबल पढ़ें।
“એનાલોગ” પનીર: દૂધને બદલે વનસ્પતિ ચરબીથી બને છે. લેબલ વાંચો.

{SW}
Milk paneer, made fresh in Vapi and Valsad.
{tags("#30DaysOfPurity","#Paneer","#AnaloguePaneer")}""")
add(8,"Mon 14 Dec","19:00","d08_1900_quiz3","single",f"""
Purity Quiz 🧠 Which word on a pack means it isn’t milk paneer?
A) Fresh  B) Malai  C) Analogue  D) Soft
Comment your answer 👇 We reveal it tomorrow at 7 PM.
Tag someone who buys the paneer at home.
{tags("#30DaysOfPurity","#PurityQuiz","#Paneer")}""")
add(9,"Tue 15 Dec","08:00","d09_0800_read_paneer_label","carousel",f"""
Read the paneer label before you buy 🔍
4 things to check: the words “analogue” or “non-dairy”, the ingredients (milk, or vegetable fat?), the FSSAI logo and licence number, and the dates.
No label, no licence number? Ask why.

पनीर का लेबल पढ़ें: “एनालॉग”, सामग्री, FSSAI नंबर और तारीख़ देखें।
પનીરનું લેબલ વાંચો: “એનાલોગ”, ઘટકો, FSSAI નંબર અને તારીખ જુઓ.

{SW}
Fresh paneer and milk delivered in Vapi and Valsad.
{tags("#30DaysOfPurity","#Paneer","#ReadTheLabel")}""")
add(9,"Tue 15 Dec","13:00","d09_1300_myth_cheap_paneer","carousel",f"""
Myth or fact: “Cheaper paneer is the same thing.” ❌ MYTH
Some low-priced packs are analogue paneer, made with vegetable fat instead of milk. That’s legal when labelled, but it isn’t milk paneer. Read the label.

मिथक: सस्ता पनीर भी वही है। कुछ पैक एनालॉग पनीर होते हैं।
ભ્રમ: સસ્તું પનીર પણ એ જ છે. કેટલાક પેક એનાલોગ પનીર હોય છે.

{SW}
Milk paneer, made fresh in Vapi and Valsad.
{tags("#30DaysOfPurity","#MythOrFact","#Paneer")}""")
add(9,"Tue 15 Dec","19:00","d09_1900_quiz3_answer","single",f"""
Quiz answer: C, Analogue ✅
“Analogue” or “non-dairy” on a pack means it’s made with vegetable fat, not milk. Did you get it right? 👇
{tags("#30DaysOfPurity","#PurityQuiz","#Paneer")}""")
add(10,"Wed 16 Dec","08:00","d10_0800_check6_khoa_starch","carousel",f"""
Purity Check #6: is there starch in your khoa / mawa? 🍬
Mix a little khoa into 5 ml of water, boil, let it cool and add 2–3 drops of tincture of iodine. Blue means starch may be present.
{LAB}

शुद्धता जाँच #6: खोये में स्टार्च? आयोडीन से नीला हो तो सावधान।
શુદ્ધતા ચકાસણી #6: માવામાં સ્ટાર્ચ? આયોડિનથી વાદળી થાય તો ધ્યાન રાખો.

{SW}
Pure milk for your sweets, delivered in Vapi and Valsad.
{tags("#30DaysOfPurity","#Khoa","#Mawa","#MilkTest")}""")
add(10,"Wed 16 Dec","13:00","d10_1300_store_paneer","carousel",f"""
Store paneer the right way 🧊
Keep it in the fridge in a closed box, or covered in water (change it daily). Use fresh paneer within 2–3 days. Sour smell or slimy surface? Don’t use it.

पनीर फ़्रिज में बंद डिब्बे में रखें, 2–3 दिन में इस्तेमाल करें।
પનીર ફ્રિજમાં બંધ ડબ્બામાં રાખો, 2–3 દિવસમાં વાપરો.

{SW}
Fresh paneer in Vapi and Valsad.
{tags("#30DaysOfPurity","#Paneer","#KitchenTips")}""")
add(10,"Wed 16 Dec","19:00","d10_1900_our_paneer","carousel",f"""
How we make our paneer 🐄
Milk from our own Gir and HF cows, heated and curdled the traditional way, pressed into fresh blocks and delivered fresh in Vapi and Valsad.
Questions? WhatsApp us on 82007 18103.

हमारा पनीर: अपनी गिर और HF गायों के दूध से, पारंपरिक तरीके से।
અમારું પનીર: પોતાની ગીર અને HF ગાયોના દૂધમાંથી, પરંપરાગત રીતે.

{SW}
Order fresh paneer: WhatsApp 82007 18103 or satvikmilkfarm.com
{tags("#Paneer","#FarmFresh","#GirCow")}""")
add(11,"Thu 17 Dec","08:00","d11_0800_loose_paneer","carousel",f"""
Buying loose paneer? 4 checks first 👀
Kept cool and covered? Ask when it was made. Smells fresh and milky, not sour or oily? Ask for a bill. Then try the starch test at home.

खुला पनीर? ठंडा-ढका हो, ताज़ी गंध हो, बिल माँगें।
છૂટું પનીર? ઠંડું-ઢાંકેલું હોય, તાજી ગંધ હોય, બિલ માગો.

{SW}
Fresh paneer and milk in Vapi and Valsad.
{tags("#30DaysOfPurity","#Paneer","#BuySmart")}""")
add(11,"Thu 17 Dec","13:00","d11_1300_myth_crumbles","carousel",f"""
Myth or fact: “Paneer that crumbles is always fake.” ❌ MYTH
Texture depends on the milk, its fat and how the paneer is made and stored. Fresh milk paneer can crumble too. Texture isn’t proof; a test is.

मिथक: भुरभुरा पनीर हमेशा नकली होता है। बनावट सबूत नहीं है।
ભ્રમ: ભૂકો થતું પનીર હંમેશા નકલી હોય. બનાવટ પુરાવો નથી.

{SW}
Milk paneer, made fresh in Vapi and Valsad.
{tags("#30DaysOfPurity","#MythOrFact","#Paneer")}""")
add(11,"Thu 17 Dec","19:00","d11_1900_poll_loose_packed","single",f"""
Quick poll 🗳️ Do you buy loose or packed paneer?
A) Loose, from a shop  B) Packed  C) I make it at home  D) I don’t buy paneer
Tell us A, B, C or D in the comments 👇
{tags("#30DaysOfPurity","#Paneer")}""")
add(12,"Fri 18 Dec","08:00","d12_0800_cheat_sheet_paneer","carousel",f"""
Save this 📌 Paneer and khoa checks on one card
Starch: boil, cool, add iodine (blue = starch). Label: look for “analogue” or “non-dairy”. Ingredients: milk or vegetable fat? Loose: ask when it was made and keep the bill. Vegetable fat: only a lab can confirm.
{LAB}

पनीर और खोये की सारी जाँचें एक कार्ड पर। सेव करें।
પનીર અને માવાની બધી ચકાસણી એક કાર્ડ પર. સેવ કરો.

{SW}
Fresh paneer and milk in Vapi and Valsad.
{tags("#30DaysOfPurity","#Paneer","#Khoa","#SaveThis")}""")
add(12,"Fri 18 Dec","13:00","d12_1300_myth_never_caught","carousel",f"""
Myth or fact: “Fake paneer can never be caught at home.” ❌ MYTH
Starch can be spotted at home with iodine. Vegetable fat can’t: that needs a lab. A home test helps, but it isn’t the final word.

मिथक: नकली पनीर घर पर पकड़ा नहीं जा सकता। स्टार्च पकड़ा जा सकता है।
ભ્રમ: નકલી પનીર ઘરે પકડી ન શકાય. સ્ટાર્ચ પકડી શકાય છે.

{SW}
Milk paneer, made fresh in Vapi and Valsad.
{tags("#30DaysOfPurity","#MythOrFact","#Paneer")}""")
add(12,"Fri 18 Dec","19:00","d12_1900_quiz4","single",f"""
Purity Quiz 🧠 Iodine turns your paneer sample blue. What does it show?
A) Water  B) Starch  C) Urea  D) Detergent
Comment your answer 👇 We reveal it tomorrow at 7 PM.
{tags("#30DaysOfPurity","#PurityQuiz","#Paneer")}""")
add(13,"Sat 19 Dec","08:00","d13_0800_make_paneer","carousel",f"""
Make paneer at home in about 30 minutes 🍋
Boil 1 litre of full-cream milk and turn off the heat. Stir in 2 tbsp lemon juice mixed with 2 tbsp water. When the milk splits and the whey looks clear, strain it through a muslin cloth. Rinse and press for 20–30 minutes.

घर पर पनीर: दूध उबालें, नींबू डालें, छानें और दबाएँ।
ઘરે પનીર: દૂધ ઉકાળો, લીંબુ ઉમેરો, ગાળો અને દબાવો.

{SW}
Full-cream milk delivered daily in Vapi and Valsad.
{tags("#30DaysOfPurity","#HomemadePaneer","#Paneer")}""")
add(13,"Sat 19 Dec","13:00","d13_1300_soft_paneer","carousel",f"""
Why does paneer turn rubbery in the curry? 🤔 4 tips to keep it soft:
1️⃣ Soak the cubes in warm water for 10 minutes
2️⃣ Add paneer near the end of cooking
3️⃣ Simmer for 2–3 minutes; don’t overcook
4️⃣ Cut thicker cubes; thin pieces dry out
Fresh paneer stays softer than old paneer.

पनीर नरम रखें: गुनगुने पानी में भिगोएँ, आखिर में डालें, ज़्यादा न पकाएँ।
પનીર નરમ રાખો: નવશેકા પાણીમાં પલાળો, અંતે ઉમેરો, વધુ ન પકાવો.

Which tip did you not know? Comment 👇
{SW}
Fresh paneer from our farm in Vapi and Valsad: WhatsApp 82007 18103.
{tags("#30DaysOfPurity","#Paneer","#CookingTips")}""")
add(13,"Sat 19 Dec","19:00","d13_1900_quiz4_answer","single",f"""
Quiz answer: B, Starch ✅
Blue means starch may be present. A home test is a first check; only a lab confirms. Did you get it right? 👇
{tags("#30DaysOfPurity","#PurityQuiz","#Paneer")}""")
add(14,"Sun 20 Dec","08:00","d14_0800_week2_recap","carousel",f"""
Week 2 of 30 Days of Purity, done ✅
🔍 Starch test for paneer and khoa
🧀 What “analogue” paneer means
👀 4 checks for loose paneer
🍋 How to make paneer at home
{LAB}
Which one was new for you? 👇

दूसरा हफ़्ता पूरा: पनीर और खोये की जाँचें।
બીજું અઠવાડિયું પૂરું: પનીર અને માવાની ચકાસણી.

{SW}
Fresh paneer and milk in Vapi and Valsad.
{tags("#30DaysOfPurity","#Paneer","#PureMilk")}""")
add(14,"Sun 20 Dec","13:00","d14_1300_talk_to_us","carousel",f"""
Questions about your milk or paneer? Talk to us 💬
WhatsApp us on 82007 18103, visit satvikmilkfarm.com, or ask us about a farm visit. We read every comment and message.

सवाल? हमें 82007 18103 पर WhatsApp करें।
પ્રશ્ન? અમને 82007 18103 પર WhatsApp કરો.

{SW}
Fresh milk and paneer delivered in Vapi and Valsad.
{tags("#FarmFresh","#PureMilk")}""")
add(14,"Sun 20 Dec","19:00","d14_1900_next_week_ghee","carousel",f"""
Next week: is your ghee real ghee? 🫙
Starch in ghee and butter, what the label should say, and 3 ghee myths. Follow so you don’t miss it.

अगले हफ़्ते: क्या आपका घी असली है? फ़ॉलो करें।
આવતા અઠવાડિયે: શું તમારું ઘી અસલી છે? ફોલો કરો.

{SW}
Desi ghee, paneer and curd in Vapi and Valsad.
{tags("#30DaysOfPurity","#Ghee","#DesiGhee")}""")
AIK = {"d08_0800_check5_paneer_starch","d08_1300_know_analogue","d10_0800_check6_khoa_starch","d10_1300_store_paneer",
       "d13_0800_make_paneer","d13_1300_soft_paneer","d09_1300_myth_cheap_paneer","d11_1300_myth_crumbles","d12_1300_myth_never_caught"}
for p in P:
    if p["key"] in AIK:
        i = p["caption"].rfind("#SatvikMilkFarm")
        p["caption"] = p["caption"][:i] + "Image: AI-generated, for illustration.\n" + p["caption"][i:]
json.dump(P, open("posts.json","w"), ensure_ascii=False, indent=1)
for p in P:
    open(f"cap_{p['key']}.txt","w").write(p["caption"]+"\n")
    n=len(p["caption"].split("#SatvikMilkFarm")[1].split())+1
    assert 8<=n<=15 and "#Vapi" in p["caption"] and "#Valsad" in p["caption"], (p["key"],n)
print(len(P))
