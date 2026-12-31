---
name: satvik-milk-farm
description: Everything needed to run the Satvik Milk Farm social accounts (Instagram @satvik_milk_farm, Facebook page, Threads, YouTube Shorts): the business, products, rules, content types and formats, house style, captions and hashtags, the weekly approval workflow, posting tools and connectors, scheduled tasks, performance data and known problems. Use for any Satvik post, reel, caption, comment, approval, schedule, report or account question.
---

# Satvik Milk Farm: the brain

Current as of 31 Dec 2026. Update this file whenever the owner sets a new rule (write the date and "owner" next to it).

---

## 1. The business

| | |
|---|---|
| Brand | **Satvik Milk Farm** (Instagram name: "Satvik Milk and Milk Products"). Tagline: **"Pure. Unadulterated. Satvik."** |
| Farm | Kumbhariya, Pardi, Valsad district, South Gujarat (near Vapi) |
| Animals | Gir cows, HF cows, buffaloes (goat milk is also sold) |
| Delivery area | Vapi and Valsad, fresh milk to the door |
| Order / contact | WhatsApp **82007 18103** · **satvikmilkfarm.com** · info@satvikmilkfarm.com |
| Founders (public info only, as posted 2 Dec) | **Kavish Jain**: 14+ years in logistics and supply chain; left a corporate career to start Satvik because of dairy adulteration. **Uday Rathod**: 14+ years in supervision, manufacturing, sales and management. **Soni Tiwari**: sustainable agriculture and animal husbandry, runs ethical farming practice. **Charmi Rathod**: finance, banking operations and customer service. Never publish anything else from Charmi's CV. |

### Products

| Product | Notes |
|---|---|
| Milk | Cow Full Fat ₹79 · Cow Low Fat ₹69 · Gir Cow ₹89 · Buffalo ₹89 · Goat ₹89 per litre (posted 3 Dec, always add "Prices can change. WhatsApp 82007 18103 for today's prices"). Use a price only if the owner has confirmed it. |
| Ghee, paneer, curd (dahi), chaas | Listed in the bio. Ghee was posted "sold out" once. Whether the ghee is made by the bilona method is NOT confirmed: don't write "bilona" until the owner confirms. |
| **Satvik Sambrani Cups** | 100% cow dung, stock limited. Live on Amazon: https://www.amazon.in/dp/B0HVPMYGJ8. Also on Flipkart and Meesho (posted with the ™ logo). Tags: #SambraniCups #Pooja |
| Other lines (brochure drafts only) | Dhoop cups, cocopeat, biofuel pellets, vermicompost. Not launched on social; details are waiting on the owner. |
| **Satvik app** | NOT launched. Never mention it anywhere. |

### Instagram bio (live)
> Pure milk from our own cows 🥛 · Fresh to your door in Vapi & Valsad · Ghee · Paneer · Curd · Chaas · 🪔 Sambrani Cups on Amazon · WhatsApp 82007 18103 👇 · link: satvikmilkfarm.com

---

## 2. Accounts and IDs

| Platform | Account | ID | Followers (31 Dec) |
|---|---|---|---|
| Instagram | @satvik_milk_farm | 17841473536422005 | 132 (116 posts: 56 carousels, 46 images, 14 reels) |
| Facebook page | Satvik Milk Farm | 1418221271367265 | 5 |
| Threads | @satvik_milk_farm | 27322674640763079 | ~1 |
| YouTube | Satvik channel | UCRj8iPVpnwXErz0kHDrq-Og | Shorts only, posted through vidIQ |
| Social dashboard | Claude artifact (Data) | https://claude.ai/artifact/6m3mSeUP3HXMqoFT5M6fhg | Refreshed by `tools/insights.py` |

Not Satvik: **MindForge** (@mindforge.d) is a separate brain-puzzle account. It also uses vidIQ's single Instagram slot, which is kept on Satvik. MindForge content never goes on Satvik channels.

