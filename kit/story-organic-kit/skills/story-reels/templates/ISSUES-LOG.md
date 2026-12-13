# Issues log

Every problem flagged on a video, by you or the client, so it never ships twice. One entry per problem, newest at the bottom. The skills read this file before writing, prompting, editing and checking.

Fields:
- **Seen:** date, video, timestamp
- **Problem:** what the viewer sees or hears
- **Check:** auto (which lint rule or QA check catches it) or eye/ear (what to look or listen for)
- **Fix:** how it was fixed in that video
- **Prevent:** what changed in the script, prompt block or build so it doesn't happen at all
- **Scope:** all clients, or one client

If a new note conflicts with an entry, ask which one wins and update the entry. Don't add a second one.

---

### Example: second phone in a call shot
- **Seen:** <date>, <video>, 0:14
- **Problem:** the caller holds two phones.
- **Check:** auto: the lint fails the words "second phone" / "two phones" and warns on phone shots without "ONE phone". Eye: count hands and phones on the contact sheet.
- **Fix:** regenerated the first frame, retook the clip.
- **Prevent:** prompts say "exactly ONE phone in her right hand". Never write "second phone" even to rule it out.
- **Scope:** all clients

### Example: frozen background
- **Seen:** <date>, <video>, 0:05-0:12
- **Problem:** everyone behind the characters stands still.
- **Check:** auto: the lint fails shots with people and no BACKGROUND clause ending "Nobody freezes." Eye: watch the background in every shot.
- **Fix:** retake with named background actions.
- **Prevent:** a BACKGROUND clause with specific people doing specific things.
- **Scope:** all clients

### Example: laughing at their own line
- **Seen:** <date>, <video>, 0:21
- **Problem:** the speaker laughs at their own news; only the listeners should laugh.
- **Check:** eye: reactions come from the listeners, after the line.
- **Fix:** retake with "the man who gives the news stays straight-faced; the others laugh after his line".
- **Prevent:** say in the timed shot who reacts and who doesn't.
- **Scope:** all clients

### <next problem>
- **Seen:**
- **Problem:**
- **Check:**
- **Fix:**
- **Prevent:**
- **Scope:**
