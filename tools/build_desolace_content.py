#!/usr/bin/env python3
"""Desolace's creatures: the open world, its rares and rare loot, encounter tables, zone levels and gathering. The caves
and dungeons come with their own builders. Idempotent.

    PYTHONPATH=. python3 tools/build_desolace_content.py

claude/desolace_brief.md. Kyle, 20 Dec 2026: Desolace is 30-40 over three maps (North 30-33, Middle 33-37, South
37-40), Death Valley is the graft, and the story is the centaur clans' war, the demons at Mannoroc Coven, something
waking in the Kodo Graveyard and the Burning Blade in Thunder Axe Fortress. Each map has one identity (the brief's
"Making it not boring"). This file has all three maps.

DESOLACE NORTH, THE BURNING ROAD (30-33): the Kolkar raiding the road and holding the last spring in the north-west, the
Burning Blade's camps under Thunder Axe Ridge and the demons they've bound, ley hunters nosing through the Highborne
ruins at Ethel Rethor, the graft's first badland in the Golden Breaks, and kodo strays that never reached the Graveyard.

SPRITES: the game's own (Kyle, 20 Dec 2026: "use existing for what we can"): the Kolkar, the Burning Blade grunts and
warlocks, the Felwood imps and voidwalkers, the Azshara ley beast and ghosts, scorpions, vultures, hyenas, basilisks.
Kyle's DS3 centaur are the Middle's clans.

THE NUMBERS follow the Badlands (tools/build_badlands_content.py): trash basic 4L - 10, a rare's basic 9L - 30, rares at
multiplier 1.8. LOOT: one item a kill from four, item level = the rare's level + 3, spread over the armour types and
the stat templates.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_tempest_openworld import enrage, stun, shield  # noqa: E402

RARE_LOOT = ROOT / "data/loot/desolace_rare_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
NORTH = "Desolace North"
MIDDLE = "Desolace Middle"
SOUTH = "Desolace South"
ZONE_LEVELS = {NORTH: [30, 33], MIDDLE: [33, 37], SOUTH: [37, 40], "Shadowprey Village": [30, 40]}   # the town covers the zone


def T(level):
    return 4 * level - 10


def B(level):
    return 9 * level - 30


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
ROSTER = {
    # ================================================================ Desolace North (30-33)
    "Waste Scorpid":          ("beast_large", 30, 31, None, "scorpion", "beast", "nature",
                               ["Pincer", "Tail Sting", "Grey Venom"], NORTH),
    "Desolace Vulture":       ("beast_fast", 30, 31, None, "vulture_1", "beast", "physical",
                               ["Peck", "Diving Rake", "Carrion Rot"], NORTH),
    "Ashen Hyena":            ("beast_fast", 30, 31, None, "hyena_1", "beast", "physical",
                               ["Bite", "Cackling Lunge", "Torn Flank"], NORTH),
    "Kolkar Waylayer":        ("humanoid_warrior", 30, 31, None, "centaur_1", "warrior", "physical",
                               ["Spear Thrust", "Trampling Charge", "Hide Shield"], NORTH),
    "Kolkar Road Raider":     ("humanoid_ranged", 31, 32, None, "centaur_3", "warrior", "physical",
                               ["Arrow", "Ride-By Shot", "Light Hooves"], NORTH),
    "Bonepicker Vulture":     ("beast_fast", 31, 32, None, "vulture_2", "beast", "physical",
                               ["Peck", "Gouge", "Carrion Rot"], NORTH),
    "Stray Kodo":             ("beast_large", 31, 32, None, "kodo_2", "bruiser", "physical",
                               ["Horn Gore", "Stamping Charge", "Knocked Flat"], NORTH),
    "Grey Hyena":             ("beast_fast", 31, 32, None, "hyena_2", "beast", "physical",
                               ["Bite", "Flanking Lunge", "Hamstring"], NORTH),
    "Kolkar Hoofbreaker":     ("humanoid_warrior", 32, 33, None, "centaur_2", "warrior", "physical",
                               ["Club", "Rearing Kick", "War Paint"], NORTH),
    "Kolkar Windcaller":      ("humanoid_caster", 32, 33, None, "centaur_3", "caster", "nature",
                               ["Lightning Bolt", "Dust Storm", "Stinging Grit"], NORTH),
    "Kolkar Spring-Warden":   ("humanoid_warrior", 32, 33, None, "centaur_1", "warrior", "physical",
                               ["Spear", "Drive Them Off", "Last Water"], NORTH),
    "Burning Blade Reaver":   ("humanoid_warrior", 31, 32, None, "br_grunt", "warrior", "physical",
                               ["Axe Chop", "Fel-Edged Swing", "Blade's Oath"], NORTH),
    "Burning Blade Summoner": ("humanoid_caster", 31, 33, None, "br_warlock", "caster", "shadow",
                               ["Shadow Bolt", "Fel Burst", "Corruption"], NORTH),
    "Blade-Bound Imp":              ("demon_caster", 31, 32, None, "imp_1", "caster", "fire",
                               ["Firebolt", "Spark Shower", "Searing"], NORTH),
    "Blade-Bound Voidwalker":       ("demon_caster", 32, 33, None, "voidwalker_1", "bruiser", "shadow",
                               ["Void Fist", "Sacrificed Shadow", "Suffering"], NORTH),
    "Burning Blade Felsworn": ("humanoid_warrior", 32, 33, None, "br_grunt", "warrior", "fire",
                               ["Flaming Axe", "Fel Cleave", "Burning Oath"], NORTH),
    "Burning Blade Augur":    ("humanoid_caster", 32, 33, None, "cultist_robed_2", "caster", "shadow",
                               ["Hex Bolt", "Read the Bones", "Withering Curse"], NORTH),
    "Blade-Bound Felhound":   ("demon_hound", 32, 33, None, "felhound_1", "beast", "shadow",
                               ["Bite", "Mana Bite", "Fel Gnaw"], NORTH),
    "Ley Hunter":             ("demon_hound", 31, 33, None, "az_ley_beast", "beast", "arcane",
                               ["Claw", "Mana Snap", "Arcane Gnaw"], NORTH),
    "Highborne Echo":         ("undead_caster", 32, 33, None, "az_ghost_arcanist", "caster", "arcane",
                               ["Arcane Bolt", "Old Words", "Ten Thousand Years"], NORTH),
    "Grey Shore Strider":     ("beast_large", 31, 32, None, "crab_giant_1", "bruiser", "physical",
                               ["Pincer", "Shell Slam", "Pinned"], NORTH),
    "Breaks Rattler":         ("beast_fast", 32, 33, None, "serpent_1", "beast", "nature",
                               ["Fang", "Coiled Strike", "Rattler Venom"], NORTH),
    "Breaks Basilisk":        ("beast_large", 32, 33, None, "basilisk", "bruiser", "nature",
                               ["Bite", "Badland Gaze", "Stiffening Stare"], NORTH),
    "Breaks Dust Devil":      ("elemental_bruiser", 32, 33, None, "sc_heap_dust_devil", "bruiser", "nature",
                               ["Sand Lash", "Whirling Grit", "Sand in the Eyes"], NORTH),
    # ---- Desolace North's rares
    "Khan Dez'hepah":         ("humanoid_warrior", 33, 33, 1.8, "centaur_2", "rare", "physical",
                               ["Dez'hepah's Blade", "Kolkar War Cry", "Ridden Down", "The Last Spring"], NORTH),
    "Ma'kesh the Unbound":    ("demon_caster", 33, 33, 1.8, "fw_felguard", "rare", "fire",
                               ["Ma'kesh's Glaive", "Broken Chains", "Thrown Across the Camp", "Free and Furious"],
                               NORTH),
    "The Thrice-Drowned":     ("undead_caster", 32, 32, 1.8, "az_ghost_noble", "rare", "arcane",
                               ["Drowned Grasp", "Tide of Old Magic", "Held Under", "Three Times Over"], NORTH),
    "Sandbiter":              ("beast_large", 33, 33, 1.8, "scorpion", "rare", "nature",
                               ["Sandbiter's Pincers", "Buried Strike", "Dragged Under the Sand", "Cracked Shell"],
                               NORTH),
    # ================================================================ Desolace Middle (33-37)
    "Long Grey Scorpid":      ("beast_large", 33, 34, None, "scorpion", "beast", "nature",
                               ["Pincer", "Tail Sting", "Grey Venom"], MIDDLE),
    "Long Grey Vulture":      ("beast_fast", 33, 34, None, "vulture_3", "beast", "physical",
                               ["Peck", "Diving Rake", "Carrion Rot"], MIDDLE),
    "Dustcoat Hyena":         ("beast_fast", 33, 34, None, "hyena_1", "beast", "physical",
                               ["Bite", "Cackling Lunge", "Torn Flank"], MIDDLE),
    # the Shadowprey Road: Maraudine scouts working the road down to the coast, and crabs on the strand
    "Maraudine Wrangler":     ("humanoid_warrior", 34, 35, None, "dc_maraudine_wrangler", "warrior", "physical",
                               ["Lasso Snap", "Dragged Off", "Stone Hide"], MIDDLE),
    "Maraudine Stoneshaper":  ("humanoid_caster", 34, 35, None, "dc_maraudine_stoneshaper", "caster", "nature",
                               ["Hurled Stone", "Rockslide", "Grinding Grit"], MIDDLE),
    "Maraudine Marauder":     ("humanoid_warrior", 34, 35, None, "dc_maraudine_marauder", "warrior", "physical",
                               ["Maul", "Trampling Rush", "Earthen Brace"], MIDDLE),
    "Shadowprey Shore Crab":  ("beast_large", 33, 34, None, "crab_giant_2", "bruiser", "physical",
                               ["Pincer", "Shell Slam", "Pinned"], MIDDLE),
    # the Old Kodo Trail: the living herd still walking it, and the dead one walking it beside them
    "Trail Kodo":             ("beast_large", 33, 34, None, "kodo_1", "bruiser", "physical",
                               ["Horn Gore", "Stamping Charge", "Knocked Flat"], MIDDLE),
    "Old Bull Kodo":          ("beast_large", 34, 35, None, "kodo_3", "bruiser", "physical",
                               ["Horn Gore", "Bull Rush", "Trampled"], MIDDLE),
    "Ghost of the Herd":      ("undead_caster", 34, 35, None, "dm_ghost_kodo", "caster", "frost",
                               ["Cold Hooves", "Stampede of the Dead", "Grave Chill"], MIDDLE),
    "Trail Vulture":          ("beast_fast", 33, 34, None, "vulture_1", "beast", "physical",
                               ["Peck", "Gouge", "Carrion Rot"], MIDDLE),
    # the Bone Fields: the graveyard, and what's waking in it
    "Risen Kodo":             ("undead_warrior", 35, 36, None, "qg_boneknit_kodo", "bruiser", "shadow",
                               ["Bone Horn", "Rattling Charge", "Marrow Chill"], MIDDLE),
    "Boneyard Hyena":         ("beast_fast", 35, 36, None, "hyena_2", "beast", "physical",
                               ["Bite", "Flanking Lunge", "Hamstring"], MIDDLE),
    "Bone Fields Vulture":    ("beast_fast", 35, 36, None, "pl_carrion_vulture", "beast", "physical",
                               ["Peck", "Gouge", "Carrion Rot"], MIDDLE),
    "Restless Herdwalker":    ("undead_caster", 36, 37, None, "kh_ancestral_spirit", "caster", "frost",
                               ["Spirit Bolt", "Call the Herd", "Cold Hands"], MIDDLE),
    # the Desert Gold: the superbloom and what it's drawn in
    "Goldwing Moth":          ("beast_fast", 34, 35, None, "cs_lantern_moth", "beast", "nature",
                               ["Wing Buffet", "Pollen Cloud", "Itching Dust"], MIDDLE),
    "Bloom Lizard":           ("beast_large", 34, 35, None, "lizard_rock", "beast", "physical",
                               ["Bite", "Tail Lash", "Torn Hide"], MIDDLE),
    "Bloomdrunk Kodo":        ("beast_large", 34, 35, None, "kodo_2", "bruiser", "physical",
                               ["Horn Gore", "Stumbling Charge", "Knocked Flat"], MIDDLE),
    # Gelkis Village
    "Gelkis Outrunner":       ("humanoid_ranged", 34, 35, None, "dc_gelkis_outrunner", "warrior", "physical",
                               ["Arrow", "Ride-By Shot", "Light Hooves"], MIDDLE),
    "Gelkis Earthcaller":     ("humanoid_caster", 35, 36, None, "dc_gelkis_earthcaller", "caster", "nature",
                               ["Earth Shock", "Tremor", "Grit in the Wound"], MIDDLE),
    "Gelkis Windchaser":      ("humanoid_ranged", 34, 35, None, "dc_gelkis_windchaser", "warrior", "physical",
                               ["Javelin", "Running Throw", "Second Wind"], MIDDLE),
    "Gelkis Stamper":         ("humanoid_warrior", 35, 36, None, "dc_gelkis_stamper", "warrior", "physical",
                               ["Hoof Strike", "Stamping Charge", "Earth's Hide"], MIDDLE),
    "Gelkis Mystic":          ("humanoid_caster", 35, 36, None, "dc_gelkis_mystic", "caster", "nature",
                               ["Stone Bolt", "Shaking Ground", "Earthen Curse"], MIDDLE),
    # Magram Village
    "Magram Wrangler":        ("humanoid_warrior", 35, 36, None, "dc_magram_wrangler", "warrior", "physical",
                               ["Lasso Snap", "Dragged Off", "War Paint"], MIDDLE),
    "Magram Mauler":          ("humanoid_warrior", 36, 37, None, "dc_magram_mauler", "warrior", "physical",
                               ["Maul", "Skull Crack", "Blood Paint"], MIDDLE),
    "Magram Scout":           ("humanoid_ranged", 35, 36, None, "dc_magram_scout", "warrior", "physical",
                               ["Arrow", "Ride-By Shot", "Light Hooves"], MIDDLE),
    "Magram Boneshaper":      ("humanoid_caster", 36, 37, None, "dc_magram_boneshaper", "caster", "shadow",
                               ["Bone Shard", "Splinter Storm", "Marrow Curse"], MIDDLE),
    "Magram Marauder":        ("humanoid_warrior", 36, 37, None, "dc_magram_marauder", "warrior", "physical",
                               ["Axe Chop", "Trampling Rush", "Trophy Rage"], MIDDLE),
    # the Saltglass: the salt pan
    "Saltglass Walker":       ("elemental_bruiser", 36, 37, None, "sa_salt_walker", "bruiser", "nature",
                               ["Salt Fist", "Crystal Burst", "Salt in the Wound"], MIDDLE),
    "Saltglass Basilisk":     ("beast_large", 36, 37, None, "basilisk", "bruiser", "nature",
                               ["Bite", "Glaring Gaze", "Salt-Stiff Stare"], MIDDLE),
    "Brine Rattler":          ("beast_fast", 36, 37, None, "serpent_2", "beast", "nature",
                               ["Fang", "Coiled Strike", "Brine Venom"], MIDDLE),
    # ---- Desolace Middle's rares
    "Khan Hratha":            ("humanoid_warrior", 35, 35, 1.8, "dc_rare_khan_hratha", "rare", "nature",
                               ["Hratha's Maul", "Stone Skin", "Pinned by Stone", "Maraudine Fury"], MIDDLE),
    "Khan Shaka":             ("humanoid_caster", 36, 36, 1.8, "dc_rare_khan_shaka", "rare", "nature",
                               ["Shaka's Staff", "The Ground Answers", "Swallowed by Earth", "Gelkis Pride"], MIDDLE),
    "Khan Jehn":              ("humanoid_warrior", 37, 37, 1.8, "dc_rare_khan_jehn", "rare", "physical",
                               ["Jehn's Cleaver", "Magram War Cry", "Ridden Down", "Taker of Trophies"], MIDDLE),
    "The Unburied Matriarch": ("undead_caster", 37, 37, 1.8, "dm_ghost_matriarch", "rare", "frost",
                               ["Matriarch's Horn", "The Herd Remembers", "Trampled by Ghosts",
                                "Ten Thousand Years of Walking"], MIDDLE),
    # ================================================================ Desolace South (37-40)
    "Ashback Scorpid":        ("beast_large", 37, 38, None, "scorpion", "beast", "nature",
                               ["Pincer", "Tail Sting", "Ash Venom"], SOUTH),
    "Scorched Vulture":       ("beast_fast", 37, 38, None, "vulture_2", "beast", "physical",
                               ["Peck", "Diving Rake", "Carrion Rot"], SOUTH),
    "Saltfang Hyena":         ("beast_fast", 37, 38, None, "hyena_1", "beast", "physical",
                               ["Bite", "Cackling Lunge", "Salt in the Wound"], SOUTH),
    # the Valley of Spears: the Maraudine's camp
    "Maraudine Spearwarden":  ("humanoid_warrior", 37, 38, None, "dc_maraudine_marauder", "warrior", "physical",
                               ["Spear Thrust", "Pinning Throw", "Stone Hide"], SOUTH),
    "Maraudine Earthshaper":  ("humanoid_caster", 37, 39, None, "dc_maraudine_stoneshaper", "caster", "nature",
                               ["Hurled Stone", "The Ground Heaves", "Grinding Grit"], SOUTH),
    "Maraudine Kodo-Taker":   ("humanoid_warrior", 38, 39, None, "dc_maraudine_wrangler", "warrior", "physical",
                               ["Lasso Snap", "Dragged Off", "Trophy Rage"], SOUTH),
    # Maraudon's Ravine: the door's guard, and what's crawled up out of it
    "Maraudine Gatewarden":   ("humanoid_warrior", 39, 40, None, "dc_maraudine_marauder", "warrior", "physical",
                               ["Stone Maul", "Gate Slam", "Earthen Brace"], SOUTH),
    "Ravine Earthshard":      ("elemental_bruiser", 38, 39, None, "elemental_earth_2", "bruiser", "nature",
                               ["Stone Fist", "Shard Burst", "Grit in the Joints"], SOUTH),
    "Rift Crystalback":       ("elemental_bruiser", 39, 40, None, "crystal_shardling_1", "bruiser", "arcane",
                               ["Crystal Ram", "Violet Shards", "Glittering Cut"], SOUTH),
    # the Coven Rim
    "Rim Imp":                ("demon_caster", 38, 39, None, "imp_2", "caster", "fire",
                               ["Firebolt", "Spark Shower", "Searing"], SOUTH),
    "Rim Shadowstalker":      ("humanoid_rogue", 38, 39, None, "fw_satyr_shadowstalker", "warrior", "shadow",
                               ["Backstab", "Shadow Step", "Fel Toxin"], SOUTH),
    # Mannoroc Coven: the satyrs and what they've bound
    "Mannoroc Satyr":         ("demon_caster", 38, 39, None, "fw_satyr_felsworn", "warrior", "fire",
                               ["Fel Axe", "Cloven Charge", "Coven's Oath"], SOUTH),
    "Mannoroc Hellcaller":    ("demon_caster", 39, 40, None, "fw_satyr_hellcaller", "caster", "fire",
                               ["Hellfire Bolt", "Rain of Fire", "Immolate"], SOUTH),
    "Coven Houndmaster":      ("demon_caster", 39, 40, None, "az_satyr_houndmaster", "warrior", "physical",
                               ["Whip Crack", "Set the Hounds", "Fel Leash"], SOUTH),
    "Coven Felhound":         ("demon_hound", 38, 39, None, "felhound_2", "beast", "shadow",
                               ["Bite", "Mana Bite", "Fel Gnaw"], SOUTH),
    "Coven Felguard":         ("demon_caster", 39, 40, None, "fw_felguard", "bruiser", "fire",
                               ["Felglaive", "Cleaving Sweep", "Intercept"], SOUTH),
    "Coven Infernal":         ("elemental_bruiser", 39, 40, None, "fw_infernal", "bruiser", "fire",
                               ["Burning Fist", "Immolation Aura", "Stunning Impact"], SOUTH),
    "Coven Doomguard":        ("demon_caster", 39, 40, None, "az_doomguard_sentinel", "bruiser", "shadow",
                               ["Doom Blade", "War Stomp", "Cripple"], SOUTH),
    # the Mirror Flats
    "Mirrorback Basilisk":    ("beast_large", 37, 39, None, "basilisk", "bruiser", "nature",
                               ["Bite", "Mirror Gaze", "Salt-Stiff Stare"], SOUTH),
    "Brine Crawler":          ("beast_large", 37, 38, None, "sea_spur_crab", "bruiser", "physical",
                               ["Pincer", "Shell Slam", "Pinned"], SOUTH),
    "Mirror Wisp":            ("elemental_caster", 38, 39, None, "wisp_1", "caster", "arcane",
                               ["Glint", "Flash of the Flats", "Dazzle"], SOUTH),
    "Salt-Lost Pilgrim":      ("undead_caster", 38, 39, None, "um_salt_saint", "caster", "frost",
                               ["Salt Bolt", "Thirst", "Dried Out"], SOUTH),
    # the Grey Strand
    "Strand Crawler":         ("beast_large", 37, 38, None, "crab_giant_1", "bruiser", "physical",
                               ["Pincer", "Shell Slam", "Pinned"], SOUTH),
    "Strand Highborne Shade": ("undead_caster", 37, 38, None, "az_ghost_handmaiden", "caster", "arcane",
                               ["Arcane Bolt", "Old Words", "Drowned Chill"], SOUTH),
    # the Feralas Road
    "Coven Raider":           ("humanoid_rogue", 38, 40, None, "fw_satyr_rogue", "warrior", "shadow",
                               ["Gutting Strike", "Ambush", "Fel Toxin"], SOUTH),
    "Coven Trickster":        ("demon_caster", 38, 40, None, "fw_satyr_trickster", "caster", "shadow",
                               ["Shadow Bolt", "Illusion", "Hex of Weakness"], SOUTH),
    # ---- Desolace South's rares
    "Hellmaster Vaal'zhor":   ("demon_caster", 40, 40, 1.8, "fw_satyr_lord", "rare", "fire",
                               ["Vaal'zhor's Flame", "Call the Coven", "Bound in Chains", "The Pit Answers"], SOUTH),
    "Rift-Warden Korr":       ("elemental_bruiser", 40, 40, 1.8, "crystal_sentinel", "rare", "arcane",
                               ["Korr's Crystal Fist", "Rift Pulse", "Shattered Ground", "Door Unopened"], SOUTH),
    "The Pilgrim of Salt":    ("undead_caster", 39, 39, 1.8, "um_salt_saint", "rare", "frost",
                               ["The Pilgrim's Staff", "A Mouthful of Salt", "Turned to Crust", "Ten Miles More"],
                               SOUTH),
    "Old Splitjaw":           ("beast_fast", 39, 39, 1.8, "hyena_2", "rare", "physical",
                               ["Splitjaw's Bite", "Pack Howl", "Dragged Down", "Old and Hungry"], SOUTH),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

NORTH_OPEN = {"Waste Scorpid": 3, "Desolace Vulture": 3, "Ashen Hyena": 3}

#: map subzone -> its table (None = safe)
TABLES = {
    NORTH: {
        "open_zone": NORTH_OPEN,
        "subzones": {
            "The Grey Waste": NORTH_OPEN,
            "The Stonetalon Road": {"Waste Scorpid": 4, "Desolace Vulture": 3, "Kolkar Waylayer": 3},
            "Ghost Walker Post": None,
            "The Burning Road": {"Kolkar Waylayer": 4, "Kolkar Road Raider": 4, "Bonepicker Vulture": 3,
                                 "Grey Hyena": 3},
            "The Stray Bones": {"Stray Kodo": 4, "Bonepicker Vulture": 4, "Grey Hyena": 3},
            "Kolkar Village": {"Kolkar Hoofbreaker": 4, "Kolkar Windcaller": 4, "Kolkar Spring-Warden": 3,
                               "Khan Dez'hepah": 0},
            "The Ashen Approach": {"Burning Blade Reaver": 4, "Burning Blade Summoner": 4, "Blade-Bound Imp": 3,
                                   "Blade-Bound Voidwalker": 3, "Ma'kesh the Unbound": 0},
            "Thunder Axe Ridge": {"Burning Blade Felsworn": 4, "Burning Blade Augur": 4, "Blade-Bound Felhound": 3},
            "Ethel Rethor": {"Ley Hunter": 4, "Highborne Echo": 3, "Grey Shore Strider": 3, "The Thrice-Drowned": 0},
            "The Golden Breaks": {"Breaks Rattler": 4, "Breaks Basilisk": 4, "Breaks Dust Devil": 3, "Sandbiter": 0},
        },
    },
}
#: the band each subzone keeps to
BANDS = {
    NORTH: {"The Grey Waste": (30, 31), "The Stonetalon Road": (30, 31), "Ghost Walker Post": (30, 31),
            "The Burning Road": (30, 32), "The Stray Bones": (31, 32), "Kolkar Village": (32, 33),
            "The Ashen Approach": (31, 33), "Thunder Axe Ridge": (32, 33), "Ethel Rethor": (31, 33),
            "The Golden Breaks": (32, 33)},
}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Khan Dez'hepah": [
        ("Dez'hepah's Curved Blade", "main_hand", "of the Nightstalker", ("w", "sword_1h"), "agi_physical"),
        ("Last Spring Warhide", "chest", "of the Lifebloom", ("a", "leather"), "spi_healer"),
        ("Kolkar Windcaller's Beads", "neck", "of the Stormcaller", None, "int_caster"),
        ("Road Raider's Greaves", "legs", "of the Viper", ("a", "mail"), "agi_int_hybrid")],
    "Ma'kesh the Unbound": [
        ("Broken Binding Chain", "waist", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Unbound Fel Glaive", "main_hand", "of the Tempest", ("w", "polearm"), "agi_physical"),
        ("Summoner's Ash-Burned Robe", "chest", "of the Witchfire", ("a", "cloth"), "int_caster"),
        ("Ma'kesh's Iron Collar Ring", "ring", "of the Crusade", None, "str_int_hybrid")],
    "The Thrice-Drowned": [
        ("Thrice-Drowned Circlet", "head", "of the Swift Hand", ("a", "cloth"), "spi_healer"),
        ("Ethel Rethor Signet", "ring", "of the Moon", None, "int_caster"),
        ("Tide-Worn Highborne Mantle", "shoulder", "of the Oracle", ("a", "leather"), "spi_healer"),
        ("Undertow Gauntlets", "hands", "of the Executioner", ("a", "plate"), "str_physical")],
    "Sandbiter": [
        ("Sandbiter's Cracked Carapace", "off_hand", "of the Warmonger", ("w", "shield"), "str_physical"),
        ("Golden Breaks Hauberk", "chest", "of the Quickblade", ("a", "mail"), "agi_physical"),
        ("Buried-Strike Sabatons", "feet", "of the Dawn", ("a", "mail"), "spi_healer"),
        ("Sand-Packed Bracers", "wrist", "of the Beastmaster", ("a", "leather"), "agi_physical")],
}

#: gathering (tools/qa_gathering_legality.py holds the tiers to the band)
NODES = {
    "desolace_north": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_kingsblood": 3, "herb_liferoot": 2, "herb_wild_steelbloom": 3, "herb_goldthorn": 2,
        "herb_bruiseweed": 2, "ore_iron": 4, "ore_coal": 2, "ore_gold": 2, "ore_verdant_iron": 2,
        "wood_thornveil_stump": 3, "wood_duskwood_stump": 2}},
}

MIDDLE_OPEN = {"Long Grey Scorpid": 3, "Long Grey Vulture": 3, "Dustcoat Hyena": 3}
TABLES[MIDDLE] = {
    "open_zone": MIDDLE_OPEN,
    "subzones": {
        "The Long Grey": MIDDLE_OPEN,
        "The Old Kodo Trail": {"Trail Kodo": 4, "Old Bull Kodo": 3, "Ghost of the Herd": 4, "Trail Vulture": 3},
        "The Bone Fields": {"Risen Kodo": 4, "Boneyard Hyena": 3, "Bone Fields Vulture": 3,
                            "Restless Herdwalker": 4, "The Unburied Matriarch": 0},
        "Freewater": None,
        "The Shadowprey Road": {"Maraudine Wrangler": 4, "Maraudine Stoneshaper": 3, "Maraudine Marauder": 3,
                                "Shadowprey Shore Crab": 3, "Khan Hratha": 0},
        "The Desert Gold": {"Goldwing Moth": 4, "Bloom Lizard": 4, "Bloomdrunk Kodo": 3},
        "Gelkis Village": {"Gelkis Outrunner": 3, "Gelkis Earthcaller": 3, "Gelkis Windchaser": 3,
                           "Gelkis Stamper": 3, "Gelkis Mystic": 3, "Khan Shaka": 0},
        "Magram Village": {"Magram Wrangler": 3, "Magram Mauler": 3, "Magram Scout": 3, "Magram Boneshaper": 3,
                           "Magram Marauder": 3, "Khan Jehn": 0},
        "The Saltglass": {"Saltglass Walker": 4, "Saltglass Basilisk": 3, "Brine Rattler": 3},
    },
}
BANDS[MIDDLE] = {"The Long Grey": (33, 34), "The Old Kodo Trail": (33, 35), "The Bone Fields": (35, 37),
                 "Freewater": (33, 34), "The Shadowprey Road": (33, 35), "The Desert Gold": (34, 35),
                 "Gelkis Village": (34, 36), "Magram Village": (35, 37), "The Saltglass": (36, 37)}
RARE_POOLS.update({
    "Khan Hratha": [
        ("Hratha's Stone-Headed Maul", "two_hand", "of the Executioner", ("w", "mace_2h"), "str_physical"),
        ("Maraudine Stoneshaper's Wraps", "wrist", "of the Torrent", ("a", "cloth"), "int_caster"),
        ("Pebble-Strung Spaulders", "shoulder", "of the Physician", ("a", "mail"), "spi_healer"),
        ("Shadowprey Road Bandana", "head", "of the Longbow", ("a", "leather"), "agi_physical")],
    "Khan Shaka": [
        ("Shaka's Earthbound Staff", "two_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Gelkis Drumskin Vest", "chest", "of the Tinkerer", ("a", "mail"), "agi_int_hybrid"),
        ("Standing Stone Girdle", "waist", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Earthcaller's Charm", "neck", "of the Pyre", None, "int_caster")],
    "Khan Jehn": [
        ("Jehn's Trophy Cleaver", "main_hand", "of the Assassin", ("w", "axe_1h"), "agi_physical"),
        ("Magram Bone-Studded Hauberk", "chest", "of the Unbroken", ("a", "plate"), "str_physical"),
        ("Boneshaper's Hood", "head", "of the Hierophant", ("a", "cloth"), "spi_healer"),
        ("Taken Trophy Band", "ring", "of the Hourglass", None, "int_caster")],
    "The Unburied Matriarch": [
        ("Matriarch's Ghostly Horn", "off_hand", "of the Moon", None, "int_caster"),
        ("Ten Thousand Years Mantle", "shoulder", "of the Restorer", ("a", "leather"), "spi_healer"),
        ("Herd-Walker's Treads", "feet", "of the Ramparts", ("a", "plate"), "str_physical"),
        ("Last Walk Leggings", "legs", "of the Thornhide", ("a", "leather"), "agi_physical")],
})
NODES["desolace_middle"] = {"slots": 26, "active_percent": 0.42, "table": {
    "herb_kingsblood": 3, "herb_liferoot": 2, "herb_wild_steelbloom": 2, "herb_goldthorn": 3,
    "herb_khadgar": 1, "ore_iron": 4, "ore_gold": 2, "ore_mithril": 1, "ore_verdant_iron": 2,
    "wood_thornveil_stump": 3, "wood_duskwood_stump": 2}}
#: the grey coast
FISH = {"slots": 8, "active_percent": 0.6, "table": {"fish_rockscale_cod": 3, "fish_firefin_snapper": 3,
                                                      "fish_oily_blackmouth": 3}}

SOUTH_OPEN = {"Ashback Scorpid": 3, "Scorched Vulture": 3, "Saltfang Hyena": 3}
TABLES[SOUTH] = {
    "open_zone": SOUTH_OPEN,
    "subzones": {
        "The Sunken Waste": SOUTH_OPEN,
        "The Grey Strand": {"Strand Crawler": 4, "Strand Highborne Shade": 3},
        "The Valley of Spears": {"Maraudine Spearwarden": 4, "Maraudine Earthshaper": 4, "Maraudine Kodo-Taker": 3},
        "Maraudon's Ravine": {"Maraudine Gatewarden": 4, "Ravine Earthshard": 3, "Rift Crystalback": 3,
                              "Rift-Warden Korr": 0},
        "The Mirror Flats": {"Mirrorback Basilisk": 4, "Brine Crawler": 3, "Mirror Wisp": 3, "Salt-Lost Pilgrim": 3,
                             "The Pilgrim of Salt": 0},
        "The Coven Rim": {"Rim Imp": 4, "Rim Shadowstalker": 4},
        "Mannoroc Coven": {"Mannoroc Satyr": 4, "Mannoroc Hellcaller": 3, "Coven Houndmaster": 3, "Coven Felhound": 3,
                           "Coven Felguard": 3, "Coven Infernal": 2, "Coven Doomguard": 2,
                           "Hellmaster Vaal'zhor": 0},
        "Badwater Camp": None,
        "The Feralas Road": {"Coven Raider": 4, "Coven Trickster": 3, "Old Splitjaw": 0},
    },
}
BANDS[SOUTH] = {"The Sunken Waste": (37, 38), "The Grey Strand": (37, 38), "The Valley of Spears": (37, 39),
                "Maraudon's Ravine": (38, 40), "The Mirror Flats": (37, 39), "The Coven Rim": (38, 39),
                "Mannoroc Coven": (38, 40), "Badwater Camp": (37, 38), "The Feralas Road": (38, 40)}
RARE_POOLS.update({
    "Hellmaster Vaal'zhor": [
        ("Vaal'zhor's Burning Crook", "two_hand", "of the Witchfire", ("w", "staff"), "int_caster"),
        ("Coven-Chain Girdle", "waist", "of the Gladiator", ("a", "plate"), "str_physical"),
        ("Pitfire Leggings", "legs", "of the Sharpshooter", ("a", "leather"), "agi_physical"),
        ("Hellmaster's Horn Ring", "ring", "of the Wellspring", None, "spi_healer")],
    "Rift-Warden Korr": [
        ("Korr's Faceted Fist", "main_hand", "of the Soldier", ("w", "mace_1h"), "str_physical"),
        ("Rift-Lit Mantle", "shoulder", "of the Swift Hand", ("a", "cloth"), "spi_healer"),
        ("Violet Shard Bracers", "wrist", "of the Bloodpact", ("a", "mail"), "int_caster"),
        ("Unopened Door Greaves", "feet", "of the Beastmaster", ("a", "leather"), "agi_physical")],
    "The Pilgrim of Salt": [
        ("Pilgrim's Salt-Crusted Wraps", "chest", "of the Lifebloom", ("a", "cloth"), "spi_healer"),
        ("Ten Miles More Boots", "feet", "of the Squire", ("a", "plate"), "str_physical"),
        ("Mirror Flats Pendant", "neck", "of the Sorcerer", None, "int_caster"),
        ("Mirror-Crust Gloves", "hands", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "Old Splitjaw": [
        ("Splitjaw's Jawbone Knife", "main_hand", "of the Nightstalker", ("w", "dagger"), "agi_physical"),
        ("Old Hide Cloak", "back", "of the Vanquisher", None, "str_physical"),
        ("Pack-Howl Hood", "head", "of the Oracle", ("a", "leather"), "spi_healer"),
        ("Feralas Road Cord", "waist", "of the Invoker", ("a", "cloth"), "int_caster")],
})
NODES["desolace_south"] = {"slots": 26, "active_percent": 0.42, "table": {
    "herb_kingsblood": 2, "herb_liferoot": 2, "herb_goldthorn": 3, "herb_khadgar": 2, "herb_fadeleaf": 2,
    "ore_iron": 3, "ore_gold": 2, "ore_mithril": 2, "ore_verdant_iron": 2,
    "wood_thornveil_stump": 3, "wood_duskwood_stump": 2}}


def kit(name):
    """Open-world kits by shape (the Badlands pattern)."""
    template, lo, hi, mult, _s, shape, school, names, _w = ROSTER[name]
    t = T(hi)
    s = school
    dispel = {"nature": "poison", "shadow": "curse"}.get(s, "magic")
    if shape == "beast":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                dot(names[2], int(t * 0.27), 3, 3, school=s, **({"dispel_type": dispel} if s != "physical" else {}))]
    if shape == "warrior":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                buff(names[2], 6, 3, {"armor": 120})]
    if shape == "caster":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.84), cooldown=5, school=s, is_aoe=True),
                dot(names[2], int(t * 0.27), 3, 3, school=s, dispel_type=dispel)]
    if shape == "bruiser":
        return [dmg(names[0], t + 6, school=s), dmg(names[1], int(t * 0.84), cooldown=4, school=s, is_aoe=True),
                debuff(names[2], 5, 2, {"dodge_rating": -16}, school=s)]
    b = B(hi)
    last = (shield(names[3], int(b * 1.2), school=s) if s in ("arcane", "frost") else enrage(names[3], int(b * 0.15), s))
    return [dmg(names[0], b, school=s), dmg(names[1], int(b * 0.8), cooldown=4, school=s, is_aoe=True),
            stun(names[2], int(b * 0.85), cooldown=5, school=s), dmg(f"{names[0]}, Again", int(b * 1.7), cooldown=5,
                                                                   school=s), last]


def _make_pool(pools, ilvl_of, prefix):
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows = {}, []
    for who, items in pools.items():
        ilvl = ilvl_of(who)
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
            d["item_id"] = prefix + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[who] = built
    return out, rows


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("desolace_rare_loot.json"):
            continue
        try:
            s = Path(p).read_text(encoding="utf-8")
        except Exception:
            continue
        names.update(re.findall(r'"name": "([^"]+)"', s))
    return names


def check(rare_loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from tools import handbuilt_desolace_north as DN
    from tools import handbuilt_desolace_middle as DM
    from tools import handbuilt_desolace_south as DSo
    bad = []
    for zone, mod in ((NORTH, DN), (MIDDLE, DM), (SOUTH, DSo)):
        declared = {s[0] for s in mod.SUBZONES}
        if set(TABLES[zone]["subzones"]) != declared:
            bad.append(f"{zone} subzones disagree with the map: {sorted(set(TABLES[zone]['subzones']) ^ declared)}")
        if RARES & set(TABLES[zone]["open_zone"]):
            bad.append(f"{zone}: a rare is in the open-zone table")
        for sz, table in TABLES[zone]["subzones"].items():
            if table is None:
                continue
            lo, hi = BANDS[zone][sz]
            for n in table:
                r = ROSTER[n]
                if r[1] < lo or r[2] > hi:
                    bad.append(f"{zone} / {sz}: {n} is {r[1]}-{r[2]}, outside the subzone's {lo}-{hi}")
                if r[8] != zone:
                    bad.append(f"{n} is rostered to {r[8]} but tabled in {zone}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER):
        bad.append(f"tables and roster differ: {sorted(named ^ set(ROSTER))}")
    if set(RARE_POOLS) != RARES:
        bad.append(f"rare pools and rares differ: {sorted(set(RARE_POOLS) ^ RARES)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        if not (ROOT / "assets/creatures" / f"{r[4]}.png").exists():
            bad.append(f"{name}'s sprite {r[4]} is not on disk")
        prev = existing.get(name)
        if prev and prev.get("ability_kit") != kit_slug(name):
            bad.append(f"{name} is already a different creature in creatures.json")
    names = [i["name"] for v in rare_loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    clash = sorted(set(names) & _other_item_names())
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
    return bad


def main():
    rare_loot, rows = _make_pool(RARE_POOLS, lambda n: ROSTER[n][2] + 3, "des_")
    bad = check(rare_loot) + loot_audit(rows)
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
    indent, newline = _detect_format(enc, raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: ({"name": s, "safe": True, "creatures": {}} if c is None else
                                 {"name": s, "creatures": dict(c)}) for s, c in table["subzones"].items()}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""),
                          encoding="utf-8")
    # the banner's levels for the open maps (written here, not by tools/build_zone_levels.py, which isn't run)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    indent, newline = _detect_format(lv, raw)
    lv["zones"].update(ZONE_LEVELS)
    LEVELS.write_text(json.dumps(lv, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    for key, pool in NODES.items():
        nd["zones"][key] = dict(pool, fishing=dict(FISH))
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    out = {"_notes": ("Desolace's open-world rares (30-40). ONE item per kill from the rare's four; item_level = "
                      "the rare's level + 3. Hand-authored in tools/build_desolace_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    import os
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(RARES)} rares); {len(rows)} rare items; gathering on {', '.join(NODES)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
