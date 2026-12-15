# Instagram English job (every 4 hours, @autosocialmediamarketing) — runbook

> **Owner 2026-12-15: English promo reels now go ONLY to the new Instagram account "autosocialmediamarketing"
> (Buffer channel `6b215173b77058c040d1f8ba`), one every 4 hours. "mdhasibdeveloper" no longer gets promo reels — it now
> gets Bangla probashi stories (STORY_BN.md, separate task). Never post promo to mdhasibdeveloper. The 39 old reels
> (topics 1-39) are re-scheduled on the new account at 01/05/09/13/17/21 h until 2026-12-22 05:00; new promo slots are
> 03/07/11/15/19/23 h so they never collide.**

Owner's instructions (2026-12-12, account changed 2026-12-15): this English promo job is for Instagram "autosocialmediamarketing". Target: USA and Canada clients.
Topics: help businesses grow, web development, MLM and any software development, AI social media management +
automatic posting + automatic video editing (new reels made around each business's needs, grow followers and grow the
business, all in one platform), 24-hour automation. Every video ~1 minute (55-65 s), professional motion-graphics
infographic / visual diagram animation, native American English voice (ElevenLabs). Titles, captions and hashtags use
the words USA/Canada buyers search for. The focus is getting clients. One video every 4 hours (since 2026-12-15).

The Bangla hourly job (AUTOPOST.md) must NOT post to Instagram. This job posts ONLY to Instagram.


> **Read HOOKS.md first (2026-12-12 update): hook beat first using ONLY hook type 2 (call out a specific person) or
> type 3 (point out a mistake), alternating, never "Stop scrolling"; ≥ 61 s (175-195 words), ≥ 3 diagram beats
> (hub/flow/branch/timeline/tree), motion always on screen. Example topic: topics_en.json id 2.**

> **Owner 2026-12-13: never use the word "autopilot" (script, on-screen text, captions) — it sounds like a company
> name. Say "automatically" / "24/7" instead. The owner's company name is autosocialmediamarketing.com (owner: show it now) — it is on the promo outro, and every
> caption has the line "🌐 autosocialmediamarketing.com" right after the "👉 DM" line.**

## STYLE = PROMO (owner, 2026-12-12: "follow this style for my video" — reference: fast-cut gadget promo reel)
Every reel uses the promo engine `tools/en/promo.html` (render.js picks it when the topic has `beats`). Look: fast cuts
every 2-4 s with a white flash + punch-in zoom and a whoosh; bright lighting backgrounds (blue / red / teal / navy / white
grid paper); huge ANTON uppercase headlines (white / yellow / green / red with thick dark outline and drop shadow) that
pop in word by word; a giant faint outline "echo" word sliding behind; red kicker label; tilted 3D phone mockups with
animated app screens; rounded blue-border pop-up cards on white grid paper; 3D extruded label text; fixed bottom bar
(More info / DM “<CTA>” pill / USA · Canada), rotating corner badge (Follow / DM / Save / Send to a business owner),
watermark top-right and a logo outro. NO presenter, NO product footage, NO AI video. Do not go back to the calm
`scene.html` style. A topic without `beats` must get `beats` written BEFORE rendering.

### beats schema (topic field `beats`, in order; first beat starts at 0, others start at word/phrase `at`; last = {type:"outro"})
Aim for a new beat every 2-4 seconds (about 14-18 beats for a 60 s voice). Lines: [{t:"TEXT", c:"w|y|g|r|c", at?}],
max ~14 characters per line, 1-3 lines; a line's `at` makes its first word pop on that spoken word.
- `headline` {bg: blue|red|teal|navy, echo:"WORD", kicker?:"SHORT LABEL", lines, top?:px (default 640), size?:px (150),
  icon?:name, icon_at?, sub?:"pill text", sub_at?, pills?:[{t, icon, at, x?, y?}] (platform/feature pills)}
- `phone` {bg, echo, screen: reels|editor|calendar|dashboard|dm, lines (headline above the phone, size 120),
  label?:"3D TEXT" (≤ 12 chars), label_c, label_at, flat?:true (dashboard shows no growth — for "problem" beats)}
- `cards` {echo, lines?, items:[2-4 {label, icon, at}]} (white grid paper, rounded blue cards)
- `outro` {} (logo sting; always last, no `at`)
Use `dm` screen only for the final CTA beat (it types the CTA word). Use red bg for problems, blue/teal for solutions.
Render prints `CUTS: ...` — needed for the mix.
### mix for promo
Use `tools/en/mix_promo.sh` instead of mix_en.sh: command = `export CUTS="<the CUTS list>";` followed by the full contents
of tools/en/mix_promo.sh (inputs video.mp4, voice.mp3, music.mp3 as before). Music index as before.

