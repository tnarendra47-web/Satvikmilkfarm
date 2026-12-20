import json
LOC = "#Vapi #Valsad #Pardi #Navsari #Daman #SouthGujarat #Gujarat"
def tags(*t): return " ".join(["#SatvikMilkFarm", *t]) + " " + LOC
SW = "Swipe for Hindi and Gujarati 👉"
LAB = "A home test is a first check; only a lab confirms. (Source: FSSAI DART)"
P = []
def add(day, date, slot, key, kind, cap): P.append(dict(day=day, date=date, slot=slot, key=key, kind=kind, caption=cap.strip()))
add(15,"Mon 21 Dec","08:00","d15_0800_check7_ghee_starch","carousel",f"""
Purity Check #7: is there starch in your ghee? 🫙
Take ½ tsp of ghee in a clear glass bowl and add 2–3 drops of tincture of iodine. Blue means starch (like mashed potato) may be present.
{LAB}

शुद्धता जाँच #7: घी में स्टार्च? आयोडीन से नीला रंग हो तो सावधान।
શુદ્ધતા ચકાસણી #7: ઘીમાં સ્ટાર્ચ? આયોડિનથી વાદળી રંગ થાય તો ધ્યાન રાખો.

{SW}
Save this and try it on the ghee in your kitchen.
{tags("#30DaysOfPurity","#Ghee","#GheeTest","#DesiGhee")}""")
add(15,"Mon 21 Dec","13:00","d15_1300_myth_smell","carousel",f"""
Myth or fact: “A strong smell means pure ghee.” ❌ MYTH
Aroma depends on how ghee is made and heated, and flavour can be added. Smell isn’t proof; a test is.

मिथक: तेज़ खुशबू का मतलब शुद्ध घी। गंध सबूत नहीं है।
ભ્રમ: તેજ સુગંધ એટલે શુદ્ધ ઘી. ગંધ પુરાવો નથી.

{SW}
Did you believe this one? Tell us 👇
{tags("#30DaysOfPurity","#MythOrFact","#Ghee")}""")
add(15,"Mon 21 Dec","19:00","d15_1900_quiz5","single",f"""
Purity Quiz 🧠 Iodine turns your ghee sample blue. What can it point to?
A) Water  B) Starch, like mashed potato  C) Salt  D) Sugar
Comment your answer 👇 We reveal it tomorrow at 7 PM.
Tag someone who makes ghee at home.
{tags("#30DaysOfPurity","#PurityQuiz","#Ghee")}""")
add(16,"Tue 22 Dec","08:00","d16_0800_read_ghee_label","carousel",f"""
Read the ghee label before you buy 🔍
4 things to check: the name says “ghee” (not “vanaspati”, “blend” or “cooking medium”), the ingredients are milk fat or butter only, the FSSAI logo and licence number, and the dates.

घी का लेबल पढ़ें: नाम, सामग्री, FSSAI नंबर और तारीख़ देखें।
ઘીનું લેબલ વાંચો: નામ, ઘટકો, FSSAI નંબર અને તારીખ જુઓ.

{SW}
Save this for your next shopping trip.
{tags("#30DaysOfPurity","#Ghee","#ReadTheLabel")}""")
add(16,"Tue 22 Dec","13:00","d16_1300_myth_granules","carousel",f"""
Myth or fact: “Granules (daana) always mean pure ghee.” ❌ MYTH
Grains form as ghee cools slowly and depend on temperature. Mixtures can form grains too. Grains aren’t proof.

मिथक: दानेदार घी हमेशा शुद्ध होता है। दाने सबूत नहीं हैं।
ભ્રમ: દાણાદાર ઘી હંમેશા શુદ્ધ હોય છે. દાણા પુરાવો નથી.

{SW}
Tag someone who checks the daana first 😄
{tags("#30DaysOfPurity","#MythOrFact","#DesiGhee")}""")
add(16,"Tue 22 Dec","19:00","d16_1900_quiz5_answer","single",f"""
Quiz answer: B, Starch ✅
If iodine turns your ghee sample blue, starch (like mashed potato) may be present. A home test is a first check; only a lab confirms. Did you get it right? 👇
{tags("#30DaysOfPurity","#PurityQuiz","#Ghee")}""")
add(17,"Wed 23 Dec","08:00","d17_0800_vanaspati_lab","carousel",f"""
Vanaspati in ghee? Leave it to a lab 🧪
Vanaspati is hydrogenated vegetable oil. Mixed into ghee, you can’t reliably see or smell it. Tests shared online use strong acid, so don’t try them in the kitchen. Only a food testing lab can confirm it.

घी में वनस्पति? पुष्टि सिर्फ़ लैब कर सकती है।
ઘીમાં વનસ્પતિ? પુષ્ટિ ફક્ત લેબ કરી શકે છે.

{SW}
{tags("#30DaysOfPurity","#Ghee","#FoodSafety")}""")
add(17,"Wed 23 Dec","13:00","d17_1300_store_ghee","carousel",f"""
Store ghee the right way 🫙
Keep it in a clean, dry jar with a tight lid. Always use a dry spoon. Keep it away from the stove and direct sunlight. Smells sour or stale? Don’t use it.

घी साफ़, सूखे डिब्बे में रखें और हमेशा सूखा चम्मच इस्तेमाल करें।
ઘી સ્વચ્છ, સૂકા ડબ્બામાં રાખો અને હંમેશા સૂકી ચમચી વાપરો.

{SW}
Save this tip 👇
{tags("#30DaysOfPurity","#Ghee","#KitchenTips")}""")
add(17,"Wed 23 Dec","19:00","d17_1900_ghee_vs_butter","carousel",f"""
Ghee vs butter: what’s the difference? 🧈
Butter is churned from cream or curd. Ghee is butter heated slowly until the water is gone, then the milk solids are strained out. Butter needs the fridge; ghee keeps in a sealed jar.

घी और मक्खन: एक ही दूध, रसोई की दो अलग चीज़ें।
ઘી અને માખણ: એક જ દૂધ, રસોડાની બે અલગ વસ્તુ.

{SW}
Which one do you use more? 👇
{tags("#30DaysOfPurity","#Ghee","#Butter")}""")
add(18,"Thu 24 Dec","08:00","d18_0800_milk_to_ghee","carousel",f"""
From milk to ghee in 4 steps, the traditional way 🥛➡️🫙
1. Boil the milk, cool it and set it into curd. 2. Churn the curd to separate the butter (makhan). 3. Heat the butter slowly until it turns golden and clear. 4. Strain it into a clean, dry jar.
It takes a lot of milk to make a little ghee.

दूध से घी, 4 चरणों में: दही, मक्खन, धीमी आँच, छानना।
દૂધથી ઘી, 4 પગલાંમાં: દહીં, માખણ, ધીમો તાપ, ગાળવું.

{SW}
{tags("#30DaysOfPurity","#DesiGhee","#Bilona")}""")
add(18,"Thu 24 Dec","13:00","d18_1300_myth_liquid","carousel",f"""
Myth or fact: “Ghee that stays liquid is fake.” ❌ MYTH
Ghee melts in warmth and sets when it’s cool. Liquid on a warm day is normal. It’s temperature, not purity.

मिथक: जो घी पिघला रहे, वह नकली है। यह तापमान है, शुद्धता नहीं।
ભ્રમ: જે ઘી પીગળેલું રહે, તે નકલી છે. આ તાપમાન છે, શુદ્ધતા નહીં.

{SW}
{tags("#30DaysOfPurity","#MythOrFact","#Ghee")}""")
add(18,"Thu 24 Dec","19:00","d18_1900_quiz6","single",f"""
Purity Quiz 🧠 Ghee stays liquid on a warm day. What does it mean?
A) It’s fake  B) Normal: it depends on temperature  C) It has water in it  D) It has gone bad
Comment your answer 👇 We reveal it tomorrow at 7 PM.
{tags("#30DaysOfPurity","#PurityQuiz","#Ghee")}""")
add(19,"Fri 25 Dec","08:00","d19_0800_christmas","carousel",f"""
Merry Christmas from our farm family 🎄
Thank you for learning with us this month. Wishing you and your family a joyful Christmas.

मेरी क्रिसमस! आपको और आपके परिवार को ढेरों खुशियाँ।
મેરી ક્રિસમસ! તમને અને તમારા પરિવારને ખૂબ ખુશીઓ.

{SW}
Team Satvik, Kumbhariya, Pardi.
{tags("#MerryChristmas","#Christmas2026","#FarmFamily")}""")
add(19,"Fri 25 Dec","13:00","d19_1300_check8_butter_starch","carousel",f"""
Purity Check #8: is there starch in your butter? 🧈
Take ½ tsp of butter in a clear glass bowl and add 2–3 drops of tincture of iodine. Blue means starch may be present.
{LAB}

शुद्धता जाँच #8: मक्खन में स्टार्च? आयोडीन से नीला हो तो सावधान।
શુદ્ધતા ચકાસણી #8: માખણમાં સ્ટાર્ચ? આયોડિનથી વાદળી થાય તો ધ્યાન રાખો.

{SW}
{tags("#30DaysOfPurity","#Butter","#MilkTest")}""")
add(19,"Fri 25 Dec","19:00","d19_1900_quiz6_answer","single",f"""
Quiz answer: B, Normal ✅
Ghee melts in warmth and sets in the cold. Liquid or solid isn’t proof of purity. Did you get it right? 👇
{tags("#30DaysOfPurity","#PurityQuiz","#Ghee")}""")
add(20,"Sat 26 Dec","08:00","d20_0800_cheat_sheet_ghee","carousel",f"""
Save this post: ghee and butter checks on one card 📌
Starch: ½ tsp + iodine, blue = starch. Label: “ghee”, not “vanaspati” or “blend”. Ingredients: milk fat or butter only. Liquid or grainy: depends on temperature. Vanaspati: only a lab can confirm.
{LAB}

घी और मक्खन की सारी जाँचें एक कार्ड पर। सेव करें।
ઘી અને માખણની બધી ચકાસણી એક કાર્ડ પર. સેવ કરો.

{SW}
{tags("#30DaysOfPurity","#Ghee","#Butter","#PureMilk")}""")
add(20,"Sat 26 Dec","13:00","d20_1300_myth_unlabelled","carousel",f"""
Myth or fact: “Ghee in a plain, unlabelled jar is always homemade and pure.” ❌ MYTH
A plain jar tells you nothing about what’s inside. Buy from someone you trust, ask how it was made, and try the starch test at home.

मिथक: बिना लेबल का घी हमेशा घर का और शुद्ध होता है।
ભ્રમ: લેબલ વગરનું ઘી હંમેશા ઘરનું અને શુદ્ધ હોય છે.

{SW}
{tags("#30DaysOfPurity","#MythOrFact","#DesiGhee")}""")
add(20,"Sat 26 Dec","19:00","d20_1900_poll_ghee","single",f"""
Quick poll 🗳️ Where do you usually get your ghee?
A) Made at home  B) Packed, from a shop  C) Loose, from a dairy  D) Straight from a farm
Tell us A, B, C or D in the comments 👇
{tags("#30DaysOfPurity","#Ghee","#DesiGhee")}""")
add(21,"Sun 27 Dec","08:00","d21_0800_week3_recap","carousel",f"""
Week 3 recap: what you learned about ghee and butter ✅
The starch test for ghee and butter, how to read a ghee label, ghee vs butter, and why smell, grains and colour aren’t proof.
Which one was new for you? 👇

तीसरा हफ़्ता पूरा: घी और मक्खन की जाँचें।
ત્રીજું અઠવાડિયું પૂરું: ઘી અને માખણની ચકાસણી.

{SW}
{tags("#30DaysOfPurity","#Ghee","#PureMilk")}""")
add(21,"Sun 27 Dec","13:00","d21_1300_winter_ghee","carousel",f"""
4 ways to use ghee this winter 🔥
A spoon on hot rotis or bajra rotla, tadka for dal and khichdi, roasting flour and dry fruits for adadiya pak, and slow-cooked gajar halwa.
What’s your favourite winter dish with ghee? 👇

इन सर्दियों में घी के 4 इस्तेमाल। आपकी पसंदीदा डिश?
આ શિયાળામાં ઘીના 4 ઉપયોગ. તમારી મનપસંદ વાનગી?

{SW}
{tags("#Ghee","#WinterRecipes","#GujaratiFood")}""")
add(21,"Sun 27 Dec","19:00","d21_1900_next_week_curd","carousel",f"""
Next week: curd, lassi and sweets 🥣
Home checks for curd, setting thick curd at home, and myths about sweets. Follow so you don’t miss it.

अगले हफ़्ते: दही, लस्सी और मिठाइयाँ। फ़ॉलो करें।
આવતા અઠવાડિયે: દહીં, લસ્સી અને મીઠાઈ. ફોલો કરો.

{SW}
{tags("#30DaysOfPurity","#Curd","#Lassi")}""")
json.dump(P, open("posts.json","w"), ensure_ascii=False, indent=1)
for p in P:
    open(f"cap_{p['key']}.txt","w").write(p["caption"]+"\n")
    n=len(p["caption"].split("#SatvikMilkFarm")[1].split())+1
    assert 8<=n<=15 and "#Vapi" in p["caption"] and "#Valsad" in p["caption"], (p["key"],n)
    assert len(p["caption"])<2200
print(len(P))
