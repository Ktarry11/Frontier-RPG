#!/usr/bin/env bash
# Everything that has to pass before a version goes to main: every tools/qa_*.py, two at a time. It prints the ones that fail and that aren't on tools/gate_known.txt (what was failing already, with why).
#
#   bash tools/gate.sh [logs folder]
#
# In the repo since 26 Dec 2026, when the machine that had the old one was replaced.
cd "$(dirname "$0")/.." || exit 2
LOGS="${1:-/tmp/frontier_gate}"; mkdir -p "$LOGS"; rm -f "$LOGS"/*
export PYTHONPATH=.:tools SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy OMP_NUM_THREADS=1
ls tools/qa_*.py | xargs -n1 basename | sed 's/\.py$//' | xargs -P "${QA_JOBS:-2}" -I{} sh -c 'timeout 2400 python3 tools/{}.py > "'"$LOGS"'/{}.log" 2>&1; echo "$? {}" >> "'"$LOGS"'/all.txt"'
grep -v "^0 " "$LOGS/all.txt" | sort | grep -v -w -F -f <(grep -v '^#' tools/gate_known.txt 2>/dev/null | cut -d' ' -f1 | grep . || echo "-none-") > "$LOGS/new.txt"
if [ -s "$LOGS/new.txt" ]; then echo "GATE: failed"; cat "$LOGS/new.txt"; exit 1; fi
echo "GATE: OK"
