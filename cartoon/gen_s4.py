# Generates cartoon/s4p1..3.json (story 4 "মিতুর আব্বা", probashi1 track). Run once; afterwards edit the JSON files.
import json
V = "eM84FpDatw6DWP4RF1iB"  # scheduled task allows only this Bangla narrator voice: the hero Aziz tells his own story
TITLE = "মিতুর আব্বা"
TL = ("Aziz born 1981, Bajitpur area, Kishoreganj (haor). Day labourer 400 tk/day. Wife Shefali (b.1987), daughter Mitu "
      "(b.2010, class 3 in 2019), son Rafi (b.2015). Aziz's mother (dadi) lives with them. Oct-Nov 2019: dalal offers "
      "Malaysia construction, 1,500 ringgit/month, cost 3,80,000 tk = NGO loan 1,50,000 (weekly kisti) + Shefali's earrings "
      "sold 70,000 + maternal uncle 1,60,000. Leaves Nov 2019 by bus to Dhaka. KL: container hostel (12 men, one stove), "
      "12-h site work; first salary ~27,000 tk sent. Mar 2020 lockdown: site closed 3 months, no pay; roommate Selim shares "
      "rice; Shefali sells the goat for kisti. Site reopens mid-2020; debts slowly paid. Dec 2022: company withholds 4 months "
      "salary, passports with company. P2: early 2023 labour office complaint (2 months) -> passport back, half of arrears, "
      "legal transfer to new company. Aug 2024: Aziz's mother dies at home after Fajr; burial same day after Asr; he watches "
      "on video call (no ticket money, <1 year in new job). Mitu 14 (class 9) promises good result. 2025 overtime, NGO loan "
      "and uncle repaid by end of 2025. Feb 2026 SSC exams, he calls before each. May 2026 result day: he is on the 20th floor, "
      "no network, 32 missed calls. P3: GPA 5; promise of 'being there on result day' broken; Sep 2026 decides to return for "
      "good with 3,00,000 tk savings. Dec 2026: KL -> Dhaka -> bus from Mohakhali to Kishoreganj -> CNG to village; Mitu "
      "(16, now in college, HSC 1st year) waits at the gate with a new drawing; Feb 2027 opens grocery shop, daily sale "
      "7,000-8,000 tk; Mitu writes the accounts after college.")
CHARS = {
 "aziz": {"type": "m", "skin": "#9A6543", "hair": "#1a1410", "shirt": "#B45309", "shirt2": "#92400E", "low": "#374151",
          "hairStyle": "short", "mustache": True},
 "shefali": {"type": "f", "skin": "#B07A52", "hair": "#1c140f", "saree": "#7C3AED", "border": "#FDE68A", "blouse": "#5B21B6", "cover": True},
 "mitu": {"type": "g", "skin": "#C08A62", "hair": "#120c08", "kameez": "#F59E0B", "kameez2": "#B45309", "orna": "#FDE68A", "low": "#7C2D12"},
 "dadi": {"type": "f", "skin": "#A9774F", "hair": "#E5E7EB", "saree": "#F5F5F4", "border": "#6B7280", "blouse": "#D6D3D1", "cover": True, "age": True},
 "selim": {"type": "m", "skin": "#8E5D3E", "hair": "#1f1a16", "shirt": "#2563EB", "shirt2": "#1D4ED8", "low": "#1F2937",
           "hairStyle": "short", "beard": True},
}
CAST = {"narrator": {"name": "", "voice": V}, "aziz": {"name": "আজিজ", "voice": V, "color": "#B45309"}}
FICTION = "(গল্পটি কাল্পনিক, কিন্তু অনেক মানুষের বাস্তব জীবনের ছায়া। চরিত্রের কণ্ঠ AI দিয়ে তৈরি।)"
FOLLOW = "👉 ফলো করুন @mdhasibdeveloper, প্রতিদিন নতুন গল্প।"
TAGS = "#প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #দূর_পরবাসে #banglacartoon #probashi #emotionalstory #malaysia"
YTTAGS = "#প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #banglacartoon #probashi #malaysia #shorts"

def C(c, x, s=1.0, face="neutral", **k):
    d = {"c": c, "x": x, "s": s, "face": face}; d.update(k); return d
