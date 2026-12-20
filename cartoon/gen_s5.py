# Generates cartoon/s5p1..3.json (story 5 "মায়ের সেমাই", probashi2 track, Saudi Arabia, core: mother + Eid abroad).
# Run once; afterwards edit the JSON files.
import json
V = "eM84FpDatw6DWP4RF1iB"  # scheduled task allows only this Bangla narrator voice: the hero Kamrul tells his own story
TITLE = "মায়ের সেমাই"
TL = ("Kamrul born 1999, Ullapara, Sirajganj. Father died 2015 (Kamrul 16). Mother Josna (b.1975) raised him stitching "
      "kantha. Kamrul works in a handloom factory, 9,000 tk/month. Jan 2023 marries Nupur (b.2002). Mar 2023 dalal offers "
      "Saudi Arabia 'cleaning company', 1,500 riyal/month; cost 5,00,000 tk = mother's 20 decimal land sold 2,50,000 + NGO "
      "loan 1,50,000 (weekly kisti) + father-in-law 1,00,000. Leaves early May 2023 (less than 4 months after the wedding); "
      "mother gives a small kantha she stitched. Riyadh: real salary 1,000 riyal, cleaning at a construction camp, room of "
      "10, akama delayed 3 months. Roommate Mokbul chacha (55, 15 years in Saudi). Eid ul-Adha late June 2023 (~6 weeks "
      "after arrival, no salary yet): video call, mother keeps a covered plate of semai and has not eaten; she promises to "
      "keep semai every Eid until he returns. Dec 2023: mother falls in the yard (dizziness). "
      "P2: Sirajganj sadar hospital, high blood pressure, 10 days, 35,000 tk; salary 2 months late; Mokbul lends 1,000 riyal "
      "saved for his daughter's wedding. Leave refused (no leave before 2 years, passport with company). Night overtime, "
      "Fridays learns driving from Mokbul; 2024 Saudi licence, company pickup driver, 1,800 riyal. Eid ul-Adha June 2024: "
      "cooks semai in camp kitchen, mother holds a spoon to the phone screen. Early 2025 last NGO kisti, father-in-law and "
      "Mokbul repaid, gold nose pin for Mokbul's daughter's wedding. May 2025 two years done: 2-month leave, flight the day "
      "before Eid ul-Adha (early June 2025); tells only Nupur. Night before flight Nupur calls, voice shaking. "
      "P3: mother has fever and says she will not make semai this year (it always goes cold). Riyadh -> Dhaka -> bus to "
      "Sirajganj -> CNG to Ullapara, arrives late on Eid eve; mother on the verandah with a hurricane lamp and the covered "
      "plate anyway (4 Eids missed). Eid morning prayer; mother in the new saree. Decides not to go back: 2,20,000 tk "
      "savings buys a used CNG auto-rickshaw (2,10,000); earns 1,000-1,200 tk/day; mother waits on the verandah only a few "
      "hours now.")
CHARS = {
 "kamrul": {"type": "m", "skin": "#A0694A", "hair": "#16110d", "shirt": "#0F766E", "shirt2": "#115E59", "low": "#334155",
            "hairStyle": "young"},
 "josna": {"type": "f", "skin": "#A36F4A", "hair": "#D1D5DB", "saree": "#FEF3C7", "border": "#15803D", "blouse": "#E7E5E4",
           "cover": True, "age": True},
 "nupur": {"type": "f", "skin": "#B9825A", "hair": "#1a120c", "saree": "#DB2777", "border": "#FDE68A", "blouse": "#9D174D", "cover": True},
 "mokbul": {"type": "m", "skin": "#8A5A3B", "hair": "#9CA3AF", "shirt": "#E5E7EB", "shirt2": "#CBD5E1", "low": "#475569",
            "hairStyle": "short", "beard": True, "age": True, "tupi": "#F8FAFC"},
}
CAST = {"narrator": {"name": "", "voice": V}, "kamrul": {"name": "কামরুল", "voice": V, "color": "#0F766E"}}
FICTION = "(গল্পটি কাল্পনিক, কিন্তু অনেক মানুষের বাস্তব জীবনের ছায়া। চরিত্রের কণ্ঠ AI দিয়ে তৈরি।)"
FOLLOW = "👉 ফলো করুন @mdhasibdeveloper, প্রতিদিন নতুন গল্প।"
TAGS = "#প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #দূর_পরবাসে #banglacartoon #probashi #emotionalstory #saudiarabia"
YTTAGS = "#প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #banglacartoon #probashi #saudiarabia #shorts"

