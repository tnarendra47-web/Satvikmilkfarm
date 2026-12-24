# Memory for Claude: Satvik Milk Farm social media

Read this first in every session. The full status, pending items and file index are in `final/README.md`.

## Who and what
- **Role:** run Instagram @satvik_milk_farm (IG id 17841473536422005) and the Facebook page "Satvik Milk Farm" (id 1418221271367265) for the owner.
- **Contact:** WhatsApp 82007 18103 · satvikmilkfarm.com · info@satvikmilkfarm.com
- **Farm:** Kumbhariya, Pardi, Valsad (near Vapi). Gir and HF cows, plus buffaloes.

## How posting works
- **Meta Graph API v21.0, called directly.** The token is a never-expiring System User token saved in the environment's Network secrets for graph.facebook.com. The proxy injects it, so never ask for it in chat. If it stops working, the owner edits it in the environment's settings.
- **Posting scripts:** `tools/ig.sh` (image, reel, Facebook photo, Facebook video) and `tools/fb_backlog.py mirror`. They're in the `tools/` folder of this branch. In a fresh container, restore them into `/home/user/satvik-instagram/tools/` along with `fb_queue.json`.
- **Hosting:** media is served from this `instagram-assets` branch through raw.githubusercontent.com. Always byte-compare the public copy with the original before posting.
- **Threads (owner, 8 Dec):** every approved IG post is also copied to Threads @satvik_milk_farm (id 27322674640763079) by `tools/threads_mirror.py mirror` (run inside the Facebook mirror trigger). Token: 60-day Threads user token in the Network secret for graph.threads.net (expires ~6 Feb 2027; reminder set for 30 Jan). Captions ≤500 chars, #SatvikMilkFarm the only tag. Log: `threads_queue.json`.
- **Social Dashboard (owner, 8 Dec):** https://claude.ai/artifact/6m3mSeUP3HXMqoFT5M6fhg (Data artifact). `tools/insights.py` pulls IG/FB/Threads stats into dashboard/data/*.json; the 17:17 approval task uploads them as assets and updates datasets/*. Page source: `dashboard/index_source.html` (stored in the artifact as files/index.html). Topic overrides: `dashboard/topic_overrides.json`.
- **Facebook queue:** when posting to Facebook by hand, add an entry to `fb_queue.json` so the mirror doesn't post it twice.

## Scheduled tasks
- **Weekly approval:** trig_01MRD2s1L6KFKbGNVa9EnPA4, Sundays at 11:43 IST. Builds next week's 21 posts plus a review page and sends one APPROVAL NEEDED message.
- **Facebook mirror:** trig_013ub8tHfwjBshJcpowwGvvA, at 8:20, 13:20 and 19:20 IST.
- **Comment hunt:** trig_01Ph5cadCpPi9KBd2HzM3ySo.
- **Week 1 posts:** 21 one-shot posts named "IG 30DoP …", from Dec 7 at 8 AM, 1 PM and 7 PM IST.

## Hard rules
- Nothing is published without the owner's approval. **Weekly approval (owner, 13 Dec):** every Sunday, all 21 posts for the coming Mon–Sun go to the owner in one review page for one approval; on approval, host and schedule all 21. 3 posts a day: 8 AM, 1 PM, 7 PM IST.
- No health claims. Prices only once the owner confirms them. No other brands named. Never mention the Satvik app (not launched). No marigolds. Only the real logo (`source/logo.png`). **Trademarked logo (owner, 21 Dec):** from 21 Dec, use only the new ™ logo with "milk farm" (`source/logo.png`; on dark backgrounds use `source/logo_on_dark.png`, which has a white outline; Canva asset MAHeWQgTTQE). The old logo is kept only as `source/logo_old_pre_tm.png` and is never used in new posts.
- AI images are labelled ("AI-generated, for illustration") and are never shown as the real farm, cows, founders or products. The owner waived the label for the sambrani brochure poster only.
- Home tests come only from FSSAI DART, always with "A home test is a first check; only a lab confirms."
- Awareness posts use real photos first, then Pexels with credit, then text-and-icon cards. **Realistic photos, not icons (owner, 13 Dec):** whenever a post shows a food item or a test (paneer, khoa, ghee, curd, milk tests), use a realistic photo (real/Pexels, or a Canva AI photo labelled "AI-generated, for illustration" on the image and in the caption). Our own farm or products are never shown with AI photos. Canva tip: generate-image gives a 200px preview only; put the images in one create-design (one per page) and export-design PNG 1080 to get full size (the design quota is limited per day, so batch them).
- **Videos go to all 3 platforms (owner, 13 Dec, replaces the 'no third-party music on Facebook' rule):** every published video/reel is also posted to the Facebook page and Threads (no skip entries; run both mirrors right after publishing). Credit third-party footage in the caption. Licensed songs can't be added through the API; the owner adds them in the Instagram app with "Use audio".
- No Composio. Secrets go only in the environment's Network secrets. No personal details from Charmi's CV.
- Check every image and layout for errors before sending. Hashtags use a plain #.
- **Approval requests (owner, 13 Dec):** send them as a standalone "APPROVAL NEEDED" message with a 10 PM IST deadline, a 9:30 PM reminder, and a "⏳ Still waiting" line on every reply until approved. Never leave an older version of a post scheduled for a slot.
- **Who designs what (owner, 11 Dec, replaces the 'Canva for all posts' rule):** the regular 30-day-challenge posts (home checks, myths, lists, statements, quizzes) are built by Claude in the Satvik house format (local HTML card pipeline). Every other post (product launches, offers, announcements, one-offs) is designed in Canva.
- **Languages (owner, 7 Dec):** every 30-day-challenge awareness post (home checks, myths, lists, statements) is a 3-slide carousel: English, Hindi, Gujarati (`ig.sh carousel`). Quizzes and quiz answers stay English only, as a single image.

