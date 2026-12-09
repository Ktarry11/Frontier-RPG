#!/usr/bin/env python3
"""The Wetlands' creatures: the open world of both maps, their rares and rare loot, the two caves and their bosses and
boss loot, encounter tables, zone levels and gathering. Idempotent.

    PYTHONPATH=. python3 tools/build_wetlands_content.py

claude/wetlands_plan.md. Kyle, 8 Dec 2026: the Wetlands are 30-37, and a level 30 mustn't get stomped by a level 37,
so the zone is split through Menethil (North 30-33, South 33-37) and EVERY subzone table keeps to its own narrow band
(the bands are checked below, not assumed). The Earth graft is the bayou in the south; the threats are the Dragonmaw,
the red dragons that got loose from Grim Batol when the water came in, and the bayou's own beasts. In the north it's
the old Wetlands: murlocs, gnolls, raptors, crocolisks, fen creepers and the Dark Irons squatting in Dun Modr.

SPRITES are the game's own, plus Kyle's ek_middle_creatures sheet (8 Dec 2026) for the Dragonmaw, the reds and the
bayou's beasts.

THE NUMBERS are the game's 30s (read off Arathi and Stranglethorn, not assumed): trash basic 4L - 10; a boss's or
rare's basic 9L - 30 (Arathi's 30s bosses open at about 270 to 380), cave bosses at multiplier 2.4 on the way through
and 2.2 optional, rares at 1.8. Every boss carries something dangerous (tools/qa_dungeon_boss_turns.py).

LOOT. Rares: one item a kill from four, item level = the rare's level + 3. Cave bosses: four each, item level = the
boss's level + 2. Every pool spreads over the armour types and the stat templates; no trinkets.

GATHERING is the 30s ladder the zones round it use (Arathi, Stranglethorn): liferoot and kingsblood heavy, as the
Wetlands always were, fadeleaf and purple lotus in the bayou, iron and gold, mithril starting in the south, and the
marsh woods.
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
from tools import handbuilt_wetlands_caves as WC  # noqa: E402

RARE_LOOT = ROOT / "data/loot/wetlands_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/wetlands_caves_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
NORTH, SOUTH = "Wetlands North", "Wetlands South"
TH, PN = WC.THELGEN, WC.PENS
CAVE_LEVELS = {TH: [31, 33], PN: [35, 37]}


def T(level):
    return 4 * level - 10


def B(level):
    return 9 * level - 30


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
#: where is NORTH, SOUTH or a cave
ROSTER = {
    # ================================================================ Wetlands North (30-33)
    "Bluegill Murloc":        ("humanoid_warrior", 30, 31, None, "murloc_1", "warrior", "physical",
                               ["Rusty Spear", "Flailing Strike", "Slick Scales"], NORTH),
    "Bluegill Tidehunter":    ("humanoid_rogue", 30, 31, None, "murloc_3", "beast", "physical",
                               ["Net Throw", "Gutting Jab", "Salt in the Wound"], NORTH),
    "Bluegill Oracle":        ("humanoid_caster", 31, 32, None, "murloc_oracle", "caster", "frost",
                               ["Frost Bolt", "Tide Surge", "Brine Curse"], NORTH),
    "Wetlands Raptor":        ("beast_fast", 30, 31, None, "raptor_1", "beast", "physical",
                               ["Bite", "Leaping Rake", "Rending Claws"], NORTH),
    "Sundown Ripper":         ("beast_fast", 31, 32, None, "raptor_2", "beast", "physical",
                               ["Savage Bite", "Flanking Lunge", "Torn Hamstring"], NORTH),
    "Wetlands Crocolisk":     ("beast_large", 30, 32, None, "crocolisk_1", "warrior", "physical",
                               ["Snap", "Death Roll", "Armoured Hide"], NORTH),
    "Mosshide Gnoll":         ("humanoid_warrior", 31, 32, None, "gnoll_1", "warrior", "physical",
                               ["Club", "Mangy Bite", "Mud-Caked Hide"], NORTH),
    "Mosshide Mystic":        ("humanoid_caster", 31, 33, None, "gnoll_2", "caster", "nature",
                               ["Bog Bolt", "Fen Fever", "Rotting Mud"], NORTH),
    "Fen Creeper":            ("elemental_bruiser", 31, 33, None, "bog_lord_1", "bruiser", "nature",
                               ["Vine Lash", "Peat Slam", "Entangling Muck"], NORTH),
    "Dun Modr Squatter":      ("humanoid_warrior", 32, 33, None, "dark_iron_digger", "warrior", "physical",
                               ["Pick Swing", "Shoulder Charge", "Iron Skin"], NORTH),
    "Dun Modr Firecaller":    ("humanoid_caster", 32, 33, None, "dark_iron_slagcaller", "caster", "fire",
                               ["Slag Bolt", "Ember Burst", "Scorch"], NORTH),
    "Dragonmaw Scout":        ("humanoid_ranged", 32, 33, None, "dm_grunt", "warrior", "physical",
                               ["Thrown Axe", "Hamstring Throw", "Scout's Guard"], NORTH),
    "Dragonmaw Netter":       ("humanoid_warrior", 32, 33, None, "dm_chain_handler", "warrior", "physical",
                               ["Hooked Chain", "Drag Down", "Chain Guard"], NORTH),
    "Creep Gator":            ("beast_large", 32, 33, None, "bayou_alligator", "bruiser", "physical",
                               ["Jaws", "Tail Sweep", "Pulled Under"], NORTH),
    "Fen Mosquito Swarm":     ("beast_fast", 31, 32, None, "swamp_mosquito_swarm", "beast", "nature",
                               ["Bite", "Swarm", "Swamp Fever"], NORTH),
    # ---- Wetlands North's rares
    "Gnawbone, Mosshide Alpha": ("humanoid_warrior", 33, 33, 1.8, "gnoll_2", "rare", "physical",
                                 ["Gnawbone's Club", "Pack Howl", "Knocked Into the Mud", "Alpha's Rage"], NORTH),
    "Razormaw":               ("beast_fast", 32, 32, 1.8, "raptor_4", "rare", "physical",
                               ["Razor Bite", "Pack Leader's Rake", "Pounced", "Blood Frenzy"], NORTH),
    "Thane Grakkus the Squatter": ("humanoid_warrior", 33, 33, 1.8, "dark_iron_warlord", "rare", "fire",
                                   ["Squatter's Hammer", "Slag Wave", "Hammered Flat", "Dark Iron Pride"], NORTH),
    # ================================================================ Wetlands South (33-37)
    "Sawgrass Cottonmouth":   ("beast_fast", 33, 34, None, "swamp_cottonmouth", "beast", "nature",
                               ["Fang", "Coiled Strike", "Cottonmouth Venom"], SOUTH),
    "Bayou Heron":            ("beast_fast", 33, 34, None, "bog_heron_stalker", "beast", "physical",
                               ["Spear Beak", "Stab and Toss", "Wing Buffet"], SOUTH),
    "Bayou Mosquito Swarm":   ("beast_fast", 33, 34, None, "swamp_mosquito_swarm", "beast", "nature",
                               ["Bite", "Cloud of Them", "Bayou Fever"], SOUTH),
    "Bayou Alligator":        ("beast_large", 34, 36, None, "bayou_alligator", "bruiser", "physical",
                               ["Jaws", "Death Roll", "Dragged Under"], SOUTH),
    "Alligator Snapper":      ("beast_large", 34, 35, None, "swamp_snapping_turtle", "warrior", "physical",
                               ["Snap", "Shell Slam", "Into the Shell"], SOUTH),
    "Black Water Lurker":     ("beast_large", 34, 36, None, "ps_bog_lurker", "bruiser", "nature",
                               ["Lurching Grab", "Black Water Surge", "Clinging Muck"], SOUTH),
    "Cypress Bog Lord":       ("elemental_bruiser", 35, 36, None, "bog_lord_2", "bruiser", "nature",
                               ["Root Fist", "Bog Quake", "Sucking Mud"], SOUTH),
    "Dragonmaw Grunt":        ("humanoid_warrior", 34, 35, None, "dm_grunt", "warrior", "physical",
                               ["Axe Chop", "Shield Bash", "Dragonhide Guard"], SOUTH),
    "Dragonmaw Bonecrusher":  ("humanoid_warrior", 35, 36, None, "dm_bonecrusher", "warrior", "physical",
                               ["Spiked Maul", "Bone-Crushing Swing", "Battle Fury"], SOUTH),
    "Dragonmaw Chain-Handler": ("humanoid_warrior", 34, 36, None, "dm_chain_handler", "warrior", "physical",
                                ["Hooked Chain", "Lashing Whip", "Chain Guard"], SOUTH),
    "Dragonmaw Flamebinder":  ("humanoid_caster", 35, 36, None, "dm_shaman", "caster", "fire",
                               ["Flame Shock", "Dragonfire Totem", "Binding Brand"], SOUTH),
    "Dragonmaw Whelp-Rider":  ("humanoid_warrior", 35, 36, None, "dm_whelp_rider", "warrior", "fire",
                               ["Riding Lance", "Whelp's Breath", "Saddle Guard"], SOUTH),
    "Grim Batol Gatekeeper":  ("humanoid_warrior", 36, 37, None, "dm_bonecrusher", "warrior", "physical",
                               ["Gate Cleaver", "Heavy Sweep", "Iron Hold"], SOUTH),
    "Loose Red Whelp":        ("beast_fast", 35, 36, None, "red_whelp_feral", "beast", "fire",
                               ["Claw", "Spark Breath", "Scorch Wound"], SOUTH),
    "Unchained Red Drake":    ("beast_large", 36, 37, None, "red_drake_loose", "bruiser", "fire",
                               ["Rake", "Flame Breath", "Wing Buffet"], SOUTH),
    "Red Broodguard":         ("beast_large", 36, 37, None, "red_broodguard_drake", "warrior", "fire",
                               ["Broodguard Bite", "Fire Lash", "Guard the Nest"], SOUTH),
    "Red Dragonspawn Renegade": ("humanoid_warrior", 36, 37, None, "red_dragonspawn", "warrior", "fire",
                                 ["Glaive Sweep", "Burning Thrust", "Scaled Guard"], SOUTH),
    "Algaz Trogg":            ("humanoid_warrior", 36, 37, None, "trogg", "warrior", "physical",
                               ["Club", "Rock Throw", "Thick Skull"], SOUTH),
    # ---- Wetlands South's rares
    "Old Bonnie":             ("beast_large", 36, 36, 1.8, "bayou_bull_gator", "rare", "physical",
                               ["Old Bonnie's Jaws", "The Roll", "Held Under", "Forty Years Mean"], SOUTH),
    "The Cottonmouth Queen":  ("beast_fast", 35, 35, 1.8, "swamp_cottonmouth", "rare", "nature",
                               ["Queen's Fang", "Black Water Coil", "Venom Lock", "Shedding Rage"], SOUTH),
    "Warmaster Drogg Ashjaw": ("humanoid_warrior", 36, 36, 1.8, "dm_warlord", "rare", "physical",
                               ["Warmaster's Axe", "Rally the Camp", "Chained and Beaten", "No Surrender"], SOUTH),
    "Rustcollar":             ("beast_large", 37, 37, 1.8, "red_dragon_maddened", "rare", "fire",
                               ["Rustcollar's Fangs", "Wild Flame", "Broken Chain Lash", "Never Again"], SOUTH),
    # ================================================================ Thelgen Rock (31-33)
    "Thelgen Ooze":           ("elemental_bruiser", 31, 32, None, "ooze_acid_1", "bruiser", "nature",
                               ["Slap", "Acid Splash", "Corroded"], TH),
    "Gelatinous Spawn":       ("elemental_caster", 31, 32, None, "slime_green_1", "caster", "nature",
                               ["Spit", "Burst", "Sticky Slime"], TH),
    "Slime-Fed Rat":          ("beast_fast", 31, 32, None, "rat_plague_1", "beast", "nature",
                               ["Bite", "Gnaw", "Filth Fever"], TH),
    "Lost Dark Iron Digger":  ("humanoid_warrior", 32, 33, None, "dark_iron_digger", "warrior", "physical",
                               ["Pick", "Desperate Swing", "Iron Skin"], TH),
    "The Mother of Ooze":     ("elemental_bruiser", 33, 33, 2.4, "ooze_acid_2", "boss", "nature",
                               [], TH),
    "Foreman Grisk":          ("humanoid_warrior", 33, 33, 2.2, "dark_iron_warlord", "boss", "fire", [], TH),
    "The Slime-Glutted Lurker": ("beast_large", 32, 32, 2.2, "ps_bog_lurker", "boss", "nature", [], TH),
    # ================================================================ the Drowned Pens (35-37)
    "Pens Handler":           ("humanoid_warrior", 35, 36, None, "dm_chain_handler", "warrior", "physical",
                               ["Prod", "Hooked Chain", "Handler's Guard"], PN),
    "Pens Flamebinder":       ("humanoid_caster", 35, 36, None, "dm_shaman", "caster", "fire",
                               ["Binding Flame", "Brand", "Searing Chain"], PN),
    "Drowned-Pen Whelp":      ("beast_fast", 35, 36, None, "red_whelp_feral", "beast", "fire",
                               ["Claw", "Flicker of Flame", "Wet Smoke"], PN),
    "Pen-Bred Drake":         ("beast_large", 36, 37, None, "red_broodguard_drake", "bruiser", "fire",
                               ["Rake", "Steam Breath", "Thrash"], PN),
    "Kaelthrasa the Unchained": ("beast_large", 37, 37, 2.4, "red_dragon_matriarch", "boss", "fire", [], PN),
    "Pen-Master Grukhar":     ("humanoid_warrior", 36, 36, 2.4, "dm_warlord", "boss", "physical", [], PN),
    "Chainscale":             ("beast_large", 36, 36, 2.2, "red_drake_loose", "boss", "fire", [], PN),
}
RARES = {n for n, r in ROSTER.items() if r[3] and r[8] in (NORTH, SOUTH)}
BOSSES = {n for n, r in ROSTER.items() if r[3] and r[8] in (TH, PN)}


def kit(name):
    """Open-world kits by shape (the Winterspring pattern, on the 30s numbers)."""
    template, lo, hi, mult, _s, shape, school, names, _w = ROSTER[name]
    t = T(hi)
    s = school
    dispel = {"nature": "poison", "shadow": "curse"}.get(s, "magic")
    if shape == "beast":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                dot(names[2], int(t * 0.27), 3, 3, school=s, **({"dispel_type": dispel} if s != "physical" else {}))]
    if shape == "warrior":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                buff(names[2], 6, 3, {"armor": 110})]
    if shape == "caster":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.84), cooldown=5, school=s, is_aoe=True),
                dot(names[2], int(t * 0.27), 3, 3, school=s, dispel_type=dispel)]
    if shape == "bruiser":
        return [dmg(names[0], t + 6, school=s), dmg(names[1], int(t * 0.84), cooldown=4, school=s, is_aoe=True),
                debuff(names[2], 5, 2, {"dodge_rating": -14}, school=s)]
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
    k["The Mother of Ooze"] = boss(33, "nature", "Engulf", "Acid Gout", "Dissolve", "The Well Overflows",
                                   [dmg("Everything Here Came From Her", int(B(33) * 1.0), cooldown=5, school="nature",
                                        is_aoe=True),
                                    dot("Eaten Away", int(B(33) * 0.5), 5, 4, school="nature", dispel_type="poison")],
                                   extra=[heal("Drink From the Spring", int(B(33) * 1.2), 6, school="nature")])
    k["Foreman Grisk"] = boss(33, "fire", "Foreman's Hammer", "Slag Toss", "Cave-In", "Blasting Powder",
                              [dmg("Bring the Roof Down", int(B(33) * 1.8), cooldown=4),
                               stun_hit("Buried in Rubble", int(B(33) * 1.1), 6)])
    k["The Slime-Glutted Lurker"] = boss(32, "nature", "Gulp", "Slime Spew", "Lurching Crush", "Belch",
                                         [dmg("Too Full to Stop", int(B(32) * 1.8), cooldown=4, school="nature"),
                                          hit_with("Slimed", int(B(32) * 0.6), {"haste": -18}, 4, school="nature")])
    k["Kaelthrasa the Unchained"] = boss(37, "fire", "Brood Mother's Claw", "Searing Breath", "Tail Smash",
                                         "Fire on the Water",
                                         [dmg("Every Year in Chains", int(B(37) * 1.0), cooldown=5, school="fire",
                                              is_aoe=True),
                                          dot("Burning in the Wet", int(B(37) * 0.5), 5, 4, school="fire",
                                              dispel_type="magic"),
                                          stun_hit("Pinned Under Her", int(B(37) * 1.1), 6)])
    k["Pen-Master Grukhar"] = boss(36, "physical", "Pen-Master's Axe", "Whip Crack", "Break the Spirit",
                                   "Chain Sweep",
                                   [dmg("Back in Your Cell", int(B(36) * 1.8), cooldown=4),
                                    hit_with("Shackled", int(B(36) * 0.6), {"haste": -20}, 4)])
    k["Chainscale"] = boss(36, "fire", "Bite", "Strain at the Chain", "Snap Free", "Gout of Flame",
                           [dmg("The Chain Breaks", int(B(36) * 1.8), cooldown=4, school="fire"),
                            dot("Torched", int(B(36) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    return k


NORTH_OPEN = {"Wetlands Raptor": 3, "Wetlands Crocolisk": 3, "Mosshide Gnoll": 2, "Fen Mosquito Swarm": 2}
SOUTH_OPEN = {"Bayou Heron": 3, "Sawgrass Cottonmouth": 3, "Bayou Alligator": 2, "Bayou Mosquito Swarm": 2}

#: map subzone -> its table. The band each subzone keeps to is in BANDS, and checked.
TABLES = {
    NORTH: {
        "open_zone": NORTH_OPEN,
        "subzones": {
            "The Wet Grass": NORTH_OPEN,
            "The Thandol Span": {"Wetlands Raptor": 5, "Wetlands Crocolisk": 3},
            "Baradin Shore": {"Bluegill Murloc": 4, "Bluegill Tidehunter": 4, "Wetlands Crocolisk": 2},
            "The Bluegill Huts": {"Bluegill Murloc": 4, "Bluegill Tidehunter": 3, "Bluegill Oracle": 4},
            "Thelgen Rock": {"Fen Creeper": 4, "Mosshide Mystic": 3},
            "Dun Modr": {"Dun Modr Squatter": 5, "Dun Modr Firecaller": 4, "Thane Grakkus the Squatter": 0},
            "The Mosshide Fen": {"Mosshide Gnoll": 5, "Mosshide Mystic": 4, "Fen Creeper": 2,
                                 "Gnawbone, Mosshide Alpha": 0},
            "Ironbeard's Tomb": {"Fen Creeper": 4, "Mosshide Gnoll": 3},
            "Sundown Marsh": {"Sundown Ripper": 5, "Wetlands Raptor": 3, "Razormaw": 0},
            "The Creep": {"Creep Gator": 4, "Fen Mosquito Swarm": 4, "Fen Creeper": 2},
            "The Dragonmaw Watch": {"Dragonmaw Scout": 5, "Dragonmaw Netter": 4},
            "The Menethil Road": {"Wetlands Raptor": 3, "Mosshide Gnoll": 3},
        },
    },
    SOUTH: {
        "open_zone": SOUTH_OPEN,
        "subzones": {
            "The Bayou": SOUTH_OPEN,
            "The Sawgrass Flats": {"Bayou Heron": 4, "Sawgrass Cottonmouth": 4, "Bayou Mosquito Swarm": 4},
            "The Families' Landing": None,
            "Black Water": {"Bayou Alligator": 4, "Alligator Snapper": 4, "Black Water Lurker": 3,
                            "The Cottonmouth Queen": 0},
            "The Angerfang Camp": {"Dragonmaw Grunt": 5, "Dragonmaw Chain-Handler": 4, "Dragonmaw Flamebinder": 3,
                                   "Dragonmaw Bonecrusher": 3, "Dragonmaw Whelp-Rider": 2,
                                   "Warmaster Drogg Ashjaw": 0},
            "The Drowned Pens": {"Dragonmaw Chain-Handler": 4, "Loose Red Whelp": 4, "Dragonmaw Flamebinder": 3},
            "Grim Batol's Door": {"Grim Batol Gatekeeper": 4, "Red Dragonspawn Renegade": 4,
                                  "Dragonmaw Bonecrusher": 3},
            "The Nesting Isles": {"Loose Red Whelp": 4, "Unchained Red Drake": 4, "Red Broodguard": 3,
                                  "Rustcollar": 0},
            "The Cypress Deeps": {"Bayou Alligator": 4, "Cypress Bog Lord": 4, "Black Water Lurker": 3,
                                  "Old Bonnie": 0},
            "The Dun Algaz Pass": {"Algaz Trogg": 5, "Red Dragonspawn Renegade": 2},
        },
    },
}
#: the band each subzone keeps to (Kyle: "ensure that subzones restrict levels")
BANDS = {
    NORTH: {"The Wet Grass": (30, 32), "The Thandol Span": (30, 32), "Baradin Shore": (30, 32),
            "The Bluegill Huts": (30, 32), "Thelgen Rock": (31, 33), "Dun Modr": (32, 33),
            "The Mosshide Fen": (31, 33), "Ironbeard's Tomb": (30, 33), "Sundown Marsh": (30, 32),
            "The Creep": (31, 33), "The Dragonmaw Watch": (32, 33), "The Menethil Road": (30, 32)},
    SOUTH: {"The Bayou": (33, 36), "The Sawgrass Flats": (33, 34), "Black Water": (34, 36),
            "The Angerfang Camp": (34, 36), "The Drowned Pens": (34, 36), "Grim Batol's Door": (35, 37),
            "The Nesting Isles": (35, 37), "The Cypress Deeps": (34, 36), "The Dun Algaz Pass": (35, 37)},
}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Gnawbone, Mosshide Alpha": [
        ("Gnawbone's Knotted Club", "main_hand", "of the Bear", ("w", "mace_1h"), "str_physical"),
        ("Mosshide Pelt Vest", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Fen-Mystic's Wraps", "wrist", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Peat-Stained Sabatons", "feet", "of the Gorilla", ("a", "plate"), "str_int_hybrid")],
    "Razormaw": [
        ("Razormaw's Hide Leggings", "legs", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Sundown Talon", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Raptor-Tooth Choker", "neck", "of the Hunt", None, "agi_physical"),
        ("Sawgrass Walker's Robe", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster")],
    "Thane Grakkus the Squatter": [
        ("Squatter's Slag Hammer", "main_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Dun Modr Hearth-Mail", "chest", "of the Owl", ("a", "mail"), "spi_healer"),
        ("Grakkus's Ember Band", "ring", "of the Sorcerer", None, "int_caster"),
        ("Stolen Thane's Girdle", "waist", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Old Bonnie": [
        ("Old Bonnie's Hide Hauberk", "chest", "of the Bear", ("a", "mail"), "str_int_hybrid"),
        ("Gator-Tooth Necklace", "neck", "of the Tiger", None, "agi_physical"),
        ("Deep Water Treads", "feet", "of the Prophet", ("a", "leather"), "spi_healer"),
        ("Bonnie's Bone Cleaver", "main_hand", "of the Champion", ("w", "axe_1h"), "str_physical")],
    "The Cottonmouth Queen": [
        ("Cottonmouth Fang", "main_hand", "of the Invoker", ("w", "dagger"), "int_caster"),
        ("Queen's Scaled Mantle", "shoulder", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Black Water Cowl", "head", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Shed-Skin Wristguards", "wrist", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "Warmaster Drogg Ashjaw": [
        ("Ashjaw War Axe", "main_hand", "of the Bear", ("w", "axe_2h"), "str_physical"),
        ("Angerfang Spaulders", "shoulder", "of the Gladiator", ("a", "plate"), "str_physical"),
        ("Dragonmaw Hunter's Bow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical"),
        ("Warmaster's Totem Cord", "waist", "of the Sorcerer", ("a", "cloth"), "int_caster")],
    "Rustcollar": [
        ("The Rusted Collar", "neck", "of the Gorilla", None, "str_int_hybrid"),
        ("Unchained Scale Leggings", "legs", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Wildflame Staff", "main_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Nest-Warden's Gloves", "hands", "of the Owl", ("a", "leather"), "spi_healer")],
}
#: cave boss -> four
BOSS_POOLS = {
    "The Mother of Ooze": [
        ("Ooze-Mother's Ichor Staff", "main_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Corroded Plate Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Wellspring Slicker", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Gelatin-Set Band", "ring", "of the Sorcerer", None, "int_caster")],
    "Foreman Grisk": [
        ("Grisk's Blasting Pick", "main_hand", "of the Bear", ("w", "axe_1h"), "str_physical"),
        ("Dig Foreman's Helm", "head", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Grisk's Powder-Burned Gloves", "hands", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Lamp-Oil Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster")],
    "The Slime-Glutted Lurker": [
        ("Lurker-Hide Boots", "feet", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Slime-Slick Leggings", "legs", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Glutted Maw Shield", "off_hand", "of the Gladiator", ("w", "shield"), "str_physical"),
        ("Pit-Diver's Cloak", "back", "of the Tiger", None, "agi_physical")],
    "Kaelthrasa the Unchained": [
        ("Kaelthrasa's Broken Chain", "main_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Brood Mother's Scale Vest", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Flame-on-Water Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Unbound Heart Pendant", "neck", "of the Owl", None, "spi_healer")],
    "Pen-Master Grukhar": [
        ("Pen-Master's Cleaver", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Handler's Chain Girdle", "waist", "of the Bear", ("a", "plate"), "str_physical"),
        ("Grukhar's Whipcord Gloves", "hands", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Brand-Keeper's Wand", "ranged", "of the Invoker", ("w", "wand"), "int_caster")],
    "Chainscale": [
        ("Chainscale Bracers", "wrist", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Drake-Fire Cowl", "head", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Last Cell's Leggings", "legs", "of the Hunt", ("a", "leather"), "agi_physical"),
        ("Snapped-Link Ring", "ring", "of the Wolf", None, "agi_int_hybrid")],
}

#: gathering for the two maps (tools/qa_gathering_legality.py holds the tiers to the band)
NODES = {
    "wetlands_north": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_liferoot": 4, "herb_kingsblood": 3, "herb_goldthorn": 2, "herb_khadgar": 2, "herb_bruiseweed": 1,
        "ore_iron": 4, "ore_coal": 2, "ore_gold": 2, "ore_verdant_iron": 2,
        "wood_marshwillow": 3, "wood_nightshade_stump": 2, "wood_thornveil_stump": 2}},
    "wetlands_south": {"slots": 26, "active_percent": 0.42, "table": {
        "herb_liferoot": 4, "herb_kingsblood": 3, "herb_fadeleaf": 3, "herb_purple_lotus": 2,
        "herb_wild_steelbloom": 2, "ore_iron": 3, "ore_gold": 2, "ore_mithril": 2, "ore_verdant_iron": 1,
        "wood_marshwillow": 4, "wood_bloodroot_stump": 2, "wood_duskwood_stump": 2}},
}
FISH = {"slots": 10, "active_percent": 0.6, "table": {"fish_spotted_yellowtail": 2, "fish_greater_sagefish": 3,
                                                       "fish_mithril_head_trout": 3, "fish_stonescale_eel": 2}}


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
        if p.endswith(("wetlands_rare_loot.json", "wetlands_caves_boss_loot.json")):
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
    from tools import handbuilt_wetlands_north as WN, handbuilt_wetlands_south as WS
    bad = []
    for zone, mod in ((NORTH, WN), (SOUTH, WS)):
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
    for cave in WC.CAVES:
        WC.build(cave)
        placed = set(WC.BOSSES[cave])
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
    rare_loot, rows1 = _make_pool(RARE_POOLS, lambda n: ROSTER[n][2] + 3, "wet_")
    boss_loot, rows2 = _make_pool(BOSS_POOLS, lambda n: ROSTER[n][2] + 2, "wetc_")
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
    for cave in WC.CAVES:
        caves = enc["zones"].setdefault(WC.PARENT[cave], {}).setdefault("caves", {})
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

    out = {"_notes": ("The Wetlands' open-world rares (30-37). ONE item per kill from the rare's four; item_level = "
                      "the rare's level + 3. Hand-authored in tools/build_wetlands_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": ("Boss loot for the Wetlands' two caves (31-37). ONE item per kill from the boss's four; "
                      "item_level = boss level + 2. Hand-authored in tools/build_wetlands_content.py.")}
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
