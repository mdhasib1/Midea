# BiznessAtlas hourly autopost: runbook

The scheduled task runs every hour at :25 from 08:25 to 22:25 (Asia/Dhaka) and fills ONE slot:
the next full hour (09:00 ... 23:00). Posts alternate: image, video, image, video...
The owner asked for this to run fully without their action. Facebook Page: **Biznessatlas**.

## Fixed IDs
- Buffer organization `6b16364008247dae68857437`; Biznessatlas channel **`6b16376d5ead0a865d3e7f03`**
  (`6b16376d5ead0a865d3e7f04` is Schoolmanagementbd: NEVER use it). Confirm the channel name with `list_channels`.
- GitHub repo `mdhasib1/Midea` (public). Raw URL: `https://raw.githubusercontent.com/mdhasib1/Midea/main/<path>`
- ElevenLabs voice (main narrator, always): `eM84FpDatw6DWP4RF1iB` ("demo-narrator"), model `eleven_v4`, generations_count 1.
- ElevenLabs background music generations (reuse, never generate new music):
  `v03s76oOYVI9m36kRXtO` (corporate tech), `54WKp20ZeGOTD6QqdKeH` (upbeat piano), `rXkCgAddFyahkbxNua5t` (calm lo-fi).
  Rotate: music index = (number of videos in state.json history) mod 3.
- Timezone Asia/Dhaka (+06:00).

## 1. Decide the slot and the type
1. `get_account` (Buffer) for currentTime. Slot = next full hour. If the slot is before 09:00 or after 23:00, stop.
2. `list_posts` for the Biznessatlas channel with dueAt in [slot-59min, slot+59min], status scheduled or sent.
   If any post is due within 30 minutes of the slot, the slot is already filled: stop and report "slot filled".
3. Type: look at the most recent Biznessatlas post before the slot (scheduled or sent). If it was a video/reel → make an IMAGE, otherwise → make a VIDEO.
4. If Buffer has 10 scheduled posts already (free plan limit), stop and report it.

## 2. Pick content
- Read `topics.json` and `state.json`. Images and videos use separate lists: `used_image_topic_ids` and `used_video_topic_ids`.
  Pick the lowest id not yet used for that type. If all are used, write 3-5 NEW topics into topics.json
  (same fields, next ids, varied angles: a business type, a pain point, a how-to, a question, a myth vs fact),
  using ONLY the Allowed facts below. Keep each Bangla line short enough to fit (headline lines ≤ 22 characters each).

## 3a. IMAGE post
1. `python3 tools/make_image.py topics.json <id> posts/auto/<YYYY-MM-DD>-<HH>-image.png` (layout rotates by itself).
2. Look at the PNG. If any Bangla text overflows or is broken, shorten that topic's text and render again.
3. Commit + push. Wait until `curl -sI <raw url>` returns 200.
4. Buffer `create_post`: channel above, schedulingType `automatic`, metadata.facebook.type `post`,
   assets `[{image:{url:<raw url>, metadata:{altText:<headline>}}}]`, text = the topic caption,
   mode `customScheduled`, dueAt = slot (e.g. `2026-12-08T13:00:00+06:00`).

## 3b. VIDEO post (voice is required, music is quiet background only)
1. Write the voiceover script in natural spoken Bangla, 150-230 characters, from the topic (hook, 1-2 benefits,
   then end with: "BiznessAtlas, আপনার ব্যবসার AI কণ্ঠ। ডেমো দেখতে আজই ইনবক্স করুন।"). Only Allowed facts.
   Save it as the topic's `script` in topics.json.
2. `python3 tools/make_video.py topics.json <id> posts/auto/<YYYY-MM-DD>-<HH>-video.mp4` (silent video). Check 4 frames (3s, 9s, 14s, 18s).
3. Commit + push; wait for raw URL 200.
4. ElevenLabs:
   a. `creative_create_flow` (name "BiznessAtlas <date> <HH>:00").
   b. `creative_generate_speech` prompt=script, voice_id and model above, generations_count 1, flow_id.
      Wait (poll `creative_get_flow_run_status` every ~5 s) until completed. Never start a second generation to retry.
   c. `creative_attach_reference_file` url=<raw video url>, flow_id → video node id.
   d. `creative_execute_sandbox` flow_id, wait_seconds 60, inputs:
      video node → filename `video.mp4`; speech generation_id → `voice.mp3`; music generation_id → `music.mp3`;
      command = the full contents of `tools/mix.sh` (voice main, music ~17 dB lower with ducking). Output node = mixed.mp4.
   e. `creative_generate_in_flow` node_type `composition`, model `eleven_composition`, connect_from [mixed node],
      prompt "Output this video exactly as it is, with its own audio unchanged.", generations_count 1 (0 credits).
      Wait until completed, then `creative_get_generations` → `full_res_url`.
5. Buffer `create_post`: metadata.facebook.type `reel`, assets `[{video:{url:<full_res_url>, metadata:{title:<headline>}}}]`,
   text = caption, mode `customScheduled`, dueAt = slot. (The ElevenLabs link expires after a few hours, so always
   schedule videos for the very next slot only.)
6. If any ElevenLabs step fails, do NOT post a silent video: make an IMAGE post for this slot instead and report the error.
   If ElevenLabs credits left (`account_get_usage`: character_limit - character_count) are under 5000, also switch to an image and report it.

## 4. Record
Update `state.json`: add the topic id to the right used list, append to `history`
`{date, slot, type, topic_id, file, buffer_post_id}`. Commit + push. Report one short line.

## Rules
- Only the Biznessatlas channel. Never edit or delete posts this run did not create.
- Only Allowed facts. No prices, customer counts, results, testimonials or offers that are not listed.
- Never change repository settings. Never generate new ElevenLabs music or images.

## Allowed facts (from biznessatlas.com and the owner's demo video)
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
