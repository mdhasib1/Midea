# Scroll-stopping hooks + promo video rules (owner, 2026-12-12) — used by ALL brands (EN Instagram, BiznessAtlas, School Management BD)

Owner: "I need hook that stop scrolling — right now you using hook that not stop scrolling", "video length minimum 1 minute",
"keep visual something in video always", "you removed visual diagram animation — bring it back", "follow this style" (fast-cut promo).

## The first 2 seconds (owner 2026-12-12: "I like 2 and 3 — use this hook base video")
- Do NOT use "স্ক্রল থামান" / "Stop scrolling" anywhere (owner: weak, everybody ignores it).
- Beat 1 is ALWAYS `{type:"hook"}`: visible from frame 0, lines SLAM in with shake + hazard stripes + boom. The yellow
  `kicker` is a short audience tag or mistake tag (e.g. "অনলাইন শপ মালিক", "প্রধান শিক্ষক", "এই ভুলটা করছেন?",
  "SHOP OWNERS", "THIS MISTAKE"), never "স্ক্রল থামান".
- The first spoken line (≤ 10 words, under ~2.5 s) uses ONLY one of these two formulas, alternating on each page
  (record `hook_type` 2 or 3 in history; never the same type twice in a row on a page):
  **Type 2 — call out a specific person ("this is about me"):**
   BA: "অনলাইন শপের মালিক ভাই, এই ভিডিওটা শুধু আপনার জন্য।" / "ক্লিনিক চালান? রোগীর সিরিয়ালের ঝামেলা নিয়ে এই ৬০ সেকেন্ড দেখুন।" /
       "রেস্টুরেন্টের মালিক হলে এটা মিস করবেন না।"
   School: "স্কুলের প্রধান শিক্ষক হলে এই ভিডিওটা মিস করবেন না।" / "মাদ্রাসা পরিচালক ভাই, এটা আপনার জন্য।" /
       "কোচিং সেন্টার চালান? ফি-এর হিসাব নিয়ে এটা দেখুন।"
   EN: "Small business owner? This one's for you." / "Real estate agents — don't skip this." / "Coaches, watch this before your next post."
  **Type 3 — point out a mistake ("am I doing this wrong?"):**
   BA: "এই একটা ভুলের জন্য আপনার অনেক অর্ডার ক্যানসেল হচ্ছে।" / "কাস্টমারকে দেরিতে কল দেওয়া, এই ভুলেই বিক্রি হারাচ্ছেন।"
   School: "বেশিরভাগ স্কুল ফি আদায়ে এই ভুলটা করে।" / "খাতায় হাজিরা রাখা, এই ভুলেই অভিভাবকের আস্থা কমছে।"
   EN: "This one mistake is killing your Instagram reach." / "Most businesses make this mistake with their website."
  Then within 2-6 s an open loop ("শেষ পর্যন্ত দেখুন, সমাধান আছে" / "stay till the end — here's the fix").
- Example numbers in hooks only if they are true Allowed facts; otherwise say "অনেক", "বেশিরভাগ", "many", "most".
  No clickbait lies, no invented results or guarantees.

## Topic variety (owner 2026-12-12: "not only results — talk fees and lot of other reasons")
- School Management BD: rotate through ALL features: ফি কালেকশন, হাজিরা, ফিঙ্গারপ্রিন্ট হাজিরা মেশিন, স্মার্ট আইডি কার্ড,
  শিক্ষার্থী ম্যানেজমেন্ট/ভর্তির তথ্য, অভিভাবক যোগাযোগ, রিপোর্ট তৈরি, প্রশাসনিক চাপ ও শিক্ষকের সময়, মাদ্রাসা/কলেজ/কোচিং,
  রেজাল্ট/মার্কশিট/GPA/মেধাতালিকা/বিশ্লেষণ. Results-type themes at most 1 of every 4 school videos; never the same feature
  twice in a row. Each video focuses on ONE main feature (the diagrams explain that feature), then 1 beat "সাথে আরও আছে".
- BiznessAtlas: rotate order confirmation, payment reminders, clinic serial/appointments, lead follow-up, incoming calls 24 h,
  abandoned cart, setup (Excel/CSV, WordPress/Shopify), live dashboard, talk-time pricing, and each business type
  (online shop, clinic, school, coaching, restaurant, real estate). Never the same theme twice in a row.
- English: rotate automation, video editing, web, MLM, growth, software and audiences (see INSTAGRAM_EN.md).

## Length and pacing
- Video ≥ 61 s (render.js enforces 61 s minimum; the voice itself should be 58-66 s):
  English 175-195 words (~1000-1150 characters), Bangla 900-1050 characters.
- A new beat every 2-4 s (14-18 beats). Every beat must have motion all the time (particles, floating, typing, drawing lines).
- At least 3 DIAGRAM beats per video (`hub`, `flow`, `branch`, `timeline`, `tree`) + phones/cards/headlines in between.
- Last beats: CTA phone `{type:"phone", screen:"dm", word:<CTA>}` then `{type:"outro"}`.

## Beat types (tools/en/promo.html)
hook {kicker, lines, icon?, echo, size?} · headline {bg, echo, kicker?, lines, top?, size?, icon?, icon_at?, sub?, sub_at?, pills?[{t,icon,at,x?,y?}]}
· phone {bg, echo, screen: reels|editor|calendar|dashboard|list|call|dm, lines, label?, label_c?, label_at?, flat?, title?, rows?(list), kpis?(dashboard), status?(call), word?(dm)}
· cards {echo, lines, items[2-4 {label, icon, at}]}
· hub {bg, echo, lines, center, center_icon, nodes[2-6 {label, icon, at}], r?}
· flow {bg, echo, kicker?, lines, steps[3-4 {label, desc?, icon, at}]}
· branch {bg, echo, lines, root{label,icon}, children[3 {label, icon, at}], leaf_of?, leaves?[≤2 {label, at}]}
· timeline {bg, echo, lines, steps[4 {label, icon, at}]} · tree {bg, echo, lines, root, at_l2, at_l3, features[≤4 {label, icon, at}]}
· outro {}
bg: blue|red|teal|green|navy|purple (red = problem). Line colours c: w|y|g|r|c. Keep each line ≤ 14 characters (Bangla ≤ 16).
`at` = a word/phrase from the script (matched in order after the beat's own start; Bangla works).
Topic needs `brand` ("en" | "ba" | "school"), `cta`, `script`, `beats`, `caption`.

## Render + mix
1. Voice (generations_count 1). 2. Word timings: `creative_transcribe_audio` (eleven_scribe_v1, connect_from = tts node; 0 credits)
   → save words JSON [{text,start,end}]. 3. `node tools/en/render.js <topics file> <id> <words> <out.mp4> --frames ...` → LOOK at
   frames (no overlaps, hook readable at 0.5 s), then full render (prints END and CUTS). 4. push → raw URL 200 → attach →
   sandbox: `export CUTS="...";` + full tools/en/mix_promo.sh (video.mp4, voice.mp3, music.mp3) → composition → full_res_url.
