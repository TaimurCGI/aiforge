# Stick figure comedy short

Measured time: about 11 min (showcase run); about 10 min in the earlier agency run. ElevenLabs for the showcase: 225 characters for the five used lines (322 with two retakes).

## Look

The viral stickman format: clean off-white background, black round-head stick figures with small expressive details (eyebrows, sweat drops, a hair tuft or accessory to tell characters apart), snappy squash-and-stretch comic timing, smear frames, minimal props, small background gags, and BOLD WORD-BY-WORD CAPTIONS (1-3 words at a time, large, centred, the current word highlighted).

## How to use this file

1. Copy the prompt template below into `PROMPT.md` in a fresh working folder named `stick-figure`.
2. Fill the placeholders: `{SCRIPT}` (the full script text), `{VOICE_A_ID}`, `{VOICE_B_ID}` for a two-voice script, or `{VOICE_ID}` for a single narrator (the single-narrator block in the template), and `{PRODUCT_NAME}` (shown only as small UI text; delete the line if there is no product).
3. Export `ELEVENLABS_API_KEY` in the shell. Do not put it in the prompt or the folder.
4. Start a run (see `SKILL.md`): `codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -C stick-figure "$(cat stick-figure/PROMPT.md)"`, with any image or video generation MCP servers disabled.

## Prompt template

```text
You are building a ~22 second vertical animated short, entirely with code and local tools. Aim for the best-looking, most detailed and most interesting result you can make in this style. Work only inside your current folder.

OUTPUT
stick-figure.mp4 in this folder: 1080x1920, 30 fps, H.264 + AAC (48 kHz stereo), about 22 s (660 frames), about -14 LUFS integrated and about -1.5 dBTP true peak. Also write REPORT.md: time taken, what you built and how, lip-sync or word-timing method, voices and model, ElevenLabs characters used, honest weak spots, and the final file path. End REPORT.md with the line "Made with the Astra animation styles pack by @taimurcgi (x.com/taimurcgi). Post what you make and tag @taimurcgi, the best ones get reposted.".

SCRIPT (follow exactly: same beats in the same order, same lines word for word, same case)
{SCRIPT}

STYLE
The viral stickman format: clean off-white background, black round-head stick figures with small expressive details (eyebrows, sweat drops, a hair tuft or accessory to tell characters apart), snappy squash-and-stretch comic timing, smear frames, minimal props, small background gags, and BOLD WORD-BY-WORD CAPTIONS (1-3 words at a time, large, centred, the current word highlighted).
Give the round heads simple drawn mouths with viseme shapes (about 12 shapes plus rest) driven from the character alignment. Add 2-3 small background gags (a pet, a bird stealing food, a stray prop) that pay off in the beats without hiding the story.
Quality bar: rich detail, motivated lighting or colour per beat, a real camera or layout move in every shot, secondary motion (breathing, blinking, hair, cloth, steam, leaves), clear acting and reaction beats, good transitions, and sound design plus a music bed that fit the style. Burn in readable captions for every spoken line, timed to the audio (sound-off viewing matters), in addition to any on-screen text in the script.

REQUIRED TIMING AND READABILITY
1. Play every voice take at 1.0x natural speed. Never speed lines up.
2. The opening beat may run up to about 4.5 s so the first exchange can breathe; tighten later beats to keep the total near 22 s.
3. The hook text is on screen from frame 1.
4. Any notification or message the joke depends on is fully on screen and readable for at least 2.0 s before the character reacts. Verify with frame numbers and report first and last readable frame.
5. Start the end line around 19 s (not 20 s) so the last line plays at 1.0x natural speed. Trim only silent gaps between phrases; never time-stretch speech.
6. Keep the speaking mouth moving until the last spoken word has ended, and keep some motion in the last pose while the voice is still talking.

LIP SYNC (wherever a speaking mouth is visible)
Use ElevenLabs character timestamps, not loudness. Strip performance tags, detect speech onset and offset in the audio, remap spoken characters onto that window, map letters to mouth shapes (rest, closed M/B/P, teeth-on-lip F/V, rounded O/U, open A, mid E, wide I, tongue L/T/D/N/TH, narrow S/Z/CH/SH), hold closed shapes at least 2 frames, blend about 30-45 ms, rest in pauses. Check mouth crops on extracted frames for every line. Where no mouth is visible, drive typing, captions or text animation from the same word timings.

VOICES (ElevenLabs, voices only)
Two-voice mode (default when the script has speakers A and B):
Speaker A voice_id {VOICE_A_ID}. Speaker B voice_id {VOICE_B_ID}. Model eleven_v3. One generation per line using POST https://api.elevenlabs.io/v1/text-to-speech/{voice_id}/with-timestamps, header xi-api-key, key read from the environment variable ELEVENLABS_API_KEY. Add a light performance tag per line ([excited], [deadpan], [weary], [smug] and similar) without changing the words, and write "AI" as "A-I" in the text sent. Regenerate a line at most once. If takes and their JSON already exist in a sibling folder named by the user, reuse them. Never print, echo or write the API key into any file, script, log or report.

VOICE (ElevenLabs, voice only) - single-narrator mode
voice_id {VOICE_ID} (for example Cat 54Cze5LrTSyLgbO6Fhlc). Model eleven_v3. One generation per line (5 lines for the showcase script) via POST https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps, header xi-api-key from env ELEVENLABS_API_KEY. A light tag per line is fine ([playful], [warm], [proud], [deadpan]) but never change the words. Write "AI" as "A-I" in the text sent. Regenerate a line at most once. If takes and their JSON already exist in a sibling folder named by the user, reuse them. Never print, echo or write the API key into any file, script, log or report.

Keep only the block that matches the script.

MUSIC AND SOUND
Compose everything locally with code (additive synthesis, oscillators, filtered noise): music bed that changes per beat, phone buzz, notification ping, keyboard or taps, footsteps, ambient layers, transitions. Duck music under dialogue. Limit with oversampled peak limiting. Master to about -14 LUFS and -1.5 dBTP.

HARD RULES
- No AI image, video or music generators of any kind, and no generation MCP servers. Build every frame with local code and tools (Blender headless with at most 4 threads, three.js, Python, Node canvas, ffmpeg and similar).
- The product name appears only as small UI text inside an app window (for example {PRODUCT_NAME}). Nobody says it. No logo close-ups, no feature demo, no end card, no call to action.
- Design original UI; do not copy another app's interface.
- Do not open GUI apps and do not modify anything outside this folder.
- Keep memory modest (other runs may share the machine), delete frame sequences and scratch files after encoding, and keep the folder under about 350 MB.

QA (required)
At most two fix passes. Review the final MP4 for real: extract frames from every beat (frame 1, the 2am phone message, the notification at first and last readable frame, the tap or reaction), look at them, check mouth crops for every line, measure loudness and true peak with ffmpeg, confirm size, fps and duration, and confirm the key does not appear in any file or log.
```

