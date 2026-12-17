# Screen-life

Measured time: about 11 min (showcase run); about 12 min in the earlier agency run. ElevenLabs for the showcase: 197 characters for the five used lines (239 with one alternate ending).

## Look

The story plays on the characters' phone and laptop screens: texts, notifications, a calendar, voice notes, a 2am lock screen, an activity log, client cards turning to done, a location share or photo. Original UI design (not a copy of any OS), cursor and finger-tap motion, scrolling, typing indicators and smooth camera moves from screen to screen, with glows, reflections and realistic device edges.

## How to use this file

1. Copy the prompt template below into `PROMPT.md` in a fresh working folder named `screen-life`.
2. Fill the placeholders: `{SCRIPT}` (the full script text), `{VOICE_A_ID}`, `{VOICE_B_ID}` for a two-voice script, or `{VOICE_ID}` for a single narrator (the single-narrator block in the template), and `{PRODUCT_NAME}` (shown only as small UI text; delete the line if there is no product).
3. Export `ELEVENLABS_API_KEY` in the shell. Do not put it in the prompt or the folder.
4. Start a run (see `SKILL.md`): `codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -C screen-life "$(cat screen-life/PROMPT.md)"`, with any image or video generation MCP servers disabled.

## Prompt template

```text
You are building a ~22 second vertical animated short, entirely with code and local tools. Aim for the best-looking, most detailed and most interesting result you can make in this style. Work only inside your current folder.

OUTPUT
screen-life.mp4 in this folder: 1080x1920, 30 fps, H.264 + AAC (48 kHz stereo), about 22 s (660 frames), about -14 LUFS integrated and about -1.5 dBTP true peak. Also write REPORT.md: time taken, what you built and how, lip-sync or word-timing method, voices and model, ElevenLabs characters used, honest weak spots, and the final file path. End REPORT.md with the line "Made with the Astra animation styles pack by @taimurcgi (x.com/taimurcgi). Post what you make and tag @taimurcgi, the best ones get reposted.".

SCRIPT (follow exactly: same beats in the same order, same lines word for word, same case)
{SCRIPT}

STYLE
The story plays on the characters' phone and laptop screens: texts, notifications, a calendar, voice notes, a 2am lock screen, an activity log, client cards turning to done, a location share or photo. Original UI design (not a copy of any OS), cursor and finger-tap motion, scrolling, typing indicators and smooth camera moves from screen to screen, with glows, reflections and realistic device edges.
Show characters only through screens (a photo or front-camera view is fine). No speaking faces means no mouths to animate: drive typing, captions, voice-note waveforms and cursor actions from the word timings.
Quality bar: rich detail, motivated lighting or colour per beat, a real camera or layout move in every shot, secondary motion (breathing, blinking, hair, cloth, steam, leaves), clear acting and reaction beats, good transitions, and sound design plus a music bed that fit the style. Burn in readable captions for every spoken line, timed to the audio (sound-off viewing matters), in addition to any on-screen text in the script.

REQUIRED TIMING AND READABILITY
1. Play every voice take at 1.0x natural speed. Never speed lines up.
2. The opening beat may run up to about 4.5 s so the first exchange can breathe; tighten later beats to keep the total near 22 s.
3. The hook text is on screen from frame 1.
4. Any notification or message the joke depends on is fully on screen and readable for at least 2.0 s before the character reacts. Verify with frame numbers and report first and last readable frame.
5. Start the end line around 19 s (not 20 s) so the last line plays at 1.0x natural speed. Trim only silent gaps between phrases; never time-stretch speech.
6. Keep some motion in the last frame while the voice is still talking, until the last spoken word has ended.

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

The showcase run (Dec 14, 2026) used Python with Pillow and NumPy, plus a small C projection renderer, with ffmpeg for encoding and audio. Music and sound effects were synthesized in code. This is what worked, not a requirement; the original recipe below also worked for the agency run.

- Draw each screen as a 2D surface (vector UI, icons, emoji, stills drawn in code), then project the device surfaces with a CPU or GPU camera: perspective, roll, focus blur, reflections, shadows and grain.
- Procedural cloth, wood and leaf-light textures for the surroundings (numpy/scipy), a drawn still life for any photo.
- Pipe raw frames to ffmpeg; one render plus encode is about a minute.
- Sound: keyboard chords, taps, notification tones, spoon clinks and crunch, birds, transitions; music ducks under the voices.
- Word timings drive caption highlights, typing indicators and voice-note bars.

## Camera and motion notes

- Move between screens with changing perspective, roll and focus; push into the message or notification.
- Pull back to a wider device view at the end of a beat, then cut or slide to the next device.
- Use the cursor path as camera motivation.

## QA checks

- Read every on-screen text at full size, including emoji and the small product label.
- Notification legible for at least 2.0 s.
- Caption words match the audio.
- Check pullback shots: client names stay readable or are clearly decorative.
- Keep the camera steady while a notification is on screen and being read.
- Notifications and messages that carry the story stay readable for at least 2.0 s.

## Known pitfalls

- No faces, so a grin, a sleepless night or a lunch scene is only implied; plan visual stand-ins (photo, status text).
- Names get small during fast pullbacks.
- A warm-white wash can appear in a morning transition; keep the contrast of the next screen.
- Word boundaries are listening-based estimates at 30 fps.
- The run came out at 22.4 s; trim to hit about 22 s if needed.
- The keyboard used abstract keycaps and the waveform was stylized.
- The camera angle shifted slightly while the notification stayed on the phone.
- Short-word boundaries are estimates rounded to the frame grid.
