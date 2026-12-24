#!/usr/bin/env bash
# usage: run.sh <cond: bare|skill> <model-short: opus|sonnet> <prompt-id>
set -u
cond=$1; ms=$2; pid=$3
case $ms in opus) model=anthropic/claude-opus-5-5;; sonnet) model=anthropic/claude-sonnet-5-5;; esac
ws=/tmp/opencode/voice/exp/ws-$cond
prompt=/tmp/opencode/voice/exp/prompts/$pid.md
out=/tmp/opencode/voice/exp/out/${pid}__${cond}__${ms}.md
case $cond in
  skill) pre="Load the 'technical writing style' skill with the skill tool and follow it, including any reference files it tells you to read for this register. Then do the writing task below.";;
  bare) pre="Do the writing task below.";;
esac
msg="$pre

Output rules: reply with the finished document only, in Markdown, with no preamble, no notes to me, and no process commentary. Do not create or edit any files.

$(cat "$prompt")"
start=$(date +%s)
( cd "$ws" && opencode run --archived --auto -m "$model" "$msg" ) > "$out" 2> "$out.err"
echo "$pid $cond $ms $(( $(date +%s) - start ))s $(wc -w < "$out")w"
