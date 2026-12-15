#!/usr/bin/env python3
"""Nobody hands out a pile of quests (backlog B [37]).

    PYTHONPATH=. python3 tools/qa_quest_givers.py

Kyle: "Some quest givers carry far too many quests... Two or three per giver, more givers."

TWO CLAIMS:

  1. THE MOVES HOLD. data/reference/quest_giver_moves.json hands quests from overloaded givers to
     the people standing around them. The zone quest files are generated, so a re-run of a
     tools/build_*_quests.py would quietly hand them back. tools/apply_giver_moves.py --check
     must find nothing to do, and every moved quest's new giver must exist.
  2. NO NEW PILES. No giver carries more than CEILING quests, except the ones listed in
     ALLOWED with the reason they stay. A story told by one person about the place they stand
     (Sanu's waterworks, Ulla's five-zone survey) is one voice on purpose; a giver who is just
     where quests got left is not.

Kyle, 17 Nov 2026: "Aim for 4 please". The ceiling came down from 7 to 4 the same day, after
tools/build_giver_split.py spread 96 quests off 71 givers and added 18 people where a town had nobody
with a reason to give them.
"""
import collections
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from apply_giver_moves import apply, load_moves  # noqa: E402

CEILING = 4
ALLOWED = {
}


#: levels apart that still count as arriving together
WINDOW = 3


def npc_ids():
    ids = set()
    for f in ("ambient_npcs.json", "vendors.json", "trainers.json", "recruits.json"):
        p = ROOT / "data" / "npcs" / f
        if not p.exists():
            continue
        doc = json.loads(p.read_text(encoding="utf-8"))
        for v in doc.values() if isinstance(doc, dict) else [doc]:
            for r in v if isinstance(v, list) else []:
                if isinstance(r, dict):
                    ids |= {r.get(k) for k in ("npc_id", "vendor_id", "trainer_id", "recruit_id") if r.get(k)}
    return ids


def main():
    bad = []
    todo, missing = apply(check=True)
    bad += [f"move not applied: {t}" for t in todo]
    bad += [f"moved quest does not exist: {m}" for m in missing]
    ids = npc_ids()
    for q, m in load_moves().items():
        if m["giver"] not in ids:
            bad.append(f"{q} moved to {m['giver']}, who is nobody")

    # WHAT'S ON OFFER AT ONCE (Kyle, 14 Dec 2026: "Quest givers over the 4 ceiling is fine if they're not all given
    # at once", and "Callboard should never ever show 892 quests as it cycles daily"). A giver's quests count if a
    # player could see them side by side: not a later step of the giver's own chain (it waits for the one before),
    # not a repeatable (the callboard's dailies and the factions' cycle; the board's own QA holds its daily size),
    # and of a trade-gated giver's quests only one trade's (a smith sees the smith's, never the tailor's too).
    by_giver = collections.defaultdict(list)
    for path in glob.glob(str(ROOT / "data" / "quests" / "*.json")):
        doc = json.loads(Path(path).read_text(encoding="utf-8"))
        for q in (doc.get("quests") or []) if isinstance(doc, dict) else []:
            if q.get("giver_npc_id"):
                by_giver[q["giver_npc_id"]].append(q)
    total = collections.Counter({g: len(qs) for g, qs in by_giver.items()})
    followers = {q.get("next_quest_id") for qs in by_giver.values() for q in qs if q.get("next_quest_id")}
    count = collections.Counter()
    for g, qs in by_giver.items():
        ids = {q["quest_id"] for q in qs}
        # a later step is one some quest of any giver leads on to (next_quest_id), not only one that names its
        # prerequisite: the specialisation masters' test, errand and choice are one chain, not three offers
        roots = [q for q in qs if not q.get("repeatable") and not q.get("callboard")
                 and q["quest_id"] not in followers
                 and not ({*(q.get("requires_quests") or []), *(q.get("requires_any_quests") or [])} & ids)]
        # and they come as you level: what unlocks within WINDOW levels of each other arrives together
        best = 0
        # ...and what waits on different quests opens at different moments (Mulgore's acts are all level 60, each step
        # unlocked by another giver's quest), so only quests waiting on the same ones arrive together
        def gate(q):
            return frozenset(q.get("requires_quests") or []) | frozenset(q.get("requires_any_quests") or [])
        for lo, g8 in sorted({(int(q.get("level_min") or 1), gate(q)) for q in roots}, key=lambda t: t[0]):
            near = [q for q in roots if lo <= int(q.get("level_min") or 1) < lo + WINDOW and gate(q) == g8]
            open_to_all = [q for q in near if not q.get("requires_trade")]
            per_trade = collections.Counter(json.dumps(q["requires_trade"], sort_keys=True) for q in near
                                            if q.get("requires_trade"))
            best = max(best, len(open_to_all) + (max(per_trade.values()) if per_trade else 0))
        count[g] = best
    for g, n in count.most_common():
        if n <= CEILING:
            break
        if g not in ALLOWED:
            bad.append(f"{g} offers {n} quests at once ({total[g]} in all; ceiling {CEILING})")
    for g in ALLOWED:
        if count[g] <= CEILING:
            bad.append(f"{g} is on the allowed list with {count[g]} quests at once - take it off")
    print(f"{len(load_moves())} quests moved; most on offer at once: "
          + ", ".join(f"{g} {n}" for g, n in count.most_common(6)))
    if bad:
        print(f"\n{len(bad)} problem(s):")
        for b in bad:
            print("  -", b)
        return 1
    print("\nquest givers OK - the moves hold and nobody new carries a pile.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
