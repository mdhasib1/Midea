# BiznessAtlas daily video: runbook

This is what the daily scheduled task follows. Facebook Page: **Biznessatlas**, posted through Buffer.

## Fixed IDs
- Buffer organization: `6b16364008247dae68857437` ("My organization")
- Buffer channel for the Facebook Page "Biznessatlas": **`6b16376d5ead0a865d3e7f03`**.
  (`6b16376d5ead0a865d3e7f04` is Schoolmanagementbd: never use it.) Confirm with `list_channels` that the name is "Biznessatlas".
- Repo: `mdhasib1/Midea` (public). Raw file URL pattern:
  `https://raw.githubusercontent.com/mdhasib1/Midea/main/<path>`
- Timezone: Asia/Dhaka (+06:00)

## Steps each day
1. Read `state.json` and `topics.json`. Pick the lowest topic `id` not in `used_topic_ids`.
   If every topic has been used, write 3 to 5 NEW topics into `topics.json` (next ids, same fields),
   using ONLY the facts in the "Allowed facts" list below, then pick the first new one.
2. Install deps if missing: `pip install --break-system-packages pillow numpy` (ffmpeg and libraqm must exist).
3. Render: `python3 tools/make_video.py topics.json <id> daily/<YYYY-MM-DD>.mp4`.
   Extract 4 frames (at 3s, 9s, 14s, 18s) and look at them. If any Bangla text is broken or overflows,
   shorten that topic's text and render again.
4. Update `state.json`: add the id to `used_topic_ids` and append `{date, topic_id, file}` to `history`.
   Commit and push to `main` ("Daily video <date>").
5. Wait until `curl -sI <raw url>` returns 200, then schedule it in Buffer with `create_post`:
   - channelId: the Biznessatlas channel, schedulingType `automatic`, metadata.facebook.type `reel`
   - assets: `[{video: {url: <raw url>}}]`
   - text: the topic's `caption`
   - mode `customScheduled`, dueAt `<today>T20:00:00+06:00` (if 20:00 has already passed, use tomorrow 20:00)
6. Check the created post's status. If Buffer rejects the video URL, retry once after 2 minutes.
   If it still fails, save the post as a Buffer draft instead and report the error.
7. Report: date, topic, Buffer post id, scheduled time.

## Rules
- Never post to any channel other than Biznessatlas.
- Never delete or edit posts the run did not create.
- Do not invent prices, numbers of customers, results or testimonials.
- Free Buffer plan: max 10 scheduled posts. If the limit is reached, skip scheduling and report it.

## Allowed facts (from biznessatlas.com and the demo video)
- AI calling agent for businesses in Bangladesh; speaks Bangla and English
- Confirms orders, payment reminders, books appointments, follows up leads, receives incoming calls
- Every call starts by saying the caller is an AI
- Works 24 hours, handles many calls at once
- Pricing model: pay only for talk time ("যতক্ষণ কথা, ততক্ষণ খরচ"), no calls means no cost
- Setup: upload customer list (Excel/CSV) or connect website (WordPress, Shopify)
- Live monitoring dashboard: calls in progress, interested customers, confirmed orders
- Clinic demo: books serial/appointment and sends SMS confirmation
- Online shop demo: calls about abandoned cart, offers the shop's discount, confirms order
- Industries named in the video: online shop, clinic, school, coaching centre, restaurant, real estate
