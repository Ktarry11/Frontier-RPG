#!/usr/bin/env python3
"""
Mulgore's Act 7 quests (tools/mulgore_act7_quests.py, docs/mulgore_act7_plan.md). Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_act7_quests.py

Holds Act 7 to every check Acts 1 to 3 pass (tools/build_mulgore_quests.mulgore_audit and the Shattered Reaches audit
it builds on), counted on Act 7's own quests (the three-per-giver cap is per act), plus:
  - the earlier acts' quest ids are known, so Act 7 can wait on them;
  - every Act 7 person stands where their map says, and has art;
  - every side of both choices pays (REWARDS).
The Hornbreaker pays item level 70, as the Hearth-Taker did.
Writes data/quests/mulgore_act7.json, its fights (quest_fights.json, mq7_*) and its reputation by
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
from tools import mulgore_act7_quests as MQ3  # noqa: E402

B = BM.B
OUT = ROOT / "data/quests/mulgore_act7.json"
EARLIER = [ROOT / "data/quests/mulgore_act1.json", ROOT / "data/quests/mulgore_act2.json",
           ROOT / "data/quests/mulgore_act3.json", ROOT / "data/quests/mulgore_act4.json",
           ROOT / "data/quests/mulgore_act5.json", ROOT / "data/quests/mulgore_act6.json"]
PREFIX = "mq7_"
B.MAPS = dict(B.MAPS)
B.MAPS[MQ3.BH] = ("tools.handbuilt_mulgore_bloodhoof", "START", ("The Bloodhoof Approach",))
B.MAPS[MQ3.NO] = ("tools.handbuilt_mulgore_north", "START", ("The Fallen Bluff Approach",))


def act3_audit(qs):
    bad = []
    earlier = {q["quest_id"] for p in EARLIER for q in json.loads(p.read_text(encoding="utf-8"))["quests"]}
    ids = {q["quest_id"] for q in qs}
    for q in qs:
        if not q["quest_id"].startswith(PREFIX):
            bad.append(f"{q['quest_id']}: Act 7 ids start {PREFIX}")
        for r in q.get("requires_quests") or []:
            if r not in ids and r not in earlier:
                bad.append(f"{q['quest_id']}: waits on {r}, which no act defines")
    from tools import build_mulgore_people as P
    for nid in MQ3.FACTIONS:
        if nid not in P.AMBIENT:
            bad.append(f"{nid}: isn't one of Mulgore's people")
        elif nid not in P.APPEARS_AFTER:
            bad.append(f"{nid}: stands in the world before the story brings them")
        art = P.ART_OF.get(nid, nid)
        if nid in P.ART_OF and not (ROOT / "assets/npcs/leaders" / art / "down.png").exists():
            bad.append(f"{nid}: has no art")
    for a, b in (("mq7_the_old_road", "mq7_torvahs_path"),):
        for side in (a, b):
            if side not in REWARDS:
                bad.append(f"{side}: a side of the choice that pays nothing")
    return bad


#: BOTH SIDES OF THE CHOICE PAY an item level 68 pick of four (Kyle: "players are loot whores"), and the Hornbreaker
#: pays item level 70, as the Hearth-Taker did. quest -> (item level, [(name, slot, kind, type, identity, flavour)])
REWARDS = {
    "mq7_the_old_road": (68, [
        ("Column Drummer's Mace", "main_hand", "weapon", "mace_1h", "strength_crit",
         "The drum's long gone. The stick's been put to better use."),
        ("Front Rank Shield", "off_hand", "weapon", "shield", "shield_tank",
         "Scored by everything that ran at the drums."),
        ("Old Road Warboots", "feet", "armor", "mail", "storm",
         "Every step of the old road worn into the soles."),
        ("Quartermaster's Ledger-Wraps", "wrist", "armor", "cloth", "healer",
         "Drogga's spare cuffs, inked with supply counts."),
    ]),
    "mq7_torvahs_path": (68, [
        ("Path-Walker's Longbow", "ranged", "weapon", "bow", "hunter_precise",
         "Strung with Horn sinew, quiet on the draw."),
        ("Cliff-Shadow Jerkin", "chest", "armor", "leather", "agility",
         "Dyed the colour of the western cliffs."),
        ("Ridge-Runner's Greaves", "legs", "armor", "plate", "tank_any",
         "Lighter than they look, and they don't scrape on rock."),
        ("Old Camp Mantle", "shoulder", "armor", "cloth", "spirit_caster",
         "Torvah gave it to you without saying where he found it."),
    ]),
    "mq7_taking_the_foot": (70, [
        ("Hornbreaker's Counterweight", "main_hand", "weapon", "mace_2h", "strength",
         "A lift's iron counterweight on a chain. It took two grunts to carry it back to camp."),
        ("Unbroken Horn-Plate", "chest", "armor", "plate", "tank_any",
         "Grown from the broken horns on its back, and somehow whole again."),
        ("Splitjaw's Last Stand", "main_hand", "weapon", "axe_1h", "strength_crit",
         "Grenna planted it in the ground at the foot. Thrall says it's yours now."),
        ("Mantle of the Held Ground", "shoulder", "armor", "leather", "healer",
         "Worn by whoever held the foot when it mattered."),
    ]),
}
RECIPES = {}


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
        rid = "mq7_" + _re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
        d = C.author(rid, {"name": name, "output": o}, ident, flavour)
        r = budget_ratio(d)
        if r is not None and not 0.9 <= r <= 1.1:
            fit_to_curve(d)
        from tools.curve_pass import fix_armour
        fix_armour(d)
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
    for raid in json.loads((ROOT / "data/raids/raids.json").read_text(encoding="utf-8"))["raids"].values():
        if raid.get("part"):                            # the lift's three parts, off the last boss of each of the other raids
            rows.append((raid["bosses"][-1], raid["part"]["item"], raid["part"]["name"], raid["part"]["text"], 1.0))

    from world.quest_dialogue_mulgore_act7 import QUEST_TOPICS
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
        if q["quest_id"] in RECIPES:
            q["reward_recipe"] = RECIPES[q["quest_id"]]
    OUT.write_text(json.dumps({"quests": qs}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    dd = json.loads(B.DROPS.read_text(encoding="utf-8"))
    for cre, iid, nm, desc, ch in rows:
        have = {r["item_id"]: r for r in dd["drops"].get(cre, [])}
        have[iid] = {**have.get(iid, {}), "item_id": iid, "name": nm, "category": "quest", "description": desc, "chance": ch}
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
