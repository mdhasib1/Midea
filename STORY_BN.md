# ⛔ HOLD for NEW stories (owner, 2026-12-16): scheduled runs must NOT write or post new stories on their own.
Story 1 (রফিকের ফেরা) was remade in the new cartoon style by hand; parts 2-3 are scheduled in Buffer (see state_story.json).
A scheduled run: make nothing, spend no ElevenLabs credits, post nothing, stop (no notification) — until the owner
says automatic new stories may resume and this HOLD is removed. Old silhouette-style drafts must never be published.

## OWNER RULES — ALWAYS FOLLOW (2026-12-16)
1. Talk to the owner in Bangla.
2. Story logic must be realistic and possible: check the timeline (ages, years, who is where), customs (Muslim burial
   the same day, village life), travel (flight → bus → CNG), work rules (leave after ~2 years, passports, salary). Write a
   `timeline_note` in every episode file before writing lines. Nothing impossible (e.g. a child born while the father
   never came home).
3. Every voice line must have a matching scene: cut shots on the exact phrase (`line` + `at` anchors), show what is said.
4. Video quality like human-made 2D cartoon: crossfade cuts, slow camera zoom/pan, walking legs, blinks, lip-sync,
   expressions, props; look at sample frames before the full render; fix anything that does not match.
5. Multiple voices (one ElevenLabs voice per character); ElevenLabs is used ONLY for voices (no AI images/video/music).
6. Every part gets an eye-catching vertical cover burned into the first 0.6 s (thumbnail for Shorts/Reels; thumbnailOffset 200)
   and a 1280x720 thumbnail; eye-catching Bangla title, description, hashtags (see the setup doc).
7. Post to YouTube (channel 6b217f26b77058c040d5046f, type short, category 1, not for kids) AND Instagram
   (mdhasibdeveloper 6b168bdc5ead0a865d42d733, reel). Facebook page once connected.

# Instagram @mdhasibdeveloper — Bangla probashi story job (runbook)

Owner's instructions (2026-12-15): "stop making promo reels for mdhasibdeveloper. Publish Bangla stories here —
about 3 minutes, multiple parts, emotional, probashi (Bangladeshi migrant workers), sad, Bangladesh-based."
Owner's choices: several ~3-minute parts per story (3 parts), ONE new story per day, cinematic text + motion visuals
(no AI images). English promo reels now go to @autosocialmediamarketing (INSTAGRAM_EN.md), never here.

## NEW STYLE (owner 2026-12-15 night) — replaces the narrator-only silhouette style once approved
Owner: "make real 2D animation like the AFX Bangla cartoon example, multiple voices, voice + scenes must match;
YOU make the video in code — use ElevenLabs ONLY for voices (no AI images/video/music)". Reply to the owner in Bangla.
- Engine: tools/cartoon/cartoon.html + render_cartoon.js (code-drawn flat 2D characters: blink, lip-sync from voice
  loudness, head/arm motion, expressions; code-drawn backgrounds; speaker-name subtitles). Mix: tools/cartoon/mix_cartoon.sh.
