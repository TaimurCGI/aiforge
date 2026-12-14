# Work log

Newest entry on top. Every session (cloud or either PC) adds an entry when it finishes a task: date, where it ran, what was done, what's next. A new session reads the top entries before starting.

## 2026-12-14 (later) · this PC (Drive chat, G:\My Drive\AI Forge)

Done:
- GPT-6.3 Astra showcase: Taimur one-shotted 8 animation styles in Codex (about 22 min for the batch, about 1% of his weekly Pro limit, no image or video generator). Videos and a 26 s montage with a "8 styles in 22 minutes" grid opener in G:\My Drive\AI Forge\X Posts\Astra 8 styles\.
- Free pack live at https://astrakit.pages.dev (source kit/astra-styles, site kit/astra-site). "Doublespeed" and the "flowglad" product name removed; PDF left out. X visitors paste a post link; ?from=ig|li|fb|rd|th|tt|yt links skip that step and show "Follow @taimurcgi" + "Like the post on X" (the Astra post https://x.com/taimurcgi/status/2132237355641934112) with a small "No X? Download anyway". Unlocks counted per post or platform in the story-kit D1 table. An email page was built and then removed at Taimur's request (no emails were ever stored; table dropped).
- Posted by Taimur: Astra montage on X, Instagram (@timmyclaude, now "Taimur | Animated Stories"), LinkedIn, Facebook, Threads, YouTube Shorts; Reddit native posts in r/TopologyAI (3D) and r/ChatGPT (comic). A Reddit comment spotted mirrored hands in the comic video; hands check added to the pack's comic style and SKILL.md QA.
- Plans: G:\My Drive\AI Forge\X Posts\Astra 8 styles\Reddit plan.md, X Article\Promo plan.md.

Decisions (Taimur):
- Replies under other people's posts respond to the post; no own clips or numbers by default. No more reply batches under Astra hype threads.
- Reddit: native posts, no links; give the pack only when someone asks.
- Main goal is X follows and likes.

Next:
- Pull downloads per platform from D1 (`SELECT post_id, SUM(n) FROM unlocks GROUP BY post_id`).
- Taimur films a raw phone recording of Codex running the styles for r/OpenAI.
- X: one post a day (3D single next), Pixar kit Posts 2 to 4 in between.

## 2026-12-11 to 2026-12-14 · this PC (Drive chat, G:\My Drive\AI Forge)

Done:
- X Article "How To Make Pixar Style Story Reels With Claude + Higgsfield (Free Kit Inside)" finished and published by Taimur on 12 Dec: https://x.com/taimurcgi/status/2131867712511246469. Saved copy: G:\My Drive\AI Forge\X Article\Article text - final draft.md (his X version is the source of truth). Media in the same folder; videos 1 and 2c had the Cheer My Run end card cut (originals backed up in the session scratchpad).
- Free kit (kit/, untracked): the 7 skills merged into one story-reels skill with stage files; templates moved inside the skill so they install with it; README has "open the kit folder in Claude Code and say install the story-reels skill". Both zips rebuilt (47,217 bytes). Deployed to production with `wrangler pages deploy public --project-name story-reels-kit --branch main` (without --branch main it goes to a preview). Live download and page checked. Nobody has run the skill end to end in a fresh project yet.
- Promo research: top Article promo posts and posting rhythm saved to .claude/skills/x-article/references/top-articles.md (Drive). Plan, day 1 numbers and Posts 2 to 4 in G:\My Drive\AI Forge\X Article\Promo plan.md.
- Leads: Elavate form answers (11 Dec); Jan @janxbauer reply and DM drafted (docs/leads-x.md, 13 Dec).

Decisions (Taimur):
- The Article may name Cheer My Run; X posts, the kit and people stay unnamed. NY Mobile can be named in private DMs.
- Never put his personal rules ("No alcohol.") in public prompts.
- Swearing in X posts is OK but never the f word, and only where it adds punch.
- OK to copy the structure and wording of top niche posts closely, with his own true numbers.
- In lead DMs link only taimur.framer.website.
- Publish Articles with no caption (Finn, caesar, Theo do the same); promote with quote posts that have a reel attached.

