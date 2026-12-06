#!/usr/bin/env python3
"""
Mulgore's Act 3 quests (tools/mulgore_act3_quests.py, docs/mulgore_act3_plan.md). Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_act3_quests.py

Holds Act 3 to every check Acts 1 and 2 pass (tools/build_mulgore_quests.mulgore_audit and the Shattered Reaches audit
it builds on), counted on Act 3's own quests (the three-per-giver cap is per act), plus:
  - Acts 1 and 2's quest ids are known, so Act 3 can wait on them;
  - every Act 3 person stands where their map says, and has art;
  - both sides of each choice pay (REWARDS), and so do the boss fight and the last Horn quest.
Writes data/quests/mulgore_act3.json, its quest drops, its fights (quest_fights.json, mq3_*) and its reputation by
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
from tools import mulgore_act3_quests as MQ3  # noqa: E402

B = BM.B
OUT = ROOT / "data/quests/mulgore_act3.json"
EARLIER = [ROOT / "data/quests/mulgore_act1.json", ROOT / "data/quests/mulgore_act2.json"]
PREFIX = "mq3_"
B.MAPS = dict(B.MAPS)
B.MAPS[MQ3.NA] = ("tools.handbuilt_mulgore_narache", "START", ("Narache",))
B.MAPS[MQ3.CAVE] = ("tools.handbuilt_mulgore_survivors_cave", "START", None)      # reachability only: nothing spawns


def act3_audit(qs):
    bad = []
    earlier = {q["quest_id"] for p in EARLIER for q in json.loads(p.read_text(encoding="utf-8"))["quests"]}
    ids = {q["quest_id"] for q in qs}
    for q in qs:
        if not q["quest_id"].startswith(PREFIX):
            bad.append(f"{q['quest_id']}: Act 3 ids start {PREFIX}")
        for r in q.get("requires_quests") or []:
            if r not in ids and r not in earlier:
                bad.append(f"{q['quest_id']}: waits on {r}, which no act defines")
    from tools import build_mulgore_people as P
    from tools import handbuilt_eclipsed_taurajo as ET
    from tools import handbuilt_mulgore_survivors_cave as SC
    for nid in (MQ3.RUTH, MQ3.DEV, MQ3.JOEL):
        if nid not in SC.NPC_POSITIONS:
            bad.append(f"{nid}: has no place in the cave")
    for nid in (MQ3.JOEL_AT_CAMP,):
        if nid not in ET.NPC_POSITIONS:
            bad.append(f"{nid}: has no place in the camp")
        if nid not in P.APPEARS_AFTER:
            bad.append(f"{nid}: stands in camp before the story brings them")
    for nid in (MQ3.RUTH, MQ3.DEV, MQ3.JOEL, "na_augie", "na_noor"):
        if not (ROOT / "assets/npcs/leaders" / nid / "down.png").exists():
            bad.append(f"{nid}: has no art")
    for a, b in (("mq3_take_joel", "mq3_leave_joel"), ("mq3_use_it", "mq3_seal_it")):
        for side in (a, b):
            if side not in REWARDS:
                bad.append(f"{side}: a side of a choice that pays nothing")
    return bad


#: BOTH SIDES OF EACH CHOICE PAY (Kyle, 5 Dec 2026: "pits rares not showing is punishment. keep in mind players are loot
#: whores", and "have them state in advance or hint at it"), and so do the act's boss fight and the last Horn quest
#: (docs/mulgore_act3_plan.md, How it plays). Each is a pick of four, one for every kind of player, spread across the
#: armour types and the odder weapons (ways of working: all thirty classes, "don't neglect people").
#: quest -> (item level, [(name, slot, kind, armour or weapon type, identity, flavour)])
REWARDS = {
    "mq3_take_joel": (68, [
        ("Joel's Hostel Jacket", "chest", "armor", "cloth", "spirit_caster",
         "Far too thin for Mulgore. He gave it to you anyway, and he wouldn't take it back."),
        ("Wristwraps of the Walked-Out", "wrist", "armor", "leather", "agility",
         "Rory gives these to anyone who brings somebody out who can still walk."),
        ("Pale Flame Pilgrim's Boots", "feet", "armor", "mail", "healer",
         "Made for a long walk back to the fire, by somebody who'd done it."),
        ("Bertrand's Spare Mantle", "shoulder", "armor", "plate", "crusader",
         "Brother Bertrand keeps a spare of everything, for whoever turns up next."),
    ]),
    "mq3_leave_joel": (68, [
        ("Register-Keeper's Gloves", "hands", "armor", "cloth", "caster_crit",
         "There's chalk in the seams that won't brush out."),
        ("Cord of the Second Column", "waist", "armor", "mail", "storm",
         "Ruth tied a knot in it for every mark. She wouldn't say which column they were from."),
        ("Cave-Warmed Spaulders", "shoulder", "armor", "plate", "plate_healer",
         "They were warm when she took them off the hook, and they've stayed warm."),
        ("Ladle of the Long Supper", "main_hand", "weapon", "mace_1h", "bruiser",
         "It's stirred the pot every night for three years, and it's very well balanced."),
    ]),
    "mq3_use_it": (68, [
        ("Anchor-Set Circlet", "head", "armor", "cloth", "arcane",
         "Set with a chip of Caelith's crystal. It hums when the pit does."),
        ("Riftfed Hide Leggings", "legs", "armor", "leather", "bear",
         "Tanned over the anchor while it drank. They've been stiff and warm ever since."),
        ("Conclave Tapline Gauntlets", "hands", "armor", "mail", "hunter",
         "The Conclave issues these to whoever holds the door when something comes through."),
        ("Doorward Aegis", "off_hand", "weapon", "shield", "sturdy_caster",
         "A Sunreach ward set in a shield, for a mage who expects to be standing in a doorway."),
    ]),
    "mq3_seal_it": (68, [
        ("Seal-Spike Bracers", "wrist", "armor", "plate", "strength",
         "Cut from the spikes left over when the seal held. Bondar says there's always one too many."),
        ("Liquidator's Field Coat", "chest", "armor", "leather", "rogue_crit",
         "Lead in the lining, and pockets for every instrument Halyna's ever handed out."),
        ("Kharkiv Watch Cap", "head", "armor", "cloth", "healer",
         "Sasha's crew all wear one. His is an hour ahead of everybody else's, somehow."),
        ("Sealing Crew's Hammer", "main_hand", "weapon", "mace_1h", "tank_weapon",
         "The hammer that drove the last spike. It still rings if you tap it on stone."),
    ]),
    "mq3_the_midwife_of_hooks": (70, [
        ("The Midwife's Delivering Hook", "main_hand", "weapon", "fist_weapon", "assassin",
         "Shaped for drawing things up out of the ground, and very good at it."),
        ("Cord of the Last Delivery", "waist", "armor", "cloth", "shadow",
         "Knotted from what she wore. Nothing climbed out of the pit after you took it."),
        ("Pitborn Hide Jerkin", "chest", "armor", "mail", "healer",
         "Stitched from the pit's floor, which was softer than it should have been."),
        ("Hookwright's Iron Apron", "legs", "armor", "plate", "tank",
         "Heavy, scarred and hooked at the hem. It turns blades the way it turned everything else."),
    ]),
    "mq3_the_longhouse": (68, [
        ("Gloomwalker Ritual Wraps", "hands", "armor", "leather", "nature",
         "Torvah handed them over without looking at them. They were made for small hands, once."),
        ("Horn-Sworn Greaves", "feet", "armor", "plate", "strength_hit",
         "The Horn's mark is burned into the heel, where a brave would see it when he kicked off."),
        ("Mesa Runner's Longbow", "ranged", "weapon", "bow", "hunter_precise",
         "Narache's young braves learned the bow on the practice ground. This one waited for them."),
        ("Stave of the Old Camp", "main_hand", "weapon", "staff", "spirit_healer",
         "Cut from the longhouse's ridgepole, which was the only thing in it the fire didn't want."),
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
        rid = "mq3_" + _re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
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

    from world.quest_dialogue_mulgore_act3 import QUEST_TOPICS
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