- Episode file: cartoon/s<id>p<n>.json {title, cast{who:{name,voice}}, lines[{id,who,text,gen,dur,env}], shots[{lines,bg,tint,zoom,chars,inset?}]}.
- One TTS (eleven_v4, generations_count 1) per line with that character's voice; ≤ 21 lines per part.
- Story 1 plot fix: Rafik gets a short leave after 2 years, marries Sathi at home, returns; Noor is born after he leaves.
- Brand (owner 2026-12-16, channel name 'বাংলা মাটির গল্প' (@banglamatirgolpo), probashi series 'দূর পরবাসে'; setup doc https://claude.ai/artifact/5myYveGHrXtcNb5U7qAprc): logo/YouTube banner/Facebook cover/thumbnails via
  `node tools/cartoon/render_brand.js <outdir> cartoon/thumbs_s<id>.json` (assets/brand/). ALWAYS make a 1280x720 thumbnail per part.
- Preview cartoon/s1p1.json made 2026-12-15 (voice flow rPT9MW4pfFsZRtcuGE8I). Waiting for owner approval.

## Fixed IDs
- Buffer organization `6b16364008247dae68857437`; Instagram **mdhasibdeveloper** channel `6b168bdc5ead0a865d42d733`.
  No other channel. Never post promo/ads here.
- ElevenLabs Bangla narrator `eM84FpDatw6DWP4RF1iB`, model `eleven_v4`, generations_count 1. Tags allowed in the script:
  [sad] [softly] [sighs] [emotional] (use 4-8 per part, never more than one per sentence).
- No music generation: tools/story/mix_story.sh synthesizes a soft sad piano/pad bed itself. Never generate music,
  images or AI video. Never repeat a generation call to retry. Never post a story part without the voice.
- Repo raw URL: `https://raw.githubusercontent.com/mdhasib1/Midea/main/<path>`. Timezone Asia/Dhaka (+06:00).

## Files
- `stories_bn.json` — list of stories `{id, series, title, theme, date_started, parts:[{n, script, scenes, caption, end_line?}]}`.
- `state_story.json` — `{"history":[{date, slot, story_id, part, file, buffer_post_id, flow_id}], "notices":{}}`.
- Engine: `tools/story/story.html` + `tools/story/render_story.js`; mix: `tools/story/mix_story.sh`.
- Output: `posts/story/<YYYY-MM-DD>-s<id>-p<n>.mp4` (silent render), words `posts/story/words/<YYYY-MM-DD>-s<id>-p<n>.json`.

## Schedule
Three runs per day make one part each: posts at **13:00, 17:00 and 21:00** Dhaka. Each run makes the NEXT unposted part
of the newest story; if the newest story is complete (all parts in history), write a NEW story (next id) and make its part 1.
So one full story = one day, and stories carry on part by part even after a skipped run.

## Steps
1. `git pull`. Buffer `get_account` → currentTime. SLOT = the next of 13:00 / 17:00 / 21:00 that is at least 25 minutes
   away. `list_posts` on the mdhasibdeveloper channel with dueAt SLOT-90 min … SLOT+90 min (scheduled/sending/sent):
   if one exists, stop (slot filled).
2. ElevenLabs `account_get_usage`: credits left = character_limit − character_count. If < 4000: do not make a part;
   push-notify the owner (English, once per day: `state_story.json` notices.low_credits = date) and stop.
3. Pick the part: newest story in stories_bn.json; next part n = 1 + parts of it already in `history`. If all parts are
   done, write a new story (rules below), commit it, and use part 1.
4. Voice: `creative_create_flow` "IG Story <date> S<id> P<n>"; `creative_generate_speech` prompt = part `script`,
   narrator voice, `eleven_v4`, generations_count 1. Poll `creative_get_flow_run_status` until done. If it fails: stop,
   push-notify.
5. Word timings: `creative_transcribe_audio` (model `eleven_scribe_v1`, connect_from = tts node, same flow; 0 credits).
   Save `transcripts[0].words` as a JSON list of {text,start,end} (keep [tag] items) to the words file. If the transcript
   words cannot be fetched as a file, write them from the tool output.
6. Render frames first: `node tools/story/render_story.js stories_bn.json <id> <n> <words> <out.mp4> --frames 1.5,10,40,80,120,<END-2>`
   and LOOK at them (subtitles readable, no empty scene, title card on the first frame). Watch stderr for
   "scene key not found" (fix that scene's `at` to a word the transcript really has). Then the full render (prints END;
   must be ≤ 179.5 s — if longer, shorten the script next time).
7. Commit + push (pull --rebase first). Wait until the raw URL returns 200.
8. `creative_attach_reference_file` url=<raw url>, flow_id → video node. `creative_execute_sandbox` flow_id, wait 60,
   inputs: video node → `video.mp4`, tts generation_id → `voice.mp3`; command = the full contents of
   `tools/story/mix_story.sh`. Then `creative_generate_in_flow` node_type `composition`, model `eleven_composition`,
   connect_from [mixed node], prompt "Output this video exactly as it is, with its own audio unchanged.",
   generations_count 1. Wait (poll `creative_get_generations`) → `full_res_url`.
9. Buffer `upload_asset` url=<full_res_url> → asset id. `create_post`: channelId mdhasibdeveloper, schedulingType
   `automatic`, mode `customScheduled`, dueAt = SLOT, text = part `caption`, assets
   `[{video:{id:<asset id>, metadata:{title:"<title> | পর্ব <n>", thumbnailOffset:2000}}}]`,
   metadata `{instagram:{type:"reel", shouldShareToFeed:true}}`. If SLOT has passed by then, use the next full hour.
10. Append to `state_story.json` history; pull --rebase, commit, push.
11. Push-notify the owner ONLY if something failed or credits are low.

## Story rules (write the whole story — all 3 parts — at once, so it is consistent)
- Fiction inspired by real probashi life; every caption carries "(গল্পটি কাল্পনিক, কিন্তু অনেক প্রবাসীর বাস্তব জীবনের ছায়া।)".
  No real people, no real company names, no named real officials, no politics.
- Emotional and sad, never graphic: no blood/injury detail, no suicide or self-harm (not even mentioned), no abuse
  scenes, no hate toward any country or nationality. Hardship (debt, unpaid salary, heat, loneliness, missed family
  moments, illness, a death in the family) is told with dignity. End every story with a warm message to probashis and
  their families.
- Rotate: country (Saudi Arabia, UAE/Dubai, Qatar, Oman, Kuwait, Malaysia, Singapore, Italy, Romania, Maldives…),
  hero (young son, father of three, woman domestic worker, older worker, student, newly married husband), home district
  (Cumilla, Noakhali, Sylhet, Chattogram, Tangail, Brahmanbaria, Kishoreganj, Chandpur, Faridpur…) and the emotional
  core (mother, wife, child, sister's wedding, father's illness, return home, first salary, Eid abroad). Never repeat the
  previous story's country + core.
- Each part: 1900-2300 characters of simple spoken Bangla (≈ 2-2.5 min of voice), short sentences, one idea per line.
  Part 1 opens with a call-out hook (≤ 10 words, e.g. "প্রবাসী ভাই, এই গল্পটা শুধু আপনার জন্য।" / "যাদের পরিবারে
  একজন প্রবাসী আছেন, এটা আপনার জন্য।"), never "স্ক্রল থামান". Parts 2-3 open with a 1-2 sentence recap. Parts 1-2 end on
  a cliffhanger + "পরের পর্বে…ফলো করে রাখুন"; part 3 ends with the message and "কমেন্টে লিখুন আপনি কোন দেশে আছেন" +
  follow line.
- `scenes`: 18-24 per part, first has no `at`; others `at` = 1-3 consecutive words from that part's script where the
  scene starts (in order), a new scene every 6-10 s. `img` one of: village home lamp airport plane window desert camp room
  phone hospital grave city road gifts letters eid child. `mood` one of: night dawn dusk desert rain grey warm day sad.
  Optional `kicker` (≤ 18 chars: place, time jump "৪ বছর পর", or chapter label). Use `grave` only for a death in the
  story, never in part 1.
- `caption`: "<title> | পর্ব <n>/৩ 💔", one teaser line, one line about the next part (part 1 posts at 21:00, so
  "পর্ব ২ আসছে কাল দুপুর ১টায়।"; part 2: "শেষ পর্ব আসছে আজ বিকেল ৫টায়।") or the closing message, the
  fiction note, "👉 ফলো করুন @mdhasibdeveloper, প্রতিদিন নতুন প্রবাসীর গল্প।", "💬 কমেন্টে লিখুন আপনি কোন দেশে আছেন।",
  then 8 hashtags: #প্রবাসী #প্রবাসীর_গল্প #probashi #bangladesh #banglastory #emotionalstory #<country tag> #প্রবাসী_জীবন.
- Part 3 may set `end_line` (the big line on the final card, ≤ 40 chars).
