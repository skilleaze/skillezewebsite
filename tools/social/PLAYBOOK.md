# Skilleaze daily social content — playbook

Every day: **one carousel** (7 slides, 1080×1350) and **one reel** (1080×1920, 30–45 s motion graphics with voiceover), each with a **comment keyword** that leads to a **free download** on skilleaze.com/resources/. Posted automatically through **Metricool** (brand `skilleaze.global`, blogId `7946932`, timezone Asia/Dubai). The owner approved fully automatic posting on 23 Dec 2026 — no approval step.

## Content rules (never break)
- Never promise jobs, interviews, interview calls, “100% ATS score” or ATS approval. Never invent reviews, testimonials, statistics or results.
- Every number or news claim must come from a source found that day (web search) and be credited on the slide (“Source: …”) and in the caption.
- Prices always in three currencies: **AED 20 · ₹490 · $6** for the ATS CV (50% off; originals AED 40 · ₹980 · $12). Other prices: Cover letter AED 5/₹100/$2, Europass AED 25/₹590/$9, LinkedIn AED 30/₹690/$10, Job portal AED 30/₹690/$10, Portfolio AED 39/₹990/$15. Original price = double, shown struck through.
- “Limited time” is fine; never “only today” unless it is true.
- No watermarks of any kind on videos or images (no faded logo in the background). The small Skilleaze seal in the top-left corner is the only branding.
- Brand: navy #042D7C, royal #053BA0, ink #2C3E50, mist #F8F9FA, silver #E3E4E8. Headlines Cormorant Garamond (never italic), everything else Lato, Bebas Neue only for big numbers. Fonts are in `fonts/`.
- Mix: mostly value (UAE/GCC/India job-market news, salary/hiring data, CV, LinkedIn, interview, job-portal, visa/relocation tips). About 1 in 3 posts can end with a stronger Skilleaze offer; every post ends with the offer line at least.
- Don't repeat a topic or keyword used in the last 30 days — check `resources/resources.json` and `social/` folders.

## Creative standard (owner's request, 23 Dec 2026)
- Carousels must look designed, not templated: vary the layout every day (full-bleed photo covers, split photo/text, big-number data slides, overlapping cards, bold colour blocks). Never reuse yesterday's cover layout.
- Use **real photos with real faces** (professionals, office, interviews, Dubai/India workplaces) on the cover and at least 2 more slides. Sources in order: Unsplash (free, credit not required but keep the photographer name in `captions.md`), Magnific `stock_search` → `stock_download` (licensed stock), then a photoreal Dreamina image only if nothing fits. No photos of real public figures. Photos must look natural, never like the person is endorsing Skilleaze or got a job through it.
- Reels: hook text on screen in the first second, a cut or motion change every 1–2 s, kinetic type synced to the voiceover, photo/B-roll moments between graphic scenes, progress cue, strong end card. Aim for people watching to the end.

## Daily steps
1. **Research** (WebSearch): today's UAE/GCC/India job-market news or a practical job-search topic. Note sources.
2. **Resource**: write a one-page A4 resource (checklist, guide, template, script) in `resources.html` style, add a `<section id="<slug>">`, export with `python3 res_pdf.py resources.html <slug> ../../resources/files/<File>.pdf`. Add an entry to `resources/resources.json` (slug, KEYWORD, title, subtitle, description, file, date), make the preview webp (`pdftoppm -r 110 -png -singlefile … && PIL thumbnail 900×1300 → resources/img/<File>.webp`), then `python3 build_resources.py`.
   Carousel and reel each get their own keyword + resource (two per day), or share one if the topics match.
