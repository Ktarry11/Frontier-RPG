#!/usr/bin/env python3
"""
Mulgore's Act 5 quests (tools/mulgore_act5_quests.py, docs/mulgore_act5_plan.md). Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_act5_quests.py

Holds Act 5 to every check Acts 1 to 3 pass (tools/build_mulgore_quests.mulgore_audit and the Shattered Reaches audit
it builds on), counted on Act 5's own quests (the three-per-giver cap is per act), plus:
  - the earlier acts' quest ids are known, so Act 5 can wait on them;
  - every Act 5 person stands where their map says, and has art;
  - both sides of the choice pay (REWARDS), and Sasha's page is a recipe.
Writes data/quests/mulgore_act5.json, its fights (quest_fights.json, mq5_*) and its reputation by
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
from tools import mulgore_act5_quests as MQ3  # noqa: E402

B = BM.B
OUT = ROOT / "data/quests/mulgore_act5.json"
EARLIER = [ROOT / "data/quests/mulgore_act1.json", ROOT / "data/quests/mulgore_act2.json",
           ROOT / "data/quests/mulgore_act3.json", ROOT / "data/quests/mulgore_act4.json"]
PREFIX = "mq5_"
B.MAPS = dict(B.MAPS)
B.MAPS[MQ3.BH] = ("tools.handbuilt_mulgore_bloodhoof", "START", ("The Bloodhoof Approach",))
B.MAPS[MQ3.NA] = ("tools.handbuilt_mulgore_narache", "START", ("Narache",))


def act3_audit(qs):
    bad = []
    earlier = {q["quest_id"] for p in EARLIER for q in json.loads(p.read_text(encoding="utf-8"))["quests"]}
    ids = {q["quest_id"] for q in qs}
    for q in qs:
        if not q["quest_id"].startswith(PREFIX):
            bad.append(f"{q['quest_id']}: Act 5 ids start {PREFIX}")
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
    for a, b in (("mq5_the_well_fire", "mq5_the_ledge_fire"),):
        for side in (a, b):
            if side not in REWARDS:
                bad.append(f"{side}: a side of the choice that pays nothing")
    return bad


#: BOTH SIDES OF THE CHOICE PAY (Kyle: "pits rares not showing is punishment"; "have them state in advance"), and so
#: does holding the door (the use path). The seal path's Sasha page is a recipe (RECIPES).
#: quest -> (item level, [(name, slot, kind, armour or weapon type, identity, flavour)])
REWARDS = {
    "mq5_the_well_fire": (68, [
        ("Winterhoof Hunting Spear", "main_hand", "weapon", "polearm", "strength_crit",
         "Carried out of the well by a hunter of a hundred and six."),
        ("Well-Keeper's Wrap", "chest", "armor", "leather", "nature",
         "Woven in the dark, three years' worth of evenings."),
        ("Elders' Ward-Bracers", "wrist", "armor", "mail", "healer",
         "The elders' marks are painted on the inside, where only you'll see them."),
        ("Kodo-Herder's Girdle", "waist", "armor", "plate", "tank_any",
         "Wide, plain and very hard to knock over."),
    ]),
    "mq5_the_ledge_fire": (68, [
        ("Bridge Crew's Rivet Gun", "ranged", "weapon", "gun", "hunter_precise",
         "Repurposed, and very loud. Dale says it's mostly safe."),
        ("Hi-Vis Field Coat", "chest", "armor", "mail", "storm",
         "Bright orange under the soot, stitched with somebody's company name."),
        ("Welder's Gauntlets", "hands", "armor", "plate", "strength",
         "Scorched at the fingertips and stiff as boards."),
        ("Plumber's Lucky Cap", "head", "armor", "cloth", "spirit_caster",
         "He wore it through the Integration, and he says it's the only reason he's alive."),
    ]),
    "mq5_hold_the_door": (68, [
        ("Doorwatch Halberd", "main_hand", "weapon", "polearm", "strength_crit",
         "The Conclave issues these to whoever stands at the door."),
        ("Threshold Ward-Robe", "chest", "armor", "cloth", "arcane",
         "It flickers when the door does."),
        ("Breachguard Leggings", "legs", "armor", "leather", "bear",
         "Scorched at the knees from standing too close."),
        ("Sunreach Door-Sentinel's Shield", "off_hand", "weapon", "shield", "sturdy_caster",
         "Set with a Sunreach ward, for a mage who stands in doorways."),
    ]),
}
REWARDS["mq5_sashas_seal_work"] = (68, [
    ("Sasha's Driving Hammer", "main_hand", "weapon", "mace_1h", "tank_any",
     "Not his, Mykola says. His is on its hook. This one's the spare he always meant to fix."),
    ("Seal-Crew Overalls", "legs", "armor", "mail", "hunter_precise",
     "Four hundred and twelve seals' worth of mud, washed out at last."),
    ("Liquidator's Ward-Gloves", "hands", "armor", "cloth", "healer",
     "Lined with the same ward he drew on the last page."),
    ("Spike-Setter's Vest", "chest", "armor", "leather", "agility",
     "Every pocket the right size for a spike."),
])
#: quest -> a recipe it teaches (world/quest_manager reward_recipe): Sasha's page, a ward for a shield
RECIPES = {"mq5_sashas_seal_work": "ench_shield_major_warding"}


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
        rid = "mq5_" + _re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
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

    from world.quest_dialogue_mulgore_act5 import QUEST_TOPICS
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