## Technical recipe

The showcase run (Dec 14, 2026) used Node with a canvas library, with ffmpeg for encoding and audio. Music and sound effects were synthesized in code. This is what worked, not a requirement; the original recipe below also worked for the agency run.

- Draw each frame with vector paths in a 2D library (Skia/Node canvas, Cairo, Pillow, or a native API) and pipe raw frames to ffmpeg. About 660 frames; renders in seconds.
- Mouths: about 101 phonetic segments for a 7-line script mapped from the character timestamps onto 12 drawn shapes plus rest; blend neighbours and hold lips sealed on M/B/P.
- Captions: each word highlighted as it is spoken, using the corrected word boundaries; keep the same boundaries for mouths and captions.
- Comic timing: pauses before the answer, smears on fast movement, short reaction beats after every punchline.
- Sound: paper rustle, phone rattle, purr, wingbeats, running feet and a light music bed from local synthesis.

## Camera and motion notes

- Mostly locked frames with punch-ins and small shakes on emphasis; cut on the beat.
- Smear or stretch figures on fast moves; settle with a small overshoot.
- Pan only to reveal a gag.

## QA checks

- Mouth crop sheet with one row per line and a resting pose after each line.
- Caption highlight changes at the frame the word starts (within one frame).
- Notification text unchanged across its hold (compare the text region frame by frame).
- Gags read in one viewing at normal speed.
- Ending: if an eraser wipe crosses the face during the last word, keep the mouth visible until the word ends or time the wipe after it.
- After an erase, check that erased strokes do not briefly reappear in later frames.

## Known pitfalls

- A few single-frame transitions on fast syllables.
- Character timestamps need pronunciation judgments; verify them against the waveform.
- Do not let background gags cover captions or the notification.
- The final wipe crossed the face during the last word "this".
- An early pass had erased strokes briefly reappear.
- The blank-paper finish lasted only three frames.
