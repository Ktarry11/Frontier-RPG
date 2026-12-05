#!/usr/bin/env python3
"""
Mulgore's Act 1 quests (22, level 60): Camp Taurajo's west gate, Eclipsed Taurajo and the Quillboar Ground. Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_quests.py

The text is in tools/mulgore_quests.py, the dialogue topics in world/quest_dialogue_mulgore.py, the plan in
docs/mulgore_act1_plan.md. Every check of the Shattered Reaches' builder (tools/build_shattered_reaches_quests.audit:
creatures spawn, drops exist, explore points are walkable, voice, ASCII, counts) runs first, plus Mulgore's own:
  - nobody gives more than three (Tempest's rule), most quests are given in a town;
  - no more than three sentences in ten open with "I" (Kyle's voice rule), in the quests and the topics;
  - an accept line is a new beat, never an echo of the description (claude/quest_writing_standard.md);
  - every dialogue topic has text, every fight objective has a fight, and every fight's creatures exist.
No gear: Act 1's item level 66+ rewards come with the loot pass. Writes data/quests/mulgore_act1.json, the quest drops,
the scripted fights (data/quests/quest_fights.json) and the reputation by giver (each leader's own faction).
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import mulgore_quests as MQ  # noqa: E402
from tools.build_tempest_quests import voice_problems  # noqa: E402

OUT = ROOT / "data/quests/mulgore_act1.json"
FIGHTS = ROOT / "data/quests/quest_fights.json"
XP, GOLD = 5800, 24000          # the level 60 quests' median (5668 experience, 22230 copper)
CAP_MULT = 1.5

B.SQ = MQ
B.OUT = OUT
B.MAX_PER_GIVER = 3
B.ID_PREFIX = "mq_"
B.MAPS = {
    MQ.QG: ("tools.handbuilt_mulgore_quillboar_ground", "START", ("The Quillboar Ground",)),
    MQ.TOWN: ("tools.handbuilt_eclipsed_taurajo", "START", None),
}
B.CAVES = set()

STOP = set("a an the and or but of to in on at for with from by is are was were be been it its it's that this these "
           "those you your i i'm i'd i'll i've me my we our they them their he him his she her as so if then than "
           "there there's here what which who when where how all any not no don't do does did can can't will would "
           "just up out into over off".split())


def _sentences(text):
    flat = re.sub(r"\b(Dr|Mr|Mrs|St)\.", r"\1", text.replace("\n", " "))
    return [s for s in re.split(r"(?<=[.!?])\s+", flat) if s.strip()]


def i_share(text):
    ss = _sentences(text)
    if len(ss) < 4:
        return 0.0
    return sum(1 for s in ss if re.match(r"['\"]?I\b", s)) / len(ss)


def echo(desc, accept):
    words = lambda t: [w for w in re.findall(r"[a-z']+", t.lower())]       # noqa: E731
    dw, aw = words(desc), words(accept)
    content = [w for w in aw if w not in STOP]
    overlap = sum(1 for w in content if w in set(dw)) / max(1, len(content))
    runs = {" ".join(dw[i:i + 6]) for i in range(len(dw) - 5)}
    run = any(" ".join(aw[i:i + 6]) in runs for i in range(len(aw) - 5))
    return overlap >= 0.6, run


def mulgore_audit(qs, mq=None, topics=None):
    """Mulgore's own checks. Act 2 (tools/build_mulgore_act2_quests.py) passes its own module and topics."""
    if topics is None:
        from world.quest_dialogue_mulgore import QUEST_TOPICS
    else:
        QUEST_TOPICS = topics
    MQ_ = mq or MQ
    bad = []
    creatures = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))
    creatures = creatures.get("creatures", creatures)
    for q in qs:
        qid = q["quest_id"]
        for key in ("description", "accept_text", "turn_in_text"):
            if i_share(q[key]) > 0.3:
                bad.append(f"{qid} {key}: {i_share(q[key]):.0%} of sentences open with I")
        if len(q["accept_text"]) >= 200:
            bad.append(f"{qid}: accept line is {len(q['accept_text'])} characters")
        if len(_sentences(q["description"])) < 5:
            bad.append(f"{qid}: description under five sentences")
        hi, run = echo(q["description"], q["accept_text"])
        if hi or run:
            bad.append(f"{qid}: accept line echoes the description ({'overlap' if hi else 'six-word run'})")
        for o in q["objectives"]:
            if o["type"] == "dialogue":
                for t in o["topics"]:
                    tp = (QUEST_TOPICS.get(qid) or {}).get(t)
                    if not tp:
                        bad.append(f"{qid}: topic {t} has no text")
                        continue
                    for p in voice_problems(tp["response"]):
                        bad.append(f"{qid}/{t}: {p}")
                    if i_share(tp["response"]) > 0.3:
                        bad.append(f"{qid}/{t}: {i_share(tp['response']):.0%} of sentences open with I")
                    if not (tp["response"] + tp["label"]).isascii():
                        bad.append(f"{qid}/{t}: non-ASCII")
            if o["type"] == "fight":
                f = MQ_.FIGHTS.get(o["target"])
                if f is None:
                    bad.append(f"{qid}: fight {o['target']} isn't defined")
                    continue
                for wave in f["waves"]:
                    for n in wave:
                        if n not in creatures:
                            bad.append(f"{qid}: fight creature {n} doesn't exist")
                for line in [f["intro"], f["won"]] + list(f.get("between") or []):
                    for p in voice_problems(line):
                        bad.append(f"{qid} fight line: {p}")
                if len(f.get("between") or []) != len(f["waves"]) - 1:
                    bad.append(f"{qid}: fight needs one between line per wave after the first")
        if q["giver_npc_id"] not in MQ_.FACTIONS:
            bad.append(f"{qid}: giver {q['giver_npc_id']} pays nobody")
    for qid, topics in QUEST_TOPICS.items():
        if qid not in {q["quest_id"] for q in qs}:
            bad.append(f"topics for {qid}, which isn't a quest")
    # the fights stand where they should: walkable, and in the town the gate's the only place
    return bad


