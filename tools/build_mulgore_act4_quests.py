#!/usr/bin/env python3
"""
Mulgore's Act 4 quests (tools/mulgore_act4_quests.py, docs/mulgore_act4_plan.md). Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_act4_quests.py

Holds Act 4 to every check Acts 1 to 3 pass (tools/build_mulgore_quests.mulgore_audit and the Shattered Reaches audit
it builds on), counted on Act 4's own quests (the three-per-giver cap is per act), plus:
  - the earlier acts' quest ids are known, so Act 4 can wait on them;
  - every Act 4 person stands where their map says, and has art;
  - the Hearth-Taker pays (REWARDS), and each of the dead leaves a keepsake (tools/build_collection.py).
Writes data/quests/mulgore_act4.json, its fights (quest_fights.json, mq4_*) and its reputation by
giver. The Unbroken Horn's faction entry is Act 2's (tools/build_mulgore_act2_quests.py); its ceiling holds here too.
"""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_mulgore_quests as BM  # noqa: E402  (sets B's maps for Mulgore)
from tools import mulgore_act4_quests as MQ3  # noqa: E402

B = BM.B
OUT = ROOT / "data/quests/mulgore_act4.json"
EARLIER = [ROOT / "data/quests/mulgore_act1.json", ROOT / "data/quests/mulgore_act2.json",
           ROOT / "data/quests/mulgore_act3.json"]
PREFIX = "mq4_"
B.MAPS = dict(B.MAPS)
B.MAPS[MQ3.BH] = ("tools.handbuilt_mulgore_bloodhoof", "START", ("The Bloodhoof Approach",))


def act3_audit(qs):
    bad = []
    earlier = {q["quest_id"] for p in EARLIER for q in json.loads(p.read_text(encoding="utf-8"))["quests"]}
    ids = {q["quest_id"] for q in qs}
    for q in qs:
        if not q["quest_id"].startswith(PREFIX):
            bad.append(f"{q['quest_id']}: Act 4 ids start {PREFIX}")
        for r in q.get("requires_quests") or []:
            if r not in ids and r not in earlier:
                bad.append(f"{q['quest_id']}: waits on {r}, which no act defines")
    from tools import build_mulgore_people as P
    from tools import handbuilt_mulgore_bloodhoof as BHM
    for nid in (MQ3.GRENNA, MQ3.TORVAH, MQ3.KEIKO, MQ3.OTTAVIN, MQ3.HAKAN, MQ3.DANNY, MQ3.BERTRAND, MQ3.SASHA,
                MQ3.CAELITH):
        if nid not in BHM.NPC_POSITIONS:
            bad.append(f"{nid}: has no place at the bridgehead")
        if nid not in P.APPEARS_AFTER:
            bad.append(f"{nid}: stands at the bridgehead before the army crosses")
        art = P.ART_OF.get(nid, nid)
        if not (ROOT / "assets/npcs/leaders" / art / "down.png").exists():
            bad.append(f"{nid}: has no art")
    # every one of the five who dies is gone from the world when they fall
    for nid, qid in (("et_ottavin", "mq4_ottavins_last_engine"), ("et_hakan", "mq4_the_breach"),
                     ("et_danny", "mq4_the_market"), ("et_bertrand", "mq4_the_long_night"),
                     ("qg_sasha", "mq4_under_bloodhoof")):
        if qid not in (P.GONE_AFTER.get(nid) or []):
            bad.append(f"{nid}: still stands in the world after {qid}")
    return bad


#: THE ACT'S BOSS PAYS (docs/mulgore_act4_plan.md): the Hearth-Taker, item level 70, a pick of four across the armour
#: types and the odder weapons (ways of working: all thirty classes). The dead leave keepsakes, never gear.
#: quest -> (item level, [(name, slot, kind, armour or weapon type, identity, flavour)])
REWARDS = {
    "mq4_the_hearth_taker": (70, [
        ("Hearth-Taker's Hooked Poker", "main_hand", "weapon", "polearm", "strength_crit",
         "Long, black and hooked at the end, and still warm from the chieftain's fires."),
        ("Headdress of the False Chief", "head", "armor", "leather", "nature",
         "Feathers and kodo horn, far too fine for what was wearing it."),
        ("Ember-Hearted Vestments", "chest", "armor", "cloth", "fire",
         "There's a warm spot over the heart that never cools, however long you wear it."),
        ("Chain of Carved Totems", "waist", "armor", "mail", "tank_any",
         "Hung with little carved tauren totems. They'll be returned to Bloodhoof's lodges, one by one."),
    ]),
}