Half finished:
- Day 1 promo post got 36 views. Account has 21 followers and no verified badge. Plan: about 10 replies a day under fresh niche posts, 1 post a day (Posts 2 to 4 ready), repost 1 or 2 niche posts a day.
- Git: docs changes and kit/ are not committed yet.

Waiting on Taimur:
- Whether to get X Premium (his call).
- Sending the Jan reply and DM.
- Uploading story-reels.zip to the Claude app once to confirm it installs.

Sentence for the next chat: "Read docs/log.md and G:\My Drive\AI Forge\X Article\Promo plan.md, then find today's fresh niche posts for my replies and tell me which promo post goes out next."

## 2026-10-16 · this PC (C:\Users\User\Desktop\Taimur\AI Animation)

Done:
- Next item 1: downloaded the 27 CheerMyRun reels straight into the synced Drive folder, G:\My Drive\AI Forge\Portfolio\CheerMyRun, one subfolder per story (The cheers were clues, Km 32 first papa, 25 years of cleaning, Run for me too), files named by market (US.mp4, BR.mp4, ...). All 27 are valid MP4s, 20 to 30 MB each. No manual upload needed.
- docs/cheermyrun.md: "In Drive" column filled for all 27.
- "The cheers were clues" US (30.0 MB) and The Proposal.mp4 (60.4 MB) are different files. Same story or not still needs a look by eye.

- Instagram (signed in as taimurcgi in the app's browser pane): read views, likes and comments for all 9 accounts. 27 of 30 catalogued reels are posted, about 223K views total; top reel Km 32 first papa DE at 123K. UK versions aren't posted. Market per account and all numbers are in docs/cheermyrun.md. Taimur confirmed 36 more reels on those accounts are his (2 others, a JP real-runner ad and a meme, are not); added them, so the catalog now has 66 reels, 63 posted, about 289K views total.
- Git on this PC now commits and pushes as TaimurCGI <taimurali969@gmail.com> (it was set to MominaAli1). The earlier commit was re-authored and force-pushed.

Next:
2. Framer: all fixes in docs/framer-fixes.md published 2026-10-16. Left: form recipient email unverified in Framer (Taimur), email button in the hero portrait card (optional).
3. (cloud chat) Outbound and Content Engine sheets, then scheduled routines.
4. Re-count 21 Oct: 601,151 views across 110 reels, 600K+ published 21 Oct on all three pages (version 4589cb1ef).
5. Market pages /brazil and /germany are live (19 Oct). Next candidates: /us and /spain-latam, built the same way (docs/framer-fixes.md).

## 2026-10-16 · cloud chat ("AI animation portfolio setup")

Done:
- Google Drive moved to cgiforge@gmail.com. AI Forge files copied into AI Forge/Portfolio (CheerMyRun with French, German and Japanese versions; Ketro; JTX) and AI Forge/Research. Shinzo Matcha copied into CGI Forge/Clients.
- CheerMyRun campaign catalogued in docs/cheermyrun.md: 30 reels, 3 already in Drive, 27 new. scripts/download-cheermyrun.bat downloads the 27.
- Framer fix list ready in docs/framer-fixes.md.
- cgiforge repo created, with its own CLAUDE.md and docs/export-prompt.md.

Next (needs a session on a PC):
1. Run scripts\download-cheermyrun.bat and upload the folders to Drive: AI Forge/Portfolio/CheerMyRun.
2. Apply docs/framer-fixes.md to the Framer site. Show changes before publishing.
3. Sign in to Instagram in the sidebar browser and fill in real view counts in docs/cheermyrun.md.

Next (cloud chat):
4. Build the Outbound and Content Engine sheets in AI Forge on Drive, then the scheduled routines.

Waiting on Taimur:
- Exact CheerMyRun view counts (some reels passed 120K) and how he keeps characters consistent (for the site's point 03).
