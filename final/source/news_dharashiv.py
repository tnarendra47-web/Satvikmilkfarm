"""News-reaction awareness carousel: Dharashiv synthetic milk racket (reported July 2026)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
from ml_day1 import finish, OUT
FIX = "<style>.li{font-size:27px !important;padding:10px 4px !important}.h{font-size:62px !important}</style>"
T = {
 "en": ("1/3 · English", "IN THE NEWS", "2.3 crore litres", "of fake milk?", [
   ("news", "July 2026: Maharashtra FDA and police busted a synthetic-milk racket in Bhoom, Dharashiv."),
   ("flask", "Officials allege detergent powder, palm oil and chemicals were used to imitate milk."),
   ("search", "2.3 crore litres is the officials’ estimate of what may have reached markets."),
   ("shield", "Don’t panic, check. Try our detergent home check: Purity Check #2.")],
   "Source: news reports, July 2026. Home test from FSSAI’s DART guide. A home test is a first check; only a lab confirms."),
 "hi": ("2/3 · हिन्दी", "ख़बरों में", "2.3 करोड़ लीटर", "नकली दूध?", [
   ("news", "जुलाई 2026: महाराष्ट्र FDA और पुलिस ने धाराशिव के भूम में सिंथेटिक दूध का रैकेट पकड़ा।"),
   ("flask", "अधिकारियों के अनुसार, दूध जैसा दिखाने के लिए डिटर्जेंट पाउडर, पाम तेल और केमिकल इस्तेमाल हुए।"),
   ("search", "2.3 करोड़ लीटर अधिकारियों का अनुमान है कि कितना दूध बाज़ार तक पहुँचा होगा।"),
   ("shield", "घबराएँ नहीं, जाँचें। हमारी डिटर्जेंट वाली घरेलू जाँच देखें: शुद्धता जाँच #2।")],
   "स्रोत: समाचार रिपोर्ट, जुलाई 2026। घरेलू जाँच FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है।"),
 "gu": ("3/3 · ગુજરાતી", "સમાચારમાં", "2.3 કરોડ લિટર", "નકલી દૂધ?", [
   ("news", "જુલાઈ 2026: મહારાષ્ટ્ર FDA અને પોલીસે ધારાશિવના ભૂમમાં સિન્થેટિક દૂધનું રેકેટ પકડ્યું."),
   ("flask", "અધિકારીઓ મુજબ, દૂધ જેવું દેખાડવા ડિટર્જન્ટ પાવડર, પામ તેલ અને કેમિકલ વપરાયા."),
   ("search", "2.3 કરોડ લિટર એ અધિકારીઓનો અંદાજ છે કે કેટલું દૂધ બજાર સુધી પહોંચ્યું હશે."),
   ("shield", "ગભરાશો નહીં, ચકાસો. અમારી ડિટર્જન્ટ ઘરેલુ ચકાસણી જુઓ: શુદ્ધતા ચકાસણી #2.")],
   "સ્ત્રોત: સમાચાર અહેવાલ, જુલાઈ 2026. ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે."),
}
for k, (tag, lb, h, g, items, foot) in T.items():
    html = A.lst(lb, h, g, items, None, foot)
    (OUT / f"ml_news_dharashiv_{k}.html").write_text(finish(html, tag, []).replace("</head>", FIX + "</head>", 1))
print("ok")
