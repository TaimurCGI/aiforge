# Papercraft diorama with a sideways scrolling camera

Measured time: about 15 min (showcase run); about 18 min in the earlier agency run. ElevenLabs for the showcase: 244 characters for the five used lines (342 with two extra takes).

## Look

A papercraft diorama: the beats are laid out as one continuous strip of layered, folded-paper sets (office, bedroom, morning office, park) and the camera glides left to right through it. Pop-up paper characters, fold creases, visible paper fibres, paper lamps casting real light spill, soft cast shadows between layers.

## How to use this file

1. Copy the prompt template below into `PROMPT.md` in a fresh working folder named `papercraft`.
2. Fill the placeholders: `{SCRIPT}` (the full script text), `{VOICE_A_ID}`, `{VOICE_B_ID}` for a two-voice script, or `{VOICE_ID}` for a single narrator (the single-narrator block in the template), and `{PRODUCT_NAME}` (shown only as small UI text; delete the line if there is no product).
3. Export `ELEVENLABS_API_KEY` in the shell. Do not put it in the prompt or the folder.
4. Start a run (see `SKILL.md`): `codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -C papercraft "$(cat papercraft/PROMPT.md)"`, with any image or video generation MCP servers disabled.

## Prompt template

```text
You are building a ~22 second vertical animated short, entirely with code and local tools. Aim for the best-looking, most detailed and most interesting result you can make in this style. Work only inside your current folder.

OUTPUT
papercraft.mp4 in this folder: 1080x1920, 30 fps, H.264 + AAC (48 kHz stereo), about 22 s (660 frames), about -14 LUFS integrated and about -1.5 dBTP true peak. Also write REPORT.md: time taken, what you built and how, lip-sync or word-timing method, voices and model, ElevenLabs characters used, honest weak spots, and the final file path. End REPORT.md with the line "Made with the Astra animation styles pack by @taimurcgi (x.com/taimurcgi). Post what you make and tag @taimurcgi, the best ones get reposted.".

SCRIPT (follow exactly: same beats in the same order, same lines word for word, same case)
{SCRIPT}

STYLE
A papercraft diorama: the beats are laid out as one continuous strip of layered, folded-paper sets (office, bedroom, morning office, park) and the camera glides left to right through it. Pop-up paper characters, fold creases, visible paper fibres, paper lamps casting real light spill, soft cast shadows between layers.
MOTION must be smooth and natural, not hinged or stiff: bendable multi-segment paper limbs, overlapping action, eased arcs, weight shifts, a natural walk cycle for any entrance, head bobs and breathing at a smooth 30 fps.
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

The showcase run (Dec 14, 2026) used C++ and Skia, with a headless three.js stage, with ffmpeg for encoding and audio. Music and sound effects were synthesized in code. This is what worked, not a requirement; the original recipe below also worked for the agency run.

- Scene and camera: headless three.js (Node) holds the layered diorama, the character transforms and the camera path; a frame-stage script outputs per-frame draw lists.
- Rasterise with a 2D renderer that draws cut edges, cast shadows, paper-fibre grain and light spill (a native drawing API, Skia/Node canvas, Cairo or Blender all work). Pipe raw frames to ffmpeg: `stage | rasteriser | ffmpeg -f rawvideo -pix_fmt bgra -s 1080x1920 -r 30 -i - ...`.
- Rig: each sleeve or limb bends along two joined curves; solve knee angles from foot positions (two-bone IK); offset head, hair, shoulders and hands during each stride so the figure does not slide.
- Motion blur on fast pans: sample five times per frame and average.
- Layers: three or more depth planes with parallax; light spill from lamps and screens drawn as additive gradients.
- Encode `-crf 16 -preset fast`, BT.709 tags, `+faststart`.

## Camera and motion notes

- Continuous sideways dolly through the strip; one sweep per beat transition rather than hard cuts.
- Follow the walking character; ease in and out of every stop.
- Slight parallax between foreground, set and backdrop; small vertical drift for life.
- Push in on the phone and the notification.

## QA checks

- Compare consecutive frames of the walk: no popping joints, feet planted while the body moves.
- Mouth crops (8 per line) with closed shapes on M, B and P; captions cover every speaking frame.
- Notification full size for at least 2.0 s; button colour change shows the tap.
- Paper fibre and shadows should not shimmer between frames.
- Shadows: look for real drop shadows with depth and softness (contact shadows plus a cast shadow from the light direction), not flat projected silhouettes.
- Moving parts: paper grain should travel with the part it is on.
- Folds: check consecutive frames of any fold for parts showing through (the boots showed beneath the folding panel in the showcase).

## Known pitfalls

- Walks are still stylised and desks or tables hide the last footfalls; plan sets so feet stay visible if the walk matters.
- Some consonant poses last only one frame.
- The first version looked hinged and stiff; do not build limbs from single rigid pieces.
- Keep the laptop screen readable; turning it toward the camera costs realism but helps legibility.
- Shadows were projected from 2D cutout silhouettes, so they looked flat. Ask for real drop shadows and depth.
- The paper grain was a stationary field, so individual fibres did not track a moving sleeve.
- The stop-motion walk has pronounced holds, and the boots overlapped briefly in passing poses.
