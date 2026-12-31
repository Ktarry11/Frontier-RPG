#!/usr/bin/env python3
"""The Stonefallen's creatures, rares, the three caves' bosses, encounter tables, loot, gathering and fishing (31-38).
Idempotent.

    PYTHONPATH=. python3 tools/build_stonefallen_content.py [--dry]

Project doc claude/caelora_24_48_brief.md. Kyle, 15 Dec 2026: "A bound frost titan" under Vorgrun Hall, "A thaw
camp", and SF1 (claude/stonefallen_art_prompts.md). So most of what's out here is the titan's: the servants that come
up out of every crack, worse the closer you get to Vorgrun, and the Kharad dead the cold has stood back up. The rest
is what the cold left: lynx, rams and cloud skimmers, and the coal thieves, people who'd rather rob the camp's fuel
than queue for it.

    THE STONEFALLEN (31-38)
      The Hollow Stair       where the tunnel from the Rootdark comes out: shardlings, lynx, the first wraiths
      Kindlewatch Isle       the thaw ring round the camp, and the coal thieves at its edge   rare: Coalmother Grisk
      The Giants' Steps      the Kharad dead stood back up, stalkers among the statues          rare: The Kneeling King
      The Rimefields         crawlers in the frozen rows, shardlings, the terrace rams          rare: The Barleywight
      The Frozen Cloud       skimmers, wraiths and heralds over the frozen cloud               rare: The Pale Skimmer
      The Chainfall          hulks and crawlers where the chains came up, the chained dead     rare: The Hum
      Vorgrun                the titan's breath at its worst, outside the hall's doors          rare: Old Whitejaw
      The Sleeping Tomb (cave, 33)                                                              boss: Tombwarden Askar
      The Rime Cellars (cave, 34)                                                               boss: The Cellar Queen
      The Snapped Chain (cave, 35-36), the Stonefallen's story cave                             boss: Linkbreaker

SPRITES: Kyle's SF1 sheet; a few borrow from it under a second name (the Kharad dead, the shardlings), and the terrace
ram is the Fields' rime ram.

THE NUMBERS are the route's: rares at x1.8, Tombwarden Askar and the Cellar Queen x2.3, Linkbreaker x2.5; ONE item per
kill from four, item level the creature's level + 3 (+ 2 for the Tomb and the Cellars, + 3 for the Snapped Chain).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit  # noqa
from tools.build_return_voyage_content import dmg  # noqa: E402
from tools.build_plaguelands_dungeons_content import stun_hit, heal  # noqa: E402
from tools.build_white_expanse_content import build_loot, fishing  # noqa: E402

RARE_LOOT = ROOT / "data/loot/stonefallen_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/stonefallen_cave_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
SF, TOWN = "The Stonefallen", "Kindlewatch"
TOMB, CELLARS, CHAIN = "The Sleeping Tomb", "The Rime Cellars", "The Snapped Chain"
ZONE_LEVELS = {SF: [31, 38], TOWN: [32, 32], TOMB: [33, 33], CELLARS: [34, 34], CHAIN: [35, 36]}

#: name -> (template, lo, hi, rare/boss multiplier or None, art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Hollow Stair (31): where the tunnel comes out into the cold
    "Rimeborn Shardling":      ("elemental_bruiser", 31, 32, None, "sf_rimeborn_shardling", "sf_rimeborn_shardling",
                                "bruiser", "frost", ["Shard Claws", "Burst of Splinters", "Frostbitten"]),
    "Snowdrift Lynx":          ("beast_fast", 31, 32, None, "sf_snowdrift_lynx", "sf_snowdrift_lynx", "beast",
                                "physical", ["Pounce from the Drift", "Raking Claws", "Torn"]),
    "Stairwell Wraith":        ("elemental_caster", 31, 31, None, "sf_breath_wraith", "sf_breath_wraith", "caster",
                                "frost", ["Freezing Gust", "Whirl of Snow", "Chilled to the Bone"]),
    # ---- Kindlewatch Isle (31-32): the thaw ring, and the coal thieves at its edge
    "Coal Thief":              ("humanoid_warrior", 31, 32, None, "sf_coal_thief", "sf_coal_thief", "warrior",
                                "physical", ["Crowbar", "Grab the Sack", "Dug In"]),
    "Coal Thief Firestarter":  ("humanoid_caster", 31, 32, None, "sf_coal_firestarter", "sf_coal_firestarter",
                                "caster", "fire", ["Brazier Swing", "Scatter the Coals", "Burning"]),
    # ---- the Giants' Steps (32-33): the Kharad dead stood back up, and stalkers among the statues
    "Frostbound Kharad":       ("undead_warrior", 32, 33, None, "sf_frostbound_kharad", "sf_frostbound_kharad",
                                "warrior", "physical", ["Broken Stone Hammer", "Giant's Stride", "Rimed Over"]),
    "Rimebound Shieldbearer":  ("undead_warrior", 32, 33, None, "sf_rimebound_shieldbearer",
                                "sf_rimebound_shieldbearer", "warrior", "physical",
                                ["Slab Shield Bash", "Hold the Step", "Frozen Fast"]),
    "Step Stalker":            ("beast_fast", 32, 33, None, "sf_hoarfrost_stalker", "sf_hoarfrost_stalker", "beast",
                                "frost", ["Icicle Fangs", "Leap from the Statue", "Frostbitten"]),
    "Breath Wraith":           ("elemental_caster", 32, 33, None, "sf_breath_wraith", "sf_breath_wraith", "caster",
                                "frost", ["Breath of the Titan", "Whiteout", "Chilled to the Bone"]),
    # ---- the Rimefields (33-34): crawlers in the frozen rows, shardlings, the terrace rams
    "Icevein Crawler":         ("beast_large", 33, 34, None, "sf_icevein_crawler", "sf_icevein_crawler", "bruiser",
                                "frost", ["Clear-Ice Mandibles", "Burrow Through the Row", "Numbed"]),
    "Furrow Shardling":        ("elemental_bruiser", 33, 34, None, "sf_rimeborn_shardling", "sf_rimeborn_shardling",
                                "bruiser", "frost", ["Shard Claws", "Burst of Splinters", "Frostbitten"]),
    "Hoarfrost Stalker":       ("beast_fast", 33, 34, None, "sf_hoarfrost_stalker", "sf_hoarfrost_stalker", "beast",
                                "frost", ["Icicle Fangs", "Through the Barley", "Frostbitten"]),
    "Terrace Ram":             ("beast_large", 33, 34, None, "tf_rime_ram", "tf_rime_ram", "bruiser", "physical",
                                ["Frozen Horns", "Downhill Charge", "Knocked Flat"]),
    # ---- the Frozen Cloud (34-35): skimmers, wraiths and heralds
    "Frozen-Cloud Skimmer":    ("beast_fast", 34, 35, None, "sf_cloud_skimmer", "sf_cloud_skimmer", "beast",
                                "frost", ["Whip Tail", "Skim the Cloud", "Rimed"]),
    "Cloudbreath Wraith":      ("elemental_caster", 34, 35, None, "sf_breath_wraith", "sf_breath_wraith", "caster",
                                "frost", ["Breath of the Titan", "Whiteout", "Chilled to the Bone"]),
    "Winter Herald":           ("elemental_caster", 34, 35, None, "sf_winter_herald", "sf_winter_herald", "caster",
                                "frost", ["Icicle Lance", "Crown of Shards", "Frozen Blood"]),
    # ---- the Chainfall (35-36): where the chains came up, the hulks and the chained dead
    "Glacier Hulk":            ("elemental_bruiser", 35, 36, None, "sf_glacier_hulk", "sf_glacier_hulk", "bruiser",
                                "frost", ["Glacier Fist", "Avalanche Slam", "Buried in Ice"]),
    "Chainfall Crawler":       ("beast_large", 35, 36, None, "sf_icevein_crawler", "sf_icevein_crawler", "bruiser",
                                "frost", ["Clear-Ice Mandibles", "Up Out of the Crack", "Numbed"]),
    "Chainbound Kharad":       ("undead_warrior", 35, 36, None, "sf_frostbound_kharad", "sf_frostbound_kharad",
                                "warrior", "physical", ["Chain-Wrapped Fist", "Drag the Chain", "Rimed Over"]),
    "Rime Herald":             ("elemental_caster", 35, 36, None, "sf_winter_herald", "sf_winter_herald", "caster",
                                "frost", ["Icicle Lance", "Crown of Shards", "Frozen Blood"]),
    # ---- Vorgrun (36-38): the titan's breath at its worst, outside the hall's doors
    "Breath-Hardened Hulk":    ("elemental_bruiser", 36, 38, None, "sf_glacier_hulk", "sf_glacier_hulk", "bruiser",
                                "frost", ["Glacier Fist", "Avalanche Slam", "Buried in Ice"]),
    "Doorwatch Stalker":       ("beast_fast", 36, 38, None, "sf_hoarfrost_stalker", "sf_hoarfrost_stalker", "beast",
                                "frost", ["Icicle Fangs", "Out of the Whiteout", "Frostbitten"]),
    "Hall-Dead Shieldbearer":  ("undead_warrior", 36, 38, None, "sf_rimebound_shieldbearer",
                                "sf_rimebound_shieldbearer", "warrior", "physical",
                                ["Slab Shield Bash", "Hold the Door", "Frozen Fast"]),
    "Breath Herald":           ("elemental_caster", 36, 38, None, "sf_winter_herald", "sf_winter_herald", "caster",
                                "frost", ["Icicle Lance", "The Titan's Word", "Frozen Blood"]),
    # ---- the rares
    "Coalmother Grisk":        ("humanoid_warrior", 32, 32, 1.8, "sf_rare_grisk", "sf_rare_grisk", "rare", "fire",
                                ["Furnace Tongs", "Light the Pipe", "Scorched", "The Camp Owes Me"]),
    "The Kneeling King":       ("elemental_bruiser", 33, 33, 1.8, "sf_rare_kneeling_king", "sf_rare_kneeling_king",
                                "rare", "physical", ["Stone Fist", "Rise Off One Knee", "Crushed",
                                                     "The Prayer Nobody Answered"]),
    "The Barleywight":         ("elemental_caster", 34, 34, 1.8, "sf_rare_barleywight", "sf_rare_barleywight", "rare",
                                "frost", ["Ice Sickle", "Reap the Row", "Frozen Stalks", "Waiting in the Rows"]),
    "The Pale Skimmer":        ("beast_fast", 35, 35, 1.8, "sf_rare_pale_skimmer", "sf_rare_pale_skimmer", "rare",
                                "frost", ["Barbed Frozen Tail", "Glide Over", "Rimed", "Shadow on the Cloud"]),
    "The Hum":                 ("elemental_bruiser", 36, 36, 1.8, "sf_rare_hum", "sf_rare_hum", "rare", "frost",
                                ["Shackle Head", "Coil of Links", "Bound", "The Note That Breaks Chains"]),
    "Old Whitejaw":            ("beast_large", 37, 37, 1.8, "sf_rare_whitejaw", "sf_rare_whitejaw", "rare",
                                "physical", ["Bone Grin", "Matriarch's Pounce", "Mauled", "She Hunts What Comes Out"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_stonefallen_caves
TOMB_ROSTER = {
    "Tomb-Risen Kharad":       ("undead_warrior", 33, 33, None, "sf_frostbound_kharad", "sf_frostbound_kharad",
                                "warrior", "physical", ["Grave-Cold Hammer", "Out of the Niche", "Rimed Over"]),
    "Sleeping Guard":          ("undead_warrior", 33, 33, None, "sf_rimebound_shieldbearer",
                                "sf_rimebound_shieldbearer", "warrior", "physical",
                                ["Slab Shield Bash", "Wake and Stand", "Frozen Fast"]),
    "Niche Wraith":            ("elemental_caster", 33, 33, None, "sf_breath_wraith", "sf_breath_wraith", "caster",
                                "frost", ["Freezing Gust", "Through the Ice", "Chilled to the Bone"]),
    "Tombwarden Askar":        ("undead_warrior", 33, 33, 2.3, "sf_boss_askar", "sf_boss_askar", "boss", "frost",
                                ["Tomb Halberd", "Ancestor's Mark", "Frozen in Place", "Let Them Sleep"]),
}
CELLARS_ROSTER = {
    "Cellar Crawler":          ("beast_large", 34, 34, None, "sf_icevein_crawler", "sf_icevein_crawler", "bruiser",
                                "frost", ["Clear-Ice Mandibles", "Through the Grain", "Numbed"]),
    "Cellar Shardling":        ("elemental_bruiser", 34, 34, None, "sf_rimeborn_shardling", "sf_rimeborn_shardling",
                                "bruiser", "frost", ["Shard Claws", "Burst of Splinters", "Frostbitten"]),
    "Grain Thief":             ("humanoid_warrior", 34, 34, None, "sf_coal_thief", "sf_coal_thief", "warrior",
                                "physical", ["Crowbar", "Grab the Sack", "Dug In"]),
    "The Cellar Queen":        ("beast_large", 34, 34, 2.3, "sf_boss_cellar_queen", "sf_boss_cellar_queen", "boss",
                                "frost", ["Icicle Mandibles", "Lay the Clutch", "Encased", "The Whole Nest Wakes"]),
}
CHAIN_ROSTER = {
    "Channel Hulk":            ("elemental_bruiser", 35, 36, None, "sf_glacier_hulk", "sf_glacier_hulk", "bruiser",
                                "frost", ["Glacier Fist", "Avalanche Slam", "Buried in Ice"]),
    "Torn-Chain Herald":       ("elemental_caster", 35, 36, None, "sf_winter_herald", "sf_winter_herald", "caster",
                                "frost", ["Icicle Lance", "Crown of Shards", "Frozen Blood"]),
    "Channel Stalker":         ("beast_fast", 35, 36, None, "sf_hoarfrost_stalker", "sf_hoarfrost_stalker", "beast",
                                "frost", ["Icicle Fangs", "Down the Lane", "Frostbitten"]),
    "Breach Wraith":           ("elemental_caster", 35, 36, None, "sf_breath_wraith", "sf_breath_wraith", "caster",
                                "frost", ["Breath of the Titan", "Whiteout", "Chilled to the Bone"]),
    "Linkbreaker":             ("elemental_bruiser", 36, 36, 2.5, "sf_boss_linkbreaker", "sf_boss_linkbreaker", "boss",
                                "frost", ["Shackled Fists", "Swing the Chains", "Bound", "No Chain Holds"]),
}
CAVE_ROSTERS = {TOMB: TOMB_ROSTER, CELLARS: CELLARS_ROSTER, CHAIN: CHAIN_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **TOMB_ROSTER, **CELLARS_ROSTER, **CHAIN_ROSTER}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE STONEFALLEN (generated by tools/build_stonefallen_content.py; do not edit by hand)\n"
RULES_END = "    # END THE STONEFALLEN\n"


def write_sprite_rules():
    import re
    from tools import build_rootdark_content as RDC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower()).replace(chr(34), chr(92) + "x22")}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = RDC.RULES_START
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


def kit(name):
    """The Canopy's kit shapes, read from this roster; the three cave bosses get their own last turns."""
    saved = GCC.ALL
    GCC.ALL = ALL
    try:
        k = GCC.kit(name)
    finally:
        GCC.ALL = saved
    b = GCC.B(ALL[name][2])
    if name == "Tombwarden Askar":
        # he pins you where you stand, his ancestors' mark mends him, and when he's losing he calls the dead in the
        # niches down on everyone in the chamber
        k.append(stun_hit("Frozen in Place", int(b * 0.5), cooldown=7, school="frost"))
        k.append(heal("Ancestor's Mark", int(b * 0.7), cooldown=8, school="frost"))
        k.append(dict(dmg("Let Them Sleep", int(b * 1.5), cooldown=99, school="frost", is_aoe=True), hp_below=0.25))
    if name == "The Cellar Queen":
        # she encases you in ice, her clutch feeds her, and at the end the whole nest hatches at once
        k.append(stun_hit("Encased", int(b * 0.5), cooldown=7, school="frost"))
        k.append(heal("Lay the Clutch", int(b * 0.75), cooldown=7, school="nature"))
        k.append(dict(dmg("The Whole Nest Wakes", int(b * 1.5), cooldown=99, school="frost", is_aoe=True),
                      hp_below=0.25))
    if name == "Linkbreaker":
        # it wraps you in the chains still clamped to its wrists, and when it's losing it breaks them over everyone
        k.append(stun_hit("Bound", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dict(dmg("No Chain Holds", int(b * 1.6), cooldown=99, school="frost", is_aoe=True),
                      hp_below=0.25))
    return k


TABLES = {
    SF: {
        "open_zone": {"Rimeborn Shardling": 3, "Snowdrift Lynx": 3, "Breath Wraith": 2},
        "subzones": {
            "The Hollow Stair": {"Rimeborn Shardling": 5, "Snowdrift Lynx": 4, "Stairwell Wraith": 4},
            "Kindlewatch Isle": {"Coal Thief": 5, "Coal Thief Firestarter": 4, "Snowdrift Lynx": 3,
                                 "Rimeborn Shardling": 3, "Coalmother Grisk": 0},
            "The Giants' Steps": {"Frostbound Kharad": 5, "Rimebound Shieldbearer": 4, "Step Stalker": 4,
                                  "Breath Wraith": 3, "The Kneeling King": 0},
            "The Rimefields": {"Icevein Crawler": 5, "Furrow Shardling": 4, "Hoarfrost Stalker": 3, "Terrace Ram": 4,
                               "The Barleywight": 0},
            "The Frozen Cloud": {"Frozen-Cloud Skimmer": 5, "Cloudbreath Wraith": 4, "Winter Herald": 3,
                                 "The Pale Skimmer": 0},
            "The Chainfall": {"Glacier Hulk": 4, "Chainfall Crawler": 4, "Chainbound Kharad": 4, "Rime Herald": 3,
                              "The Hum": 0},
            "Vorgrun": {"Breath-Hardened Hulk": 4, "Doorwatch Stalker": 4, "Hall-Dead Shieldbearer": 4,
                        "Breath Herald": 3, "Old Whitejaw": 0},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Coalmother Grisk": [
        ("Grisk's Furnace Tongs", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Soot-Black Furs", "chest", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Stolen Steward's Gloves", "hands", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Coal-Sack Cinch", "waist", "of the Hunt", ("a", "mail"), "agi_physical")],
    "The Kneeling King": [
        ("Broken Stone Crown", "head", "of the Defender", ("a", "plate"), "str_physical"),
        ("Kneeling King's Signet", "ring", "of the Sorcerer", None, "int_caster"),
        ("Prayer-Worn Shoulders", "shoulder", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Statue-Hand Buckler", "off_hand", "of the Eagle", ("w", "shield"), "str_int_hybrid")],
    "The Barleywight": [
        ("Barleywight's Sickle", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Frozen Furrow Leggings", "legs", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Sack-Cloth Hood", "head", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Scarecrow's Stake", "two_hand", "of the Invoker", ("w", "staff"), "int_caster")],
    "The Pale Skimmer": [
        ("Pale Skimmer Cloak", "back", "of the Sorcerer", None, "int_caster"),
        ("Barbed-Tail Crossbow", "ranged", "of the Hunt", ("w", "crossbow"), "agi_physical"),
        ("Rimed Wing Bracers", "wrist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Cloudglide Boots", "feet", "of the Restorer", ("a", "leather"), "spi_healer")],
    "The Hum": [
        ("Humming Chain Link", "neck", "of the Defender", None, "str_physical"),
        ("Shackle-Head Flail", "main_hand", "of the Eagle", ("w", "mace_1h"), "str_int_hybrid"),
        ("Frost-Sung Coif", "head", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Chainfall Wraps", "hands", "of the Invoker", ("a", "cloth"), "int_caster")],
    "Old Whitejaw": [
        ("Whitejaw's Grin", "main_hand", "of the Monkey", ("w", "fist_weapon"), "agi_physical"),
        ("Torn-Ear Mantle", "shoulder", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Matriarch's Pelt Hauberk", "chest", "of the Defender", ("a", "mail"), "str_physical"),
        ("Icicle-Fur Band", "ring", "of the Owl", None, "agi_int_hybrid")],
}
CAVE_POOLS = {
    "Tombwarden Askar": [
        ("Askar's Tomb Halberd", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Ancestor-Marked Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Sleeping Guard's Bracers", "wrist", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Tombwarden's Oath Book", "off_hand", "of the Physician", ("w", "tome"), "spi_healer")],
    "The Cellar Queen": [
        ("Stonefallen Queen's Mandible", "main_hand", "of the Assassin", ("w", "sword_1h"), "agi_physical"),
        ("Egg-Clutch Girdle", "waist", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Clear-Ice Carapace", "chest", "of the Defender", ("a", "plate"), "str_physical"),
        ("Cellar-Cold Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster")],
    "Linkbreaker": [
        ("Linkbreaker's Shackle", "wrist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Snapped-Chain Greaves", "legs", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Torn Anchor Staff", "two_hand", "of the Restorer", ("w", "staff"), "spi_healer"),
        ("Breath-Frozen Circlet", "head", "of the Sorcerer", ("a", "cloth"), "int_caster")],
}

#: gathering at 31-38: gold, mithril and frostveined tin in the rock; fadeleaf, goldthorn, khadgar's whisker and
#: liferoot where the snow's thin; duskwood, nightshade and thornveil from the frozen trees
NODES = {
    "stonefallen": {"slots": 26, "active_percent": 0.5, "table": {
        "herb_fadeleaf": 3, "herb_goldthorn": 3, "herb_khadgar": 2, "herb_liferoot": 1,
        "ore_gold": 2, "ore_mithril": 3, "ore_frostveined_tin": 2,
        "wood_duskwood_stump": 1, "wood_nightshade_stump": 2, "wood_thornveil_stump": 1}},
}
FISH_LEVELS = {"stonefallen": (31, 38)}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_stonefallen as N
    declared = {s[0] for s in N.SUBZONES}
    if set(TABLES[SF]["subzones"]) != declared:
        bad.append(f"{SF}: subzones disagree with the map: {sorted(set(TABLES[SF]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_stonefallen_caves as CC
    for cave, build, mapped in ((TOMB, CC.build_tomb_full, CC.TOMB_BOSSES),
                                (CELLARS, CC.build_cellars_full, CC.CELLARS_BOSSES),
                                (CHAIN, CC.build_chain_full, CC.CHAIN_BOSSES)):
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
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "sfi_")
    tomb_loot, trow = build_loot({"Tombwarden Askar": CAVE_POOLS["Tombwarden Askar"]}, TOMB_ROSTER, 2, "sfb_")
    cel_loot, crow = build_loot({"The Cellar Queen": CAVE_POOLS["The Cellar Queen"]}, CELLARS_ROSTER, 2, "sfb_")
    chain_loot, hrow = build_loot({"Linkbreaker": CAVE_POOLS["Linkbreaker"]}, CHAIN_ROSTER, 3, "sfb_")
    cave_loot = {**tomb_loot, **cel_loot, **chain_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + trow + crow + hrow)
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

    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    GCC._write(LEVELS, lv, raw)

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    nodes = json.loads(json.dumps(NODES))
    for k, (lo, hi) in FISH_LEVELS.items():
        nodes[k]["fishing"] = fishing(lo, hi)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path, loot, note in (
            (RARE_LOOT, rare_loot, "The Stonefallen's open-world rares (31-38). ONE item per kill from the rare's four; "
                                   "item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Stonefallen's caves: Tombwarden Askar (the Sleeping Tomb, 33, "
                                   "item level + 2), the Cellar Queen (the Rime Cellars, 34, + 2) and Linkbreaker "
                                   "(the Snapped Chain, 36, + 3). ONE item per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_stonefallen_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(TOMB_ROSTER)} in the Sleeping Tomb, "
          f"{len(CELLARS_ROSTER)} in the Rime Cellars, {len(CHAIN_ROSTER)} in the Snapped Chain; "
          f"{len(rows) + len(trow) + len(crow) + len(hrow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
