#!/usr/bin/env python3
"""Lint video-generation prompts before any credits are spent.

Usage:
  python3 prompt_lint.py --rules client-rules.json prompts.json [more files]

prompts.json is a list of {"id": ..., "prompt": ...}. Any other file is read
as one prompt. Exit code 1 if anything fails. Standard library only.
"""
import argparse, json, re, sys

GENERAL = [
    # (name, regex, message, severity)
    ("named unwanted object", r"(?i)\b(second|2nd|another|extra) phone\b|\btwo phones\b",
     "never name the thing you don't want; write 'exactly ONE phone in her right hand'", "fail"),
    ("ellipsis in a line", r'"[^"]*(\.\.\.|…)[^"]*"',
     "ellipses inside spoken lines make the voice trail off", "fail"),
    ("vague crowd", r"(?i)\b(bustling|busy crowd|a crowd of people)\b",
     "name specific people doing specific things", "fail"),
    ("dissolve asked for", r"(?i)(?<!no )(?<!no-)\b(dissolve|crossfade)s?\b(?![^.]*\bno\b)",
     "hard cuts only", "warn"),
    ("slow delivery word", r"(?i)\b(slowly|lingers on|leans on|holds the word)\b",
     "slow-delivery words drag the line", "warn"),
    ("mood word in delivery", r"(?i)\b(voices?|delivery|tone|says?|speaks?)\b[^.\n]{0,40}\b(calm|relaxed|offhand|bright|lively|eager)\b|\b(calm|relaxed|offhand|bright|lively|eager)\b[^.\n]{0,15}\b(voice|tone|delivery)\b",
     "'calm/relaxed' made voices go sleepy and 'bright/lively/eager' made them over-act; describe a warm, natural voice instead", "warn"),
    ("speech-rate number", r"(?i)\b\d(\.\d)?\s*(words|wps)\s*(per|a|/)\s*s(ec(ond)?)?\b",
     "a words-per-second number in the prompt gave an even, recited rhythm; size the clip to the lines instead", "warn"),
]

def load_prompts(path):
    text = open(path, encoding="utf-8").read()
    if path.endswith(".json"):
        data = json.loads(text)
        return [(str(d.get("id", i)), d["prompt"]) for i, d in enumerate(data)]
    return [(path, text)]

def lint(pid, p, rules):
    out = []
    def add(sev, name, msg):
        out.append((sev, pid, name, msg))
    for name, rx, msg, sev in GENERAL:
        if re.search(rx, p):
            add(sev, name, msg)
    maxc = rules.get("max_prompt_chars", 2000)
    if len(p) > maxc:
        add("fail", "too long", f"{len(p)} characters, limit {maxc}")
    has_lines = '"' in p
    has_people = bool(re.search(r"\b[A-Z]{3,}\b", p)) or has_lines
    if rules.get("require_match_start_frame", True) and not re.search(r"(?i)match(es)? the (first|start) frame", p):
        add("fail", "no first-frame lock", "add 'Match the first frame' to the first shot")
    if has_people and rules.get("require_background", True):
        if not re.search(r"BACKGROUND", p) or not re.search(r"(?i)nobody freezes", p):
            add("warn", "background clause", "suggested: add BACKGROUND with named actions, ending 'Nobody freezes.' so people behind the speaker keep moving")
    if has_lines and rules.get("require_speaks_immediately", True):
        if not re.search(r"(?i)speaks? (immediately|at once)|starts? on the cut", p):
            add("warn", "lead-in", "say the line starts as the shot starts")
    if has_lines and not re.search(r"(?i)only the quoted lines", p):
        add("warn", "extra speech", "add 'Only the quoted lines are spoken, word for word.'")
    if re.search(r"(?i)\bphone\b", p) and not re.search(r"(?i)\bONE phone\b", p):
        add("warn", "phone count", "phone shots say 'ONE phone' and which hand holds it")
    if has_lines and not re.search(r"(?i)no music", p):
        add("warn", "music", "add 'No music' so the edit's score is the only music")
    # client rules
    for r in rules.get("required", []):
        if not re.search(r["regex"], p):
            add(r.get("severity", "fail"), r["name"], r.get("message", "missing required wording"))
    for b in rules.get("banned", []):
        if re.search(b["regex"], p):
            add(b.get("severity", "fail"), b["name"], b.get("message", "banned by client rules"))
    for c in rules.get("conditional", []):
        if re.search(c["if"], p) and not re.search(c["require"], p):
            add(c.get("severity", "fail"), c["name"], c.get("message", "missing required wording"))
    av = rules.get("approved_values")
    if av:
        found = re.findall(av["pattern"], p)
        norm = lambda s: re.sub(r"\D", "", s) if av.get("digits_only") else s.strip().lower()
        ok = {norm(v) for v in av["values"]}
        for f in found:
            if norm(f) not in ok:
                add(av.get("severity", "fail"), "unapproved value", f"'{f}' is not in the client's approved list")
    run = rules.get("max_same_digit_run")
    if run:
        for m in re.finditer(r"(\d)(?:[\s\-().]*\1){%d,}" % run, p):
            add("fail", "repeated digits", f"'{m.group(0)}': more than {run} of the same digit in a row")
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rules", help="client rules JSON")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    rules = json.load(open(a.rules)) if a.rules else {}
    results = []
    for f in a.files:
        for pid, p in load_prompts(f):
            results += lint(pid, p, rules)
    fails = [r for r in results if r[0] == "fail"]
    for sev, pid, name, msg in results:
        print(f"{sev.upper():5} {pid}: {name}: {msg}")
    print(f"\n{len(fails)} fail(s), {len(results) - len(fails)} warning(s)")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