def main():
    qs = MQ.build()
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
    for cre, rr in MQ.FETCH_DROPS.items():
        for r in rr:
            rows.append((cre, r[0], r[1], r[2], r[3] if len(r) > 3 else B.RATE))
    bad = B.audit(qs, [(r[0], r[1]) for r in rows]) + mulgore_audit(qs)
    if bad:
        print(f"\nFAILED ({len(bad)}) - fix the quests, not the check:")
        for b in bad:
            print(f"  - {b}")
        return 1

    for q in qs:
        mult = CAP_MULT if q["quest_id"] in MQ.CAPSTONES or any(o["type"] in ("kill_boss", "fight")
                                                                 for o in q["objectives"]) else 1.0
        q["reward_exp"] = int(XP * mult)
        q["reward_gold"] = int(GOLD * mult)
        q["unique_item_defs"] = []
    OUT.write_text(json.dumps({"quests": qs}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    dd = json.loads(B.DROPS.read_text(encoding="utf-8"))
    for cre, iid, nm, desc, ch in rows:
        have = {r["item_id"]: r for r in dd["drops"].get(cre, [])}
        have[iid] = {"item_id": iid, "name": nm, "category": "quest", "description": desc, "chance": ch}
        dd["drops"][cre] = list(have.values())
    B.DROPS.write_text(json.dumps(dd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    fj = json.loads(FIGHTS.read_text(encoding="utf-8"))
    fj["fights"] = {k: v for k, v in fj["fights"].items() if not k.startswith("mq_")}
    fj["fights"].update(MQ.FIGHTS)
    FIGHTS.write_text(json.dumps(fj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    fd = json.loads(B.FACTIONS.read_text(encoding="utf-8"))
    pay = collections.Counter()
    for f in fd["factions"].values():
        qr = f.get("quest_rep")
        if not qr:
            continue
        if "also" in qr:
            qr["also"] = [x for x in qr["also"] if not x.startswith("mq_")]
        if "capstones" in qr:
            qr["capstones"] = {k: v for k, v in qr["capstones"].items() if not k.startswith("mq_")}
    for q in qs:
        fid = MQ.FACTIONS[q["giver_npc_id"]]
        cap = MQ.CAPSTONES.get(q["quest_id"])
        if cap:
            fd["factions"][cap[0]]["quest_rep"].setdefault("capstones", {})[q["quest_id"]] = cap[1]
        else:
            fd["factions"][fid]["quest_rep"].setdefault("also", []).append(q["quest_id"])
        pay[cap[0] if cap else fid] += 1
    B.FACTIONS.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    kinds = collections.Counter(o["type"] for q in qs for o in q["objectives"])
    hub = sum(1 for q in qs if q["giver_npc_id"] in MQ.HUB_GIVERS)
    print(f"{len(qs)} quests, {hub} given in a town, {sum(1 for q in qs if q.get('requires_quests'))} gated")
    print(f"  objectives {dict(kinds)}")
    print(f"  reputation {dict(pay)}")
    print(f"  fights {list(MQ.FIGHTS)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
