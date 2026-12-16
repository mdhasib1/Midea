# Instagram @mdhasibdeveloper — Bangla cartoon story job (runbook, rewritten 2026-12-16)

The 2026-12-16 HOLD is LIFTED (owner, 2026-12-16 19:50 Dhaka: "each day multiple stories, each story one part; when a
story finishes go to the next; more realistic, more emotional, better animation; also business stories; start now").

## OWNER RULES — ALWAYS FOLLOW
1. Talk to the owner in Bangla. Push notifications are one short English line.
2. Story logic must be realistic and possible: check the timeline (ages, years, who is where), customs (Muslim burial the
   same day, village life, Eid, wedding customs), travel (flight → bus → CNG), work rules (visa/akama, leave after ~2
   years, passport kept by company, salary delays), money (realistic taka amounts: loan 50,000-5,00,000 ৳, NGO kisti
   weekly, rent, a tea cup 10-15 ৳). Write a `timeline_note` in every episode file before writing lines. Nothing
   impossible (e.g. a child born while the father never came home).
3. Every voice line must have a matching scene: cut shots on the exact phrase (`line` + `at`), show what is said.
4. Video quality like human-made 2D cartoon: crossfades, slow camera push/pan, walking legs, blinks, lip-sync, matching
   expressions (`face`), props, ambient life; LOOK at sample frames before the full render; fix anything that does not match.
5. Multiple voices (one ElevenLabs voice per character); ElevenLabs is used ONLY for voices — never images, AI video or music.
6. Every part gets an eye-catching vertical cover burned into the first 0.6 s (`--cover`, thumbnailOffset 200)
   and a 1280x720 thumbnail; eye-catching Bangla title, caption, hashtags.
7. Post to Instagram mdhasibdeveloper `6b168bdc5ead0a865d42d733` (reel) AND YouTube `6b217f26b77058c040d5046f`
   (short, category 1 Film & Animation, not made for kids, public, notifySubscribers false). No other channel. No promo/ads.
   Never edit or delete posts this run did not create.
8. Old narrator-only silhouette style (tools/story/*, stories_bn.json) is retired: never render or publish it again.

## Fixed IDs
- Buffer organization `6b16364008247dae68857437`. Timezone Asia/Dhaka (+06:00).
- ElevenLabs model `eleven_v4`, generations_count 1 per line, never repeat a generation call to retry.
- Repo raw URL: `https://raw.githubusercontent.com/mdhasib1/Midea/main/<path>` (repo stays public).
- Voice pool (pick per character by age/gender; keep a character's voice for the whole story):
  narrator `vK5SRcN4hEqPNzagajAj` · young man `vk91MhJE73Z3oZlv7LCD` · older man / elder brother `pQGRPxzOWSYYd5hldquE` ·
  stern man / boss / officer `AQwO9VJtoBgYu6lkncCV` · mother / older woman `Dsv7xciwtYFhz0QmcuQl` ·
  young woman / wife `bryAGjUvyuKznXufUdjk` · girl / child `bAflOx3qWJ0dSskWpOUH` · second narrator (calm male) `eM84FpDatw6DWP4RF1iB`.
  Two characters in the same scene must not share a voice.

## Tracks — three stories run in parallel, one part each per day
| slot (Dhaka) | track | series |
|---|---|---|
| 13:00 | `probashi2` | দূর পরবাসে (probashi story B) |
| 17:00 | `business` | ব্যবসার গল্প (Bangladeshi small-business story) |
| 21:00 | `probashi1` | দূর পরবাসে (probashi story A) |
`state_story.json` → `tracks[track] = {story_id, parts_total, posted:[n...]}`. Each run makes the NEXT part of its
track's story; when all parts are posted, write a NEW story for that track (next free id = 1 + highest id in
`cartoon/`) and make its part 1. Story 1 (রফিকের ফেরা) is track probashi1; its part 3 is already in Buffer for
2026-12-17 20:00, so probashi1 starts story 2 on 2026-12-18.

## Steps (one part per run)
1. `git pull --rebase`. Buffer `get_account` → currentTime. SLOT = the next of 13:00 / 17:00 / 21:00 at least 25 min away.
   `list_posts` on the Instagram channel with dueAt SLOT-90 min … SLOT+90 min (scheduled/sending/sent): if one exists, stop
   silently (slot filled). Track = the slot's track.
2. ElevenLabs `account_get_usage`: credits left = character_limit − character_count. If < 6000: make nothing; push-notify
   once per day (`notices.low_credits` = date) and stop.
3. Pick the part (Tracks). If a new story is needed, write ALL its parts now (Story rules), as `cartoon/s<id>p<n>.json`
   without gen/dur/env, commit + push them, then continue with part 1.
4. Voices: `creative_create_flow` "Cartoon S<id> P<n> <date>". For every line: `creative_generate_speech` prompt = line
   `text` (tags kept), voice = cast voice, `eleven_v4`, generations_count 1, same flow_id (send them together). Poll
   `creative_get_flow_run_status` until done; write each generation id to the line's `gen`. If any line failed: stop,
   push-notify (never post a part with missing voices).
5. Timing: `creative_execute_sandbox` flow_id, wait 60, inputs = every line's generation_id with filename `lNN.mp3`
   (NN = line id, 2 digits), command = full contents of `tools/cartoon/voice_analyze.sh`. Copy its JSON `dur`/`env` into
   the lines. Keep the sandbox `session_id` (the mix reuses /workspace/v).
6. Cover + thumbnail: add `cover_s<id>p<n>` (cover:true, 1080x1920) and `thumbnail_s<id>p<n>` entries to
   `cartoon/thumbs_s<id>.json` (`ep` = the episode file, `series`, big hook text l1-l3 ≤ 14 chars each, emotional face,
   the strongest scene) and run `node tools/cartoon/render_brand.js posts/cartoon/thumbs cartoon/thumbs_s<id>.json --only-thumbs`.
   LOOK at both PNGs.
7. Preview: `node tools/cartoon/render_cartoon.js cartoon/s<id>p<n>.json /tmp/prev --frames <mid-time of every shot> --cover posts/cartoon/thumbs/cover_s<id>p<n>.png`
   and LOOK at all frames: right place for what is said, right faces, nobody floating/cut, subtitles readable, no
   "anchor not found" warning. Fix the shots and re-check. Then the full render to
   `posts/cartoon/s<id>p<n>-silent.mp4` (same command without --frames); END must be ≤ 179.5 s.
8. Commit + push (pull --rebase first). Wait until the raw URL of the mp4 returns 200.
9. Mix: `creative_attach_reference_file` url = raw mp4 URL, flow_id → video node. `creative_execute_sandbox` same flow
   and session_id, wait 60, inputs [video node → `video.mp4`], command = `export STARTS="<id:start ...from render STARTS>"; `
   + full contents of `tools/cartoon/mix_cartoon.sh`. Poll `creative_get_sandbox_run` until done.
   Then `creative_generate_in_flow` node_type `composition`, model `eleven_composition`, connect_from [mixed node],
   prompt "Output this video exactly as it is, with its own audio unchanged.", generations_count 1 → poll
   `creative_get_generations` → `full_res_url`.
10. Buffer `upload_asset` url = full_res_url → asset id. Two `create_post` calls, schedulingType `automatic`,
    mode `customScheduled`, dueAt = SLOT (if SLOT has passed, the next full hour):
    - Instagram: text = `caption_ig`, assets `[{video:{id, metadata:{title:"<title> | পর্ব <n>", thumbnailOffset:200}}}]`,
      metadata `{instagram:{type:"reel", shouldShareToFeed:true}}`.
    - YouTube: text = `caption_yt`, assets `[{video:{id, metadata:{title:<yt_title>, thumbnailOffset:200}}}]`, metadata
      `{youtube:{type:"short", title:<yt_title>, privacy:"public", category:{categoryId:"1"}, madeForKids:false, notifySubscribers:false}}`.
11. `state_story.json`: append to `cartoon` {story_id, part, track, slot, file, instagram_post, youtube_post, flow_id}
    and add n to `tracks[track].posted`; pull --rebase, commit, push.
12. Push-notify ONLY if something failed, credits are low, or the owner must act.

## Episode file `cartoon/s<id>p<n>.json`
`{story_id, part, parts_total, series, title, timeline_note, chars?, cast, lines, shots, caption_ig, caption_yt, yt_title, end_line?, end_ask?}`
- `series`: "দূর পরবাসে" (probashi) or "ব্যবসার গল্প" (business). `title` ≤ 16 chars, same for all parts.
- `chars` (new characters): `{key:{type:"m"|"f"|"g", skin, hair, shirt, shirt2, low, hairStyle:"young"|"short"|"back"|"bald",
  mustache?, beard?, age?, glasses?, tupi?(prayer-cap colour), vest?, belly?, cap?, helmet?}`; women `{type:"f", skin, hair,
  saree, border, blouse, cover:true|false}`; girls `{type:"g", kameez, kameez2, orna, low}`. Built-ins: rafik mother mim
  sathi jamal foreman manager dalal kid noor w1-w4. Give every main character a distinct look.
- `cast`: `{key:{name, voice, color?}}` (`narrator` has name "").
- `lines` (12-20, ≤ 20 because of sandbox inputs): `{id, who, text}`; total 1500-2100 characters ≈ 2-2.7 min.
  Emotion tags allowed: [sad] [softly] [sighs] [emotional] [crying] [whispers] [happy] (≤ one per sentence).
  Natural spoken Bangla (চলিত), short sentences, real dialogue (not only narration: ≥ 50 % of lines are characters talking).
- `shots` (one every 4-9 s, 20-32 per part): `{line, at?, bg, tint, zoom:[a,b], pan?, fx?, sign?, inset?, chars:[{c, x|[x0,x1],
  y?, s, face, pose?, prop?, outfit?, flip?, mute?, eyes?, look?}]}`.
  bg: village field village_river room bedroom bedside kitchen airport airport_arr plane plane_seat arrival road camp
  camp_window site payoffice market wedding hospital graveyard memory_earring shop street office teastall bank factory rooftop.
  tint: day night dusk hot sepia (sepia = memory/flashback). fx: dust rain petals.
  face: neutral happy smile sad cry worried tired stern. pose: walk (with x:[x0,x1]) sit lie.
  prop: phone book spade photo baby plate bricks wipe earring cash cup file box headhold pray; bag/crutch flags.
  outfit: work groom bride. inset = phone/video-call bubble `{c, face, label?, video?, bg?}`.
  `sign` = shop signboard text for bg shop. Use graveyard only for a death in the story, never in part 1.

## Story rules (write the whole story — all parts — at once so it is consistent)
- 3 parts per story (4 allowed for a big story; set parts_total). Fiction inspired by real life; no real people, real
  company/bank/NGO names, officials or politics; no hate toward any country or nationality.
- Sad and moving but never graphic: no blood/injury detail, no suicide or self-harm (not even mentioned), no abuse scenes.
  Hardship is told with dignity; every story ends with hope and a warm message.
- REALISM: concrete small details make it real — the exact taka amount, the month, the smell of the camp kitchen, a
  cracked phone screen, the bus from Sayedabad, the dalal's promise, the NGO kisti day, the electricity bill. Characters
  want something specific, face a real obstacle, make a choice, and pay a price. No magic coincidences.
- EMOTION: each part has one big emotional moment shown on screen (a phone call, a goodbye at the gate, a letter, a
  mother waiting at the door, the first sale). Build it with silence-like short lines, close zoom ([1.0,1.12]) and the
  `cry`/`sad` faces; let the viewer feel it before the narrator explains.
- Probashi stories: rotate country (Saudi Arabia, UAE, Qatar, Oman, Kuwait, Malaysia, Singapore, Italy, Romania, Maldives,
  Japan, South Korea), hero (young son, father of three, woman domestic worker, older worker, student, newly married
  husband, returning worker), home district and emotional core (mother, wife, child, sister's wedding, father's illness,
  return home, first salary, Eid abroad, debt to the dalal). Two probashi tracks must not run the same country or core.
- Business stories (ব্যবসার গল্প): Bangladeshi small business struggle → hard lesson → success or honest comeback.
  Rotate business (tea stall, grocery shop, tailoring, online clothing page, fish/poultry farm, rickshaw garage, home
  food delivery, mobile repair, nursery, handicrafts), hero (unemployed graduate, widow, returnee probashi, village
  youth, housewife, old shopkeeper vs. new superstore) and lesson (honesty, customer trust, saving, not taking a loan
  you can't repay, quality, family support, learning online, starting small). Show real numbers (capital, daily sale,
  profit) and a real failure before success. No get-rich-quick, no named apps/companies, no financial advice claims.
- Part 1 opens with a call-out hook (≤ 10 words, e.g. "প্রবাসী ভাই, এই গল্পটা শুধু আপনার জন্য।" / "যারা ব্যবসা শুরু করতে
  ভয় পান, শুনুন।"), never "স্ক্রল থামান". Later parts open with a 1-2 sentence recap. Non-final parts end on a
  cliffhanger + "পরের পর্ব কাল <time>… ফলো করে রাখুন"; the last part ends with the message and the comment question.
- `caption_ig`: hook line with emoji, "<title> | পর্ব <n>/<N>", one teaser line, next-part line (same slot tomorrow) or the
  closing message, comment question, "(গল্পটি কাল্পনিক, কিন্তু অনেক মানুষের বাস্তব জীবনের ছায়া। চরিত্রের কণ্ঠ AI দিয়ে তৈরি।)",
  "👉 ফলো করুন @mdhasibdeveloper, প্রতিদিন নতুন গল্প।", then 8 hashtags —
  probashi: #প্রবাসী #প্রবাসীর_গল্প #বাংলা_কার্টুন #দূর_পরবাসে #banglacartoon #probashi #emotionalstory #<country>;
  business: #ব্যবসার_গল্প #বাংলা_কার্টুন #উদ্যোক্তা #smallbusiness #banglacartoon #bangladesh #motivation #successstory.
- `caption_yt`: same story text + "চ্যানেলটি সাবস্ক্রাইব করে রাখুন 🔔" + 7 hashtags ending with #shorts.
  `yt_title` ≤ 95 chars: "<hook> 😢 | <title> <n> | Bangla Cartoon #shorts".
