# Characters, sets, first frames and storyboard

## Read first
- The approved `SCRIPT.md`, `CLIENT.md` (style, approved reference frames, banned items) and the image entries in `ISSUES-LOG.md`.
- Use `stages/consistency.md` alongside this stage. Its rules apply to every image.

## Model
One image model that holds faces and style across images. Name it in every call so a tool default doesn't swap it. Keep it the same for the whole video.

## Steps
1. **Character sheets.** One turnaround per character: front, three-quarter, side and back, full body, plain light-grey background, no text, natural proportions, fully clothed. Write the outfit in specific words (colours, items). If there is an approved frame from a past video, pass it as a style-only reference ("use image 1 for style only, not its people or room").
2. **Set plates.** One empty plate per location, no people. Every frame in that location uses it as the reference.
3. **First frames.** One first frame per video clip, built from the plate plus the cast sheets. Say which image is which. Copy faces, hair and clothes exactly from the sheets, never their grey background; use the plate for the look of the place, not its camera distance. Everyone who speaks or appears in the clip is in its first frame.
4. **The hook frame gets the most care.** It is the frame people decide on. Give it an interesting angle and a clean composition (rule of thirds), and make it look good as a still.
5. **Check every image** against the list below at full size. Regenerate what fails. Don't patch a frame with edits; regenerate it from the sheets and the plate. Never pass a wrong or rejected frame back in as a reference: the model rebuilds the mistake.
6. **Storyboard.** One image: hook on top; under each frame its clip number, timing and exact lines; the end card last. Plus a cast-and-sets sheet. Put new faces next to any older video they might resemble.
7. **Show the board and wait.** No video is generated until the person approves it.

## Checks (every frame)
- [ ] Same style as the sheets and approved past frames. If it looks too AI or too realistic, regenerate.
- [ ] Faces, hair, age and outfits match the sheets.
- [ ] Same set as the plate; objects in the same place.
- [ ] Eye-level camera for people, faces large; nobody looks into the lens. No top-down wides of a whole room.
- [ ] Room above and below for captions; the subject isn't low in the frame.
- [ ] Calm background behind speaking faces: no portraits, posters or screens with faces.
- [ ] Hands, phones and props counted and the right way round.
- [ ] Staging makes sense: people face who they talk to, movement goes the way the road or queue goes, the hero isn't standing somewhere nobody would stand, nothing the story hides is visible early.
- [ ] Nothing the story doesn't explain (extra people, random logos, fake text, litter).
- [ ] Nothing banned in `CLIENT.md`.
- [ ] Every image entry in the issues log checked.

## Language versions
- One set of frames can serve every market only if nothing on screen is language- or country-specific. Signs, race markers, units (km or miles), banners, phone screens and text on clothes are made per market.
- Cast per market: faces, names and clothes that fit the country. Make a cast board per market and approve it once.

## Prompt tips that worked
- Describe the look you want, not the thing you're avoiding. Naming the unwanted thing tends to add it.
- For a family likeness, pass the parent's sheet and say which features to share.
- If the image filter blocks a frame, describe it as a family-friendly animated film scene.
- If more people share a scene than the model takes references, make a group sheet of them first and pass that.

## When a note comes in
Use `stages/notes.md`.
