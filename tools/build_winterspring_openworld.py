#!/usr/bin/env python3
"""Winterspring's open-world creatures, rares, encounter tables, rare loot and gathering. Idempotent.

    PYTHONPATH=. python3 tools/build_winterspring_openworld.py

docs/winterspring_brief.md. Three separate threats (Kyle, 4 Dec 2026): the Winterfall furbolgs gone bad, the blue
dragonflight at Mazthoril and the demons in Darkwhisper Gorge, none of them to do with the others. Round them, the
wild of a land that's half Winterspring and half the Yukon: frostsabers, Shardtooth bears, grizzlies, wolves, elk and
caribou, chimaeras at the hot springs, yetis and giants in the hills, owls in the old spruce, and a woolly mammoth or
two the thaw let go. Sprites are the game's own (Kyle: "Use what we have before adding more art").

    WINTERSPRING WEST (55-57)
      The Spruce Barrens      Shardtooth bears and snow wolves                        rare: Old Spruceback
      Lake Kel'Theril, its Ruins   the Highborne who never left                       rare: Archmage Vaelthas
      Winterfall Hollow       the first Winterfall camp gone bad
      Frostfire Hot Springs   chimaeras in the steam                                 rare: The Frostfire Matriarch
      Starfall Village, Timbermaw Post   safe
    WINTERSPRING EAST (56-58)
      Owl Wing Thicket        the great owls' roost and the thicket's wisps           rare: Old Moonfeather
      Winterfall Village      the Winterfall's home, and the rot at its worst         rare: Ursol'tak the Rotted
      The Muskeg              caribou, wolves and the bog's toads
      The Ice Thistle Hills   yetis and Frostmaul giants                              rare: Ragecrag the Frostmaul
      Frostwhisper Gorge      the cold's own wraiths
    WINTERSPRING NORTH (58-60)
      Frostsaber Rock         the frostsabers' ground                                 rare: Pale Queen Ishaara
      The Braided Flats       grizzlies and river wolves                              rare: Scarback
      The Slumps              mammoths the thaw let go                                rare: The Thawed Matriarch
      The High Glacier        ice revenants and the giants under the peaks
      The Deeps' doors        the Winterfall guarding their dens
    WINTERSPRING SOUTH (58-60)
      The Mazthoril Slopes    the blue dragonflight                                   rare: Azurescale
      The Darkwhisper Approach  the demons out of the gorge                           rare: Vathrax the Gatebreaker
      The Glacier Foot        meltwater elementals and yetis                          rare: Old Meltmaw
      The Hyjal Border        wisps and the border's ancient sentries
      The Frostsaber Run      frostsabers on the open snow

THE NUMBERS are the game's 50s open world: trash basic 4L - 10, a rare's 10L - 200 at boss multiplier 2.2. Rares sit
in subzone tables at weight 0, one item from four, item level = the rare's level + 3.

GATHERING is the 50s tier and nothing above it (Kyle: "this isnt a pure 60 zone so no end-game frontier nodes";
tools/qa_gathering_legality.py holds it): icecap first, as Winterspring always had it, then dreamfoil, golden sansam,
thorium and the frost woods. West (55-57) can't reach icecap yet
(tools/retable_gathering_nodes.py), so it grows blindweed there instead.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_tempest_openworld import enrage, stun, shield  # noqa: E402

LOOT = ROOT / "data/loot/winterspring_rare_loot.json"
WEST, EAST, NORTH, SOUTH = "Winterspring West", "Winterspring East", "Winterspring North", "Winterspring South"


def T(level):
    return 4 * level - 10


def B(level):
    return 10 * level - 200


#: name -> (template, lo, hi, rare multiplier or None, sprite, kit shape, school, [three ability names])
ROSTER = {
    # ---------------------------------------------------------------- Winterspring West (55-57)
    "Winterspring Snow Wolf":   ("beast_fast", 55, 56, None, "az_timber_wolf", "beast", "physical",
                                 ["Bite", "Pack Lunge", "Hamstring"]),
    "Shardtooth Bear":          ("beast_large", 55, 57, None, "bear_3", "warrior", "physical",
                                 ["Maul", "Shardtooth Bite", "Thick Winter Fur"]),
    "Winterspring Screecher":   ("beast_fast", 55, 56, None, "ps_fen_owl", "beast", "physical",
                                 ["Talon", "Screech", "Raking Dive"]),
    "Boreal Bull Elk":          ("beast_large", 55, 56, None, "st_bull_elk", "bruiser", "physical",
                                 ["Antler Gore", "Trample", "Rutting Bellow"]),
    "Kel'Theril Apparition":    ("undead_caster", 55, 57, None, "az_ghost_noble", "caster", "frost",
                                 ["Frozen Touch", "Ten Thousand Winters", "Highborne Chill"]),
    "Lingering Highborne":      ("undead_caster", 56, 57, None, "az_ghost_handmaiden", "caster", "arcane",
                                 ["Arcane Wisp", "Lament for the Lake", "Faded Curse"]),
    "Kel'Theril Ward-Construct": ("elemental_bruiser", 56, 57, None, "az_arcane_construct", "bruiser", "arcane",
                                  ["Warding Fist", "Arcane Pulse", "Mana Lock"]),
    "Winterfall Runner":        ("humanoid_rogue", 55, 56, None, "furbolg", "beast", "nature",
                                 ["Claw", "Ambush", "Rotting Scratch"]),
    "Winterfall Mystic":        ("humanoid_caster", 55, 57, None, "az_rot_shaman", "caster", "nature",
                                 ["Rot Bolt", "Spreading Rot", "Fouled Spirit"]),
    "Winterfall Ravager":       ("humanoid_warrior", 56, 57, None, "az_rot_furbolg", "warrior", "physical",
                                 ["Rending Claw", "Mad Swipe", "Rot-Thick Hide"]),
    "Frostfire Chimaera":       ("beast_large", 56, 57, None, "fe_chimaera", "bruiser", "nature",
                                 ["Twin Bite", "Steaming Breath", "Venom Mist"]),
    "Old Spruceback":           ("beast_large", 57, 57, 2.2, "bear_4", "rare", "physical",
                                 ["Spruceback Maul", "Ground Shaker", "Pinned in the Snow", "Old Bear's Rage"]),
    "Archmage Vaelthas":        ("undead_caster", 57, 57, 2.2, "az_ghost_arcanist", "rare", "frost",
                                 ["Ten Thousand Winters", "The Lake Freezes", "Frozen in Time", "Highborne Ward"]),
    "The Frostfire Matriarch":  ("beast_large", 57, 57, 2.2, "fe_chimaera_matriarch", "rare", "nature",
                                 ["Matriarch's Bite", "Scalding Breath", "Coiled Tail", "Brood's Fury"]),
    # ---------------------------------------------------------------- Winterspring East (56-58)
    "Owl Wing Great Owl":       ("beast_fast", 56, 57, None, "st_canopy_owl", "beast", "physical",
                                 ["Talon Rake", "Silent Dive", "Torn Wing"]),
    "Owl Wing Screecher":       ("beast_fast", 56, 57, None, "ps_fen_owl", "beast", "physical",
                                 ["Peck", "Deafening Screech", "Raking Claws"]),
    "Thicket Wisp":             ("elemental_caster", 56, 57, None, "wisp_2", "caster", "nature",
                                 ["Wisp Light", "Glimmer Burst", "Drain Warmth"]),
    "Winterfall Ursa":          ("humanoid_warrior", 57, 58, None, "az_rot_furbolg", "warrior", "physical",
                                 ["Ursa's Maul", "Cleave", "Thickened Hide"]),
    "Winterfall Shaman":        ("humanoid_caster", 57, 58, None, "az_rot_shaman", "caster", "nature",
                                 ["Rot Bolt", "Corrupted Totem", "Rot in the Blood"]),
    "Winterfall Den Watcher":   ("humanoid_ranged", 56, 58, None, "furbolg", "warrior", "physical",
                                 ["Thrown Spear", "Aimed Throw", "Den Guard"]),
    "Rot-Fed Bear":             ("beast_large", 56, 58, None, "fw_fel_bear", "bruiser", "nature",
                                 ["Rotten Maul", "Festering Roar", "Sickened"]),
    "Barren-Ground Caribou":    ("beast_large", 56, 57, None, "ps_giant_elk", "bruiser", "physical",
                                 ["Antler Sweep", "Stampede", "Herd's Bellow"]),
    "Muskeg Wolf":              ("beast_fast", 56, 57, None, "fe_longtooth_wolf", "beast", "physical",
                                 ["Bite", "Bog Lunge", "Torn Flank"]),
    "Muskeg Toad":              ("beast_basic", 56, 57, None, "toad_giant", "beast", "nature",
                                 ["Tongue Lash", "Bog Spit", "Swamp Venom"]),
    "Ice Thistle Patriarch":    ("beast_large", 57, 58, None, "yeti_2", "warrior", "frost",
                                 ["Patriarch's Pound", "Snow Slam", "Thick Frost Fur"]),
    "Ice Thistle Ravager":      ("beast_large", 57, 58, None, "yeti_1", "bruiser", "frost",
                                 ["Ravage", "Frost Roar", "Snowblind"]),
    "Frostmaul Giant":          ("elemental_bruiser", 57, 58, None, "mountain_giant_granite", "bruiser", "physical",
                                 ["Boulder Fist", "Quake", "Crushed Underfoot"]),
    "Frostwhisper Wraith":      ("undead_caster", 57, 58, None, "wraith_pale", "caster", "frost",
                                 ["Whisper of Ice", "Cold Wail", "Numbing Dread"]),
    "Old Moonfeather":          ("beast_fast", 58, 58, 2.2, "st_canopy_owl", "rare", "arcane",
                                 ["Moonfeather Talons", "Starfall Dive", "Hypnotic Eyes", "Feathered Ward"]),
    "Ursol'tak the Rotted":     ("humanoid_warrior", 58, 58, 2.2, "az_rot_furbolg", "rare", "nature",
                                 ["Rotted Maul", "Spreading Rot", "Bowled Over", "Rot-Fury"]),
    "Ragecrag the Frostmaul":   ("elemental_bruiser", 58, 58, 2.2, "mountain_giant_granite", "rare", "physical",
                                 ["Ragecrag's Fist", "Avalanche", "Buried", "Mountain's Anger"]),
    # ---------------------------------------------------------------- Winterspring North (58-60)
    "Frostsaber Stalker":       ("beast_fast", 58, 59, None, "saber_cat", "beast", "physical",
                                 ["Rake", "Pounce", "Rending Claws"]),
    "Frostsaber Huntress":      ("beast_fast", 58, 60, None, "cs_canopy_lynx", "beast", "frost",
                                 ["Frost Claw", "Leap", "Frostbitten Wound"]),
    "Flats Grizzly":            ("beast_large", 58, 59, None, "bear_5", "warrior", "physical",
                                 ["Grizzly Maul", "Swat", "Hunker Down"]),
    "Glacial River Wolf":       ("beast_fast", 58, 59, None, "az_timber_wolf", "beast", "physical",
                                 ["Bite", "River Lunge", "Torn Flank"]),
    "Thawed Woolly Mammoth":    ("beast_large", 59, 60, None, "ps_woolly_mammoth", "bruiser", "physical",
                                 ["Tusk Sweep", "Stampede", "Trumpeting Roar"]),
    "Glacier Revenant":         ("elemental_bruiser", 59, 60, None, "sk_crystal_elemental", "bruiser", "frost",
                                 ["Ice Fist", "Calving Crash", "Frozen Joints"]),
    "High Glacier Giant":       ("elemental_bruiser", 59, 60, None, "mountain_giant_granite", "bruiser", "physical",
                                 ["Serac Slam", "Avalanche Stomp", "Snowed Under"]),
    "Winterfall Doorguard":     ("humanoid_warrior", 58, 59, None, "az_rot_furbolg", "warrior", "physical",
                                 ["Doorguard's Club", "Bash", "Hold the Den"]),
    "Winterfall Rot-Tender":    ("humanoid_caster", 58, 59, None, "az_rot_shaman", "caster", "nature",
                                 ["Rot Bolt", "Tend the Rot", "Festering Curse"]),
    "Pale Queen Ishaara":       ("beast_fast", 60, 60, 2.2, "saber_cat", "rare", "frost",
                                 ["Queen's Claws", "Frost Pounce", "Pinned by the Throat", "Pale Ward"]),
    "Scarback":                 ("beast_large", 59, 59, 2.2, "bear_6", "rare", "physical",
                                 ["Scarback's Maul", "River Roar", "Dragged Under", "Old Wounds"]),
    "The Thawed Matriarch":     ("beast_large", 60, 60, 2.2, "ps_boss_mammoth_matriarch", "rare", "physical",
                                 ["Ancient Tusks", "The Ground Gives Way", "Crushed", "Ten Thousand Years Asleep"]),
    # ---------------------------------------------------------------- Winterspring South (58-60)
    "Moraine Stone Elemental":  ("elemental_bruiser", 58, 59, None, "elemental_earth_1", "bruiser", "physical",
                                 ["Rubble Fist", "Rockslide", "Gravel Hide"]),
    "Moraine Wolf":             ("beast_fast", 58, 59, None, "fe_longtooth_wolf", "beast", "physical",
                                 ["Bite", "Rock-Leap", "Torn Flank"]),
    "Meltwater Elemental":      ("elemental_caster", 58, 60, None, "elemental_water", "caster", "frost",
                                 ["Meltwater Bolt", "Flood", "Chilled to the Bone"]),
    "Icefall Yeti":             ("beast_large", 59, 60, None, "yeti_1", "warrior", "frost",
                                 ["Icefall Pound", "Snowball Hurl", "Frost-Thick Fur"]),
    "Mazthoril Whelp":          ("beast_fast", 58, 59, None, "az_blue_whelp", "beast", "frost",
                                 ["Frost Bite", "Frost Breath", "Chilled"]),
    "Mazthoril Drake":          ("beast_large", 59, 60, None, "az_blue_drake", "bruiser", "arcane",
                                 ["Azure Claw", "Arcane Breath", "Wing Buffet"]),
    "Mazthoril Dragonspawn":    ("humanoid_warrior", 59, 60, None, "az_blue_dragonspawn", "warrior", "arcane",
                                 ["Leyward Glaive", "Arcane Sweep", "Warder's Stand"]),
    "Hyjal Border Wisp":        ("elemental_caster", 58, 59, None, "wisp_1", "caster", "nature",
                                 ["Wisp Light", "Ancient Glimmer", "Drain Warmth"]),
    "Hyjal Border Sentry":      ("elemental_bruiser", 59, 60, None, "az_autumn_treant", "bruiser", "nature",
                                 ["Branch Slam", "Root Grip", "Barkskin"]),
    "Darkwhisper Felguard":     ("humanoid_warrior", 59, 60, None, "fw_felguard", "warrior", "fire",
                                 ["Fel Axe", "Cleaving Strike", "Fel Armor"]),
    "Darkwhisper Imp":          ("demon_caster", 58, 59, None, "imp_1", "caster", "fire",
                                 ["Firebolt", "Fire Burst", "Immolate"]),
    "Darkwhisper Doomguard":    ("humanoid_warrior", 59, 60, None, "doomguard_1", "bruiser", "fire",
                                 ["Doom Blade", "War Stomp", "Cripple"]),
    "Gorge Infernal":           ("elemental_bruiser", 59, 60, None, "fw_infernal", "bruiser", "fire",
                                 ["Infernal Fist", "Immolation Aura", "Molten Hide"]),
    "Frostsaber Prowler":       ("beast_fast", 58, 59, None, "saber_cat", "beast", "physical",
                                 ["Rake", "Pounce", "Bleeding Claws"]),
    "Azurescale":               ("beast_large", 60, 60, 2.2, "az_blue_drake", "rare", "arcane",
                                 ["Azurescale's Claw", "Arcane Breath", "Wing-Buffeted", "Leyline Shield"]),
    "Vathrax the Gatebreaker":  ("humanoid_warrior", 60, 60, 2.2, "fw_doomguard", "rare", "fire",
                                 ["Gatebreaker", "Fel Wave", "Doom", "Breaking Through"]),
    "Old Meltmaw":              ("beast_large", 59, 59, 2.2, "yeti_2", "rare", "frost",
                                 ["Meltmaw's Fist", "Icefall", "Buried in Snow", "Old Yeti's Rage"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}


def kit(name):
    template, lo, hi, mult, _s, shape, school, names = ROSTER[name]
    t = T(hi)
    s = school
    dispel = {"nature": "poison", "shadow": "curse"}.get(s, "magic")
    if shape == "beast":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                dot(names[2], int(t * 0.27), 3, 3, school=s, **({"dispel_type": dispel} if s != "physical" else {}))]
    if shape == "warrior":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                buff(names[2], 6, 3, {"armor": 220})]
    if shape == "caster":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.84), cooldown=5, school=s, is_aoe=True),
                dot(names[2], int(t * 0.27), 3, 3, school=s, dispel_type=dispel)]
    if shape == "bruiser":
        return [dmg(names[0], t + 10, school=s), dmg(names[1], int(t * 0.84), cooldown=4, school=s, is_aoe=True),
                debuff(names[2], 5, 2, {"dodge_rating": -24}, school=s)]
    b = B(hi)
    last = (shield(names[3], int(b * 1.2), school=s) if s in ("arcane", "frost") else enrage(names[3], int(b * 0.15), s))
    return [dmg(names[0], b, school=s), dmg(names[1], int(b * 0.8), cooldown=4, school=s, is_aoe=True),
            stun(names[2], int(b * 0.85), cooldown=5, school=s), dmg(f"{names[0]}, Again", int(b * 1.7), cooldown=5,
                                                                   school=s), last]


WEST_OPEN = {"Winterspring Snow Wolf": 4, "Shardtooth Bear": 3, "Winterspring Screecher": 3, "Boreal Bull Elk": 3}
EAST_OPEN = {"Muskeg Wolf": 3, "Barren-Ground Caribou": 3, "Owl Wing Screecher": 2, "Ice Thistle Ravager": 2}
NORTH_OPEN = {"Frostsaber Stalker": 3, "Glacial River Wolf": 4, "Flats Grizzly": 2, "Thawed Woolly Mammoth": 2}
SOUTH_OPEN = {"Moraine Wolf": 4, "Frostsaber Prowler": 3, "Moraine Stone Elemental": 3}

TABLES = {
    WEST: {
        "open_zone": WEST_OPEN,
        "subzones": {
            "The Snowfields": WEST_OPEN,
            "The Spruce Barrens": {"Shardtooth Bear": 5, "Winterspring Snow Wolf": 4, "Old Spruceback": 0},
            "Lake Kel'Theril": {"Kel'Theril Apparition": 5, "Lingering Highborne": 4},
            "The Ruins of Kel'Theril": {"Kel'Theril Apparition": 4, "Lingering Highborne": 4,
                                        "Kel'Theril Ward-Construct": 4, "Archmage Vaelthas": 0},
            "Starfall Village": None,
            "Moonglade Pass": {"Winterspring Snow Wolf": 5, "Winterspring Screecher": 4},
            "Winterfall Hollow": {"Winterfall Runner": 5, "Winterfall Mystic": 4, "Winterfall Ravager": 4},
            "Frostfire Hot Springs": {"Frostfire Chimaera": 5, "Boreal Bull Elk": 2, "The Frostfire Matriarch": 0},
            "Timbermaw Post": None,
            "The Tunnel Mouth": {"Winterspring Snow Wolf": 4, "Shardtooth Bear": 3},
            "The Everlook Road": {"Winterspring Snow Wolf": 4, "Boreal Bull Elk": 3},
        },
    },
    EAST: {
        "open_zone": EAST_OPEN,
        "subzones": {
            "The Frozen Reach": EAST_OPEN,
            "The Everlook Road": {"Muskeg Wolf": 4, "Barren-Ground Caribou": 3},
            "Owl Wing Thicket": {"Owl Wing Great Owl": 5, "Owl Wing Screecher": 4, "Thicket Wisp": 4,
                                 "Old Moonfeather": 0},
            "Winterfall Village": {"Winterfall Ursa": 5, "Winterfall Shaman": 4, "Winterfall Den Watcher": 4,
                                   "Ursol'tak the Rotted": 0},
            "The Winterfall Creek": {"Rot-Fed Bear": 5, "Winterfall Den Watcher": 3},
            "The Muskeg": {"Barren-Ground Caribou": 5, "Muskeg Wolf": 4, "Muskeg Toad": 4},
            "The Ice Thistle Hills": {"Ice Thistle Patriarch": 4, "Ice Thistle Ravager": 5, "Frostmaul Giant": 3,
                                      "Ragecrag the Frostmaul": 0},
            "Frostwhisper Gorge": {"Frostwhisper Wraith": 6},
        },
    },
    NORTH: {
        "open_zone": NORTH_OPEN,
        "subzones": {
            "The Frozen North": NORTH_OPEN,
            "The Braided Flats": {"Flats Grizzly": 5, "Glacial River Wolf": 4, "Scarback": 0},
            "The Trapline": {"Glacial River Wolf": 4, "Frostsaber Stalker": 2},
            "Frostsaber Rock": {"Frostsaber Stalker": 5, "Frostsaber Huntress": 5, "Pale Queen Ishaara": 0},
            "The High Glacier": {"Glacier Revenant": 5, "High Glacier Giant": 4},
            "The Slumps": {"Thawed Woolly Mammoth": 5, "Glacial River Wolf": 2, "The Thawed Matriarch": 0},
            "The Deeps' West Door": {"Winterfall Doorguard": 5, "Winterfall Rot-Tender": 4},
            "The Deeps' East Door": {"Winterfall Doorguard": 5, "Winterfall Rot-Tender": 4},
        },
    },
    SOUTH: {
        "open_zone": SOUTH_OPEN,
        "subzones": {
            "The Southern Snows": SOUTH_OPEN,
            "The Moraine": {"Moraine Stone Elemental": 5, "Moraine Wolf": 4},
            "The Glacier Foot": {"Meltwater Elemental": 5, "Icefall Yeti": 4, "Old Meltmaw": 0},
            "The Mazthoril Slopes": {"Mazthoril Whelp": 5, "Mazthoril Drake": 3, "Mazthoril Dragonspawn": 4,
                                     "Azurescale": 0},
            "The Hyjal Border": {"Hyjal Border Wisp": 5, "Hyjal Border Sentry": 4},
            "The Darkwhisper Approach": {"Darkwhisper Felguard": 4, "Darkwhisper Imp": 5, "Darkwhisper Doomguard": 3,
                                         "Gorge Infernal": 3, "Vathrax the Gatebreaker": 0},
            "The Frostsaber Run": {"Frostsaber Prowler": 6, "Moraine Wolf": 2},
        },
    },
}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Old Spruceback": [
        ("Spruceback Hide Vest", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Barrens Bearclaw Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Sap-Stained Sash", "waist", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Old Bear's Tooth", "neck", "of the Hunt", None, "agi_int_hybrid")],
    "Archmage Vaelthas": [
        ("Vaelthas's Frozen Cowl", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Kel'Theril Spellstaff", "main_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Lakeshore Warden's Girdle", "waist", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Highborne Ice-Mail Leggings", "legs", "of the Owl", ("a", "mail"), "spi_healer")],
    "The Frostfire Matriarch": [
        ("Chimaera-Scale Spaulders", "shoulder", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Steam-Cured Leggings", "legs", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Twin-Fang Ripper", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Hotspring Silk Gloves", "hands", "of the Physician", ("a", "cloth"), "spi_healer")],
    "Old Moonfeather": [
        ("Moonfeather Mantle", "shoulder", "of the Prophet", ("a", "leather"), "spi_healer"),
        ("Owl Wing Wraps", "wrist", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Talon of the Thicket", "ranged", "of the Hunt", ("w", "bow"), "agi_physical"),
        ("Night-Eye Ring", "ring", "of the Wolf", None, "agi_int_hybrid")],
    "Ursol'tak the Rotted": [
        ("Ursol'tak's Rot-Club", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Rotted Totem Shield", "off_hand", "of the Gorilla", ("w", "shield"), "str_int_hybrid"),
        ("Village Elder's Treads", "feet", "of the Owl", ("a", "mail"), "spi_healer"),
        ("Winterfall Furhood", "head", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Ragecrag the Frostmaul": [
        ("Frostmaul Knuckle Ring", "ring", "of the Bear", None, "str_physical"),
        ("Avalanche-Plate Girdle", "waist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Ice Thistle Woven Boots", "feet", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Giant's Gravel Bracers", "wrist", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Pale Queen Ishaara": [
        ("Pale Queen's Pelt", "back", "of the Monkey", None, "agi_physical"),
        ("Frostsaber Fang Blade", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Rockshelf Mantle", "shoulder", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Saber-Stalker Boots", "feet", "of the Wolf", ("a", "leather"), "agi_int_hybrid")],
    "Scarback": [
        ("Scarback's Torn Hide", "chest", "of the Bear", ("a", "leather"), "agi_physical"),
        ("River-Crossing Waders", "legs", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Grizzly-Claw Gauntlets", "hands", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Gravel-Bar Pendant", "neck", "of the Invoker", None, "int_caster")],
    "The Thawed Matriarch": [
        ("Tusk of the Long Sleep", "main_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Permafrost Robe", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Mammoth-Wool Leggings", "legs", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Matriarch's Ivory Band", "ring", "of the Owl", None, "spi_healer")],
    "Azurescale": [
        ("Azurescale Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Leyward Drake-Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Mazthoril Spellblade", "main_hand", "of the Invoker", ("w", "sword_1h"), "int_caster"),
        ("Dragon-Watcher's Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Vathrax the Gatebreaker": [
        ("Gatebreaker's Greataxe", "main_hand", "of the Bear", ("w", "axe_2h"), "str_physical"),
        ("Fel-Scorched Legplates", "legs", "of the Champion", ("a", "plate"), "str_physical"),
        ("Darkwhisper Ward Sash", "waist", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Gorge-Watcher's Hood", "head", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Old Meltmaw": [
        ("Meltmaw's Shaggy Mantle", "shoulder", "of the Bear", ("a", "plate"), "str_physical"),
        ("Icefall Walker's Boots", "feet", "of the Owl", ("a", "mail"), "spi_healer"),
        ("Glacier-Foot Cord", "waist", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Meltwater Crystal", "neck", "of the Sorcerer", None, "int_caster")],
}

#: gathering: the 50s tier only (not pure 60: no post-game material, tools/qa_gathering_legality.py), icecap first
NODES = {
    "winterspring_west": {"slots": 24, "active_percent": 0.42, "table": {      # icecap is past 55-57's reach
        "herb_dreamfoil": 3, "herb_golden_sansam": 2, "herb_blindweed": 4,
        "ore_thorium": 4, "ore_truesilver": 2, "ore_ashen_steel": 2,
        "wood_frostheart_tree": 4, "wood_starleaf_tree": 2}},
    "winterspring_east": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_icecap": 4, "herb_dreamfoil": 3, "herb_golden_sansam": 2,
        "ore_thorium": 4, "ore_ashen_steel": 2, "ore_truesilver": 1,
        "wood_frostheart_tree": 4, "wood_stormoak_tree": 2}},
    "winterspring_north": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_icecap": 5, "herb_dreamfoil": 2, "herb_black_lotus": 1,
        "ore_thorium": 3, "ore_ashen_steel": 3, "ore_elementium": 1,
        "wood_frostheart_tree": 4}},
    "winterspring_south": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_icecap": 4, "herb_golden_sansam": 2, "herb_dreamfoil": 2,
        "ore_thorium": 3, "ore_ashen_steel": 3, "ore_elementium": 2, "ore_dark_iron": 1,
        "wood_frostheart_tree": 3, "wood_stormoak_tree": 2}},
}


def build_loot():
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows = {}, []
    for rare, items in POOLS.items():
        ilvl = ROSTER[rare][2] + 3
        built = []
        for (name, slot, suffix, typ, template) in items:
            kw = {}
            if typ and typ[0] == "a":
                kw["armor_type"] = typ[1]
            elif typ:
                kw["weapon_type"] = typ[1]
            d = make(name, slot, suffix, ilvl, "", **kw)
            d.pop("flavor_text", None)
            d["stat_template"] = template
            d["item_id"] = "wsw_" + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[rare] = built
    return out, rows


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("winterspring_rare_loot.json"):
            continue
        s = Path(p).read_text(encoding="utf-8")
        names.update(re.findall(r'"name": "([^"]+)"', s))
    return names


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from tools import (handbuilt_winterspring_west as W, handbuilt_winterspring_east as E,
                       handbuilt_winterspring_north as N, handbuilt_winterspring_south as S)
    bad = []
    for zone, mod in ((WEST, W), (EAST, E), (NORTH, N), (SOUTH, S)):
        declared = {s[0] for s in mod.SUBZONES}
        if set(TABLES[zone]["subzones"]) != declared:
            bad.append(f"{zone} subzones disagree with the map: {sorted(set(TABLES[zone]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        if RARES & set(t["open_zone"]):
            bad.append("a rare is in an open-zone table")
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        if not (ROOT / "assets/creatures" / f"{r[4]}.png").exists():
            bad.append(f"{name}'s sprite {r[4]} is not on disk")
        prev = existing.get(name)
        if prev and prev.get("ability_kit") != kit_slug(name):
            bad.append(f"{name} is already a different creature in creatures.json")
    names = [i["name"] for v in loot.values() for i in v]
    if len(names) != len(set(names)):
        bad.append("duplicate item names in the rare pools")
    clash = sorted(set(names) & _other_item_names())
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
    return bad


def main():
    loot, rows = build_loot()
    bad = check(loot) + loot_audit(rows)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(json.loads(raw), raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: ({"name": s, "safe": True, "creatures": {}} if c is None else
                                 {"name": s, "creatures": dict(c)}) for s, c in table["subzones"].items()}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""),
                          encoding="utf-8")
    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    fish = (nd["zones"].get("east_azshara") or nd["zones"].get("north_felwood") or {}).get("fishing")
    for key, pool in NODES.items():
        nd["zones"][key] = dict(pool, **({"fishing": fish} if fish else {}))
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": ("Winterspring's open-world rares (55-60). ONE item per kill from the rare's four; item_level = "
                      "the rare's level + 3. Hand-authored in tools/build_winterspring_openworld.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**__import__("os").environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(RARES)} rares) over {len(TABLES)} maps; {len(rows)} rare items; "
          f"gathering on {', '.join(NODES)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