---

## 3. Hard rules (never break)

1. **Nothing is published without the owner's approval.** Every Sunday the owner approves all 21 posts for the coming Mon–Sun in one review page. A slot that passes before approval is NOT posted: ask whether to post it late, move it, or skip it.
2. **No health claims**, no medical words ("boosts immunity", "good for heart", "protein boost" and the like).
3. **Prices only once the owner confirms them.**
4. **Never name another brand** (ours only). Don't put down other brands or creators.
5. **Never mention the Satvik app.**
6. **No marigolds** in any image.
7. **Logo:** only the real ™ logo with "milk farm": `source/logo.png`, or `source/logo_on_dark.png` (white outline) on dark backgrounds. Canva asset MAHeWQgTTQE. Never use the old pre-™ logo (`source/logo_old_pre_tm.png`).
8. **AI images:** always labelled "AI-generated, for illustration" on the image AND in the caption. Never show AI as the real farm, cows, founders or products. The only exception is the sambrani brochure poster.
9. **Home tests come only from FSSAI DART**, always with "A home test is a first check; only a lab confirms." and "(Source: FSSAI DART)".
10. **Photos:** real photos first, then Pexels with credit, then text-and-icon cards. A food item or a test (paneer, khoa, ghee, curd, milk) needs a realistic photo: real, Pexels, or a labelled Canva AI photo.
11. **Videos go to all platforms:** every reel also goes to Facebook, Threads and YouTube (public Short, same time). Credit third-party footage in the caption. Licensed songs can't be added by API: the owner adds them in the Instagram app with "Use audio". Flag borrowed audio on the approval page (YouTube Content ID risk).
12. **No Composio**, ever (no Instagram tools, search, images, voice). Secrets go only in the environment's Network secrets, never in chat or files. Never print a token (`grep -v -i token`).
13. Hashtags use a plain `#`, never `%23`.
14. Check every image and layout for errors before sending anything for approval.
15. Byte-compare the hosted copy with the local file before every post.
16. Never leave an older version of a post scheduled for a slot.
17. Never share the owner's personal details (email, etc.) with outside services.

---

## 4. What we publish

### 4.1 Schedule
- **3 posts a day, 21 a week: 8 AM, 1 PM and 7 PM IST.** Instagram first, then Facebook and Threads by the mirror task, and YouTube for reels.
- The playbook proposes changes that still **need the owner's OK**: slots 12:30 PM / 7 PM / 9 PM, 2 posts a day with 3+ reels, and a ₹300–500 weekly boost on the best reel.

### 4.2 The main series: "30 Days of Purity" (#30DaysOfPurity)
Started Mon 7 Dec 2026. The proposed name "Asli ya Nakli? 30 Days, 30 Truths" was never chosen, so keep "30 Days of Purity".

| Week | Dates | Theme |
|---|---|---|
| 1 | 7–13 Dec | Milk: water, detergent, starch and urea checks, myths, red flags, cheat sheet, how to report |
| 2 | 14–20 Dec | Paneer and khoa: starch checks, analogue paneer, labels, storage, how to make paneer |
| 3 | 21–27 Dec | Ghee and butter: starch checks, labels, vanaspati (lab only), storage, ghee vs butter, Christmas |
| 4 | 28 Dec–3 Jan | Curd, chaas and lassi, sweets (silver vark, bright colours, sweet-shop FSSAI board), New Year, storage, how to report, the 10 tests recap |
| 5 | from 4 Jan | Being built on Sun 3 Jan by the weekly approval task (read the playbook first) |

### 4.3 Post types (the regular mix)