def choice_rewards(quest_id):
    if quest_id not in REWARDS:
        return []
    ilvl, rows = REWARDS[quest_id]
    import re as _re
    import build_crafted_gear as C
    from entities.item_budget import budget_ratio, fit_to_curve
    from tools.reward_icons import unclash
    out = []
    for name, slot, kind, typ, ident, flavour in rows:
        o = {"kind": kind, "slot": slot, "item_level": ilvl, "rarity": "rare",
             "stat_template": C.IDENTITIES[ident][1]}
        if kind == "weapon":
            o["weapon_type"] = typ
            ident = C.weapon_identity(typ, ident)
        else:
            o["armor_type"] = typ
        rid = "mq4_" + _re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
        d = C.author(rid, {"name": name, "output": o}, ident, flavour)
        r = budget_ratio(d)
        if r is not None and not 0.9 <= r <= 1.1:
            fit_to_curve(d)
        bad = C.audit_item("quest", rid, d)
        assert not bad, bad
        d["required_level"] = 60
        d["flavor_text"] = flavour
        unclash(d)
        # no two icons alike in one reward list: side by side in the picker, twins read as a bug
        if d.get("icon_id") in {x.get("icon_id") for x in out}:
            from entities.boss_loot import resolve_icon
            from tools.reward_icons import epic_icons
            for i in range(1, 80):
                ic = resolve_icon(slot=d.get("slot"), armor_type=d.get("armor_type"), weapon_type=d.get("weapon_type"),
                                  rarity=d.get("rarity"), seed=f"choice{i}:{name}", explicit=None)
                if ic and ic not in epic_icons() and ic not in {x.get("icon_id") for x in out}:
                    d["icon_id"] = ic
                    break
        out.append(d)
    return out


def main():
    qs = MQ3.build()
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
    for cre, rr in MQ3.FETCH_DROPS.items():
        for r in rr:
            rows.append((cre, r[0], r[1], r[2], r[3] if len(r) > 3 else B.RATE))

    from world.quest_dialogue_mulgore_act4 import QUEST_TOPICS
    B.SQ = MQ3
    B.ID_PREFIX = PREFIX
    earlier = {q["quest_id"] for p in EARLIER for q in json.loads(p.read_text(encoding="utf-8"))["quests"]}
    bad = B.audit(qs, [(r[0], r[1]) for r in rows])
    bad = [b for b in bad if not any(f"refers to {a}," in b for a in earlier)]
    bad += BM.mulgore_audit(qs, mq=MQ3, topics=QUEST_TOPICS) + act3_audit(qs)
    if bad:
        print(f"\nFAILED ({len(bad)}) - fix the quests, not the check:")
        for b in bad:
            print(f"  - {b}")
        return 1

    for q in qs:
        mult = BM.CAP_MULT if q["quest_id"] in MQ3.CAPSTONES or any(o["type"] in ("kill_boss", "fight")
                                                                     for o in q["objectives"]) else 1.0
        q["reward_exp"] = int(BM.XP * mult)
        q["reward_gold"] = int(BM.GOLD * mult)
        q["unique_item_defs"] = choice_rewards(q["quest_id"])
    OUT.write_text(json.dumps({"quests": qs}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    dd = json.loads(B.DROPS.read_text(encoding="utf-8"))
    for cre, iid, nm, desc, ch in rows:
        have = {r["item_id"]: r for r in dd["drops"].get(cre, [])}
        have[iid] = {"item_id": iid, "name": nm, "category": "quest", "description": desc, "chance": ch}
        dd["drops"][cre] = list(have.values())
    B.DROPS.write_text(json.dumps(dd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    fj = json.loads(BM.FIGHTS.read_text(encoding="utf-8"))
    fj["fights"] = {k: v for k, v in fj["fights"].items() if not k.startswith(PREFIX)}
    fj["fights"].update(MQ3.FIGHTS)
    BM.FIGHTS.write_text(json.dumps(fj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    fd = json.loads(B.FACTIONS.read_text(encoding="utf-8"))
    pay = collections.Counter()
    for f in fd["factions"].values():
        qr = f.get("quest_rep")
        if qr and "also" in qr:
            qr["also"] = [x for x in qr["also"] if not x.startswith(PREFIX)]
    for q in qs:
        fid = MQ3.FACTIONS[q["giver_npc_id"]]
        fd["factions"][fid]["quest_rep"].setdefault("also", []).append(q["quest_id"])
        pay[fid] += 1
    B.FACTIONS.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    kinds = collections.Counter(o["type"] for q in qs for o in q["objectives"])
    print(f"{len(qs)} quests, {sum(1 for q in qs if q.get('requires_quests'))} gated")
    print(f"  objectives {dict(kinds)}")
    print(f"  reputation {dict(pay)}")
    print(f"  fights {list(MQ3.FIGHTS)}; rewards on {list(REWARDS)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
