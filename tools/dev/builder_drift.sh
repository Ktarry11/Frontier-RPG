#!/bin/bash
# Does re-running a builder change the committed data? Runs each builder ALONE in a scratch git worktree (nothing in
# your checkout is touched) and reports what it would change. Use it before re-running any builder marked DRIFTED in
# tools/BUILDERS.md (Kyle, 5 Dec 2026: "clean up old notes... do it safely").
#
#   bash tools/dev/builder_drift.sh build_t0_sets.py [build_other.py ...]
#   bash tools/dev/builder_drift.sh --all          # every tools/build_*.py, four at a time (about 30 minutes)
#
# Output: one line per builder: name, exit code, seconds, lines added/removed, files it touched.
set -u
ROOT=$(git -C "$(dirname "$0")/../.." rev-parse --show-toplevel)
WORK=${DRIFT_WORK:-/tmp/builder_drift}
mkdir -p "$WORK"
run_one() {
  local wt=$1 b=$2
  cd "$wt" || return
  git checkout -q -- . 2>/dev/null; git clean -fdq -- data assets >/dev/null 2>&1
  local args=""; grep -q -- '"--write"' "tools/$b" && args="--write"
  local start=$(date +%s)
  SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy PYTHONPATH=. timeout 240 python3 "tools/$b" $args > "$WORK/log_$b.txt" 2>&1
  local rc=$?
  local changed=$(git status --porcelain | awk '{print $2}' | tr '\n' ' ')
  local lines=$(git diff --numstat | awk '{a+=$1; d+=$2} END {print a+0"+/"d+0"-"}')
  echo -e "$b\trc=$rc\t$(( $(date +%s) - start ))s\t$lines\t$changed"
  git checkout -q -- . 2>/dev/null; git clean -fdq -- data assets >/dev/null 2>&1
}
if [ "${1:-}" = "--all" ]; then set -- $(cd "$ROOT/tools" && ls build_*.py); fi
n=0
for i in 1 2 3 4; do
  [ -d "$WORK/wt$i" ] || git -C "$ROOT" worktree add -f -q --detach "$WORK/wt$i" HEAD
  git -C "$WORK/wt$i" checkout -q --detach "$(git -C "$ROOT" rev-parse HEAD)"
done
for b in "$@"; do
  i=$(( n % 4 + 1 )); n=$((n+1))
  run_one "$WORK/wt$i" "$b" &
  if (( n % 4 == 0 )); then wait; fi
done
wait
