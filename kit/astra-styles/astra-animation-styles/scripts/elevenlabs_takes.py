#!/usr/bin/env python3
"""Generate one ElevenLabs take per script line, with character-level timestamps.

Usage:  python3 elevenlabs_takes.py lines.json outdir [--only 0,3]
Reads the API key from the ELEVENLABS_API_KEY environment variable only.
The key is never printed, logged or written to disk.

lines.json:
{
  "model": "eleven_v3",
  "voices": {"A": "<voice_id_for_speaker_A>", "B": "<voice_id_for_speaker_B>"},
  "lines": [
    {"speaker": "A", "text": "we just signed client twelve.", "tag": "[excited]"},
    {"speaker": "B", "text": "dev. there are two of us.",      "tag": "[deadpan]"}
  ]
}
Single narrator: put one voice under any speaker key, for example
  "voices": {"N": "<voice_id>"}, and use "speaker": "N" on every line.

Outputs outdir/<i>.mp3 and outdir/<i>.json (text, tag, model, voice, character cost, alignment).
"""
import base64, json, os, sys, urllib.request, urllib.error

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(__doc__)
    spec = json.load(open(args[0]))
    out = args[1]
    only = None
    if "--only" in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        sys.exit("ELEVENLABS_API_KEY is not set")
    os.makedirs(out, exist_ok=True)
    model = spec.get("model", "eleven_v3")
    total = 0
    for i, ln in enumerate(spec["lines"]):
        if only is not None and i not in only:
            continue
        mp3 = os.path.join(out, f"{i}.mp3")
        if os.path.exists(mp3):
            print(i, "exists, skipping (delete the file to regenerate)")
            continue
        voice = spec["voices"][ln["speaker"]]
        tag = ln.get("tag", "")
        text = (tag + " " if tag else "") + ln["text"]
        body = {"text": text, "model_id": model,
                "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps",
            data=json.dumps(body).encode(),
            headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                data = json.load(r)
                cost = r.headers.get("character-cost")
        except urllib.error.HTTPError as e:
            sys.exit(f"line {i}: HTTP {e.code} {e.read()[:200]!r}")
        open(mp3, "wb").write(base64.b64decode(data.pop("audio_base64")))
        info = {"model": model, "voice": voice, "speaker": ln["speaker"], "text": text,
                "spoken": ln["text"], "cost": cost, **data}
        json.dump(info, open(os.path.join(out, f"{i}.json"), "w"))
        total += int(cost or len(text))
        print(i, ln["speaker"], repr(text), "chars:", cost)
    print("characters used this run:", total)

if __name__ == "__main__":
    main()
