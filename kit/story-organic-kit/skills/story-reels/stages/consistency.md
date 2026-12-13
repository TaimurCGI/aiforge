# Consistency

The viewer has to believe it is the same people in the same place from the first shot to the last. Most rejected frames and takes in our work failed on this, not on the story.

## Rules
- **One environment per video, one empty set plate per location.** Every frame in a location uses its plate. Camera angles change; objects stay where they are. If a scene comes back (day and night at the same table), it keeps the same table, the same camera angle and the same background; only things the story changes (the dishes, the light) change.
- **One turnaround sheet per character, passed into every frame they are in.** Write the outfit the same way every time (in caps in prompts). Don't let age, hair colour or build drift: state them in the frame prompt too.
- **One image model and one video model for the whole video.** Name the model in every call.
- **Never feed a wrong frame back in.** Regenerate from the sheet and the plate.
- **Same voice description for each character in every clip,** word for word.
- **Lock first frames before regenerating clips.** Fix the frame first, then retake the clip.

## Check
1. Make a contact sheet per scene: every frame of that scene side by side. Look for face, hair, outfit, prop and set changes.
2. Make a face sheet per character: one crop from every shot they are in.
3. After video: one still from the start, middle and end of each clip on one sheet. Faces and outfits must not change inside a clip.
4. Listen to each character's lines back to back. Same voice, same accent, same age.
5. Put new faces next to faces from older videos. A face that looks like an older video's character gets changed unless the story wants it.

## Across language versions and second versions
- Each market keeps its own approved cast board. Don't mix cast between markets.
- A second version of the same story keeps the same faces as the approved cast unless the person asks for a new cast. Put the two versions' faces side by side in two rows and check them before any video is made.

## Fixes, smallest first
1. Wrong prop or detail in one frame: regenerate that frame from the sheet and plate with the detail named.
2. Face drift in one clip: retake the clip from its locked frame.
3. Drift across many frames: the sheet or plate is the problem. Fix it, then rebuild the frames.

## When a note comes in
Use `stages/notes.md`. A consistency problem that repeats goes on the checks above.
