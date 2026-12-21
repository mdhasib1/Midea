# Generates cartoon/s6p1..3.json (story 6 "লাল শাড়ি", probashi1 track, Oman, core: brother + sister's wedding).
# Run once; afterwards edit the JSON files.
import json
V = "eM84FpDatw6DWP4RF1iB"  # scheduled task allows only this Bangla narrator voice: the hero Rashed tells his own story
TITLE = "লাল শাড়ি"
TL = ("Rashed b.1994, Daudkandi, Cumilla. Sister Rima b.2003 (9 years younger): in 2010 he is 16, she is 7, he walks her to "
      "school. Father Ismail (b.1965) van driver, leg broken in a road accident in 2021, cannot drive the van any more. "
      "Rashed is a paint-shop helper, 8,000 tk/month. Early 2022 dalal offers Oman building painter, 150 rial/month; cost "
      "3,20,000 tk = NGO loan 1,20,000 (weekly kisti) + cow sold 80,000 + maternal uncle's loan 1,20,000. Leaves March 2022. "
      "Promise: will buy Rima's red wedding saree with his own money and give it with his own hand. Muscat: real salary 100 "
      "rial, room of 8, 45 degree heat. Saves 3 rial a month in a milk tin (Apr 2022-Jan 2024 = 22 months = 66 rial, about "
      "18-19 thousand tk). Room-mate Babul bhai (48, Feni). Dec 2023: Rima (20, college) gets a proposal from a primary "
      "school teacher, no dowry; wedding Friday 16 Feb 2024, before Ramadan (12 Mar 2024). His two years are complete only "
      "in March 2024, so no leave; company salary also stopped from November. "
      "P2: P2 opens with refusal; wedding cost 1,80,000 tk. Room-mates collect 120 rial, uncle lends, father sells the "
      "broken van for 22,000. Rashed buys the red saree with the tin money; Babul goes on leave late Jan 2024 and carries "
      "it. Rima says she will not marry without her brother; he lies that he is coming. Wedding day he paints a villa on "
      "Friday overtime; video call at 1 pm Oman / 3 pm Bangladesh; at the farewell Rima hugs the phone; he sees she is "
      "wearing mother's old yellow saree, not his red one; the line drops. "
      "P3: He is ashamed and does not ask. April 2024 back salary paid; Oct 2024 NGO and uncle repaid; Nov 2024 leave of 2 "
      "months. Muscat -> Dhaka -> bus to Daudkandi. Mother opens the trunk: saree still folded, Rima's letter. Rima comes "
      "next day with her husband; he gives it with his own hand; walks her to her in-laws' house, the farewell he missed. "
      "Returns in Jan 2025 with new contract 160 rial, no debt; Rima finishes her degree and teaches; plan: own paint shop in Daudkandi.")
CHARS = {
 "rashed": {"type": "m", "skin": "#9C6644", "hair": "#14100c", "shirt": "#B45309", "shirt2": "#92400E", "low": "#1F3A5F",
            "hairStyle": "short", "mustache": True},
 "rima": {"type": "f", "skin": "#C08A60", "hair": "#17100b", "saree": "#0EA5A4", "border": "#FDE68A", "blouse": "#0F766E", "cover": False},
 "rimaw": {"type": "f", "skin": "#C08A60", "hair": "#17100b", "saree": "#EAB308", "border": "#B45309", "blouse": "#A16207", "cover": True},
 "rimas": {"type": "g", "skin": "#C08A60", "hair": "#17100b", "kameez": "#38BDF8", "kameez2": "#0284C7", "orna": "#F8FAFC", "low": "#F8FAFC"},
 "ma": {"type": "f", "skin": "#A8744E", "hair": "#6B7280", "saree": "#DDD6FE", "border": "#6D28D9", "blouse": "#5B21B6", "cover": True, "age": True},
 "abba": {"type": "m", "skin": "#8F5E40", "hair": "#A3A3A3", "shirt": "#F1F5F9", "shirt2": "#CBD5E1", "low": "#4D7C0F",
          "hairStyle": "short", "beard": True, "age": True},
 "babul": {"type": "m", "skin": "#A97352", "hair": "#57534E", "shirt": "#4D7C0F", "shirt2": "#3F6212", "low": "#44403C",
           "hairStyle": "bald", "mustache": True, "age": True},
 "jamai": {"type": "m", "skin": "#B07A52", "hair": "#1a130e", "shirt": "#E0F2FE", "shirt2": "#7DD3FC", "low": "#334155",
           "hairStyle": "back", "glasses": True},
}
CAST = {"narrator": {"name": "", "voice": V}, "rashed": {"name": "রাশেদ", "voice": V, "color": "#B45309"}}
FICTION = "(গল্পটি কাল্পনিক, কিন্তু অনেক মানুষের বাস্তব জীবনের ছায়া। চরিত্রের কণ্ঠ AI দিয়ে তৈরি।)"
FOLLOW = "👉 ফলো করুন @mdhasibdeveloper, প্রতিদিন নতুন গল্প।"
TAGS = "#প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #দূর_পরবাসে #banglacartoon #probashi #emotionalstory #oman"
YTTAGS = "#প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #banglacartoon #probashi #oman #shorts"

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

