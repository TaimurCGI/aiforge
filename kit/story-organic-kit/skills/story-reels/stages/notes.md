# Every note becomes a check

## Steps
1. **Say back the problem** as the viewer sees or hears it, with the video and timestamp. Quote the person's words exactly; apply the note only to what they named.
2. **Plan the fix and wait.** Say how you will fix it and what it costs. A fix is the previous version with only the named change; don't change anything else.
3. **Fix it** where it was found.
4. **Check the rest of the batch** (every market and version) for the same problem and fix those too.
5. **Log it** at the bottom of `ISSUES-LOG.md`: Seen, Problem, Check, Fix, Prevent, Scope. If it conflicts with an older entry, ask which wins and update that entry.
6. **Make it checkable**, in the first place that applies:
   - Starts in the script: a line in the checks of `stages/script.md`.
   - Starts in the image prompt: a line in the checks of `stages/frames.md` or `stages/consistency.md`.
   - Starts in the video prompt: fix the prompt block, add a rule to `client-rules.json` so the lint fails on it, and a line in `stages/video.md`.
   - A script can measure it (a duration, a level, a word): an automated check in `stages/edit-qa.md`.
   - Only a person can judge it: a line on the by-eye-and-ear list in `stages/edit-qa.md`.
7. **Client or general?** About this client's brand, product or rules: `CLIENT.md`. Otherwise it applies to every client.
8. **Carry it forward.** Fixes made today apply to the next batch from its first step, not after it is built.
9. **Say what changed:** one line naming the log entry and the new check.

## Rules
- A problem that repeats after a note is a process failure. Find why the check didn't catch it and fix the check.
- No rule without a source: every entry says who flagged it and when.
- Check the rules before writing and prompting, not only after building.
- Once a day, name the step that slowed the work most and propose one fix for it.
