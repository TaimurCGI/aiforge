#!/usr/bin/env bash
# Run several styles as separate agent sessions, at most MAX at a time.
# Usage: run_parallel.sh <workroot> <max_parallel> style1 style2 ...
# Each style needs <workroot>/<style>/PROMPT.md (filled in from styles/<style>.md).
# Set AGENT_CMD to the command that takes the prompt text as its last argument, e.g.
#   AGENT_CMD='codex exec -m <model> -c model_reasoning_effort=high -s danger-full-access --skip-git-repo-check -C'
# (the folder is appended after -C, then the prompt) or any other agent CLI wrapper
# that accepts "<folder> <prompt>". The ELEVENLABS_API_KEY variable must already be exported.
set -u
root="${1:?workroot}"; max="${2:?max parallel}"; shift 2
: "${AGENT_CMD:?set AGENT_CMD}"
for s in "$@"; do
  while [ "$(jobs -rp | wc -l)" -ge "$max" ]; do sleep 20; done
  mkdir -p "$root/$s"
  ( date +%s > "$root/$s/.start"
    $AGENT_CMD "$root/$s" "$(cat "$root/$s/PROMPT.md")" > "$root/$s/agent.log" 2>&1
    echo $? > "$root/$s/.exit"; date +%s > "$root/$s/.end" ) &
  sleep 5
done
wait
echo "all styles finished"
