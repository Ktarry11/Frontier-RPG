#!/usr/bin/env python3
"""The Gilded Canopy's creatures, rares, the two caves' bosses, encounter tables, loot, gathering and fishing (10-16).
Idempotent.

    PYTHONPATH=. python3 tools/build_gilded_canopy_content.py [--dry]

docs/gilded_canopy_brief.md. Kyle, 28 Nov 2026, on what you fight: all four, "Beasts grown huge", "The growth walks",
"The Ascendancy's fellers", "The Gnawers"; and the thread, "The trees are actually growing faster since the world tree
touched the continent. Rampant growth".

    THE GILDED CANOPY (10-16)
      The Branchfall           where the Longspan lands: canopy squirrels, honeywing wasps, goldleaf sprites
      The Sunmother            the hub island: pollen wisps, gold saplings, gold-crest boars
      The Gold Wilds           the beasts grown huge: apes, pythons, elk, owls, bark-chewers, stags, lynx, toads
                                                                                   rares: Old Barkjaw, Sapfang
      The Strangled Sanctuary  the growth walks: stranglers, bloom horrors, strangler figs, the vine-choked guardian,
                               the keepers' shades, ivy lurkers, moss golems           rare: The Strangler Queen
      The Felling Camp         the Ascendancy's crew: fellers, overseers, sap tappers, sawblades, hauling golems,
                               the camp's wardens                                      rare: Overseer Valen
      The Rootward             the Gnawers coming up the roots, the gnawed rotbark, rootward spawn, blight grubs,
                               wither moths, bark hulks
      The Long Branch          the bough south: Gnawer climbers, wither moths, honeywings
      The Glimmerpools (cave, 12-14)                                                   boss: Lanternjaw
      Rootmother's Hollow (cave, 14-16), the story's finale                           boss: The Rootmother

SPRITES. Each creature names the art it's meant to have (docs/caelora_canopy_art_prompts.md, CS13 and CS14) and the
drawn creature it stands in on until that lands. sprite() takes the meant art the moment it's on disk, so re-running
this after slicing CS13 and CS14 swaps every one of them in.

THE NUMBERS are the start route's (tools/build_shattered_reaches_content.py): a creature's basic hit 14 + 4 x its level,
a rare's or a boss's 30 + 7 x its level, rares at x1.8, the Glimmerpools' boss x2.3, the Rootmother x2.5; ONE item per
kill from four, item level the creature's level + 3 (+ 2 for the Glimmerpools, + 3 for the Rootmother).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_tempest_openworld import enrage, stun  # noqa: E402
from tools.build_plaguelands_dungeons_content import stun_hit, heal  # noqa: E402
from tools.build_white_expanse_content import build_loot, fishing  # noqa: E402

RARE_LOOT = ROOT / "data/loot/gilded_canopy_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/gilded_canopy_cave_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
GC = "The Gilded Canopy"
TOWN = "Loftwood"
POOLS_CAVE, HOLLOW = "The Glimmerpools", "Rootmother's Hollow"
ZONE_LEVELS = {GC: [10, 16], TOWN: [10, 16], POOLS_CAVE: [12, 14], HOLLOW: [14, 16]}


def T(level):
    return 14 + 4 * level


def B(level):
    return 30 + 7 * level


#: name -> (template, lo, hi, rare/boss multiplier or None, meant art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Branchfall
    "Giant Canopy Squirrel": ("beast_fast", 10, 11, None, "cs_canopy_squirrel", "cs_canopy_lynx", "beast", "physical",
                              ["Gnashing Incisors", "Scurry and Bite", "Chewed Through"]),
    "Honeywing Wasp":       ("beast_fast", 10, 11, None, "cs_honeywing_wasp", "wasp", "beast", "nature",
                             ["Golden Sting", "Swarm Dive", "Honey Venom"]),
    "Goldleaf Sprite":      ("elemental_caster", 10, 11, None, "cs_goldleaf_sprite", "cs_goldleaf_sprite", "caster",
                             "nature", ["Leaf Bolt", "Whirl of Leaves", "Gold Rash"]),
    # ---- the Sunmother
    "Pollen Wisp":          ("elemental_caster", 10, 11, None, "cs_pollen_wisp", "sk_gold_wisp", "caster", "nature",
                             ["Pollen Puff", "Choking Cloud", "Itching Gold"]),
    "Gold Sapling":         ("elemental_bruiser", 10, 11, None, "cs_gold_sapling", "sapling_thorn", "warrior",
                             "physical", ["Root Kick", "Lashing Twigs", "Bark Hide"]),
    "Gold-Crest Boar":      ("beast_large", 10, 11, None, "cs_goldcrest_boar", "boar_2", "bruiser", "physical",
                             ["Gold-Crest Tusks", "Rooting Charge", "Bowled Off Your Feet"]),
    # ---- the Gold Wilds: the beasts grown huge
    "Goldback Ape":         ("beast_large", 11, 12, None, "cs_goldback_ape", "wt_canopy_ape", "bruiser", "physical",
                             ["Knuckle Smash", "Chest-Beating Charge", "Rattled"]),
    "Canopy Python":        ("beast_fast", 11, 12, None, "cs_bough_python", "wt_tree_python", "beast", "nature",
                             ["Constrict", "Drop from the Bough", "Python Venom"]),
    "Bark-Chewer Beetle":   ("beast_large", 11, 12, None, "cs_bark_chewer", "st_bark_beetle", "warrior", "physical",
                             ["Saw Mandibles", "Shell Barge", "Bark Plating"]),
    "Surge-Bloated Toad":   ("beast_large", 11, 12, None, "cs_bloated_toad", "toad_giant", "caster", "nature",
                             ["Bloated Spit", "Burst of Pollen", "Gold Warts"]),
    "Canopy Lynx":          ("beast_fast", 12, 13, None, "cs_canopy_lynx", "cs_canopy_lynx", "beast", "physical",
                             ["Tufted Pounce", "Raking Leap", "Bleeding Scratches"]),
    "Mosshorn Elk":         ("beast_large", 12, 13, None, "cs_mosshorn_elk", "st_bull_elk", "bruiser", "physical",
                             ["Antler Gore", "Trampling Charge", "Bowled Over"]),
    "Great Canopy Owl":     ("beast_fast", 12, 13, None, "cs_canopy_owl", "st_canopy_owl", "beast", "physical",
                             ["Silent Talons", "Stoop from the Dark", "Deep Gouges"]),
    "Sap-Mad Stag":         ("beast_large", 12, 13, None, "cs_sap_stag", "cs_sap_stag", "bruiser", "nature",
                             ["Sap-Slick Antlers", "Mad Charge", "Stuck in the Sap"]),
    # ---- the Strangled Sanctuary: the growth walks
    "Vine Strangler":       ("elemental_bruiser", 12, 13, None, "cs_vine_strangler", "vine_strangler_1", "bruiser",
                             "nature", ["Whip-Vine", "Strangling Coils", "Choked"]),
    "Bloom Horror":         ("elemental_caster", 12, 13, None, "cs_bloom_horror", "spore_cap_2", "caster", "nature",
                             ["Petal Lash", "Bloom Burst", "Sweet Rot"]),
    "Ivy Lurker":           ("beast_fast", 12, 13, None, "cs_ivy_lurker", "vine_strangler_2", "beast", "nature",
                             ["Peeling Grab", "Off the Trunk", "Ivy Rash"]),
    "Sanctuary Shade":      ("undead_caster", 12, 13, None, "cs_sanctuary_shade", "cs_hollow_shade", "caster", "shadow",
                             ["Keeper's Wail", "Grasping Grief", "Tangled Sorrow"]),
    "Marble Strangler":     ("elemental_bruiser", 13, 14, None, "cs_strangler_fig", "fw_warpwood_treant", "warrior",
                             "physical", ["Column Swing", "Root Snare", "Marble-Wrapped"]),
    "Moss Golem":           ("elemental_bruiser", 13, 14, None, "cs_moss_golem", "golem_stone_2", "bruiser",
                             "physical", ["Mossy Fist", "Shambling Slam", "Moss-Choked"]),
    "Vine-Choked Guardian": ("humanoid_warrior", 13, 14, None, "cs_vine_choked_guardian", "ae_broken_construct",
                             "warrior", "arcane", ["Puppet Strike", "Jerking Sweep", "Vine-Bound Plate"]),
    # ---- the Felling Camp: the Ascendancy's crew
    "Ascendancy Feller":    ("humanoid_warrior", 13, 14, None, "cs_asc_feller", "ae_legionary", "warrior", "physical",
                             ["Crystal Axe", "Felling Swing", "Felling Discipline"]),
    "Sap Tapper":           ("humanoid_rogue", 13, 14, None, "cs_asc_sap_tapper", "ae_engineer", "beast", "nature",
                             ["Tapping Spike", "Sap Spray", "Sap Burn"]),
    "Felling Overseer":     ("humanoid_warrior", 14, 15, None, "cs_asc_overseer", "ae_officer", "warrior", "arcane",
                             ["Baton Strike", "Quota Shout", "Imperial Bearing"]),
    "Sawblade Construct":   ("elemental_bruiser", 14, 15, None, "cs_sawblade_construct", "ae_construct_hound",
                             "bruiser", "physical", ["Spinning Blade", "Sawing Sweep", "Lacerated"]),
    "Hauling Golem":        ("elemental_bruiser", 14, 15, None, "cs_hauling_golem", "cs_worker_golem", "warrior",
                             "physical", ["Chain Fist", "Haul and Drag", "Stone Frame"]),
    "Felling Camp Warden":  ("humanoid_warrior", 14, 15, None, "cs_asc_camp_warden", "ae_warden", "caster", "arcane",
                             ["Crystal Bolt", "Volley", "Pinned by Bolts"]),
    # ---- the Rootward: the Gnawers come up
    "Gnawer Root-Borer":    ("beast_fast", 14, 15, None, "cs_gnawer_root_borer", "wt_bark_borer", "beast", "physical",
                             ["Boring Jaws", "Up Through the Roots", "Bored Open"]),
    "Gnawed Rotbark":       ("elemental_bruiser", 14, 15, None, "cs_rotbark_treant", "cs_rotbark_treant", "bruiser",
                             "nature", ["Rotten Limb", "Black Sap Spray", "Rotting"]),
    "Rootward Spawn":       ("elemental_bruiser", 14, 15, None, "cs_root_spawn", "cs_root_spawn", "warrior", "nature",
                             ["Grasping Root", "Root Snarl", "Knotted Hide"]),
    "Blight Grub":          ("beast_fast", 14, 15, None, "cs_blight_grub", "cs_blight_grub", "beast", "nature",
                             ["Sick Bite", "Burst of Rot", "Blighted"]),
    "Gnawer Climber":       ("beast_fast", 15, 16, None, "cs_gnawer_climber", "cs_chasm_skitter", "beast", "physical",
                             ["Hooked Legs", "Drop from the Root", "Crystal Dust in the Wound"]),
    "Wither Moth":          ("beast_fast", 15, 16, None, "cs_wither_moth", "cs_wither_moth", "caster", "nature",
                             ["Dull Dust", "Wingbeat of Dust", "Withering"]),
    "Bark Hulk":            ("elemental_bruiser", 15, 16, None, "cs_bark_hulk", "wt_rot_treant", "bruiser",
                             "physical", ["Knotted Fist", "Bark Quake", "Splintered"]),
    # ---- the rares
    "Old Barkjaw":          ("beast_large", 12, 12, 1.8, "cs_rare_old_barkjaw", "st_beetle_mother", "rare", "physical",
                             ["Grove-Back Crush", "Bark Avalanche", "Pinned by the Grove", "Ancient Fury"]),
    "Sapfang":              ("beast_fast", 13, 13, 1.8, "cs_rare_sapfang", "cs_canopy_lynx", "rare", "nature",
                             ["Amber Fangs", "Sap-Armoured Pounce", "Stuck Fast", "Golden Frenzy"]),
    "The Strangler Queen":  ("elemental_bruiser", 14, 14, 1.8, "cs_rare_strangler_queen", "vine_strangler_3", "rare",
                             "nature", ["Crowned Lash", "Bloom of Thorns", "Wrapped Whole", "Queen's Wrath"]),
    "Overseer Valen":       ("humanoid_warrior", 15, 15, 1.8, "cs_rare_overseer_valen", "ae_high_commander", "rare",
                             "arcane", ["Greataxe Cleave", "Clear the Grove", "Shackled by Order", "Imperial Fury"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_canopy_caves.py
POOLS_ROSTER = {
    "Glow-Toad":            ("beast_fast", 12, 13, None, "cs_glow_toad", "toad_giant", "beast", "nature",
                             ["Glowing Tongue", "Hop and Slam", "Glow-Spit"]),
    "Sap Leech":            ("beast_fast", 12, 13, None, "cs_sap_leech", "dw_cave_leech", "beast", "nature",
                             ["Latch On", "Drink Deep", "Sap in the Blood"]),
    "Glimmer Newt":         ("beast_fast", 12, 13, None, "cs_glimmer_newt", "wt_bark_lizard", "caster", "arcane",
                             ["Glimmer Bolt", "Flash of the Pool", "Dazzled"]),
    "Pool Crayfish":        ("beast_large", 13, 14, None, "cs_pool_crayfish", "crab_giant_1", "warrior", "physical",
                             ["Crushing Claw", "Snap and Scuttle", "Glowing Shell"]),
    "Lantern Moth":         ("beast_fast", 13, 14, None, "cs_lantern_moth", "cs_wither_moth", "caster", "arcane",
                             ["Lantern Glare", "Blinding Wings", "Glare-Burnt"]),
    "Lanternjaw":           ("beast_large", 14, 14, 2.3, "cs_boss_lanternjaw", "toad_giant", "boss", "nature",
                             ["Needle Maw", "Swallow Whole", "The Lure", "Lantern Flare"]),
}
HOLLOW_ROSTER = {
    "Heartwood Beetle":     ("beast_large", 14, 15, None, "cs_heartwood_beetle", "st_bark_beetle", "warrior",
                             "physical", ["Heartwood Mandibles", "Polished Charge", "Heartwood Shell"]),
    "Root Strangler":       ("elemental_bruiser", 15, 16, None, "cs_root_strangler", "vine_strangler_1", "bruiser",
                             "nature", ["Root-Arm", "Strangle", "Held by the Roots"]),
    "Sap Wraith":           ("undead_caster", 15, 16, None, "cs_sap_wraith", "st_sap_ooze", "caster", "nature",
                             ["Drowning Sap", "Flood of Amber", "Sap-Sealed"]),
    "Rootmother's Thrall":  ("elemental_caster", 15, 16, None, "cs_rootmother_thrall", "cs_root_spawn", "caster",
                             "shadow", ["Blackened Lash", "Spread of the Bite", "Gnawed from Within"]),
    "Hollow Gnawer":        ("beast_fast", 15, 16, None, "cs_gnawer_climber", "cs_chasm_skitter", "beast", "physical",
                             ["Gnaw the Root", "Out of the Wall", "Crystal Grit"]),
    "The Rootmother":       ("elemental_bruiser", 16, 16, 2.5, "cs_boss_rootmother", "cs_boss_rootmother", "boss",
                             "nature", ["Crushing Root", "Strangling Embrace", "Rooted Fast", "Sap Flood"]),
}
CAVE_ROSTERS = {POOLS_CAVE: POOLS_ROSTER, HOLLOW: HOLLOW_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **POOLS_ROSTER, **HOLLOW_ROSTER}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE GILDED CANOPY (generated by tools/build_gilded_canopy_content.py; do not edit by hand)\n"
RULES_END = "    # END THE GILDED CANOPY\n"


def write_sprite_rules():
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = "    # THE SHATTERED REACHES (generated by tools/build_shattered_reaches_content.py; do not edit by hand)\n"
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


def kit(name):
    template, lo, hi, mult, _m, _s, shape, school, names = ALL[name]
    t = T(hi)
    s = school
    dispel = {"nature": "poison", "shadow": "curse"}.get(s, "magic")
    if shape == "beast":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                dot(names[2], max(2, int(t * 0.27)), 3, 3, school=s,
                    **({"dispel_type": dispel} if s != "physical" else {}))]
    if shape == "warrior":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                buff(names[2], 6, 3, {"armor": 12 * hi})]
    if shape == "caster":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.84), cooldown=5, school=s, is_aoe=True),
                dot(names[2], max(2, int(t * 0.27)), 3, 3, school=s, dispel_type=dispel)]
    if shape == "bruiser":
        return [dmg(names[0], t + 4, school=s), dmg(names[1], int(t * 0.84), cooldown=4, school=s, is_aoe=True),
                debuff(names[2], 5, 2, {"dodge_rating": -(4 + 2 * hi)}, school=s)]
    b = B(hi)
    if shape == "boss":
        k = [dmg(names[0], b, school=s), dmg(names[1], int(b * 1.25), cooldown=4, school=s),
             dmg(names[3], int(b * 0.7), cooldown=5, school=s, is_aoe=True),
             stun(names[2], int(b * 0.9), cooldown=6, school=s),
             dot(f"{names[1]}, Lingering", int(b * 0.35), 5, 4, school=s, dispel_type=dispel),
             dict(name="Last Stand", kind="buff", amount=0, cooldown=99, mana_cost=0, school=s, duration=30,
                  self_only=True, hp_below=0.3, stat_mods={"attack_power": int(b * 0.3)})]
        if name == "The Rootmother":
            # the finale: she drinks from her own roots, and the Gnawers' bite comes up through them at the end
            k.append(heal("Drink from the Roots", int(b * 1.1), cooldown=6, school="nature"))
            k.append(dict(dmg("The Bite Spreads", int(b * 1.6), cooldown=99, school="shadow", is_aoe=True),
                          hp_below=0.25))
        if name == "Lanternjaw":
            k.append(stun_hit("Mesmerising Lure", int(b * 0.5), cooldown=7, school="arcane"))
        return k
    return [dmg(names[0], b, school=s), dmg(names[1], int(b * 0.8), cooldown=4, school=s, is_aoe=True),
            stun(names[2], int(b * 0.8), cooldown=5, school=s), enrage(names[3], int(b * 0.15), s)]


TABLES = {
    GC: {
        "open_zone": {"Giant Canopy Squirrel": 3, "Honeywing Wasp": 2, "Goldleaf Sprite": 2},
        "subzones": {
            "The Branchfall": {"Giant Canopy Squirrel": 5, "Honeywing Wasp": 4, "Goldleaf Sprite": 3},
            "The Sunmother": {"Pollen Wisp": 4, "Gold Sapling": 5, "Gold-Crest Boar": 4},
            "The Gold Wilds": {"Goldback Ape": 4, "Canopy Python": 4, "Bark-Chewer Beetle": 4, "Surge-Bloated Toad": 3,
                               "Canopy Lynx": 4, "Mosshorn Elk": 3, "Great Canopy Owl": 3, "Sap-Mad Stag": 3,
                               "Old Barkjaw": 0, "Sapfang": 0},
            "The Strangled Sanctuary": {"Vine Strangler": 5, "Bloom Horror": 4, "Ivy Lurker": 3, "Sanctuary Shade": 4,
                                        "Marble Strangler": 3, "Moss Golem": 3, "Vine-Choked Guardian": 2,
                                        "The Strangler Queen": 0},
            "The Felling Camp": {"Ascendancy Feller": 5, "Sap Tapper": 4, "Felling Overseer": 2,
                                 "Sawblade Construct": 3, "Hauling Golem": 3, "Felling Camp Warden": 3,
                                 "Overseer Valen": 0},
            "The Rootward": {"Gnawer Root-Borer": 5, "Gnawed Rotbark": 4, "Rootward Spawn": 4, "Blight Grub": 3,
                             "Gnawer Climber": 3, "Bark Hulk": 2},
            "The Long Branch": {"Gnawer Climber": 3, "Wither Moth": 3, "Honeywing Wasp": 1},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Old Barkjaw": [
        ("Barkjaw's Shell Breastplate", "chest", "of the Bear", ("a", "plate"), "str_physical"),
        ("Mandible Cleaver", "main_hand", "of Strength", ("w", "axe_1h"), "str_physical"),
        ("Mossgrown Treads", "feet", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Old Bark Bracers", "wrist", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Sapfang": [
        ("Sapfang's Amber Claw", "main_hand", "of the Tiger", ("w", "fist_weapon"), "agi_physical"),
        ("Amber-Crusted Mantle", "shoulder", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Golden Fang Necklace", "neck", "of Agility", None, "agi_physical"),
        ("Sap-Stiffened Gloves", "hands", "of Intellect", ("a", "cloth"), "int_caster")],
    "The Strangler Queen": [
        ("Crown of Gold Blossoms", "head", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Queen's Thorned Wand", "main_hand", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Vine-Wrapped Legguards", "legs", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Strangler's Girdle", "waist", "of the Bear", ("a", "plate"), "str_physical")],
    "Overseer Valen": [
        ("Valen's Felling Greataxe", "two_hand", "of Strength", ("w", "axe_2h"), "str_physical"),
        ("Overseer's Ledger", "off_hand", "of Intellect", ("w", "tome"), "int_caster"),
        ("Felling Crew Cloak", "back", "of the Monkey", None, "agi_physical"),
        ("Imperial Quota Signet", "ring", "of the Eagle", None, "str_int_hybrid")],
}
CAVE_POOLS = {
    "Lanternjaw": [
        ("Lanternjaw's Lure", "off_hand", "of the Owl", ("w", "tome"), "spi_healer"),
        ("Needle-Tooth Dirk", "main_hand", "of Agility", ("w", "dagger"), "agi_physical"),
        ("Glimmerhide Boots", "feet", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Pool-Glow Circlet", "head", "of Intellect", ("a", "cloth"), "int_caster")],
    "The Rootmother": [
        ("Rootmother's Heartwood Staff", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Taproot Maul", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Knot-Woven Jerkin", "chest", "of the Hunt", ("a", "leather"), "agi_physical"),
        ("Amber Heart Pendant", "neck", "of the Physician", None, "spi_healer")],
}

#: gathering at 10-16: tin and rough iron, briarthorn and bruiseweed, the canopy's own wood
NODES = {
    "gilded_canopy": {"slots": 18, "active_percent": 0.5, "table": {
        "herb_mageroyal": 2, "herb_briarthorn": 3, "herb_bruiseweed": 2, "herb_wild_steelbloom": 1,
        "ore_tin": 3, "ore_rough_iron": 2, "ore_copper": 1, "wood_oakheart_stump": 3, "wood_ashwood": 1}},
}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    bad = []
    from tools import handbuilt_caelora_gilded_canopy as M
    declared = {s[0] for s in M.SUBZONES}
    if set(TABLES[GC]["subzones"]) != declared:
        bad.append(f"subzones disagree with the map: {sorted(set(TABLES[GC]['subzones']) ^ declared)}")
    named = set(TABLES[GC]["open_zone"])
    for s in TABLES[GC]["subzones"].values():
        named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_canopy_caves as CC
    CC.build_pools_full()
    CC.build_hollow_full()
    for cave, mapped in ((POOLS_CAVE, CC.POOLS_BOSSES), (HOLLOW, CC.HOLLOW_BOSSES)):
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


def _write(path, data, raw):
    indent, newline = _detect_format(json.loads(raw), raw)
    path.write_text(json.dumps(data, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "gci_")
    pools_loot, prow = build_loot({"Lanternjaw": CAVE_POOLS["Lanternjaw"]}, POOLS_ROSTER, 2, "gcb_")
    hollow_loot, hrow = build_loot({"The Rootmother": CAVE_POOLS["The Rootmother"]}, HOLLOW_ROSTER, 3, "gcb_")
    cave_loot = {**pools_loot, **hollow_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + prow + hrow)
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
        entry["subzones"] = {s: {"name": s, "creatures": dict(c)} for s, c in table["subzones"].items()}
        entry["caves"] = {cave: {"name": cave, "creatures": {n: (0 if r[3] else 4) for n, r in roster.items()}}
                          for cave, roster in CAVE_ROSTERS.items()}
    _write(ENCOUNTERS, enc, raw)

    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    _write(LEVELS, lv, raw)

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    nodes = json.loads(json.dumps(NODES))
    nodes["gilded_canopy"]["fishing"] = fishing(10, 16)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path, loot, note in (
            (RARE_LOOT, rare_loot, "The Gilded Canopy's open-world rares (10-16). ONE item per kill from the rare's "
                                   "four; item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Gilded Canopy's caves: Lanternjaw (the Glimmerpools, 14, item "
                                   "level + 2) and the Rootmother (Rootmother's Hollow, 16, item level + 3). ONE item "
                                   "per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_gilded_canopy_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(POOLS_ROSTER)} in the Glimmerpools, "
          f"{len(HOLLOW_ROSTER)} in Rootmother's Hollow; {len(rows) + len(prow) + len(hrow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
