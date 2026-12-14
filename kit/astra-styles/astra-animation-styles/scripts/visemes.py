#!/usr/bin/env python3
"""Turn an ElevenLabs with-timestamps take into mouth-shape (viseme) cues.

Usage:  python3 visemes.py take.json take.mp3 [--fps 30] [--blend 0.03] > cues.json

Steps
1. Drop performance tags such as [excited] (v3 often stamps the first spoken word
   onto the tag's time range, so the first word looks far too short).
2. Detect speech onset/offset in the audio and linearly remap the spoken-character
   span onto that window. This fixes the "first word lasts 11 ms" problem.
3. Map letters/digraphs to a 9-shape viseme set and hold closed shapes for M/B/P.
4. Enforce a minimum of one video frame per shape and add rest shapes in gaps.

Output: JSON list of {"t0","t1","v"} in seconds (v is one of REST, M, F, O, A, E, I, L, S).
Still check mouth crops against the final video; fast consonants may need a manual nudge.
"""
import array, json, re, subprocess, sys

DIGRAPHS = [("th", "L"), ("sh", "S"), ("ch", "S"), ("ph", "F"), ("wh", "O"), ("oo", "O"),
            ("ou", "O"), ("ow", "O"), ("ee", "I"), ("ea", "I"), ("ai", "A"), ("ay", "A"),
            ("oa", "O"), ("ie", "I"), ("ng", "S"), ("qu", "O")]
LETTERS = {"m": "M", "b": "M", "p": "M", "f": "F", "v": "F", "o": "O", "u": "O", "w": "O",
           "a": "A", "e": "E", "i": "I", "y": "I", "l": "L", "t": "L", "d": "L", "n": "L",
           "s": "S", "z": "S", "c": "S", "j": "S", "k": "S", "g": "S", "x": "S", "q": "O",
           "r": "E", "h": "E"}
CLOSED = {"M"}

def audio_window(mp3, thresh=0.02):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    a = array.array("f"); a.frombytes(raw)
    hop = 160
    rms = [ (sum(x * x for x in a[i:i + hop]) / hop) ** 0.5 for i in range(0, len(a) - hop, hop)]
    loud = [i for i, r in enumerate(rms) if r > thresh]
    if not loud:
        return None
    return loud[0] / 100.0, (loud[-1] + 1) / 100.0

def spoken_chars(al):
    chars = al["characters"]; s = al["character_start_times_seconds"]; e = al["character_end_times_seconds"]
    out, depth = [], 0
    for c, a, b in zip(chars, s, e):
        if c == "[": depth += 1; continue
        if c == "]": depth = max(0, depth - 1); continue
        if depth: continue
        out.append((c.lower(), a, b))
    while out and out[0][0] == " ": out.pop(0)
    return out

def cues(take, mp3, fps=30.0, blend=0.03):
    al = take.get("alignment") or take["normalized_alignment"]
    ch = spoken_chars(al)
    if not ch: return []
    t0, t1 = ch[0][1], ch[-1][2]
    win = audio_window(mp3)
    if win and t1 > t0:
        a0, a1 = win
        k = (a1 - a0) / (t1 - t0)
        ch = [(c, a0 + (s - t0) * k, a0 + (e - t0) * k) for c, s, e in ch]
    text = "".join(c for c, _, _ in ch)
    out, i = [], 0
    while i < len(ch):
        c = ch[i][0]
        if not c.isalpha():
            i += 1; continue
        pair = text[i:i + 2]
        v, n = None, 1
        for d, dv in DIGRAPHS:
            if pair == d: v, n = dv, 2; break
        if v is None: v = LETTERS.get(c, "E")
        s = ch[i][1]; e = ch[min(i + n - 1, len(ch) - 1)][2]
        out.append([s, e, v]); i += n
    # merge repeats, enforce min length, hold closed shapes, fill gaps with REST
    merged = []
    for s, e, v in out:
        if merged and merged[-1][2] == v and s - merged[-1][1] < 0.02: merged[-1][1] = e
        else: merged.append([s, e, v])
    minlen = 1.0 / fps
    for m in merged:
        if m[1] - m[0] < minlen: m[1] = m[0] + minlen
        if m[2] in CLOSED: m[1] = max(m[1], m[0] + 2 * minlen)
    res, prev = [], 0.0
    for s, e, v in merged:
        s = max(s, prev)
        if s - prev > 0.12: res.append({"t0": round(prev, 3), "t1": round(s, 3), "v": "REST"})
        res.append({"t0": round(s, 3), "t1": round(max(e, s + minlen), 3), "v": v})
        prev = res[-1]["t1"]
    res.append({"t0": round(prev, 3), "t1": round(prev + 0.2, 3), "v": "REST"})
    return {"blend_seconds": blend, "fps": fps, "cues": res}

if __name__ == "__main__":
    args = [a for a in sys.argv[1:]]
    def opt(n, d):
        return float(args[args.index(n) + 1]) if n in args else d
    pos = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or not args[i - 1].startswith("--"))]
    if len(pos) < 2: sys.exit(__doc__)
    json.dump(cues(json.load(open(pos[0])), pos[1], opt("--fps", 30.0), opt("--blend", 0.03)), sys.stdout, indent=1)