P = {}
# ---------------- PART 1 ----------------
L1 = [
 ("narrator", "[softly] প্রবাসী ভাই, আপনার কি একটা ছোট বোন আছে? তাহলে এই গল্পটা আপনার। আমার নাম রাশেদ। বাড়ি কুমিল্লার দাউদকান্দি।"),
 ("narrator", "রিমা আমার নয় বছরের ছোট। ছোটবেলায় আমার আঙুল ধরে স্কুলে যেত। রাস্তায় বিয়ের গাড়ি দেখলেই দাঁড়িয়ে পড়ত। বলত, ভাইয়া, আমারও লাল শাড়ি লাগবে।"),
 ("rashed", "[happy] দেব রে পাগলি। তোর বিয়ের লাল শাড়ি আমি নিজের টাকায় কিনব। নিজের হাতে তোকে দেব।"),
 ("narrator", "আব্বা ভ্যান চালাতেন। দুই হাজার একুশে রাস্তায় দুর্ঘটনায় তাঁর পা ভেঙে গেল। ভ্যানটা উঠানেই পড়ে রইল। আমি রঙের দোকানে কাজ করে পাই আট হাজার টাকা।"),
 ("narrator", "পরের বছর দালাল বলল, ওমানে রঙের কাজ, মাসে দেড়শো রিয়াল। খরচ তিন লাখ বিশ হাজার। গরু বেচলাম, এনজিও থেকে লোন নিলাম, বাকিটা দিলেন মামা।"),
 ("narrator", "মার্চের এক সকালে ব্যাগ হাতে উঠানে দাঁড়ালাম। রিমা তখন কলেজে পড়ে। একটা কথাও বলল না। শুধু ছোটবেলার মতো আমার আঙুলটা ধরে রইল।"),
 ("rashed", "[emotional] কাঁদিস না রিমা। তোর বিয়ের দিন আমি এই উঠানেই থাকব। কথা দিলাম।"),
 ("narrator", "মাস্কাটে নেমে বুঝলাম, দেড়শো রিয়াল ছিল শুধু মুখের কথা। বেতন একশো। পঁয়তাল্লিশ ডিগ্রি গরমে সারাদিন দেয়ালে রঙ করি। রাতে এক ঘরে আটজন।"),
 ("narrator", "তবু প্রতি মাসে তিনটা রিয়াল আলাদা করে রাখতাম, দুধের একটা খালি কৌটায়। রুমমেট বাবুল ভাই একদিন জিজ্ঞেস করলেন, এই কৌটায় কী জমাও?"),
 ("rashed", "[softly] একটা লাল শাড়ি জমাই, বাবুল ভাই।"),
 ("narrator", "কৌটা ভরতে লাগল। একুশ মাস পর, ডিসেম্বরের এক শুক্রবার মা ফোন দিলেন। গলায় খুশি। রিমার জন্য ভালো একটা সম্বন্ধ এসেছে।"),
 ("narrator", "ছেলে প্রাইমারি স্কুলের মাস্টার। এক টাকাও যৌতুক চায় না। শুধু চায় রোজার আগেই বিয়ে হোক। ষোলোই ফেব্রুয়ারি।"),
 ("rashed", "[happy] মা, আলহামদুলিল্লাহ! রিমারে বলো, ভাইয়া আসতেছে। লাল শাড়ি নিয়া আসতেছে।"),
 ("narrator", "পরদিন ছুটির দরখাস্ত নিয়ে অফিসে গেলাম। ম্যানেজার কাগজটা পড়েও দেখলেন না। বললেন, দুই বছর পূর্ণ হবে মার্চে। তার আগে ছুটি নাই।"),
 ("rashed", "[crying] স্যার, একটাই বোন আমার। মাত্র এক মাসের জন্য।"),
 ("narrator", "[sad] তিনি মাথা নাড়লেন। তারপর বললেন, আরেকটা কথা, এই মাসেও বেতন হবে না। দুই মাস ধরে বেতন বন্ধ। আর ওদিকে রিমা উঠানে দাঁড়িয়ে ভাইয়ের জন্য দিন গুনছে।"),
 ("narrator", "পরের পর্ব কাল রাত নয়টায়। ফলো করে রাখুন।"),
]
SH1 = [
 S(1, "camp_window", "night", [C("rashed", 540, 1.15, "sad", **W, **M)], zoom=CLOSE),
 S(1, "village_river", "day", [C("rashed", 540, 1.1, "smile", **M)], at="আমার নাম"),
 S(2, "road", "sepia", [C("rashed", [280, 520], 1.0, "smile", pose="walk", **M), C("rimas", [480, 720], 0.85, "happy", pose="walk", **M)]),
 S(2, "wedding", "sepia", [C("manager", 380, 1.0, "happy", outfit="groom", **M), C("sathi", 700, 1.0, "smile", outfit="bride", flip=True, **M)], fx="petals", at="রাস্তায় বিয়ের"),
 S(2, "road", "sepia", [C("rimas", 540, 1.15, "happy", **M)], zoom=CLOSE, at="ভাইয়া, আমারও"),
 S(3, "road", "sepia", [C("rashed", 370, 1.1, "happy"), C("rimas", 740, 0.95, "happy", flip=True, **M)], zoom=CLOSE),
 S(4, "village", "day", [C("abba", 540, 1.1, "sad", crutch=True, **M)]),
 S(4, "shop", "day", [C("rashed", 540, 1.05, "tired", prop="box", **M)], sign="রঙের দোকান", at="আমি রঙের"),
 S(5, "teastall", "day", [C("dalal", 320, 1.1, "smile", prop="file", **M), C("rashed", 780, 1.05, "worried", flip=True, **M)]),
 S(5, "room", "night", [C("rashed", 340, 1.05, "worried", prop="cash", **M), C("abba", 760, 1.05, "sad", flip=True, crutch=True, **M)], at="গরু বেচলাম"),
 S(6, "village", "day", [C("rashed", 360, 1.05, "sad", bag=True, **M), C("ma", 790, 1.0, "cry", flip=True, **M)]),
 S(6, "village", "day", [C("rashed", 400, 1.1, "sad", **M), C("rima", 660, 1.05, "cry", flip=True, **M)], zoom=CLOSE, at="রিমা তখন"),
 S(7, "village", "day", [C("rashed", 360, 1.15, "cry", bag=True), C("rima", 740, 1.05, "cry", flip=True, **M)], zoom=CLOSE),
 S(7, "village", "day", [C("rima", 540, 1.25, "cry", **M)], zoom=TIGHT, at="কথা দিলাম"),
 S(8, "airport_arr", "hot", [C("rashed", [300, 620], 1.05, "worried", pose="walk", bag=True, **M)]),
 S(8, "site", "hot", [C("rashed", 540, 1.1, "tired", prop="wipe", sweat=True, **W, **M)], fx="dust", at="পঁয়তাল্লিশ"),
 S(8, "camp", "night", [C("w1", 250, 0.95, "tired", **M), C("rashed", 540, 1.05, "tired", **W, **M), C("w3", 830, 0.95, "tired", flip=True, **M)], at="রাতে এক"),
 S(9, "camp", "night", [C("rashed", 540, 1.2, "smile", prop="cash", **W, **M)], zoom=CLOSE),
 S(9, "camp", "night", [C("babul", 340, 1.05, "smile", **W, **M), C("rashed", 760, 1.05, "smile", flip=True, prop="cash", **W, **M)], at="রুমমেট বাবুল"),
 S(10, "camp", "night", [C("rashed", 540, 1.3, "smile", **W)], zoom=TIGHT),
 S(11, "camp", "day", [C("rashed", 560, 1.15, "smile", prop="phone", **M)], inset=IN("ma", "happy", "মা")),
 S(12, "village_river", "day", [C("jamai", 540, 1.1, "smile", prop="book", **M)]),
 S(12, "village", "day", [C("ma", 330, 1.0, "happy", prop="phone", **M), C("rima", 760, 1.0, "smile", flip=True, **M)], at="শুধু চায়"),
 S(13, "camp", "day", [C("rashed", 560, 1.25, "happy", prop="phone")], zoom=CLOSE, inset=IN("ma", "happy", "মা")),
 S(14, "office", "day", [C("manager", 320, 1.1, "stern", **M), C("rashed", 780, 1.05, "worried", flip=True, prop="file", **W, **M)]),
 S(14, "office", "day", [C("manager", 540, 1.2, "stern", **M)], zoom=CLOSE, at="দুই বছর"),
 S(15, "office", "day", [C("rashed", 540, 1.25, "cry", **W)], zoom=TIGHT),
 S(16, "office", "day", [C("manager", 320, 1.1, "stern", **M), C("rashed", 780, 1.05, "cry", flip=True, **W, **M)]),
 S(16, "camp_window", "night", [C("rashed", 540, 1.15, "cry", prop="headhold", **W, **M)], zoom=CLOSE, at="দুই মাস"),
 S(16, "village", "dusk", [C("rima", 540, 1.15, "smile", **M)], zoom=CLOSE, at="আর ওদিকে"),
 S(17, "camp_window", "night", [C("rashed", 540, 1.1, "sad", prop="cash", **W, **M)]),
]
P[1] = dict(lines=L1, shots=SH1,
 caption_ig=("দুধের কৌটায় প্রতি মাসে তিন রিয়াল… ছোট বোনের একটা লাল শাড়ির জন্য 💔\n" + TITLE + " | পর্ব ১/৩\n\n"
  "কথা দিয়েছিল, বোনের বিয়ের দিন উঠানেই থাকবে। কিন্তু ছুটি নেই, বেতনও বন্ধ।\n\n"
  "পরের পর্ব কাল রাত ৯টায়। ফলো করে রাখুন 🔔\n"
  "💬 প্রবাসে থেকে ভাই-বোনের বিয়ে মিস করেছেন? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="বোনের বিয়ে, কিন্তু প্রবাসী ভাইয়ের ছুটি নেই 😢 | লাল শাড়ি 1 | Bangla Cartoon #shorts")

# ---------------- PART 2 ----------------
L2 = [
 ("narrator", "[softly] আগের পর্বে, বোন রিমার বিয়ে ঠিক হলো। কিন্তু ওমানের কোম্পানি আমাকে ছুটি দিল না। বেতনও দুই মাস বন্ধ।"),
 ("narrator", "বিয়ের খরচ এক লাখ আশি হাজার টাকা। আব্বা উঠানের ভাঙা ভ্যানটা বেচে দিলেন বাইশ হাজারে। ফোনে শুধু বললেন, ওটা দিয়ে আর কী হবে।"),
 ("narrator", "রাতে বাবুল ভাই একটা গামছা পেতে বসলেন। ঘরের আটজন যে যা পারে দিল। কেউ দশ, কেউ বিশ রিয়াল। সবার বেতন বন্ধ, তবু একশো বিশ রিয়াল উঠল।"),
 ("rashed", "[crying] ভাই, আপনাদের নিজেদেরই তো চলে না।"),
 ("narrator", "বাবুল ভাই বললেন, আমার বোনের বিয়েতেও আমি ছিলাম না রে। তোর বোন মানে আমাদের সবার বোন।"),
 ("narrator", "তারপর দুধের কৌটাটা খুললাম। বাইশ মাসে ছেষট্টি রিয়াল। মাস্কাটের এক দোকান থেকে সবচেয়ে সুন্দর লাল শাড়িটা কিনলাম।"),
 ("rashed", "[softly] বাবুল ভাই, আপনি তো ছুটিতে যাইতেছেন। এইটা রিমার হাতে দিয়েন। বইলেন, ভাইয়া পাঠাইছে।"),
 ("narrator", "শাড়ি বাড়ি পৌঁছাল। সেই রাতেই রিমার ফোন। কাঁদতে কাঁদতে বলল, শাড়ি আসছে, তুমি আসো নাই কেন? তোমাকে ছাড়া আমি বিয়ে করব না।"),
 ("rashed", "[emotional] আমি আসব রে পাগলি। টিকিট পাইলেই আসব। তুই শুধু হাসিমুখে থাকিস।"),
 ("narrator", "জীবনে বোনকে ওই একটাই মিথ্যা বলেছি।"),
 ("narrator", "ষোলোই ফেব্রুয়ারি, শুক্রবার। বোনের বিয়ের দিন আমি এক অচেনা মানুষের বাড়ির দেয়ালে রঙ করছি। ওভারটাইম। টাকাটা দরকার।"),
 ("narrator", "দুপুর একটায় ভিডিও কল এল। উঠানে লাল নীল বাতি, কত মানুষ। আব্বা ক্রাচে ভর দিয়ে দাঁড়িয়ে মেহমান সামলাচ্ছেন। যে কাজটা ছিল আমার।"),
 ("narrator", "বিদায়ের সময় রিমা কারও হাত ধরল না। মায়ের হাত থেকে ফোনটা নিয়ে বুকে জড়িয়ে ধরল। আমি শুধু ওর কান্নার শব্দ শুনলাম।"),
 ("rashed", "[crying] রিমা, ভালো থাকিস বোন। ভাইয়ারে মাফ কইরা দিস।"),
 ("narrator", "তখনই একটা জিনিস চোখে পড়ল। রিমার গায়ে আমার লাল শাড়িটা নেই। পরে আছে মায়ের পুরনো হলুদ শাড়ি।"),
 ("narrator", "[sad] জিজ্ঞেস করার আগেই লাইন কেটে গেল। বাইশ মাস ধরে জমানো শাড়িটা বোন কেন পরল না? শেষ পর্ব কাল রাত নয়টায়। ফলো করে রাখুন।"),
]
SH2 = [
 S(1, "village", "sepia", [C("rima", 540, 1.1, "smile", **M)]),
 S(1, "office", "day", [C("manager", 320, 1.1, "stern", **M), C("rashed", 780, 1.05, "cry", flip=True, **W, **M)], at="কিন্তু ওমানের"),
 S(2, "camp", "night", [C("rashed", 540, 1.15, "worried", prop="headhold", **W, **M)], zoom=CLOSE),
 S(2, "village", "dusk", [C("abba", 540, 1.1, "sad", crutch=True, **M)], at="আব্বা উঠানের"),
 S(2, "village", "dusk", [C("abba", 540, 1.25, "sad", prop="phone", **M)], zoom=CLOSE, at="ফোনে শুধু"),
 S(3, "camp", "night", [C("w1", 250, 0.95, "smile", prop="cash", **M), C("babul", 540, 1.05, "smile", **W, **M), C("w3", 830, 0.95, "smile", flip=True, prop="cash", **M)]),
 S(3, "camp", "night", [C("babul", 340, 1.05, "smile", prop="cash", **W, **M), C("rashed", 760, 1.05, "cry", flip=True, **W, **M)], at="সবার বেতন"),
 S(4, "camp", "night", [C("rashed", 540, 1.25, "cry", prop="cash", **W)], zoom=TIGHT),
 S(5, "camp", "night", [C("babul", 540, 1.2, "sad", **W, **M)], zoom=CLOSE),
 S(5, "camp", "night", [C("babul", 360, 1.1, "smile", **W, **M), C("rashed", 740, 1.1, "cry", flip=True, **W, **M)], at="তোর বোন"),
 S(6, "camp", "night", [C("rashed", 540, 1.2, "smile", prop="cash", **W, **M)], zoom=CLOSE),
 S(6, "shop", "day", [C("rashed", 540, 1.1, "happy", prop="box", **M)], sign="শাড়ির দোকান", at="মাস্কাটের এক"),
 S(7, "camp", "day", [C("rashed", 360, 1.1, "smile", prop="box", **M), C("babul", 760, 1.05, "smile", flip=True, bag=True, **M)]),
 S(8, "village", "dusk", [C("babul", 320, 1.0, "smile", bag=True, **M), C("rima", 760, 1.0, "sad", flip=True, prop="box", **M)]),
 S(8, "bedroom", "night", [C("rima", 540, 1.2, "cry", prop="phone", **M)], zoom=CLOSE, at="সেই রাতেই"),
 S(9, "camp", "night", [C("rashed", 560, 1.25, "smile", prop="phone", **W)], zoom=CLOSE, inset=IN("rima", "cry", "রিমা")),
 S(10, "camp_window", "night", [C("rashed", 540, 1.2, "cry", **W, **M)], zoom=TIGHT),
 S(11, "site", "hot", [C("rashed", 540, 1.1, "sad", prop="wipe", **W, **M)]),
 S(12, "site", "hot", [C("rashed", 560, 1.2, "smile", prop="phone", **W, **M)], inset=IN("ma", "happy", "মা", video=True)),
 S(12, "wedding", "day", [C("ma", 760, 1.0, "smile", flip=True, **M), C("abba", 340, 1.05, "tired", crutch=True, **M)], at="আব্বা ক্রাচে"),
 S(13, "wedding", "dusk", [C("rimaw", 540, 1.1, "cry", prop="phone", **M), C("ma", 850, 0.95, "cry", flip=True, **M)], zoom=CLOSE),
 S(13, "site", "dusk", [C("rashed", 560, 1.25, "cry", prop="phone", **W, **M)], zoom=TIGHT, at="আমি শুধু"),
 S(14, "site", "dusk", [C("rashed", 560, 1.3, "cry", prop="phone", **W)], zoom=TIGHT, inset=IN("rimaw", "cry", "রিমা", video=True)),
 S(15, "site", "dusk", [C("rashed", 560, 1.2, "worried", prop="phone", **W, **M)], zoom=CLOSE, inset=IN("rimaw", "cry", "রিমা", video=True)),
 S(15, "wedding", "dusk", [C("rimaw", 540, 1.2, "cry", **M)], zoom=CLOSE, at="পরে আছে"),
 S(16, "site", "dusk", [C("rashed", 540, 1.2, "sad", prop="phone", **W, **M)], zoom=CLOSE),
 S(16, "camp_window", "night", [C("rashed", 540, 1.15, "cry", **W, **M)], at="বাইশ মাস"),
]
P[2] = dict(lines=L2, shots=SH2,
 caption_ig=("বিদায়ের সময় বোন কারও হাত ধরল না… ফোনটাকে বুকে জড়িয়ে ধরল 💔\n" + TITLE + " | পর্ব ২/৩\n\n"
  "কিন্তু ভাইয়ের পাঠানো লাল শাড়িটা রিমা পরল না কেন?\n\n"
  "শেষ পর্ব কাল রাত ৯টায়। ফলো করে রাখুন 🔔\n"
  "💬 প্রবাসে থেকে পরিবারের কাকে মিথ্যা বলেছেন, 'আমি ভালো আছি'? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="বিদায়ের সময় বোন ফোনটাকে জড়িয়ে ধরল 😢 | লাল শাড়ি 2 | Bangla Cartoon #shorts")

# ---------------- PART 3 ----------------
L3 = [
 ("narrator", "[softly] আগের পর্বে, বোনের বিয়ে দেখলাম ফোনের পর্দায়। কিন্তু আমার পাঠানো লাল শাড়িটা রিমা পরেনি।"),
 ("narrator", "কাউকে কিছু জিজ্ঞেস করিনি। ভাবলাম, শাড়িটা হয়তো সস্তা লেগেছে। হয়তো ভাইয়ের ওপর রাগ করেছে। লজ্জায় বুকটা ছোট হয়ে গেল।"),
 ("narrator", "এপ্রিলে বকেয়া বেতন পেলাম। দিনরাত কাজ করলাম। অক্টোবরে এনজিওর শেষ কিস্তি, মামার টাকা, বাবুল ভাইদের একশো বিশ রিয়াল, সব শোধ।"),
 ("narrator", "নভেম্বরে দুই মাসের ছুটি পেলাম। মাস্কাট থেকে ঢাকা, ঢাকা থেকে বাসে দাউদকান্দি। দুই বছর আট মাস পর বাড়ির উঠানে পা রাখলাম।"),
 ("rashed", "[emotional] মা… আব্বা… আমি আসছি।"),
 ("narrator", "মা অনেকক্ষণ জড়িয়ে ধরে কাঁদলেন। আব্বা ক্রাচটা ফেলে আমার কাঁধে হাত রাখলেন। বাড়িতে সবাই আছে। শুধু রিমার ঘরটা খালি।"),
 ("rashed", "[softly] মা, রিমা শাড়িটা পরল না ক্যান? পছন্দ হয় নাই?"),
 ("narrator", "মা কিছু বললেন না। ট্রাংকটা খুলে একটা প্যাকেট বের করলেন। আমার সেই লাল শাড়ি। ভাঁজটাও খোলা হয়নি। ওপরে রিমার হাতের লেখা একটা চিঠি।"),
 ("narrator", "ভাইয়া, তুমি কথা দিয়েছিলে শাড়িটা নিজের হাতে দেবে। তাই পরিনি। তুমি যেদিন আসবে, সেদিনই আমার আসল বিদায়।"),
 ("narrator", "[crying] পুরুষ মানুষ নাকি কাঁদে না। সেদিন রিমার খালি ঘরে বসে আমি বাচ্চাদের মতো কেঁদেছি।"),
 ("narrator", "পরদিন সকালে রিমা এল জামাইকে নিয়ে। উঠানে আমাকে দেখে থমকে দাঁড়াল। তারপর দৌড়ে এসে ছোটবেলার মতো আমার আঙুলটা ধরল।"),
 ("rashed", "[crying] নে পাগলি, তোর লাল শাড়ি। এইবার ভাইয়া নিজের হাতে দিলাম।"),
 ("narrator", "বিকেলে রিমা লাল শাড়ি পরে উঠানে এসে দাঁড়াল। আব্বা চোখ মুছলেন। আমি বোনের হাত ধরে হেঁটে হেঁটে ওকে শ্বশুরবাড়ি পৌঁছে দিলাম। যে বিদায়টা আমার পাওনা ছিল।"),
 ("narrator", "জানুয়ারিতে আবার ওমান ফিরলাম। এবার ঋণ নেই, নতুন চুক্তিতে বেতন একশো ষাট রিয়াল। আর দুধের কৌটায় এখন জমছে দাউদকান্দিতে নিজের একটা রঙের দোকান।"),
 ("rashed", "[happy] বাবুল ভাই, রিমা এখন স্কুলে পড়ায়! প্রথম বেতন দিয়া আমার জন্য একটা লাল শার্ট কিনছে!"),
 ("narrator", "[softly] প্রবাসী ভাই, আপনি যে বিয়েতে থাকতে পারেননি, সেই বিয়ের প্রতিটা বাতি আপনার ঘামে জ্বলেছিল। আপনার পরিবার সেটা জানে।"),
 ("narrator", "আজই বোনকে একটা ফোন দিন। আর কমেন্টে লিখুন, প্রবাসে থেকে কার বিয়েটা দেখতে পারেননি?"),
]
SH3 = [
 S(1, "site", "sepia", [C("rashed", 560, 1.2, "cry", prop="phone", **W, **M)], inset=IN("rimaw", "cry", "রিমা", video=True)),
 S(2, "camp_window", "night", [C("rashed", 540, 1.15, "sad", **W, **M)]),
 S(2, "camp", "night", [C("rashed", 540, 1.2, "cry", prop="headhold", **W, **M)], zoom=CLOSE, at="হয়তো ভাইয়ের"),
 S(3, "site", "hot", [C("rashed", 540, 1.1, "tired", prop="wipe", **W, **M)]),
 S(3, "camp", "night", [C("babul", 340, 1.05, "smile", **W, **M), C("rashed", 760, 1.05, "smile", flip=True, prop="cash", **W, **M)], at="অক্টোবরে এনজিওর"),
 S(4, "plane_seat", "day", [C("rashed", 540, 1.1, "smile", **M)]),
 S(4, "village", "dusk", [C("rashed", [240, 520], 1.05, "happy", pose="walk", bag=True, **M)], at="দুই বছর আট"),
 S(5, "village", "dusk", [C("rashed", 540, 1.25, "cry", bag=True)], zoom=CLOSE),
 S(6, "village", "dusk", [C("ma", 400, 1.05, "cry", **M), C("rashed", 640, 1.1, "cry", flip=True, **M)], zoom=CLOSE),
 S(6, "village", "dusk", [C("abba", 380, 1.1, "cry", **M), C("rashed", 680, 1.1, "sad", flip=True, **M)], at="আব্বা ক্রাচটা"),
 S(6, "bedroom", "night", [C("rashed", 700, 1.05, "sad", flip=True, **M)], at="শুধু রিমার"),
 S(7, "bedroom", "night", [C("rashed", 360, 1.1, "sad"), C("ma", 760, 1.0, "sad", flip=True, **M)]),
 S(8, "bedroom", "night", [C("ma", 540, 1.1, "sad", prop="box", **M)], zoom=CLOSE),
 S(8, "bedroom", "night", [C("rashed", 540, 1.2, "worried", prop="file", **M)], zoom=CLOSE, at="ওপরে রিমার"),
 S(9, "bedroom", "sepia", [C("rima", 540, 1.2, "cry", prop="box", **M)], zoom=CLOSE),
 S(9, "bedroom", "night", [C("rashed", 540, 1.25, "cry", prop="file", **M)], zoom=TIGHT, at="তুমি যেদিন"),
 S(10, "bedroom", "night", [C("rashed", 540, 1.2, "cry", prop="headhold", **M)], zoom=TIGHT),
 S(11, "village", "day", [C("jamai", 280, 1.0, "smile", **M), C("rima", 560, 1.0, "worried", **M)]),
 S(11, "village", "day", [C("rima", 420, 1.1, "cry", **M), C("rashed", 660, 1.15, "cry", flip=True, **M)], zoom=CLOSE, at="তারপর দৌড়ে"),
 S(12, "village", "day", [C("rashed", 360, 1.15, "cry", prop="box"), C("rima", 750, 1.05, "cry", flip=True, **M)], zoom=CLOSE),
 S(13, "village", "dusk", [C("rima", 540, 1.15, "smile", outfit="bride", **M)], zoom=CLOSE, fx="petals"),
 S(13, "village", "dusk", [C("abba", 340, 1.05, "cry", crutch=True, **M), C("ma", 760, 1.0, "smile", flip=True, **M)], at="আব্বা চোখ"),
 S(13, "road", "dusk", [C("rashed", [240, 480], 1.05, "smile", pose="walk", **M), C("rima", [480, 720], 1.0, "smile", pose="walk", outfit="bride", **M)], at="আমি বোনের"),
 S(14, "airport", "day", [C("rashed", [300, 600], 1.05, "smile", pose="walk", bag=True, **M)]),
 S(14, "camp", "night", [C("rashed", 540, 1.2, "smile", prop="cash", **W, **M)], zoom=CLOSE, at="আর দুধের"),
 S(15, "camp", "day", [C("rashed", 360, 1.1, "happy", prop="phone", **W), C("babul", 760, 1.05, "happy", flip=True, **W, **M)]),
 S(16, "camp_window", "night", [C("w2", 540, 1.1, "sad", prop="phone", **W, **M)]),
 S(16, "wedding", "night", [C("abba", 340, 1.0, "smile", crutch=True, **M), C("ma", 760, 1.0, "smile", flip=True, **M)], fx="petals", at="সেই বিয়ের"),
 S(17, "village", "dusk", [C("rashed", 380, 1.1, "smile", **M), C("rima", 720, 1.05, "happy", flip=True, outfit="bride", **M)]),
]
P[3] = dict(lines=L3, shots=SH3,
 caption_ig=("ট্রাংক খুলে মা বের করলেন সেই লাল শাড়ি… ভাঁজটাও খোলা হয়নি ❤️\n" + TITLE + " | পর্ব ৩/৩ (শেষ)\n\n"
  "'তুমি যেদিন আসবে, সেদিনই আমার আসল বিদায়।'\n\n"
  "প্রবাসী ভাই, আজই বোনকে একটা ফোন দিন।\n"
  "💬 প্রবাসে থেকে কার বিয়েটা দেখতে পারেননি? কমেন্টে লিখুন।\n\n" + FICTION + "\n" + FOLLOW + "\n\n" + TAGS),
 yt="লাল শাড়িটা বোন কেন পরেনি? ভাই ফিরে জানল 😢 | লাল শাড়ি 3 | Bangla Cartoon #shorts")

for n, p in P.items():
    lines = [{"id": i + 1, "who": w, "text": t} for i, (w, t) in enumerate(p["lines"])]
    for s in p["shots"]:  # every anchor must exist in its line
        if "at" in s: assert s["at"] in lines[s["line"] - 1]["text"], (n, s["line"], s["at"])
    ytcap = p["caption_ig"].split(FOLLOW)[0].rstrip() + "\nচ্যানেলটি সাবস্ক্রাইব করে রাখুন 🔔\n\n" + YTTAGS
    ep = {"story_id": 6, "part": n, "parts_total": 3, "series": "দূর পরবাসে", "title": TITLE, "timeline_note": TL,
          "chars": CHARS, "cast": CAST, "lines": lines, "shots": p["shots"], "caption_ig": p["caption_ig"],
          "caption_yt": ytcap, "yt_title": p["yt"],
          "note": "Single voice (eM84FpDatw6DWP4RF1iB) by scheduled-task rule: Rashed narrates in first person; others' words are reported."}
    json.dump(ep, open(f"cartoon/s6p{n}.json", "w"), ensure_ascii=False, indent=1)
    print(n, len(lines), "lines", sum(len(t) for _, t in p["lines"]), "chars", len(p["shots"]), "shots")
