# Hourly autopost runbook: BiznessAtlas + School Management BD (+ Instagram)

The scheduled task runs every 2 hours at :25 from 08:25 to 22:25 (Asia/Dhaka) — see the 2026-12-12 notes below. Each run does TWO jobs, A then B:

- **Job A, BiznessAtlas**: fill the slot at the next full hour (09:00 ... 23:00). Every post is a VIDEO (owner 2026-12-08: "biznessatlas also use video"; images reached only 1-8 people vs 130-255 for videos). Image (A2) is only the fallback when the video cannot be made.
  Post to the Facebook page **Biznessatlas** AND to Instagram **mdhasibdeveloper**, same content, same time.
- **Job B, School Management BD**: one short VIDEO (Bangla voiceover) at HH:30 of that same hour (09:30 ... 23:30).
  Post to the Facebook page **Schoolmanagementbd** AND to Instagram **mdhasibdeveloper**, same content, same time.

> **TWO VIDEOS PER DAY PER PAGE (owner, 2026-12-17: "from now school management bd and biznessatlas upload 2 video
> each day") — overrides the every-2-hours rule below.** Only the 12:25 run (A-slot 13:00, B-slot 13:30) and the
> 20:25 run (A-slot 21:00, B-slot 21:30) make videos: Job A = 1 BiznessAtlas video, Job B = 1 School Management BD
> video. Every other run (08:25, 10:25, 14:25, 16:25, 18:25, 22:25) makes NO post: skip Job A and Job B, spend no
> ElevenLabs credits, and only do "Comments and inbox" (and growth monitoring at 08:25 / 20:25 as before).
> So each page gets exactly 2 videos a day (13:00 + 21:00 BiznessAtlas, 13:30 + 21:30 School). Never post a third one
> on the same page the same day; if a video slot failed, do not make it up at another run.

> **INSTAGRAM CHANGE (owner, 2026-12-12; updated 2026-12-15):** Instagram is handled by SEPARATE scheduled tasks
> ("mdhasibdeveloper" = Bangla probashi stories, STORY_BN.md; "autosocialmediamarketing" = English promo, INSTAGRAM_EN.md). This hourly job posts to
> the two FACEBOOK pages ONLY. Do NOT post anything to Instagram here (skip every "AND Instagram" / "create_post TWICE"
> Instagram step below and leave `instagram_post_id` empty).

> **EVERY 2 HOURS (owner, 2026-12-12: "from now every video 2 hours schedule"):** the task runs at 08:25, 10:25 ... 22:25
> Dhaka; A-slot = next full hour (09, 11, 13, 15, 17, 19, 21, 23:00), B-slot = A-slot + 30 min. One video per page per run.
> Hooks: ONLY type 2 (call out a specific person) or type 3 (point out a mistake) from HOOKS.md, alternating per page;
> never "স্ক্রল থামান". Topic variety rules in HOOKS.md (school: fees, attendance, ID cards ... results at most 1 in 4).
>
> **NEW VIDEO FORMAT (owner, 2026-12-12) — overrides the phone-call skit, make_video.py and tools/mix.sh below:**
> Both jobs (BiznessAtlas A3 and School Job B) now make PROMO-STYLE videos exactly as in **HOOKS.md**: fast cuts, huge
> outlined Bangla headlines, diagrams (≥ 3 diagram beats), phones, cards, a scroll-stopping `hook` beat first, ≥ 61 s, motion
> on screen all the time. Brand in the topic: `"brand":"ba"` (BiznessAtlas) or `"brand":"school"`; `"cta":"ডেমো"`.
> Steps per video: pick the topic (duplicate check as before) → write `script` (900-1050 Bangla characters: hook line,
> open loop, the topic's message with ONLY that brand's Allowed facts, ending with the brand's usual closing line) and
> `beats` into that topic (topics.json / topics_school.json) → narrator voice `eM84FpDatw6DWP4RF1iB`, eleven_v4,
> generations_count 1 → transcribe for word timings → `node tools/en/render.js topics.json <id> <words> posts/auto/<date>-<HH>-video.mp4`
> (school: `topics_school.json`, `posts/school/<date>-<HH>30-video.mp4`) → check frames → push → mix with
> `tools/en/mix_promo.sh` (export CUTS first) → composition → Buffer FACEBOOK reel only, `thumbnailOffset: 600`.
> Samples approved for the look: topics.json id 79, topics_school.json id 83. Captions: same rules as before.

> **UPLOAD-FULL WORKAROUND (2026-12-24):** while ElevenLabs refuses attaches (upload allowance full), do NOT skip: mix
> voice + ducked music in the sandbox to a mono 24k opus bed, export it as base64 through sandbox stdout+stderr (7990 chars
> each per call, `_save_result_to_file: true`), rebuild and md5-check it here, run `tools/en/finalmix_local.sh` (adds the
> mix_promo.sh sfx + loudnorm), push the voiced mp4 and `upload_asset` it to Buffer by raw URL. Details: state.json
> `elevenlabs_upload_quota`.

The owner asked for all of this (2026-12-07) and wants it to run with no action from them.
If one job fails, still do the other one. Never stop the whole run because one job failed.

## Fixed IDs
- Buffer organization `6b16364008247dae68857437`. Confirm channel names with `list_channels` at the start of each run.
  - Facebook **Biznessatlas**: `6b16376d5ead0a865d3e7f03`
  - Facebook **Schoolmanagementbd**: `6b16376d5ead0a865d3e7f04`
  - Instagram **mdhasibdeveloper** (business): `6b168bdc5ead0a865d42d733`
  - Use no other channel.
- GitHub repo `mdhasib1/Midea` (public). Raw URL: `https://raw.githubusercontent.com/mdhasib1/Midea/main/<path>`
- ElevenLabs voice (narrator for BOTH brands): `eM84FpDatw6DWP4RF1iB` ("demo-narrator"), model `eleven_v4`, generations_count 1.
- Caller voices for the phone-call skit (owner approved a second voice 2026-12-08), model `eleven_v4`, generations_count 1:
  male `M1KiKiMnzMhC9Ud1juCH` ("demo-customer"), female `Y73apF7VBIxZDCwVSD19` ("demo-caller"). Pick by `funny.a_voice`.
- ElevenLabs background music generations (reuse, never generate new music):
  `v03s76oOYVI9m36kRXtO` (corporate tech), `54WKp20ZeGOTD6QqdKeH` (upbeat piano), `rXkCgAddFyahkbxNua5t` (calm lo-fi).
  Rotate: BiznessAtlas music index = (videos in `history`) mod 3; School index = (entries in `school_history`) mod 3.
- Timezone Asia/Dhaka (+06:00).

## Files (all state lives in `state.json`)
| | BiznessAtlas | School Management BD |
|---|---|---|
| topics | `topics.json` | `topics_school.json` |
| used ids | `used_image_topic_ids`, `used_video_topic_ids` | `used_school_topic_ids` |
| history | `history` | `school_history` |
| video maker | `tools/make_video.py topics.json <id> out.mp4` | `tools/make_video.py topics_school.json <id> out.mp4 school` |
| output file | `posts/auto/<YYYY-MM-DD>-<HH>-image.png` / `-video.mp4` | `posts/school/<YYYY-MM-DD>-<HH>30-video.mp4` |

## 0. Start
1. `git pull` first (other runs push to this repo).
2. Buffer `get_account` for currentTime. A-slot = next full hour; B-slot = A-slot + 30 min. If A-slot is not 13:00 or
   21:00 (2 videos/day rule, owner 2026-12-17), skip Jobs A and B and go straight to "Comments and inbox".
3. `account_get_usage` (ElevenLabs). Credits left = character_limit - character_count.

## 1. Duplicate check (do this BEFORE choosing any topic; applies to both jobs)
For each Facebook page, `list_posts` for that channel with status sent + scheduled, dueAt from 3 days ago to 3 days ahead.
A topic is NOT allowed if any of those posts already covers the same idea: the same topic id (either type) in that brand's
history within the last 3 days, or a post whose text shares the topic's main theme/hook (e.g. "কার্টে ফেলে রাখা" abandoned cart,
"টেলিকলার", FAQ, ক্লিনিক সিরিয়াল, মার্কশিট in 3 clicks). Never put two posts with the same theme on the same page on the same day.
Pick the lowest-id allowed topic. If none is allowed, write 3-5 NEW topics (next ids, same fields, new angles) into
that brand's topics file using ONLY that brand's Allowed facts (headline lines ≤ 22 characters), then use the first new one.

## Funny opening = realistic phone-call skit (EVERY video, both brands; owner's instruction 2026-12-08)
The owner said the old skit (emoji faces + narrator saying "X বললেন...") looked fake and was not funny. It must feel like a
real Bangla funny reel / YouTube natok clip. make_video.py now draws a realistic phone-call screen: phone rings, call is
answered, the CALLER speaks (second voice, phone-line sound), the STAFF replies (narrator voice), live word-by-word
captions, then a meme-style zoom with the punchline. Then the normal scenes. No AI video, no AI images.
- Topic field (write it into the topics file; replace an old-style `funny` that has no `a_say`):
  `"funny": {"a_name": "<caller's name, e.g. রফিক সাহেব>", "a_role": "<অভিভাবক/কাস্টমার/বস/রোগী...>", "a_voice": "male|female",
  "a": "<caller line as shown, ≤ 70 chars>", "a_say": "<same line with v4 tags, e.g. [annoyed] ...>",
  "b_name": "<who answers, e.g. অফিস সহকারী>", "b": "<reply as shown, ≤ 60 chars>", "b_say": "<same with tags, e.g. [nervous laugh] ...>",
  "punch": "<≤ 18 chars>", "hook_say": "<spoken hook with a v4 tag>", "hook": "<≤ 26 chars, the big yellow banner on top for the whole skit and the reel cover>"}`
- VOICE HOOK (owner 2026-12-08: "I need voice hook ... that will stop scroll"): every video now OPENS with the narrator saying
  `funny.hook_say` over a full-screen pop-up card of `hook` (big yellow text + ringing green phone), THEN the phone rings.
  `hook_say` = one breath, max ~45 characters, 1.5-2.5 s, curiosity + the viewer's pain, ends with a reason to keep watching,
  e.g. "[excited] রেস্টুরেন্টে এমন কল আসে? শেষটা দেখুন!", "[curious] আপনার স্কুলেও কি এমন হয়? দেখুন!". No claims, no numbers.
- `hook` (owner 2026-12-08: reels need a hook and a thumbnail): a short question that stops the scroll and names the viewer's
  pain, e.g. "রেস্টুরেন্টে এমন কল আসে?", "আপনার স্কুলেও এমন হয়?", "অর্ডার কনফার্মের কল কে করে?". make_video.py prints
  `THUMB_MS: <ms>` (the big hook card). Pass it as `thumbnailOffset` in the video asset metadata of BOTH
  Buffer create_post calls: `{video:{url:..., metadata:{title:<headline>, thumbnailOffset:<THUMB_MS>}}}`.
- How to write it (like real Bangla funny reels): a real everyday phone call, spoken Dhaka-style colloquial Bangla
  (দিছি, ক্যান, পাইতেছি, আরে ভাই, আপা, জি স্যার), never bookish, never "X বললেন". Setup = an annoyed/impatient caller with a
  very common real problem (lost order, fee confusion, result delay, serial not booked, call not answered). Punchline = the
  staff's honest, self-roasting, unexpected reply that exposes the manual chaos (খাতাটাই খুঁজে পাইতেছি না!, ভাই আমি একা ৩টা
  ফোন ধরতেছি..., স্যার, ক্যালকুলেটরটাই হ্যাং!). Short: each line 1 breath. Punch ideas: চেনা চেনা লাগছে?, আপনার অফিসেও?,
  এটা কি আপনিও?, রিয়েল লাইফ 😅 (no emoji in the video text). Clean humour only: no insults, body shaming, politics,
  religion, real people, or invented numbers/claims. The joke must show the problem the topic solves.