| Type | Format | Language | Example hook / structure |
|---|---|---|---|
| **Purity Check #N** (home test) | 3-slide carousel EN/HI/GU | 3 languages | "Is there starch in your curd? 🥣" → steps → "A home test is a first check; only a lab confirms. (Source: FSSAI DART)" → "Will you try it this week? Reply YES or NO 👇" |
| **Myth or Fact** | 3-slide carousel | 3 languages | "Myth or fact: 'Thick curd means pure curd.'" → ❌ MYTH + 1–2 line reason |
| **Lists / cheat sheets / red flags / how to store / how to report** | 3-slide carousel | 3 languages | Ends with "Save this for your next shopping trip 📌" |
| **Purity Quiz #N** | Single image | English only | 4 options A–D → "Comment your answer 👇 We reveal it tomorrow at 7 PM." + "Tag someone who…" |
| **Quiz answer** | Single image | English only | Next day, 7 PM |
| **Poll** | Single image | English | "Which test will you try first?" |
| **Week recap / next week teaser** | Carousel | 3 languages | Sunday posts |
| **Festival / greeting** | Carousel or reel | 3 languages | Christmas, New Year (own herd, own logo) |
| **Reels (at least 3 a week)** | 1080×1920, 30 fps, ~15–28 s | English + text | Real farm clips (herd, calves, team) or Watercolor Brush films. Question hook in the first 3 seconds: "Can you spot the buffalo?" "Which calf is the cutest?" |
| **Farm / team / founders** | Photos or reels | English | Best performers ever: founders posts, "Meet our cows", "Meet the team" |
| **Product / launch / offer / announcement** | Designed in **Canva** | — | Sambrani Cups on Amazon, Flipkart/Meesho live, ghee sold out, collab invite |

**Who designs what (owner, 11 Dec):** the 30-day-challenge posts (checks, myths, lists, statements, quizzes) are built by Claude in the house HTML card pipeline. Everything else (launches, offers, announcements, one-offs) is designed in Canva.

**Languages (owner, 7 Dec):** awareness posts are 3-slide carousels with English on slide 1, Hindi on slide 2 and Gujarati on slide 3. Quizzes and answers are English-only single images.

### 4.4 Captions
Structure (top to bottom):
1. **Hook:** a question or surprise in ≤8 words, with an emoji. Never a label like "Purity Check #7" on its own.
2. 1–3 lines of body (steps / reason).
3. The FSSAI DART line for tests. "AI-generated, for illustration" if any AI image is used. Credit for any Pexels or third-party content.
4. Short Hindi line, then a short Gujarati line (carousels).
5. "Swipe for Hindi and Gujarati 👉" (carousels).
6. **One easy reply prompt:** A/B, YES/NO, an emoji vote, or "Comment 1, 2, 3 or 4 👇". Comments are the weakest number.
7. Ordering line when relevant: "🛒 satvikmilkfarm.com · 📲 WhatsApp 82007 18103"
8. Hashtags.

**Hashtags (owner, 11 Dec):** 8–15 in total, **#SatvikMilkFarm first**, and **#Vapi and #Valsad on every IG/FB post**.
- Local set: #Vapi #Valsad #Pardi #Navsari #Daman #SouthGujarat #Gujarat
- Topic tags (2–4, rotate them): #30DaysOfPurity #PurityCheck #MilkTest #PureMilk #MythOrFact #PurityQuiz #Curd #Dahi #Ghee #Paneer #FarmLife #Cows #Buffalo #DairyFarm #SambraniCups #Pooja #HappyNewYear
- **Threads:** caption trimmed to ≤500 characters with **#SatvikMilkFarm as the only tag**.
- **YouTube:** title ≤100 characters from the hook, plus "| Satvik Milk Farm, Vapi–Valsad". The description is the IG caption plus #Shorts. Tags: Vapi, Valsad, dairy.