## Fixed IDs
- Buffer organization `6b16364008247dae68857437`; Instagram **autosocialmediamarketing** channel `6b215173b77058c040d1f8ba`. No other channel
  (NOT mdhasibdeveloper `6b168bdc5ead0a865d42d733` any more).
- ElevenLabs narrator: `MnXpgT0t34GbXS2z7PH2` ("Alan - Deep & Smooth Commercial Narrator", American), model `eleven_v4`,
  generations_count 1. Music (reuse only, never generate): `v03s76oOYVI9m36kRXtO`, `54WKp20ZeGOTD6QqdKeH`,
  `rXkCgAddFyahkbxNua5t`; index = (entries in `state_en.json` history) mod 3.
- Repo raw URL: `https://raw.githubusercontent.com/mdhasib1/Midea/main/<path>`. Timezone of slots: Asia/Dhaka (+06:00).

## Files
- `topics_en.json` topics (schema below). `state_en.json` = {"history": [...], "notices": {...}}.
- `tools/en/scene.html` (motion-graphics engine, professional navy/blue palette, line icons — do not change the look
  without the owner), `tools/en/render.js` (renderer), `tools/en/mix_en.sh` (sandbox audio mix).
- Output: `posts/instagram/<YYYY-MM-DD>-<HH>-en<id>.mp4` (silent render), words: `posts/instagram/words/<YYYY-MM-DD>-<HH>.json`.

## Steps
1. `git pull`. Buffer `get_account` → currentTime. SLOT = the next full hour of 03, 07, 11, 15, 19, 23 (Dhaka) that is at least
   25 minutes away. `list_posts` Instagram channel, dueAt from SLOT-100 min to SLOT+50 min, status scheduled/sending/sent:
   if one exists, stop (slot filled; keeps reels at least ~2 hours apart).
2. ElevenLabs `account_get_usage`: credits left = character_limit - character_count. If < 6000: do not post; push-notify
   the owner (English) at most once per day (`state_en.json` notices.low_credits = date) and stop.
3. Pick the topic: list Instagram posts of the last 3 days (sent + scheduled). Not allowed: a topic id in `history` in the
   last 3 days, or the same `category` as the previous post. Prefer the category order automation → web → video → mlm →
   growth → software → automation ... Pick the lowest allowed id. If none is allowed, write 2-4 NEW topics (next ids)
   following the schema and rules below, then use the first.
4. Voice: `creative_create_flow` "IG EN <date> <HH>:00 #<id>"; `creative_generate_speech` prompt = topic `script`,
   narrator voice, `eleven_v4`, generations_count 1. Poll `creative_get_flow_run_status` until done. Never repeat a
   generation to retry. If it fails, stop and push-notify.
5. Word timings: if the status has `words`, use them. Otherwise `creative_transcribe_audio` (model `eleven_scribe_v1`,
   connect_from = the tts node id, same flow; costs 0 credits) and use `transcripts[0].words`. Save as a JSON list of
   {text,start,end} (keep the [tag] items, render.js skips them) to the words file.
6. If the topic has no `beats`, write them now (STYLE section) and commit. Render: `node tools/en/render.js topics_en.json <id> <words file> <out.mp4> --frames 2,8,20,35,50,<END-2>` first (writes
   PNGs next to out) and LOOK at them: no overlapping text, no empty scene, captions visible. Fix the topic `scenes`
   (keys/titles) if needed. Then render the full video without --frames (≈5 min). Prints `END`.
7. Commit + push (pull --rebase first). Wait until the raw URL returns 200.
8. `creative_attach_reference_file` url=<raw url>, flow_id → video node. `creative_execute_sandbox` flow_id, wait 60,
   inputs: video node → `video.mp4`, tts generation_id → `voice.mp3`, music generation_id → `music.mp3`; command = `export CUTS="...";` + the
   full contents of `tools/en/mix_promo.sh` (promo style). Then `creative_generate_in_flow` node_type `composition`, model
   `eleven_composition`, connect_from [mixed node], prompt "Output this video exactly as it is, with its own audio
   unchanged.", generations_count 1. Wait, `creative_get_generations` → `full_res_url`.
