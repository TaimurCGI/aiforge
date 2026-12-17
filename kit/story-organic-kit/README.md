# Story organic kit (reels and TikTok)

Made by Taimur Ali ([@taimurcgi](https://x.com/taimurcgi)). New free kits drop on X first.

A process and one Claude skill for making short story-based animated videos (stylized 3D, 9:16, about 60-75 s) for a brand's own organic accounts on Instagram Reels and TikTok, in several languages. Each video tells one big, instantly understood life moment, with the product set up softly inside the story. New videos are mostly remakes of proven winners.

A person approves the story, the script and the storyboard before any video is generated, and watches every video before it goes out. The AI never posts or schedules.


## What's in it
- `WORKFLOW.md`: the full process from picking a story to delivered videos for every market, with the gates where you decide.
- `skills/story-reels/`: one Claude skill that runs every step. Its `SKILL.md` says which stage file to read and when to stop for your OK. The stages are in `stages/`:
  - `ideas.md`: picks the next story from performance data and story sources
  - `script.md`: the script: remakes of proven winners, story sourcing, the product inside the story, native-written language versions, review passes
  - `frames.md`: character sheets, set plates, first frames, storyboard, cast for each market
  - `consistency.md`: keeping faces, sets, voices and style the same across shots, markets and versions
  - `video.md`: video prompts with a language lock, the prompt checker (`scripts/prompt_lint.py`), reviewer, generation, take check, repairs
  - `edit-qa.md`: edit, captions, the product moment, automated and by-ear checks, delivery
  - `notes.md`: turns every note into a logged, permanent check
  - `templates/`: `CLIENT.md`, `SCRIPT.md`, `LANGUAGE-LINES.md` (native lines per market), `PERFORMANCE.md` (posts, views, like rate, signups, winners), `ISSUES-LOG.md`, `client-rules.json`. They install with the skill, and Claude copies them into your project folder when you start.
- `examples/`: one optional, clearly labelled worked example from a real campaign, with the client's details removed.
- `app-uploads/story-reels.zip`: the skill as one zip for the Claude app.

## Install

Checked against Anthropic's help pages on 9 Dec 2026. Menu names in the Claude app have been changing; if yours differ, search the app's help for "upload a skill".

**Claude Code**
The quick way: open this kit folder in Claude Code and say "install the story-reels skill". Or do it by hand:
1. Copy the `skills/story-reels` folder into `~/.claude/skills/` (all your projects on this computer) or into `.claude/skills/` inside one project folder. It must end up as `.../skills/story-reels/SKILL.md`.
2. Start `claude` in a new folder for the project. New skills are picked up without a restart; if it doesn't show, run `/reload-skills` or restart.
3. Call it with `/story-reels` or just describe the task.

**Claude app (claude.ai or the desktop app)**
1. Turn on code execution: Settings > Capabilities > "Code execution and file creation" (called "Create and edit files" in the newer layout). On Team and Enterprise plans an owner has to allow skills and skill uploads.
2. Upload `app-uploads/story-reels.zip`. It has the skill folder at the top of the zip, as the app requires.
3. Go to Customize > Skills, then + > Create skill > Upload a skill. If your sidebar shows Plugins instead, go to Plugins > Add > Upload skill.
4. Turn the skill on after uploading.
5. The app can't see files on your computer. Upload `CLIENT.md`, `ISSUES-LOG.md`, the script and the rules file to the chat or project each time, and save the updated versions it gives back.

## Using it with Higgsfield
1. Connect Higgsfield to Claude through Higgsfield's MCP (follow Higgsfield's own setup page; the steps change).
2. Tell Claude once, at the start of a project: "Use Nano Banana Pro on Higgsfield for every image and Seedance 2.5 on Higgsfield for every clip." Seedance 2.5 Flash at 720p with a 1080p upscale costs less.
3. The skill sends only the approved first frame and the prompt. Don't add other reference images to a video call.
4. Prices on Higgsfield are in credits. Check them before a batch and have Claude quote the cost before it generates anything.

## Set up a client
1. Make a folder for the project and start Claude there. The skill copies the templates in for you (they're in `skills/story-reels/templates/` if you want to copy them yourself).
2. Fill in `CLIENT.md`, especially "The product moment" (how the product naturally shows up inside a story) and "Markets".
3. Set the win rule in `PERFORMANCE.md` (for example "a winner has 3,000+ views and 100+ likes").
4. Put banned words and the language lock into `client-rules.json`.

## Use
Ask "what should we make next?" The skill reads `PERFORMANCE.md`, finds winners not yet remade in every market, and proposes stories. Pick one, then go step by step. Each stage stops at its gate.

## What you need
- An image model and a video model you can call from Claude, a speech-to-text model that handles every language you post in, a music model or library, ffmpeg, Python 3, and a review link.
- A way to read post results per account (views, likes, and signups if the client can share them).

## Limits
- No edit script is included; `stages/edit-qa.md` says what it must do.
- The same script can do very differently on different accounts and markets. One post per story per account is a small sample; read results across several before calling a shape a winner.
- A person still watches and listens to every video, in every language.
