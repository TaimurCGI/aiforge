# 3D hybrid (Pixar/Blender look with Zack D camera moves)

Measured time: about 17½ min (showcase run); about 29 min in the earlier agency run, where the EEVEE render was roughly 20 min. ElevenLabs for the showcase: 257 characters for the five used lines (289 with one retake).

## Look

A stylized 3D short in the spirit of feature-animation: big-eyed appealing characters with soft subsurface skin, simple readable rigs, warm and cool key/fill lighting that changes per beat (night office, violet 2am with phone glow, bright morning, sunny park), bounce light, depth of field. The camera work follows the Zack D explainer style: fast smooth push-ins, rolling turns, whip transitions with directional blur, and close-ups on objects (phone buzzing, spoon in cereal, keyboard, cards flipping to done).

## How to use this file

1. Copy the prompt template below into `PROMPT.md` in a fresh working folder named `3d-hybrid`.
2. Fill the placeholders: `{SCRIPT}` (the full script text), `{VOICE_A_ID}`, `{VOICE_B_ID}` for a two-voice script, or `{VOICE_ID}` for a single narrator (the single-narrator block in the template), and `{PRODUCT_NAME}` (shown only as small UI text; delete the line if there is no product).
3. Export `ELEVENLABS_API_KEY` in the shell. Do not put it in the prompt or the folder.
4. Start a run (see `SKILL.md`): `codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -C 3d-hybrid "$(cat 3d-hybrid/PROMPT.md)"`, with any image or video generation MCP servers disabled.

## Prompt template

```text
You are building a ~22 second vertical animated short, entirely with code and local tools. Aim for the best-looking, most detailed and most interesting result you can make in this style. Work only inside your current folder.

OUTPUT
3d-hybrid.mp4 in this folder: 1080x1920, 30 fps, H.264 + AAC (48 kHz stereo), about 22 s (660 frames), about -14 LUFS integrated and about -1.5 dBTP true peak. Also write REPORT.md: time taken, what you built and how, lip-sync or word-timing method, voices and model, ElevenLabs characters used, honest weak spots, and the final file path. End REPORT.md with the line "Made with the Astra animation styles pack by @taimurcgi (x.com/taimurcgi). Post what you make and tag @taimurcgi, the best ones get reposted.".

SCRIPT (follow exactly: same beats in the same order, same lines word for word, same case)
{SCRIPT}

STYLE
A stylized 3D short in the spirit of feature-animation: big-eyed appealing characters with soft subsurface skin, simple readable rigs, warm and cool key/fill lighting that changes per beat (night office, violet 2am with phone glow, bright morning, sunny park), bounce light, depth of field. The camera work follows the Zack D explainer style: fast smooth push-ins, rolling turns, whip transitions with directional blur, and close-ups on objects (phone buzzing, spoon in cereal, keyboard, cards flipping to done).
CAMERA: move in every shot. Use eased push-ins and orbits, whip pans at cuts (offset the aim sideways with a short cubic falloff of about 4-5 frames either side of each cut, add a small roll, add directional shutter blur), and track the focal plane to the subject. Include snappy object close-ups for the script's key props.
CHARACTERS: build procedurally in Blender. Hands must have four posed fingers plus a thumb (typing, holding a phone, holding a spoon, tapping), not mittens. Hair must be one continuous swept surface with no visible seams or gaps. Use shape keys for mouth shapes (separate lips, teeth and tongue), blinks and brows.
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

The showcase run (Dec 14, 2026) used Blender and Python, with ffmpeg for encoding and audio. Music and sound effects were synthesized in code. This is what worked, not a requirement; the original recipe below also worked for the agency run.

- Tool: Blender 5.x headless (`blender -b -t 4 --factory-startup -P film.py`), Python scripts for everything. Build characters, sets and props procedurally from primitives, curves and subdivision; no downloaded assets.
- Render with **EEVEE** at 1080x1920 and low samples (about 12 plus denoise). Cycles took 21-40 s per frame in tests, too slow for 660 frames.
- Split the timeline into shot ranges and render a few shots per Blender process (for example 3 processes of 3-5 shots) to bound memory; write frames to a scratch folder, encode with ffmpeg, then delete the frames.
- Mouth: one shape key set (about 17 speech shapes plus rest) with lips, teeth and tongue as separate keys; blend over 30-45 ms; closed holds on M/B/P. Drive keys from the viseme cues.
- Hands: a simple articulated finger rig (3 segments per finger, 2 for the thumb) posed per action.
- Hair: model the crown and temples as one swept surface (a single curve-lofted or subdivided mesh), not separate cards, to avoid seams.
- Post: grade, captions and UI panels composited in ffmpeg or Python; phone and laptop screens drawn as textures.
- Audio: numpy synthesis for score, whooshes, card flips and effects; trim silence between lines but never change speed.

## Camera and motion notes

- Easing: use a glide such as `0.43*t + 0.57*(1-(1-t)^3)` for pushes; avoid linear moves.
- Whip at cuts: for frames within about 4.5 of a cut, shift the aim sideways by a cubic falloff (`(1-|d|/4.5)^3`, sign flips across the cut) and add roll; blur along the move direction.
- Every shot has motion: push-in, orbit, follow (spoon, walking character), pass over the keyboard.
- Close-ups for key props: phone buzz, spoon, keys, the notification, client cards flipping.
- Use shot lengths of roughly 1.5-3 s; the opening can run up to about 4.5 s.

## QA checks

- Hands: open every typing, phone and spoon frame at full size and count fingers.
- Hair: check the front, side and back views for seams.
- Camera: scrub the whips; the aim should recover cleanly and the blur should follow the move.
- Mouth crops (6 per line) with closed shapes on M, B and P.
- Notification readable for at least 2.0 s, with panel margins intact.
- Loudness and true peak; waveform alignment of each take.
- Ending: the wireframe reveal keeps moving through the last line, and the mouth is visible until the last word ends.
- Check the complete BT.709 colour tags (primaries, transfer and matrix) and square pixels on the final export; the first encode omitted two tags.

## Known pitfalls

- Slight finger intersections with the spoon and keys because grips are hand-posed.
- Fast consonants are approximate even with real visemes.
- Cycles is too slow; use EEVEE. Memory climbs on long Blender sessions, so render in batches.
- Earlier versions had mitten-like hands and visible hair seams; check them first.
- Blinks can pinch the eyelids on some faces; review blink frames.
- The orbit can take the mouth out of view for part of a line; keep the speaking mouth visible where possible.
- The wireframe is a readable rendering of the surface and leaves out some subdivision edges.