def S(line, bg, tint, chars, zoom=(1.0, 1.06), at=None, **k):
    d = {"line": line}
    if at: d["at"] = at
    d.update({"bg": bg, "tint": tint, "zoom": list(zoom), "chars": chars}); d.update(k); return d
M = dict(mute=True)
CLOSE = (1.04, 1.12)

P = {}
# ---------------- PART 1 ----------------
L1 = [
 ("narrator", "[softly] প্রবাসী ভাই, এই গল্পটা শুধু আপনার জন্য। আমার নাম আজিজ। কিশোরগঞ্জের হাওরপাড়ের এক গ্রামে আমার বাড়ি।"),
 ("narrator", "দুই হাজার উনিশ সাল। বয়স আটত্রিশ। অন্যের জমিতে কামলা খাটি, দিনে চারশো টাকা। ঘরে বউ শেফালি, নয় বছরের মেয়ে মিতু, চার বছরের ছেলে রাফি।"),
 ("narrator", "দালাল এসে বলল, মালয়েশিয়ায় বিল্ডিংয়ের কাজ, মাসে দেড় হাজার রিঙ্গিত। খরচ তিন লাখ আশি হাজার টাকা।"),
 ("aziz", "শেফালি, এনজিও থেকে দেড় লাখ নেব। বাকিটা তোমার কানের দুল বেচে, আর মামার কাছ থেকে। দুই বছরে সব শোধ করে দেব।"),
 ("narrator", "নভেম্বরের এক ভোরে বাড়ি ছাড়লাম। উঠানে মিতু দাঁড়িয়ে, হাতে একটা কাগজ। নিজের আঁকা ছবি। আমি, ও, আর আকাশে একটা বিমান।"),
 ("aziz", "[emotional] মা রে, কাঁদিস না। কথা দিলাম, তোর এসএসসির রেজাল্টের দিন আমি তোর পাশে থাকব।"),
 ("narrator", "মিতু কিছু বলল না। শুধু আমার শার্টের কোনা ধরে রইল, যতক্ষণ না বাস ছেড়ে দিল।"),
 ("narrator", "কুয়ালালামপুরে উঠলাম টিনের কন্টেইনারের ঘরে। বারোজন মানুষ, একটা চুলা। সকাল সাতটা থেকে সন্ধ্যা সাতটা, বারোতলা বিল্ডিংয়ে ইট আর রড টানা।"),
 ("aziz", "শেফালি, প্রথম বেতন পাঠাইলাম। সাতাশ হাজার টাকা। কিস্তিটা আগে দিও। আর মিতুর জন্য একটা নতুন জামা কিনো।"),
 ("narrator", "চার মাস পর, দুই হাজার বিশের মার্চ। হঠাৎ সব বন্ধ। লকডাউন। সাইট বন্ধ, বেতন বন্ধ, ঘর থেকে বের হওয়াও নিষেধ।"),
 ("narrator", "রুমমেট সেলিম ভাই আর আমি মিলে এক কেজি চাল তিন দিন চালাতাম। ডালের পানি দিয়ে ভাত।"),
 ("aziz", "[sighs] সেলিম ভাই, কাল বাড়িতে কিস্তির দিন। শেফালি কী দিয়ে দেবে? আমার পকেটে একটা টাকাও নাই।"),
 ("narrator", "সেই সপ্তাহে শেফালি ঘরের একমাত্র ছাগলটা বেচে কিস্তি দিল। আমাকে কিছু বলেনি। পরে ফোনে মিতুর কাছে শুনলাম।"),
 ("aziz", "[crying] মা, তুই এসব আমাকে বলিস ক্যান? তুই তো ছোট মানুষ।"),
 ("narrator", "মিতু বলল, আব্বা, আম্মা রাতে কাঁদে। তুমি কাঁদিও না। আমি রোজ নামাজে তোমার জন্য দোয়া করি।"),
 ("narrator", "তিন মাস পর সাইট খুলল। আস্তে আস্তে ধার কমল। ভাবলাম, খারাপ দিন শেষ। কিন্তু দুই হাজার বাইশের ডিসেম্বরে কোম্পানি চার মাসের বেতন আটকে দিল। আমাদের পাসপোর্ট তখনও ওদের কাছে।"),
 ("narrator", "[sad] সেই রাতেই মিতুর ফোন এল। আব্বা, তুমি কবে আসবা? পরের পর্ব কাল রাত নয়টায়। ফলো করে রাখুন।"),
]
SH1 = [
 S(1, "village_river", "dusk", [C("aziz", 540, 1.1, "sad", **M)]),
 S(1, "village", "day", [C("aziz", 540, 1.05, "neutral", **M)], at="কিশোরগঞ্জের", fx=None),
 S(2, "field", "hot", [C("aziz", [320, 620], 1.05, "tired", pose="walk", prop="spade", **M)], fx="dust"),
 S(2, "village", "day", [C("shefali", 300, 1.0, "smile", **M), C("mitu", 560, 0.8, "smile", **M), C("kid", 760, 0.62, "happy", **M)], at="ঘরে বউ"),
 S(3, "teastall", "day", [C("dalal", 320, 1.1, "smile", prop="file", **M), C("aziz", 780, 1.05, "worried", flip=True, **M)]),
 S(3, "teastall", "day", [C("aziz", 560, 1.2, "worried", prop="cup", **M)], zoom=CLOSE, at="খরচ তিন"),
 S(4, "room", "night", [C("aziz", 320, 1.05, "worried"), C("shefali", 760, 1.0, "sad", flip=True, prop="earring", **M)]),
 S(4, "room", "night", [C("shefali", 540, 1.2, "sad", prop="earring", **M)], zoom=CLOSE, at="বাকিটা তোমার"),
 S(5, "village", "dusk", [C("aziz", [260, 520], 1.05, "sad", pose="walk", bag=True, **M)]),
 S(5, "village", "dusk", [C("mitu", 540, 1.0, "sad", prop="photo", **M)], zoom=CLOSE, at="উঠানে মিতু"),
 S(6, "village", "dusk", [C("aziz", 380, 1.15, "cry", bag=True), C("mitu", 720, 0.85, "cry", flip=True, **M)], zoom=CLOSE),
 S(7, "road", "dusk", [C("mitu", 420, 0.85, "cry", **M), C("aziz", 680, 1.05, "cry", flip=True, bag=True, **M)]),
 S(7, "road", "dusk", [C("mitu", 540, 1.0, "cry", **M)], zoom=(1.06, 1.16), at="যতক্ষণ না"),
 S(8, "camp", "night", [C("aziz", 400, 1.0, "tired", outfit="work", **M), C("selim", 760, 1.0, "neutral", flip=True, outfit="work", **M)]),
 S(8, "site", "hot", [C("aziz", [300, 640], 1.05, "tired", pose="walk", outfit="work", prop="bricks", **M)], at="সকাল সাতটা", fx="dust"),
 S(9, "camp", "night", [C("aziz", 560, 1.15, "smile", prop="phone", outfit="work")], inset={"c": "shefali", "face": "smile", "label": "শেফালি"}),
 S(9, "market", "day", [C("shefali", 380, 1.0, "smile", **M), C("mitu", 680, 0.85, "happy", flip=True, **M)], at="আর মিতুর"),
 S(10, "site", "day", [C("aziz", 540, 1.1, "worried", outfit="work", **M)], fx="rain"),
 S(10, "camp_window", "night", [C("aziz", 540, 1.15, "worried", outfit="work", **M)], at="সাইট বন্ধ", zoom=CLOSE),
 S(11, "camp", "night", [C("aziz", 380, 1.0, "tired", pose="sit", prop="plate", outfit="work", **M), C("selim", 720, 1.0, "tired", pose="sit", flip=True, prop="plate", outfit="work", **M)]),
 S(12, "camp", "night", [C("aziz", 560, 1.2, "worried", outfit="work", prop="headhold")], zoom=CLOSE),
 S(13, "village", "day", [C("shefali", 540, 1.05, "cry", **M)]),
 S(13, "camp", "night", [C("aziz", 560, 1.15, "sad", prop="phone", outfit="work", **M)], at="পরে ফোনে", inset={"c": "mitu", "face": "sad", "video": True, "label": "মিতু"}),
 S(14, "camp", "night", [C("aziz", 560, 1.25, "cry", prop="phone", outfit="work")], zoom=(1.06, 1.16), inset={"c": "mitu", "face": "sad", "video": True, "label": "মিতু"}),
 S(15, "bedroom", "night", [C("mitu", 540, 1.0, "sad", prop="pray", **M)]),
 S(15, "camp_window", "night", [C("aziz", 540, 1.2, "cry", outfit="work", **M)], at="আমি রোজ", zoom=CLOSE),
 S(16, "site", "day", [C("aziz", [320, 600], 1.05, "neutral", pose="walk", outfit="work", prop="bricks", **M)]),
 S(16, "office", "day", [C("foreman", 320, 1.1, "stern", prop="file", **M), C("aziz", 780, 1.05, "worried", flip=True, outfit="work", **M)], at="কিন্তু দুই"),
 S(16, "office", "day", [C("aziz", 540, 1.2, "sad", outfit="work", **M)], at="আমাদের পাসপোর্ট", zoom=CLOSE),
 S(17, "camp", "night", [C("aziz", 560, 1.25, "cry", prop="phone", outfit="work", **M)], zoom=(1.06, 1.16), inset={"c": "mitu", "face": "cry", "label": "মিতু"}),
 S(17, "camp_window", "night", [C("aziz", 540, 1.1, "sad", outfit="work", **M)], at="পরের পর্ব"),
]
P[1] = dict(lines=L1, shots=SH1,
 caption_ig=("দুই বছরের কথা বলে গেল বাবা… তারপর লকডাউন 💔\n" + TITLE + " | পর্ব ১/৩\n\n"
  "নয় বছরের মিতুকে কথা দিয়েছিল আব্বা: রেজাল্টের দিন পাশে থাকব।\n\n"
  "পরের পর্ব কাল রাত ৯টায়। ফলো করে রাখুন 🔔\n"
  "💬 প্রবাসে আপনার সবচেয়ে কঠিন দিন কোনটা ছিল? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="মেয়েকে কথা দিয়ে মালয়েশিয়া গেল বাবা 😢 | মিতুর আব্বা 1 | Bangla Cartoon #shorts")

# ---------------- PART 2 ----------------
L2 = [
 ("narrator", "[softly] মালয়েশিয়ায় চার মাসের বেতন আটকে গেল, পাসপোর্ট কোম্পানির কাছে। আর ফোনে মেয়ে জিজ্ঞেস করছে, আব্বা, তুমি কবে আসবা?"),
 ("aziz", "আসব মা, খুব তাড়াতাড়ি আসব। তুই ঠিকমতো পড়িস তো?"),
 ("narrator", "সেলিম ভাইকে নিয়ে লেবার অফিসে গেলাম। দুই মাস দৌড়াদৌড়ি। শেষে পাসপোর্ট ফেরত পেলাম, বকেয়া বেতনের অর্ধেক। নতুন কোম্পানিতে বৈধভাবে কাজ শুরু।"),
 ("aziz", "সেলিম ভাই, আপনি না থাকলে আমি এই দেশে হারিয়ে যেতাম।"),
 ("narrator", "দুই হাজার চব্বিশের আগস্ট। এক দুপুরে সাইটে ফোন বাজল। শেফালির গলা কাঁপছিল।"),
 ("narrator", "[sad] শেফালি বলল, আম্মা আর নাই। ফজরের নামাজ পড়ে বিছানায় শুয়েছিলেন, আর ওঠেননি।"),
 ("aziz", "[crying] শেফালি, আমি আসতেছি। আম্মারে আমি শেষবার দেখব।"),
 ("narrator", "কিন্তু টিকিটের টাকা নাই, নতুন কোম্পানিতে এক বছরও হয়নি। আর গ্রামে দাফন হয় সেদিনই, আসরের পরে।"),
 ("narrator", "ভিডিও কলে দেখলাম, সাদা কাফনে আম্মাকে নিয়ে যাচ্ছে। আমি বিল্ডিংয়ের সিঁড়িতে বসে, হাতে হেলমেট।"),
 ("aziz", "[whispers] আম্মা, মাফ কইরা দিও। তোমার ছেলেটা কাছে থাকতে পারল না।"),
 ("narrator", "সেই রাতে মিতু ফোন দিল। ও তখন চৌদ্দ, ক্লাস নাইনে।"),
 ("narrator", "মিতু বলল, আব্বা, দাদি বলত তুমি আমাদের জন্য বিদেশে কষ্ট করো। আমি দাদির কথা রাখব। ভালো রেজাল্ট করব।"),
 ("aziz", "[emotional] তুই আমার মা, মিতু। তুই-ই এখন আমার সাহস।"),
 ("narrator", "এরপর দিনে চৌদ্দ ঘণ্টা কাজ। এনজিওর শেষ কিস্তি দিলাম, মামার টাকাও। দুই হাজার ছাব্বিশের ফেব্রুয়ারিতে মিতুর এসএসসি শুরু। প্রতিটা পরীক্ষার আগে ভোরে ফোন দিতাম।"),
 ("aziz", "মা, মাথা ঠান্ডা রাখিস। আল্লাহর নাম নিয়ে লিখবি। আমি এখান থেকে দোয়া করতেছি।"),
 ("narrator", "তারপর মে মাস। রেজাল্টের দিন। আমি তখন বিশ তলার ওপরে কাজ করছি। নেটওয়ার্ক নাই।"),
 ("narrator", "[sad] নিচে নেমে দেখি, বত্রিশটা মিসড কল। সবই বাড়ি থেকে। হাত কাঁপছিল। শেষ পর্ব কাল রাত নয়টায়। ফলো করে রাখুন।"),
]
SH2 = [
 S(1, "camp_window", "night", [C("aziz", 540, 1.15, "sad", outfit="work", **M)]),
 S(1, "camp", "night", [C("aziz", 560, 1.2, "worried", prop="phone", outfit="work", **M)], at="আর ফোনে", inset={"c": "mitu", "face": "sad", "label": "মিতু"}),
 S(2, "camp", "night", [C("aziz", 560, 1.2, "smile", prop="phone", outfit="work")], zoom=CLOSE, inset={"c": "mitu", "face": "sad", "label": "মিতু"}),
 S(3, "street", "day", [C("selim", [260, 480], 1.0, "neutral", pose="walk", **M), C("aziz", [420, 680], 1.0, "worried", pose="walk", **M)]),
 S(3, "office", "day", [C("aziz", 380, 1.05, "worried", prop="file", **M), C("selim", 740, 1.0, "neutral", flip=True, **M)], at="দুই মাস"),
 S(3, "office", "day", [C("aziz", 540, 1.2, "smile", prop="book", **M)], at="শেষে পাসপোর্ট", zoom=CLOSE),
 S(4, "camp", "night", [C("aziz", 340, 1.1, "cry"), C("selim", 760, 1.05, "smile", flip=True, **M)]),
 S(5, "site", "hot", [C("aziz", [320, 560], 1.05, "tired", pose="walk", outfit="work", prop="bricks", **M)], fx="dust"),
 S(5, "site", "hot", [C("aziz", 540, 1.15, "worried", outfit="work", prop="phone", **M)], at="শেফালির গলা", inset={"c": "shefali", "face": "cry", "label": "শেফালি"}),
 S(6, "bedside", "day", [C("dadi", 960, 0.8, "neutral", y=1330, pose="lie", blanket="body", eyes="closed", **M)]),
 S(6, "site", "hot", [C("aziz", 540, 1.25, "cry", outfit="work", prop="phone", **M)], at="আর ওঠেননি", zoom=(1.06, 1.16)),
 S(7, "site", "hot", [C("aziz", 540, 1.25, "cry", outfit="work", prop="phone")], zoom=CLOSE, inset={"c": "shefali", "face": "cry", "label": "শেফালি"}),
 S(8, "office", "day", [C("foreman", 320, 1.1, "stern", **M), C("aziz", 780, 1.05, "sad", flip=True, outfit="work", **M)]),
 S(8, "village", "dusk", [C("shefali", 380, 1.0, "cry", **M), C("mitu", 640, 0.9, "cry", flip=True, **M)], at="আর গ্রামে"),
 S(9, "graveyard", "dusk", [], zoom=(1.0, 1.08)),
 S(9, "site", "dusk", [C("aziz", 560, 1.1, "cry", pose="sit", prop="phone", outfit="work", **M)], at="আমি বিল্ডিংয়ের", inset={"c": "shefali", "face": "cry", "video": True, "bg": "graveyard", "label": "ভিডিও কল"}),
 S(10, "site", "dusk", [C("aziz", 560, 1.25, "cry", pose="sit", outfit="work", prop="headhold")], zoom=(1.06, 1.16)),
 S(11, "camp", "night", [C("aziz", 960, 0.8, "sad", y=1330, pose="lie", blanket="body", **M)]),
 S(11, "bedroom", "night", [C("mitu", 540, 1.0, "sad", prop="phone", **M)], at="ও তখন"),
 S(12, "bedroom", "night", [C("mitu", 540, 1.15, "sad", prop="phone", **M)], zoom=CLOSE),
 S(12, "room", "day", [C("mitu", 540, 1.0, "neutral", prop="book", pose="sit", **M)], at="আমি দাদির"),
 S(13, "camp", "night", [C("aziz", 560, 1.25, "cry", prop="phone", outfit="work")], zoom=CLOSE, inset={"c": "mitu", "face": "smile", "label": "মিতু"}),
 S(14, "site", "night", [C("aziz", [300, 620], 1.05, "tired", pose="walk", outfit="work", prop="bricks", **M)]),
 S(14, "bank", "day", [C("shefali", 540, 1.0, "smile", prop="cash", **M)], at="এনজিওর শেষ"),
 S(14, "room", "day", [C("mitu", 540, 1.0, "worried", prop="book", **M)], at="দুই হাজার ছাব্বিশের"),
 S(15, "camp_window", "dusk", [C("aziz", 560, 1.2, "smile", prop="phone", outfit="work")], zoom=CLOSE, inset={"c": "mitu", "face": "worried", "label": "মিতু"}),
 S(16, "site", "hot", [C("aziz", 540, 1.0, "tired", outfit="work", prop="wipe", **M)], fx="dust"),
 S(16, "rooftop", "day", [C("aziz", 540, 1.1, "neutral", outfit="work", **M)], at="নেটওয়ার্ক নাই"),
 S(17, "site", "dusk", [C("aziz", 560, 1.25, "worried", prop="phone", outfit="work", **M)], zoom=(1.06, 1.16)),
 S(17, "site", "dusk", [C("aziz", 540, 1.1, "worried", prop="phone", outfit="work", **M)], at="শেষ পর্ব"),
]
P[2] = dict(lines=L2, shots=SH2,
 caption_ig=("মায়ের জানাজা দেখল ফোনের পর্দায়… আর রেজাল্টের দিন বত্রিশটা মিসড কল 💔\n" + TITLE + " | পর্ব ২/৩\n\n"
  "প্রবাসে সবচেয়ে ভারী জিনিস ইট না, না-ফেরার কষ্ট।\n\n"
  "শেষ পর্ব কাল রাত ৯টায়। ফলো করে রাখুন 🔔\n"
  "💬 প্রবাসে থাকতে কোন খবরটা আপনাকে সবচেয়ে বেশি ভেঙেছে? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="মায়ের জানাজা দেখল ভিডিও কলে 😢 | মিতুর আব্বা 2 | Bangla Cartoon #shorts")

# ---------------- PART 3 ----------------
L3 = [
 ("narrator", "[softly] মেয়েকে কথা দিয়েছিলাম, রেজাল্টের দিন পাশে থাকব। অথচ সেদিন বিশ তলা থেকে নেমে দেখি, বত্রিশটা মিসড কল।"),
 ("aziz", "শেফালি, কী হইছে? মিতু ঠিক আছে তো?"),
 ("narrator", "ওপাশে শেফালি কাঁদছিল। তারপর মিতু ফোনটা কেড়ে নিল।"),
 ("narrator", "[happy] মিতু চিৎকার করে বলল, আব্বা, জিপিএ ফাইভ পাইছি! স্কুলে আমার নাম ডাকছে!"),
 ("aziz", "[crying] আলহামদুলিল্লাহ! মা রে, আমি তো কথা রাখতে পারলাম না। তোর পাশে থাকার কথা ছিল।"),
 ("narrator", "সেদিন সাইটের সবাইকে মিষ্টি খাওয়ালাম। কিন্তু রাতে কন্টেইনারের অন্ধকারে মিতুর আঁকা সেই পুরনো ছবিটা বের করলাম।"),
 ("narrator", "সাত বছর। মেয়েটা বড় হয়ে গেছে ফোনের পর্দায়। ছেলেটা ফোনে আব্বা ডাকতে লজ্জা পায়। আমি ঠিক করলাম, এবার ফিরব।"),
 ("aziz", "সেলিম ভাই, দেনা সব শোধ। জমানো তিন লাখ টাকা আছে। গ্রামে একটা মুদি দোকান দেব। আর না।"),
 ("narrator", "ডিসেম্বরে কুয়ালালামপুর থেকে ঢাকা। মহাখালী থেকে কিশোরগঞ্জের বাস। তারপর সিএনজিতে গ্রামের কাঁচা রাস্তা।"),
 ("narrator", "বাড়ির গেটে মিতু দাঁড়িয়ে। ষোলো বছরের মেয়ে, হাতে একটা কাগজ। পাশে রাফি, আর শেফালি আঁচলে মুখ ঢেকে।"),
 ("aziz", "[emotional] মিতু… আমার মা।"),
 ("narrator", "মিতু কাগজটা খুলে দেখাল। নতুন একটা ছবি। এবার আকাশে কোনো বিমান নেই। উঠানে আমরা চারজন, হাত ধরে।"),
 ("narrator", "মিতু বলল, আব্বা, রেজাল্টের দিন না হোক, আজ তো তুমি আছ। এবার আর কোথাও যাইও না।"),
 ("aziz", "[crying] আর যাব না মা। এখন থেকে প্রতিটা দিন তোদের পাশে।"),
 ("narrator", "দুই মাস পর বাজারে ছোট্ট একটা মুদি দোকান খুললাম। দিনে বিক্রি সাত-আট হাজার টাকা। বিকেলে কলেজ থেকে ফিরে মিতু হিসাবের খাতা লেখে।"),
 ("narrator", "[softly] প্রবাসী ভাই, আপনার ঘামেই চলে একটা সংসার, একটা স্বপ্ন। কিন্তু মনে রাখবেন, ঘরের মানুষগুলো টাকার চেয়েও বেশি চায় আপনাকে।"),
 ("narrator", "কমেন্টে লিখুন, আপনি কত বছর বাড়ি যাননি? আর কার জন্য সবচেয়ে বেশি মন কাঁদে?"),
]
SH3 = [
 S(1, "village", "dusk", [C("aziz", 380, 1.05, "cry", bag=True, **M), C("mitu", 700, 0.85, "cry", flip=True, **M)], tint_note=None),
 S(1, "site", "dusk", [C("aziz", 560, 1.2, "worried", prop="phone", outfit="work", **M)], at="অথচ সেদিন", zoom=CLOSE),
 S(2, "site", "dusk", [C("aziz", 560, 1.25, "worried", prop="phone", outfit="work")], zoom=CLOSE, inset={"c": "shefali", "face": "cry", "label": "শেফালি"}),
 S(3, "village", "day", [C("shefali", 380, 1.0, "cry", prop="phone", **M), C("mitu", 680, 0.9, "happy", flip=True, **M)]),
 S(4, "village", "day", [C("mitu", 540, 1.15, "happy", prop="phone", **M)], zoom=CLOSE, fx="petals"),
 S(4, "site", "dusk", [C("aziz", 560, 1.2, "happy", prop="phone", outfit="work", **M)], at="স্কুলে আমার", inset={"c": "mitu", "face": "happy", "video": True, "label": "মিতু"}),
 S(5, "site", "dusk", [C("aziz", 560, 1.25, "cry", prop="phone", outfit="work")], zoom=(1.06, 1.16), inset={"c": "mitu", "face": "smile", "video": True, "label": "মিতু"}),
 S(6, "camp", "day", [C("aziz", 340, 1.05, "smile", prop="box", outfit="work", **M), C("selim", 740, 1.0, "happy", flip=True, outfit="work", **M)]),
 S(6, "camp", "night", [C("aziz", 560, 1.2, "sad", prop="photo", outfit="work", **M)], at="কিন্তু রাতে", zoom=CLOSE),
 S(7, "village", "sepia", [C("mitu", 540, 0.85, "sad", prop="photo", **M)]),
 S(7, "camp_window", "night", [C("aziz", 540, 1.2, "sad", outfit="work", **M)], at="ছেলেটা ফোনে", zoom=CLOSE),
 S(7, "camp_window", "dusk", [C("aziz", 540, 1.15, "smile", outfit="work", **M)], at="আমি ঠিক"),
 S(8, "camp", "day", [C("aziz", 340, 1.1, "smile"), C("selim", 760, 1.05, "sad", flip=True, **M)]),
 S(9, "airport_arr", "day", [C("aziz", [280, 620], 1.05, "smile", pose="walk", bag=True, **M)]),
 S(9, "street", "day", [C("aziz", [300, 600], 1.05, "smile", pose="walk", bag=True, **M)], at="মহাখালী"),
 S(9, "road", "day", [C("aziz", [300, 640], 1.05, "happy", pose="walk", bag=True, **M)], at="তারপর সিএনজিতে"),
 S(10, "village", "day", [C("mitu", 300, 1.0, "smile", prop="photo", **M), C("kid", 520, 0.75, "smile", **M), C("shefali", 780, 1.0, "cry", flip=True, **M)]),
 S(11, "village", "day", [C("aziz", 540, 1.25, "cry", bag=True)], zoom=(1.06, 1.16)),
 S(12, "village", "day", [C("mitu", 540, 1.15, "cry", prop="photo", **M)], zoom=CLOSE),
 S(12, "village", "day", [C("aziz", 300, 1.0, "smile", **M), C("shefali", 480, 1.0, "smile", **M), C("mitu", 660, 0.9, "smile", **M), C("kid", 820, 0.72, "happy", **M)], at="উঠানে আমরা", fx="petals"),
 S(13, "village", "day", [C("mitu", 540, 1.2, "cry", **M)], zoom=CLOSE),
 S(13, "village", "day", [C("aziz", 400, 1.1, "cry", **M), C("mitu", 700, 0.9, "cry", flip=True, **M)], at="এবার আর"),
 S(14, "village", "dusk", [C("aziz", 400, 1.15, "cry"), C("mitu", 700, 0.92, "smile", flip=True, **M)], zoom=CLOSE),
 S(15, "shop", "day", [C("aziz", 540, 1.05, "smile", prop="cash", **M)], sign="আজিজ স্টোর"),
 S(15, "shop", "dusk", [C("aziz", 380, 1.0, "smile", **M), C("mitu", 680, 0.9, "smile", flip=True, prop="book", **M)], at="বিকেলে", sign="আজিজ স্টোর"),
 S(16, "village_river", "dusk", [C("aziz", 540, 1.1, "smile", **M)]),
 S(16, "village", "dusk", [C("aziz", 300, 1.0, "smile", **M), C("shefali", 480, 1.0, "smile", **M), C("mitu", 660, 0.9, "happy", **M), C("kid", 820, 0.72, "happy", **M)], at="কিন্তু মনে"),
 S(17, "village_river", "dusk", [C("aziz", 420, 1.0, "smile", **M), C("mitu", 680, 0.9, "smile", flip=True, **M)], zoom=(1.0, 1.1)),
]
for s in SH3: s.pop("tint_note", None)
for s in SH1:
    if s.get("fx") is None: s.pop("fx", None)
P[3] = dict(lines=L3, shots=SH3,
 caption_ig=("সাত বছর পর বাবা ফিরল… গেটে দাঁড়িয়ে মেয়ে ❤️\n" + TITLE + " | পর্ব ৩/৩ (শেষ)\n\n"
  "রেজাল্টের দিন পাশে থাকতে পারেনি আব্বা। কিন্তু মিতু রেখেছিল নতুন একটা ছবি।\n\n"
  "ঘরের মানুষগুলো টাকার চেয়েও বেশি চায় আপনাকে।\n"
  "💬 আপনি কত বছর বাড়ি যাননি? কার জন্য সবচেয়ে বেশি মন কাঁদে? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="সাত বছর পর বাড়ি ফিরল বাবা 😢 | মিতুর আব্বা 3 | Bangla Cartoon #shorts")

for n, p in P.items():
    lines = [{"id": i + 1, "who": w, "text": t} for i, (w, t) in enumerate(p["lines"])]
    ytcap = p["caption_ig"].split(FOLLOW)[0].rstrip() + "\nচ্যানেলটি সাবস্ক্রাইব করে রাখুন 🔔\n\n" + YTTAGS
    ep = {"story_id": 4, "part": n, "parts_total": 3, "series": "দূর পরবাসে", "title": TITLE, "timeline_note": TL,
          "chars": CHARS, "cast": CAST, "lines": lines, "shots": p["shots"], "caption_ig": p["caption_ig"],
          "caption_yt": ytcap, "yt_title": p["yt"],
          "note": "Single voice (eM84FpDatw6DWP4RF1iB) by scheduled-task rule: Aziz narrates in first person; others' words are reported."}
    json.dump(ep, open(f"cartoon/s4p{n}.json", "w"), ensure_ascii=False, indent=1)
    print(n, len(lines), "lines", sum(len(t) for _, t in p["lines"]), "chars", len(p["shots"]), "shots")
