#!/usr/bin/env python3
"""The Badlands' creatures: the open world of both maps, their rares and rare loot, the two caves and their bosses and
boss loot, encounter tables, zone levels and gathering. Uldaman, the dungeon, is tools/build_uldaman_content.py.
Idempotent.

    PYTHONPATH=. python3 tools/build_badlands_content.py

claude/badlands_gorge_steppes_brief.md. Kyle, 8 Dec 2026: the Badlands are 35-47, and "if we are going to do a zone with
that much range in the level we need to likely split it or ensure that subzones restrict levels". So the zone is split
through Kargath (North 35-41, South 41-47) and EVERY subzone table keeps to its own narrow band (checked below, not
assumed). The twist is the Doubled Land: the Southwest's desert landed on the Badlands, and Uldaman's stone keepers are
out cataloguing what came through. The threats are the old Badlands' (troggs, the Shadowforge Dark Irons, the Dustbelch
ogres, basilisks, buzzards, scorpids, hyenas, the black dragonflight in the Scar) plus the keepers and the stone they
leave behind.

SPRITES are the game's own, plus Kyle's ek_middle_creatures sheet (8 Dec 2026): the titan stone keeper, the petrified
wanderer and the black dragonflight.

THE NUMBERS. Trash basic 4L - 10, as everywhere. A boss's or rare's basic follows the Wetlands' 9L - 30 up to 37 and
then climbs 4 a level (343 at 47), so the curve keeps rising into Deadwind (10L - 200, 350 at 55) instead of passing it.
Cave bosses at multiplier 2.4 on the way through and 2.2 optional, rares at 1.8. Every boss carries something dangerous
(tools/qa_dungeon_boss_turns.py).

LOOT. Rares: one item a kill from four, item level = the rare's level + 3. Cave bosses: four each, item level = the
boss's level + 2. Every pool spreads over the armour types and the stat templates; no trinkets.

GATHERING is the 40s ladder the zones round it use (Tanaris, Stranglethorn's south, the Feralas wilds): firebloom and
wild steelbloom, as the Badlands always were, goldthorn and khadgar's, sungrass and purple lotus in the south; iron,
gold and mithril, truesilver starting at the top of the north and common in the south.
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
from tools.build_scarlet_monastery_content import opener, stun_hit, heal, hit_with  # noqa: E402
from tools import handbuilt_badlands_caves as BC  # noqa: E402

RARE_LOOT = ROOT / "data/loot/badlands_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/badlands_caves_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
NORTH, SOUTH = "Badlands North", "Badlands South"
GR, HO = BC.GROTTO, BC.HOLLOW
CAVE_LEVELS = {GR: [39, 41], HO: [45, 47]}


def T(level):
    return 4 * level - 10


def B(level):
    return 9 * level - 30 if level <= 37 else 303 + 4 * (level - 37)


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
#: where is NORTH, SOUTH or a cave
ROSTER = {
    # ================================================================ Badlands North (35-41)
    "Badlands Buzzard":       ("beast_fast", 35, 36, None, "vulture_1", "beast", "physical",
                               ["Peck", "Diving Rake", "Carrion Rot"], NORTH),
    "Badlands Hyena":         ("beast_fast", 35, 36, None, "hyena_1", "beast", "physical",
                               ["Bite", "Laughing Lunge", "Torn Flank"], NORTH),
    "Crag Lizard":            ("beast_fast", 35, 36, None, "lizard_rock", "beast", "physical",
                               ["Bite", "Tail Whip", "Gravel Hide"], NORTH),
    "Kargath Road Scorpid":   ("beast_large", 36, 37, None, "scorpion", "beast", "nature",
                               ["Pincer", "Tail Sting", "Scorpid Venom"], NORTH),
    "Stonevault Trogg":       ("humanoid_warrior", 36, 37, None, "trogg", "warrior", "physical",
                               ["Club", "Rock Throw", "Thick Skull"], NORTH),
    "Stonevault Bonesnapper": ("humanoid_warrior", 36, 37, None, "trogg", "warrior", "physical",
                               ["Bone Club", "Snap", "Stone Hide"], NORTH),
    "Dig Trogg":              ("humanoid_warrior", 37, 38, None, "trogg", "warrior", "physical",
                               ["Pick Swing", "Dirt Kick", "Thick Skull"], NORTH),
    "Shadowforge Digger":     ("humanoid_warrior", 37, 38, None, "dark_iron_digger", "warrior", "physical",
                               ["Pick", "Shoulder Charge", "Iron Skin"], NORTH),
    "Shadowforge Slagcaller": ("humanoid_caster", 38, 39, None, "dark_iron_slagcaller", "caster", "fire",
                               ["Slag Bolt", "Ember Burst", "Scorch"], NORTH),
    "Awakened Stone Sentry":  ("elemental_bruiser", 38, 39, None, "golem_stone_1", "bruiser", "physical",
                               ["Stone Fist", "Ground Slam", "Grinding Weight"], NORTH),
    "Slot Canyon Rattler":    ("beast_fast", 37, 38, None, "serpent_1", "beast", "nature",
                               ["Fang", "Coiled Strike", "Rattler Venom"], NORTH),
    "Canyon Cougar":          ("beast_fast", 37, 39, None, "st_cougar", "beast", "physical",
                               ["Claw", "Pounce", "Rending Rake"], NORTH),
    "Flash-Flood Dust Devil": ("elemental_bruiser", 38, 39, None, "sc_heap_dust_devil", "bruiser", "nature",
                               ["Sand Lash", "Whirling Grit", "Sand in the Eyes"], NORTH),
    "Butte Vulture":          ("beast_fast", 38, 39, None, "vulture_2", "beast", "physical",
                               ["Peck", "Gouge", "Carrion Rot"], NORTH),
    "Redstone Basilisk":      ("beast_large", 38, 40, None, "basilisk", "bruiser", "nature",
                               ["Bite", "Crystal Gaze", "Stiffening Stare"], NORTH),
    "Butte Scorpid":          ("beast_large", 38, 40, None, "scorpion", "beast", "nature",
                               ["Pincer", "Tail Sting", "Scorpid Venom"], NORTH),
    "Dustbelch Ogre":         ("humanoid_warrior", 39, 40, None, "ogre_1", "warrior", "physical",
                               ["Club", "Belly Bump", "Thick Hide"], NORTH),
    "Dustbelch Mauler":       ("humanoid_warrior", 39, 41, None, "ogre_2", "warrior", "physical",
                               ["Maul", "Overhead Smash", "Bellow"], NORTH),
    "Dustbelch Brute":        ("humanoid_warrior", 40, 41, None, "dw_ogre_brute", "warrior", "physical",
                               ["Fist", "Ground Pound", "Brute Hide"], NORTH),
    "Petrified Wanderer":     ("elemental_bruiser", 39, 40, None, "petrified_wanderer", "bruiser", "physical",
                               ["Stone Arm", "Lurching Crush", "Turning to Stone"], NORTH),
    "Keeper's Stone Sentry":  ("elemental_bruiser", 39, 41, None, "golem_stone_2", "bruiser", "physical",
                               ["Stone Fist", "Ground Slam", "Grinding Weight"], NORTH),
    "Titan Stone Keeper":     ("elemental_caster", 40, 41, None, "titan_stone_keeper", "caster", "arcane",
                               ["Cataloguing Beam", "Recorded and Filed", "Petrifying Light"], NORTH),
    # ---- Badlands North's rares
    "Broken Tooth":           ("beast_fast", 37, 37, 1.8, "hyena_2", "rare", "physical",
                               ["Broken Tooth's Bite", "Mad Cackle", "Dragged Down", "Pack of One"], NORTH),
    "Rumbler":                ("elemental_bruiser", 39, 39, 1.8, "elemental_earth_1", "rare", "physical",
                               ["Rumbler's Fist", "Canyon Quake", "Buried to the Knees", "Landslide"], NORTH),
    "Zaricotl":               ("beast_fast", 40, 40, 1.8, "vulture_3", "rare", "physical",
                               ["Zaricotl's Talons", "Wing Buffet", "Lifted and Dropped", "Circling Hunger"], NORTH),
    # ================================================================ Badlands South (41-47)
    "Ridge Huntress":         ("beast_fast", 41, 42, None, "fe_hyena", "beast", "physical",
                               ["Bite", "Flanking Lunge", "Torn Hamstring"], SOUTH),
    "Badlands Vulture":       ("beast_fast", 41, 42, None, "vulture_3", "beast", "physical",
                               ["Peck", "Diving Rake", "Carrion Rot"], SOUTH),
    "Hoodoo Basilisk":        ("beast_large", 42, 43, None, "basilisk", "bruiser", "nature",
                               ["Bite", "Crystal Gaze", "Stiffening Stare"], SOUTH),
    "Hoodoo Lizard":          ("beast_fast", 42, 43, None, "lizard_rock", "beast", "physical",
                               ["Bite", "Tail Whip", "Gravel Hide"], SOUTH),
    "Hoodoo Rumbler":         ("elemental_bruiser", 42, 43, None, "elemental_earth_2", "bruiser", "physical",
                               ["Stone Fist", "Tremor", "Rubble Weight"], SOUTH),
    "Wash Scorpid":           ("beast_large", 42, 43, None, "scorpion", "beast", "nature",
                               ["Pincer", "Tail Sting", "Scorpid Venom"], SOUTH),
    "Wash Vulture":           ("beast_fast", 43, 44, None, "pl_carrion_vulture", "beast", "physical",
                               ["Peck", "Gouge", "Carrion Rot"], SOUTH),
    "Wash Dust Devil":        ("elemental_bruiser", 43, 44, None, "sc_heap_dust_devil", "bruiser", "nature",
                               ["Sand Lash", "Whirling Grit", "Sand in the Eyes"], SOUTH),
    "Shadowforge Warrior":    ("humanoid_warrior", 44, 45, None, "dark_iron_digger", "warrior", "physical",
                               ["Axe Chop", "Shield Bash", "Iron Skin"], SOUTH),
    "Shadowforge Ambusher":   ("humanoid_rogue", 44, 45, None, "dark_iron_cutthroat", "beast", "physical",
                               ["Backstab", "Cheap Shot", "Poisoned Blade"], SOUTH),
    "Shadowforge Flame Keeper": ("humanoid_caster", 45, 46, None, "dark_iron_slagcaller", "caster", "fire",
                                 ["Flame Bolt", "Fire Nova", "Scorch"], SOUTH),
    "Angor Warden":           ("humanoid_warrior", 45, 46, None, "dark_iron_warlord", "warrior", "fire",
                               ["Warden's Hammer", "Slag Wave", "Dark Iron Pride"], SOUTH),
    "Keeper's Stoneward":     ("elemental_bruiser", 44, 45, None, "golem_stone_3", "bruiser", "physical",
                               ["Stone Fist", "Ground Slam", "Grinding Weight"], SOUTH),
    "Petrified Husk":         ("elemental_bruiser", 44, 45, None, "petrified_wanderer", "bruiser", "physical",
                               ["Stone Arm", "Lurching Crush", "Turning to Stone"], SOUTH),
    "Cataloguing Construct":  ("elemental_bruiser", 45, 46, None, "golem_stone_4", "bruiser", "arcane",
                               ["Measuring Strike", "Sorting Sweep", "Filed Away"], SOUTH),
    "Catalogue Keeper":       ("elemental_caster", 45, 46, None, "titan_stone_keeper", "caster", "arcane",
                               ["Cataloguing Beam", "Recorded and Filed", "Petrifying Light"], SOUTH),
    "Scar Whelp":             ("beast_fast", 45, 46, None, "black_whelp", "beast", "fire",
                               ["Claw", "Ember Breath", "Scorch Wound"], SOUTH),
    "Scar Flamecaller":       ("humanoid_caster", 45, 47, None, "black_flamecaller", "caster", "fire",
                               ["Flame Bolt", "Shadowflame Burst", "Burning Brand"], SOUTH),
    "Scar Drake":             ("beast_large", 46, 47, None, "black_drake", "bruiser", "fire",
                               ["Rake", "Flame Breath", "Wing Buffet"], SOUTH),
    "Scar Dragonspawn":       ("humanoid_warrior", 46, 47, None, "black_dragonspawn", "warrior", "fire",
                               ["Glaive Sweep", "Burning Thrust", "Scaled Guard"], SOUTH),
    "Gorge Pass Basalt Elemental": ("elemental_bruiser", 46, 47, None, "st_basalt_elemental", "bruiser", "fire",
                                    ["Basalt Fist", "Magma Crack", "Cooling Crust"], SOUTH),
    "Blackrock Outrunner":    ("humanoid_ranged", 46, 47, None, "br_outrunner", "warrior", "physical",
                               ["Thrown Axe", "Hamstring Throw", "Outrunner's Guard"], SOUTH),
    # ---- Badlands South's rares
    "Gravelmaw":              ("beast_large", 43, 43, 1.8, "basilisk", "rare", "nature",
                               ["Gravelmaw's Bite", "Shattering Gaze", "Stoned Solid", "Crystal Rage"], SOUTH),
    "War Golem":              ("elemental_bruiser", 45, 45, 1.8, "kh_stonewarden", "rare", "physical",
                               ["War Golem's Fist", "Siege Slam", "Pinned Under Iron", "Overdrive"], SOUTH),
    "Anathemus":              ("elemental_bruiser", 46, 46, 1.8, "mountain_giant_sandstone", "rare", "physical",
                               ["Anathemus's Fist", "Boulder Toss", "Ground Under Foot", "Mountain's Fury"], SOUTH),
    "Hematos":                ("beast_large", 47, 47, 1.8, "red_dragon_maddened", "rare", "fire",
                               ["Hematos's Fangs", "Blood-Red Breath", "Thrown Aside", "Old Hunger"], SOUTH),
    # ================================================================ Dustbelch Grotto (39-41)
    "Dustbelch Feaster":      ("humanoid_warrior", 39, 40, None, "ogre_1", "warrior", "physical",
                               ["Club", "Gnawed Bone Throw", "Full Belly"], GR),
    "Dustbelch Pit Fighter":  ("humanoid_warrior", 40, 41, None, "dw_ogre_brute", "warrior", "physical",
                               ["Fist", "Haymaker", "Crowd's Roar"], GR),
    "Dustbelch Ogre-Mage":    ("humanoid_caster", 39, 40, None, "ogre_2", "caster", "fire",
                               ["Fireball", "Flame Burst", "Smouldering"], GR),
    "Grotto Rat":             ("beast_fast", 39, 40, None, "rat_plague_1", "beast", "nature",
                               ["Bite", "Gnaw", "Filth Fever"], GR),
    "Gorlash the Glutton":    ("humanoid_warrior", 40, 40, 2.2, "dw_leaking_ogre", "boss", "physical", [], GR),
    "Brawlmaster Urg":        ("humanoid_warrior", 41, 41, 2.4, "dw_ogre_brute", "boss", "physical", [], GR),
    "Krog and Vagga, the Two Heads": ("humanoid_caster", 41, 41, 2.4, "dw_two_faced_ogre", "boss", "fire", [], GR),
    # ================================================================ the Bone Hollow (45-47)
    "Scar Cultist":           ("humanoid_caster", 45, 46, None, "br_warlock", "caster", "shadow",
                               ["Shadow Bolt", "Shadowflame", "Brand of the Brood"], HO),
    "Hollow Whelp":           ("beast_fast", 45, 46, None, "black_whelp", "beast", "fire",
                               ["Claw", "Ember Breath", "Scorch Wound"], HO),
    "Hollow Dragonspawn":     ("humanoid_warrior", 46, 47, None, "black_dragonspawn", "warrior", "fire",
                               ["Glaive Sweep", "Burning Thrust", "Scaled Guard"], HO),
    "Hollow Broodkeeper":     ("humanoid_warrior", 45, 47, None, "br_warcaller", "warrior", "physical",
                               ["Spiked Maul", "Brood Rally", "Keeper's Guard"], HO),
    "Cinderwing":             ("beast_large", 46, 46, 2.2, "red_drake_loose", "boss", "fire", [], HO),
    "Flamecaller Ozrath":     ("humanoid_caster", 46, 46, 2.2, "black_flamecaller", "boss", "fire", [], HO),
    "Ashvex, Brood of the Scar": ("beast_large", 47, 47, 2.4, "black_drake", "boss", "fire", [], HO),
}
RARES = {n for n, r in ROSTER.items() if r[3] and r[8] in (NORTH, SOUTH)}
BOSSES = {n for n, r in ROSTER.items() if r[3] and r[8] in (GR, HO)}


def kit(name):
    """Open-world kits by shape (the Wetlands pattern)."""
    template, lo, hi, mult, _s, shape, school, names, _w = ROSTER[name]
    t = T(hi)
    s = school
    dispel = {"nature": "poison", "shadow": "curse"}.get(s, "magic")
    if shape == "beast":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                dot(names[2], int(t * 0.27), 3, 3, school=s, **({"dispel_type": dispel} if s != "physical" else {}))]
    if shape == "warrior":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                buff(names[2], 6, 3, {"armor": 140})]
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


def boss(level, school, basic, second, heavy, spread, signature, *, aoe=True, extra=()):
    b = B(level)
    k = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
         dmg(heavy, int(b * 1.3), cooldown=4, school=school)]
    k.append(dmg(spread, int(b * 0.7), cooldown=5, school=school, is_aoe=True) if aoe
             else dot(spread, int(b * 0.4), 5, 4, school=school))
    k.extend(extra)
    k.extend(signature)
    k.append(dict(name="Last Stand", kind="buff", amount=0, cooldown=99, mana_cost=0, school=school,
                  duration=30, self_only=True, hp_below=0.3, stat_mods={"attack_power": int(b * 0.4)}))
    return k


def boss_kits():
    k = {}
    k["Gorlash the Glutton"] = boss(40, "physical", "Greasy Fist", "Thrown Haunch", "Belly Flop", "Belch",
                                    [dmg("Second Helpings", int(B(40) * 1.8), cooldown=4),
                                     hit_with("Covered in Grease", int(B(40) * 0.6), {"haste": -18}, 4)],
                                    extra=[heal("Eat Off the Floor", int(B(40) * 1.2), 6)])
    k["Brawlmaster Urg"] = boss(41, "physical", "Bare Knuckles", "Uppercut", "Pile Driver", "Crowd Surge",
                                [dmg("Down for the Count", int(B(41) * 1.8), cooldown=4),
                                 stun_hit("Headlock", int(B(41) * 1.1), 6)])
    k["Krog and Vagga, the Two Heads"] = boss(41, "fire", "Krog's Club", "Vagga's Fireball", "Two Heads Agree",
                                              "Arguing Flames",
                                              [dmg("Both Heads at Once", int(B(41) * 1.0), cooldown=5,
                                                   school="fire", is_aoe=True),
                                               dot("Vagga's Curse", int(B(41) * 0.5), 5, 4, school="fire",
                                                   dispel_type="magic"),
                                               stun_hit("Krog Sits On You", int(B(41) * 1.1), 6)])
    k["Cinderwing"] = boss(46, "fire", "Bite", "Strain at the Chain", "Tail Lash", "Gout of Flame",
                           [dmg("Wings of Cinder", int(B(46) * 1.8), cooldown=4, school="fire"),
                            dot("Cindered", int(B(46) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["Flamecaller Ozrath"] = boss(46, "fire", "Shadowflame Bolt", "Brand of the Brood", "Call the Fire",
                                   "Ring of Flame",
                                   [dmg("The Heart Burns", int(B(46) * 1.0), cooldown=5, school="fire", is_aoe=True),
                                    dot("Black Fire", int(B(46) * 0.5), 5, 4, school="fire", dispel_type="magic")],
                                   extra=[heal("Fire Feeds Me", int(B(46) * 1.2), 6, school="fire")])
    k["Ashvex, Brood of the Scar"] = boss(47, "fire", "Brood Claw", "Searing Breath", "Tail Smash",
                                          "Fire in the Skull",
                                          [dmg("The Old Bones Wake", int(B(47) * 1.0), cooldown=5, school="fire",
                                               is_aoe=True),
                                           dot("Burning Scales", int(B(47) * 0.5), 5, 4, school="fire",
                                               dispel_type="magic"),
                                           stun_hit("Pinned Under Her", int(B(47) * 1.1), 6)])
    return k


NORTH_OPEN = {"Badlands Buzzard": 3, "Badlands Hyena": 3, "Crag Lizard": 3}
SOUTH_OPEN = {"Ridge Huntress": 3, "Badlands Vulture": 3, "Hoodoo Lizard": 2}

#: map subzone -> its table. The band each subzone keeps to is in BANDS, and checked.
TABLES = {
    NORTH: {
        "open_zone": NORTH_OPEN,
        "subzones": {
            "The Red Flats": NORTH_OPEN,
            "The Algaz Road": {"Badlands Buzzard": 4, "Badlands Hyena": 4, "Crag Lizard": 3},
            "The Kargath Road": {"Badlands Hyena": 4, "Kargath Road Scorpid": 4, "Badlands Buzzard": 2,
                                 "Broken Tooth": 0},
            "The Trogg Runs": {"Stonevault Trogg": 5, "Stonevault Bonesnapper": 4},
            "The Uldaman Dig": {"Dig Trogg": 4, "Shadowforge Digger": 4, "Shadowforge Slagcaller": 3,
                                "Awakened Stone Sentry": 3},
            "The Slot Canyons": {"Slot Canyon Rattler": 4, "Canyon Cougar": 4, "Flash-Flood Dust Devil": 3,
                                 "Rumbler": 0},
            "The Buttes": {"Butte Vulture": 4, "Redstone Basilisk": 4, "Butte Scorpid": 3, "Zaricotl": 0},
            "The Dustbelch Mounds": {"Dustbelch Ogre": 5, "Dustbelch Mauler": 4, "Dustbelch Brute": 3},
            "The First Statues": {"Petrified Wanderer": 4, "Keeper's Stone Sentry": 4, "Titan Stone Keeper": 3},
        },
    },
    SOUTH: {
        "open_zone": SOUTH_OPEN,
        "subzones": {
            "The Red Waste": SOUTH_OPEN,
            "The Kargath Road": {"Ridge Huntress": 4, "Badlands Vulture": 4},
            "The Hoodoo Fields": {"Hoodoo Basilisk": 4, "Hoodoo Lizard": 4, "Hoodoo Rumbler": 3, "Gravelmaw": 0},
            "The Scorpid Wash": {"Wash Scorpid": 5, "Wash Vulture": 3, "Wash Dust Devil": 3},
            "Angor Fortress": {"Shadowforge Warrior": 5, "Shadowforge Ambusher": 3, "Shadowforge Flame Keeper": 3,
                               "Angor Warden": 2, "War Golem": 0},
            "The Catalogue Ground": {"Petrified Husk": 4, "Keeper's Stoneward": 4, "Cataloguing Construct": 3,
                                     "Catalogue Keeper": 3, "Anathemus": 0},
            "The Scar": {"Scar Whelp": 4, "Scar Flamecaller": 4, "Scar Drake": 3, "Scar Dragonspawn": 3,
                         "Hematos": 0},
            "The Gorge Pass": {"Gorge Pass Basalt Elemental": 4, "Blackrock Outrunner": 4},
        },
    },
}
#: the band each subzone keeps to (Kyle: "ensure that subzones restrict levels")
BANDS = {
    NORTH: {"The Red Flats": (35, 37), "The Algaz Road": (35, 36), "The Kargath Road": (35, 37),
            "The Trogg Runs": (36, 37), "The Uldaman Dig": (37, 39), "The Slot Canyons": (37, 39),
            "The Buttes": (38, 40), "The Dustbelch Mounds": (39, 41), "The First Statues": (39, 41)},
    SOUTH: {"The Red Waste": (41, 43), "The Kargath Road": (41, 42), "The Hoodoo Fields": (42, 43),
            "The Scorpid Wash": (42, 44), "Angor Fortress": (44, 46), "The Catalogue Ground": (44, 46),
            "The Scar": (45, 47), "The Gorge Pass": (46, 47)},
}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Broken Tooth": [
        ("Broken Tooth's Jawbone Club", "main_hand", "of the Tiger", ("w", "mace_1h"), "agi_physical"),
        ("Cackling Hide Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Road-Dust Wraps", "wrist", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Scavenger's Mail Boots", "feet", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "Rumbler": [
        ("Rumbler's Heartstone Pendant", "neck", "of the Bear", None, "str_physical"),
        ("Slot Canyon Greaves", "legs", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Quaking Ground Staff", "main_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Gravel-Packed Belt", "waist", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Zaricotl": [
        ("Zaricotl's Pinion Cloak", "back", "of the Owl", None, "spi_healer"),
        ("Butte-Rider's Bow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical"),
        ("Talon-Torn Mantle", "shoulder", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Carrion Picker's Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical")],
    "Gravelmaw": [
        ("Gravelmaw's Crystal Eye", "ring", "of the Sorcerer", None, "int_caster"),
        ("Hoodoo-Scale Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Stone-Gazed Sabatons", "feet", "of the Bear", ("a", "plate"), "str_physical"),
        ("Basilisk-Hide Hood", "head", "of the Monkey", ("a", "leather"), "agi_physical")],
    "War Golem": [
        ("War Golem's Piston Hammer", "main_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Angor Siege Pauldrons", "shoulder", "of the Gladiator", ("a", "plate"), "str_physical"),
        ("Overcharged Coil Pendant", "neck", "of the Invoker", None, "int_caster"),
        ("Golem-Oil Leggings", "legs", "of the Physician", ("a", "leather"), "spi_healer")],
    "Anathemus": [
        ("Anathemus's Boulder Fist", "off_hand", "of the Bear", ("w", "shield"), "str_physical"),
        ("Mountain-Walker's Girdle", "waist", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Catalogue-Stone Circlet", "head", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Sandstone Giant's Bracers", "wrist", "of the Gorilla", ("a", "mail"), "str_int_hybrid")],
    "Hematos": [
        ("Hematos's Fang", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Blood-Red Scale Leggings", "legs", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Old Hunger Robe", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Scar-Burned Gauntlets", "hands", "of the Owl", ("a", "plate"), "spi_healer")],
}
#: cave boss -> four
BOSS_POOLS = {
    "Gorlash the Glutton": [
        ("Gorlash's Carving Knife", "main_hand", "of the Monkey", ("w", "dagger"), "agi_physical"),
        ("Feasting Hall Apron", "chest", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Grease-Slick Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Larder Keeper's Belt", "waist", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "Brawlmaster Urg": [
        ("Urg's Knuckle Wraps", "hands", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Pit Fighter's Girdle", "waist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Crowd-Roar Pendant", "neck", "of the Gorilla", None, "str_int_hybrid"),
        ("Ringside Mantle", "shoulder", "of the Invoker", ("a", "cloth"), "int_caster")],
    "Krog and Vagga, the Two Heads": [
        ("Vagga's Fire-Scorched Staff", "main_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Krog's Skull Knocker", "main_hand", "of the Bear", ("w", "mace_2h"), "str_physical"),
        ("Two-Headed Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Chieftain's Ogre-Hide Boots", "feet", "of the Owl", ("a", "leather"), "spi_healer")],
    "Cinderwing": [
        ("Cinderwing's Broken Shackle", "wrist", "of the Gladiator", ("a", "plate"), "str_physical"),
        ("Chain-Scarred Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Ember-Scale Cloak", "back", "of the Sorcerer", None, "int_caster"),
        ("Captive Drake's Band", "ring", "of the Wolf", None, "agi_int_hybrid")],
    "Flamecaller Ozrath": [
        ("Ozrath's Branding Wand", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("Heart Cavity Vestments", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Cultist's Shadowflame Hood", "head", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Brood-Sworn Pauldrons", "shoulder", "of the Gorilla", ("a", "plate"), "str_int_hybrid")],
    "Ashvex, Brood of the Scar": [
        ("Ashvex's Scale-Edged Glaive", "main_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Brood of the Scar Jerkin", "chest", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Skull Chamber Mantle", "shoulder", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Scar-Born Heart Pendant", "neck", "of the Sorcerer", None, "int_caster")],
}

#: gathering for the two maps (tools/qa_gathering_legality.py holds the tiers to the band)
NODES = {
    "badlands_north": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_firebloom": 3, "herb_wild_steelbloom": 3, "herb_kingsblood": 2, "herb_goldthorn": 2,
        "herb_khadgar": 2, "herb_fadeleaf": 1, "herb_liferoot": 1,
        "ore_iron": 3, "ore_gold": 2, "ore_mithril": 2, "ore_coal": 2, "ore_truesilver": 1,
        "wood_bloodroot_stump": 2, "wood_thornveil_stump": 2}},
    "badlands_south": {"slots": 26, "active_percent": 0.42, "table": {
        "herb_firebloom": 3, "herb_khadgar": 3, "herb_goldthorn": 2, "herb_sungrass": 2, "herb_purple_lotus": 2,
        "ore_mithril": 4, "ore_truesilver": 2, "ore_gold": 1, "ore_coal": 2,
        "wood_bloodwood_tree": 2, "wood_bloodroot_stump": 2}},
}
FISH = {"slots": 6, "active_percent": 0.6, "table": {"fish_redgill": 3, "fish_stonescale_eel": 3,
                                                      "fish_spotted_yellowtail": 2}}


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
        if p.endswith(("badlands_rare_loot.json", "badlands_caves_boss_loot.json")):
            continue
        try:
            s = Path(p).read_text(encoding="utf-8")
        except Exception:
            continue
        names.update(re.findall(r'"name": "([^"]+)"', s))
    return names


def check(rare_loot, boss_loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from tools import handbuilt_badlands_north as BN, handbuilt_badlands_south as BS
    bad = []
    for zone, mod in ((NORTH, BN), (SOUTH, BS)):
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
    open_roster = {n for n, r in ROSTER.items() if r[8] in (NORTH, SOUTH)}
    if named != open_roster:
        bad.append(f"tables and roster differ: {sorted(named ^ open_roster)}")
    if set(RARE_POOLS) != RARES:
        bad.append(f"rare pools and rares differ: {sorted(set(RARE_POOLS) ^ RARES)}")
    if set(BOSS_POOLS) != BOSSES:
        bad.append(f"boss pools and bosses differ: {sorted(set(BOSS_POOLS) ^ BOSSES)}")
    for cave in BC.CAVES:
        BC.build(cave)
        placed = set(BC.BOSSES[cave])
        ours = {n for n in BOSSES if ROSTER[n][8] == cave}
        if placed != ours:
            bad.append(f"{cave}: bosses on the map {sorted(placed)} differ from the roster {sorted(ours)}")
        lo, hi = CAVE_LEVELS[cave]
        for n, r in ROSTER.items():
            if r[8] == cave and not (lo <= r[1] and r[2] <= hi):
                bad.append(f"{n} ({r[1]}-{r[2]}) sits outside {cave} {lo}-{hi}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        if not (ROOT / "assets/creatures" / f"{r[4]}.png").exists():
            bad.append(f"{name}'s sprite {r[4]} is not on disk")
        prev = existing.get(name)
        if prev and prev.get("ability_kit") != kit_slug(name):
            bad.append(f"{name} is already a different creature in creatures.json")
    names = [i["name"] for v in list(rare_loot.values()) + list(boss_loot.values()) for i in v]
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
    rare_loot, rows1 = _make_pool(RARE_POOLS, lambda n: ROSTER[n][2] + 3, "bad_")
    boss_loot, rows2 = _make_pool(BOSS_POOLS, lambda n: ROSTER[n][2] + 2, "badc_")
    bad = check(rare_loot, boss_loot) + loot_audit(rows1) + loot_audit(rows2)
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
    kits = {kit_slug(n): kit(n) for n, r in ROSTER.items() if r[5] != "boss"}
    kits.update({kit_slug(n): v for n, v in boss_kits().items()})
    merge_json(KITS, "kits", kits, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(enc, raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: ({"name": s, "safe": True, "creatures": {}} if c is None else
                                 {"name": s, "creatures": dict(c)}) for s, c in table["subzones"].items()}
    for cave in BC.CAVES:
        caves = enc["zones"].setdefault(BC.PARENT[cave], {}).setdefault("caves", {})
        caves[cave] = {"name": cave,
                       "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items() if r[8] == cave}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""),
                          encoding="utf-8")
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    indent, newline = _detect_format(lv, raw)
    lv["zones"].update(CAVE_LEVELS)
    LEVELS.write_text(json.dumps(lv, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    for key, pool in NODES.items():
        nd["zones"][key] = dict(pool, fishing=dict(FISH))
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    out = {"_notes": ("The Badlands' open-world rares (35-47). ONE item per kill from the rare's four; item_level = "
                      "the rare's level + 3. Hand-authored in tools/build_badlands_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": ("Boss loot for the Badlands' two caves (39-47). ONE item per kill from the boss's four; "
                      "item_level = boss level + 2. Hand-authored in tools/build_badlands_content.py.")}
    out.update(boss_loot)
    CAVE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    import os
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(RARES)} rares, {len(BOSSES)} cave bosses); "
          f"{len(rows1)} rare items, {len(rows2)} boss items; gathering on {', '.join(NODES)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
