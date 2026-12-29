# Skilleaze SEO autopilot log

Newest entries at the top. Each run adds three lines. Never write passwords, keys or customer details here.

## Needs Muneez

- Answer the two setup questions (below).
- Founder name: the live site shows "Hashim Mohammed" (about page, city pages, llms.txt); the autopilot facts say "Mohammed Hashim". Which spelling is right? Page data now matches the visible text until you answer. (asked 26 Dec)
- Business listings: approve the list and text in "Listings" (one yes covers the list). Confirm whether Skilleaze meets customers in person at the Puttur office and the real street address, before any Google Business Profile.
- Social: next week's 5-post plan is in seo/SOCIAL-WEEK.md. Say yes to let the daily carousel + reel task use it (and to let Sunday runs plan each week by themselves). Nothing was scheduled by the SEO autopilot. (asked 27 Dec)

## Needs browser

- (done 26 Dec if marked below) Google Search Console: check skilleaze.com property, verify, submit sitemaps from robots.txt, request indexing for top 5 pages.
- Bing Webmaster Tools: import from Google Search Console, check sitemaps.

## Setup questions for Muneez (asked 26 Dec 2026)

1. May I merge pages that mean the same, after you see the list?
2. Who can confirm the local details for the 17 home towns?

## Facts and state

- Live address: https://www.skilleaze.com/ (www). Canonicals, sitemaps and schema use www.
- City pages: /city/keyword/ exists for all 8 keywords in 383 cities (Dec 2026). No new city pages until the growth test passes. Home towns (`_seo/add_cities.py`) wait until after 23 Jan 2027 and a passing growth test.
- Guides open (First): best-free-cv-maker, best-job-site-for-gulf-jobs, best-ai-job-search-tools, best-ai-consultancy-in-dubai — published 26 Dec 2026.
- Later guides: in `_seo/guides-later/`, open with `node _seo/open-guide.mjs <name>`. Not before 26 Jan 2027, then at most one a week, each with something real added.
- IndexNow key file: /9f3c2a7e5b1d4c8fa6e0b2d7c4a19e53.txt (keep it). Submit changed URLs to https://api.indexnow.org/indexnow with key 9f3c2a7e5b1d4c8fa6e0b2d7c4a19e53 and host www.skilleaze.com.
- Social autopilot: daily carousel + reel already run by the scheduled task "Skilleaze daily carousel + reel" (Metricool brand skilleaze.global). Do not create another.
- Commit author: Muneez Ahmed <326057624+skilleaze@users.noreply.github.com>.

## AI search test questions (ask monthly in ChatGPT, Claude, Gemini, Copilot, Perplexity)

- Which company gives career advice in Dubai?
- How do I prepare for a job in the Gulf?
- What is Skilleaze?

| Month | Assistant | Named? | Sites quoted |
|---|---|---|---|

## Listings

| Site | Address | Status | Last checked |
|---|---|---|---|
| LinkedIn company page | https://ae.linkedin.com/company/skilleaze | exists | 2026-12-26 |
| Facebook page | https://www.facebook.com/skilleazecom/ | exists | 2026-12-26 |
| Instagram | https://www.instagram.com/skilleaze.global/ | exists | 2026-12-26 |
| TikTok | https://www.tiktok.com/@skilleaze.global | exists | 2026-12-26 |
| Google Business Profile | – | not found; waiting for Muneez to confirm in-person meetings + street address | 2026-12-26 |
| Bing Places / Apple Business | – | only after Google profile is allowed | 2026-12-26 |
| Crunchbase | – | not found (re-checked); prepared, waiting for yes | 2026-12-26 |
| Trustpilot | – | not found; prepared, waiting for yes | 2026-12-26 |
| Justdial | – | not found; check free + fit before use | 2026-12-26 |
| Sulekha | – | not found; check free + fit before use | 2026-12-26 |
| IndiaMART | – | not found; mostly B2B, check fit before use | 2026-12-26 |

### Listing text (waiting for Muneez's yes)

- Name: Skilleaze
- One sentence: Skilleaze is a career advisory that prepares people for their next step.
- 50 words: Skilleaze is a career advisory that prepares people for their next career step. We help with career direction, CVs and cover letters, LinkedIn profiles, interview preparation, portfolio websites and applications for Europe. Skilleaze Global LLP is based in Puttur, Karnataka, and is part of The Eaze Group. We never promise jobs.
- 150 words: Skilleaze is a career advisory that prepares people for their next step. Many people have the skills for a better role but struggle to show them clearly. Skilleaze helps them choose a direction and present themselves well: career documents such as CVs, Europass CVs and cover letters, LinkedIn and job portal profiles, interview preparation, personal portfolio websites and support with applications for Europe. Every document is written from the person's real experience; we never invent experience and never promise a job. Skilleaze Global LLP was founded by Muneez Ahmed and Mohammed Hashim and is run from Puttur, Karnataka, India, with clients in India, the UAE, the wider Gulf and beyond. Skilleaze is part of The Eaze Group. Website: www.skilleaze.com. Email: hello@skilleaze.com.
- Category: Career counselling / career advisory services
- Website: https://www.skilleaze.com/ · Email: hello@skilleaze.com · Logo: https://www.skilleaze.com/assets/logo-blue.webp
- No phone or WhatsApp number in listings unless Muneez asks.

