#!/usr/bin/env python3
"""The Unclaimed: Desolace's faction, its quartermaster at Freewater, its shelf, supply and tabard. Idempotent.

    PYTHONPATH=. python3 tools/build_unclaimed_shelf.py

Kyle, 20 Dec 2026: one new faction for Desolace, led by centaur who quit the clan war and live alongside tauren and
trolls, with rep from fighting all four clans' warbands (claude/desolace_brief.md). Who they are, their leader, their
lore and where their standing comes from are in data/factions/factions.json (the quest builder, tools/build_desolace_
quests.py, writes the quests that pay them; the clans' warriors pay by the kill; Maraudon's bosses by the dungeon).

The shelf is the TBC shelf like every faction's, built on Moonglade's shelf code (tools/build_moonglade.shelves and
write_factions), the same way tools/build_aetherians_shelf.py is: friendly Freewater's own draught, honored a neck piece
and a pattern, revered six blues and a pattern, exalted three epics and two recipes. A direction, never a cage: riders,
shamans and the hunters of the grey, leather and mail leaning, and it still serves tanks, healers, casters and fighters.

THE QUARTERMASTER is Quartermaster Sahkoa, a tauren from Mulgore who walked to Freewater and stayed. She gives and
takes no quests, so she can move; she stands at the bottom of the camp by the spring's outflow.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_moonglade as BM  # noqa: E402
import build_feathermoon_sentinels as SEN  # noqa: E402

FID = "the_unclaimed"
QM_ID = "dm_unclaimed_quartermaster"
QM_AT = (76, 74)                 # Freewater, below the spring (walkable, checked against the Middle's layout)
QM = {FID: QM_ID}
HONORED = {FID: [("unc_freewater_cord", "Freewater Cord", "neck", "armor", None, "mender", 34,
                  "A cord of plaited kodo hair with one smooth stone from the spring on it. Mother Ehrene ties one "
                  "round the neck of everyone who stays a season.")]}
REVERED = {FID: [
    ("unc_deserters_riding_jerkin", "Deserter's Riding Jerkin", "chest", "armor", "leather", "agility", 58,
     "Cut down from a clan rider's coat with the war marks picked out of it. You can still see where they were."),
    ("unc_spring_keepers_wraps", "Spring-Keeper's Wraps", "legs", "armor", "cloth", "spirit_healer", 54,
     "Woven for the ones who carry water out to the clans' wounded at night. They never seem to get wet."),
    ("unc_unraised_guard", "Kadesh's Unraised Guard", "shoulder", "armor", "plate", "bulwark", 56,
     "Heavy plate the guard at Freewater wears for standing still in, which he says is harder than fighting."),
    ("unc_moot_cowl", "Cowl of the Moot", "head", "armor", "mail", "mail_caster", 52,
     "Made for the moot Varekh wants to call, the four clans at one fire. Nobody's worn it to one yet."),
    ("unc_unpainted_grips", "Unpainted Grips", "hands", "armor", "mail", "hunter", 50,
     "A rider's gloves with no clan paint on the knuckles, the first thing anybody takes off when they reach the spring."),
    ("unc_brakhuns_iron_band", "Brakhun's Iron Band", "ring", "armor", None, "strength_crit", 48,
     "Brakhun's best iron, which is to say it's very slightly crooked. Everyone at Freewater wears one anyway."),
]}
EXALTED = {FID: [
    ("unc_the_spear_left_standing", "The Spear Left Standing", "main_hand", "weapon", "polearm", "agility", 300,
     "A Kolkar war spear with crystal set in the blade. It was left at the spring with its point in the ground, "
     "which is how centaur say they're ready to talk."),
    ("unc_ehrenes_waterstaff", "Ehrene's Waterstaff", "main_hand", "weapon", "staff", "high_healer", 300,
     "The staff Mother Ehrene carries the skins on, worn smooth where her hands go. She made another one when she "
     "gave this one away."),
    ("unc_hammer_of_no_khan", "Hammer of No Khan", "main_hand", "weapon", "mace_1h", "strength_crit", 300,
     "Brakhun beat this out of a Magram war-axe and a Gelkis spearhead, both of them taken from riders who stopped "
     "at the spring and didn't go back."),
]}
#: (id, trade, name, slot, kind, type, identity, flavour, icon): the icon is the pack's, for no crafted epic shares one
EXALTED_RECIPES = {FID: [
    ("rep_unc_riders_leggings", "leatherworking", "Unclaimed Rider's Leggings", "legs", "armor", "leather",
     "agility", "Kodo leather cut the way the clans cut it, with every clan's mark left off.",
     "gear_wow_legs_leather_18"),
    ("rep_unc_freewater_ironhelm", "blacksmithing", "Freewater Ironhelm", "head", "armor", "plate", "tank",
     "Brakhun's own pattern, the one he got right in the end. It sits square, and it doesn't bend.",
     "gear_wow_head_123"),
]}
#: (id, trade, name, slot, kind, type, identity, flavour, icon, tier): the patterns before exalted, blue
SHELF_PATTERNS = {FID: [
    ("rep_unc_springwoven_sash", "tailoring", "Springwoven Sash", "waist", "armor", "cloth", "healer",
     "Woven from thread soaked in the spring overnight, the way the Unclaimed's menders like it.",
     "gear_epic_waist_cloth_1", "honored"),
    ("rep_unc_dustcoat_boots", "leatherworking", "Dustcoat Riding Boots", "feet", "armor", "leather", "agility",
     "Hyena hide with the dust left in the grain, soft enough that a clan scout won't hear you coming.",
     "gear_wow_feet_desecrated_leatherboots", "revered"),
]}
CONSUMABLES = {FID: ("elixirs", {
    "consumable_id": "unc_freewater_draught", "name": "Freewater Draught", "consumable_type": "elixir",
    "description": ("Water from Freewater's spring with a crushed leaf of grey sage in it, the way the Unclaimed drink "
                    "it before a long ride. +20 Stamina for 30 minutes. Guardian elixir: one at a time."),
    "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 35,
    "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 4000, "sell_price": 60, "buff_category": "guardian",
    "stat_bonuses": {"stamina": 20},
})}
HONORED_SUPPLIES = {FID: ["flask_mending"]}
EPIC_ICONS = {}
COLOURS = ((176, 166, 146), (58, 112, 160))      # the grey of the waste and the blue of the spring, for the tabard

QM_RECORD = {
    "vendor_id": QM_ID, "name": "Quartermaster Sahkoa", "zone": "desolace_middle", "x": QM_AT[0], "y": QM_AT[1],
    "tile_sprite": "npc", "buys_from_player": True, "faction": "neutral", "gear_level": 37, "sells_gear": True,
    "race": "tauren", "gender": "female", "appearance_variant": 5, "facing": "down",
    "greeting": ("I walked here from Mulgore with a pack of everything I owned, and I gave it to the camp the day I "
                 "arrived. Now I keep what the camp has. Earn the spring's trust and I'll share it with you."),
    "sells": ["meal_saltback_roast", "drink_deepwell_cordial", "healing_potion_masterwork", "mana_potion_masterwork"],
}


def faction_base():
    fd = json.loads((ROOT / "data/factions/factions.json").read_text(encoding="utf-8"))
    rec = copy.deepcopy(fd["factions"][FID])
    rec.pop("rewards", None)
    return rec


def real_ingredients():
    for name in ("EXALTED_RECIPES", "SHELF_PATTERNS"):
        setattr(SEN, name, {SEN.FID: globals()[name][FID]})
    return SEN.real_ingredients()


def tabard_colours():
    p = ROOT / "tools/build_tabards.py"
    s = p.read_text(encoding="utf-8")
    if f'"{FID}"' in s:
        return
    a = '    "aetherians": ((235, 235, 245), (205, 160, 50)),\n'
    assert a in s
    p.write_text(s.replace(a, a + f'    "{FID}": {COLOURS!r},\n'), encoding="utf-8")


def quartermaster():
    p = ROOT / "data/npcs/vendors.json"
    t = p.read_text(encoding="utf-8")
    d = json.loads(t)
    vs = d["vendors"] if isinstance(d, dict) else d
    have = {v.get("vendor_id"): i for i, v in enumerate(vs)}
    rec = dict(QM_RECORD)
    if QM_ID in have:
        old = vs[have[QM_ID]]
        rec["sells"] = old.get("sells") or rec["sells"]
        vs[have[QM_ID]] = {**old, **{k: v for k, v in rec.items() if k != "sells"}, "sells": rec["sells"]}
    else:
        vs.append(rec)
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + ("\n" if t.endswith("\n") else ""), encoding="utf-8")


def main():
    quartermaster()
    BM.FACTIONS = {FID: faction_base()}
    for name in ("QM", "HONORED", "REVERED", "EXALTED", "EXALTED_RECIPES", "SHELF_PATTERNS", "CONSUMABLES",
                 "HONORED_SUPPLIES"):
        setattr(BM, name, copy.deepcopy(globals()[name]))
    BM.EPIC_ICONS = dict(EPIC_ICONS)
    BM.OLD_NAMES = []
    bad = []
    cd, fr, picks, docs = BM.shelves(bad)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    fd = BM.load("data/factions/factions.json")
    BM.write_factions(fd)
    fd["factions"][FID]["rewards"]["_comment"] = [
        "Gates, not a displayed ladder (the faction panel stays information only).",
        "TBC-style shelf (tools/build_unclaimed_shelf.py, 20 Dec 2026): friendly the Freewater Draught, honored a "
        "neck piece and a pattern, revered six blues and a pattern, exalted three epics and two recipes."]
    BM.save("data/factions/factions.json", fd)
    BM.save("data/items/faction_rewards.json", fr)
    BM.save("data/items/crafted_icons.json", picks)
    BM.save("data/consumables/consumable_types.json", cd)
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    swapped = real_ingredients()
    tabard_colours()
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/build_tabards.py"), "--write"], check=True,
                   stdout=subprocess.DEVNULL)
    # the shoulder and leg scrolls on the shelf (tools/faction_enchants.py DESIGNS), and every piece onto the curve
    subprocess.run([sys.executable, str(ROOT / "tools/faction_enchants.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"The Unclaimed: 7 blues, 3 epics, 2 recipes, 2 patterns, a supply, a tabard and a quartermaster; "
          f"{swapped} patterns on their real ingredients")
    return 0


if __name__ == "__main__":
    sys.exit(main())