3. **Carousel**: copy `carousel.html`, rewrite the 7 slides (cover → data → data → insight → tips → “Comment KEYWORD” → offer with three currencies). Render: `python3 slides.py <abs html> <outdir> carousel-0 7`. Check every slide by eye (text fits, no overlaps).
4. **Reel**: write a 70–95-word voiceover script ending “Comment KEYWORD and we'll send it to you.” Generate it with Dreamina TTS (`generate_audio`, model `elevenlabs_v3`, voice “Ivy” id `21489937920307`, platform `dmop`, canvas projectId `5e1c2a7b-9d34-4f61-8a2e-3b7c0d9f4a12`, ~10 credits). Download the mp3 and the .srt (curl works on the capcut/ibyteimg URLs). Copy `reel.html`, rebuild scenes s1…s8 to match the script, set segment times from the .srt, render with `python3 render_reel.py <abs html> <srt> <framesdir> <duration+1> 24 '<segments json>'`, then encode:
   `ffmpeg -framerate 24 -i frames/f%05d.jpg -i vo.mp3 -filter_complex "[1:a]apad=pad_dur=1,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart reel.mp4`. Check 6–8 stills.
5. **Publish files**: copy PNGs + MP4 into `social/YYYY-MM-DD/`, commit to `main` (resources + social folder), push, wait for the Vercel deploy (commit status “success”), confirm the URLs return 200.
6. **Pick the best times**: call Metricool `getBestTimeToPostByNetwork` (blogId 7946932, Asia/Dubai, last 30–60 days) for instagram, facebook and tiktok. Choose today's strongest slot for the carousel and the next-strongest slot at least 2 hours apart for the reel, both still ahead of now. If there's no data, use 18:00 (carousel) and 20:00 (reel) Dubai.
7. **Post via Metricool** (`createScheduledPost`, blogId 7946932, autoPublish true):
   - Carousel: instagram (POST), facebook (POST), linkedin, threads, tiktok (photo carousel).
   - Reel: instagram (REEL), facebook (REEL), tiktok, youtube (short, madeForKids false, category EDUCATION), linkedin, threads.
   - **Stories (owner's request, 24 Dec 2026)** — every carousel and reel also goes to Stories on instagram (type STORY) and facebook (type STORY), no text field:
     - Reel story: the same MP4, scheduled 15 minutes after the reel.
     - Carousel story: a 1080×1920 image made from the cover slide (cover centred on navy #042D7C, “New post 👆 swipe through” on top, “Comment KEYWORD for the free download” at the bottom, Lato, no watermark), saved as `social/YYYY-MM-DD/story-carousel.png`, scheduled 15 minutes after the carousel.
   - TikTok photo carousels must be JPEG (quality ~92): TikTok rejects PNG photo posts. Upload JPEG copies of the slides for TikTok.
   - Captions: hook, 2–4 lines of value, “📥 Comment KEYWORD and we'll send you …”, offer with three currencies + WhatsApp +971 56 705 3289, sources (carousel), 6–9 hashtags.
8. **Log**: save `captions.md` (captions + keyword DM replies with resource links) in `tools/social/YYYY-MM-DD/` and commit.

## Comment → DM automation (Meta Business Suite)
Set up through the Claude in Chrome extension (owner's Chrome, signed in to Meta), from the cloud. The daily content task does this right after publishing the resources and BEFORE scheduling the posts, so the automation is live before anyone can comment. An hourly safety-net task (14:07–23:07 Dubai) re-checks and fills any gaps; when Chrome can't be reached it retries every 10 minutes. For each new keyword of the day:
1. Open business.facebook.com → switch account to **Skilleaze** (search "skilleaze" in the switcher) → Inbox → Automations → Create Automation → **Comment to message**.
2. Name `Free resource – KEYWORD (title)`, keep Messenger + Instagram on, keyword chip = KEYWORD only.
3. Private message: `Here's your free <title> 👇 https://www.skilleaze.com/resources/<slug>/ — Want us to write your CV for you? ATS-friendly CV for AED 20 / ₹490 / $6 (50% off). Just reply here or WhatsApp +971 56 705 3289.` Click inside the message box before typing (typing while the keyword box has focus turns the text into keyword chips).
4. Comment reply: `Sent! Check your DMs for the free <short title> 📩`. Save Changes and confirm it appears in "Your automations".
Live now: CHECKLIST → /resources/checklist/, KEYWORDS → /resources/keywords/ (set up 23 Dec 2026). Keywords stay live; don't delete old ones.
