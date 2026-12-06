#!/usr/bin/env python3
"""The Shardcut's creatures, rares, the two caves' bosses, encounter tables, loot, gathering and fishing (9-17).
Idempotent.

    PYTHONPATH=. python3 tools/build_shardcut_content.py [--dry]

docs/shardcut_brief.md. Kyle, 29 Nov 2026, on what you fight: "The Gnawers, Bandits, Elementals" (no wildlife this
time). Lower levels in the north, higher in the south, Low Hoist between them.

    THE NORTH SHARDCUT (9-13)
      The North Rim        the bridgehead: mites and Gnawer scouts at the seam, shardlings the cutting shook loose
                                                                                  rare: Old Glint
      The Cutters' Post    the camp at the top: nothing spawns inside
      The Cutting Ledges   the worked faces: woken cuttings and the first Splitstone scabs stripping the seam
      The Spoil Heaps      the waste rock and what the cutting woke in it         rare: The Spoil King
      The Haul Road        the Splitstone crews preying on the carts              rare: Haulbreaker Sefton Marrow
      The Old Workings (cave, 12-13)                                              boss: "Crowbar" Dunn
    THE SOUTH SHARDCUT (13-17)
      The South Rim        the abandoned workings and the crews' lookouts
      The Splitstone Camp  the crews' own camp in the old cutting sheds           rare: Two-Ton Brisca
      The Brightvein       the richest walls, where the Gnawers broke in          rare: The Dullmaw
      Hoistfall            the gorge's mouth, loose anchor-stone and the storm    rare: The Falling Stone
      The Seam Heart (cave, 16-17), the finale                                    boss: The Seam-Eater

SPRITES. The Gnawers and the mites keep the family art already drawn (CS13). Everything else stands in on borrowed art
and names its own in docs/archive/caelora_shardcut_art_prompts.md (CS24); sprite() takes it the moment it's on disk.

THE NUMBERS are the start route's (tools/build_gilded_canopy_content.py): rares at x1.8, "Crowbar" Dunn x2.2, the
Seam-Eater x2.4; ONE item per kill from four, item level the creature's level + 3 (+ 2 for the Old Workings, + 3 for
the Seam Heart).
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

RARE_LOOT = ROOT / "data/loot/shardcut_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/shardcut_cave_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
NORTH, SOUTH, TOWN = "The North Shardcut", "The South Shardcut", "Low Hoist"
WORKINGS, HEART = "The Old Workings", "The Seam Heart"
ZONE_LEVELS = {NORTH: [9, 13], TOWN: [13, 13], SOUTH: [13, 17], WORKINGS: [12, 13], HEART: [16, 17]}

#: name -> (template, lo, hi, rare/boss multiplier or None, meant art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the North Rim (9-10)
    "Seam Mite":               ("vermin_swarm", 9, 10, None, "cs_crystal_mite", "cs_crystal_mite", "beast", "physical",
                                ["Crystal Mandibles", "Skitter Up the Leg", "Grit Bitten"]),
    "Rim Gnawer Scout":        ("beast_fast", 9, 10, None, "cs_gnawer_scout", "cs_gnawer_scout", "beast", "physical",
                                ["Testing Bite", "Over the Lip", "Gnawed"]),
    "Loose Shardling":         ("elemental_caster", 9, 10, None, "sc_loose_shardling", "crystal_shardling_1",
                                "caster", "arcane", ["Shard Flick", "Ringing Note", "Splintered"]),
    # ---- the Cutting Ledges (10-11)
    "Ledge Shard Elemental":   ("elemental_bruiser", 10, 11, None, "sc_ledge_elemental", "cs_shard_elemental_dim",
                                "bruiser", "physical", ["Faceted Fist", "Shear Off", "Chipped"]),
    "Woken Cutting":           ("elemental_caster", 10, 11, None, "sc_woken_cutting", "cs_splinter_shard", "caster",
                                "arcane", ["Edge of the Cut", "Bright Flash", "Dazzled"]),
    "Splitstone Scab":         ("humanoid_rogue", 10, 11, None, "sc_splitstone_scab", "bandit_human_1", "warrior",
                                "physical", ["Pick to the Ribs", "Pocket the Shard", "Dirty Fighting"]),
    # ---- the Spoil Heaps (11-12)
    "Spoil Elemental":         ("elemental_bruiser", 11, 12, None, "sc_spoil_elemental", "cs_rubble_elemental",
                                "bruiser", "physical", ["Tailings Slam", "Slide of Waste", "Buried to the Knee"]),
    "Heap Dust Devil":         ("elemental_caster", 11, 12, None, "sc_heap_dust_devil", "cs_gale_sprite", "caster",
                                "nature", ["Crystal Grit", "Spin Up the Heap", "Grit in the Eyes"]),
    "Slagged Crystal Golem":   ("elemental_bruiser", 11, 12, None, "sc_slagged_golem", "kh_mineral_elemental",
                                "warrior", "physical", ["Fused Fist", "Cracked Shell", "Slag Burn"]),
    # ---- the Haul Road (12-13)
    "Splitstone Cart-Robber":  ("humanoid_rogue", 12, 13, None, "sc_cart_robber", "cs_salvage_bandit", "warrior",
                                "physical", ["Cut the Traces", "Knife from the Load", "Robbed"]),
    "Splitstone Bruiser":      ("humanoid_warrior", 12, 13, None, "sc_splitstone_bruiser", "cs_salvage_brute",
                                "bruiser", "physical", ["Hammer Swing", "Shoulder Barge", "Winded"]),
    "Splitstone Lookout":      ("humanoid_ranged", 12, 13, None, "sc_splitstone_lookout", "cs_salvage_lookout",
                                "caster", "physical", ["Sling Stone", "Whistle Them In", "Spotted"]),
    "Runaway Hauling Golem":   ("elemental_bruiser", 12, 13, None, "sc_runaway_golem", "cs_hauling_golem",
                                "bruiser", "physical", ["Haul Arm", "Rolling Load", "Run Over"]),
    # ---- the South Rim (13-14)
    "Splitstone Sentry":       ("humanoid_warrior", 13, 14, None, "sc_splitstone_sentry", "cs_outrider", "warrior",
                                "physical", ["Pick-Haft", "Hold the Path", "Braced"]),
    "Turned Cutter":           ("humanoid_rogue", 13, 14, None, "sc_turned_cutter", "cs_deserter", "warrior",
                                "physical", ["Cutter's Chisel", "Old Grudge", "Bled"]),
    "Abandoned Saw Construct": ("elemental_bruiser", 13, 14, None, "sc_saw_construct", "cs_sawblade_construct",
                                "bruiser", "physical", ["Crystal Saw", "Kick Back", "Sawn"]),
    "Rim Gnawer Climber":      ("beast_fast", 13, 14, None, "cs_gnawer_climber", "cs_gnawer_climber", "beast",
                                "physical", ["Hooked Climb", "Up the Wall", "Gnawed"]),
    # ---- the Splitstone Camp (14-15)
    "Splitstone Cutter":       ("humanoid_warrior", 14, 15, None, "sc_splitstone_cutter", "bandit_human_2",
                                "warrior", "physical", ["Cutter's Pick", "Split the Guard", "Notched"]),
    "Splitstone Fence":        ("humanoid_caster", 14, 15, None, "sc_splitstone_fence", "bandit_human_3", "caster",
                                "arcane", ["Charged Shard", "Sold Out", "Short-Changed"]),
    "Splitstone Enforcer":     ("humanoid_warrior", 14, 15, None, "sc_splitstone_enforcer", "bandit_human_4",
                                "bruiser", "physical", ["Maul", "Make an Example", "Cowed"]),
    "Bound Crystal Golem":     ("elemental_bruiser", 14, 15, None, "sc_bound_golem", "ae_crystal_golem", "bruiser",
                                "arcane", ["Shackled Fist", "Strain at the Chain", "Weighed Down"]),
    # ---- the Brightvein (15-16)
    "Brightvein Gnawer":       ("beast_fast", 15, 16, None, "cs_gnawer_drone", "cs_gnawer_drone", "beast",
                                "physical", ["Grinding Mouth", "Swarm the Seam", "Crystal Dust"]),
    "Vein Spitter":            ("beast_fast", 15, 16, None, "cs_gnawer_spitter", "cs_gnawer_spitter", "caster",
                                "nature", ["Spit", "Acid Arc", "Eaten Through"]),
    "Brightvein Burrower":     ("beast_large", 15, 16, None, "sc_brightvein_burrower", "cs_vein_burrower", "bruiser",
                                "physical", ["Burrowing Jaws", "Out of the Wall", "Undermined"]),
    "Dulled Crystal Elemental": ("elemental_caster", 15, 16, None, "sc_dulled_elemental", "sk_crystal_elemental",
                                 "caster", "arcane", ["Dim Beam", "Going Grey", "Drained"]),
    # ---- Hoistfall (16-17)
    "Fallen Anchor-Stone":     ("elemental_bruiser", 16, 17, None, "sc_fallen_anchor_stone", "cs_anchor_golem",
                                "bruiser", "physical", ["Anchor Slam", "Dead Weight", "Pinned"]),
    "Hoistfall Shard Wraith":  ("elemental_caster", 16, 17, None, "sc_shard_wraith", "dw_shard_wraith", "caster",
                                "frost", ["Cold Facets", "Wind off the Mouth", "Chilled"]),
    "Splitstone Wrecker":      ("humanoid_warrior", 16, 17, None, "sc_splitstone_wrecker", "bandit_human_5",
                                "warrior", "physical", ["Wrecking Bar", "Cut the Bridge Rope", "Staggered"]),
    # ---- the rares
    "Old Glint":               ("vermin_swarm", 10, 10, 1.8, "sc_rare_old_glint", "cs_mite_mother", "rare",
                                "physical", ["Glittering Mandibles", "Brood Call", "Grit Bitten", "Glint"]),
    "The Spoil King":          ("elemental_bruiser", 12, 12, 1.8, "sc_rare_spoil_king", "cs_chewed_rock_elemental",
                                "rare", "physical", ["Crown of Waste", "Landslide", "Buried", "The Heap Rises"]),
    "Haulbreaker Sefton Marrow": ("humanoid_warrior", 13, 13, 1.8, "sc_rare_sefton_marrow", "cs_salvage_brute",
                                  "rare", "physical", ["Haulbreaker", "Toll of the Road", "Robbed Blind",
                                                       "Everyone Pays"]),
    "Two-Ton Brisca":          ("humanoid_warrior", 15, 15, 1.8, "sc_rare_two_ton_brisca", "bandit_human_6", "rare",
                                "physical", ["Two-Ton Hammer", "Sit On You", "Flattened", "Last Orders"]),
    "The Dullmaw":             ("beast_large", 16, 16, 1.8, "sc_rare_dullmaw", "cs_tether_gnawer", "rare",
                                "nature", ["Dull Bite", "Drain the Shine", "Greyed", "Swallow the Light"]),
    "The Falling Stone":       ("elemental_bruiser", 17, 17, 1.8, "sc_rare_falling_stone", "wt_crystal_sentinel",
                                "rare", "physical", ["Plummet", "Shatter on Landing", "Shaken", "Still Falling"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_shardcut_caves
WORK_ROSTER = {
    "Splitstone Tunneler":     ("humanoid_rogue", 12, 13, None, "sc_splitstone_tunneler", "cs_veyl_salvager",
                                "warrior", "physical", ["Short Pick", "Out of the Stall", "Grit in the Eyes"]),
    "Splitstone Lamp-Man":     ("humanoid_caster", 12, 13, None, "sc_lamp_man", "cs_lowmere_looter", "caster",
                                "fire", ["Lamp Oil", "Flare", "Singed"]),
    "Flooded Shardling":       ("elemental_caster", 12, 13, None, "sc_flooded_shardling", "crystal_shardling_2",
                                "caster", "frost", ["Wet Shard", "Cold Drip", "Soaked"]),
    "Workings Mite":           ("vermin_swarm", 12, 13, None, "cs_crystal_mite", "cs_crystal_mite", "beast",
                                "physical", ["Crystal Mandibles", "Out of the Rails", "Grit Bitten"]),
    '"Crowbar" Dunn':          ("humanoid_warrior", 13, 13, 2.2, "sc_boss_crowbar_dunn", "cs_salvage_brute", "boss",
                                "physical", ["The Crowbar", "Prise You Open", "Levered", "Flood the Level"]),
}
HEART_ROSTER = {
    "Seam Gnawer":             ("beast_fast", 16, 17, None, "cs_gnawer_burrower", "cs_gnawer_burrower", "beast",
                                "physical", ["Seam Jaws", "Up Through the Crystal", "Gnawed"]),
    "Heart Borer":             ("beast_large", 16, 17, None, "cs_gnawer_root_borer", "cs_gnawer_root_borer", "bruiser",
                                "physical", ["Boring Mouth", "Drill Through", "Holed"]),
    "Geode Guardian":          ("elemental_bruiser", 16, 17, None, "sc_geode_guardian", "crystal_sentinel",
                                "warrior", "arcane", ["Lined Fist", "Close the Geode", "Faceted"]),
    "Greying Shardling":       ("elemental_caster", 16, 17, None, "sc_greying_shardling", "cs_shard_elemental_dim",
                                "caster", "arcane", ["Failing Light", "Last Glow", "Dimmed"]),
    "The Seam-Eater":          ("beast_large", 17, 17, 2.4, "sc_boss_seam_eater", "cs_tether_gnawer", "boss",
                                "nature", ["Seam-Grinding Maw", "Eat the Light", "Held in the Teeth",
                                           "The Heart Goes Dark"]),
}
CAVE_ROSTERS = {WORKINGS: WORK_ROSTER, HEART: HEART_ROSTER}
CAVE_ZONE = {WORKINGS: NORTH, HEART: SOUTH}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **WORK_ROSTER, **HEART_ROSTER}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE SHARDCUT (generated by tools/build_shardcut_content.py; do not edit by hand)\n"
RULES_END = "    # END THE SHARDCUT\n"


def write_sprite_rules():
    # a quote in a name ("Crowbar" Dunn) is written \x22: the rules are double-quoted raw strings
    import re
    from tools import build_coffer_ring_content as CRC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower()).replace(chr(34), chr(92) + "x22")}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = CRC.RULES_START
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
    if name == '"Crowbar" Dunn':
        # he levers you off your feet, and at the end he knocks the last pump out and floods the level on you both
        k.append(stun_hit("Levered Off Your Feet", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dict(dmg("Flood the Level", int(b * 1.4), cooldown=99, school="frost", is_aoe=True),
                      hp_below=0.25))
    if name == "The Seam-Eater":
        # it eats the seam's light to heal, and at the end the whole heart goes dark round you
        k.append(heal("Eat the Light", int(b * 0.9), cooldown=6, school="nature"))
        k.append(dict(dmg("The Heart Goes Dark", int(b * 1.5), cooldown=99, school="shadow", is_aoe=True),
                      hp_below=0.25))
    return k


TABLES = {
    NORTH: {
        "open_zone": {"Seam Mite": 3, "Rim Gnawer Scout": 2, "Loose Shardling": 2},
        "subzones": {
            "The North Rim": {"Seam Mite": 5, "Rim Gnawer Scout": 4, "Loose Shardling": 4, "Old Glint": 0},
            "The Cutters' Post": {},
            "The Cutting Ledges": {"Ledge Shard Elemental": 4, "Woken Cutting": 4, "Splitstone Scab": 4},
            "The Spoil Heaps": {"Spoil Elemental": 5, "Heap Dust Devil": 4, "Slagged Crystal Golem": 3,
                                "The Spoil King": 0},
            "The Haul Road": {"Splitstone Cart-Robber": 5, "Splitstone Bruiser": 3, "Splitstone Lookout": 3,
                              "Runaway Hauling Golem": 3, "Haulbreaker Sefton Marrow": 0},
        },
    },
    SOUTH: {
        "open_zone": {"Splitstone Sentry": 3, "Turned Cutter": 2, "Rim Gnawer Climber": 2},
        "subzones": {
            "The South Rim": {"Splitstone Sentry": 4, "Turned Cutter": 4, "Abandoned Saw Construct": 3,
                              "Rim Gnawer Climber": 4},
            "The Splitstone Camp": {"Splitstone Cutter": 5, "Splitstone Fence": 3, "Splitstone Enforcer": 3,
                                    "Bound Crystal Golem": 3, "Two-Ton Brisca": 0},
            "The Brightvein": {"Brightvein Gnawer": 5, "Vein Spitter": 3, "Brightvein Burrower": 3,
                               "Dulled Crystal Elemental": 4, "The Dullmaw": 0},
            "Hoistfall": {"Fallen Anchor-Stone": 4, "Hoistfall Shard Wraith": 4, "Splitstone Wrecker": 4,
                          "The Falling Stone": 0},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Old Glint": [
        ("Glint-Shell Bracers", "wrist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Brood-Mother's Facet", "trinket", "of the Owl", None, "spi_healer"),
        ("Mite-Chewed Sabatons", "feet", "of the Bear", ("a", "plate"), "str_physical"),
        ("Seamlight Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster")],
    "The Spoil King": [
        ("Crown of Tailings", "head", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Heap-Grit Wraps", "hands", "of Intellect", ("a", "cloth"), "int_caster"),
        ("Spoil-Bank Girdle", "waist", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Waste-Rock Maul", "two_hand", "of the Bear", ("w", "mace_2h"), "str_physical")],
    "Haulbreaker Sefton Marrow": [
        ("Haulbreaker's Bar", "main_hand", "of the Tiger", ("w", "mace_1h"), "agi_physical"),
        ("Toll-Taker's Coat", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Cart-Rope Belt", "waist", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Road-Agent's Signet", "ring", "of the Bear", None, "str_physical")],
    "Two-Ton Brisca": [
        ("Two-Ton Hammer", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Camp-Boss Pauldrons", "shoulder", "of the Eagle", ("a", "plate"), "str_int_hybrid"),
        ("Fence's Crystal Staff", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Splitstone Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical")],
    "The Dullmaw": [
        ("Dullmaw Fang", "main_hand", "of the Monkey", ("w", "dagger"), "agi_physical"),
        ("Greyed Crystal Choker", "neck", "of the Prophet", None, "spi_healer"),
        ("Light-Swallowed Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Gnaw-Scarred Greaves", "legs", "of the Bear", ("a", "plate"), "str_physical")],
    "The Falling Stone": [
        ("Anchor-Shard Bulwark", "off_hand", "of the Bear", ("w", "shield"), "str_physical"),
        ("Hoistfall Windcloak", "back", "of the Hunt", None, "agi_physical"),
        ("Plummet Gauntlets", "hands", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Still-Falling Orb", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster")],
}
CAVE_POOLS = {
    '"Crowbar" Dunn': [
        ("Dunn's Crowbar", "two_hand", "of the Tiger", ("w", "polearm"), "agi_physical"),
        ("Flooded-Level Waders", "legs", "of the Bear", ("a", "mail"), "str_physical"),
        ("Lamp-Man's Hood", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Pump-Ring of the Workings", "ring", "of the Physician", None, "spi_healer")],
    "The Seam-Eater": [
        ("Heart-of-the-Seam Staff", "two_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Seam-Eater's Tooth", "main_hand", "of the Champion", ("w", "sword_1h"), "str_physical"),
        ("Geode-Lined Jerkin", "chest", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Brightvein Diadem", "head", "of the Invoker", ("a", "cloth"), "int_caster")],
}

#: gathering at 9-17, and a quarry: more ore than either neighbour, a little herb in the cracks, crystal-starved wood
NODES = {
    "north_shardcut": {"slots": 18, "active_percent": 0.5, "table": {
        "ore_copper": 3, "ore_tin": 3, "ore_rough_iron": 1, "herb_silverleaf": 2, "herb_mageroyal": 2,
        "herb_earthroot": 2, "wood_ashwood": 1}},
    "south_shardcut": {"slots": 18, "active_percent": 0.5, "table": {
        "ore_tin": 3, "ore_rough_iron": 3, "ore_copper": 1, "herb_briarthorn": 2, "herb_bruiseweed": 2,
        "herb_wild_steelbloom": 1, "wood_oakheart_stump": 1}},
}
FISH_LEVELS = {"north_shardcut": (9, 13), "south_shardcut": (13, 17)}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_shardcut_north as N, handbuilt_caelora_shardcut_south as S
    for zone, mod in ((NORTH, N), (SOUTH, S)):
        declared = {s[0] for s in mod.SUBZONES}
        if set(TABLES[zone]["subzones"]) != declared:
            bad.append(f"{zone}: subzones disagree with the map: {sorted(set(TABLES[zone]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_shardcut_caves as CC
    CC.build_workings_full()
    CC.build_heart_full()
    for cave, mapped in ((WORKINGS, CC.WORK_BOSSES), (HEART, CC.HEART_BOSSES)):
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
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "sci_")
    work_loot, wrow = build_loot({'"Crowbar" Dunn': CAVE_POOLS['"Crowbar" Dunn']}, WORK_ROSTER, 2, "scb_")
    heart_loot, hrow = build_loot({"The Seam-Eater": CAVE_POOLS["The Seam-Eater"]}, HEART_ROSTER, 3, "scb_")
    cave_loot = {**work_loot, **heart_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + wrow + hrow)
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
        # an empty table is a settlement (the Cutters' Post): flag it safe, or it falls through to the open zone's
        entry["subzones"] = {s: dict({"name": s, "creatures": dict(c)}, **({"safe": True} if not c else {}))
                             for s, c in table["subzones"].items()}
        entry.setdefault("caves", {}).update(
            {cave: {"name": cave, "creatures": {n: (0 if r[3] else 4) for n, r in roster.items()}}
             for cave, roster in CAVE_ROSTERS.items() if CAVE_ZONE[cave] == zone})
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
            (RARE_LOOT, rare_loot, "The Shardcut's open-world rares (9-17). ONE item per kill from the rare's "
                                   "four; item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Shardcut's caves: \"Crowbar\" Dunn (the Old Workings, 13, item "
                                   "level + 2) and the Seam-Eater (the Seam Heart, 17, item level + 3). ONE item per "
                                   "kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_shardcut_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(WORK_ROSTER)} in the Old Workings, "
          f"{len(HEART_ROSTER)} in the Seam Heart; {len(rows) + len(wrow) + len(hrow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
