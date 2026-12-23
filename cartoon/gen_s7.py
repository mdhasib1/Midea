# Generates cartoon/s7p1..3.json (story 7 "ফোনের আব্বা", probashi2 track, UAE/Dubai, core: newborn child, father seen only on a phone).
# Run once; afterwards edit the JSON files (re-running overwrites gen/dur/env).
import json
V = "eM84FpDatw6DWP4RF1iB"  # scheduled task allows only this Bangla narrator voice: the hero Nayan tells his own story
TITLE = "ফোনের আব্বা"
TL = ("Nayan b.1998, Nabinagar, Brahmanbaria. Electrician-shop helper 9,000 tk/month. Marries Jui (b.2001) Jan 2023. "
      "Father Karim (b.1966) small farmer, mother Halima. Early 2023 dalal: Dubai AC-fitting helper, 1,200 dirham promised; "
      "cost 4,50,000 tk = father's land mortgaged 2,00,000 + NGO loan 1,50,000 (weekly kisti) + Jui's gold chain sold ~1,00,000. "
      "A week before leaving (June 2023) Jui tells him she is pregnant (~2 months). Leaves June 2023 by bus to Dhaka airport. "
      "Dubai: real salary 1,000 dirham (~30,000 tk), rooftop AC pipes in 50 degree heat, camp room of 10. Room-mate Mokbul bhai "
      "(50, Noakhali, 12 years in Dubai). Sends 25,000 tk/month. Daughter Toya born 14 Jan 2024 (about 7 months after he left, "
      "pregnancy ~9 months: possible). April 2024 (3 months old) pneumonia, district hospital, 35,000 tk needed; he has 40 dirham, "
      "salary 12 days away. "
      "P2: Mokbul gives 600 dirham (his own leave-ticket money). Toya recovers in 5 days. Overtime, Mokbul repaid in 3 months. "
      "Toya grows on the phone; first word 'আব্বা' Dec 2024 (11 months), slapping the screen. May 2025 last NGO kisti; June 2025 "
      "two years done; 45-day leave in August 2025. Dhaka -> bus to Brahmanbaria -> CNG, home 10 pm. Toya (1 yr 7 months) cries, "
      "hides on Jui's shoulder, points at the phone: 'আব্বা ওইখানে'. "
      "P3: Father: children know by habit, give time. Jui's idea: video-call from the next room, walk in while talking; Toya "
      "looks phone/him, walks three steps, holds his lungi, 'আব্বা?'. First time he holds her (~19 months). Leave ends; at the "
      "gate she holds his finger and cries at him, not the phone. Back in Dubai: 10 minutes every night, saves 8,000 tk/month "
      "for an AC repair shop in Nabinagar bazar; plans two more years then return home.")
CHARS = {
 "nayan": {"type": "m", "skin": "#A56C46", "hair": "#120d0a", "shirt": "#2563EB", "shirt2": "#1D4ED8", "low": "#374151",
           "hairStyle": "young"},
 "jui": {"type": "f", "skin": "#C48D62", "hair": "#120c09", "saree": "#16A34A", "border": "#FDE047", "blouse": "#B91C1C", "cover": True},
 "toya": {"type": "g", "skin": "#CF9469", "hair": "#140d0a", "kameez": "#F9A8D4", "kameez2": "#EC4899", "orna": "#FDF2F8", "low": "#FBCFE8"},
 "abba": {"type": "m", "skin": "#8F5E40", "hair": "#A3A3A3", "shirt": "#F1F5F9", "shirt2": "#CBD5E1", "low": "#57534E",
          "hairStyle": "short", "beard": True, "age": True, "tupi": "#FFFFFF"},
 "amma": {"type": "f", "skin": "#A8744E", "hair": "#6B7280", "saree": "#FEF3C7", "border": "#B45309", "blouse": "#92400E", "cover": True, "age": True},
 "mokbul": {"type": "m", "skin": "#946140", "hair": "#78716C", "shirt": "#0F766E", "shirt2": "#115E59", "low": "#44403C",
            "hairStyle": "bald", "beard": True, "age": True},
}
CAST = {"narrator": {"name": "", "voice": V}, "nayan": {"name": "নয়ন", "voice": V, "color": "#2563EB"}}
FICTION = "(গল্পটি কাল্পনিক, কিন্তু অনেক মানুষের বাস্তব জীবনের ছায়া। চরিত্রের কণ্ঠ AI দিয়ে তৈরি।)"
FOLLOW = "👉 ফলো করুন @mdhasibdeveloper, প্রতিদিন নতুন গল্প।"
TAGS = "#প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #দূর_পরবাসে #banglacartoon #probashi #emotionalstory #dubai"
YTTAGS = "#প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #banglacartoon #probashi #dubai #shorts"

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
def IN(c, face, label, **k): return dict(c=c, face=face, label=label, **k)
T = 0.6  # toddler scale