def C(c, x, s=1.0, face="neutral", **k):
    d = {"c": c, "x": x, "s": s, "face": face}; d.update(k); return d
def S(line, bg, tint, chars, zoom=(1.0, 1.06), at=None, **k):
    d = {"line": line}
    if at: d["at"] = at
    d.update({"bg": bg, "tint": tint, "zoom": list(zoom), "chars": chars}); d.update(k); return d
M = dict(mute=True)
W = dict(outfit="work")
CLOSE = (1.04, 1.12)
TIGHT = (1.06, 1.16)

P = {}
# ---------------- PART 1 ----------------
L1 = [
 ("narrator", "[softly] প্রবাসী ভাই, এই গল্পটা শুধু আপনার জন্য। আমার নাম কামরুল। সিরাজগঞ্জের উল্লাপাড়ায় আমার বাড়ি।"),
 ("narrator", "আমার ষোলো বছর বয়সে আব্বা মারা যান। তারপর আম্মা কাঁথা সেলাই করে আমাকে বড় করেছেন। আমি তাঁতের কারখানায় কাজ করি, মাসে নয় হাজার টাকা।"),
 ("narrator", "দুই হাজার তেইশের জানুয়ারিতে বিয়ে করলাম। বউ নূপুর। মার্চে দালাল এসে বলল, সৌদি আরবে ক্লিনিং কোম্পানি, মাসে দেড় হাজার রিয়াল।"),
 ("kamrul", "আম্মা, খরচ পাঁচ লাখ টাকা। জমিটুকু বেচলে আড়াই লাখ। এনজিও থেকে দেড় লাখ, আর নূপুরের আব্বা দেবেন এক লাখ।"),
 ("narrator", "আম্মা অনেকক্ষণ চুপ করে রইলেন। তারপর বললেন, যা বাবা, আল্লাহ ভরসা। শুধু ঈদে ঈদে ফোন দিস।"),
 ("narrator", "মে মাসের এক ভোরে বাড়ি ছাড়লাম। বিয়ের চার মাসও হয়নি। আম্মা আঁচলের নিচ থেকে একটা ছোট কাঁথা বের করে দিলেন, নিজের হাতে সেলাই করা।"),
 ("kamrul", "[emotional] আম্মা, কাঁদো ক্যান? দুই বছর পর ঈদে আসব। তোমার হাতের সেমাই খাব।"),
 ("narrator", "রিয়াদে পৌঁছে বুঝলাম, দালাল মিথ্যা বলেছিল। বেতন দেড় হাজার না, এক হাজার রিয়াল। কাজ এক কনস্ট্রাকশন ক্যাম্পে ঝাড়ু আর টয়লেট পরিষ্কার।"),
 ("narrator", "দশজনের এক ঘরে থাকি। তিন মাস আকামা হলো না। রুমমেট মকবুল চাচা, পনেরো বছর ধরে সৌদিতে। তিনি বললেন, ধৈর্য ধরো বাবা, প্রথম বছরটা সবাইকে কাঁদায়।"),
 ("narrator", "ছয় সপ্তাহ পর এল কোরবানির ঈদ। প্রবাসে আমার প্রথম ঈদ। পকেটে তখনও প্রথম বেতন আসেনি।"),
 ("kamrul", "[emotional] আম্মা, ঈদ মোবারক। আমি ভালো আছি। সকালে অনেক ভালো খাইছি।"),
 ("narrator", "মিথ্যা বললাম। সেদিন দুপুরে খেয়েছিলাম শুকনো রুটি আর এক কাপ চা।"),
 ("narrator", "ভিডিও কলে দেখলাম, আম্মার সামনে একটা থালা, ঢাকনা দেওয়া। নূপুর বলল, আম্মা সকাল থেকে কিছু খাননি। বলছেন, ছেলে না খেলে আমি খাই কেমনে।"),
 ("kamrul", "[crying] আম্মা, আমার কসম লাগে, তুমি খাও। আমার ভাগের সেমাইটা রেখে দিও।"),
 ("narrator", "আম্মা হাসলেন। বললেন, প্রতি ঈদে রাখব বাবা, যতদিন না তুই ফিরিস।"),
 ("narrator", "ছয় মাস পর, ডিসেম্বরের এক রাতে কাজ শেষে ফোন হাতে নিয়ে দেখি, নূপুরের নয়টা মিসড কল।"),
 ("narrator", "[sad] কল ব্যাক করতেই নূপুর কেঁদে বলল, আম্মা উঠানে পড়ে গেছেন। পরের পর্ব কাল দুপুর একটায়। ফলো করে রাখুন।"),
]
SH1 = [
 S(1, "village_river", "dusk", [C("kamrul", 540, 1.1, "sad", **M)]),
 S(1, "village", "day", [C("kamrul", 540, 1.05, "neutral", **M)], at="সিরাজগঞ্জের"),
 S(2, "village", "sepia", [C("josna", 540, 1.05, "sad", pose="sit", **M)]),
 S(2, "village", "day", [C("josna", 380, 1.0, "smile", **M), C("kamrul", 700, 1.05, "smile", flip=True, **M)], at="তারপর আম্মা"),
 S(2, "factory", "day", [C("kamrul", [320, 620], 1.05, "tired", pose="walk", **M)], at="আমি তাঁতের"),
 S(3, "wedding", "day", [C("kamrul", 400, 1.05, "happy", outfit="groom", **M), C("nupur", 680, 1.0, "smile", outfit="bride", flip=True, **M)], fx="petals"),
 S(3, "teastall", "day", [C("dalal", 320, 1.1, "smile", prop="file", **M), C("kamrul", 780, 1.05, "worried", flip=True, **M)], at="মার্চে দালাল"),
 S(4, "room", "night", [C("kamrul", 340, 1.05, "worried"), C("josna", 740, 1.0, "sad", flip=True, **M)]),
 S(4, "room", "night", [C("kamrul", 540, 1.2, "worried", prop="cash")], zoom=CLOSE, at="এনজিও থেকে"),
 S(5, "room", "night", [C("josna", 540, 1.2, "sad", **M)], zoom=CLOSE),
 S(5, "room", "night", [C("josna", 380, 1.05, "smile", **M), C("kamrul", 720, 1.05, "sad", flip=True, **M)], at="তারপর বললেন"),
 S(6, "village", "dusk", [C("kamrul", [260, 520], 1.05, "sad", pose="walk", bag=True, **M)]),
 S(6, "village", "dusk", [C("josna", 400, 1.05, "cry", prop="box", **M), C("kamrul", 720, 1.05, "sad", flip=True, bag=True, **M)], zoom=CLOSE, at="আম্মা আঁচলের"),
 S(7, "village", "dusk", [C("kamrul", 380, 1.15, "cry", bag=True), C("josna", 720, 1.05, "cry", flip=True, **M)], zoom=CLOSE),
 S(7, "village", "dusk", [C("josna", 540, 1.25, "cry", **M)], zoom=TIGHT, at="তোমার হাতের"),
 S(8, "airport_arr", "hot", [C("kamrul", [300, 620], 1.05, "worried", pose="walk", bag=True, **M)]),
 S(8, "payoffice", "day", [C("foreman", 320, 1.1, "stern", prop="file", **M), C("kamrul", 780, 1.05, "worried", flip=True, **W, **M)], at="বেতন দেড়"),
 S(8, "site", "hot", [C("kamrul", [320, 600], 1.05, "tired", pose="walk", prop="wipe", **W, **M)], fx="dust", at="কাজ এক"),
 S(9, "camp", "night", [C("kamrul", 380, 1.0, "tired", pose="sit", **W, **M), C("mokbul", 720, 1.05, "neutral", flip=True, **W, **M)]),
 S(9, "camp", "night", [C("mokbul", 540, 1.2, "smile", **W, **M)], zoom=CLOSE, at="তিনি বললেন"),
 S(10, "camp", "day", [C("kamrul", 380, 1.0, "sad", **W, **M), C("mokbul", 720, 1.0, "smile", flip=True, prop="pray", **M)]),
 S(11, "camp", "day", [C("kamrul", 560, 1.2, "smile", prop="phone", **W)], zoom=CLOSE, inset={"c": "josna", "face": "smile", "video": True, "label": "আম্মা"}),
 S(12, "camp", "day", [C("kamrul", 540, 1.15, "sad", pose="sit", prop="cup", **W, **M)], zoom=CLOSE),
 S(13, "village", "day", [C("josna", 540, 1.05, "sad", pose="sit", prop="plate", **M)], zoom=CLOSE),
 S(13, "village", "day", [C("nupur", 380, 1.0, "sad", prop="phone", **M), C("josna", 700, 1.0, "sad", pose="sit", prop="plate", flip=True, **M)], at="নূপুর বলল"),
 S(14, "camp", "day", [C("kamrul", 560, 1.25, "cry", prop="phone", **W)], zoom=TIGHT, inset={"c": "josna", "face": "sad", "video": True, "label": "আম্মা"}),
 S(15, "village", "day", [C("josna", 540, 1.2, "smile", pose="sit", prop="plate", **M)], zoom=CLOSE),
 S(15, "camp_window", "night", [C("kamrul", 540, 1.2, "cry", **W, **M)], zoom=CLOSE, at="যতদিন না"),
 S(16, "camp", "night", [C("kamrul", [320, 560], 1.05, "tired", pose="walk", **W, **M)]),
 S(16, "camp", "night", [C("kamrul", 560, 1.2, "worried", prop="phone", **W, **M)], zoom=CLOSE, at="নূপুরের নয়টা"),
 S(17, "camp", "night", [C("kamrul", 560, 1.25, "cry", prop="phone", **W, **M)], zoom=TIGHT, inset={"c": "nupur", "face": "cry", "label": "নূপুর"}),
 S(17, "camp_window", "night", [C("kamrul", 540, 1.1, "sad", **W, **M)], at="পরের পর্ব"),
]
P[1] = dict(lines=L1, shots=SH1,
 caption_ig=("প্রবাসে প্রথম ঈদ… আর মায়ের সামনে ঢাকা দেওয়া এক থালা সেমাই 💔\n" + TITLE + " | পর্ব ১/৩\n\n"
  "ছেলে না খেলে মা খায় কেমনে? রিয়াদের ক্যাম্প থেকে উল্লাপাড়ার উঠান, এক ভিডিও কলের গল্প।\n\n"
  "পরের পর্ব কাল দুপুর ১টায়। ফলো করে রাখুন 🔔\n"
  "💬 প্রবাসে আপনার প্রথম ঈদটা কেমন কেটেছিল? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="প্রবাসে প্রথম ঈদ, মা সেমাই ঢেকে বসে আছে 😢 | মায়ের সেমাই 1 | Bangla Cartoon #shorts")

# ---------------- PART 2 ----------------
L2 = [
 ("narrator", "[softly] আগের পর্বে, রিয়াদে আমার প্রথম ঈদে আম্মা সেমাই ঢেকে বসে ছিলেন। তারপর এক রাতে খবর এল, আম্মা উঠানে পড়ে গেছেন।"),
 ("kamrul", "নূপুর, আম্মারে এখনই সিরাজগঞ্জ সদর হাসপাতালে নাও। টাকার চিন্তা কইরো না।"),
 ("narrator", "কিন্তু টাকার চিন্তা তো আমারই। বেতন তখন দুই মাস বাকি। ডাক্তার বললেন, প্রেশার অনেক বেশি, ভর্তি রাখতে হবে। খরচ পঁয়ত্রিশ হাজার টাকা।"),
 ("narrator", "সেই রাতে মকবুল চাচা নিজের ব্যাগের ভেতর থেকে এক হাজার রিয়াল বের করে আমার হাতে দিলেন।"),
 ("kamrul", "[crying] চাচা, এই টাকা তো আপনার মেয়ের বিয়ের জন্য জমানো।"),
 ("narrator", "চাচা বললেন, মায়ের চেয়ে বড় কিছু নাই বাবা। আমার মা আমাকে না দেখেই চলে গেছেন। তুই তোর মাকে ধরে রাখ।"),
 ("narrator", "দশ দিন পর আম্মা বাড়ি ফিরলেন। ফোনে খুব আস্তে বললেন, বাবা, আমি ঠিক আছি। তুই ঠিকমতো খাস তো?"),
 ("narrator", "আমি ছুটি চাইলাম। ফোরম্যান বললেন, দুই বছরের আগে ছুটি নাই। পাসপোর্টও কোম্পানির কাছে।"),
 ("narrator", "তাই ঠিক করলাম, কাজ শিখব। রাতে ওভারটাইম, শুক্রবারে মকবুল চাচার কাছে গাড়ি চালানো শেখা। দুই হাজার চব্বিশে লাইসেন্স পেলাম। কোম্পানির পিকআপ চালাই, বেতন আঠারোশো রিয়াল।"),
 ("narrator", "সেই বছরের কোরবানির ঈদে ক্যাম্পের রান্নাঘরে চাচা আর আমি নিজেরাই সেমাই রাঁধলাম। চিনি বেশি, দুধ কম।"),
 ("kamrul", "[happy] আম্মা দেখো, তোমার ছেলে সেমাই রাঁধছে! খাইতে অবশ্য তোমার মতো হয় নাই।"),
 ("narrator", "আম্মা হাসতে হাসতে কেঁদে ফেললেন। নিজের থালা থেকে এক চামচ সেমাই তুলে ফোনের পর্দার দিকে ধরলেন। বললেন, নে বাবা, খা।"),
 ("narrator", "সেই রাতে ক্যাম্পের জানালার পাশে বসে অনেকক্ষণ কাঁদলাম। দশজনের ঘরে কাঁদারও একটা নিয়ম আছে। শব্দ করা যায় না।"),
 ("narrator", "দুই হাজার পঁচিশের শুরুতে এনজিওর শেষ কিস্তি দিলাম। শ্বশুরের টাকা, চাচার টাকাও ফেরত দিলাম। চাচার মেয়ের বিয়েতে পাঠালাম একটা সোনার নাকফুল।"),
 ("narrator", "মে মাসে দুই বছর পূর্ণ হলো। ফোরম্যান একটা কাগজ হাতে দিলেন। দুই মাসের ছুটি মঞ্জুর। ঈদের আগের দিন ফ্লাইট।"),
 ("kamrul", "[whispers] নূপুর, আম্মারে কিছু বলবা না। এবার ঈদে আমি নিজে গিয়ে সেমাই খাব।"),
 ("narrator", "[sad] কিন্তু ফ্লাইটের আগের রাতে নূপুরের ফোন এল। গলাটা কাঁপছিল। শেষ পর্ব কাল দুপুর একটায়। ফলো করে রাখুন।"),
]
SH2 = [
 S(1, "village", "sepia", [C("josna", 540, 1.05, "sad", pose="sit", prop="plate", **M)]),
 S(1, "village", "dusk", [C("josna", 540, 1.0, "sad", pose="lie", **M)], at="তারপর এক"),
 S(2, "camp", "night", [C("kamrul", 560, 1.25, "cry", prop="phone", **W)], zoom=CLOSE, inset={"c": "nupur", "face": "cry", "label": "নূপুর"}),
 S(3, "camp_window", "night", [C("kamrul", 540, 1.15, "worried", prop="headhold", **W, **M)], zoom=CLOSE),
 S(3, "hospital", "day", [C("josna", 540, 1.0, "tired", pose="lie", **M), C("nupur", 820, 1.0, "worried", flip=True, **M)], at="ডাক্তার বললেন"),
 S(4, "camp", "night", [C("kamrul", 360, 1.05, "sad", pose="sit", **W, **M), C("mokbul", 720, 1.05, "neutral", prop="cash", flip=True, **W, **M)]),
 S(5, "camp", "night", [C("kamrul", 380, 1.15, "cry", **W), C("mokbul", 720, 1.1, "sad", flip=True, prop="cash", **W, **M)], zoom=CLOSE),
 S(6, "camp", "night", [C("mokbul", 540, 1.25, "sad", **W, **M)], zoom=CLOSE),
 S(6, "camp", "night", [C("kamrul", 380, 1.1, "cry", prop="cash", **W, **M), C("mokbul", 720, 1.1, "smile", flip=True, **W, **M)], at="তুই তোর"),
 S(7, "village", "day", [C("nupur", 360, 1.0, "smile", **M), C("josna", 680, 1.0, "tired", pose="walk", flip=True, **M)]),
 S(7, "village", "day", [C("josna", 540, 1.2, "smile", prop="phone", **M)], zoom=CLOSE, at="ফোনে খুব"),
 S(8, "office", "day", [C("foreman", 320, 1.1, "stern", prop="file", **M), C("kamrul", 780, 1.05, "worried", flip=True, **W, **M)]),
 S(8, "office", "day", [C("kamrul", 540, 1.2, "sad", **W, **M)], zoom=CLOSE, at="পাসপোর্টও"),
 S(9, "site", "night", [C("kamrul", [300, 600], 1.05, "tired", pose="walk", prop="wipe", **W, **M)]),
 S(9, "street", "day", [C("mokbul", 360, 1.05, "smile", **W, **M), C("kamrul", 720, 1.05, "happy", flip=True, prop="file", **W, **M)], at="শুক্রবারে"),
 S(9, "street", "hot", [C("kamrul", [320, 620], 1.1, "smile", pose="walk", **W, **M)], at="কোম্পানির পিকআপ"),
 S(10, "kitchen", "day", [C("kamrul", 380, 1.05, "happy", prop="plate", **W, **M), C("mokbul", 720, 1.05, "happy", flip=True, **W, **M)]),
 S(11, "kitchen", "day", [C("kamrul", 560, 1.2, "happy", prop="phone", **W)], zoom=CLOSE, inset={"c": "josna", "face": "happy", "video": True, "label": "আম্মা"}),
 S(12, "village", "day", [C("josna", 540, 1.2, "cry", pose="sit", prop="plate", **M)], zoom=CLOSE),
 S(12, "kitchen", "day", [C("kamrul", 560, 1.25, "cry", prop="phone", **W, **M)], zoom=TIGHT, inset={"c": "josna", "face": "smile", "video": True, "label": "আম্মা"}, at="বললেন, নে"),
 S(13, "camp_window", "night", [C("kamrul", 540, 1.2, "cry", pose="sit", **W, **M)], zoom=CLOSE),
 S(13, "camp", "night", [C("kamrul", 540, 1.0, "sad", pose="lie", **W, **M)], at="দশজনের ঘরে"),
 S(14, "bank", "day", [C("nupur", 540, 1.05, "smile", prop="cash", **M)]),
 S(14, "camp", "day", [C("kamrul", 380, 1.05, "smile", prop="cash", **W, **M), C("mokbul", 720, 1.05, "happy", flip=True, **W, **M)], at="শ্বশুরের টাকা"),
 S(15, "office", "day", [C("foreman", 320, 1.1, "smile", prop="file", **M), C("kamrul", 780, 1.05, "happy", flip=True, **W, **M)]),
 S(15, "camp", "day", [C("kamrul", 540, 1.2, "happy", prop="file", **W, **M)], zoom=CLOSE, at="দুই মাসের"),
 S(16, "camp", "night", [C("kamrul", 560, 1.2, "smile", prop="phone", bag=True)], zoom=CLOSE, inset={"c": "nupur", "face": "happy", "label": "নূপুর"}),
 S(17, "camp", "night", [C("kamrul", 560, 1.25, "worried", prop="phone", bag=True, **M)], zoom=TIGHT, inset={"c": "nupur", "face": "cry", "label": "নূপুর"}),
 S(17, "camp_window", "night", [C("kamrul", 540, 1.1, "worried", **M)], at="শেষ পর্ব"),
]
P[2] = dict(lines=L2, shots=SH2,
 caption_ig=("ক্যাম্পের রান্নাঘরে ছেলের সেমাই… আর ফোনের পর্দায় মায়ের তুলে ধরা চামচ 💔\n" + TITLE + " | পর্ব ২/৩\n\n"
  "দশজনের ঘরে কাঁদারও একটা নিয়ম আছে, শব্দ করা যায় না।\n\n"
  "শেষ পর্ব কাল দুপুর ১টায়। ফলো করে রাখুন 🔔\n"
  "💬 প্রবাসে কে আপনার পাশে দাঁড়িয়েছিল আপনজনের মতো? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="মা ফোনের পর্দায় সেমাই তুলে ধরল 😢 | মায়ের সেমাই 2 | Bangla Cartoon #shorts")

# ---------------- PART 3 ----------------
L3 = [
 ("narrator", "[softly] আগের পর্বে, দুই বছর পর ছুটি পেলাম। আম্মাকে চমকে দেব বলে কিছু জানাইনি। কিন্তু ফ্লাইটের আগের রাতে নূপুরের ফোন এল।"),
 ("narrator", "নূপুর বলল, আম্মার আবার জ্বর। আর আম্মা বলছেন, এবার আর সেমাই রাঁধবেন না। প্রতি ঈদে রাখেন, প্রতিবার ঠান্ডা হয়ে যায়।"),
 ("kamrul", "[crying] নূপুর, আম্মারে বলো রাঁধতে হবে না। এবার আমি নিজে রেঁধে খাওয়াব।"),
 ("narrator", "রিয়াদ থেকে ঢাকা। বিমানে সারা পথ ঘুম আসেনি। ব্যাগে আম্মার জন্য একটা নতুন শাড়ি, আর সেই পুরনো কাঁথাটা।"),
 ("narrator", "ঢাকা থেকে বাসে সিরাজগঞ্জ, তারপর সিএনজিতে উল্লাপাড়া। ঈদের আগের রাত। উঠানে উঠানে কোরবানির গরু, বাচ্চাদের হইচই।"),
 ("narrator", "বাড়িতে ঢুকে দেখি, বারান্দায় হারিকেন জ্বলছে। আম্মা একা বসে আছেন। সামনে সেই থালা, ঢাকনা দেওয়া।"),
 ("kamrul", "[emotional] আম্মা… ও আম্মা।"),
 ("narrator", "আম্মা প্রথমে চিনতে পারলেন না। তারপর উঠে এসে দুই হাতে আমার মুখটা ধরলেন। কিছু বললেন না। শুধু কাঁদলেন।"),
 ("narrator", "নূপুর পেছন থেকে বলল, আম্মা বলেছিলেন রাঁধবেন না। অথচ বিকেল থেকে চুলার পাশে বসে ছিলেন।"),
 ("kamrul", "[crying] আম্মা, এবার সেমাই ঠান্ডা হয় নাই। দেখো, আমি আসছি।"),
 ("narrator", "সেই রাতে বারান্দায় বসে আম্মার হাতে সেমাই খেলাম। দুই বছরের চারটা ঈদের সেমাই, এক রাতে।"),
 ("narrator", "ঈদের সকালে নামাজ থেকে ফিরে দেখি, আম্মা নতুন শাড়িটা পরে উঠানে দাঁড়িয়ে হাসছেন। দুই বছরে এই প্রথম।"),
 ("narrator", "ছুটি শেষ হওয়ার আগে ঠিক করলাম, আর ফিরব না। জমানো টাকায় একটা পুরনো সিএনজি কিনলাম, দুই লাখ দশ হাজার টাকা। সৌদিতে শেখা ড্রাইভিং এখন আমার রুটি-রুজি।"),
 ("narrator", "দিনে হাজার-বারোশো টাকা আয়। খুব বেশি না। কিন্তু প্রতি সন্ধ্যায় বাড়ি ফিরে দেখি, আম্মা বারান্দায় বসে আছেন। এবার অপেক্ষাটা মাত্র কয়েক ঘণ্টার।"),
 ("kamrul", "[happy] আম্মা, আজ কী রাঁধছ? সেমাই নাকি?"),
 ("narrator", "আম্মা হাসেন। বলেন, সেমাই তো ঈদের জিনিস। এখন তো তুই আছিস, রোজই ঈদ।"),
 ("narrator", "[softly] প্রবাসী ভাই, আজ কাজ শেষে একবার মাকে ফোন দিন। হয়তো তিনিও কোথাও একটা থালা ঢেকে বসে আছেন, আপনার জন্য।"),
 ("narrator", "কমেন্টে লিখুন, শেষ কবে মায়ের হাতের সেমাই খেয়েছেন? আর প্রবাসে কোন ঈদটা সবচেয়ে কষ্টের ছিল?"),
]
SH3 = [
 S(1, "office", "day", [C("kamrul", 540, 1.15, "happy", prop="file", **W, **M)], zoom=CLOSE),
 S(1, "camp", "night", [C("kamrul", 560, 1.2, "worried", prop="phone", bag=True, **M)], zoom=CLOSE, inset={"c": "nupur", "face": "cry", "label": "নূপুর"}, at="কিন্তু ফ্লাইটের"),
 S(2, "bedroom", "night", [C("josna", 540, 1.0, "tired", pose="lie", **M)]),
 S(2, "kitchen", "night", [C("josna", 540, 1.1, "sad", pose="sit", **M)], zoom=CLOSE, at="প্রতি ঈদে"),
 S(3, "camp", "night", [C("kamrul", 560, 1.25, "cry", prop="phone", bag=True)], zoom=TIGHT, inset={"c": "nupur", "face": "sad", "label": "নূপুর"}),
 S(4, "plane_seat", "night", [C("kamrul", 540, 1.1, "sad", **M)]),
 S(4, "plane_seat", "night", [C("kamrul", 540, 1.2, "smile", prop="box", **M)], zoom=CLOSE, at="ব্যাগে আম্মার"),
 S(5, "airport_arr", "day", [C("kamrul", [300, 640], 1.05, "happy", pose="walk", bag=True, **M)]),
 S(5, "road", "dusk", [C("kamrul", [280, 600], 1.05, "smile", pose="walk", bag=True, **M)], at="তারপর সিএনজিতে"),
 S(5, "village", "night", [C("kid", 380, 0.62, "happy", **M), C("w1", 700, 0.95, "happy", flip=True, **M)], at="উঠানে উঠানে"),
 S(6, "village", "night", [C("josna", 540, 1.05, "sad", pose="sit", prop="plate", **M)]),
 S(6, "village", "night", [C("josna", 540, 1.25, "sad", pose="sit", prop="plate", **M)], zoom=TIGHT, at="সামনে সেই"),
 S(7, "village", "night", [C("kamrul", 380, 1.15, "cry", bag=True), C("josna", 720, 1.05, "worried", pose="sit", flip=True, **M)], zoom=CLOSE),
 S(8, "village", "night", [C("josna", 540, 1.2, "worried", **M)], zoom=CLOSE),
 S(8, "village", "night", [C("kamrul", 440, 1.15, "cry", **M), C("josna", 640, 1.1, "cry", flip=True, **M)], zoom=TIGHT, at="তারপর উঠে"),
 S(9, "village", "night", [C("nupur", 380, 1.0, "cry", **M), C("kamrul", 620, 1.05, "cry", flip=True, **M), C("josna", 820, 1.0, "cry", flip=True, **M)]),
 S(9, "kitchen", "dusk", [C("josna", 540, 1.1, "sad", pose="sit", **M)], zoom=CLOSE, at="অথচ বিকেল"),
 S(10, "village", "night", [C("kamrul", 380, 1.2, "cry"), C("josna", 720, 1.1, "smile", flip=True, **M)], zoom=TIGHT),
 S(11, "village", "night", [C("josna", 380, 1.05, "smile", pose="sit", prop="plate", **M), C("kamrul", 720, 1.05, "happy", pose="sit", flip=True, **M)]),
 S(11, "village", "night", [C("kamrul", 540, 1.2, "cry", pose="sit", prop="plate", **M)], zoom=CLOSE, at="দুই বছরের"),
 S(12, "village", "day", [C("kamrul", [300, 560], 1.05, "happy", pose="walk", prop="pray", **M)]),
 S(12, "village", "day", [C("josna", 540, 1.15, "happy", **M)], zoom=CLOSE, fx="petals", at="আম্মা নতুন"),
 S(13, "market", "day", [C("kamrul", 540, 1.15, "happy", prop="cash", **M)], at="জমানো টাকায়"),
 S(13, "road", "day", [C("kamrul", [300, 640], 1.1, "smile", pose="walk", **M)], at="সৌদিতে শেখা"),
 S(14, "street", "hot", [C("kamrul", 540, 1.1, "tired", prop="cash", **M)]),
 S(14, "village", "dusk", [C("josna", 540, 1.1, "smile", pose="sit", **M)], zoom=CLOSE, at="কিন্তু প্রতি"),
 S(15, "village", "dusk", [C("kamrul", 380, 1.1, "happy"), C("josna", 720, 1.05, "smile", pose="sit", flip=True, **M)]),
 S(16, "village", "dusk", [C("josna", 540, 1.2, "happy", **M)], zoom=CLOSE),
 S(16, "village", "dusk", [C("kamrul", 380, 1.05, "happy", **M), C("josna", 620, 1.0, "happy", flip=True, **M), C("nupur", 840, 1.0, "smile", flip=True, **M)], at="এখন তো"),
 S(17, "camp_window", "night", [C("w2", 540, 1.1, "sad", prop="phone", **W, **M)]),
 S(17, "village", "night", [C("josna", 540, 1.1, "sad", pose="sit", prop="plate", **M)], zoom=CLOSE, at="হয়তো তিনিও"),
 S(18, "village", "dusk", [C("kamrul", 400, 1.05, "smile", **M), C("josna", 700, 1.0, "smile", flip=True, **M)]),
]
P[3] = dict(lines=L3, shots=SH3,
 caption_ig=("দুই বছর পর ঈদের আগের রাতে বাড়ি ফিরল ছেলে… বারান্দায় মা, সামনে ঢাকা দেওয়া থালা ❤️\n" + TITLE + " | পর্ব ৩/৩ (শেষ)\n\n"
  "চারটা ঈদের সেমাই, এক রাতে।\n\n"
  "প্রবাসী ভাই, আজ কাজ শেষে একবার মাকে ফোন দিন।\n"
  "💬 শেষ কবে মায়ের হাতের সেমাই খেয়েছেন? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="দুই বছর পর ঈদে মায়ের কাছে ফিরল ছেলে 😢 | মায়ের সেমাই 3 | Bangla Cartoon #shorts")

for n, p in P.items():
    lines = [{"id": i + 1, "who": w, "text": t} for i, (w, t) in enumerate(p["lines"])]
    ytcap = p["caption_ig"].split(FOLLOW)[0].rstrip() + "\nচ্যানেলটি সাবস্ক্রাইব করে রাখুন 🔔\n\n" + YTTAGS
    ep = {"story_id": 5, "part": n, "parts_total": 3, "series": "দূর পরবাসে", "title": TITLE, "timeline_note": TL,
          "chars": CHARS, "cast": CAST, "lines": lines, "shots": p["shots"], "caption_ig": p["caption_ig"],
          "caption_yt": ytcap, "yt_title": p["yt"],
          "note": "Single voice (eM84FpDatw6DWP4RF1iB) by scheduled-task rule: Kamrul narrates in first person; others' words are reported."}
    json.dump(ep, open(f"cartoon/s5p{n}.json", "w"), ensure_ascii=False, indent=1)
    print(n, len(lines), "lines", sum(len(t) for _, t in p["lines"]), "chars", len(p["shots"]), "shots")