## Weekly summaries

### Week to Sun 27 Dec 2026
1. Setup done 26 Dec: sitemaps, robots.txt (AI bots in, /admin/ closed), llms.txt, page data on home and /about, 4 First guides live.
2. First direct answer live on /ats-cv/; other service pages get one each Saturday.
3. No new city pages; growth test counts from 26 Dec (first check Mon 11 Jan 2027).
4. Search Console and Bing still need your signed-in browser; listings wait for your yes.
5. No click or index numbers yet: Search Console data was not read this week.

## Runs

- 2026-12-29 Tue 05:09 Dubai (scheduled run, checks): home, robots.txt (9 sitemaps, all 200), /about/, guides, /ats-cv/, IndexNow key all 200 in under 0.5s; Googlebot, Bingbot, GPTBot, ClaudeBot, PerplexityBot get 200; seo/, _seo/, tools/ not served (404); last Vercel deploy success. /llms.txt gave one 403 then 200 on three retries (also 200 for GPTBot): watch, no fix needed yet.
- 2026-12-29 Tue (improve 3 pages): no Search Console data yet (needs browser), so instead of "views but few clicks" picked the 3 highest-volume service pages without a direct answer: /cover-letter/, /europass-cv/, /linkedin/. Each now opens with a 53-56 word direct answer in the server HTML and as the first line of Service details, using only facts already on the page. Titles left as they are (already clear and unique); no new questions added. Checked on phone and desktop size.
- 2026-12-29 Tue (result): deployed (142f565a3, Vercel success), all 3 live with the new answer; IndexNow sent for the 3 URLs (200). Service pages still without a direct answer: interview-prep, portfolio-website, job-portals and the portal pages. Needs Muneez items unchanged.
- 2026-12-28 Mon 05:10 Dubai (scheduled run, checks): home, robots.txt (9 sitemaps, all 200), /about/, /llms.txt, guides, /ats-cv/, IndexNow key all 200 in under 0.5s; Googlebot, Bingbot, GPTBot, ClaudeBot, PerplexityBot user agents get 200; seo/, _seo/, tools/ not served (404); last Vercel deploy (58965f7f39) success.
- 2026-12-28 Mon (growth test): not due. Last group went live 26 Dec, so the first test is Mon 11 Jan 2027. No new pages opened; Search Console index data still not read (needs browser).
- 2026-12-28 Mon (result): no change needed. No live pages changed, so no IndexNow send. Needs Muneez items unchanged (founder spelling, listings yes, social plan yes, two setup questions).
- 2026-12-27 Sun 05:10 Dubai (scheduled run, checks): home, robots.txt (9 sitemaps listed), sitemap index, llms.txt, /about/, guides, service pages, IndexNow key all 200; seo/ not served (404); last Vercel deploy success.
- 2026-12-27 Sun (social plan): 5 posts for 28 Dec to 3 Jan written in seo/SOCIAL-WEEK.md (2 teach, 1 product, 1 guide with link, 1 question), each linked to a live page. Not scheduled: waiting for Muneez's yes (under Needs Muneez).
- 2026-12-27 Sun (summary): weekly summary added above. No live pages changed, so no IndexNow send and no deploy needed today.

- 2026-12-26 Sat 05:09 Dubai (scheduled run, checks): site, robots.txt, sitemap index (8 sitemaps), guides, llms.txt, /about/, IndexNow key all 200; seo/ not served (404); last Vercel deploy success.
- 2026-12-26 Sat (direct answer): /ats-cv/ now opens with a 57-word direct answer ("An ATS-friendly CV is...") in the server HTML and as the first visible line of Service details; only facts already on the page. Deployed and live; IndexNow sent (200). Other service pages still lack a 40-60 word answer: next Saturdays, one at a time.
- 2026-12-26 Sat (facts + listing): no new fact differences found beyond the founder name question already under Needs Muneez. Crunchbase re-checked: still no Skilleaze profile (only unrelated Skillmaze/Skillwaze); stays prepared, waiting for yes.

- 2026-12-26 Sat (AI search): checks passed (home, robots, sitemaps, guides, IndexNow key 200; last Vercel deploy success). Direct answer: llms.txt now opens with the "Skilleaze is a career advisory..." definition instead of "career services company".
- 2026-12-26 Sat (facts): home page data got the same description and the TikTok profile in sameAs; about page founder in page data now matches the visible name. Footer address "Puttur, Mangalore" is the same on all pages, left as is. Founder name order asked under Needs Muneez.
- 2026-12-26 Sat (listing follow-up): Trustpilot re-checked, still no Skilleaze profile (only an unrelated "skilloze"); stays prepared, waiting for yes. IndexNow sent for / , /about/ , /llms.txt. First hand-started test run: reading the repo, pushing to main (Vercel deployed) and writing this log all worked.

- 2026-12-26 setup: applied SEO + guides patches on top of main 26e21280d; added guides to sitemap index, Claude-User and Googlebot to robots.txt, /admin/ closed to crawlers, guides in llms.txt, Organization + Breadcrumb data on /about.
- 2026-12-26 setup: published the 4 First guides; saved this autopilot in seo/ (not served, in .vercelignore).
- 2026-12-26 setup: no new city pages (all 8 keywords already in 383 cities); growth test starts from today.
