#!/usr/bin/env bash
ms=$1; pid=$2
case $ms in opus) model=anthropic/claude-opus-5-5;; sonnet) model=anthropic/claude-sonnet-5-5;; esac
src=/tmp/opencode/voice/exp/out/${pid}__bare__${ms}.md
out=/tmp/opencode/voice/exp/out/${pid}__human__${ms}.md
msg="Load the 'humanizer' skill with the skill tool and apply it to the draft below. Reply with the rewritten text only, no commentary. Do not create or edit files.

Draft:

$(cat "$src")"
start=$(date +%s)
( cd /tmp/opencode/voice/exp/ws-human && opencode run --archived --auto -m "$model" "$msg" ) > "$out" 2> "$out.err"
echo "$pid human $ms $(( $(date +%s) - start ))s $(wc -w < "$out")w"
