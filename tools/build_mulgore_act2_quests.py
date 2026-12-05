#!/usr/bin/env python3
"""
Mulgore's Act 2 quests (tools/mulgore_act2_quests.py, docs/mulgore_act2_plan.md). Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_act2_quests.py

Holds Act 2 to every check Act 1 passes (tools/build_mulgore_quests.mulgore_audit and the Shattered Reaches audit it
builds on), counted on Act 2's own quests (the three-per-giver cap is per act), plus:
  - Act 1's quest ids are known, so Act 2 can wait on them;
  - the Unbroken Horn exists, and its quests stop paying at a quarter of the way into Honored (cap_standing);
  - every Act 2 person arrives with the story (appears_after) and stands where the camp says.
Writes data/quests/mulgore_act2.json, its quest drops, its fight (quest_fights.json, mq2_*), its reputation by giver
and the Unbroken Horn's faction entry. No gear: the item level 66+ rewards come with the loot pass.
"""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_mulgore_quests as BM  # noqa: E402  (sets B's maps for Mulgore)
from tools import mulgore_act2_quests as MQ2  # noqa: E402

B = BM.B
OUT = ROOT / "data/quests/mulgore_act2.json"
ACT1 = ROOT / "data/quests/mulgore_act1.json"
PREFIX = "mq2_"
#: the Horn's ceiling: Honored opens at 9000 and Revered at 21000, so a quarter of the way in is 12000
HONORED, REVERED = 9000, 21000
HORN_CAP = HONORED + (REVERED - HONORED) // 4

HORN = {
    "name": "The Unbroken Horn",
    "description": "Torvah Gloomwalker's war band, gathered at Eclipsed Taurajo out of anyone who'll stand, and sworn to "
                   "go up the bluff.",
    "home_zone": "eclipsed_taurajo",
    "home_name": "Torvah's tent by the west wall, Eclipsed Taurajo",
    "leader": {
        "title": "War Chief",
        "name": "Torvah Gloomwalker",
        "npc_id": "et_torvah",
        "location": "A burnt tent by the west wall, Eclipsed Taurajo",
        "line": "Stand, or go home. The Horn takes anyone who'll stand.",
    },
    "_lore_note": "Kyle, 30 Nov 2026: the Unbroken Horn is Bloodhoof's raid faction. Kyle, 5 Dec 2026: quest rep and "
                  "quest lore stop a quarter of the way into Honored, 'This forces raids'. The Revered and Exalted lore "
                  "(docs/mulgore_brief.md) is raid-only and is NOT written here.",
    "lore": [
        "A war chief of the Gloomwalker tribe walked out of the dark to Eclipsed Taurajo's west gate, three years after "
        "the camp had sung him into the earth. He carries a war horn nobody had seen before, and he hasn't sounded it.",
        "He calls himself the Unbroken Horn, as though he were a whole war band, and within a week of his coming he "
        "was one. The braves who follow him don't ask where he's been. Neither does anyone else, twice.",
    ],
    "quest_rep": {
        "_comment": "Per quest, paid by giver (tools/build_mulgore_act2_quests.py). cap_standing: quests stop paying "
                    "at a quarter of the way into Honored (Kyle, 5 Dec 2026).",
        "default": 250,
        "boss": 250,
        "cap_standing": HORN_CAP,
        "capstones": {},
        "zones": [],
        "also": [],
    },
    "rewards": {"quests": {}},
}


def act2_audit(qs):
    bad = []
    act1 = {q["quest_id"] for q in json.loads(ACT1.read_text(encoding="utf-8"))["quests"]}
    ids = {q["quest_id"] for q in qs}
    for q in qs:
        if not q["quest_id"].startswith(PREFIX):
            bad.append(f"{q['quest_id']}: Act 2 ids start {PREFIX}")
        for r in q.get("requires_quests") or []:
            if r not in ids and r not in act1:
                bad.append(f"{q['quest_id']}: waits on {r}, which neither act defines")
    from tools import build_mulgore_people as P
    from tools import handbuilt_eclipsed_taurajo as ET
    for nid in (MQ2.GRENNA, MQ2.MERRIT, MQ2.CAELITH, MQ2.KEIKO, MQ2.SYLVORIN, MQ2.TORVAH):
        if nid not in ET.NPC_POSITIONS:
            bad.append(f"{nid}: has no place in the camp")
        if nid not in P.APPEARS_AFTER:
            bad.append(f"{nid}: stands in camp before the story brings them")
        if not (ROOT / "assets/npcs/leaders" / nid / "down.png").exists():
            bad.append(f"{nid}: has no art")
    if HORN_CAP != 12000:
        bad.append(f"the Horn's ceiling is {HORN_CAP}, not a quarter of the way into Honored")
    return bad


