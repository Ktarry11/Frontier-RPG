#!/usr/bin/env python3
"""The Rootdark's creatures, rares, the three caves' bosses, encounter tables, loot, gathering and fishing (25-31).
Idempotent.

    PYTHONPATH=. python3 tools/build_rootdark_content.py [--dry]

Project doc claude/caelora_24_48_brief.md. Kyle, 15 Dec 2026: the Hangfolk ("Forgotten Aetherians") and the Gnawers,
"a long war they're losing". So most of what's down here is Gnawer, in every shape the war has bred, and the rest is
what grows in the dark, what lives in the chains, and the Cut-Ropes: Hangfolk who gave up on Lanternhang, cut
themselves loose, and pick over whatever falls through the Drop.

    THE ROOTDARK (25-31)
      The Hoist Foot         underside skitters, moths at the lanterns, the first Gnawers
      The Catch              the Cut-Ropes picking over what falls, and what fell alive          rare: Old Netsnare
      The Rootmat            the mat's own crawlers and moths, Gnawers chewing the weave         rare: Weavebiter
      The Glowcap Shelves    caps that walk, spore drifts, Gnawers grazing the farms            rare: Mossgill the Overgrown
      The Chainwood          chain-crawlers, link bats, tether-chewers, the Cut-Ropes' camp    rare: Severa Cut-Rope
      The Warrens            the Gnawers' own country: drones, spitters, burrowers, broodguard  rare: Broodkeeper Skrell
      The Crystal Heart      what's chewing the crystal, and the crystal itself waking
      Wardens' Hollow        what's left of the wardens, and what killed them                  rare: The Last Watch
      Lanternhang            the town: nothing spawns
      The Spore Gallery (cave, 27)                                                              boss: The Sporebound Warden
      The Chain Socket (cave, 28)                                                               boss: Old Linkjaw
      The Wardens' Deep (cave, 30-31), the Rootdark's story cave                                boss: Hesk the Wardenbane

SPRITES. Everything stands in on art already drawn and names its own for a Rootdark creature sheet; sprite() takes it
the moment it's on disk.

THE NUMBERS are the route's: rares at x1.8, the Sporebound Warden and Old Linkjaw x2.3, Hesk x2.5; ONE item per kill
from four, item level the creature's level + 3 (+ 2 for the Spore Gallery and the Chain Socket, + 3 for the Deep).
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

RARE_LOOT = ROOT / "data/loot/rootdark_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/rootdark_cave_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
RD, TOWN = "The Rootdark", "Lanternhang"
SPORE, SOCKET, DEEP = "The Spore Gallery", "The Chain Socket", "The Wardens' Deep"
ZONE_LEVELS = {RD: [25, 31], TOWN: [26, 26], SPORE: [27, 27], SOCKET: [28, 28], DEEP: [30, 31]}

#: name -> (template, lo, hi, rare/boss multiplier or None, meant art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Hoist Foot (25): the mat under the Fields' hoist
    "Underside Skitter":       ("beast_fast", 25, 25, None, "rd_underside_skitter", "cs_underhang_crawler", "beast",
                                "physical", ["Clinging Legs", "Drop on You", "Pinned"]),
    "Hoist-Lantern Moth":      ("beast_fast", 25, 25, None, "rd_lantern_moth", "cs_lantern_moth", "beast", "arcane",
                                ["Dazzling Wings", "Drawn to the Light", "Dazzled"]),
    "Mat Gnawer":              ("beast_fast", 25, 25, None, "rd_mat_gnawer", "cs_gnawer_scout", "beast", "physical",
                                ["Crystal-Grinding Teeth", "Through the Weave", "Chewed"]),
    # ---- the Catch (25-26): the Cut-Ropes picking over what falls, and what fell alive
    "Cut-Rope Picker":         ("humanoid_warrior", 25, 26, None, "rd_cutrope_picker", "cs_lowmere_looter", "warrior",
                                "physical", ["Hooked Knife", "Snatch and Run", "Bleeding"]),
    "Cut-Rope Lookout":        ("humanoid_caster", 25, 26, None, "rd_cutrope_lookout", "cs_salvage_lookout",
                                "caster", "nature", ["Spore Dart", "Whistle Them In", "Woozy"]),
    "Net-Tangled Harpy":       ("beast_fast", 25, 26, None, "rd_tangled_harpy", "cs_spanfall_harpy", "beast",
                                "physical", ["Thrashing Talons", "Tear Free", "Raked"]),
    "Catch Gnawer":            ("beast_large", 25, 26, None, "rd_catch_gnawer", "cs_gnawer_burrower", "bruiser",
                                "physical", ["Shovel-Head", "Chew the Net", "Gnawed"]),
    # ---- the Rootmat (25-26): the mat's own crawlers and moths, and Gnawers chewing the weave
    "Rootmat Crawler":         ("elemental_bruiser", 25, 26, None, "rd_rootmat_crawler", "cs_root_crawler", "bruiser",
                                "nature", ["Grasping Root", "Pull Into the Weave", "Snared"]),
    "Weave Gnawer":            ("beast_fast", 25, 26, None, "rd_weave_gnawer", "cs_gnawer_climber", "beast",
                                "physical", ["Hooked Legs", "Chew the Strand", "Dangling"]),
    "Mat Moth":                ("beast_fast", 25, 26, None, "rd_mat_moth", "cs_wither_moth", "beast", "nature",
                                ["Powdered Wings", "Flutter Up", "Choking"]),
    "Rootmat Spawn":           ("elemental_bruiser", 25, 26, None, "rd_rootmat_spawn", "cs_root_spawn", "bruiser",
                                "nature", ["Root Lash", "Knot Up", "Tangled"]),
    # ---- the Glowcap Shelves (26-27): caps that walk, spore drifts, and Gnawers grazing the farms
    "Glowcap Walker":          ("elemental_bruiser", 26, 27, None, "rd_glowcap_walker", "cs_sporecap_walker",
                                "bruiser", "nature", ["Cap Slam", "Puff of Spores", "Sneezing"]),
    "Shelf Sporeling":         ("elemental_caster", 26, 27, None, "rd_shelf_sporeling", "spore_cap_2", "caster",
                                "nature", ["Glowing Spores", "Root in Place", "Glowing"]),
    "Spore Drift":             ("elemental_caster", 26, 27, None, "rd_spore_drift", "wt_spore_swarm", "caster",
                                "nature", ["Drifting Cloud", "Settle on You", "Choking"]),
    "Cap-Grazing Gnawer":      ("beast_large", 26, 27, None, "rd_cap_gnawer", "cs_gnawer_drone", "bruiser",
                                "physical", ["Crushing Jaws", "Graze the Shelf", "Mauled"]),
    # ---- the Chainwood (27-28): what lives in the chains, and the Cut-Ropes' camp
    "Rustlink Crawler":        ("beast_large", 27, 28, None, "rd_rustlink_crawler", "cs_chain_crawler", "bruiser",
                                "physical", ["Grinding Segments", "Coil Round", "Crushed"]),
    "Link Bat":                ("beast_fast", 27, 28, None, "rd_link_bat", "cs_shardlight_bat", "beast", "arcane",
                                ["Ringing Shriek", "Flit Between Links", "Deafened"]),
    "Tether-Chewer":           ("beast_fast", 27, 28, None, "rd_tether_chewer", "cs_tether_gnawer", "beast",
                                "physical", ["Chain-Snapping Bite", "Climb the Chain", "Chewed"]),
    "Cut-Rope Chainbreaker":   ("humanoid_warrior", 27, 28, None, "rd_cutrope_chainbreaker", "cs_salvage_brute",
                                "warrior", "physical", ["Chain-Hammer", "Break the Link", "Staggered"]),
    "Cut-Rope Hexer":          ("humanoid_caster", 27, 28, None, "rd_cutrope_hexer", "cs_deserter", "caster",
                                "shadow", ["Dark-Rope Curse", "Cut Loose", "Unmoored"]),
    # ---- the Warrens (28-30): the Gnawers' own country
    "Warren Drone":            ("beast_large", 28, 30, None, "rd_warren_drone", "cs_gnawer_drone", "bruiser",
                                "physical", ["Crushing Jaws", "Swarm the Tunnel", "Mauled"]),
    "Warren Spitter":          ("beast_fast", 28, 30, None, "rd_warren_spitter", "cs_gnawer_spitter", "caster",
                                "nature", ["Acid Glob", "Spit and Scuttle", "Burning"]),
    "Warren Burrower":         ("beast_large", 28, 30, None, "rd_warren_burrower", "cs_gnawer_burrower", "bruiser",
                                "physical", ["Shovel-Head", "Undermine", "Buried"]),
    "Gnawer Broodguard":       ("beast_large", 28, 30, None, "rd_broodguard", "cs_boss_root_gnawer", "warrior",
                                "physical", ["Crystal-Plated Bite", "Guard the Brood", "Gored"]),
    # ---- the Crystal Heart (29-30): what's chewing the crystal, and the crystal waking
    "Heart-Chewer":            ("beast_fast", 29, 30, None, "rd_heart_chewer", "cs_gnawer_root_borer", "beast",
                                "physical", ["Bore the Crystal", "Spray of Grit", "Chewed"]),
    "Chewed-Crystal Elemental": ("elemental_bruiser", 29, 30, None, "rd_chewed_elemental", "cs_chewed_rock_elemental",
                                 "bruiser", "arcane", ["Splintered Fist", "Shed Shards", "Cut"]),
    "Heart Mite":              ("beast_fast", 29, 30, None, "rd_heart_mite", "cs_crystal_mite", "beast", "arcane",
                                ["Crystal Mandibles", "Skitter", "Grazed"]),
    # ---- Wardens' Hollow (30-31): what's left of the wardens, and what killed them
    "Hollow Echo":             ("undead_caster", 30, 31, None, "rd_hollow_echo", "cs_hollow_shade", "caster",
                                "shadow", ["Last Order", "Hold the Line", "Shaken"]),
    "Ward-Construct":          ("elemental_bruiser", 30, 31, None, "rd_ward_construct", "cs_warden_thrall", "warrior",
                                "arcane", ["Ward-Bound Fist", "Stand the Gate", "Warded Off"]),
    "Wardenbane Gnawer":       ("beast_large", 30, 31, None, "rd_wardenbane_gnawer", "cs_gnawer_burrower", "bruiser",
                                "physical", ["Armour-Splitting Bite", "Through the Wall", "Sundered"]),
    # ---- the rares
    "Old Netsnare":            ("beast_large", 25, 25, 1.8, "rd_rare_netsnare", "cs_underhang_crawler", "rare",
                                "physical", ["Fifty Legs", "Wrapped in the Net", "Bound", "Thirty Years in the Catch"]),
    "Weavebiter":              ("beast_large", 26, 26, 1.8, "rd_rare_weavebiter", "cs_rare_underside_mother", "rare",
                                "physical", ["Strand-Severing Jaws", "Drop Through the Mat", "Falling",
                                             "The Hole in the Weave"]),
    "Mossgill the Overgrown":  ("elemental_bruiser", 27, 27, 1.8, "rd_rare_mossgill", "spore_cap_3", "rare", "nature",
                                ["Overgrown Fist", "Bloom of Caps", "Smothered", "The Farm Grows Back"]),
    "Severa Cut-Rope":         ("humanoid_caster", 28, 28, 1.8, "rd_rare_severa", "cs_deserter", "rare", "shadow",
                                ["Frayed-End Curse", "Let Go", "Unmoored", "Nobody Comes for Us"]),
    "Broodkeeper Skrell":      ("beast_large", 29, 29, 1.8, "rd_rare_skrell", "cs_boss_root_gnawer", "rare",
                                "physical", ["Brood-Calling Shriek", "Shield the Young", "Crushed",
                                             "A Thousand Teeth Behind Me"]),
    "The Last Watch":          ("undead_caster", 31, 31, 1.8, "rd_rare_last_watch", "cs_rare_sundered_warden", "rare",
                                "shadow", ["Warden's Lantern", "Sound the Watch", "Held", "Nobody Relieved Us"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_rootdark_caves
SPORE_ROSTER = {
    "Gallery Sporeling":       ("elemental_caster", 27, 27, None, "rd_gallery_sporeling", "spore_cap_4", "caster",
                                "nature", ["Glowing Spores", "Burst", "Glowing"]),
    "Weeping Drift":           ("elemental_caster", 27, 27, None, "rd_weeping_drift", "wt_spore_swarm", "caster",
                                "nature", ["Dripping Cloud", "Settle on You", "Choking"]),
    "Black Bloom Horror":      ("elemental_bruiser", 27, 27, None, "rd_black_bloom", "cs_bloom_horror", "bruiser",
                                "nature", ["Rot-Mouth", "Spread the Black", "Rotting"]),
    "Gallery Moth":            ("beast_fast", 27, 27, None, "rd_gallery_moth", "cs_wither_moth", "beast", "nature",
                                ["Powdered Wings", "Flutter Up", "Choking"]),
    "The Sporebound Warden":   ("elemental_bruiser", 27, 27, 2.3, "rd_boss_sporebound", "fr_boss_sporeheart", "boss",
                                "nature", ["Warden's Blade, Overgrown", "Bloom", "Rooted", "Burn It Out"]),
}
SOCKET_ROSTER = {
    "Socket Gnawer":           ("beast_fast", 28, 28, None, "rd_socket_gnawer", "cs_tether_gnawer", "beast",
                                "physical", ["Chain-Snapping Bite", "Round the Gallery", "Chewed"]),
    "Linkworm":                ("beast_large", 28, 28, None, "rd_linkworm", "dg_long_chain", "bruiser", "arcane",
                                ["Coil of Links", "Squeeze", "Crushed"]),
    "Socket Mite":             ("beast_fast", 28, 28, None, "rd_socket_mite", "cs_crystal_mite", "beast", "arcane",
                                ["Crystal Mandibles", "Skitter", "Grazed"]),
    "Keeper's Echo":           ("undead_caster", 28, 28, None, "rd_keepers_echo", "cs_station_keeper_echo", "caster",
                                "arcane", ["Tend the Chain", "Wind the Winch", "Wound Tight"]),
    "Old Linkjaw":             ("beast_large", 28, 28, 2.3, "rd_boss_linkjaw", "cs_rare_chainsnapper", "boss",
                                "physical", ["Link-Splitting Jaws", "Wrap the Chain", "Chained", "The Last Link"]),
}
DEEP_ROSTER = {
    "Breach Broodling":        ("beast_fast", 30, 31, None, "rd_breach_broodling", "cs_gnawer_scout", "beast",
                                "physical", ["Needle Teeth", "Swarm", "Nipped"]),
    "Deep Spitter":          ("beast_fast", 30, 31, None, "rd_breach_spitter", "cs_gnawer_spitter", "caster",
                                "nature", ["Acid Glob", "Spit and Scuttle", "Burning"]),
    "Breach Hulk":             ("beast_large", 30, 31, None, "rd_breach_hulk", "ps_boss_breach_gnawer", "bruiser",
                                "physical", ["Rock-Breaking Bulk", "Through the Floor", "Flattened"]),
    "Oathbound Echo":          ("undead_caster", 30, 31, None, "rd_oathbound_echo", "cs_ring_spectre", "caster",
                                "shadow", ["Spoken Oath", "Stand Fast", "Shaken"]),
    "Hesk the Wardenbane":     ("beast_large", 31, 31, 2.5, "rd_boss_hesk", "cs_boss_root_gnawer", "boss",
                                "physical", ["Warden-Breaking Jaws", "Call the Brood", "Pinned",
                                             "Through to the Heart"]),
}
CAVE_ROSTERS = {SPORE: SPORE_ROSTER, SOCKET: SOCKET_ROSTER, DEEP: DEEP_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **SPORE_ROSTER, **SOCKET_ROSTER, **DEEP_ROSTER}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE ROOTDARK (generated by tools/build_rootdark_content.py; do not edit by hand)\n"
RULES_END = "    # END THE ROOTDARK\n"


def write_sprite_rules():
    import re
    from tools import build_tilting_fields_content as TFC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower()).replace(chr(34), chr(92) + "x22")}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = TFC.RULES_START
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
    if name == "The Sporebound Warden":
        # he roots you in the bloom, the bloom mends him, and at the end he does what he came down to do: he burns it,
        # and everything in the room with it
        k.append(stun_hit("Rooted", int(b * 0.5), cooldown=7, school="nature"))
        k.append(heal("Bloom", int(b * 0.7), cooldown=8, school="nature"))
        k.append(dict(dmg("Burn It Out", int(b * 1.5), cooldown=99, school="fire", is_aoe=True), hp_below=0.25))
    if name == "Old Linkjaw":
        # it wraps you in the chain it's been chewing for a century, and when it's losing it drops the last link
        k.append(stun_hit("Chained", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dict(dmg("The Last Link", int(b * 1.5), cooldown=99, school="physical", is_aoe=True),
                      hp_below=0.25))
    if name == "Hesk the Wardenbane":
        # it pins you the way it pinned the wardens, its brood feeds it, and at the end it breaks for the heart
        # through everyone in the way
        k.append(stun_hit("Pinned", int(b * 0.5), cooldown=7, school="physical"))
        k.append(heal("Call the Brood", int(b * 0.8), cooldown=7, school="nature"))
        k.append(dict(dmg("Through to the Heart", int(b * 1.6), cooldown=99, school="physical", is_aoe=True),
                      hp_below=0.25))
    return k


TABLES = {
    RD: {
        "open_zone": {"Underside Skitter": 3, "Mat Gnawer": 3, "Rootmat Crawler": 2},
        "subzones": {
            "The Hoist Foot": {"Underside Skitter": 5, "Hoist-Lantern Moth": 4, "Mat Gnawer": 4},
            "The Catch": {"Cut-Rope Picker": 5, "Cut-Rope Lookout": 3, "Net-Tangled Harpy": 3, "Catch Gnawer": 4,
                          "Old Netsnare": 0},
            "The Rootmat": {"Rootmat Crawler": 4, "Weave Gnawer": 4, "Mat Moth": 3, "Rootmat Spawn": 3,
                            "Weavebiter": 0},
            "The Glowcap Shelves": {"Glowcap Walker": 4, "Shelf Sporeling": 3, "Spore Drift": 3,
                                    "Cap-Grazing Gnawer": 4, "Mossgill the Overgrown": 0},
            "The Chainwood": {"Rustlink Crawler": 4, "Link Bat": 3, "Tether-Chewer": 4, "Cut-Rope Chainbreaker": 3,
                              "Cut-Rope Hexer": 3, "Severa Cut-Rope": 0},
            "The Warrens": {"Warren Drone": 5, "Warren Spitter": 4, "Warren Burrower": 4, "Gnawer Broodguard": 3,
                            "Broodkeeper Skrell": 0},
            "The Crystal Heart": {"Heart-Chewer": 5, "Chewed-Crystal Elemental": 3, "Heart Mite": 4},
            "Wardens' Hollow": {"Hollow Echo": 4, "Ward-Construct": 3, "Wardenbane Gnawer": 4, "The Last Watch": 0},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Old Netsnare": [
        ("Netsnare's Coil Belt", "waist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Catchkeeper's Mittens", "hands", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Fifty-Leg Greaves", "legs", "of the Defender", ("a", "plate"), "str_physical"),
        ("Netweight Crossbow", "ranged", "of the Hunt", ("w", "crossbow"), "agi_physical")],
    "Weavebiter": [
        ("Severed-Strand Cord", "neck", "of the Defender", None, "str_physical"),
        ("Weave-Walker Boots", "feet", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Mat-Mender's Needle", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Underweave Bracers", "wrist", "of the Prophet", ("a", "cloth"), "spi_healer")],
    "Mossgill the Overgrown": [
        ("Overgrown Capstaff", "two_hand", "of the Restorer", ("w", "staff"), "spi_healer"),
        ("Glowcap Mantle", "shoulder", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Spore-Thick Gauntlets", "hands", "of the Gorilla", ("a", "plate"), "str_physical"),
        ("Moss-Grown Band", "ring", "of the Invoker", None, "int_caster")],
    "Severa Cut-Rope": [
        ("Frayed-End Wraps", "hands", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Cut-Rope Cleaver", "main_hand", "of the Tiger", ("w", "axe_1h"), "agi_physical"),
        ("Severa's Unmooring Charm", "neck", "of the Prophet", None, "spi_healer"),
        ("Loose-Chain Hauberk", "chest", "of the Champion", ("a", "mail"), "str_physical")],
    "Broodkeeper Skrell": [
        ("Brood-Plate Shoulders", "shoulder", "of the Defender", ("a", "plate"), "str_physical"),
        ("Skrell's Tooth", "main_hand", "of the Monkey", ("w", "fist_weapon"), "agi_physical"),
        ("Warren-Lit Circlet", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Broodkeeper's Hide", "chest", "of the Wolf", ("a", "leather"), "agi_int_hybrid")],
    "The Last Watch": [
        ("Last Watch Lantern", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Warden's Unrelieved Blade", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Watchman's Cloak", "back", "of the Monkey", None, "agi_physical"),
        ("Oath-Worn Coif", "head", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
}
CAVE_POOLS = {
    "The Sporebound Warden": [
        ("Overgrown Warden's Shield", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Bloom-Choked Robe", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Burnout Torch", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Sporebound Leggings", "legs", "of the Wolf", ("a", "leather"), "agi_int_hybrid")],
    "Old Linkjaw": [
        ("Last-Link Maul", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Linkjaw Grips", "hands", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Socket-Keeper's Belt", "waist", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Chain-Rung Signet", "ring", "of the Eagle", None, "str_int_hybrid")],
    "Hesk the Wardenbane": [
        ("Wardenbane Fang", "main_hand", "of the Assassin", ("w", "sword_1h"), "agi_physical"),
        ("Oath-Breaker's Breastplate", "chest", "of the Defender", ("a", "plate"), "str_physical"),
        ("Hollow-Root Staff", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Last Stand Pendant", "neck", "of the Restorer", None, "spi_healer")],
}

#: gathering at 25-31: iron, silver and gold with a first vein of mithril in the rock; fadeleaf and steelbloom in
#: the dark, kingsblood and khadgar's whisker on the shelves; ironbark and silverbark root-wood
NODES = {
    "rootdark": {"slots": 22, "active_percent": 0.5, "table": {
        "herb_fadeleaf": 3, "herb_wild_steelbloom": 2, "herb_kingsblood": 2, "herb_khadgar": 2,
        "ore_iron": 3, "ore_silver": 1, "ore_gold": 2, "ore_mithril": 1,
        "wood_ironbark_stump": 2, "wood_silverbark_tree": 1}},
}
FISH_LEVELS = {"rootdark": (25, 31)}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_rootdark as N
    declared = {s[0] for s in N.SUBZONES}
    if set(TABLES[RD]["subzones"]) != declared:
        bad.append(f"{RD}: subzones disagree with the map: {sorted(set(TABLES[RD]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_rootdark_caves as CC
    for cave, build, mapped in ((SPORE, CC.build_spore_full, CC.SPORE_BOSSES),
                                (SOCKET, CC.build_socket_full, CC.SOCKET_BOSSES),
                                (DEEP, CC.build_deep_full, CC.DEEP_BOSSES)):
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
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "rdi_")
    spore_loot, srow = build_loot({"The Sporebound Warden": CAVE_POOLS["The Sporebound Warden"]}, SPORE_ROSTER, 2,
                                  "rdb_")
    sock_loot, krow = build_loot({"Old Linkjaw": CAVE_POOLS["Old Linkjaw"]}, SOCKET_ROSTER, 2, "rdb_")
    deep_loot, drow = build_loot({"Hesk the Wardenbane": CAVE_POOLS["Hesk the Wardenbane"]}, DEEP_ROSTER, 3, "rdb_")
    cave_loot = {**spore_loot, **sock_loot, **deep_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + srow + krow + drow)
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
            (RARE_LOOT, rare_loot, "The Rootdark's open-world rares (25-31). ONE item per kill from the rare's four; "
                                   "item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Rootdark's caves: the Sporebound Warden (the Spore Gallery, 27, "
                                   "item level + 2), Old Linkjaw (the Chain Socket, 28, + 2) and Hesk the Wardenbane "
                                   "(the Wardens' Deep, 31, + 3). ONE item per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_rootdark_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(SPORE_ROSTER)} in the Spore Gallery, "
          f"{len(SOCKET_ROSTER)} in the Chain Socket, {len(DEEP_ROSTER)} in the Wardens' Deep; "
          f"{len(rows) + len(srow) + len(krow) + len(drow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