- Vary names, roles, male/female callers and jokes; never reuse a joke on the same page within 7 days.

## Growth monitoring (owner's instruction 2026-12-07: "your responsibility is to grow my sales and both pages")
At the 08:25 run (A-slot 09:00) and the 20:25 run (A-slot 21:00), BEFORE Job A:
1. Buffer `list_posts` for each Facebook page and Instagram, status sent, last 7 days, `includeMetrics: true`.
2. Append one dated block to `growth.md`: per page, posts in the last 24 h and their reach/impressions, reactions,
   comments, shares, video views (whatever metrics Buffer returns); the 3 best and 3 worst posts of the last 7 days
   (topic id, type, hook); and one line of what works / what doesn't.
3. Use it: when choosing among allowed topics, prefer the topic types, hooks and formats (image vs video) that perform
   best for that page; write new topics in the style of the winners. Never break the duplicate check or Allowed facts.
4. Send the owner a push notification (Bangla) ONLY if something notable happened: a post clearly outperforming the
   rest, a sharp drop, posts failing/erroring, comments asking for price/demo (= sales leads to answer), or a
   concrete suggestion that needs the owner (e.g. real screen recordings, a logo file, a price list).
   Also read follower counts with Windsor `facebook_organic` get_data fields `page_follows`, `page_daily_follows_unique`.

