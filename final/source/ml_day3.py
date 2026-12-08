"""Day 3 awareness posts in 3 languages (same images/icons)."""
import pathlib, sys, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import awareness as A
from ml_day1 import finish, OUT
SRC = {"hi": "घरेलू जाँचें FSSAI की DART गाइड से। घरेलू जाँच सिर्फ़ पहली जाँच है; पुष्टि केवल लैब करती है। तस्वीरें: AI चित्रण।",
       "gu": "ઘરેલુ ચકાસણી FSSAIની DART માર્ગદર્શિકામાંથી. ઘરેલુ ચકાસણી માત્ર પ્રથમ તપાસ છે; પુષ્ટિ ફક્ત લેબ જ કરે છે. ચિત્રો: AI ચિત્રણ."}
T = {
 "hi": dict(tag="2/3 · हिन्दी", lbl="शुद्धता जाँच #3", ok="शुद्ध लगता है", wo="सावधान",
   c=("आपके दूध में", "स्टार्च?", ["2–3 ml दूध को 5 ml पानी के साथ उबालें।", "ठंडा होने दें।", "टिंचर आयोडीन की 2–3 बूँदें डालें।"],
      "कोई नीला रंग नहीं।", "नीला हो जाए: स्टार्च हो सकता है।"),
   p=("अपना पैकेट जानें", "खरीदने से पहले", "ये 5 चीज़ें देखें।", [
      ("shield", "FSSAI लोगो और लाइसेंस नंबर"), ("calendar", "पैकिंग की तारीख और उपयोग की अंतिम तारीख"),
      ("glass", "प्रकार: फुल क्रीम, टोंड या डबल टोंड"), ("drop", "भंडारण: “फ्रिज में रखें”"),
      ("home", "बनाने वाले का नाम और पता")], "पैकेट पर लाइसेंस नंबर नहीं? पूछिए क्यों।"),
   f=("आपका दूध कहाँ से आता है", "हमारे फ़ार्म से", "आपके दरवाज़े तक।", [
      ("sprout", "हमारी अपनी गिर और HF गायें"), ("drop", "कुंभारिया में हमारे फ़ार्म पर दुहा गया"),
      ("home", "वापी और वलसाड में आपके घर तक डिलीवरी"), ("eye", "देखना चाहते हैं? फ़ार्म विज़िट के बारे में पूछें")])),
 "gu": dict(tag="3/3 · ગુજરાતી", lbl="શુદ્ધતા ચકાસણી #3", ok="શુદ્ધ લાગે છે", wo="ધ્યાન રાખો",
   c=("તમારા દૂધમાં", "સ્ટાર્ચ?", ["2–3 ml દૂધને 5 ml પાણી સાથે ઉકાળો.", "ઠંડું થવા દો.", "ટિંચર આયોડિનનાં 2–3 ટીપાં ઉમેરો."],
      "કોઈ વાદળી રંગ નહીં.", "વાદળી થઈ જાય: સ્ટાર્ચ હોઈ શકે."),
   p=("તમારું પેકેટ જાણો", "ખરીદતા પહેલાં", "આ 5 વસ્તુઓ જુઓ.", [
      ("shield", "FSSAI લોગો અને લાઇસન્સ નંબર"), ("calendar", "પેકિંગ તારીખ અને ઉપયોગની છેલ્લી તારીખ"),
      ("glass", "પ્રકાર: ફુલ ક્રીમ, ટોન્ડ કે ડબલ ટોન્ડ"), ("drop", "સંગ્રહ: “ફ્રિજમાં રાખો”"),
      ("home", "બનાવનારનું નામ અને સરનામું")], "પેકેટ પર લાઇસન્સ નંબર નથી? કેમ, તે પૂછો."),
   f=("તમારું દૂધ ક્યાંથી આવે છે", "અમારા ફાર્મથી", "તમારા ઘર સુધી.", [
      ("sprout", "અમારી પોતાની ગીર અને HF ગાયો"), ("drop", "કુંભારિયામાં અમારા ફાર્મ પર દોહેલું"),
      ("home", "વાપી અને વલસાડમાં તમારા ઘર સુધી ડિલિવરી"), ("eye", "જોવું છે? ફાર્મ મુલાકાત વિશે પૂછો")])),
}
for k, t in T.items():
    h, g, steps, pure, warn = t["c"]
    html = A.check(3, h, g, "starch", steps, pure, warn, "paneer_test")
    (OUT / f"ml_d03_0800_check3_starch_{k}.html").write_text(finish(html, t["tag"], [
        ("PURITY CHECK #3", t["lbl"]), ("LOOKS PURE", t["ok"]), ("WATCH OUT", t["wo"]),
        (A.SRC + " Images: AI illustration.", SRC[k])]))
    lb, h, g, items, foot = t["p"]
    (OUT / f"ml_d03_1300_read_the_packet_{k}.html").write_text(finish(A.lst(lb, h, g, items, "magnifier", foot), t["tag"], []))
    lb, h, g, items = t["f"]
    (OUT / f"ml_d03_1900_farm_to_door_{k}.html").write_text(finish(A.lst(lb, h, g, items, "cow"), t["tag"], []))
for name in ["d03_0800_check3_starch", "d03_1300_read_the_packet", "d03_1900_farm_to_door"]:
    html = (OUT / f"aw_{name}.html").read_text()
    (OUT / f"ml_{name}_en.html").write_text(finish(html, "1/3 · English", []))
print("ok")
