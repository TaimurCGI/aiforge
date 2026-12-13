---
name: x-article
description: Write a long-form X Article for Taimur in the AI animation / AI video niche, built on the patterns of the top Articles in that niche, in his voice, with every claim sourced, plus the cover, the media plan and the launch posts. Use when Taimur asks for an X Article, a "viral article", a long post or guide for X, a write-up to go with a free kit or skill drop, or asks to improve an Article draft.
---

# X Article

Taimur posts long-form X Articles to get seen by brands (memory: x-goal-brands). Each Article teaches something real, proves it with his own numbers and gives away a free kit, then points brands to his DMs. Claude drafts and builds the media. Claude never posts, publishes or drafts inside X for him: he pastes it himself (scripting x.com breaks X's automation rules).

The patterns below come from reading the top 10 Articles in this niche in full (Dec 2026). The numbers and links are in `references/top-articles.md`. Refresh them before each new Article (step 1), because what works on X moves fast.

## 1. Research what's winning now
1. Search X (browser pane, or web search limited to x.com) for Articles and posts in the niche from the last 30 days: AI animation, AI video, Claude + video tools, story reels, ads.
2. For each strong one record views, likes, bookmarks, read time, title, cover and its shape. Read the top 3 in full.
3. Show Taimur every link with its numbers (memory: research-links).
4. Bookmarks above likes means a reference people save. That is the target.

## 2. Pick the angle
- **One promise.** "How to make [a named style or result] with Claude (+ the tool)". It's about what the reader will make, not the author's story. Organic and paid get separate Articles.
- **A real result of Taimur's is the proof.** One video and one number he can show.
- **A free thing.** A kit, a skill, a prompt pack. Every Article above 200K views had one.
- **It works for any product.** If the proof is from one client, add a chapter on using it for other products and say which examples are untested.

## 3. Claims sheet first
Before writing, make `docs/x-article-<slug>.md` with a table: claim, number, source, date, OK to publish.
- Every number traces to a record or to Taimur's own words. If it's missing, ask him. Never estimate in public copy.
- **No averaging tricks.** Cost or views "per reel" means per finished main reel. (The "$7 a reel" figure averaged in 10 cheap second versions; per finished reel it was about $15.)
- Round where it reads better (59,815 → 60K) and keep the exact figure in the sheet.
- Organic stays organic. Paid results only in a paid Article (memory: organic-not-ads).
- Written copy avoids client, product and platform names, loosely (memory: public-no-client-names). Credit client-written stories as the client's, without naming them.
- When the record and Taimur disagree (for example which tool made the videos), show him the conflict once. His answer wins.

## 4. Structure
Write the paste-ready text in `docs/x-article-<slug>-paste.md`. Target **1,000 to 1,700 words of prose (4 to 7 min read)**. Go longer only for a manual readers keep open (tables, commands, prompts).

| Part | What it does | Rule |
|---|---|---|
| Title | `How To Make [named style] With Claude + [tool] (Free Kit Inside)` | Named style the reader has seen. A tool pairing. The free thing in brackets. No price unless it is a true per unit number |
| Cover | 5:2 | See step 6 |
| Line 1 | One result and its number | "This reel got 340K views on an account that usually gets under 2K" |
| Video | The proof | Straight after line 1 |
| Context | What it was, the totals, the cost | One paragraph. Then one line saying it works for any product |
| The why | A question and its answer | Concrete. The reader hasn't seen the story yet, so no "the runner" or other inside words |
| Promise | What's below and the free kit at the end | Then "(it's long so bookmark it now)" |
| What you need | Tools in arrows | Short. Say what's optional |
| Chapter list | 7 to 9 chapters | Plain text |
| I. The one thing | The mechanic | One line, one analogy, the example, the parts in arrows |
| II. Your product | How to apply it elsewhere | 3 or 4 short examples; mark untested ones |
| III. The numbers | Proof | Study scale (e.g. "34 reels past 10K", only counts that are the author's own), same-account comparisons, one honest limit, credit where due |
| IV. How I make it | The pipeline | One line per step. **At least one copy-paste block** (a real prompt that made a real result) |
| V. The rulebook | The rules the kit makes Claude follow | 8 to 12 arrows |
| VI. What failed | 3 or 4 failures | Each with what changed. One before and after image |
| VII. What this won't do | Limits | 2 or 3 lines. This makes the rest believable |
| VIII. What it costs | Real costs | Prices paid and cost per finished unit. Few others in the niche do this |
| IX. The free kit | The drop | Link, "paste this Article's link there to unlock it", no email, follow ask, "quote this with what you make", "a like or RT helps", DM line for brands, ~T |

**Value per line.** Every paragraph hands over something usable (a step, a rule, a prompt, a number, a link) or proof. "Why" gets one or two lines, then back to "how". Cut lines that only tell Taimur's story.

## 5. Voice and checks
1. Write it, then run the `taimur-voice:taimur-voice` skill on the whole text. Flowing sentences joined with and/so/but, not fragment strings. One question hook, one analogy, "ngl", "..." and "bec" used lightly. Thesis first.
2. Lint the prose (not prompt blocks): no commas except in numbers, no dashes or hyphens, no colons, no "actually", no "isn't X it's Y", none of: land, built, worth, heavy, the kind of, and the rest of the voice profile's list.
3. Read every line as a stranger who hasn't seen the video yet. Cut or explain anything that needs context they don't have ("Dad", "pregnancy", "the runner").
4. Check every number and quote against the claims sheet with a script. When editing chapter text by script, anchor to the **last** match of a heading, because the chapter list repeats every heading.

## 6. Media
Put everything in `G:\My Drive\AI Forge\X Article\<slug>\`, numbered to match `[ADD ...]` lines in the text.
- **Cover, 3000x1200 (5:2).** The style Taimur chose: light warm background, a two-line title (black then accent colour), an italic proof line, a pill ("free kit"), 4 staggered character close-up cards from his own reels with no burned-in captions. No profile photo, no handle. Build it as HTML and screenshot it with headless Edge. Check it shrunk to feed size.
- **Video** right after line 1. Upload the original. X re-encodes it anyway.
- **2 or 3 images**: a character sheet, a before and after of a fix.
- Pull frames with ffmpeg from the reels in `Portfolio/`. Pick emotional close-ups.

## 7. Launch
- **Post A, same day:** the result video, one line on the trick, "free Claude kit" and the Article. Short posts with a video and a free link are the biggest wins in the niche (1M+ views).
- **Post B:** one real reply under a big related Article. Never the same reply in many places.
- **Kit page:** story-reels-kit.pages.dev counts unlocks per post. For a new kit, map the new Article's post ID to the new zip in the page. Read counts with the D1 query in `kit/README.md` of the Git project.
- Taimur pastes the Article himself. Guide him step by step if he asks, with every block ready to copy.

## Never
Post, publish or type into X for him. Invent or estimate numbers. Name clients in written copy. Present untested ideas as results. Use "$7 a reel"-style averages.
