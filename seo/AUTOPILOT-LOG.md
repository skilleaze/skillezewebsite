# Skilleaze SEO autopilot log

Newest entries at the top. Each run adds three lines. Never write passwords, keys or customer details here.

## Needs Muneez

- Answer the two setup questions (below).
- Founder name: the About page was changed to "Mohammed Hashim" on 29 Dec (commit "correct spelling of Mohammed Hashim"), so that spelling is now taken as right; llms.txt now matches (2 Jan). But 46,267 city pages still show "Hashim Mohammed" in the founder card. Fixing them is one template-wide change, over the 10-pages-a-day limit: say yes to change them all at once (or no, if "Hashim Mohammed" is right and the About page should go back). (asked 26 Dec, updated 2 Jan)
- Business listings: approve the list and text in "Listings" (one yes covers the list). Confirm whether Skilleaze meets customers in person at the Puttur office and the real street address, before any Google Business Profile.
- Twin pages (merge question 1): in all 378 cities /city/cover-letter-writing-service/ is the same page as /city/cover-letter/ (same H1 and description), and /city/portfolio-website/ is the same as /city/personal-portfolio-website/. The cover-letter-writing-service and portfolio-website copies still have broken titles ("Cover Letter Writing Service · Cover Letter Writing Service"); fixing them alone would make 756 exact duplicate titles. Proposal: keep the section 7 addresses (cover-letter-writing-service, portfolio-website), point the twins' canonical to them (or redirect), then fix the titles. Say yes or no. (asked 29 Dec)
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
| Justdial | – | still not found (web search 2 Jan); check the free basic listing and fit at sign-up; waiting for yes | 2027-01-02 |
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

- 2027-01-02 Sat 05:09 Dubai (scheduled run, checks): home, robots.txt (9 sitemaps, all 200), /about/, /llms.txt, a guide, /ats-cv/, a city page, /indeed/, IndexNow key all 200 in under 0.6s; Googlebot, Bingbot, GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot get 200; seo/, _seo/, tools/ not served (404); last Vercel deploy success.
- 2027-01-02 Sat (AI search): /indeed/ now opens with a 60-word direct answer in the server HTML and as the first line of Service details (only facts already on the page). Facts check: email, definition and sameAs match on home, about and llms.txt; llms.txt founder name changed to "Mohammed Hashim" to match the About page (city pages: under Needs Muneez). Listing follow-up: Justdial still has no Skilleaze listing; stays waiting for yes. Checked phone and desktop on a local copy.
- 2027-01-02 Sat (result): deployed dca848578 (Vercel success); /indeed/ and /llms.txt live with the changes; IndexNow sent for the 2 URLs (200). Service pages still without a direct answer: /foundit/, /shine/ (next Saturdays).

