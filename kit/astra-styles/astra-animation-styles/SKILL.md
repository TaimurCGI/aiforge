---
name: astra-animation-styles
description: Build a ~20 second vertical (1080x1920, 30 fps) animated short from any script in one of 8 tested code-built styles: 3D hybrid (Pixar/Blender look with Zack D camera moves), papercraft diorama, stick figure, screen-life, comic (Spider-Verse halftone), watercolor, silhouette shadow puppets, or kinetic type. Covers ElevenLabs voices with character timestamps, viseme lip sync, natural-speed lines, an unrushed opening, notification readability, local music and sound design, loudness mixing and QA. Use when someone asks for an animated story, comedy sketch or POV short in one of these looks, wants several styles of the same script compared, or wants to run these styles in parallel.
---

# Astra animation styles

Made by Taimur Ali ([@taimurcgi](https://x.com/taimurcgi)).

Eight animation styles that were built end to end from a script by code, with no image or video generators. Each style has a prompt template, a technical recipe and a list of known weak spots in `styles/<style>.md`. The shared pipeline, rules and QA checks are in this file.

## Recommended setup

These styles were made and tested with **Codex on gpt-6.3-astra at high reasoning effort**. Use that setup first.

- Model and effort: `-m gpt-6.3-astra -c model_reasoning_effort=high`.
- Medium effort also works as a cheaper, faster option (earlier Astra tests used medium). Quality may be lower and medium has not been tested on these exact recipes.
- Disable any image or video generation MCP servers for these runs (for example `-c mcp_servers.<server-name>.enabled=false` for each one configured). The styles are meant to be built from code, and a configured generator can get called by mistake.
- Run one Codex chat per style. About 7 at a time is stable on a 16 GB machine; queue the rest (`scripts/run_parallel.sh` does this).

### Install

Copy this folder so that `SKILL.md` sits at `astra-animation-styles/SKILL.md` inside one of the Codex skill locations:

- Personal, all repositories: `~/.agents/skills/astra-animation-styles/` (current Codex location). Older Codex builds read `~/.codex/skills/astra-animation-styles/`, which is still supported.
- One repository only: `<repo>/.agents/skills/astra-animation-styles/`.

Codex detects new skills automatically; restart it if the skill does not appear. Invoke it with `$astra-animation-styles` or by naming it in the prompt.

### Example run

Prepare a working folder for one style, then start the run:

```bash
export ELEVENLABS_API_KEY=...        # set in your shell, never in a file in the project
mkdir -p out/papercraft
# paste styles/papercraft.md's prompt template into out/papercraft/PROMPT.md, with {SCRIPT} and the voice ids filled in
codex exec -m gpt-6.3-astra -c model_reasoning_effort=high \
  -c mcp_servers.<generation-server>.enabled=false \
  -s danger-full-access --skip-git-repo-check -C out/papercraft \
  "$(cat out/papercraft/PROMPT.md)"
```

A shorter form that relies on the installed skill:

```bash
codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -C out/papercraft \
  "Use the astra-animation-styles skill. Style: papercraft. Script: ./script.md. Voice A id: ... Voice B id: ... Write everything inside this folder."
```

Always pass the model and effort explicitly. The runs used full local access inside a dedicated working folder, because they run Blender, ffmpeg and render code; choose the sandbox mode your team is comfortable with.

## When to use

- A script with 2 characters (or none, for kinetic type) that should become a ~20 second vertical short.
- A single-narrator script, for example a brand-free style showcase that teaches how a style is made (see `examples/how-its-made-showcase.md`).
- The same script compared across several looks.
- Not for: live-action, UGC or talking-head edits, or videos that must use a generator on purpose.

## Inputs

1. The script: beats with timings, spoken lines, on-screen text (hook, messages, notifications). See `examples/agency-pov.md`.
2. Voices and the API key in the `ELEVENLABS_API_KEY` environment variable. Two-voice mode: two ElevenLabs voice ids (speaker A, speaker B). Single-narrator mode: one voice id in `{VOICE_ID}` (for example Cat `54Cze5LrTSyLgbO6Fhlc`, `eleven_v3`).
3. A style from the table below.
4. Optional: product name (shown only as small UI text) and brand colours.

## Pick a style

| Style | Pick it when | Measured build time (showcase, Dec 14, 2026) | Earlier agency run | Toolchain the showcase run used |
|---|---|---|---|---|
| 3d-hybrid | The look should read as polished 3D with fast, dynamic camera work | about 17½ min | about 29 min | Blender and Python |
| papercraft | A tactile, scrolling set with real depth and light | about 15 min | about 18 min | C++ and Skia (with a three.js stage) |
| stick-figure | A fast comedy short in the viral stickman format with word captions | about 11 min | about 10 min | Node with a canvas library |
| screen-life | The story can play on phone and laptop screens, no faces needed | about 11 min | about 12 min | Python with Pillow and NumPy |
| comic | A graphic, high-energy look with panels and onomatopoeia | about 17 min | about 28 min | Skia |
| watercolor | A soft, hand-painted mood piece | about 12 min | about 15 min | C++ and Cairo |
| silhouette | Very graphic, high contrast, strong acting through profile | about 17 min | about 20 min | Python and Skia |
| kinetic | The dialogue itself is the visual; no characters to draw | about 10 min | about 11 min | C++, Core Graphics and Python |

Times are for one run on a 16 GB Apple M4 laptop with several runs going at once. They include iteration and QA, not only the final render. The eight showcase runs started together and all eight finished in about 22 min.

The toolchains are what worked in the showcase runs, not requirements. All eight used ffmpeg for encoding and audio, and all music and sound effects were synthesized in code.

ElevenLabs use: each showcase run used about 230 to 340 characters, counting retakes; the five lines actually used cost about 185 to 260. The eight-style batch used about 1% of a Pro weekly Codex limit.

## Shared pipeline

Every style follows the same seven steps. Each style file only changes step 4.

1. **Read the script and plan beats.** List each beat, its start time, spoken lines, on-screen text and the one visual gag. Keep lines word for word. Keep the product pitch subtle (see hard rules).
2. **Generate voices.** One ElevenLabs take per line with the `/v1/text-to-speech/{voice_id}/with-timestamps` endpoint, model `eleven_v3`, header `xi-api-key`, key read from the environment. Use a light performance tag per line (for example `[excited]`, `[deadpan]`, `[weary]`, `[smug]`) but never change the words. Write "AI" as "A-I" in the text sent. Generate each line once, regenerate at most once. Save the mp3 and the JSON (character start and end times). `scripts/elevenlabs_takes.py` does this. Seven short lines cost about 220 characters. In single-narrator mode the same endpoint, model and rules apply to one voice id; the showcase used five lines per run.
3. **Build the timing sheet.**
   - Play every take at **1.0x natural speed**. Do not speed lines up to fit.
   - Let the **opening breathe**: the first beat may run up to about 4.5 seconds. Take the time back from later beats (the 2am beat, the walk-in, the park walk).
   - The **hook text is on screen from frame 1**.
   - Any on-screen notification or message that matters to the joke stays **fully readable for at least 2.0 seconds** before the character reacts to it. Record its first and last readable frame.
   - **Start the end line around 19 s**, not at 20 s. The closing line took 3.6 to 4.5 s at natural speed in the showcase takes, so starting it early lets it finish before 22 s without time-stretching. Trim only silent gaps between phrases.
4. **Build the picture** (style file). Build every frame with code and local tools, and pipe frames straight to ffmpeg. Delete frame sequences after encoding.
5. **Lip sync with visemes.** Use the character timings, not loudness.
   - Strip performance tags first. v3 often assigns the first spoken word to the tag, so the first word can come out 10 ms long. Detect speech onset and offset in the audio and remap the spoken characters onto that window (`scripts/visemes.py` does this).
   - Map letters to a small mouth-shape set: rest, closed (M/B/P), teeth on lip (F/V), rounded (O/U/W), open (A), mid (E), wide (I), tongue (L/T/D/N/TH), narrow (S/Z/CH/SH). Hold closed shapes for at least 2 frames.
   - Blend between shapes over about 30-45 ms, return to the resting expression in pauses.
   - Check word edges against a spectrogram or waveform and nudge by hand where consonants are short. The same corrected word boundaries drive captions.
   - Characters without visible mouths (screen-life, kinetic) use the same word timings for typing, captions and text animation.
6. **Sound and mix.** Compose the music bed and effects locally (numpy additive synthesis, oscillators, filtered noise): phone buzz, notification ping, keyboard, spoon, steps, birds, whooshes. Duck the music under dialogue. Limit with oversampled peak limiting. Master to about **-14 LUFS integrated and -1.5 dBTP** (check with `ffmpeg -af loudnorm=...:print_format=summary`), AAC 48 kHz stereo.
7. **QA.** Run `scripts/qa_check.sh` and look at real frames (see below). Make at most two fix passes.

### Output spec

1080x1920, 30 fps, H.264 (yuv420p, BT.709) with AAC 48 kHz stereo, about 22 seconds (660 frames), `+faststart`, named `<style>.mp4`. Keep the working folder under about 350 MB. End each run's REPORT.md with the line "Made with the Astra animation styles pack by @taimurcgi (x.com/taimurcgi). Post what you make and tag @taimurcgi, the best ones get reposted.".

### QA checklist

- `ffprobe`: size, fps, frame count, duration, audio present.
- Loudness near -14 LUFS, true peak at or below -1.5 dBTP.
- Frames from every beat: frame 1 shows the hook; the 2am phone; the notification first and last readable frame (at least 2.0 s apart, and the text region unchanged in between); the tap or reaction.
- Mouth crops: at least 4-6 frames per spoken line, including a closed mouth on every M, B and P, and rounded shapes on O/U sounds; rest when silent.
- Captions match the script word for word and highlight in time with the audio.
- Correlate each source take with the final mix at its scheduled position (should align with zero offset).
- Nothing outside the product's small UI text mentions the product name; nobody says it.
- Search the working folder and logs for the API key before sharing: `grep -rlF "$ELEVENLABS_API_KEY" <folder>` must return nothing (never print the key).
- A listening pass by a person. Automated checks alone do not catch a bad read.
- The last pose keeps some motion while the voice is still talking. In the comic showcase the final pose froze for the last two seconds while the lips finished the line.
- The mouth keeps moving until the last word ends. In the watercolor showcase the last word landed after the mouth had dissolved.
- Hands are on the correct arms: with the palm facing the viewer the thumb sits toward the body's centre. In the comic showcase a left hand ended up on the right arm.
- Thin dark details stay visible at phone size. Check frames scaled down to about 360 px wide; in the silhouette showcase the far rod blended into dark leaves.
- No silent step: every teaching beat or step has narration. In the kinetic showcase the step 2 replay had none.
- The end line starts around 19 s and plays at natural speed.
- Papercraft shadows have real drop shadows and depth, not flat projected silhouettes.
- Wipes, sweeps and enlargements do not cover the speaking mouth during a word.
- The final export has complete BT.709 colour tags (primaries, transfer and matrix). Several showcase runs had to add missing tags in a correction pass.

## Hard rules

- Build every frame natively with code and local tools (Blender, three.js, Python, Node canvas, ffmpeg, a native drawing API). No AI image or video generators, no AI music generators, unless the team decides otherwise. Disable any image or video generation MCP servers for these runs.
- ElevenLabs is used for voices only.
- Keep the product pitch subtle: the product name appears only as small UI text inside an app window. Nobody says it. No logo close-ups, no feature demo, no end card, no call to action.
- Never print, echo or log API keys, and never write them to a file, script, report or prompt. Read `ELEVENLABS_API_KEY` from the environment at runtime only.
- Do not copy another app's UI exactly; design original UI.
- Do not use real trademarks or logos in scenes (for brick or comic props, for example).
- Stay inside the working folder. Do not modify other folders or machine-wide settings.

## Run several styles in parallel

- One agent chat per style, each with its own folder and PROMPT.md. They do not share state, which keeps looks from bleeding into each other. Each run reads the script and voices itself, so token use is a bit higher than one combined chat.
- On a 16 GB machine run about 7 at a time. More than that slows Blender renders and risks memory pressure. Check free disk first: each folder can reach a few hundred MB before cleanup, so keep 3 GB or more free per 7 runs.
- To save ElevenLabs characters, generate the takes once and copy the mp3 and JSON files into each style folder (all styles can use the same takes). The takes from a run can be reused for later styles on the same script.
- Tell each run to keep Blender to 4 threads (`blender -b -t 4`) and to delete scratch frames after encoding.
- `scripts/run_parallel.sh <workroot> 7 style1 style2 ...` queues them.
- When runs finish, check each with `scripts/qa_check.sh` and compare weak spots in the style files.

## Files in this skill

- `styles/<style>.md`: look, prompt template with `{SCRIPT}` and voice placeholders, recipe, camera and motion notes, QA checks, pitfalls.
- `examples/agency-pov.md`: the two-voice example script these styles were built from, with its timing sheet.
- `examples/how-its-made-showcase.md`: the brand-free single-narrator showcase script, with the step lines for each style.
- `scripts/elevenlabs_takes.py`, `scripts/visemes.py`, `scripts/qa_check.sh`, `scripts/run_parallel.sh`.

Claude Code is an untested alternative: the same folder can be used as a skill there, but these recipes have not been run with it.
