#!/usr/bin/env bash
# QA for a finished short.   Usage: qa_check.sh video.mp4 [time1 time2 ...]   (seconds, for frame grabs)
# Prints format, loudness, true peak, and writes qa_frames/frame_<t>.jpg for each time given.
set -euo pipefail
f="${1:?video file}"; shift || true
echo "== format"
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,avg_frame_rate,pix_fmt,nb_frames,duration -of default=nw=1 "$f"
ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate,channels -of default=nw=1 "$f"
echo "== loudness (target about -14 LUFS integrated, true peak at or below -1.5 dBTP)"
ffmpeg -hide_banner -nostats -i "$f" -vn -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=summary -f null - 2>&1 | grep -E "Input (Integrated|True Peak|LRA)"
mkdir -p qa_frames
for t in "$@"; do
  ffmpeg -v error -y -ss "$t" -i "$f" -frames:v 1 -q:v 3 "qa_frames/frame_$t.jpg" && echo "frame at $t s -> qa_frames/frame_$t.jpg"
done
echo "Look at the frames: frame 1 hook text, each line's mouth shapes, the notification at its first and last readable frame."
