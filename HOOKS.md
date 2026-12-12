# Scroll-stopping hooks + promo video rules (owner, 2026-12-12) — used by ALL brands (EN Instagram, BiznessAtlas, School Management BD)

Owner: "I need hook that stop scrolling — right now you using hook that not stop scrolling", "video length minimum 1 minute",
"keep visual something in video always", "you removed visual diagram animation — bring it back", "follow this style" (fast-cut promo).

## The first 2 seconds (most important)
- Beat 1 is ALWAYS `{type:"hook"}`: visible from frame 0, kicker + 2-3 huge lines that SLAM in with screen shake, hazard
  stripes and an impact boom (mix_promo.sh adds the boom). No logo, no greeting, no brand name first.
- The first spoken line (≤ 9 words, said in under 2 s) must be a PATTERN INTERRUPT + the viewer's PAIN. Use one formula:
  1. Call-out: "Stop scrolling if you run a ___ and still ___." / "স্ক্রল থামান! আপনার ___ কি এখনো ___?"
  2. Painful truth: "You're losing customers every night — and you don't even know it." / "প্রতিদিন রাতে কাস্টমার হারাচ্ছেন, জানেনই না!"
  3. Mistake: "This one mistake is killing your ___." / "এই একটা ভুলেই আপনার ___ পিছিয়ে যাচ্ছে।"
  4. Contrast: "Your competitor posts every day. You post once a month." / "আপনার প্রতিযোগী প্রতিদিন ___, আর আপনি?"
  5. Relatable scene: "Order comes in… and nobody calls the customer back." / "রেজাল্টের আগের রাত, শিক্ষকরা এখনো ক্যালকুলেটর হাতে?"
  Then within 2-6 s an open loop: "so watch till the end" / "শেষ পর্যন্ত দেখুন" (or "here's the fix in 60 seconds" without numbers we can't back).
- Never reuse the same hook formula twice in a row on the same page. No clickbait lies, no invented numbers/results/guarantees.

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