9. Buffer `upload_asset` url=<full_res_url> → asset id. `create_post`: channelId autosocialmediamarketing, schedulingType
   `automatic`, mode `customScheduled`, dueAt = SLOT, text = topic `caption`,
   assets `[{video:{id:<asset id>, metadata:{title:<topic title>, thumbnailOffset:600}}}]`,
   metadata `{instagram:{type:"reel", shouldShareToFeed:true}}`.
10. Append to `state_en.json` history `{date, slot, topic_id, category, file, buffer_post_id, flow_id}`; pull --rebase,
    commit, push.
11. Push-notify the owner ONLY if something failed or credits are low. A normal successful post needs no notification.

## Topic schema (topics_en.json)
`{id, category: automation|video|web|mlm|growth|software, title (SEO title, < 100 chars, words USA/Canada buyers search),
cta (one DM keyword), script, scenes:[...], caption, words}`
- `script`: 175-195 words (voice 58-66 s; see HOOKS.md), American English, conversational, one idea per sentence.
  Opens with a scroll-stopping question naming the viewer's pain (first 3 seconds). Uses only the ElevenLabs tags
  [confident], [curious], [warm], [excited]. Ends: "Send us a message with the word <CTA>, and let's ...".
- `scenes` (in order; the first is `hook`, the last is `cta`). Each later scene has `at` = a word or phrase from the
  script where the scene starts (matched in order, punctuation ignored). Inside a scene, items may have `at` keys too.
  Titles: `*word*` = blue accent, `|` = line break; keep titles ≤ 2 short lines.
  - `hook` {title, items[3 pain points], resolve, resolve_icon, resolve_at}
  - `hub` {tag, title, center, center_icon, nodes[3-6 {label, icon, at}]}
  - `flow` {tag, title, steps[≤4 {label, desc, icon, at}]}
  - `branch` {tag, title, root{label, icon}, children[3 {label, icon, at}], leaf_of, leaves[≤3 {label, at}]}
  - `schedule` {tag, title, fill_at, ring_at, ring_label}
  - `dashboard` {tag, title, panel, kpis[3 labels], at_kpi, at_chart}  (no numbers)
  - `tiles` {tag, title, items[2-6 {label, icon, at}]}
  - `timeline` {tag?, title, steps[4 {label, icon, at?}], note?, note_at?}
  - `compare` {tag, title, left{head, items[3]}, right{head, items[3]}, right_at}
  - `tree` (MLM genealogy) {tag, title, root, at_l2, at_l3, features[≤4 {label, icon, at}]}
  - `browser` (website build) {tag, title, url, parts[{part: nav|hero|visual|cards|mobile, at}]}
  - `cta` {title, button ('DM “<CTA>”'), button_at, icon}
  Icons: bot globe phone app network cog calendar pen play mic image music chart trend rocket bulb tool check x users
  cart zap clock layers code link message target shield search database layout camera share briefcase mail wallet
  cloud lock star.
- `caption`: line 1 = the hook question + 1 emoji; 1-2 lines of value; 3-4 "✅" benefit lines; "For small businesses,
  coaches & brands in the USA 🇺🇸 and Canada 🇨🇦."; "👉 DM "<CTA>" to get started."; "🌐 autosocialmediamarketing.com"; one line of search phrases
  separated by " | " (e.g. "AI social media management | social media automation | web design for small business");
  exactly 5 relevant hashtags that USA/Canada buyers use (mix broad + niche).
- Vary audiences: small business owners, coaches/consultants, real estate agents, local businesses (restaurants,
  salons, gyms), e-commerce stores, network marketers, startups, agencies.

## Allowed facts (English brand @autosocialmediamarketing)
- Services: AI social media management; automatic content creation (scripts, voiceover, motion graphics, captions, music);
  automatic video editing; new reels made around each business and its customers' needs; automatic scheduling and
  posting 24/7 (Instagram, Facebook, TikTok, YouTube); follower / engagement / lead tracking dashboard; business growth
  and marketing automation systems; website design and web development; custom web apps; MLM / network marketing
  software (genealogy tree, commission calculation for binary / unilevel / matrix / custom plans, member dashboards,
  reports); any custom software. One team from idea to launch.
- Company: autosocialmediamarketing.com. Contact: DM a keyword to @autosocialmediamarketing on Instagram.
- NOT allowed: prices, discounts, numbers of clients/followers/results, guarantees ("guaranteed followers"), testimonials,
  client names or logos, claims of awards or partnerships, fake urgency.
