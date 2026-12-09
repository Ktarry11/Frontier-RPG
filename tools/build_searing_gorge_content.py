#!/usr/bin/env python3
"""The Searing Gorge's creatures: the open world of both maps, their rares and rare loot, the two caves and their bosses
and boss loot, encounter tables, zone levels and gathering. Idempotent.

    PYTHONPATH=. python3 tools/build_searing_gorge_content.py

claude/badlands_gorge_steppes_brief.md. Kyle, 8 Dec 2026: the Searing Gorge is 44-52, split through Thorium Point (the
Rim 44-48, the Cauldron 48-52), and every subzone keeps to its own narrow band ("ensure that subzones restrict levels";
checked below, not assumed). The graft is Iceland's rift; the twist is the Seam, the crusts still grinding. On the
Rim: the glacier's yetis and meltwater, the steam fields' elementals, lava spiders, the Dark Irons' slave pits and their
watch on the ridge. In the Cauldron: Ragnaros's loyalist Dark Irons, the Firelord's elementals coming up out of the
Seam, and Blackrock orcs at the mountain's gate.

SPRITES are the game's own.

THE NUMBERS. Trash basic 4L - 10. A boss's or rare's basic follows the Badlands' curve (303 at 37, 4 a level) to 47 and
then climbs a level and a half at a time (351 at 52), so it stays under Deadwind's (350 at 55, 10L - 200) by the time
the levels meet. Cave bosses at multiplier 2.4 on the way through and 2.2 optional, rares at 1.8.

LOOT. Rares: one item a kill from four, item level = the rare's level + 3. Cave bosses: four each, item level = the
boss's level + 2.

GATHERING: firebloom, sungrass, purple lotus, khadgar's and goldthorn; mithril and truesilver on the Rim, thorium
starting in the Cauldron; bloodwood; trout and eel in the glacier's meltwater.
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
from tools import handbuilt_searing_gorge_caves as BC  # noqa: E402

RARE_LOOT = ROOT / "data/loot/searing_gorge_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/searing_gorge_caves_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
NORTH, SOUTH = "The Gorge Rim", "The Cauldron"
GR, HO = BC.TUNNELS, BC.BELOW
CAVE_LEVELS = {GR: [46, 48], HO: [50, 52]}


def T(level):
    return 4 * level - 10


def B(level):
    return int(303 + 4 * (min(level, 47) - 37) + 1.5 * max(0, level - 47))


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
#: where is NORTH, SOUTH or a cave
ROSTER = {
    # ================================================================ the Gorge Rim (44-48)
    "Gorge Buzzard":          ("beast_fast", 44, 45, None, "vulture_2", "beast", "physical",
                               ["Peck", "Diving Rake", "Carrion Rot"], NORTH),
    "Basalt Lizard":          ("beast_fast", 44, 45, None, "lizard_rock", "beast", "physical",
                               ["Bite", "Tail Whip", "Cinder Hide"], NORTH),
    "Mossrock Elemental":     ("elemental_bruiser", 44, 45, None, "elemental_earth_2", "bruiser", "nature",
                               ["Moss Fist", "Grinding Slam", "Choking Spores"], NORTH),
    "Searing Lava Spider":    ("beast_fast", 45, 46, None, "spider_2", "beast", "fire",
                               ["Bite", "Molten Web", "Searing Venom"], NORTH),
    "Fumarole Steamwalker":   ("elemental_caster", 45, 46, None, "st_steam_elemental", "caster", "fire",
                               ["Scalding Jet", "Steam Burst", "Parboiled"], NORTH),
    "Glacier Yeti":           ("beast_large", 46, 47, None, "yeti_1", "bruiser", "frost",
                               ["Maul", "Ice Slam", "Frozen Through"], NORTH),
    "Meltwater Elemental":    ("elemental_caster", 46, 47, None, "elemental_water", "caster", "frost",
                               ["Glacial Bolt", "Meltwater Surge", "Numbing Cold"], NORTH),
    "Glacier Ram":            ("beast_fast", 46, 47, None, "ram", "beast", "physical",
                               ["Headbutt", "Charge", "Bruised Ribs"], NORTH),
    "Dark Iron Slaver":       ("humanoid_rogue", 46, 47, None, "dark_iron_cutthroat", "beast", "physical",
                               ["Barbed Whip", "Lash", "Bleeding Welts"], NORTH),
    "Dark Iron Taskmaster":   ("humanoid_caster", 46, 48, None, "dark_iron_slagcaller", "caster", "fire",
                               ["Slag Bolt", "Ember Burst", "Scorch"], NORTH),
    "Pit Slag Golem":         ("elemental_bruiser", 47, 48, None, "sc_slagged_golem", "bruiser", "fire",
                               ["Slag Fist", "Molten Spill", "Clinging Slag"], NORTH),
    "Firewatch Sentry":       ("humanoid_warrior", 47, 48, None, "dark_iron_digger", "warrior", "physical",
                               ["Hammer", "Shield Bash", "Iron Skin"], NORTH),
    "Firewatch Rifleman":     ("humanoid_ranged", 47, 48, None, "dark_iron_cutthroat", "warrior", "fire",
                               ["Blunderbuss", "Powder Shot", "Ironclad"], NORTH),
    # ---- the Rim's rares
    "Scald":                  ("elemental_caster", 46, 46, 1.8, "st_steam_elemental", "rare", "fire",
                               ["Scald's Jet", "Boiling Over", "Scalded Stiff", "Pressure Rising"], NORTH),
    "Old Hrimhorn":           ("beast_large", 47, 47, 1.8, "yeti_2", "rare", "frost",
                               ["Hrimhorn's Fists", "Glacier Calving", "Buried in Ice", "Last of the Winter"], NORTH),
    "Highlord Mastrogonde":   ("humanoid_warrior", 48, 48, 1.8, "dark_iron_warlord", "rare", "fire",
                               ["Highlord's Hammer", "Slag Wave", "Hammered Flat", "Dark Iron Pride"], NORTH),
    # ================================================================ the Cauldron (48-52)
    "Cauldron Lava Spider":   ("beast_fast", 48, 49, None, "spider_4", "beast", "fire",
                               ["Bite", "Molten Web", "Searing Venom"], SOUTH),
    "Magma Hound":            ("beast_fast", 48, 49, None, "dw_flicker_hound", "beast", "fire",
                               ["Burning Bite", "Pounce", "Smoulder"], SOUTH),
    "Basalt Shambler":        ("elemental_bruiser", 48, 50, None, "st_basalt_elemental", "bruiser", "fire",
                               ["Basalt Fist", "Magma Crack", "Cooling Crust"], SOUTH),
    "Seam Elemental":         ("elemental_caster", 49, 50, None, "elemental_fire_1", "caster", "fire",
                               ["Fire Bolt", "Flame Wave", "Burning"], SOUTH),
    "Molten Elemental":       ("elemental_bruiser", 50, 51, None, "elemental_fire_2", "bruiser", "fire",
                               ["Molten Fist", "Eruption", "Seared"], SOUTH),
    "Seam Ash Elemental":     ("elemental_caster", 49, 51, None, "st_ash_elemental", "caster", "fire",
                               ["Ash Bolt", "Choking Cloud", "Ash in the Lungs"], SOUTH),
    "Loyalist Smelter":       ("humanoid_warrior", 49, 50, None, "dark_iron_digger", "warrior", "physical",
                               ["Smelter's Tongs", "Shoulder Charge", "Iron Skin"], SOUTH),
    "Loyalist Slagcaller":    ("humanoid_caster", 49, 50, None, "dark_iron_slagcaller", "caster", "fire",
                               ["Slag Bolt", "Ember Burst", "Scorch"], SOUTH),
    "Slag Crawler":           ("beast_large", 49, 50, None, "dw_slag_crawler", "beast", "fire",
                               ["Pincer", "Slag Spit", "Burning Slag"], SOUTH),
    "Firelord's Zealot":      ("humanoid_rogue", 50, 51, None, "dark_iron_cutthroat", "beast", "fire",
                               ["Burning Blade", "Zealot's Lunge", "Branded"], SOUTH),
    "Flamekeeper Priest":     ("humanoid_caster", 50, 51, None, "dark_iron_slagcaller", "caster", "fire",
                               ["Flame Shock", "Fire Nova", "Immolate"], SOUTH),
    "Firesworn Guard":        ("humanoid_warrior", 50, 51, None, "dark_iron_warlord", "warrior", "fire",
                               ["Firesworn Axe", "Cleave", "Firesworn Plate"], SOUTH),
    "Cinder Elemental":       ("elemental_caster", 50, 52, None, "elemental_fire_3", "caster", "fire",
                               ["Cinder Bolt", "Cinder Storm", "Cinders"], SOUTH),
    "Rising Inferno":         ("elemental_bruiser", 51, 52, None, "elemental_fire_4", "bruiser", "fire",
                               ["Inferno Fist", "Firestorm", "Burned Out"], SOUTH),
    "Blackrock Gate Sentry":  ("humanoid_warrior", 51, 52, None, "br_grunt", "warrior", "physical",
                               ["Axe Chop", "Shield Bash", "Blackrock Guard"], SOUTH),
    "Blackrock Warcaller":    ("humanoid_warrior", 51, 52, None, "br_warcaller", "warrior", "physical",
                               ["War Axe", "Rallying Shout", "Battle Fury"], SOUTH),
    # ---- the Cauldron's rares
    "Smoldar":                ("elemental_bruiser", 50, 50, 1.8, "elemental_fire_4", "rare", "fire",
                               ["Smoldar's Fist", "Smouldering Wave", "Pinned in the Coals", "Flare Up"], SOUTH),
    "Slagmaw":                ("beast_large", 51, 51, 1.8, "dw_slag_crawler", "rare", "fire",
                               ["Slagmaw's Pincers", "Slag Torrent", "Crushed in Slag", "Molten Rage"], SOUTH),
    "Brother Ashveil":        ("humanoid_caster", 52, 52, 1.8, "dark_iron_slagcaller", "rare", "fire",
                               ["Ashveil's Flame", "Sermon of Fire", "Burned at the Stake", "The Firelord Hears"], SOUTH),
    # ================================================================ the Slave Tunnels (46-48)
    "Tunnel Slaver":          ("humanoid_rogue", 46, 47, None, "dark_iron_cutthroat", "beast", "physical",
                               ["Barbed Whip", "Lash", "Bleeding Welts"], GR),
    "Tunnel Overseer":        ("humanoid_warrior", 47, 48, None, "dark_iron_digger", "warrior", "physical",
                               ["Overseer's Club", "Make an Example", "Iron Skin"], GR),
    "Tunnel Slag Golem":      ("elemental_bruiser", 47, 48, None, "sc_slagged_golem", "bruiser", "fire",
                               ["Slag Fist", "Molten Spill", "Clinging Slag"], GR),
    "Tunnel Rat":             ("beast_fast", 46, 47, None, "rat_plague_1", "beast", "nature",
                               ["Bite", "Gnaw", "Filth Fever"], GR),
    "The Chainmistress":      ("humanoid_rogue", 47, 47, 2.2, "dark_iron_cutthroat", "boss", "physical", [], GR),
    "Slag-Fed Golem":         ("elemental_bruiser", 47, 47, 2.2, "ab_slag_colossus", "boss", "fire", [], GR),
    "Overseer Maltorius":     ("humanoid_warrior", 48, 48, 2.4, "dark_iron_warlord", "boss", "fire", [], GR),
    # ================================================================ the Seam Below (50-52)
    "Seam Cultist":           ("humanoid_caster", 50, 51, None, "dark_iron_slagcaller", "caster", "fire",
                               ["Flame Bolt", "Fire Nova", "Brand of the Firelord"], HO),
    "Lava Tube Spider":       ("beast_fast", 50, 51, None, "spider_5", "beast", "fire",
                               ["Bite", "Molten Web", "Searing Venom"], HO),
    "Tube Molten Fiend":      ("elemental_bruiser", 51, 52, None, "elemental_fire_2", "bruiser", "fire",
                               ["Molten Fist", "Eruption", "Seared"], HO),
    "Emberwyrm":              ("beast_large", 51, 51, 2.2, "elemental_fire_4", "boss", "fire", [], HO),
    "Lathoric the Black":     ("humanoid_caster", 51, 51, 2.2, "dark_iron_slagcaller", "boss", "fire", [], HO),
    "Obsidion":               ("elemental_bruiser", 52, 52, 2.4, "sc_slagged_golem", "boss", "fire", [], HO),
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
    k["The Chainmistress"] = boss(47, "physical", "Barbed Chain", "Whip Crack", "Drag to the Wall", "Chain Sweep",
                                  [dmg("Back in Your Shackles", int(B(47) * 1.8), cooldown=4),
                                   hit_with("Shackled", int(B(47) * 0.6), {"haste": -20}, 4)])
    k["Slag-Fed Golem"] = boss(47, "fire", "Slag Fist", "Molten Spill", "Crushing Weight", "Slag Splash",
                               [dmg("Overfed", int(B(47) * 1.8), cooldown=4, school="fire"),
                                dot("Clinging Slag", int(B(47) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["Overseer Maltorius"] = boss(48, "fire", "Overseer's Hammer", "Slag Toss", "Make an Example", "Firestorm",
                                   [dmg("Nobody Leaves", int(B(48) * 1.0), cooldown=5, school="fire", is_aoe=True),
                                    stun_hit("Chained to the Wall", int(B(48) * 1.1), 6)],
                                   extra=[heal("Whip the Slaves Harder", int(B(48) * 1.2), 6, school="fire")])
    k["Emberwyrm"] = boss(51, "fire", "Bite", "Ember Breath", "Tail Lash", "Gout of Flame",
                          [dmg("Out of the Lava", int(B(51) * 1.8), cooldown=4, school="fire"),
                           dot("Ember-Burned", int(B(51) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["Lathoric the Black"] = boss(51, "fire", "Shadowflame Bolt", "Brand of the Firelord", "Call the Fire",
                                   "Ring of Flame",
                                   [dmg("The Seam Burns", int(B(51) * 1.0), cooldown=5, school="fire", is_aoe=True),
                                    dot("Black Fire", int(B(51) * 0.5), 5, 4, school="fire", dispel_type="magic")],
                                   extra=[heal("The Firelord Provides", int(B(51) * 1.2), 6, school="fire")])
    k["Obsidion"] = boss(52, "fire", "Obsidian Fist", "Magma Gout", "Glass Shatter", "Lake of Fire",
                         [dmg("What They Fed It", int(B(52) * 1.0), cooldown=5, school="fire", is_aoe=True),
                          dot("Molten Glass", int(B(52) * 0.5), 5, 4, school="fire", dispel_type="magic"),
                          stun_hit("Trapped in Glass", int(B(52) * 1.1), 6)])
    return k


NORTH_OPEN = {"Gorge Buzzard": 3, "Basalt Lizard": 3, "Searing Lava Spider": 2}
SOUTH_OPEN = {"Cauldron Lava Spider": 3, "Magma Hound": 3, "Basalt Shambler": 2}

#: map subzone -> its table. The band each subzone keeps to is in BANDS, and checked.
TABLES = {
    NORTH: {
        "open_zone": NORTH_OPEN,
        "subzones": {
            "The Black Sands": NORTH_OPEN,
            "The Gorge Pass": {"Gorge Buzzard": 4, "Basalt Lizard": 4},
            "The Moss Fields": {"Mossrock Elemental": 4, "Basalt Lizard": 3, "Gorge Buzzard": 2},
            "The Thorium Road": {"Gorge Buzzard": 4, "Searing Lava Spider": 3},
            "The Steam Fields": {"Fumarole Steamwalker": 5, "Searing Lava Spider": 4, "Scald": 0},
            "The Glacier Tongue": {"Glacier Yeti": 4, "Meltwater Elemental": 4, "Glacier Ram": 3,
                                   "Old Hrimhorn": 0},
            "Firewatch Ridge": {"Firewatch Sentry": 5, "Firewatch Rifleman": 4, "Highlord Mastrogonde": 0},
            "The Slag Pits": {"Dark Iron Slaver": 5, "Dark Iron Taskmaster": 4, "Pit Slag Golem": 2},
        },
    },
    SOUTH: {
        "open_zone": SOUTH_OPEN,
        "subzones": {
            "The Molten Floor": SOUTH_OPEN,
            "The Thorium Descent": {"Cauldron Lava Spider": 4, "Magma Hound": 4},
            "The Black Crust": {"Basalt Shambler": 4, "Magma Hound": 3, "Cauldron Lava Spider": 3},
            "The Seam": {"Seam Elemental": 4, "Molten Elemental": 4, "Seam Ash Elemental": 3},
            "The Slag Works": {"Loyalist Smelter": 5, "Loyalist Slagcaller": 4, "Slag Crawler": 3, "Smoldar": 0},
            "The Firelord's Camp": {"Firelord's Zealot": 5, "Flamekeeper Priest": 4, "Firesworn Guard": 3,
                                    "Slagmaw": 0},
            "The Cinder Rise": {"Cinder Elemental": 4, "Rising Inferno": 4, "Molten Elemental": 2},
            "The Blackrock Gate": {"Blackrock Gate Sentry": 5, "Blackrock Warcaller": 3, "Rising Inferno": 2,
                                   "Brother Ashveil": 0},
        },
    },
}
#: the band each subzone keeps to (Kyle: "ensure that subzones restrict levels")
BANDS = {
    NORTH: {"The Black Sands": (44, 46), "The Gorge Pass": (44, 45), "The Moss Fields": (44, 45),
            "The Thorium Road": (44, 46), "The Steam Fields": (45, 46), "The Glacier Tongue": (46, 47),
            "Firewatch Ridge": (47, 48), "The Slag Pits": (46, 48)},
    SOUTH: {"The Molten Floor": (48, 50), "The Thorium Descent": (48, 49), "The Black Crust": (48, 50),
            "The Seam": (49, 51), "The Slag Works": (49, 51), "The Firelord's Camp": (50, 51),
            "The Cinder Rise": (50, 52), "The Blackrock Gate": (51, 52)},
}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Scald": [
        ("Scald's Boiling Core", "neck", "of the Sorcerer", None, "int_caster"),
        ("Steam-Vent Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Fumarole Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Sulphur-Stained Wraps", "wrist", "of the Prophet", ("a", "cloth"), "spi_healer")],
    "Old Hrimhorn": [
        ("Hrimhorn's Glacier Club", "main_hand", "of the Bear", ("w", "mace_2h"), "str_physical"),
        ("Meltwater Mantle", "shoulder", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Yeti-Fur Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Calving Ice Band", "ring", "of the Tiger", None, "agi_physical")],
    "Highlord Mastrogonde": [
        ("Mastrogonde's Ridge Hammer", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Firewatch Commander's Helm", "head", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Highlord's Signal Rifle", "ranged", "of the Hunt", ("w", "gun"), "agi_physical"),
        ("Ridge-Lord's Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster")],
    "Smoldar": [
        ("Smoldar's Smouldering Heart", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Coal-Bed Treads", "feet", "of the Bear", ("a", "plate"), "str_physical"),
        ("Flare-Up Jerkin", "chest", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Ember-Lit Cuffs", "wrist", "of the Physician", ("a", "mail"), "spi_healer")],
    "Slagmaw": [
        ("Slagmaw's Pincer Blade", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Slag-Plated Girdle", "waist", "of the Gladiator", ("a", "plate"), "str_physical"),
        ("Crawler-Shell Coif", "head", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Molten Rage Choker", "neck", "of the Owl", None, "spi_healer")],
    "Brother Ashveil": [
        ("Ashveil's Sermon Staff", "main_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Firelord's Vestments", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Zealot-Hunter's Leggings", "legs", "of the Hunt", ("a", "leather"), "agi_physical"),
        ("Stake-Burned Spaulders", "shoulder", "of the Gorilla", ("a", "plate"), "str_int_hybrid")],
}
#: cave boss -> four
BOSS_POOLS = {
    "The Chainmistress": [
        ("Chainmistress's Barbed Whip", "main_hand", "of the Monkey", ("w", "dagger"), "agi_physical"),
        ("Shackle-Key Pendant", "neck", "of the Sorcerer", None, "int_caster"),
        ("Chained Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Second-Link Leggings", "legs", "of the Physician", ("a", "cloth"), "spi_healer")],
    "Slag-Fed Golem": [
        ("Slag-Core Shield", "off_hand", "of the Gladiator", ("w", "shield"), "str_physical"),
        ("Golem-Feeder's Apron", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Overfed Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Molten-Spill Boots", "feet", "of the Wolf", ("a", "leather"), "agi_int_hybrid")],
    "Overseer Maltorius": [
        ("Maltorius's Overseer Hammer", "main_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Overseer's Ledger-Robe", "chest", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Slave-Driver's Grips", "hands", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Last Link Signet", "ring", "of the Gorilla", None, "str_int_hybrid")],
    "Emberwyrm": [
        ("Emberwyrm Scale Bracers", "wrist", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Wyrm-Tube Cowl", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Ember-Burned Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Gout-of-Flame Loop", "ring", "of the Wolf", None, "agi_int_hybrid")],
    "Lathoric the Black": [
        ("Lathoric's Black Flame", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("High Priest's Mantle", "shoulder", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Altar-Guard Breastplate", "chest", "of the Bear", ("a", "plate"), "str_physical"),
        ("Brand-Marked Girdle", "waist", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Obsidion": [
        ("Obsidion's Glass Cleaver", "main_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Lake of Fire Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Molten Glass Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Heart of the Ring", "neck", "of the Owl", None, "spi_healer")],
}

#: gathering for the two maps (tools/qa_gathering_legality.py holds the tiers to the band)
NODES = {
    "gorge_rim": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_firebloom": 3, "herb_sungrass": 3, "herb_khadgar": 2, "herb_goldthorn": 2, "herb_purple_lotus": 2,
        "ore_mithril": 4, "ore_truesilver": 2, "ore_gold": 1, "ore_coal": 2,
        "wood_bloodwood_tree": 2}},
    "the_cauldron": {"slots": 26, "active_percent": 0.42, "table": {
        "herb_firebloom": 4, "herb_sungrass": 3, "herb_purple_lotus": 2, "herb_khadgar": 1,
        "ore_mithril": 3, "ore_truesilver": 3, "ore_thorium": 2, "ore_coal": 2,
        "wood_bloodwood_tree": 2}},
}
FISH = {"slots": 6, "active_percent": 0.6, "table": {"fish_redgill": 3, "fish_stonescale_eel": 3,
                                                      "fish_nightfin_snapper": 2}}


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
        if p.endswith(("searing_gorge_rare_loot.json", "searing_gorge_caves_boss_loot.json")):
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
    from tools import handbuilt_gorge_rim as BN, handbuilt_the_cauldron as BS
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
    rare_loot, rows1 = _make_pool(RARE_POOLS, lambda n: ROSTER[n][2] + 3, "sg_")
    boss_loot, rows2 = _make_pool(BOSS_POOLS, lambda n: ROSTER[n][2] + 2, "sgc_")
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

    out = {"_notes": ("The Searing Gorge's open-world rares (44-52). ONE item per kill from the rare's four; "
                      "item_level = the rare's level + 3. Hand-authored in tools/build_searing_gorge_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": ("Boss loot for the Searing Gorge's two caves (46-52). ONE item per kill from the boss's four; "
                      "item_level = boss level + 2. Hand-authored in tools/build_searing_gorge_content.py.")}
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
