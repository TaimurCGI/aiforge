# Video prompts, clips, take check and repairs

## Gate
No video until the storyboard is approved. For every round of fixes, first list each problem, how you will fix it, which clips need regenerating and the cost, and wait for OK.

## Read first
`SCRIPT.md`, the approved frames, `CLIENT.md`, `ISSUES-LOG.md`, and the client's `client-rules.json` (made from `templates/client-rules.json`).

## Model and settings
- One video model for the whole video. 9:16, 720p, the model's own audio on, the approved frame as the start image. Upscale to 1080p later.
- Size each clip to its lines. Clips longer than the dialogue get filled with silence or extra speech.
- Where the model allows it, one multi-shot take per location keeps light, set and clothes steady.

## Build prompts from fixed blocks
Write the parts that never change once (style line, cast rule, voices, DELIVERY, SOUND, RULES) and only fill in the story parts per clip (setting, who is in frame, timed shots, exact lines). When a note shows a problem in the wording, fix the block once, never by hand in one prompt.

Skeleton:
1. Style, length, number of shots, "hard cuts", the place "as in the first frame".
2. Cast: a short tag per person, outfit in caps, where they stand.
3. BACKGROUND: specific people doing specific things, ending "Nobody freezes."
4. VOICES: one description per character, the same in every clip ("warm, easy, a smile in it" worked; mood words like calm or lively did not).
5. Timed shots: "0.0-2.0 s: Match the first frame. ..." then each shot with its exact quoted line and the emotion.
6. DELIVERY: "real people talking, not actors reading lines"; quick and clear; each reply about a quarter second after the last; small mouth movements; lips closed when not speaking.
7. SOUND: "Only the quoted lines are spoken, word for word; the action descriptions are never said aloud. No music." plus room sound.
8. RULES: nobody looks into the lens; faces, hair and outfits as in the first frame; no morphing; no text; the client's banned items.
- **Language lock in every prompt:** "<Language> only, <country> accents; never English" (or the right pair). Without it, models drift into another language or accent.
- Lines in the prompt are the native lines for that market, word for word. Never paste English lines and ask the model to translate.

## Never put in a prompt
- The thing you don't want, even to rule it out ("second phone").
- Ellipses or pauses inside spoken lines.
- Slow-delivery words ("slowly", "lingers"), or a words-per-second number.
- Mood words for voices that made models over-act or go flat (calm, relaxed, bright, lively, eager).
- Vague crowds ("bustling"). Name the people and what they do.
- An untested phonetic respelling of the brand.
- Words the model garbles (keep the list in `CLIENT.md`).
- An item rule for a shot where the item isn't there.

## Checks before submitting (in this order)
1. **Lint:** `python3 <the story-reels skill folder>/scripts/prompt_lint.py --rules client-rules.json prompts.json` must pass. `prompts.json` is a list of `{"id": "C1", "prompt": "..."}`.
2. **Separate reviewer:** an agent that did not write the prompts reads each one twice against the script, the frames and the issues log, and checks each prompt against its actual first frame (who is in it, hands, props, what can be seen).
3. **Apply the rules before prompting, not after building.** Read the issues log before writing, not as a last check.

Run the reviewer even when the lint passes. In our work the lint passed a full set of 17 prompts and the reviewer still found fixes. The lint only catches what someone already wrote a rule for.

## Take check (every take)
- Transcribe each take with a speech-to-text model and compare it word for word with the script. Names, numbers and the product's key word must be complete and correct.
- Contact sheet per take: faces and outfits stable, nobody looking at the lens, hands and props right, background moving, direction of movement right.
- Voices: each character sounds the same across clips; the emotion matches the line; reactions come after their cause.
- Brand word: said the way `CLIENT.md` says. A person listens too.
- Retake only real failures.

## Repairs, smallest first
1. Fix it in the edit (trim, reorder, hold a clean frame).
2. Re-voice one sentence in that character's own voice or a matched voice line.
3. Regenerate a short piece from a still, closed-mouth frame and splice it in with matched colour.
4. Regenerate the first frame and retake the clip.

Never hide a join with a zoom. If a shot fails twice for the same reason, restage the beat into a simpler shot.

## When a note comes in
Use `stages/notes.md`. If the problem starts in the prompt, fix the block and add a lint rule.
