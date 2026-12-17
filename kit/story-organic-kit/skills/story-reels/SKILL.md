---
name: story-reels
description: Make short Pixar style story reels (9:16, about 60 to 75 s) for a brand's own Instagram and TikTok accounts, in one or more languages. Covers every step: picking the story from the numbers, the script, character sheets and first frames, the video prompts and take checks, the edit and QA, and turning every note into a permanent check. Use for any step of making a story reel, or when someone asks what to make next.
---

# Story reels

Made by Taimur Ali ([@taimurcgi](https://x.com/taimurcgi)).

Short story-based animated reels where the viewer learns a secret before the person it's for, and the product is how the big moment happens. Most new reels are remakes of proven winners.

## How to use this skill
The work runs in stages. Read only the file for the stage you're on, from the `stages/` folder next to this file. Each stage ends at a gate: stop and wait for the person's OK before moving on.

| Stage | Read | Gate |
|---|---|---|
| 1. Pick the story | `stages/ideas.md` | The person picks the story |
| 2. Script and lines per language | `stages/script.md` | Script OK, then lines for each language OK |
| 3. Character sheets, sets, first frames, storyboard | `stages/frames.md` and `stages/consistency.md` | Storyboard OK, before any video is paid for |
| 4. Video prompts, generation, take checks | `stages/video.md` (prompt checker: `scripts/prompt_lint.py`) | Clip list and cost OK, fix plan OK before any remake |
| 5. Edit, QA, delivery | `stages/edit-qa.md` | Finished cut OK |
| Any time a problem is flagged | `stages/notes.md` | Fix plan OK |

## Project files
The project folder holds `CLIENT.md`, `SCRIPT.md`, `LANGUAGE-LINES.md`, `PERFORMANCE.md`, `ISSUES-LOG.md` and `client-rules.json`. Blank templates for all of them are in the `templates/` folder next to this file. On a new project, copy any that are missing from `templates/` into the project folder, then fill them in with the person; don't invent their contents. Read `CLIENT.md` and `ISSUES-LOG.md` before every stage.

## Rules for every stage
- Never post, schedule or change a live video. The person does that.
- Quote the credit cost before generating anything.
- The video model gets only the approved first frame and the prompt.
- Never feed a wrong frame back in. Make it again from the approved sheets.
- Every note becomes a fix plus a permanent check (`stages/notes.md`).
