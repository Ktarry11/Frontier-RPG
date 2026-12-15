#!/usr/bin/env python3
"""The Stormbelt's creatures, rares, the two caves' bosses, encounter tables, loot, gathering and fishing (29-33).
Idempotent.

    PYTHONPATH=. python3 tools/build_stormbelt_content.py [--dry]

Project doc claude/caelora_24_48_brief.md. Kyle, 15 Dec 2026: "Endless thunderstorm". The Ascendancy has started the
Kharad's old storm-engine under the Eye, the Thunderwell, and every bolt it pulls down charges crystal for the
Admiralty's warships. So half of what's out here is the storm itself (squalls, sparks, things the lightning woke up in
the glass) and half is the Ascendancy's: the press-gangs that run the mines and the constructs that haul for them. The
rest is what lives in a storm that never stops: eels, harpies, rocs and thunderbirds.

    THE STORMBELT (29-33)
      The Breakwater         where the storm starts: gulls, shore eels, the first squalls        rare: Old Brine-Coil
      The Glass Fields       the fused sand: glass crawlers, glassborn, charged boars           rare: The Glassblower
      The Drowned Terraces   pools and spillways: terrace eels, pool squalls, drowned harpies   rare: The Poolmother
      The Press Yards        the Ascendancy's mines: enforcers, overseers, hauler constructs    rare: Yardboss Merrit Hale
      The Rod Forest         the Kharad's lightning towers: rod-struck, thunderbirds, sparks    rare: Crackle-Crest
      The Eyewall            the storm at its worst: rocs, gale furies, eyewall harpies      rare: The Eyewall Matriarch
      The Eye                calm and dry: the Ascendancy's sentinels and storm-callers
      Strikeglass Hollow (cave, 31)                                                             boss: The Fulgurite
      The Flooded Adit (cave, 32-33), the Stormbelt's story cave                                boss: Overseer Kalla Venn

SPRITES: meant sb_* art (the SB1 sheet, claude/stormbelt_art_prompts.md) with stand-ins from the sky, the Aetherians
and the coast until it lands. The gull, the eels, the thunderbird, the roc, the eyewall harpy, the Eye's sentinels and
the storm-callers keep the art they have: it's already what they are.

THE NUMBERS are the route's: rares at x1.8, the Fulgurite x2.3, Kalla Venn x2.5; ONE item per kill from four, item level
the creature's level + 3 (+ 2 for the Hollow, + 3 for the Adit).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit  # noqa
from tools.build_return_voyage_content import dmg, dot  # noqa: E402
from tools.build_plaguelands_dungeons_content import stun_hit, heal  # noqa: E402
from tools.build_white_expanse_content import build_loot, fishing  # noqa: E402

RARE_LOOT = ROOT / "data/loot/stormbelt_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/stormbelt_cave_boss_loot.json"
SB = "The Stormbelt"
GLASS, ADIT = "Strikeglass Hollow", "The Flooded Adit"

#: name -> (template, lo, hi, rare/boss multiplier or None, art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Breakwater (29): where the storm starts
    "Breakwater Gull":          ("beast_fast", 29, 30, None, "cs_stormcrest_gull", "cs_stormcrest_gull", "beast",
                                 "physical", ["Hooked Beak", "Dive Out of the Rain", "Pecked Raw"]),
    "Breakwater Eel":           ("beast_fast", 29, 30, None, "eel_electric_1", "eel_electric_1", "beast",
                                 "nature", ["Shocking Bite", "Coil Round the Ankle", "Jolted"]),
    "Breakwater Squall":        ("elemental_caster", 29, 30, None, "sb_squall", "sk_storm_elemental", "caster",
                                 "nature", ["Sheet of Rain", "Gust Off the Sea", "Soaked Through"]),
    # ---- the Glass Fields (30): sand the lightning fused
    "Glass-Back Crawler":       ("beast_large", 30, 31, None, "sb_glass_crawler", "sk_rift_crawler", "bruiser",
                                 "physical", ["Fused Mandibles", "Burrow Under the Glass", "Cut on the Shell"]),
    "Glassborn":                ("elemental_bruiser", 30, 31, None, "sb_glassborn", "sk_crystal_elemental", "bruiser",
                                 "nature", ["Fulgurite Fist", "Shed Splinters", "Charged Glass"]),
    "Charged Boar":             ("beast_large", 30, 31, None, "sb_charged_boar", "sk_crystal_boar", "bruiser",
                                 "nature", ["Sparking Tusks", "Bristling Charge", "Static Shock"]),
    # ---- the Drowned Terraces (31-32): pools and spillways
    "Terrace Eel":              ("beast_fast", 31, 32, None, "eel_electric_2", "eel_electric_2", "beast",
                                 "nature", ["Shocking Bite", "Out of the Spillway", "Jolted"]),
    "Pool Squall":              ("elemental_caster", 31, 32, None, "sb_squall", "sk_storm_elemental", "caster",
                                 "nature", ["Downpour", "Burst the Pool", "Soaked Through"]),
    "Drowned-Feather Harpy":    ("humanoid_caster", 31, 32, None, "sb_drowned_harpy", "cs_storm_harpy", "caster",
                                 "nature", ["Raking Talons", "Shriek in the Rain", "Deafened"]),
    # ---- the Press Yards (31): the Ascendancy's crystal mines
    "Press Yard Enforcer":      ("humanoid_warrior", 31, 32, None, "sb_yard_enforcer", "ae_legionary", "warrior",
                                 "physical", ["Shock Baton", "Back to Work", "Dazed"]),
    "Press Yard Overseer":            ("humanoid_caster", 31, 32, None, "sb_yard_overseer", "ae_officer", "caster",
                                 "nature", ["Crackling Lash", "Quota Shock", "Shaken"]),
    "Ore-Hauler Construct":     ("elemental_bruiser", 31, 32, None, "sb_hauler_construct", "ae_scout_construct",
                                 "bruiser", "physical", ["Hauling Arm", "Dump the Load", "Pinned Under Ore"]),
    # ---- the Rod Forest (32): the Kharad's old lightning towers
    "Rod-Struck Elemental":     ("elemental_bruiser", 32, 33, None, "sb_rod_struck", "sk_lightning_elemental",
                                 "bruiser", "nature", ["Grounding Fist", "Arc Between the Rods", "Static Shock"]),
    "Rod Forest Thunderbird":   ("beast_fast", 32, 33, None, "sk_thunderbird", "sk_thunderbird", "beast",
                                 "nature", ["Charged Talons", "Thunderclap Wings", "Deafened"]),
    "Rod Sprite":               ("elemental_caster", 32, 33, None, "sb_rod_sprite", "cs_storm_imp", "caster",
                                 "nature", ["Spark Toss", "Leap Rod to Rod", "Jolted"]),
    # ---- the Eyewall (32-33): the storm at its worst
    "Eyewall Roc":              ("beast_large", 32, 33, None, "cs_storm_roc", "cs_storm_roc", "bruiser",
                                 "physical", ["Storm-Hooked Beak", "Buffet of Wings", "Knocked Flat"]),
    "Gale Fury":                ("elemental_caster", 32, 33, None, "sb_gale_fury", "sk_gale_elemental", "caster",
                                 "nature", ["Shearing Wind", "Wall of Rain", "Off Balance"]),
    "Eyewall Harpy":         ("humanoid_caster", 32, 33, None, "cs_stormreach_harpy", "cs_stormreach_harpy",
                                 "caster", "nature", ["Raking Talons", "Ride the Gust", "Deafened"]),
    # ---- the Eye (33): calm and dry, the Ascendancy's own
    "Eye Sentinel":             ("humanoid_warrior", 33, 33, None, "ae_sentinel", "ae_sentinel", "warrior",
                                 "physical", ["Storm-Halberd", "Hold the Calm", "Pinned"]),
    "Storm-Caller of the Eye":  ("humanoid_caster", 33, 33, None, "ae_storm_caller", "ae_storm_caller", "caster",
                                 "nature", ["Called Bolt", "Draw the Storm", "Static Shock"]),
    # ---- the rares
    "Old Brine-Coil":           ("beast_large", 30, 30, 1.8, "sb_rare_brine_coil", "eel_electric_2", "rare",
                                 "nature", ["Crushing Coil", "Discharge", "Jolted", "The Whole Shore Lights Up"]),
    "The Glassblower":          ("elemental_bruiser", 31, 31, 1.8, "sb_rare_glassblower", "sk_crystal_elemental",
                                 "rare", "fire", ["Molten Glass Fist", "Blow a Bubble", "Fused", "Glass Rain"]),
    "The Poolmother":           ("elemental_caster", 31, 31, 1.8, "sb_rare_poolmother", "sk_storm_elemental",
                                 "rare", "nature", ["Rising Water", "Spill the Terraces", "Soaked Through",
                                                    "Every Pool at Once"]),
    "Yardboss Merrit Hale":     ("humanoid_warrior", 32, 32, 1.8, "sb_rare_merrit_hale", "ae_officer", "rare",
                                 "physical", ["Charged Cudgel", "Make an Example", "Dazed", "Nobody Leaves the Yard"]),
    "Crackle-Crest":            ("beast_fast", 32, 32, 1.8, "sb_rare_crackle_crest", "sk_thunderbird", "rare",
                                 "nature", ["Lightning Talons", "Strike from the Rod", "Static Shock",
                                            "Bring Down the Bolt"]),
    "The Eyewall Matriarch":    ("beast_large", 33, 33, 1.8, "sb_rare_eyewall_matriarch", "cs_storm_roc", "rare",
                                 "physical", ["Storm-Hooked Beak", "Hurricane Wings", "Knocked Flat",
                                              "Into the Eyewall"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_stormbelt_caves
GLASS_ROSTER = {
    "Strikeglass Shardling":    ("elemental_bruiser", 31, 31, None, "sb_glassborn", "sk_crystal_elemental", "bruiser",
                                 "nature", ["Fulgurite Fist", "Shed Splinters", "Charged Glass"]),
    "Hollow Spark":             ("elemental_caster", 31, 31, None, "sb_rod_sprite", "cs_storm_imp", "caster",
                                 "nature", ["Spark Toss", "Skitter Along the Glass", "Jolted"]),
    "Pocket Crawler":           ("beast_large", 31, 31, None, "sb_glass_crawler", "sk_rift_crawler", "bruiser",
                                 "physical", ["Fused Mandibles", "Out of the Pocket", "Cut on the Shell"]),
    "The Fulgurite":            ("elemental_bruiser", 31, 31, 2.3, "sb_boss_fulgurite", "sk_lightning_elemental",
                                 "boss", "nature", ["Branching Glass", "Strike Twice", "Frozen in Glass",
                                                    "The Bolt Lands Again"]),
}
ADIT_ROSTER = {
    "Adit Enforcer":            ("humanoid_warrior", 32, 33, None, "sb_yard_enforcer", "ae_legionary", "warrior",
                                 "physical", ["Shock Baton", "Down the Incline", "Dazed"]),
    "Flooded-Shaft Eel":        ("beast_fast", 32, 33, None, "eel_electric_1", "eel_electric_1", "beast",
                                 "nature", ["Shocking Bite", "Up Out of the Sump", "Jolted"]),
    "Pump Construct":           ("elemental_bruiser", 32, 33, None, "sb_pump_construct", "ae_repair_drone", "bruiser",
                                 "physical", ["Piston Arm", "Blow the Valve", "Scalded"]),
    "Adit Shift-Boss":          ("humanoid_caster", 32, 33, None, "sb_yard_overseer", "ae_officer", "caster",
                                 "nature", ["Crackling Lash", "Double the Shift", "Shaken"]),
    "Overseer Kalla Venn":      ("humanoid_caster", 33, 33, 2.5, "sb_boss_kalla_venn", "ae_high_commander", "boss",
                                 "nature", ["Charged Rod", "Open the Sluice", "Held Under", "Flood the Adit"]),
}
CAVE_ROSTERS = {GLASS: GLASS_ROSTER, ADIT: ADIT_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **GLASS_ROSTER, **ADIT_ROSTER}
ZONE_LEVELS = {SB: [29, 33], GLASS: [31, 31], ADIT: [32, 33]}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE STORMBELT (generated by tools/build_stormbelt_content.py; do not edit by hand)\n"
RULES_END = "    # END THE STORMBELT\n"


def write_sprite_rules():
    import re
    from tools import build_vorgrun_hall_content as VHC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = VHC.RULES_START
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


def kit(name):
    """The Canopy's kit shapes, read from this roster; the two cave bosses get their own last turns."""
    saved = GCC.ALL
    GCC.ALL = ALL
    try:
        k = GCC.kit(name)
    finally:
        GCC.ALL = saved
    b = GCC.B(ALL[name][2])
    if name == "The Fulgurite":
        # it fuses whoever it hits into the glass, every bolt it calls lands twice, and when it's losing the bolt that
        # made it lands on the crater again
        k.append(stun_hit("Frozen in Glass", int(b * 0.5), cooldown=7, school="nature"))
        k.append(dmg("Strike Twice", int(b * 0.9), cooldown=4, school="nature", is_aoe=True))
        k.append(dict(dmg("The Bolt Lands Again", int(b * 1.5), cooldown=99, school="nature", is_aoe=True),
                      hp_below=0.25))
    if name == "Overseer Kalla Venn":
        # she holds you under at the pump, the sluice water burns with charge, and at the end she floods the chamber
        k.append(stun_hit("Held Under", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dot("Open the Sluice", int(b * 0.4), 4, 4, school="nature", dispel_type="magic"))
        k.append(heal("Shift Medic", int(b * 0.7), cooldown=8, school="nature"))
        k.append(dict(dmg("Flood the Adit", int(b * 1.6), cooldown=99, school="nature", is_aoe=True),
                      hp_below=0.25))
    return k


TABLES = {
    SB: {
        "open_zone": {"Breakwater Gull": 3, "Breakwater Squall": 3, "Glass-Back Crawler": 2},
        "subzones": {
            "The Breakwater": {"Breakwater Gull": 5, "Breakwater Eel": 4, "Breakwater Squall": 4,
                               "Old Brine-Coil": 0},
            "The Glass Fields": {"Glass-Back Crawler": 5, "Glassborn": 4, "Charged Boar": 4, "The Glassblower": 0},
            "The Drowned Terraces": {"Terrace Eel": 5, "Pool Squall": 4, "Drowned-Feather Harpy": 4,
                                     "The Poolmother": 0},
            "The Press Yards": {"Press Yard Enforcer": 5, "Press Yard Overseer": 3, "Ore-Hauler Construct": 4,
                                "Yardboss Merrit Hale": 0},
            "The Rod Forest": {"Rod-Struck Elemental": 5, "Rod Forest Thunderbird": 4, "Rod Sprite": 4,
                               "Crackle-Crest": 0},
            "The Eyewall": {"Eyewall Roc": 4, "Gale Fury": 5, "Eyewall Harpy": 4, "The Eyewall Matriarch": 0},
            "The Eye": {"Eye Sentinel": 4, "Storm-Caller of the Eye": 4},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Old Brine-Coil": [
        ("Brine-Coil Hide Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Eel-Spine Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Salt-Rimed Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Shore-Tide Pendant", "neck", "of the Restorer", None, "spi_healer")],
    "The Glassblower": [
        ("Glassblower's Pipe", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Fused-Sand Pauldrons", "shoulder", "of the Defender", ("a", "plate"), "str_physical"),
        ("Bubble-Glass Band", "ring", "of the Prophet", None, "spi_healer"),
        ("Glass-Studded Belt", "waist", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "The Poolmother": [
        ("Spillway Robe", "chest", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Terrace-Wader Boots", "feet", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Book of the Spillways", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Rain-Heavy Helm", "head", "of the Eagle", ("a", "plate"), "str_int_hybrid")],
    "Yardboss Merrit Hale": [
        ("Hale's Charged Cudgel", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Quota Ledger", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Yardboss's Leather Coat", "chest", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Press-Gang Shackle Key", "neck", "of the Assassin", None, "agi_physical")],
    "Crackle-Crest": [
        ("Crackle-Crest Plume Hood", "head", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Rod-Perch Talon", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Stormfeather Cloak", "back", "of the Restorer", None, "spi_healer"),
        ("Arc-Scorched Bracers", "wrist", "of the Defender", ("a", "plate"), "str_physical")],
    "The Eyewall Matriarch": [
        ("Matriarch's Hooked Glaive", "two_hand", "of the Tiger", ("w", "polearm"), "agi_physical"),
        ("Hurricane-Down Leggings", "legs", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Eyewall Feather Shoulders", "shoulder", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Roc-Bone Greatshield", "off_hand", "of the Defender", ("w", "shield"), "str_physical")],
}
CAVE_POOLS = {
    "The Fulgurite": [
        ("Branched-Glass Rod", "main_hand", "of the Sorcerer", ("w", "mace_1h"), "int_caster"),
        ("Fulgurite Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Crater-Fused Sabatons", "feet", "of the Champion", ("a", "plate"), "str_physical"),
        ("Strikeglass Loop", "ring", "of the Restorer", None, "spi_healer")],
    "Overseer Kalla Venn": [
        ("Venn's Charged Rod", "two_hand", "of the Restorer", ("w", "staff"), "spi_healer"),
        ("Sluice-Gate Girdle", "waist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Overseer's Oilskin Hood", "head", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Pump-Room Gloves", "hands", "of the Sorcerer", ("a", "cloth"), "int_caster")],
}

#: gathering at 29-33: mithril, gold and iron in the black rock; kingsblood, liferoot, goldthorn and fadeleaf in the wet
#: grass, khadgar's whisker on the terraces; the struck trees give duskwood and nightshade
NODES = {
    "stormbelt": {"slots": 24, "active_percent": 0.5, "table": {
        "herb_kingsblood": 3, "herb_liferoot": 3, "herb_goldthorn": 2, "herb_fadeleaf": 2, "herb_khadgar": 1,
        "ore_mithril": 3, "ore_gold": 2, "ore_iron": 2,
        "wood_duskwood_stump": 2, "wood_nightshade_stump": 1}},
}
FISH_LEVELS = {"stormbelt": (29, 33)}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_stormbelt as N
    declared = {s[0] for s in N.SUBZONES}
    if set(TABLES[SB]["subzones"]) != declared:
        bad.append(f"{SB}: subzones disagree with the map: {sorted(set(TABLES[SB]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_stormbelt_caves as CC
    for cave, build, mapped in ((GLASS, CC.build_glass_full, CC.GLASS_BOSSES),
                                (ADIT, CC.build_adit_full, CC.ADIT_BOSSES)):
        build()
        if set(mapped) != CAVE_BOSSES[cave]:
            bad.append(f"{cave}'s boss differs: map {sorted(mapped)}, roster {sorted(CAVE_BOSSES[cave])}")
    if set(CAVE_POOLS) != set().union(*CAVE_BOSSES.values()):
        bad.append("boss pools and bosses differ")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name in ALL:
        lo, hi = ALL[name][1:3]
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
        prev = existing.get(name)
        if prev and list(prev.get("level_range") or [])[:2] != [lo, hi]:
            bad.append(f"{name} is already a different creature in creatures.json")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    import creature_sprites as CS
    for name in ALL:
        if CS.sprite_for(name, ALL[name][0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, ALL[name][0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "sbi_")
    glass_loot, grow = build_loot({"The Fulgurite": CAVE_POOLS["The Fulgurite"]}, GLASS_ROSTER, 2, "sbb_")
    adit_loot, arow = build_loot({"Overseer Kalla Venn": CAVE_POOLS["Overseer Kalla Venn"]}, ADIT_ROSTER, 3, "sbb_")
    cave_loot = {**glass_loot, **adit_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + grow + arow)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ALL)} creatures")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ALL.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ALL}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: dict({"name": s, "creatures": dict(c)}, **({"safe": True} if not c else {}))
                             for s, c in table["subzones"].items()}
        entry.setdefault("caves", {}).update(
            {cave: {"name": cave, "creatures": {n: (0 if r[3] else 4) for n, r in roster.items()}}
             for cave, roster in CAVE_ROSTERS.items()})
    GCC._write(ENCOUNTERS, enc, raw)

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    nodes = json.loads(json.dumps(NODES))
    for k, (lo, hi) in FISH_LEVELS.items():
        nodes[k]["fishing"] = fishing(lo, hi)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path, loot, note in (
            (RARE_LOOT, rare_loot, "The Stormbelt's open-world rares (29-33). ONE item per kill from the rare's four; "
                                   "item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Stormbelt's caves: the Fulgurite (Strikeglass Hollow, 31, item "
                                   "level + 2) and Overseer Kalla Venn (the Flooded Adit, 33, + 3). ONE item per kill "
                                   "from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_stormbelt_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(GLASS_ROSTER)} in Strikeglass Hollow, "
          f"{len(ADIT_ROSTER)} in the Flooded Adit; {len(rows) + len(grow) + len(arow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