P = {}
# ---------------- PART 1 ----------------
L1 = [
 ("narrator", "[softly] প্রবাসী ভাই, সন্তানকে জন্মের দিন কোলে নিতে পেরেছিলেন? আমি পারিনি। আমার নাম নয়ন। বাড়ি ব্রাহ্মণবাড়িয়ার নবীনগর।"),
 ("narrator", "দুই হাজার তেইশের জানুয়ারিতে জুঁইয়ের সাথে আমার বিয়ে হলো। আমি তখন ইলেকট্রিকের দোকানে কাজ করি। মাসে নয় হাজার টাকা। সংসার চলে না।"),
 ("narrator", "দালাল বলল, দুবাইতে এসির কাজ, বেতন বারোশো দিরহাম। খরচ সাড়ে চার লাখ। আব্বা জমি বন্ধক দিলেন, এনজিও থেকে লোন নিলাম, জুঁই নিজের গলার চেইনটা খুলে দিল।"),
 ("narrator", "যাওয়ার এক সপ্তাহ আগে, এক রাতে জুঁই আস্তে করে বলল, সে মা হতে যাচ্ছে। আমি হাসব না কাঁদব, বুঝতে পারলাম না।"),
 ("nayan", "[emotional] জুঁই, আমি ঠিক সময়ে ফিরে আসব। আমাদের বাচ্চা যেন জানে, ওর আব্বা ওর জন্যই বিদেশ গেছে।"),
 ("narrator", "জুনের এক ভোরে ঢাকার বাস ধরলাম। জুঁই দরজার চৌকাঠ ধরে দাঁড়িয়ে ছিল। যতক্ষণ দেখা যায়, হাত নাড়ছিল।"),
 ("narrator", "দুবাই নেমে বুঝলাম, বারোশো দিরহাম ছিল শুধু দালালের মুখের কথা। বেতন এক হাজার। পঞ্চাশ ডিগ্রি রোদে ছাদের ওপর এসির পাইপ লাগাই। ক্যাম্পের এক ঘরে দশজন।"),
 ("narrator", "রুমমেট মকবুল ভাই, বাড়ি নোয়াখালী, বারো বছর ধরে দুবাইতে। প্রথম রাতে কাঁধে হাত রেখে বললেন, কষ্ট লাগলে বাড়ির কথা ভাববা। কষ্ট কমবে না, কিন্তু সহ্য হবে।"),
 ("narrator", "প্রতি মাসে পঁচিশ হাজার টাকা পাঠাই। এনজিওর কিস্তি, আব্বার ওষুধ, জুঁইয়ের ডাক্তার। রাতে ফোনে জুঁইকে বলতাম, ফোনটা পেটের কাছে ধরো।"),
 ("nayan", "[happy] এই যে, আব্বা বলতেছি। শুনতে পাস? দুষ্টামি করিস না, আম্মুরে কষ্ট দিস না।"),
 ("narrator", "চৌদ্দই জানুয়ারি, দুই হাজার চব্বিশ। সাইটে কাজের মধ্যে ফোন বাজল। আম্মা কাঁদছেন আর হাসছেন। মেয়ে হয়েছে। মা আর মেয়ে দুজনেই ভালো আছে।"),
 ("narrator", "রাতে ক্যাম্পের ছাদে উঠে ভিডিও কল দিলাম। ফাটা স্ক্রিনে প্রথম দেখলাম ওকে। ছোট্ট লাল মুখ, চোখ বন্ধ, মুঠোয় জুঁইয়ের আঙুল।"),
 ("nayan", "[crying] আমার মা… আমি তোর আব্বা। আমি তোকে কোলে নিতে পারলাম না রে।"),
 ("narrator", "মকবুল ভাই পাশে এসে বসলেন। কিছু বললেন না। শুধু মানিব্যাগ থেকে নিজের মেয়ের ছোটবেলার একটা ছবি বের করে দেখালেন। আমি মেয়ের নাম রাখলাম তোয়া।"),
 ("narrator", "[sad] তিন মাস পর, এপ্রিলের এক রাতে জুঁইয়ের ফোন। গলা কাঁপছে। তোয়ার খুব জ্বর, শ্বাস নিতে কষ্ট। ডাক্তার বলেছেন জেলা হাসপাতালে নিতে হবে। লাগবে পঁয়ত্রিশ হাজার টাকা।"),
 ("narrator", "আর আমার পকেটে তখন মাত্র চল্লিশ দিরহাম। বেতন হতে আরও বারো দিন বাকি।"),
 ("narrator", "পরের পর্ব কাল দুপুর একটায়। ফলো করে রাখুন।"),
]
SH1 = [
 S(1, "rooftop", "night", [C("nayan", 540, 1.15, "sad", prop="phone", **W, **M)], zoom=CLOSE),
 S(1, "village_river", "day", [C("nayan", 540, 1.1, "smile", **M)], at="আমার নাম"),
 S(2, "wedding", "day", [C("nayan", 380, 1.0, "happy", outfit="groom", **M), C("jui", 700, 1.0, "smile", outfit="bride", flip=True, **M)], fx="petals"),
 S(2, "shop", "day", [C("nayan", 540, 1.05, "tired", prop="box", **M)], sign="ইলেকট্রিক হাউস", at="আমি তখন"),
 S(2, "room", "night", [C("nayan", 360, 1.0, "worried", prop="cash", **M), C("jui", 740, 1.0, "worried", flip=True, **M)], at="সংসার চলে"),
 S(3, "teastall", "day", [C("dalal", 320, 1.1, "smile", prop="file", **M), C("nayan", 780, 1.05, "worried", flip=True, **M)]),
 S(3, "village", "day", [C("abba", 380, 1.05, "sad", prop="file", **M), C("nayan", 720, 1.0, "sad", flip=True, **M)], at="আব্বা জমি"),
 S(3, "room", "night", [C("jui", 540, 1.15, "sad", prop="cash", **M)], zoom=CLOSE, at="জুঁই নিজের"),
 S(4, "bedroom", "night", [C("jui", 400, 1.05, "smile", **M), C("nayan", 700, 1.05, "neutral", flip=True, **M)]),
 S(4, "bedroom", "night", [C("nayan", 540, 1.2, "cry", **M)], zoom=TIGHT, at="আমি হাসব"),
 S(5, "bedroom", "night", [C("nayan", 380, 1.1, "cry"), C("jui", 720, 1.05, "cry", flip=True, **M)], zoom=CLOSE),
 S(6, "village", "dusk", [C("jui", 760, 1.0, "cry", flip=True, **M), C("nayan", [520, 200], 1.0, "sad", pose="walk", bag=True, **M)]),
 S(6, "village", "dusk", [C("jui", 540, 1.2, "cry", **M)], zoom=TIGHT, at="যতক্ষণ দেখা"),
 S(7, "airport_arr", "hot", [C("nayan", [300, 620], 1.05, "worried", pose="walk", bag=True, **M)]),
 S(7, "site", "hot", [C("nayan", 540, 1.1, "tired", prop="wipe", **W, **M)], fx="dust", at="পঞ্চাশ ডিগ্রি"),
 S(7, "camp", "night", [C("w1", 250, 0.95, "tired", **M), C("nayan", 540, 1.05, "tired", **W, **M), C("w3", 830, 0.95, "tired", flip=True, **M)], at="ক্যাম্পের এক"),
 S(8, "camp", "night", [C("mokbul", 360, 1.05, "smile", **W, **M), C("nayan", 740, 1.05, "sad", flip=True, **W, **M)]),
 S(8, "camp", "night", [C("mokbul", 540, 1.2, "smile", **W, **M)], zoom=CLOSE, at="কষ্ট লাগলে"),
 S(9, "payoffice", "day", [C("nayan", 540, 1.05, "neutral", prop="cash", **W, **M)]),
 S(9, "camp_window", "night", [C("nayan", 560, 1.15, "smile", prop="phone", **W, **M)], inset=IN("jui", "smile", "জুঁই", video=True), at="রাতে ফোনে"),
 S(10, "camp_window", "night", [C("nayan", 540, 1.25, "happy", prop="phone", **W)], zoom=CLOSE),
 S(11, "site", "hot", [C("nayan", 540, 1.1, "worried", prop="phone", **W, **M)], inset=IN("amma", "cry", "আম্মা")),
 S(11, "site", "hot", [C("nayan", 540, 1.25, "happy", prop="phone", **W, **M)], zoom=CLOSE, at="মেয়ে হয়েছে"),
 S(12, "rooftop", "night", [C("nayan", 540, 1.1, "smile", prop="phone", **W, **M)]),
 S(12, "rooftop", "night", [C("nayan", 560, 1.2, "cry", prop="phone", **W, **M)], zoom=CLOSE, inset=IN("jui", "smile", "জুঁই", prop="baby", video=True), at="ফাটা স্ক্রিনে"),
 S(13, "rooftop", "night", [C("nayan", 540, 1.3, "cry", prop="phone", **W)], zoom=TIGHT),
 S(14, "rooftop", "night", [C("mokbul", 370, 1.05, "sad", prop="photo", **W, **M), C("nayan", 730, 1.05, "cry", flip=True, **W, **M)]),
 S(14, "bedside", "day", [C("jui", 540, 1.15, "smile", prop="baby", **M)], zoom=CLOSE, at="আমি মেয়ের"),
 S(15, "camp_window", "night", [C("nayan", 560, 1.15, "worried", prop="phone", **W, **M)], inset=IN("jui", "cry", "জুঁই")),
 S(15, "hospital", "night", [C("jui", 540, 1.15, "cry", prop="baby", **M)], zoom=CLOSE, at="ডাক্তার বলেছেন"),
 S(16, "camp_window", "night", [C("nayan", 540, 1.2, "cry", prop="cash", **W, **M)], zoom=CLOSE),
 S(17, "camp_window", "night", [C("nayan", 540, 1.1, "sad", prop="headhold", **W, **M)]),
]
P[1] = dict(lines=L1, shots=SH1,
 caption_ig=("মেয়ের জন্মের দিন বাবা ছিল দুবাইয়ের এক ছাদে… ফাটা স্ক্রিনে প্রথম দেখা 💔\n" + TITLE + " | পর্ব ১/৩\n\n"
  "তিন মাসের তোয়ার জ্বর, লাগবে ৩৫ হাজার টাকা। আর বাবার পকেটে মাত্র ৪০ দিরহাম।\n\n"
  "পরের পর্ব কাল দুপুর ১টায়। ফলো করে রাখুন 🔔\n"
  "💬 সন্তানের জন্মের দিন আপনি কোথায় ছিলেন? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="মেয়ের জন্মের দিন বাবা প্রবাসে, ফোনে প্রথম দেখা 😢 | ফোনের আব্বা 1 | Bangla Cartoon #shorts")

# ---------------- PART 2 ----------------
L2 = [
 ("narrator", "[softly] আগের পর্বে, আমি দুবাইতে থাকতেই আমার মেয়ে তোয়ার জন্ম হলো। তিন মাস বয়সে ওর ভীষণ জ্বর। আর আমার পকেটে চল্লিশ দিরহাম।"),
 ("narrator", "সারারাত ঘুমাতে পারলাম না। ভোরে মকবুল ভাই আমার হাতে ভাঁজ করা কিছু নোট দিলেন। ছয়শো দিরহাম। বললেন, পরে দিও।"),
 ("nayan", "[emotional] মকবুল ভাই, এই টাকা তো আপনার ছুটির টিকিটের। আপনি তিন বছর বাড়ি যান নাই।"),
 ("narrator", "তিনি হাসলেন। বললেন, আমার মেয়ে বড় হয়ে গেছে, তোমারটা এখনো ছোট। দুপুরের আগেই টাকা পাঠালাম। জুঁই তোয়াকে নিয়ে জেলা হাসপাতালে গেল।"),
 ("narrator", "পাঁচ দিন পর ডাক্তার বললেন, নিউমোনিয়া সেরে গেছে। ভিডিও কলে তোয়া প্রথমবার আমার দিকে তাকিয়ে হাসল। সেই হাসিতে সাইটের সব রোদ ভুলে গেলাম।"),
 ("narrator", "তারপর ওভারটাইম শুরু করলাম। শুক্রবারেও কাজ। তিন মাসে মকবুল ভাইয়ের টাকা শোধ হলো। আর প্রতি রাতে ফোনের স্ক্রিনে তোয়া একটু একটু বড় হয়।"),
 ("narrator", "ও বসতে শিখল ফোনের ভেতরে। হামাগুড়ি দিল ফোনের ভেতরে। ওর প্রথম দাঁত আমি দেখলাম দুবাইয়ের এক ঘরে শুয়ে, দশজনের নাক ডাকার মধ্যে।"),
 ("narrator", "ডিসেম্বরের এক রাতে জুঁই বলল, দেখো তো। তোয়া ছোট হাত দিয়ে স্ক্রিনে চাপড় দিয়ে বলল, আব্বা। এটাই ওর প্রথম কথা।"),
 ("nayan", "[crying] জুঁই, আরেকবার বলাও। আরেকবার। আমি রেকর্ড করে রাখি।"),
 ("narrator", "সেই দশ সেকেন্ডের ভিডিও কতবার দেখেছি, গুনে বলতে পারব না। কাজের বিরতিতে, বাসে, ঘুমানোর আগে। মকবুল ভাই হেসে বলতেন, ফোনটা ক্ষয় হয়ে যাবে।"),
 ("narrator", "দুই হাজার পঁচিশের মে মাসে এনজিওর শেষ কিস্তি দিলাম। জুনে দুই বছর পূর্ণ হলো। কোম্পানি পঁয়তাল্লিশ দিনের ছুটি দিল, আগস্টে।"),
 ("nayan", "[happy] জুঁই, টিকিট কাটছি! তোয়ার জন্য লাল জুতা কিনছি, যেটা হাঁটলে চিঁ চিঁ শব্দ করে।"),
 ("narrator", "ঢাকা থেকে বাসে ব্রাহ্মণবাড়িয়া, তারপর সিএনজি। বাড়ি পৌঁছালাম রাত দশটায়। উঠানে আব্বা, আম্মা, আর জুঁইয়ের কোলে তোয়া।"),
 ("narrator", "আমি ব্যাগ ফেলে দুই হাত বাড়িয়ে দিলাম। তোয়া আমাকে দেখে চিৎকার করে কেঁদে উঠল। জুঁইয়ের কাঁধে মুখ লুকাল।"),
 ("narrator", "[sad] তারপর আঙুল দিয়ে জুঁইয়ের হাতের ফোনটা দেখিয়ে বলল, আব্বা ওইখানে। দেড় বছর ধরে আমার মেয়ের কাছে আব্বা মানে শুধু একটা ফোন।"),
 ("narrator", "শেষ পর্ব কাল দুপুর একটায়। ফলো করে রাখুন।"),
]
SH2 = [
 S(1, "rooftop", "night", [C("nayan", 560, 1.15, "cry", prop="phone", **W, **M)], zoom=CLOSE, inset=IN("jui", "smile", "জুঁই", prop="baby", video=True)),
 S(1, "camp_window", "night", [C("nayan", 540, 1.15, "cry", prop="cash", **W, **M)], at="আর আমার"),
 S(2, "camp", "night", [C("nayan", 540, 1.1, "sad", prop="headhold", **W, **M)]),
 S(2, "camp", "dusk", [C("mokbul", 370, 1.05, "smile", prop="cash", **W, **M), C("nayan", 730, 1.05, "sad", flip=True, **W, **M)], at="ভোরে মকবুল"),
 S(3, "camp", "dusk", [C("nayan", 540, 1.25, "cry", **W)], zoom=CLOSE),
 S(4, "camp", "dusk", [C("mokbul", 540, 1.2, "smile", **W, **M)], zoom=CLOSE),
 S(4, "hospital", "day", [C("jui", 540, 1.1, "worried", prop="baby", **M)], at="জুঁই তোয়াকে"),
 S(5, "hospital", "day", [C("jui", 540, 1.1, "happy", prop="baby", **M)]),
 S(5, "site", "hot", [C("nayan", 560, 1.2, "happy", prop="phone", **W, **M)], zoom=CLOSE, inset=IN("jui", "happy", "জুঁই", prop="baby", video=True), at="ভিডিও কলে"),
 S(6, "site", "hot", [C("nayan", 540, 1.05, "tired", prop="wipe", **W, **M)], fx="dust"),
 S(6, "camp_window", "night", [C("nayan", 560, 1.15, "smile", prop="phone", **W, **M)], inset=IN("toya", "happy", "তোয়া", video=True), at="প্রতি রাতে"),
 S(7, "bedroom", "day", [C("toya", 540, T, "happy", pose="sit", **M)], zoom=CLOSE),
 S(7, "camp", "night", [C("nayan", 540, 1.15, "smile", prop="phone", **W, **M)], inset=IN("toya", "happy", "তোয়া", video=True), at="দশজনের"),
 S(8, "bedroom", "night", [C("jui", 360, 1.0, "smile", prop="phone", **M), C("toya", 680, T, "happy", **M)]),
 S(8, "bedroom", "night", [C("toya", 540, 0.75, "happy")], zoom=TIGHT, at="বলল, আব্বা"),
 S(9, "camp_window", "night", [C("nayan", 560, 1.3, "cry", prop="phone", **W)], zoom=TIGHT, inset=IN("toya", "happy", "তোয়া", video=True)),
 S(10, "plane_seat", "day", [C("nayan", 540, 1.1, "smile", prop="phone", **W, **M)]),
 S(10, "camp", "night", [C("mokbul", 360, 1.05, "happy", **W, **M), C("nayan", 740, 1.05, "smile", flip=True, prop="phone", **W, **M)], at="মকবুল ভাই"),
 S(11, "bank", "day", [C("amma", 540, 1.05, "smile", prop="cash", **M)]),
 S(11, "office", "day", [C("manager", 340, 1.05, "smile", prop="file", **M), C("nayan", 760, 1.05, "happy", flip=True, **W, **M)], at="কোম্পানি পঁয়তাল্লিশ"),
 S(12, "market", "day", [C("nayan", 540, 1.2, "happy", prop="box", **M)], zoom=CLOSE),
 S(13, "airport", "day", [C("nayan", [300, 640], 1.05, "happy", pose="walk", bag=True, **M)]),
 S(13, "village_river", "dusk", [C("nayan", [260, 600], 1.0, "happy", pose="walk", bag=True, **M)], at="তারপর সিএনজি"),
 S(13, "village", "night", [C("abba", 220, 0.95, "happy", **M), C("amma", 480, 0.95, "happy", **M), C("jui", 780, 1.0, "smile", prop="baby", flip=True, **M)], at="উঠানে আব্বা"),
 S(14, "village", "night", [C("nayan", 360, 1.1, "happy", **M), C("jui", 760, 1.0, "worried", prop="baby", flip=True, **M)]),
 S(14, "village", "night", [C("jui", 540, 1.2, "worried", prop="baby", **M)], zoom=CLOSE, at="তোয়া আমাকে"),
 S(15, "village", "night", [C("jui", 540, 1.15, "sad", prop="phone", **M)], zoom=CLOSE),
 S(15, "village", "night", [C("nayan", 540, 1.3, "cry", **M)], zoom=TIGHT, at="দেড় বছর"),
 S(16, "village", "night", [C("nayan", 380, 1.05, "cry", **M), C("jui", 720, 1.0, "sad", prop="baby", flip=True, **M)]),
]
P[2] = dict(lines=L2, shots=SH2,
 caption_ig=("দেড় বছর পর বাড়ি ফিরল বাবা… মেয়ে ফোন দেখিয়ে বলল, 'আব্বা ওইখানে' 💔\n" + TITLE + " | পর্ব ২/৩\n\n"
  "যে মেয়ের প্রথম কথা ছিল 'আব্বা', সে-ই আজ বাবাকে চিনল না।\n\n"
  "শেষ পর্ব কাল দুপুর ১টায়। ফলো করে রাখুন 🔔\n"
  "💬 আপনার সন্তান আপনাকে কতদিন সামনাসামনি দেখেনি? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="বাবাকে চিনল না মেয়ে, বলল আব্বা ফোনে থাকে 😢 | ফোনের আব্বা 2 | Bangla Cartoon #shorts")

# ---------------- PART 3 ----------------
L3 = [
 ("narrator", "[softly] আগের পর্বে, দেড় বছর পর বাড়ি ফিরলাম। কিন্তু আমার মেয়ে তোয়া আমাকে চিনল না। ওর কাছে আব্বা মানে একটা ফোন।"),
 ("narrator", "সে রাতে কিছু খেতে পারলাম না। বারান্দায় বসে ছিলাম। আব্বা পাশে বসে বললেন, বাচ্চারা চোখে না, অভ্যাসে চেনে। জোর করিস না, সময় দে।"),
 ("narrator", "পরের কয়েকদিন আমি দূরে বসে থাকতাম। তোয়া উঠানে খেলত, মাঝে মাঝে আড়চোখে তাকাত। কাছে গেলেই দৌড়ে আম্মার আঁচলের নিচে।"),
 ("nayan", "[sighs] জুঁই, আমি কি সারাজীবন ওর কাছে একটা অচেনা লোক হয়েই থাকব?"),
 ("narrator", "জুঁই একটু ভাবল। তারপর বলল, একটা কাজ করো। পাশের ঘরে গিয়ে আমাকে ভিডিও কল দাও। ঠিক দুবাই থেকে যেভাবে দিতে।"),
 ("narrator", "পাশের ঘরে গিয়ে কল দিলাম। ফোনে আমাকে দেখেই তোয়া হাততালি দিয়ে হেসে উঠল। আব্বা, আব্বা।"),
 ("nayan", "[happy] তোয়া মা, কী করো? আব্বা আসতেছে তো। এই দেখো, আব্বা আসতেছে।"),
 ("narrator", "কথা বলতে বলতে আস্তে আস্তে দরজা দিয়ে ঢুকলাম। হাতে ফোন, একই গলা, একই কথা। তোয়া একবার ফোনের দিকে তাকায়, একবার আমার দিকে।"),
 ("narrator", "তারপর ধীরে ধীরে উঠে দাঁড়াল। টলমল পায়ে তিন পা হেঁটে এসে আমার লুঙ্গি ধরল। মুখ তুলে খুব আস্তে বলল, আব্বা?"),
 ("nayan", "[crying] হ্যাঁ মা, আমি তোর আব্বা। আমি আসছি। এইবার সত্যি আসছি।"),
 ("narrator", "সেই প্রথম আমার মেয়েকে কোলে নিলাম। দেড় বছর বয়সে। ওর পায়ে আমার আনা লাল জুতা। দরজায় দাঁড়িয়ে জুঁই কাঁদছিল।"),
 ("narrator", "বাকি দিনগুলো তোয়া আমার পিছু ছাড়ল না। ঘুমাত আমার বুকে। ভোরে উঠে আগে দেখত, আব্বা আছে কি না।"),
 ("narrator", "পঁয়তাল্লিশ দিন শেষ হলো। যাওয়ার সকালে তোয়া আমার আঙুল শক্ত করে ধরে রাখল। এইবার ও ফোনের দিকে না, আমার দিকে তাকিয়ে কাঁদছিল।"),
 ("narrator", "দুবাই ফিরে নতুন নিয়ম করলাম। প্রতি রাতে দশ মিনিট, যত ক্লান্তই থাকি। গল্প বলি, ছড়া বলি। আর প্রতি মাসে আট হাজার টাকা জমাই, নবীনগর বাজারে একটা এসি সারাইয়ের দোকানের জন্য।"),
 ("nayan", "[softly] আর দুইটা বছর। তারপর আমার মেয়েকে আর ফোনের ভেতরে বাবাকে খুঁজতে হবে না।"),
 ("narrator", "প্রবাসী ভাই, আপনার সন্তান যেন আপনাকে শুধু একটা স্ক্রিন হিসেবে না চেনে। প্রতিদিন একটু কথা বলুন। আর দেশে যিনি একা সন্তান বড় করছেন, তাঁকে একবার ধন্যবাদ দিন।"),
 ("narrator", "আপনার সন্তানের প্রথম কথা কী ছিল? কমেন্টে লিখুন।"),
]
SH3 = [
 S(1, "village", "night", [C("jui", 540, 1.15, "sad", prop="baby", **M)], zoom=CLOSE),
 S(1, "village", "night", [C("nayan", 540, 1.2, "cry", **M)], zoom=CLOSE, at="ওর কাছে"),
 S(2, "village", "night", [C("nayan", 540, 1.05, "sad", pose="sit", **M)]),
 S(2, "village", "night", [C("abba", 370, 1.05, "neutral", pose="sit", **M), C("nayan", 720, 1.05, "sad", pose="sit", flip=True, **M)], at="আব্বা পাশে"),
 S(2, "village", "night", [C("abba", 540, 1.2, "smile", **M)], zoom=CLOSE, at="জোর করিস"),
 S(3, "village", "day", [C("nayan", 260, 1.0, "sad", pose="sit", **M), C("toya", 760, T, "happy", **M)]),
 S(3, "village", "day", [C("amma", 600, 1.0, "smile", **M), C("toya", [300, 520], T, "worried", pose="walk", **M)], at="কাছে গেলেই"),
 S(4, "kitchen", "day", [C("nayan", 360, 1.1, "sad"), C("jui", 740, 1.0, "worried", flip=True, **M)], zoom=CLOSE),
 S(5, "kitchen", "day", [C("jui", 540, 1.15, "smile", **M)], zoom=CLOSE),
 S(5, "kitchen", "day", [C("jui", 400, 1.05, "smile", prop="phone", **M), C("nayan", 720, 1.05, "worried", flip=True, **M)], at="পাশের ঘরে"),
 S(6, "room", "day", [C("nayan", 540, 1.1, "smile", prop="phone", **M)]),
 S(6, "bedroom", "day", [C("toya", 560, 0.75, "happy", **M)], zoom=CLOSE, inset=IN("nayan", "smile", "আব্বা", video=True), at="ফোনে আমাকে"),
 S(7, "room", "day", [C("nayan", 540, 1.25, "happy", prop="phone")], zoom=CLOSE),
 S(8, "bedroom", "day", [C("jui", 760, 1.0, "smile", prop="phone", flip=True, **M), C("toya", 520, T, "happy", pose="sit", **M), C("nayan", [60, 260], 1.05, "smile", pose="walk", prop="phone", **M)]),
 S(8, "bedroom", "day", [C("toya", 540, 0.8, "worried", pose="sit", **M)], zoom=TIGHT, at="তোয়া একবার"),
 S(9, "bedroom", "day", [C("nayan", 320, 1.05, "smile", **M), C("toya", [760, 520], T, "neutral", pose="walk", flip=True, **M)]),
 S(9, "bedroom", "day", [C("nayan", 380, 1.1, "cry", **M), C("toya", 560, 0.7, "smile", flip=True, **M)], zoom=CLOSE, at="আমার লুঙ্গি"),
 S(9, "bedroom", "day", [C("toya", 540, 0.85, "smile", **M)], zoom=TIGHT, at="মুখ তুলে"),
 S(10, "bedroom", "day", [C("nayan", 540, 1.3, "cry")], zoom=TIGHT),
 S(11, "bedroom", "day", [C("nayan", 460, 1.15, "cry", prop="baby", **M)], zoom=CLOSE),
 S(11, "bedroom", "day", [C("jui", 540, 1.15, "cry", **M)], zoom=CLOSE, at="দরজায় দাঁড়িয়ে"),
 S(12, "village_river", "day", [C("nayan", [260, 560], 1.05, "happy", pose="walk", **M), C("toya", [440, 740], T, "happy", pose="walk", **M)]),
 S(12, "bedroom", "night", [C("nayan", 960, 0.8, "smile", pose="lie", y=1330, **M)], at="ঘুমাত আমার"),
 S(13, "village", "day", [C("nayan", 380, 1.05, "sad", bag=True, **M), C("toya", 640, T, "cry", flip=True, **M), C("jui", 860, 0.95, "cry", flip=True, **M)]),
 S(13, "village", "day", [C("toya", 540, 0.85, "cry", **M)], zoom=TIGHT, at="এইবার ও"),
 S(14, "camp_window", "night", [C("nayan", 560, 1.15, "smile", prop="phone", **W, **M)], inset=IN("toya", "happy", "তোয়া", video=True)),
 S(14, "shop", "day", [C("nayan", 540, 1.1, "happy", prop="box", **M)], sign="নয়ন এসি সার্ভিসিং", at="আর প্রতি"),
 S(15, "rooftop", "night", [C("nayan", 540, 1.2, "smile", prop="photo", **W)], zoom=CLOSE),
 S(16, "village", "dusk", [C("jui", 380, 1.0, "smile", **M), C("toya", 640, T, "happy", **M), C("amma", 860, 0.95, "smile", flip=True, **M)]),
 S(16, "village", "dusk", [C("nayan", 400, 1.05, "happy", **M), C("toya", 640, T, "happy", flip=True, **M)], at="আর দেশে"),
 S(17, "village", "dusk", [C("nayan", 360, 1.05, "smile", **M), C("toya", 560, T, "happy", **M), C("jui", 780, 1.0, "smile", flip=True, **M)]),
]
P[3] = dict(lines=L3, shots=SH3,
 caption_ig=("ফোন হাতে দরজা দিয়ে ঢুকল বাবা… মেয়ে তিন পা হেঁটে এসে বলল, 'আব্বা?' ❤️\n" + TITLE + " | পর্ব ৩/৩ (শেষ)\n\n"
  "যে মেয়ে বাবাকে শুধু ফোনে চিনত, সে আজ বাবার আঙুল ছাড়তে চায় না।\n\n"
  "প্রবাসী ভাই, আজ রাতে সন্তানের সাথে দশ মিনিট কথা বলুন।\n"
  "💬 আপনার সন্তানের প্রথম কথা কী ছিল? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="ফোনের আব্বাকে সামনে পেয়ে মেয়ে যা করল 😢 | ফোনের আব্বা 3 | Bangla Cartoon #shorts")

for n, p in P.items():
    lines = [{"id": i + 1, "who": w, "text": t} for i, (w, t) in enumerate(p["lines"])]
    for s in p["shots"]:  # every anchor must exist in its line
        if "at" in s: assert s["at"] in lines[s["line"] - 1]["text"], (n, s["line"], s["at"])
    ytcap = p["caption_ig"].split(FOLLOW)[0].rstrip() + "\nচ্যানেলটি সাবস্ক্রাইব করে রাখুন 🔔\n\n" + YTTAGS
    ep = {"story_id": 7, "part": n, "parts_total": 3, "series": "দূর পরবাসে", "title": TITLE, "timeline_note": TL,
          "chars": CHARS, "cast": CAST, "lines": lines, "shots": p["shots"], "caption_ig": p["caption_ig"],
          "caption_yt": ytcap, "yt_title": p["yt"],
          "note": "Single voice (eM84FpDatw6DWP4RF1iB) by scheduled-task rule: Nayan narrates in first person; others' words are reported."}
    json.dump(ep, open(f"cartoon/s7p{n}.json", "w"), ensure_ascii=False, indent=1)
    print(n, len(lines), "lines", sum(len(t) for _, t in p["lines"]), "chars", len(p["shots"]), "shots")