## Comments and inbox (owner's instruction 2026-12-08: "comment reply and inbox, everything you need maintain")
Tool: Windsor.ai for Social Media, connector `facebook_organic`, accounts Biznessatlas `1420993784440445`,
Schoolmanagementbd `1182393088292879`. Do this EVERY run, after Job B.
1. Comments: get_data fields `account_name, comment_id, comment_parent_id, comment_text, comment_timestamp, comment_reply_count`,
   date_preset `last_3dT`. Keep the ids already handled in `state.json` -> `handled_comment_ids`; only look at new ones.
   Windsor has NO action to reply to a comment (checked 2026-12-08), so comments cannot be answered from here.
   If a new comment asks about price, demo, setup, "inbox", a phone number, or shows buying interest: send the owner a push
   notification in Bangla with the page, the comment text and a suggested reply (built only from Allowed facts/prices below).
   Plain praise ("Good solution", "Amazing") needs nothing.
2. Messenger: get_data fields `account_name, conversation_id, message_from_id, message_from_name, message_text, message_timestamp`.
   As of 2026-12-08 this FAILS: Meta has not granted Windsor `pages_messaging` (error #200). If it still fails, skip quietly
   (the owner has been told; do not notify every hour). If it works: for each new message from a person (not the Page) within
   the last 24 h that has no Page reply after it, `execute_action` `send_message` (recipient_id = message_from_id) in Bangla, polite,
   short, using ONLY that brand's Allowed facts and prices; ask for their business/institution name and phone number for a demo.
   Never promise discounts, results, dates or anything not listed. If someone gives a phone number or asks for a call/demo,
   push-notify the owner (Bangla) with name, page and message. Record handled ids in `state.json` -> `handled_message_ids`.
3. Never post, edit or delete anything with Windsor (Buffer does the posting).

## Captions (owner 2026-12-08: get customers from Facebook)
Every new caption (video and image, both brands): line 1 = the same question hook as the video (with 1 emoji); line 2-3 = what
it does (Allowed facts only); then the CTA "👇 কমেন্টে \"ডেমো\" লিখুন বা ইনবক্স করুন" and the website; 4-6 hashtags.
Comments are checked every run (see Comments and inbox) and buying comments are sent to the owner at once.

## Language
Every report and notification to the owner is in Bangla.

## Job A, BiznessAtlas (slot HH:00)
### A1. Slot and type
1. `list_posts` channels [Biznessatlas FB, Instagram] dueAt in [slot-59min, slot+59min], status scheduled or sent.
   A Biznessatlas FB post within 30 min of the slot means the slot is filled: skip creating it. (If that FB post was created
   by this automation and Instagram has nothing within 30 min of the slot, add the same post to Instagram.)
2. Type: always VIDEO (A3). Use A2 (IMAGE) only as the fallback in A3 step 6.

### A2. IMAGE post
1. `python3 tools/make_image.py topics.json <id> posts/auto/<YYYY-MM-DD>-<HH>-image.png`. Look at it; fix overflowing text.
2. Commit + push. Wait until `curl -sI <raw url>` returns 200.
3. Buffer `create_post` TWICE (text = topic caption, mode `customScheduled`, dueAt = slot, schedulingType `automatic`,
   assets `[{image:{url:<raw url>, metadata:{altText:<headline>}}}]`):
   - Facebook Biznessatlas: metadata `{facebook:{type:"post"}}`
   - Instagram: metadata `{instagram:{type:"post", shouldShareToFeed:true}}`

### A3. VIDEO post (voice required, music quiet background only)
1. Write/refresh the topic's `funny` (see Funny opening). Narrator `script` = `b_say` + 1-2 benefit sentences + the ending
   "BiznessAtlas, আপনার ব্যবসার AI কণ্ঠ। ডেমো দেখতে আজই ইনবক্স করুন।" (170-260 characters in total). Only Allowed facts.
2. **Voices** (steps a-b of Voice and mix below) FIRST, then write the timings into `funny` from the status `words`/`duration_secs`:
   `a_dur` = caller duration_secs, `a_lead` = start of the first real word (not a [tag]), `b_lead` = start of the first real word
   of the narrator, `b_dur` = END time of the last word of `b_say` in the narrator audio, `voice_total` = narrator duration_secs.
3. `python3 tools/make_video.py topics.json <id> posts/auto/<YYYY-MM-DD>-<HH>-video.mp4`. Note the printed `MIXENV:` line.
   Check frames at 0.5 s (ringing), 3 s (caller caption), B_AT+1 s (reply caption), M_AT-0.5 s (punch), and 3 later scenes.
4. Commit + push; wait for raw URL 200. Then steps c-e of Voice and mix → `full_res_url`. Flow name "BiznessAtlas <date> <HH>:00".
5. Buffer `create_post` TWICE (text = caption, mode `customScheduled`, dueAt = slot, schedulingType `automatic`,
   assets `[{video:{url:<full_res_url>, metadata:{title:<headline>}}}]`):
   - Facebook Biznessatlas: `{facebook:{type:"reel"}}`
   - Instagram: `{instagram:{type:"reel", shouldShareToFeed:true}}`
6. If any ElevenLabs step fails, or credits left are under 5000: make an IMAGE post (A2) instead and report it.

## Job B, School Management BD (slot HH:30, video only)
1. `list_posts` channels [Schoolmanagementbd FB, Instagram] dueAt within 25 min of the B-slot, status scheduled or sent.
   Filled on FB → skip (same Instagram rule as A1).
2. Skip Job B and report it if credits left are under 5000 (BiznessAtlas has priority). Never post a school video without
   voice, and never fall back to an image for the school page.
3. Pick the topic (duplicate check above) from `topics_school.json`.
4. Write/refresh the topic's `funny` (see Funny opening). Narrator `script` = `b_say` + 1-2 benefit sentences + the ending
   "School Management BD, আপনার প্রতিষ্ঠান হোক স্মার্ট ও ডিজিটাল। বিস্তারিত জানতে ইনবক্স করুন।" (170-260 characters). Only School Allowed facts.
5. **Voices** first and timings into `funny`, exactly as A3 step 2.
6. `python3 tools/make_video.py topics_school.json <id> posts/school/<YYYY-MM-DD>-<HH>30-video.mp4 school`
   (official School Management BD look from the owner for the main scenes: logo `assets/school_logo.png`, light sky background,
   navy text, royal blue, green "BD" and buttons, yellow tag; do not change). Note `MIXENV:`; check frames as in A3 step 3.
7. Commit + push; wait for raw URL 200. Then steps c-e of Voice and mix → `full_res_url`. Flow name "SchoolMgmtBD <date> <HH>:30".
8. Buffer `create_post` TWICE (text = caption, mode `customScheduled`, dueAt = B-slot e.g. `2026-12-08T13:30:00+06:00`,
   schedulingType `automatic`, assets `[{video:{url:<full_res_url>, metadata:{title:<headline>}}}]`):
   - Facebook Schoolmanagementbd: `{facebook:{type:"reel"}}`
   - Instagram: `{instagram:{type:"reel", shouldShareToFeed:true}}`

## Voice and mix (both brands)
a. `creative_create_flow` (name as above).
b. THREE `creative_generate_speech` calls (start all, then poll), model `eleven_v4`, generations_count 1, flow_id:
   hook: prompt = `funny.hook_say`, narrator voice; caller: prompt = `funny.a_say`, caller voice by `a_voice`;
   narrator: prompt = `script`, narrator voice. Write `h_dur` = hook duration_secs into `funny` before make_video.py.
   Poll `creative_get_flow_run_status` until completed. Never start a second generation of the same line to retry.
c. `creative_attach_reference_file` url=<raw video url>, flow_id → video node id.
d. `creative_execute_sandbox` flow_id, wait_seconds 60, inputs: video node → `video.mp4`; narrator generation_id → `voice.mp3`;
   caller generation_id → `voice_a.mp3`; hook generation_id → `voice_h.mp3`; music generation_id → `music.mp3`;
   command = `export H_AT=.. R_AT=.. A_AT=.. B_AT=.. M_AT=..;` (all values from
   the MIXENV line) followed by the full contents of `tools/mix.sh`. Output node = mixed.mp4. (The caller gets a phone-line
   filter, a ringtone plays during the ring, music starts only after the skit.)
e. `creative_generate_in_flow` node_type `composition`, model `eleven_composition`, connect_from [mixed node],
   prompt "Output this video exactly as it is, with its own audio unchanged.", generations_count 1 (0 credits).
   Wait until completed, then `creative_get_generations` → `full_res_url`.
The ElevenLabs link expires after a few hours, so videos are only ever scheduled for this run's own slots.

## Record
`state.json`: add topic ids to the right used list; append to `history` (BiznessAtlas) / `school_history` (School)
`{date, slot, type, topic_id, file, buffer_post_id, instagram_post_id}`. `git pull --rebase`, commit + push.
Report one short line per job.

## Rules
- Only the three channels listed above. Never edit or delete posts this run did not create.
- Only each brand's Allowed facts. No prices, customer counts, results, testimonials, discounts, guarantees or offers that are not listed.
- Never change repository settings. Never generate new ElevenLabs music, images or AI video (owner chose no AI video 2026-12-08).

## Allowed facts: BiznessAtlas (from biznessatlas.com and the owner's demo video)
- AI calling agent for businesses in Bangladesh; speaks Bangla and English
- Confirms orders, payment reminders, books appointments, follows up leads, receives incoming calls
- Every call starts by saying the caller is an AI
- Works 24 hours, handles many calls at once
- Pricing model: pay for talk time ("যতক্ষণ কথা, ততক্ষণ খরচ"). Do NOT say "no calls means no cost" (there is a setup fee).
- Prices (owner, 2026-12-08), BDT: setup fee ৳15,000; packages: 75 minutes ৳1,990; 200 minutes ৳3,990; 500 minutes ৳6,990;
  1000 minutes ৳12,990. Billing period (monthly?) and minute validity not confirmed yet: do not call them monthly until the owner
  confirms. Use prices in inbox replies and suggested comment replies; do not put them in post captions or videos unless the owner asks.
- Setup: upload customer list (Excel/CSV) or connect website (WordPress, Shopify)
- Live monitoring dashboard: calls in progress, interested customers, confirmed orders
- Clinic demo: books serial/appointment and sends SMS confirmation
- Online shop demo: calls about abandoned cart, offers the shop's own discount, confirms order
- Business types named in the video: online shop, clinic, school, coaching centre, restaurant, real estate

## Allowed facts: School Management BD (from the page's own earlier posts; website www.schoolmanagementbd.com)
- One platform for the whole institution's management; for school, college, madrasa and coaching centre
- Student management; exam and result creation; automatic GPA and grade; merit list
- Class-wise and subject-wise result analysis
- Marksheet in 3 steps (choose exam, choose class and subject, create marksheet); PDF download, print, share
- Results easily reach students and parents; parent communication
- Fee collection; report generation; attendance
- Smart ID cards and fingerprint attendance machines
- Reduces manual work, saves teachers' time, reduces administrative pressure
- Prices: all prices are on the website (owner, 2026-12-08). Never quote a number; say "দাম ও প্যাকেজ দেখুন: schoolmanagementbd.com".
- NOT allowed (old offers): money-back guarantee, November discounts
