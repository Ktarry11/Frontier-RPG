#!/usr/bin/env python3
"""The Drydock Reach's creatures, rares, the three caves' bosses, encounter tables, loot, gathering and fishing (40-47).
Idempotent.

    PYTHONPATH=. python3 tools/build_drydock_reach_content.py [--dry]

Project doc claude/caelora_24_48_brief.md. Kyle, 15 Dec 2026: "Hulls in the sky" and "The yard workers". The Reach is
the Admiralty's, and so is most of what fights you on it: its enforcers on the slips, its constructs, its foundry's
taskmasters, its cadets and officers at the Academy, and its marines on the Great Slip, who guard the flagship. The rest
is what a shipyard draws: gulls and hawks off the drop, Gnawers in the timber and the scrap (the route's thread),
salvagers in the Breakers' Yard who aren't the breakers, slag that's come alive in the Foundry, and in the Felling the
last of the windwood, which isn't going down quietly. No Kharad and no Veyr (Kyle: "not much kharad or veyr").

    THE DRYDOCK REACH (40-47)
      The Timberyards        gulls, runaway log-haulers, bark-chewers, Gnawer lumber-thieves   rare: Splinterqueen
      The Felling            windwood treants, sap-wraiths, gale-hawks                         rare: Elder Thornbole
      The Long Slips         slip enforcers, hull constructs, repair drones, storm-hawks       rare: Foreman Grisholt
      The Breakers' Yard     salvagers, scrap brutes, lookouts, Gnawer scrap-divers            rare: Rustjaw
      The Foundry            slag-crawlers, spatter, forge golems, taskmasters                 rare: The Cinder Pour
      The Admiralty Academy  cadets, duelists, storm-callers, drill walkers                    rare: Drillmaster Ophira Kell
      The Great Slip         marines, bombardiers, sentinels, flagship hounds                  rare: Lancer-Captain Dorne Mercer
      The Hollow Bole (cave, 41-42)                                                            boss: Grandfather Pith
      The Ballast Hold (cave, 43-44), the Reach's story cave                                   boss: Salvage-Master Idris Kade
      The Slag Run (cave, 44-45)                                                               boss: Clinkerhide

SPRITES: no new sheet: the Ascendancy's soldiers and constructs, the Caelora Gnawers, salvagers and treants, the
Underforge's slag, all as they are.

THE NUMBERS are the route's: rares at x1.8, Grandfather Pith x2.3, Kade and Clinkerhide x2.5; ONE item per kill from
four, item level the creature's level + 3 (+ 2 for the Bole, + 3 for the Hold and the Run).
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

RARE_LOOT = ROOT / "data/loot/drydock_reach_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/drydock_reach_cave_boss_loot.json"
DR = "The Drydock Reach"
BOLE, HOLD, SLAG = "The Hollow Bole", "The Ballast Hold", "The Slag Run"

#: name -> (template, lo, hi, rare/boss multiplier or None, art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Timberyards (40-41): where the March road comes in
    "Timberyard Gull":          ("beast_fast", 40, 41, None, "cs_stormcrest_gull", "cs_stormcrest_gull", "beast",
                                 "physical", ["Hooked Beak", "Off the Log Stacks", "Pecked Raw"]),
    "Runaway Log-Hauler":       ("elemental_bruiser", 40, 41, None, "cs_hauling_golem", "cs_hauling_golem", "bruiser",
                                 "physical", ["Haul Arm", "Loose Load", "Crushed"]),
    "Lumber Bark-Chewer":       ("beast_basic", 40, 41, None, "cs_bark_chewer", "cs_bark_chewer", "beast",
                                 "nature", ["Mandibles", "Into the Grain", "Splintered"]),
    "Gnawer Lumber-Thief":      ("vermin_sneaky", 40, 41, None, "cs_gnawer_scout", "cs_gnawer_scout", "beast",
                                 "physical", ["Chisel Teeth", "Off with the Planks", "Gnawed"]),
    # ---- the Felling (40-42): the last windwood, not going down quietly
    "Windwood Treant":          ("elemental_bruiser", 41, 42, None, "cs_rotbark_treant", "cs_rotbark_treant", "bruiser",
                                 "nature", ["Bough Swing", "Root and Hold", "Entangled"]),
    "Felling Sap-Wraith":       ("elemental_caster", 41, 42, None, "cs_sap_wraith", "cs_sap_wraith", "caster",
                                 "nature", ["Scalding Sap", "Bleed the Bark", "Stuck Fast"]),
    "Felling Gale-Hawk":        ("beast_fast", 40, 41, None, "sk_gale_hawk", "sk_gale_hawk", "beast",
                                 "nature", ["Stooping Talons", "Gust Off the Canopy", "Torn"]),
    # ---- the Long Slips (41-43): the Admiralty's enforcers walk the spine
    "Slip Enforcer":            ("humanoid_warrior", 41, 43, None, "sb_yard_enforcer", "sb_yard_enforcer", "warrior",
                                 "physical", ["Iron Cosh", "Back to Work", "Dazed"]),
    "Hull Construct":           ("elemental_bruiser", 41, 43, None, "cs_worker_golem", "cs_worker_golem", "bruiser",
                                 "physical", ["Riveting Fist", "Brace the Frame", "Crushed"]),
    "Slip Repair Drone":        ("elemental_caster", 41, 42, None, "ae_repair_drone", "ae_repair_drone", "caster",
                                 "arcane", ["Welding Arc", "Patch the Hull", "Scorched"]),
    "Slip Storm-Hawk":          ("beast_fast", 42, 43, None, "wt_thunderhawk", "wt_thunderhawk", "beast",
                                 "nature", ["Thunder Talons", "Down Out of the Rigging", "Static Shock"]),
    # ---- the Breakers' Yard (42-44): hulls cut up for parts, and somebody's cutting up more than they should
    "Breakyard Salvager":       ("humanoid_rogue", 42, 44, None, "cs_salvage_bandit", "cs_salvage_bandit", "warrior",
                                 "physical", ["Cutting Hook", "Strip It Bare", "Bleeding"]),
    "Scrap Brute":              ("humanoid_warrior", 42, 44, None, "cs_salvage_brute", "cs_salvage_brute", "bruiser",
                                 "physical", ["Scrap Maul", "Heave", "Knocked Flat"]),
    "Breakyard Lookout":        ("humanoid_ranged", 42, 44, None, "cs_salvage_lookout", "cs_salvage_lookout", "caster",
                                 "physical", ["Crossbow Bolt", "Whistle Them Up", "Pinned"]),
    "Gnawer Scrap-Diver":       ("vermin_sneaky", 42, 43, None, "cs_gnawer_burrower", "cs_gnawer_burrower", "beast",
                                 "physical", ["Chisel Teeth", "Through the Hull", "Gnawed"]),
    # ---- the Foundry (43-44): soot and slag, and slag that's got up and walked
    "Foundry Slag-Crawler":     ("elemental_bruiser", 43, 44, None, "uf_slag_crawler", "uf_slag_crawler", "bruiser",
                                 "fire", ["Molten Claws", "Spill Over", "Burning"]),
    "Foundry Spatter":          ("elemental_caster", 43, 44, None, "uf_molten_shard", "uf_molten_shard", "caster",
                                 "fire", ["Spatter", "Flare Up", "Seared"]),
    "Forge Golem":              ("elemental_bruiser", 43, 44, None, "uf_forge_golem", "uf_forge_golem", "warrior",
                                 "physical", ["Hammer Fist", "Stoke the Fire", "Crushed"]),
    "Foundry Taskmaster":       ("humanoid_caster", 43, 44, None, "cs_asc_overseer", "cs_asc_overseer", "caster",
                                 "fire", ["Searing Rod", "Work Faster", "Seared"]),
    # ---- the Admiralty Academy (44-45): the officers who'll sail what Ribhold builds
    "Academy Cadet":            ("humanoid_warrior", 44, 45, None, "ae_city_guard", "ae_city_guard", "warrior",
                                 "physical", ["Drill-Sword", "Close Ranks", "Dazed"]),
    "Academy Duelist":          ("humanoid_rogue", 44, 45, None, "ae_sky_lancer", "ae_sky_lancer", "warrior",
                                 "physical", ["Lunge", "Riposte", "Bleeding"]),
    "Academy Storm-Caller":     ("humanoid_caster", 44, 45, None, "ae_storm_caller", "ae_storm_caller", "caster",
                                 "nature", ["Called Lightning", "Charged Air", "Static Shock"]),
    "Drill Walker":             ("elemental_bruiser", 44, 45, None, "ae_siege_walker", "ae_siege_walker", "bruiser",
                                 "fire", ["Training Round", "March in Step", "Knocked Flat"]),
    # ---- the Great Slip (45-47): the flagship's guard
    "Great Slip Marine":        ("humanoid_warrior", 45, 47, None, "ae_legionary", "ae_legionary", "warrior",
                                 "physical", ["Boarding Pike", "Shield Wall", "Pinned"]),
    "Slip Bombardier":          ("humanoid_ranged", 45, 47, None, "ae_bombardier", "ae_bombardier", "caster",
                                 "fire", ["Hand Bombard", "Shell the Dock", "Burning"]),
    "Great Slip Sentinel":      ("elemental_bruiser", 45, 47, None, "ae_sentinel", "ae_sentinel", "warrior",
                                 "arcane", ["Crystal Halberd", "Hold the Line", "Dazed"]),
    "Flagship Hound":           ("beast_fast", 45, 47, None, "ae_construct_hound", "ae_construct_hound", "beast",
                                 "physical", ["Iron Jaws", "Run Them Down", "Torn"]),
    # ---- the rares
    "Splinterqueen":            ("beast_large", 41, 41, 1.8, "cs_heartwood_beetle", "cs_heartwood_beetle", "rare",
                                 "nature", ["Mandibles", "Brood in the Logs", "Splintered", "The Whole Stack Comes Down"]),
    "Elder Thornbole":          ("elemental_bruiser", 42, 42, 1.8, "cs_bark_hulk", "cs_bark_hulk", "rare", "nature",
                                 ["Bough Swing", "Root and Hold", "Entangled", "Not One More Tree"]),
    "Foreman Grisholt":         ("humanoid_warrior", 43, 43, 1.8, "sb_yard_overseer", "sb_yard_overseer", "rare",
                                 "arcane", ["Charged Rod", "Docked Pay", "Dazed", "Nobody Stops the Slips"]),
    "Rustjaw":                  ("vermin_sneaky", 44, 44, 1.8, "cs_boss_root_gnawer", "cs_boss_root_gnawer", "rare",
                                 "physical", ["Rusted Teeth", "Gnaw the Keel", "Gnawed", "The Hull Gives Way"]),
    "The Cinder Pour":          ("elemental_bruiser", 44, 44, 1.8, "sc_slagged_golem", "sc_slagged_golem", "rare",
                                 "fire", ["Molten Fist", "Pour", "Burning", "Cast in Slag"]),
    "Drillmaster Ophira Kell":  ("humanoid_warrior", 45, 45, 1.8, "ab_warmarshal", "ab_warmarshal", "rare",
                                 "physical", ["Drillmaster's Blade", "On My Count", "Dazed", "Fall In"]),
    "Lancer-Captain Dorne Mercer": ("humanoid_warrior", 47, 47, 1.8, "ab_lance_commander", "ab_lance_commander", "rare",
                                    "physical", ["Lance Charge", "Wheel About", "Ridden Down", "For the Rootcutter"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_drydock_reach_caves
BOLE_ROSTER = {
    "Pith Borer":               ("beast_basic", 41, 42, None, "wt_bark_borer", "wt_bark_borer", "beast",
                                 "physical", ["Boring Jaws", "Out of the Heartwood", "Splintered"]),
    "Hollow Sap-Leech":         ("vermin_swarm", 41, 42, None, "cs_sap_leech", "cs_sap_leech", "caster",
                                 "nature", ["Sap Drain", "Cling", "Stuck Fast"]),
    "Rot Treant":               ("elemental_bruiser", 41, 42, None, "wt_rot_treant", "wt_rot_treant", "bruiser",
                                 "nature", ["Rotten Bough", "Spores", "Entangled"]),
    "Grandfather Pith":         ("elemental_bruiser", 42, 42, 2.3, "cs_boss_rootmother", "cs_boss_rootmother", "boss",
                                 "nature", ["Rotting Grip", "The Roots Wake", "Bound in the Tangle",
                                            "The Whole Tree Breathes Out"]),
}
HOLD_ROSTER = {
    "Hold Salvager":            ("humanoid_rogue", 43, 44, None, "cs_veyl_salvager", "cs_veyl_salvager", "warrior",
                                 "physical", ["Cutting Hook", "Out of the Dark", "Bleeding"]),
    "Hold Cutthroat":           ("humanoid_rogue", 43, 44, None, "cs_salvage_bandit", "cs_salvage_bandit", "warrior",
                                 "physical", ["Knife in the Ribs", "Behind You", "Bleeding"]),
    "Bilge Rat":                ("vermin_swarm", 43, 44, None, "rat_plague_1", "rat_plague_1", "beast",
                                 "nature", ["Filthy Bite", "Out of the Bilge", "Festering"]),
    "Salvage-Master Idris Kade": ("humanoid_rogue", 44, 44, 2.5, "pirate_captain", "pirate_captain", "boss",
                                  "physical", ["Boarding Cutlass", "Strip the Hold", "Chained to the Keel",
                                               "Sell the Lot"]),
}
SLAG_ROSTER = {
    "Run Crawler":              ("elemental_bruiser", 44, 45, None, "dw_slag_crawler", "dw_slag_crawler", "bruiser",
                                 "fire", ["Molten Claws", "Down the Channel", "Burning"]),
    "Slag Sprite":              ("elemental_caster", 44, 45, None, "dg_scald_sprite", "dg_scald_sprite", "caster",
                                 "fire", ["Scald", "Flare Up", "Seared"]),
    "Clinker Golem":            ("elemental_bruiser", 44, 45, None, "uf_forge_golem", "uf_forge_golem", "warrior",
                                 "physical", ["Clinker Fist", "Shrug It Off", "Crushed"]),
    "Clinkerhide":              ("elemental_bruiser", 45, 45, 2.5, "ab_slag_colossus", "ab_slag_colossus", "boss",
                                 "fire", ["Slag Fist", "The Pit Boils", "Encased in Slag", "Everything Pours"]),
}
CAVE_ROSTERS = {BOLE: BOLE_ROSTER, HOLD: HOLD_ROSTER, SLAG: SLAG_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **BOLE_ROSTER, **HOLD_ROSTER, **SLAG_ROSTER}
ZONE_LEVELS = {DR: [40, 47], BOLE: [41, 42], HOLD: [43, 44], SLAG: [44, 45]}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE DRYDOCK REACH (generated by tools/build_drydock_reach_content.py; do not edit by hand)\n"
RULES_END = "    # END THE DRYDOCK REACH\n"


def write_sprite_rules():
    import re
    from tools import build_veyrward_march_content as VMC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = VMC.RULES_START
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
    if name == "Grandfather Pith":
        # the root ball binds you, the rot spreads, and at the end the whole tree breathes its spores out at once
        k.append(stun_hit("Bound in the Tangle", int(b * 0.5), cooldown=7, school="nature"))
        k.append(dot("Rotting Grip", int(b * 0.4), 4, 4, school="nature", dispel_type="disease"))
        k.append(heal("The Roots Wake", int(b * 0.6), cooldown=8, school="nature"))
        k.append(dict(dmg("The Whole Tree Breathes Out", int(b * 1.5), cooldown=99, school="nature", is_aoe=True),
                      hp_below=0.25))
    if name == "Salvage-Master Idris Kade":
        # he chains whoever reaches him to the keel, his crew strips you, and at the end he tries to blow the hold
        k.append(stun_hit("Chained to the Keel", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dot("Boarding Cutlass", int(b * 0.4), 4, 4, school="physical", dispel_type="bleed"))
        k.append(dmg("Strip the Hold", int(b * 1.0), cooldown=5, school="physical", is_aoe=True))
        k.append(dict(dmg("Sell the Lot", int(b * 1.6), cooldown=99, school="fire", is_aoe=True), hp_below=0.25))
    if name == "Clinkerhide":
        # it encases you in cooling slag, the pit boils over, and at the end everything in it pours at once
        k.append(stun_hit("Encased in Slag", int(b * 0.5), cooldown=7, school="fire"))
        k.append(dot("The Pit Boils", int(b * 0.45), 4, 4, school="fire", dispel_type="magic"))
        k.append(heal("Fed by the Run", int(b * 0.6), cooldown=8, school="fire"))
        k.append(dict(dmg("Everything Pours", int(b * 1.6), cooldown=99, school="fire", is_aoe=True), hp_below=0.25))
    return k


TABLES = {
    DR: {
        "open_zone": {"Timberyard Gull": 3, "Gnawer Lumber-Thief": 2, "Felling Gale-Hawk": 2},
        "subzones": {
            "The Timberyards": {"Timberyard Gull": 5, "Runaway Log-Hauler": 3, "Lumber Bark-Chewer": 4,
                                "Gnawer Lumber-Thief": 4, "Splinterqueen": 0},
            "The Felling": {"Windwood Treant": 4, "Felling Sap-Wraith": 4, "Felling Gale-Hawk": 4,
                            "Elder Thornbole": 0},
            "The Long Slips": {"Slip Enforcer": 5, "Hull Construct": 4, "Slip Repair Drone": 3, "Slip Storm-Hawk": 3,
                               "Foreman Grisholt": 0},
            "The Breakers' Yard": {"Breakyard Salvager": 5, "Scrap Brute": 4, "Breakyard Lookout": 3,
                                   "Gnawer Scrap-Diver": 4, "Rustjaw": 0},
            "The Foundry": {"Foundry Slag-Crawler": 5, "Foundry Spatter": 4, "Forge Golem": 3,
                            "Foundry Taskmaster": 3, "The Cinder Pour": 0},
            "The Admiralty Academy": {"Academy Cadet": 5, "Academy Duelist": 4, "Academy Storm-Caller": 4,
                                      "Drill Walker": 3, "Drillmaster Ophira Kell": 0},
            "The Great Slip": {"Great Slip Marine": 5, "Slip Bombardier": 4, "Great Slip Sentinel": 3,
                               "Flagship Hound": 4, "Lancer-Captain Dorne Mercer": 0},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Splinterqueen": [
        ("Splinterqueen's Mandible", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Heartwood Carapace", "chest", "of the Champion", ("a", "plate"), "str_physical"),
        ("Log-Stack Mantle", "shoulder", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Beetle-Shell Bracers", "wrist", "of the Owl", ("a", "leather"), "agi_int_hybrid")],
    "Elder Thornbole": [
        ("Thornbole's Bough", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Bark-Bound Girdle", "waist", "of the Defender", ("a", "plate"), "str_physical"),
        ("Windwood Leggings", "legs", "of the Restorer", ("a", "leather"), "spi_healer"),
        ("Felling-Ground Boots", "feet", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Foreman Grisholt": [
        ("Grisholt's Charged Rod", "main_hand", "of the Sorcerer", ("w", "mace_1h"), "int_caster"),
        ("Foreman's Docked-Pay Ledger", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Slip-Walker's Greaves", "legs", "of the Champion", ("a", "plate"), "str_physical"),
        ("Spine-Runner's Gloves", "hands", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Rustjaw": [
        ("Rustjaw's Fang", "main_hand", "of the Tiger", ("w", "fist_weapon"), "agi_physical"),
        ("Scrap-Plated Hauberk", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Keel-Gnawed Hood", "head", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Breakyard Signet", "ring", "of the Defender", None, "str_physical")],
    "The Cinder Pour": [
        ("Cinder-Poured Maul", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Slag-Glass Pendant", "neck", "of the Invoker", None, "int_caster"),
        ("Foundry Apron", "chest", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Quench-Cooled Coif", "head", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Drillmaster Ophira Kell": [
        ("Drillmaster's Blade", "main_hand", "of the Champion", ("w", "sword_1h"), "str_physical"),
        ("Parade-Ground Cloak", "back", "of the Monkey", None, "agi_physical"),
        ("Academy Lecturer's Robe", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Cadet's Mended Bracers", "wrist", "of the Prophet", ("a", "mail"), "spi_healer")],
    "Lancer-Captain Dorne Mercer": [
        ("Mercer's Great Lance", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Great Slip Pauldrons", "shoulder", "of the Defender", ("a", "plate"), "str_physical"),
        ("Rootcutter's Crossbow", "ranged", "of the Hunt", ("w", "crossbow"), "agi_physical"),
        ("Dockwatch Cowl", "head", "of the Physician", ("a", "leather"), "spi_healer")],
}
CAVE_POOLS = {
    "Grandfather Pith": [
        ("Pith-Heart Staff", "two_hand", "of the Restorer", ("w", "staff"), "spi_healer"),
        ("Tangle-Root Vest", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Hollow Bole Greathelm", "head", "of the Champion", ("a", "plate"), "str_physical"),
        ("Rotwood Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster")],
    "Salvage-Master Idris Kade": [
        ("Kade's Boarding Cutlass", "main_hand", "of the Assassin", ("w", "sword_1h"), "agi_physical"),
        ("Salvage-Master's Coat", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Bilge-Stained Gloves", "hands", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Condemned Hull Buckler", "off_hand", "of the Defender", ("w", "shield"), "str_physical")],
    "Clinkerhide": [
        ("Clinkerhide's Core", "off_hand", "of the Invoker", ("w", "tome"), "int_caster"),
        ("Slag-Run Sabatons", "feet", "of the Champion", ("a", "plate"), "str_physical"),
        ("Casting-Pit Leggings", "legs", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Clinker-Studded Belt", "waist", "of the Hunt", ("a", "mail"), "agi_physical")],
}

#: gathering at 40-47: mithril and truesilver in the islands' rock; sungrass, purple lotus, khadgar's whisker and
#: goldthorn where anything grows, firebloom round the Foundry's heat; duskwood and bloodwood in the Felling
NODES = {
    "drydock_reach": {"slots": 24, "active_percent": 0.5, "table": {
        "herb_sungrass": 2, "herb_purple_lotus": 2, "herb_khadgar": 2, "herb_goldthorn": 2, "herb_firebloom": 1,
        "ore_mithril": 3, "ore_truesilver": 2, "ore_gold": 1,
        "wood_duskwood_stump": 2, "wood_bloodwood_tree": 1}},
}
FISH_LEVELS = {"drydock_reach": (40, 47)}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_drydock_reach as N
    declared = {s[0] for s in N.SUBZONES}
    if set(TABLES[DR]["subzones"]) != declared:
        bad.append(f"{DR}: subzones disagree with the map: {sorted(set(TABLES[DR]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_drydock_reach_caves as CC
    for cave, build, mapped in ((BOLE, CC.build_bole_full, CC.BOLE_BOSSES),
                                (HOLD, CC.build_hold_full, CC.HOLD_BOSSES),
                                (SLAG, CC.build_slag_full, CC.SLAG_BOSSES)):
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
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "dri_")
    b_loot, brow = build_loot({"Grandfather Pith": CAVE_POOLS["Grandfather Pith"]}, BOLE_ROSTER, 2, "drb_")
    h_loot, hrow = build_loot({"Salvage-Master Idris Kade": CAVE_POOLS["Salvage-Master Idris Kade"]}, HOLD_ROSTER, 3,
                              "drb_")
    s_loot, srow = build_loot({"Clinkerhide": CAVE_POOLS["Clinkerhide"]}, SLAG_ROSTER, 3, "drb_")
    cave_loot = {**b_loot, **h_loot, **s_loot}
    crow = brow + hrow + srow
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + crow)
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
            (RARE_LOOT, rare_loot, "The Drydock Reach's open-world rares (40-47). ONE item per kill from the rare's "
                                   "four; item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Reach's caves: Grandfather Pith (the Hollow Bole, 42, item level "
                                   "+ 2), Salvage-Master Idris Kade (the Ballast Hold, 44, + 3) and Clinkerhide (the "
                                   "Slag Run, 45, + 3). ONE item per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_drydock_reach_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(BOLE_ROSTER)} in the Bole, "
          f"{len(HOLD_ROSTER)} in the Hold, {len(SLAG_ROSTER)} in the Run; {len(rows) + len(crow)} items; "
          f"gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
