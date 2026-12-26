#!/bin/bash
# Run the full QA gate (tools/qa_quest_overhaul.py) and push to origin/main ONLY if it passes.
# Standing rule: push only after QA is green; never edit tracked files while this runs.
cd "$(dirname "$0")/../.." || exit 1
OUT=/tmp/frontier_qa_last.txt
PYTHONPATH=. timeout 1500 python3 tools/qa_quest_overhaul.py > "$OUT" 2>&1
# the newer checks that aren't inside that one (26 Dec 2026): the Claim and the Unmapped keep up, and everything that comes with a prestige
for q in qa_kept_up qa_prestige qa_challenges qa_climb_story qa_asher_road; do
  PYTHONPATH=.:tools timeout 400 python3 tools/$q.py > /tmp/frontier_qa_$q.txt 2>&1 || { echo "$q failed"; grep "^  - " /tmp/frontier_qa_$q.txt | head -10; sed -i 's/quest overhaul OK/quest overhaul was fine/' "$OUT"; echo "problem(s): $q" >> "$OUT"; }
done
if grep -q "quest overhaul OK" "$OUT"; then
  git push -q origin HEAD:main 2>&1 | grep -iv "moved\|github.com"; echo "QA OK, pushed"
else
  grep -A30 "problem(s)" "$OUT" | head -30; echo "QA FAILED, not pushed (full log: $OUT)"
fi