def main():
    qs = MQ2.build()
    by = {q["quest_id"]: q for q in qs}
    if len(by) != len(qs):
        print("FAILED: duplicate quest ids")
        return 1
    for q in qs:
        nx = q.get("next_quest_id")
        if nx and nx in by:
            req = by[nx].setdefault("requires_quests", [])
            if q["quest_id"] not in req:
                req.append(q["quest_id"])
    rows = []
    for cre, rr in MQ2.FETCH_DROPS.items():
        for r in rr:
            rows.append((cre, r[0], r[1], r[2], r[3] if len(r) > 3 else B.RATE))
    # Act 1's drops count as sources too (the rift crystals and growth cuttings are fetched again)
    from tools import mulgore_quests as MQ
    act1_rows = [(cre, r[0]) for cre, rr in MQ.FETCH_DROPS.items() for r in rr]

    from world.quest_dialogue_mulgore_act2 import QUEST_TOPICS
    B.SQ = MQ2
    B.ID_PREFIX = PREFIX
    act1 = {q["quest_id"] for q in json.loads(ACT1.read_text(encoding="utf-8"))["quests"]}
    bad = B.audit(qs, [(r[0], r[1]) for r in rows] + act1_rows)
    # Act 2 waits on Act 1's last quest, which this pass doesn't define but Act 1 does
    bad = [b for b in bad if not any(f"refers to {a}," in b for a in act1)]
    bad += BM.mulgore_audit(qs, mq=MQ2, topics=QUEST_TOPICS) + act2_audit(qs)
    if bad:
        print(f"\nFAILED ({len(bad)}) - fix the quests, not the check:")
        for b in bad:
            print(f"  - {b}")
        return 1

    for q in qs:
        mult = BM.CAP_MULT if q["quest_id"] in MQ2.CAPSTONES or any(o["type"] in ("kill_boss", "fight")
                                                                     for o in q["objectives"]) else 1.0
        q["reward_exp"] = int(BM.XP * mult)
        q["reward_gold"] = int(BM.GOLD * mult)
        q["unique_item_defs"] = []
    OUT.write_text(json.dumps({"quests": qs}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    dd = json.loads(B.DROPS.read_text(encoding="utf-8"))
    for cre, iid, nm, desc, ch in rows:
        have = {r["item_id"]: r for r in dd["drops"].get(cre, [])}
        have[iid] = {"item_id": iid, "name": nm, "category": "quest", "description": desc, "chance": ch}
        dd["drops"][cre] = list(have.values())
    B.DROPS.write_text(json.dumps(dd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    fj = json.loads(BM.FIGHTS.read_text(encoding="utf-8"))
    fj["fights"] = {k: v for k, v in fj["fights"].items() if not k.startswith(PREFIX)}
    fj["fights"].update(MQ2.FIGHTS)
    BM.FIGHTS.write_text(json.dumps(fj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    fd = json.loads(B.FACTIONS.read_text(encoding="utf-8"))
    horn = fd["factions"].get("unbroken_horn")
    if horn is None:
        fd["factions"]["unbroken_horn"] = json.loads(json.dumps(HORN))
    else:
        for kk, vv in HORN.items():
            if kk != "quest_rep":
                horn[kk] = vv
        horn.setdefault("quest_rep", {}).update({kk: vv for kk, vv in HORN["quest_rep"].items() if kk != "also"})
    pay = collections.Counter()
    for f in fd["factions"].values():
        qr = f.get("quest_rep")
        if not qr:
            continue
        if "also" in qr:
            qr["also"] = [x for x in qr["also"] if not x.startswith(PREFIX)]
    for q in qs:
        fid = MQ2.FACTIONS[q["giver_npc_id"]]
        fd["factions"][fid]["quest_rep"].setdefault("also", []).append(q["quest_id"])
        pay[fid] += 1
    B.FACTIONS.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    kinds = collections.Counter(o["type"] for q in qs for o in q["objectives"])
    print(f"{len(qs)} quests, {sum(1 for q in qs if q.get('requires_quests'))} gated")
    print(f"  objectives {dict(kinds)}")
    print(f"  reputation {dict(pay)}")
    print(f"  fights {list(MQ2.FIGHTS)}; the Horn's quests stop paying at {HORN_CAP}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