### 4.5 House style
- **Palette:** plum #393045 and #504360, gold #C9A24B, ivory #FBF6EA. Font: Poppins (use the working TTFs in `source/fonts_ttf/`, because `source/fonts/*.ttf` are broken 378-byte stubs).
- **Card layout:** plum header, logo medallion, gold-framed ivory card, WhatsApp footer.
- **Reels:** Lemo-Opuscar "Watercolor Brush" style (skill `lemo-opuscar`, library at ~/lemo-opuscar, install with `setup.sh deps`). Sources are in `final/source/films/`. ffmpeg 6 can't run the library's `mux.sh`, so mux by hand with loudnorm −14 LUFS.
- **Reel formula:** question hook in 3 s → hidden answer (A/B or numbered) → reveal → "Comment A or B" + "Tag someone who…" → logo end card.
- Real farm reels use native farm sound (no borrowed music) so they are safe on YouTube.

---

## 5. Weekly and daily workflow

| When (IST) | What | Task |
|---|---|---|
| **Sunday 11:43** | Read `final/PERFORMANCE_PLAYBOOK.md` and refresh the stats. Build next week's 21 posts plus a review page. Send one standalone **"APPROVAL NEEDED"** message with a **10 PM deadline**, then a **9:30 PM reminder**, and a "⏳ Still waiting" line on every reply until approved. | trig_01MRD2s1L6KFKbGNVa9EnPA4 |
| On approval | Copy the files to the repo root of the `instagram-assets` branch, push, byte-check every hosted copy, then create one one-shot scheduled task per slot (rate limit: ~10 create calls, then wait 60 s). | — |
| **8:00 / 13:00 / 19:00** | Each slot's task: byte-check → `ig.sh` → verify the caption and permalink → report the link | one-shot tasks |
| **8:20 / 13:20 / 19:20** | Facebook mirror + Threads mirror, commit the queue logs, one line with links (silent if nothing is new) | trig_013ub8tHfwjBshJcpowwGvvA |
| **~8:43 daily** | Comment hunt: 8–12 live posts from big local and food pages, 2 funny, safe comment options each, saved to `daily_comments/<date>_live.md` and sent as a file. The owner posts the comments by hand. | trig_01Ph5cadCpPi9KBd2HzM3ySo |
| 30 Jan 2027 | Reminder to renew the Threads token (expires ~6 Feb 2027) | trig_01SBwaQUZL949Ue4Aba6LmPD |

**Comment hunt accounts:**
- Local: valsad_foodies, heyvalsad, valsad_live, i_love_vapi, the_vapi_city, valsad_updates, the_avidbeing_.
- Food creators: kabitaskitchen, cookwithparul, nehadeepakshah, masterchefpankajbhadouria, bharatzkitchen, gujjufoodies.
- **Skip:** crime, police, accidents, politics, religion, sponsored or promo posts, posts that name a brand, health claims, and links already used.
- Comments must be under 150 characters, Hinglish where the post is Hindi, never name a brand, and never repeat a joke. Tag @satvik_milk_farm 1–3 times per list where it fits (the "28 L milk → 1 kg ghee" fact and "Vapi–Valsad" are good hooks).
- Script: `hunt.py` with a date cutoff advanced daily. If fewer than 5 safe posts are found, send what there is and say so.

---

## 6. Connectors, tools and access

