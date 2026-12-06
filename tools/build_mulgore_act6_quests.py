#!/usr/bin/env python3
"""
Mulgore's Act 6 quests (tools/mulgore_act6_quests.py, docs/mulgore_act6_plan.md). Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_act6_quests.py

Holds Act 6 to every check Acts 1 to 3 pass (tools/build_mulgore_quests.mulgore_audit and the Shattered Reaches audit
it builds on), counted on Act 6's own quests (the three-per-giver cap is per act), plus:
  - the earlier acts' quest ids are known, so Act 6 can wait on them;
  - every Act 6 person stands where their map says, and has art;
  - every side of both choices pays (REWARDS).
Also writes the uniques both barter stalls sell (data/items/mulgore_rewards.json, tools/mulgore_act6_shelves.py).
Writes data/quests/mulgore_act6.json, its fights (quest_fights.json, mq6_*) and its reputation by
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
from tools import mulgore_act6_quests as MQ3  # noqa: E402

B = BM.B
OUT = ROOT / "data/quests/mulgore_act6.json"
EARLIER = [ROOT / "data/quests/mulgore_act1.json", ROOT / "data/quests/mulgore_act2.json",
           ROOT / "data/quests/mulgore_act3.json", ROOT / "data/quests/mulgore_act4.json",
           ROOT / "data/quests/mulgore_act5.json"]
PREFIX = "mq6_"
B.MAPS = dict(B.MAPS)
B.MAPS[MQ3.BH] = ("tools.handbuilt_mulgore_bloodhoof", "START", ("The Bloodhoof Approach",))
B.MAPS[MQ3.WE] = ("tools.handbuilt_mulgore_west", "START", ("Western Mulgore",))
B.MAPS[MQ3.VM] = ("tools.handbuilt_mulgore_venture_mine", "START", None)      # reachability only: nothing spawns


def act3_audit(qs):
    bad = []
    earlier = {q["quest_id"] for p in EARLIER for q in json.loads(p.read_text(encoding="utf-8"))["quests"]}
    ids = {q["quest_id"] for q in qs}
    for q in qs:
        if not q["quest_id"].startswith(PREFIX):
            bad.append(f"{q['quest_id']}: Act 6 ids start {PREFIX}")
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
    for a, b in (("mq6_spare_gazzik", "mq6_kill_gazzik"), ("mq6_hand_over_the_heart", "mq6_bury_the_heart")):
        for side in (a, b):
            if side not in REWARDS:
                bad.append(f"{side}: a side of the choice that pays nothing")
    return bad


#: EVERY SIDE OF BOTH CHOICES PAYS (Kyle: "keep in mind players are loot whores"; "have them state in advance"), an item
#: level 68 pick of four each. quest -> (item level, [(name, slot, kind, armour or weapon type, identity, flavour)])
REWARDS = {
    "mq6_spare_gazzik": (68, [
        ("Gazzik's Spare Knife", "main_hand", "weapon", "dagger", "rogue_crit",
         "The one he didn't keep under the desk."),
        ("Barricade Warden's Helm", "head", "armor", "plate", "tank_any",
         "Worn by whoever stood at the slit in the barricade. Nobody got past them."),
        ("Scrap-Silk Robe", "chest", "armor", "cloth", "fire",
         "Woven from salvaged fuse cord. It smells faintly of blasting powder."),
        ("Payroll Mail Leggings", "legs", "armor", "mail", "hunter_precise",
         "Rings cut from old coin, every one of them counted."),
    ]),
    "mq6_kill_gazzik": (68, [
        ("Joost's Survey Hammer", "main_hand", "weapon", "mace_1h", "healer",
         "A geologist's hammer, worn smooth at the grip, with JV scratched into the head."),
        ("Side Drift Jerkin", "chest", "armor", "leather", "agility",
         "Patched at the elbows from three years of crawling the low tunnels."),
        ("Ledger-Burner's Gloves", "hands", "armor", "cloth", "shadow",
         "Scorched at the fingertips. Ines burned the ledger in the mine's cookfire, page by page."),
        ("Fourteen's Girdle", "waist", "armor", "plate", "strength_crit",
         "Forged on the way home, in a hurry, by people who could finally leave."),
    ]),
    "mq6_hand_over_the_heart": (68, [
        ("Heartfire Staff", "main_hand", "weapon", "staff", "arcane",
         "A sliver of the heart is set in its head, warm and very slightly beating."),
        ("Doorwarden's Vestments", "chest", "armor", "cloth", "healer",
         "Worn by the Conclave's door-wardens, cut gold and red to match the flame."),
        ("Conclave Ranger's Spaulders", "shoulder", "armor", "leather", "hunter_crit",
         "The Conclave's sigil, worked in thread that glows when the door does."),
        ("Brightened Bulwark", "off_hand", "weapon", "shield", "shield_tank",
         "Polished so bright that the door's light comes off it like a second sun."),
    ]),
    "mq6_bury_the_heart": (68, [
        ("Seal-Driver's Maul", "main_hand", "weapon", "mace_2h", "strength",
         "Mykola's spare, the one he says Sasha would have wanted you to have."),
        ("Liquidator's Stake-Belt", "waist", "armor", "mail", "storm",
         "Loops for eight seal stakes, and room for a ninth if the ground's bad."),
        ("Rimwatch Hood", "head", "armor", "leather", "bear",
         "Worn by whoever sits up on the rim at night, listening for anything beating."),
        ("Ward-Stitched Mantle", "shoulder", "armor", "cloth", "sturdy_caster",
         "Sasha's last ward, stitched round the collar by his crew."),
    ]),
}
RECIPES = {}
#: the kill path's keepsake (tools/build_collection.py): Joost's lamp, from the miners
KEEPSAKE = "mq6_kill_gazzik"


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
        rid = "mq6_" + _re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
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


def write_shelf_uniques():
    """The uniques both barter stalls sell (tools/mulgore_act6_shelves.py), as data/items/mulgore_rewards.json, which
    world/vendor_stock.make_unique reads alongside the other hand-made items."""
    from tools import mulgore_act6_shelves as S
    import build_crafted_gear as C
    from entities.item_budget import budget_ratio, fit_to_curve
    from tools.curve_pass import fix_armour
    from tools.reward_icons import unclash
    items = {}
    for uid, (name, slot, kind, typ, ident, flavour) in list(S.GAZZIK_UNIQUES.items()) + list(S.INES_UNIQUES.items()):
        o = {"kind": kind, "slot": slot, "item_level": 68, "rarity": "rare", "stat_template": C.IDENTITIES[ident][1]}
        if kind == "weapon":
            o["weapon_type"] = typ
            ident = C.weapon_identity(typ, ident)
        else:
            o["armor_type"] = typ
        d = C.author(uid, {"name": name, "output": o}, ident, flavour)
        r = budget_ratio(d)
        if r is not None and not 0.9 <= r <= 1.1:
            fit_to_curve(d)
        fix_armour(d)
        bad = C.audit_item("quest", uid, d)
        assert not bad, bad
        d["required_level"] = 60
        d["flavor_text"] = flavour
        unclash(d)
        items[uid] = d
    out = ROOT / "data/items/mulgore_rewards.json"
    out.write_text(json.dumps({"_notes": "Mulgore Act 6's barter stalls (tools/mulgore_act6_shelves.py), written by "
                                         "tools/build_mulgore_act6_quests.py", "items": items},
                              indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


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

    from world.quest_dialogue_mulgore_act6 import QUEST_TOPICS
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
    write_shelf_uniques()
    qi = ROOT / "data/items/quest_item_icons.json"
    qd = json.loads(qi.read_text(encoding="utf-8"))
    qd["icons"]["mq6_gazziks_ledger"] = "gazziks_ledger"
    qi.write_text(json.dumps(qd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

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
