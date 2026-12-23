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

## Daily steps
1. **Research** (WebSearch): today's UAE/GCC/India job-market news or a practical job-search topic. Note sources.
2. **Resource**: write a one-page A4 resource (checklist, guide, template, script) in `resources.html` style, add a `<section id="<slug>">`, export with `python3 res_pdf.py resources.html <slug> ../../resources/files/<File>.pdf`. Add an entry to `resources/resources.json` (slug, KEYWORD, title, subtitle, description, file, date), make the preview webp (`pdftoppm -r 110 -png -singlefile … && PIL thumbnail 900×1300 → resources/img/<File>.webp`), then `python3 build_resources.py`.
   Carousel and reel each get their own keyword + resource (two per day), or share one if the topics match.
3. **Carousel**: copy `carousel.html`, rewrite the 7 slides (cover → data → data → insight → tips → “Comment KEYWORD” → offer with three currencies). Render: `python3 slides.py <abs html> <outdir> carousel-0 7`. Check every slide by eye (text fits, no overlaps).
4. **Reel**: write a 70–95-word voiceover script ending “Comment KEYWORD and we'll send it to you.” Generate it with Dreamina TTS (`generate_audio`, model `elevenlabs_v3`, voice “Ivy” id `21489937920307`, platform `dmop`, canvas projectId `5e1c2a7b-9d34-4f61-8a2e-3b7c0d9f4a12`, ~10 credits). Download the mp3 and the .srt (curl works on the capcut/ibyteimg URLs). Copy `reel.html`, rebuild scenes s1…s8 to match the script, set segment times from the .srt, render with `python3 render_reel.py <abs html> <srt> <framesdir> <duration+1> 24 '<segments json>'`, then encode:
   `ffmpeg -framerate 24 -i frames/f%05d.jpg -i vo.mp3 -filter_complex "[1:a]apad=pad_dur=1,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart reel.mp4`. Check 6–8 stills.
5. **Publish files**: copy PNGs + MP4 into `social/YYYY-MM-DD/`, commit to `main` (resources + social folder), push, wait for the Vercel deploy (commit status “success”), confirm the URLs return 200.
6. **Post via Metricool** (`createScheduledPost`, blogId 7946932, autoPublish true):
   - Carousel at **18:00 Dubai**: instagram (POST), facebook (POST), linkedin, threads, tiktok (photo carousel).
   - Reel at **20:00 Dubai**: instagram (REEL), facebook (REEL), tiktok, youtube (short, madeForKids false, category EDUCATION), linkedin, threads.
   - Captions: hook, 2–4 lines of value, “📥 Comment KEYWORD and we'll send you …”, offer with three currencies + WhatsApp +971 56 705 3289, sources (carousel), 6–9 hashtags.
7. **Log**: save `captions.md` (captions + keyword DM replies with resource links) in `tools/social/YYYY-MM-DD/` and commit.

## Comment → DM automation
Not available through the connected tools yet. Each day's keyword and DM reply are in that day's `captions.md` so they can be loaded into ManyChat (or similar) once connected; the resource pages work on their own at skilleaze.com/resources/.
