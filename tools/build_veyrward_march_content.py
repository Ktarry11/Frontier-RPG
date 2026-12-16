#!/usr/bin/env python3
"""The Veyrward March's creatures, rares, the three caves' bosses, encounter tables, loot, gathering and fishing (36-41).
Idempotent.

    PYTHONPATH=. python3 tools/build_veyrward_march_content.py [--dry]

Project doc claude/caelora_24_48_brief.md. Kyle, 15 Dec 2026: "Siege line", "Veyr warbands", "Breached in places", and
"Light on veyr", then "not much kharad or veyr". So the Veyr are where the warbands actually are, the Fallen Bastion, the
Talon Camps and the Roost Spires, and nowhere else in numbers. Behind the wall and in the trenches, the trouble is what
a long siege draws in: Gnawers coming up from below to rob the stores and undermine the trenches (the route's thread),
carrion birds, trench rats, and war-birds that slipped their riders.

    THE VEYRWARD MARCH (36-41)
      The Supply Yards       carrion kites, Gnawer cart-robbers, rats, a runaway war-bird      rare: The Cartgnawer
      The North Bastion      Gnawer climbers, Veyr wall-scalers, stoop-hawks                   rare: Grapnel
      The Wall Gate          Wardenrise's doors: safe
      The Trenches           trench rats, vultures, Veyr raiders, Gnawer sappers               rare: Old Mudfather
      The Fallen Bastion     the Veyr's bastion-holders and wind-archers, raptor war-birds     rare: Ironbeak
      The Talon Camps        the warbands' champions, thunder-priests, war-birds, fledglings   rare: Chieftain Grakka Halfwing
      The Roost Spires       talon-riders, dive-bombers, storm-hawks, spire gales              rare: The Stormfeather Matron
      The Sallyports (cave, 37)                                                                boss: Gnashmother
      The Bastion Undercroft (cave, 38-39), the March's story cave                             boss: Warleader Kaskra Bloodcrest
      The Hollow Nest (cave, 40-41)                                                            boss: Mother Skreeva

SPRITES: no new sheet (Kyle: "Light on veyr"): the sky sheet's Veyr, the Caelora Gnawers, the Plaguelands' carrion and
rats, all as they are.

THE NUMBERS are the route's: rares at x1.8, Gnashmother x2.3, Kaskra and Skreeva x2.5; ONE item per kill from four,
item level the creature's level + 3 (+ 2 for the Sallyports, + 3 for the Undercroft and the Nest).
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

RARE_LOOT = ROOT / "data/loot/veyrward_march_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/veyrward_march_cave_boss_loot.json"
VM = "The Veyrward March"
SALLY, CROFT, NEST = "The Sallyports", "The Bastion Undercroft", "The Hollow Nest"

#: name -> (template, lo, hi, rare/boss multiplier or None, art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Supply Yards (36): behind the wall, raided from below and from the air
    "Yard Kite":                ("beast_fast", 36, 37, None, "pl_carrion_vulture", "pl_carrion_vulture", "beast",
                                 "physical", ["Hooked Beak", "Snatch and Climb", "Pecked Raw"]),
    "Gnawer Cart-Robber":       ("vermin_sneaky", 36, 37, None, "cs_gnawer_scout", "cs_gnawer_scout", "beast",
                                 "physical", ["Chisel Teeth", "Into the Sacks", "Gnawed"]),
    "Yard Rat":                 ("vermin_swarm", 36, 37, None, "rat_plague_1", "rat_plague_1", "beast",
                                 "nature", ["Filthy Bite", "Swarm the Stores", "Festering"]),
    "Runaway War-Bird":         ("beast_large", 36, 37, None, "vy_war_bird", "vy_war_bird", "bruiser",
                                 "physical", ["Raking Spurs", "Wing Buffet", "Knocked Flat"]),
    # ---- the North Bastion (37): still held, and climbed every night
    "Gnawer Wall-Climber":      ("vermin_sneaky", 37, 38, None, "cs_gnawer_climber", "cs_gnawer_climber", "beast",
                                 "physical", ["Chisel Teeth", "Up the Stones", "Gnawed"]),
    "Veyr Wall-Scaler":         ("humanoid_rogue", 37, 38, None, "vy_scout", "vy_scout", "warrior",
                                 "physical", ["Grapnel Hook", "Over the Parapet", "Hamstrung"]),
    "Bastion Stoop-Hawk":       ("beast_fast", 37, 38, None, "vy_storm_hawk", "vy_storm_hawk", "beast",
                                 "nature", ["Stooping Talons", "Down Out of the Smoke", "Torn"]),
    # ---- the Trenches (37-38): no-man's land
    "Trench Rat":               ("vermin_swarm", 37, 38, None, "rat_plague_2", "rat_plague_2", "beast",
                                 "nature", ["Filthy Bite", "Out of the Mud", "Festering"]),
    "Bone-Picker Vulture":      ("beast_fast", 37, 38, None, "pl_carrion_vulture", "pl_carrion_vulture", "beast",
                                 "physical", ["Hooked Beak", "Circle and Drop", "Pecked Raw"]),
    "Veyr Trench-Raider":       ("humanoid_warrior", 37, 38, None, "vy_warrior", "vy_warrior", "warrior",
                                 "physical", ["Talon Blade", "Over the Boards", "Bleeding"]),
    "Gnawer Sapper":            ("vermin_sneaky", 37, 38, None, "cs_gnawer_burrower", "cs_gnawer_burrower", "bruiser",
                                 "physical", ["Undermine", "Collapse the Trench", "Buried"]),
    # ---- the Fallen Bastion (38-39): the Veyr's now
    "Veyr Bastion-Holder":      ("humanoid_warrior", 38, 39, None, "vy_veteran", "vy_veteran", "warrior",
                                 "physical", ["Hooked Glaive", "Hold the Stones", "Pinned"]),
    "Veyr Wind-Archer":         ("humanoid_ranged", 38, 39, None, "vy_wind_archer", "vy_wind_archer", "caster",
                                 "nature", ["Wind-Bent Arrow", "Volley from the Tower", "Off Balance"]),
    "Raptor War-Bird":          ("beast_large", 38, 39, None, "vy_raptor_bird", "vy_raptor_bird", "bruiser",
                                 "physical", ["Sickle Claw", "Pounce", "Torn"]),
    # ---- the Talon Camps (39-40): the warbands' siege camps
    "Warband Champion":         ("humanoid_warrior", 39, 40, None, "vy_champion", "vy_champion", "warrior",
                                 "physical", ["Great Talon Axe", "Challenge", "Cloven"]),
    "Warband Thunder-Priest":   ("humanoid_caster", 39, 40, None, "vy_thunder_priest", "vy_thunder_priest", "caster",
                                 "nature", ["Called Lightning", "Storm Blessing", "Static Shock"]),
    "Camp War-Bird":            ("beast_large", 39, 40, None, "vy_war_bird", "vy_war_bird", "bruiser",
                                 "physical", ["Raking Spurs", "Wing Buffet", "Knocked Flat"]),
    "Warband Fledgling":        ("humanoid_rogue", 39, 40, None, "vy_fledgling", "vy_fledgling", "beast",
                                 "physical", ["Darting Talons", "Flutter and Strike", "Bleeding"]),
    # ---- the Roost Spires (40-41): where the riders fly out from
    "Spire Talon-Rider":        ("humanoid_warrior", 40, 41, None, "vy_talon_rider", "vy_talon_rider", "warrior",
                                 "physical", ["Lance from the Saddle", "Wheel and Charge", "Ridden Down"]),
    "Roost Dive-Bomber":        ("humanoid_ranged", 40, 41, None, "vy_dive_bomber", "vy_dive_bomber", "caster",
                                 "fire", ["Fire Pot", "Dive and Drop", "Burning"]),
    "Spire Storm-Hawk":         ("beast_fast", 40, 41, None, "vy_storm_hawk", "vy_storm_hawk", "beast",
                                 "nature", ["Stooping Talons", "Thunder Wings", "Static Shock"]),
    "Spire Gale":               ("elemental_caster", 40, 41, None, "sk_gale_elemental", "sk_gale_elemental", "caster",
                                 "nature", ["Shearing Wind", "Gust Off the Spire", "Off Balance"]),
    # ---- the rares
    "The Cartgnawer":           ("vermin_sneaky", 37, 37, 1.8, "cs_tether_gnawer", "cs_tether_gnawer", "rare",
                                 "physical", ["Chisel Teeth", "Through the Axle", "Gnawed", "The Whole Cart Goes"]),
    "Grapnel":                  ("humanoid_rogue", 38, 38, 1.8, "vy_hunter", "vy_hunter", "rare", "physical",
                                 ["Grapnel Hook", "Pull Them Off the Wall", "Hamstrung", "Nobody Climbs Like Me"]),
    "Old Mudfather":            ("vermin_swarm", 38, 38, 1.8, "rat_plague_2", "rat_plague_2", "rare", "nature",
                                 ["Rotten Bite", "Call the Brood", "Festering", "The Trench Is Mine"]),
    "Ironbeak":                 ("beast_large", 39, 39, 1.8, "vy_raptor_bird", "vy_raptor_bird", "rare", "physical",
                                 ["Iron-Shod Beak", "Pounce", "Torn", "Through the Breach"]),
    "Chieftain Grakka Halfwing": ("humanoid_warrior", 40, 40, 1.8, "vy_clan_chief", "vy_clan_chief", "rare",
                                  "physical", ["One-Winged Fury", "Rally the Warband", "Cloven", "The Wall Will Fall"]),
    "The Stormfeather Matron":  ("beast_fast", 41, 41, 1.8, "vy_stormfeather_rare", "vy_stormfeather_rare", "rare",
                                 "nature", ["Lightning Talons", "Thunderclap", "Static Shock", "The Storm Follows Her"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_veyrward_march_caves
SALLY_ROSTER = {
    "Sallyport Tunneler":       ("vermin_sneaky", 37, 37, None, "cs_gnawer_root_borer", "cs_gnawer_root_borer", "bruiser",
                                 "physical", ["Chisel Teeth", "Through the Wall", "Gnawed"]),
    "Sallyport Spitter":        ("vermin_sneaky", 37, 37, None, "cs_gnawer_spitter", "cs_gnawer_spitter", "caster",
                                 "nature", ["Acid Spit", "Spray the Tunnel", "Corroded"]),
    "Sallyport Drone":          ("vermin_swarm", 37, 37, None, "cs_gnawer_drone", "cs_gnawer_drone", "beast",
                                 "physical", ["Chisel Teeth", "Swarm Out", "Gnawed"]),
    "Gnashmother":              ("vermin_sneaky", 37, 37, 2.3, "ps_boss_breach_gnawer", "ps_boss_breach_gnawer", "boss",
                                 "physical", ["Grinding Jaws", "Brood, Wake", "Pinned in the Burrow",
                                              "The Warren Comes Up"]),
}
CROFT_ROSTER = {
    "Undercroft Raider":        ("humanoid_warrior", 38, 39, None, "vy_warrior", "vy_warrior", "warrior",
                                 "physical", ["Talon Blade", "Down from the Break", "Bleeding"]),
    "Warband Hexer":            ("humanoid_caster", 38, 39, None, "vy_storm_shaman", "vy_storm_shaman", "caster",
                                 "nature", ["Hex of the Gale", "Storm Totem", "Off Balance"]),
    "Nest Raptor":              ("beast_large", 38, 39, None, "vy_raptor_bird", "vy_raptor_bird", "bruiser",
                                 "physical", ["Sickle Claw", "Pounce", "Torn"]),
    "Warleader Kaskra Bloodcrest": ("humanoid_warrior", 39, 39, 2.5, "vy_champion", "vy_champion", "boss",
                                    "physical", ["Bloodcrest Glaive", "Hold the Crossing", "Pinned",
                                                 "For the Warband"]),
}
NEST_ROSTER = {
    "Brood War-Bird":           ("beast_large", 40, 41, None, "vy_war_bird", "vy_war_bird", "bruiser",
                                 "physical", ["Raking Spurs", "Guard the Cell", "Knocked Flat"]),
    "Nest Fledgling":           ("humanoid_rogue", 40, 41, None, "vy_fledgling", "vy_fledgling", "beast",
                                 "physical", ["Darting Talons", "Flutter and Strike", "Bleeding"]),
    "Brood Keeper":             ("humanoid_caster", 40, 41, None, "vy_elder", "vy_elder", "caster",
                                 "nature", ["Keeper's Gust", "Soothe the Brood", "Off Balance"]),
    "Mother Skreeva":           ("beast_large", 41, 41, 2.5, "vy_stormfeather_rare", "vy_stormfeather_rare", "boss",
                                 "nature", ["Storm Talons", "The Brood Rises", "Pinned to the Nest",
                                            "Every Wing at Once"]),
}
CAVE_ROSTERS = {SALLY: SALLY_ROSTER, CROFT: CROFT_ROSTER, NEST: NEST_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **SALLY_ROSTER, **CROFT_ROSTER, **NEST_ROSTER}
ZONE_LEVELS = {VM: [36, 41], SALLY: [37, 37], CROFT: [38, 39], NEST: [40, 41]}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE VEYRWARD MARCH (generated by tools/build_veyrward_march_content.py; do not edit by hand)\n"
RULES_END = "    # END THE VEYRWARD MARCH\n"


def write_sprite_rules():
    import re
    from tools import build_thunderwell_content as VHC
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
    if name == "Gnashmother":
        # she pins you in the burrow, her brood keeps coming, and at the end the whole warren comes up through the floor
        k.append(stun_hit("Pinned in the Burrow", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dot("Grinding Jaws", int(b * 0.4), 4, 4, school="physical", dispel_type="bleed"))
        k.append(dict(dmg("The Warren Comes Up", int(b * 1.5), cooldown=99, school="physical", is_aoe=True),
                      hp_below=0.25))
    if name == "Warleader Kaskra Bloodcrest":
        # he pins whoever reaches him, holds the crossing with his glaive's sweep, and at the end calls the warband's cry
        k.append(stun_hit("Pinned", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dmg("Hold the Crossing", int(b * 1.0), cooldown=5, school="physical", is_aoe=True))
        k.append(heal("War-Cry", int(b * 0.7), cooldown=8, school="physical"))
        k.append(dict(dmg("For the Warband", int(b * 1.6), cooldown=99, school="physical", is_aoe=True),
                      hp_below=0.25))
    if name == "Mother Skreeva":
        # she pins you to the nest, the storm in her feathers burns, and at the end every wing in the brood takes off
        k.append(stun_hit("Pinned to the Nest", int(b * 0.5), cooldown=7, school="nature"))
        k.append(dot("Storm Talons", int(b * 0.4), 4, 4, school="nature", dispel_type="magic"))
        k.append(heal("The Brood Rises", int(b * 0.7), cooldown=8, school="nature"))
        k.append(dict(dmg("Every Wing at Once", int(b * 1.6), cooldown=99, school="nature", is_aoe=True),
                      hp_below=0.25))
    return k


TABLES = {
    VM: {
        "open_zone": {"Yard Kite": 3, "Gnawer Cart-Robber": 2, "Bone-Picker Vulture": 2},
        "subzones": {
            "The Supply Yards": {"Yard Kite": 5, "Gnawer Cart-Robber": 4, "Yard Rat": 4, "Runaway War-Bird": 3,
                                 "The Cartgnawer": 0},
            "The North Bastion": {"Gnawer Wall-Climber": 5, "Veyr Wall-Scaler": 3, "Bastion Stoop-Hawk": 4,
                                  "Grapnel": 0},
            "The Wall Gate": {},
            "The Trenches": {"Trench Rat": 5, "Bone-Picker Vulture": 4, "Veyr Trench-Raider": 3, "Gnawer Sapper": 4,
                             "Old Mudfather": 0},
            "The Fallen Bastion": {"Veyr Bastion-Holder": 5, "Veyr Wind-Archer": 4, "Raptor War-Bird": 4,
                                   "Ironbeak": 0},
            "The Talon Camps": {"Warband Champion": 4, "Warband Thunder-Priest": 4, "Camp War-Bird": 4,
                                "Warband Fledgling": 4, "Chieftain Grakka Halfwing": 0},
            "The Roost Spires": {"Spire Talon-Rider": 4, "Roost Dive-Bomber": 4, "Spire Storm-Hawk": 4,
                                 "Spire Gale": 4, "The Stormfeather Matron": 0},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "The Cartgnawer": [
        ("Axle-Gnawed Cudgel", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Quartermaster's Lost Ledger", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Supply-Sack Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Gnawed Canvas Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster")],
    "Grapnel": [
        ("Grapnel's Hook", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Climber's Coif", "head", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Parapet Gauntlets", "hands", "of the Defender", ("a", "plate"), "str_physical"),
        ("Wall-Rope Cord", "waist", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "Old Mudfather": [
        ("Mudfather's Hide Vest", "chest", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Trench-Gnawed Staff", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Duckboard Greaves", "legs", "of the Champion", ("a", "plate"), "str_physical"),
        ("Rat-King's Ring", "ring", "of the Prophet", None, "spi_healer")],
    "Ironbeak": [
        ("Ironbeak's Spur", "main_hand", "of the Tiger", ("w", "fist_weapon"), "agi_physical"),
        ("Breach-Feather Cloak", "back", "of the Sorcerer", None, "int_caster"),
        ("Raptor-Hide Bracers", "wrist", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Iron-Shod Sabatons", "feet", "of the Defender", ("a", "plate"), "str_physical")],
    "Chieftain Grakka Halfwing": [
        ("Halfwing's War Axe", "two_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Clan-Chief's Feather Crown", "head", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Warband Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Talon Totem", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster")],
    "The Stormfeather Matron": [
        ("Stormfeather Shoulders", "shoulder", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Matron's Lightning Plume", "neck", "of the Invoker", None, "int_caster"),
        ("Spire-Wind Longbow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical"),
        ("Thunderclap Girdle", "waist", "of the Defender", ("a", "plate"), "str_physical")],
}
CAVE_POOLS = {
    "Gnashmother": [
        ("Gnashmother's Incisor", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Warren-Dug Breastplate", "chest", "of the Champion", ("a", "plate"), "str_physical"),
        ("Burrow-Silk Robe", "chest", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Sallyport Signal Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster")],
    "Warleader Kaskra Bloodcrest": [
        ("Bloodcrest Glaive", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Crossing-Holder's Helm", "head", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Undercroft Chapel Vestments", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Warleader's Feathered Gloves", "hands", "of the Owl", ("a", "leather"), "agi_int_hybrid")],
    "Mother Skreeva": [
        ("Skreeva's Brood-Talon", "main_hand", "of the Eagle", ("w", "sword_1h"), "str_int_hybrid"),
        ("Down-Lined Mantle", "shoulder", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Matriarch's Hide Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Hollow Spire Orb", "off_hand", "of the Invoker", ("w", "tome"), "int_caster")],
}

#: gathering at 36-41: mithril, gold and truesilver in the spires' rock; sungrass, purple lotus, khadgar's whisker and
#: wild steelbloom where the ground isn't churned; duskwood behind the wall
NODES = {
    "veyrward_march": {"slots": 24, "active_percent": 0.5, "table": {
        "herb_sungrass": 2, "herb_purple_lotus": 2, "herb_khadgar": 2, "herb_wild_steelbloom": 2, "herb_fadeleaf": 1,
        "ore_mithril": 3, "ore_gold": 2, "ore_truesilver": 2,
        "wood_duskwood_stump": 2}},
}
FISH_LEVELS = {"veyrward_march": (36, 41)}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_veyrward_march as N
    declared = {s[0] for s in N.SUBZONES}
    if set(TABLES[VM]["subzones"]) != declared:
        bad.append(f"{VM}: subzones disagree with the map: {sorted(set(TABLES[VM]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_veyrward_march_caves as CC
    for cave, build, mapped in ((SALLY, CC.build_sally_full, CC.SALLY_BOSSES),
                                (CROFT, CC.build_croft_full, CC.CROFT_BOSSES),
                                (NEST, CC.build_nest_full, CC.NEST_BOSSES)):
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
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "vmi_")
    s_loot, srow = build_loot({"Gnashmother": CAVE_POOLS["Gnashmother"]}, SALLY_ROSTER, 2, "vmb_")
    c_loot, crow = build_loot({"Warleader Kaskra Bloodcrest": CAVE_POOLS["Warleader Kaskra Bloodcrest"]}, CROFT_ROSTER,
                              3, "vmb_")
    n_loot, nrow = build_loot({"Mother Skreeva": CAVE_POOLS["Mother Skreeva"]}, NEST_ROSTER, 3, "vmb_")
    cave_loot = {**s_loot, **c_loot, **n_loot}
    grow, arow = srow, crow + nrow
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
            (RARE_LOOT, rare_loot, "The Veyrward March's open-world rares (36-41). ONE item per kill from the rare's "
                                   "four; item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the March's caves: Gnashmother (the Sallyports, 37, item level + 2), "
                                   "Warleader Kaskra Bloodcrest (the Bastion Undercroft, 39, + 3) and Mother Skreeva "
                                   "(the Hollow Nest, 41, + 3). ONE item per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_veyrward_march_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(SALLY_ROSTER)} in the Sallyports, "
          f"{len(CROFT_ROSTER)} in the Undercroft, {len(NEST_ROSTER)} in the Nest; {len(rows) + len(grow) + len(arow)} "
          f"items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
