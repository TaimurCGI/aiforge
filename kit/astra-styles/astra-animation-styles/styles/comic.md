# Comic (Spider-Verse-style halftone)

Measured time: about 17 min (showcase run); about 28 min in the earlier agency run. ElevenLabs for the showcase: 193 characters for the five used lines (235 with one retake).

## Look

A Spider-Verse-style comic look: bold irregular ink outlines, Ben-Day halftone dot shading, misregistered chromatic offset between colour channels, flat graphic colour with cel shadows, a printed border, panel cuts and diagonal panel wipes, speech-balloon captions and onomatopoeia (BZZT for the phone, PING for the notification, CRUNCH for cereal, TAP for the tap), animated on twos with smear and single impact frames.

## How to use this file

1. Copy the prompt template below into `PROMPT.md` in a fresh working folder named `comic`.
2. Fill the placeholders: `{SCRIPT}` (the full script text), `{VOICE_A_ID}`, `{VOICE_B_ID}` for a two-voice script, or `{VOICE_ID}` for a single narrator (the single-narrator block in the template), and `{PRODUCT_NAME}` (shown only as small UI text; delete the line if there is no product).
3. Export `ELEVENLABS_API_KEY` in the shell. Do not put it in the prompt or the folder.
4. Start a run (see `SKILL.md`): `codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -C comic "$(cat comic/PROMPT.md)"`, with any image or video generation MCP servers disabled.

## Prompt template

```text
You are building a ~22 second vertical animated short, entirely with code and local tools. Aim for the best-looking, most detailed and most interesting result you can make in this style. Work only inside your current folder.

OUTPUT
comic.mp4 in this folder: 1080x1920, 30 fps, H.264 + AAC (48 kHz stereo), about 22 s (660 frames), about -14 LUFS integrated and about -1.5 dBTP true peak. Also write REPORT.md: time taken, what you built and how, lip-sync or word-timing method, voices and model, ElevenLabs characters used, honest weak spots, and the final file path. End REPORT.md with the line "Made with the Astra animation styles pack by @taimurcgi (x.com/taimurcgi). Post what you make and tag @taimurcgi, the best ones get reposted.".

SCRIPT (follow exactly: same beats in the same order, same lines word for word, same case)
{SCRIPT}

STYLE
A Spider-Verse-style comic look: bold irregular ink outlines, Ben-Day halftone dot shading, misregistered chromatic offset between colour channels, flat graphic colour with cel shadows, a printed border, panel cuts and diagonal panel wipes, speech-balloon captions and onomatopoeia (BZZT for the phone, PING for the notification, CRUNCH for cereal, TAP for the tap), animated on twos with smear and single impact frames.
Keep a continuous camera move under the posed-on-twos character animation, and use a split panel when two things must stay visible at once (for example the notification while the character reacts).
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

The showcase run (Dec 14, 2026) used JavaScript with Skia, with ffmpeg for encoding and audio. Music and sound effects were synthesized in code. This is what worked, not a requirement; the original recipe below also worked for the agency run.

- Draw each frame as vector paths in JavaScript with Skia via `@napi-rs/canvas` (or an equivalent) and pipe RGBA frames to ffmpeg.
- Character acting on twos (new pose every 2 frames) with continuous camera, perspective layers and diagonal wipes; separate facial timing for mouths.
- Look: rotated halftone dot screens per colour, offset colour channels by a few pixels, irregular ink line width, cel shadows, printed border.
- Mouth: closed M/B/P, upper-teeth F/V, rounded O/U, open A/E, tongue L/TH, wide E/I, narrow S, interpolated about 46 ms with a small anticipatory lead; the same boundaries drive the speech balloons.
- Sound: syncopated bass, FM electric keys, drum transients, swung hats; drums drop out in the quiet bedroom beat; impact sounds on the single impact frames.

## Camera and motion notes

- Continuous push/pull under stepped character poses.
- Diagonal wipes between beats; a split panel for the notification beat.
- Impact frames on punchlines; short onomatopoeia pops.

## QA checks

- Halftone should be stable (no crawling) unless animated on purpose.
- Mouth crops with letter labels under each crop.
- Notification settled and readable for at least 2.0 s (the run held it over 3 s).
- Balloon text matches the audio word for word.
- Ending: the last pose must not freeze while the voice is still talking. Keep a small idle motion (breathing, blink, camera drift) through the held panel, and check frames from the start of the end line to the end of speech.
- Step demonstrations (sweeps, enlargements) must not cross the speaking mouth.
- Hands: check which hand is on which arm. With the palm facing the viewer, the thumb sits toward the body's centre. In the showcase the peace-sign hand on the character's right arm was a left hand (mirrored), and a viewer spotted it.

## Known pitfalls

- The walk and any prop handoff look stylised; the prop can change angle sharply on an impact frame.
- Rapid consonants blend over a frame or two on twos.
- Run came out at 22.2 s; trim to about 22 s.
- Keep ink lines and halftone readable after video compression (use a high-quality encode).
- In the showcase the final pose held while the lips finished speaking, leaving a completely motionless last two seconds.
- The step 1 sweeps briefly crossed the mouth.
- Fast consonants can share a transition at 30 fps.
- The peace-sign hand came out mirrored (a left hand on the right arm). Check handedness on every posed hand.
