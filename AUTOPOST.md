# Hourly autopost runbook: BiznessAtlas + School Management BD (+ Instagram)

The scheduled task runs every hour at :25 from 08:25 to 22:25 (Asia/Dhaka). Each run does TWO jobs, A then B:

- **Job A, BiznessAtlas**: fill the slot at the next full hour (09:00 ... 23:00). Posts alternate image, video, image, video...
  Post to the Facebook page **Biznessatlas** AND to Instagram **mdhasibdeveloper**, same content, same time.
- **Job B, School Management BD**: one short VIDEO (Bangla voiceover) at HH:30 of that same hour (09:30 ... 23:30).
  Post to the Facebook page **Schoolmanagementbd** AND to Instagram **mdhasibdeveloper**, same content, same time.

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
2. Buffer `get_account` for currentTime. A-slot = next full hour; B-slot = A-slot + 30 min. If A-slot is before 09:00 or after 23:00, stop.
3. `account_get_usage` (ElevenLabs). Credits left = character_limit - character_count.

## 1. Duplicate check (do this BEFORE choosing any topic; applies to both jobs)
For each Facebook page, `list_posts` for that channel with status sent + scheduled, dueAt from 3 days ago to 3 days ahead.
A topic is NOT allowed if any of those posts already covers the same idea: the same topic id (either type) in that brand's
history within the last 3 days, or a post whose text shares the topic's main theme/hook (e.g. "কার্টে ফেলে রাখা" abandoned cart,
"টেলিকলার", FAQ, ক্লিনিক সিরিয়াল, মার্কশিট in 3 clicks). Never put two posts with the same theme on the same page on the same day.
Pick the lowest-id allowed topic. If none is allowed, write 3-5 NEW topics (next ids, same fields, new angles) into
that brand's topics file using ONLY that brand's Allowed facts (headline lines ≤ 22 characters), then use the first new one.

## Funny opening (EVERY video, both brands; owner's instruction 2026-12-07)
Every video starts with a ~4 s funny skit before the normal scenes (make_video.py draws it when the topic has `funny`).
- If the topic has no `funny` field, write one into the topics file BEFORE rendering:
  `"funny": {"a_name": "<who asks>", "a": "<line, ≤ 45 chars>", "b_name": "<who answers>", "b": "<funny reply, ≤ 45 chars>", "punch": "<≤ 18 chars, e.g. চেনা চেনা লাগছে?>"}`
- A short, clean, relatable everyday situation (boss/customer/headmaster/parent vs. a stressed staff member) that shows the
  problem the topic solves. Light humour only: no insults, no politics/religion, no real people, no invented numbers or claims.
- The voiceover script STARTS with the funny bit in 1 short sentence (so the voice and the skit match), then the benefit lines,
  then the fixed ending. Script length 170-260 characters.
- Frames to check: 1s, 3s (skit), 7s, 13s, 18s, 22s (normal scenes are shifted by 4 s; video is 24 s).
- Vary the characters and jokes; never reuse the same joke on the same page within 7 days.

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
   Never reply to comments or messages yourself.

## Language
Every report and notification to the owner is in Bangla.

## Job A, BiznessAtlas (slot HH:00)
### A1. Slot and type
1. `list_posts` channels [Biznessatlas FB, Instagram] dueAt in [slot-59min, slot+59min], status scheduled or sent.
   A Biznessatlas FB post within 30 min of the slot means the slot is filled: skip creating it. (If that FB post was created
   by this automation and Instagram has nothing within 30 min of the slot, add the same post to Instagram.)
2. Type: most recent Biznessatlas FB post before the slot was a video/reel → IMAGE, otherwise → VIDEO.

### A2. IMAGE post
1. `python3 tools/make_image.py topics.json <id> posts/auto/<YYYY-MM-DD>-<HH>-image.png`. Look at it; fix overflowing text.
2. Commit + push. Wait until `curl -sI <raw url>` returns 200.
3. Buffer `create_post` TWICE (text = topic caption, mode `customScheduled`, dueAt = slot, schedulingType `automatic`,
   assets `[{image:{url:<raw url>, metadata:{altText:<headline>}}}]`):
   - Facebook Biznessatlas: metadata `{facebook:{type:"post"}}`
   - Instagram: metadata `{instagram:{type:"post", shouldShareToFeed:true}}`

### A3. VIDEO post (voice required, music quiet background only)
1. Script in natural spoken Bangla, 170-260 characters (funny opening sentence, 1-2 benefits, end with
   "BiznessAtlas, আপনার ব্যবসার AI কণ্ঠ। ডেমো দেখতে আজই ইনবক্স করুন।"). Only Allowed facts. Save as the topic's `script`.
2. `python3 tools/make_video.py topics.json <id> posts/auto/<YYYY-MM-DD>-<HH>-video.mp4`. Check frames (see Funny opening).
3. Commit + push; wait for raw URL 200.
4. **Voice and mix** below → `full_res_url`. Flow name "BiznessAtlas <date> <HH>:00".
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
4. Script in natural spoken Bangla, 170-260 characters (funny opening sentence, 1-2 benefits, end with
   "School Management BD, আপনার প্রতিষ্ঠান হোক স্মার্ট ও ডিজিটাল। বিস্তারিত জানতে ইনবক্স করুন।"). Only School Allowed facts.
   Save as the topic's `script`.
5. `python3 tools/make_video.py topics_school.json <id> posts/school/<YYYY-MM-DD>-<HH>30-video.mp4 school`
   (official School Management BD look from the owner: logo `assets/school_logo.png`, light sky background, navy text, royal blue, green "BD" and buttons, yellow tag; do not change). Check frames (see Funny opening).
6. Commit + push; wait for raw URL 200.
7. **Voice and mix** below → `full_res_url`. Flow name "SchoolMgmtBD <date> <HH>:30".
8. Buffer `create_post` TWICE (text = caption, mode `customScheduled`, dueAt = B-slot e.g. `2026-12-08T13:30:00+06:00`,
   schedulingType `automatic`, assets `[{video:{url:<full_res_url>, metadata:{title:<headline>}}}]`):
   - Facebook Schoolmanagementbd: `{facebook:{type:"reel"}}`
   - Instagram: `{instagram:{type:"reel", shouldShareToFeed:true}}`

## Voice and mix (both brands)
a. `creative_create_flow` (name as above).
b. `creative_generate_speech` prompt=script, voice and model above, generations_count 1, flow_id.
   Poll `creative_get_flow_run_status` every ~5 s until completed. Never start a second generation to retry.
c. `creative_attach_reference_file` url=<raw video url>, flow_id → video node id.
d. `creative_execute_sandbox` flow_id, wait_seconds 60, inputs: video node → `video.mp4`; speech generation_id → `voice.mp3`;
   music generation_id → `music.mp3`; command = the full contents of `tools/mix.sh`. Output node = mixed.mp4.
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
- Never change repository settings. Never generate new ElevenLabs music, images or AI video.

## Allowed facts: BiznessAtlas (from biznessatlas.com and the owner's demo video)
- AI calling agent for businesses in Bangladesh; speaks Bangla and English
- Confirms orders, payment reminders, books appointments, follows up leads, receives incoming calls
- Every call starts by saying the caller is an AI
- Works 24 hours, handles many calls at once
- Pricing model: pay only for talk time ("যতক্ষণ কথা, ততক্ষণ খরচ"), no calls means no cost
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
- NOT allowed (old offers): money-back guarantee, November discounts, any price