### 6.1 Posting access
| What | How | Where the key is |
|---|---|---|
| Instagram + Facebook | **Meta Graph API v21.0, called directly** (`graph.facebook.com`) | Never-expiring System User / Page token in the environment's **Network secrets** for graph.facebook.com. The proxy injects it. Never ask for it in chat; if it stops working, the owner edits it in the environment settings. |
| Threads | Threads API v1.0 (`graph.threads.net`) | 60-day Threads user token in Network secrets, expires ~6 Feb 2027 |
| YouTube | **vidIQ connector** (YouTube's API has no never-expiring token) | Channel connected 16 Dec |
| Hosting media | `instagram-assets` branch of `tnarendra47-web/satvikmilkfarm`, served at `https://raw.githubusercontent.com/tnarendra47-web/satvikmilkfarm/instagram-assets/<file>` | Public GitHub raw |

### 6.2 Our scripts (`tools/` on the instagram-assets branch; in a fresh container restore them to `/home/user/satvik-instagram/tools/` with `fb_queue.json` and `threads_queue.json`)
| Script | Use |
|---|---|
| `ig.sh image <url> <caption_file>` | Single image to IG |
| `ig.sh carousel <caption_file> <en> <hi> <gu>` | 3-slide carousel |
| `ig.sh reel <video_url> <caption_file> [cover_url]` | Reel |
| `ig.sh fb_photo / fb_video / fb_album` | Facebook-only posts (then add an entry to `fb_queue.json` so the mirror doesn't double post) |
| `fb_backlog.py mirror` | Copies new IG posts to the Facebook page; log `fb_queue.json` |
| `threads_mirror.py mirror` | Copies new IG posts to Threads (max 2 per run, oldest first, stops on "action is blocked"); log `threads_queue.json` |
| `insights.py` | IG/FB/Threads stats → `dashboard/data/*.json` for the dashboard |
| Verify | `GET /{media_id}?fields=caption,permalink,media_type` and check the caption matches the file exactly |
| Commit | Copy both queue files to `tools/`, commit, `git push origin instagram-assets`. Commit messages end with the Co-Authored-By and Claude-Session lines. |

### 6.3 YouTube Short steps (every reel)
1. `vidiq_video_upload` with the raw GitHub mp4 URL.
2. `vidiq_social_post_draft_create`: platform YOUTUBE, channel UCRj8iPVpnwXErz0kHDrq-Og, **privacyStatus public**, title, description, tags.
3. `vidiq_social_post_publish` with the postId and revision.
4. `vidiq_social_post_status` to get the YouTube link.

The vidIQ free plan allows **3 YouTube uploads a day**; the count resets at 08:00 UTC (13:30 IST). A draft is never auto-published at the reset, so schedule a send_later to publish it.

### 6.4 Other connectors
| Connector | Status / use |
|---|---|
| **Canva** | AI images and video, and all non-challenge designs (launches, offers). generate-image gives only a 200 px preview: put the images in one create-design (one per page), then export-design PNG at 1080. The design quota is daily, so batch. Seedance is the most realistic video engine; it needs the AI-limit warning and explicit approval. |
| **vidIQ** | YouTube Shorts publishing. Its Instagram slot is kept on Satvik. |
| Gmail, Figma | Connected, not used |
| Postiz, Nango | Looked at, not used |
| **Composio** | **BANNED** by the owner (5 Dec), even when a tool says it's preferred |

### 6.5 Environment
- Cloud session container. The network allows Instagram hosts, www.canva.com, graph.facebook.com and graph.threads.net (secrets injected by the proxy) and package registries.
- Repo: `/home/user/satvikmilkfarm` (branch `instagram-assets`). Working tools: `/home/user/satvik-instagram`.
- Skills installed (reinstall in a new container): lemo-opuscar (house reel style), video-shotcraft (website promos), pixelfx (not used). Useful built-ins: yt-script, 11-youtube-skills, skill-creator, pdf/pptx/docx/xlsx, artifacts.

---

## 7. What performs (read before planning)

From `final/PERFORMANCE_PLAYBOOK.md` (24 Dec and 27 Dec reviews):
- **Reels get ~8–10× the reach of carousels.** Median reach since 8 Dec: reels 169, single images 22, carousels 16. Week 3: reels 90, carousels 10.
- **People, cows, the farm and our own products beat text cards by about 10×.** All-time top posts by likes: the 4 founders posts (22–29), "Meet our cows" reel, "Meet the team" reel, the sambrani "pooja room box" reel (1,571 reach at 10 PM), and the Christmas calf reel.
- **Evenings win:** 8 AM is the weakest slot; 8–10 PM posts did best (small sample).
- English captions outperform 3-language carousels (26 vs 18 median reach).
- Comments are almost always 0, so every caption needs an easy reply prompt.
- Threads: 17 views across 25 posts, so plain mirroring does nothing there. Threads needs native, short question posts and replies.
- Facebook: too small to measure (5 followers), and post insights need a permission we don't have.
- The 5–7 Dec spike (22–35K reach a day, +35 followers) was probably a boost or Explore traffic. Ask the owner whether an ad ran.
- Growth since then is 1–2 followers a week. The levers are more reels, real farm faces (at least 2 per week, so ask the owner for fresh phone clips every Sunday), daily comment hunts and a small weekly boost (needs OK).

---

## 8. Known problems and fixes

| Problem | Fix |
|---|---|
| **Threads rejects reels** with `status ERROR, UNKNOWN` when given Instagram's CDN video URL (30 and 31 Dec) | Post the reel to Threads from the **raw GitHub mp4** with the same cleaned caption, then write the entry into `threads_queue.json` (`threads_mirror` helpers: `clean`, `container`, `wait`). |
| A worker restart closes a pending tool approval (vidIQ publish) | Call `vidiq_social_post_publish` again with the same postId and revision; it's safe and never posts twice. |
| `create_trigger` rate limit | About 10 per burst, then wait ~60 s. |
| Broken Poppins fonts | Use `source/fonts_ttf/`. |
| ffmpeg 6 vs `mux.sh` | Mux by hand, loudnorm −14. |
| Slot missed because approval came late | Don't post it automatically. Ask: post now, move to a later slot, or skip. |
| Hashtag counts | The IG hashtag API needs Meta review (blocked). Check counts by hand on Instagram search each month. |

---

## 9. Open items (31 Dec)
- Missed post **d22_0800_check9_curd_starch** (Mon 28 Dec 8 AM) is waiting for the owner: post, move or skip.
- Proposed idea: a **"Comment a keyword" post** (e.g. "Comment TEST and we'll send you all 10 home tests as one PDF") is waiting for the owner. Inspiration: the @speedy_devv reel, which got 1,246 comments on 1,453 likes.
- Playbook changes still need the owner's OK: slots 12:30/19:00/21:00, 2 posts a day, a ₹300–500 weekly boost.
- Owner to confirm: bilona ghee process, FSSAI licence number on packs, photos of paneer/ghee/curd, brochure details, sambrani box typos.
- Saved reference reel for later: https://www.instagram.com/reel/DecqtaxhZmb/ (not started).
- Sun 3 Jan 13:00: the last Week 4 reel (calves). Sun 3 Jan 11:43: the Week 5 approval build.

---

## 10. File index
| Path | What |
|---|---|
| `CLAUDE.md` | Standing memory and rules |
| `final/README.md` | Master notes and pending items |
| `final/PERFORMANCE_PLAYBOOK.md` | What works; update every Sunday |
| `final/drafts_to_approve/weekN_*/` | `captions.py` → `posts.json` + `cap_<key>.txt`, slide builder (`ml_weekN.py`), reels (`reels_wN.py`), review page (`build_review.py`, `review.html`) |
| `final/plans/` | 30-day schedule, 90-post plan, realistic video prompts |
| `final/source/` | Logos, fonts, film sources, card builders |
| `final/brochures/` | Milk brochure + 5 product brochure drafts |
| `daily_comments/` | Daily comment-hunt lists |
| `dashboard/` | Dashboard page source and data |
| `tools/` | ig.sh, fb_backlog.py, threads_mirror.py, insights.py, queue logs |
| Repo root of `instagram-assets` | Every hosted media file (served by raw.githubusercontent.com) |

File naming: `w<week>_d<day>_<HHMM>_<slug>[_en|_hi|_gu].jpg`, plus `.mp4` and `_cover.jpg` for reels. Caption files are named `cap_d<day>_<HHMM>_<slug>.txt`.