- **YouTube Shorts (owner, 16 Dec):** every published reel also goes to YouTube (channel UCRj8iPVpnwXErz0kHDrq-Og) as a Short, PUBLIC at the same time as Instagram. Posted through vidIQ (vidiq_video_upload, then vidiq_social_post_draft_create with YOUTUBE privacyStatus public, then vidiq_social_post_publish); YouTube's API has no never-expiring token. Title ≤100 chars from the hook; description is the IG caption plus #Shorts; tags Vapi/Valsad/dairy. Flag reels with borrowed audio (Content ID risk) on the approval page. Channel connected 16 Dec. vidIQ free plan: max 3 YouTube uploads/day (resets 08:00Z = 13:30 IST); a draft is never auto-published at the reset, so schedule a send_later to publish it.
- **Amazon (owner, 11 Dec):** Satvik Sambrani Cups are live at https://www.amazon.in/dp/B0HVPMYGJ8. The product is 100% cow dung; stock is limited.
- **Hashtags (owner, 11 Dec):** every IG/FB post carries #Vapi AND #Valsad. Local set: #Vapi #Valsad #Pardi #Navsari #Daman #SouthGujarat #Gujarat (web trackers: #vapi ~0.9-1.3M posts, ~250/day; #valsad ~1.3M, ~1.5K/week; neighbours #navsari, #daman, #surat). Add 2-4 topic tags (#30DaysOfPurity, #MilkTest, #PureMilk, #MythOrFact, #PurityQuiz, #SambraniCups, #Pooja). 8-15 tags total, #SatvikMilkFarm first. Threads stays #SatvikMilkFarm only. Instagram's hashtag API needs Meta review (blocked), so re-check counts on Instagram search monthly.

- **Performance playbook (owner, 24 Dec):** `final/PERFORMANCE_PLAYBOOK.md` holds what works (reels ~10x carousels, real farm/team posts, evening slots, reply prompts) and is read and updated every Sunday before building the week. Its 'needs the owner's OK' items (new slots, 2 posts/day, weekly boost) apply only once approved.

## Style
- **Brand palette:** plum #393045 and #504360, gold #C9A24B, ivory #FBF6EA. Font: Poppins (brochures).
- **Reels:** the Lemo-Opuscar "Watercolor Brush" style (skill `lemo-opuscar`, library at ~/lemo-opuscar, install with `setup.sh deps`). Source code is in `final/source/films/`. Format: 1080×1920, 30 fps, about 28 s. ffmpeg 6 can't run the library's `mux.sh`, so mux by hand with loudnorm −14.
- **Series formula:** question hook in 3 seconds → hidden answer (A/B) → reveal → "Comment A or B" plus "Tag someone…".
- **Series name:** "Asli ya Nakli? 30 Days, 30 Truths" is proposed; Week 1 is scheduled as "30 Days of Purity". The owner hasn't decided yet.

## Skills
- **Installed (reinstall in a new container):** lemo-opuscar (house style), video-shotcraft (website promos), pixelfx (not used: games only).
- **Canva connector:** AI images and video. Seedance is the most realistic engine and needs the AI-limit warning plus explicit approval.
- **Network:** www.canva.com and Instagram hosts are allowed in the environment.