- 2027-01-01 Fri 05:09 Dubai (scheduled run, checks): home, robots.txt (9 sitemaps, all 200), /about/, /llms.txt, a guide, /ats-cv/, a city page, IndexNow key all 200 in under 0.5s; Googlebot, Bingbot, GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot get 200; seo/, _seo/, tools/ not served (404); last Vercel deploy success.
- 2027-01-01 Fri (something real on 3 main pages): picked the 3 service pages for the highest-volume section 7 keywords (no Search Console data yet). /ats-cv/: a before/after CV line with why it works, marked as an illustration, not a client. /europass-cv/: sourced facts (European Commission runs Europass free in 31 languages; you build a profile first; CEFR A1-C2 groups, Council of Europe) with source links, plus a CEFR language-line example. /portfolio-website/: a 5-part project example, marked as an illustration. Visible section and server HTML both; no prices or claims added. Checked phone and desktop on a local copy.
- 2027-01-01 Fri (result): deployed 87d6e0671 (Vercel success); all 3 live (200) with the new sections; IndexNow sent for the 3 URLs (200). Needs Muneez items unchanged.
- 2026-12-31 Thu 05:09 Dubai (scheduled run, checks): home, robots.txt (9 sitemaps, all 200), /about/, /llms.txt, guides, /ats-cv/, IndexNow key all 200 in under 0.6s; Googlebot, Bingbot, GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot get 200; seo/, _seo/, tools/ not served (404); last Vercel deploy success.
- 2026-12-31 Thu (guide + links): found that no page outside /guides/ linked to the 4 guides (only the sitemap). Improved /guides/best-job-site-for-gulf-jobs/: degree attestation and passport-number advice, a section on Bayt/Naukrigulf/GulfTalent profiles, 2 new questions (applying from India, profile without a CV), all facts from our own blog posts; plus a "Related on Skilleaze" list. Linked it from /naukrigulf/, /bayt/, /gulftalent/ and the 2 Gulf blog posts; linked /guides/best-free-cv-maker/ from /ats-cv/ and /blog/free-ats-checkers-explained/, and gave that guide its own related list. 9 pages, still one keyword link per guide. Checked phone and desktop on a local copy.
- 2026-12-31 Thu (result): deployed 2db855902 (Vercel success); all 9 pages 200 on the live site with the new links; IndexNow sent for the 9 URLs (200). Next Thursdays: link the other 2 guides (best-ai-job-search-tools, best-ai-consultancy-in-dubai) from related pages. Needs Muneez items unchanged.
- 2026-12-30 Wed 05:09 Dubai (scheduled run, checks): home, robots.txt (9 sitemaps, all 200), /about/, /llms.txt, guides, /ats-cv/, a city page, IndexNow key all 200 in under 0.6s; Googlebot, Bingbot, GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot get 200; seo/, _seo/, tools/ not served (404); last Vercel deploy success.
- 2026-12-30 Wed (technical): page data audit of 46,714 pages: all JSON-LD parses, no star ratings. 18 pages had no BreadcrumbList; added Home > Service to 10 service pages (ats-cv, cover-letter, europass-cv, linkedin, interview-prep, portfolio-website, job-portals, naukri, naukrigulf, bayt). Still without: indeed, foundit, shine, gulftalent, home, /locations/, /blog/, /guides/ (next Wednesday); 15 /resources/ pages and /policies/ have no page data at all. Speed: every city page and /about loaded 3.2 MB of photos (founder-muneez, founder-hashim, office-cover PNG, shown at most 188px / 349x620); resized them at the same addresses to 1.2 MB, full colour, no visible change (256-colour tried and rejected: skin tones changed). Pages still point at PNG though WebP copies (30-44 KB) exist; switching would touch ~46,000 pages, so left. Not-indexed pages: no Search Console data (needs browser).
- 2026-12-30 Wed (result): deployed 8c7a14a28 (Vercel success), breadcrumb live on all 10, new image sizes live; IndexNow sent for the 10 URLs (200). Vercel's default bot check started challenging this cloud address after many test requests (403 / challenge 708 on curl and headless browser; no attack mode, no custom firewall), so the phone/computer look was done twice on the live site, failed, and was done on a local copy instead: fine at both sizes. Same cause as the 29 Dec /llms.txt 403; real visitors and verified crawlers are not affected as far as can be seen. Needs Muneez items unchanged.
- 2026-12-29 Tue (extra, Muneez asked: "do everything that doesn't need me"): direct answers (53-58 words, facts already on each page) added to /interview-prep/, /portfolio-website/, /job-portals/, /naukri/, /naukrigulf/, /bayt/, /gulftalent/. That is 10 direct-answer pages today, the daily limit; /indeed/, /foundit/, /shine/ are next (any run).
- 2026-12-29 Tue (fault fix, full site audit of 46,712 pages): 0 broken internal links, 0 duplicate canonicals, every page has one title, description and canonical. 123 city pages had cut-off titles with a " · " fragment; they now read "Keyword in City | Skilleaze" (Hamilton NZ pages: "Hamilton, New Zealand", like their city page); Bandar Seri Begawan and Newcastle hub titles now use the usual hub pattern. Only duplicate titles left: the 383 cover-letter-writing-service twins (under Needs Muneez). Home, about and policies have a hidden crawler H1 plus the visible H1: acceptable, left. Many images have no width/height attributes (template-wide); sizes come from CSS, left.
- 2026-12-29 Tue (extra, result): deployed ad8983976 (Vercel success), spot-checked live titles and pages (200); IndexNow sent for all 132 changed URLs (200). Still needs Muneez's browser: Search Console, Bing, the monthly AI answer test.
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
