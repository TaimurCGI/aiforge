# Example script: brand-free style showcase ("how this video was made")

A single-narrator script for showing what a style looks like and teaching how it is made. It has no product, brand, client or app name anywhere. Used for the eight showcase videos on Dec 14, 2026. About 22 s, 9:16 vertical, 1080x1920. Captions are lowercase exactly as written.

## Script

The hook text on screen from frame 1 is "how this video was made". Each step carries a small label: "step 1", "step 2", "step 3".

| Beat | Time | On-screen label | Narration (VO) |
|---|---|---|---|
| Hook | 0-3 s | how this video was made | want your videos to look like this? here's how i'm made. |
| Step 1: what the style is built from | 3-9 s | step 1 | (style-specific, table below) |
| Step 2: the motion trick | 9-15 s | step 2 | (style-specific, table below) |
| Step 3: the finishing touch | 15-20 s | step 3 | (style-specific, table below) |
| Ending | 20-22 s | none | no camera. no actors. just this. |

Each step's visuals must actually demonstrate what its line says: show the construction, the motion trick and the finishing touch happening on screen (layers, frames, light, before and after), not just illustrate the words.

## Step lines and endings per style

| Style | Step 1 | Step 2 | Step 3 | Ending |
|---|---|---|---|---|
| 3d-hybrid | i'm a 3D model built in blender. | the camera isn't real so it can fly anywhere. | soft light and shadows make me feel solid. | the camera pulls back and Sam turns into a wireframe (the mesh edges glow while the shading drops away) |
| papercraft | every part of me is a flat paper cutout. | i move in tiny steps one frame at a time. | paper grain and real shadows sell it. | Sam folds flat into a single paper card |
| stick-figure | i'm about five lines. | no face needed. the pose does the acting. | bold timing makes it funny. | an eraser wipes Sam away back to blank paper |
| screen-life | this whole story lives on a screen. | the typing and taps are the acting. | a notification lands right on the beat. | the phone locks and the screen goes black |
| comic | ink lines and halftone dots. | i move on twos so it feels hand drawn. | panels and sound words do the punching. | a big POW freezes Sam into one still comic panel |
| watercolor | i'm painted with soft washes. | slow drifting moves let the paint breathe. | the colors carry the mood. | Sam melts and runs down into wet paint |
| silhouette | i'm just a shape against light. | every pose has to read in one outline. | the backlight color tells the time. | the backlight switches off and everything goes dark |
| kinetic | the words are the picture. | each word hits right on the voice. | size and weight show what matters. | the last word drops off the bottom and the screen empties |

For 3d-hybrid, send "i'm a three-D model built in blender." to the voice so it is read as "3D"; the caption still shows "3D".

## Voice setup used (single-narrator mode)

- One narrator, the on-screen character "Sam" in styles with a character. Screen-life and kinetic have no character: no faces or people at all.
- Sam: ElevenLabs voice "Cat", voice id `54Cze5LrTSyLgbO6Fhlc`, model `eleven_v3`, one generation per line (5 lines) with the `with-timestamps` endpoint.
- A light tag per line is fine ([playful], [warm], [proud], [deadpan]) but the words never change. Regenerate a line at most once.
- Sam is one appealing, gender-neutral-to-feminine character (the voice is female), consistent across all beats, with no real person likeness.

## Text and timing rules used

- Every voice take at 1.0x natural speed. The hook may run to about 3.6 s if needed; tighten later beats so the total stays 22.0 s and the ending line finishes before 22.0 s.
- Captions burned in for every spoken line, word-highlighted in time with the audio.
- Every on-screen text element (title, step labels, captions, demo labels) readable for at least 2.0 s, inside x 80-1000 and y 160-1650.
- Characters with mouths use visemes from the character timestamps. Screen-life and kinetic drive word animation, typing and taps from the word timings.

## Timing from the finished showcase videos

| Style | Ending line starts | Ending speech ends |
|---|---|---|
| 3d-hybrid | 19.10 s | 21.80 s |
| papercraft | about 19.0 s | about 21.88 s |
| stick-figure | about 19.16 s | 21.905 s |
| screen-life | 19.04 s | 21.91 s |
| comic | 18.20 s | 21.88 s |
| watercolor | about 18.83 s | about 21.84 s |
| silhouette | 18.87 s | about 21.71 s |
| kinetic | 18.97 s | about 21.83 s |

The ending takes ran 3.6-4.5 s at natural speed, with long pauses between the three phrases. Every run started the end line around 19 s (comic at 18.2 s, over its final panel build) and trimmed only the silent gaps, with no time-stretching.

## Checks specific to this script

- "how this video was made" is readable on frame 1.
- Each step label is on screen with its step for at least 2.0 s.
- No brand, product, client or app name in the picture or the narration.
- Every step is narrated (kinetic step 2 replayed its hits without narration; do not repeat that).
- The mouth keeps moving until the last word ends, and the last pose keeps some motion while the end line plays.
