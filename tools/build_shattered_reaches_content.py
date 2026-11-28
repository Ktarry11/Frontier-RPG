#!/usr/bin/env python3
"""The Shattered Reaches' creatures, rares, cave boss, the Hanging Deep (dungeon), encounter tables, loot, gathering and
fishing (6-11, the dungeon 10-12). Idempotent.

    PYTHONPATH=. python3 tools/build_shattered_reaches_content.py [--dry]

docs/shattered_reaches_brief.md. Kyle, 28 Nov 2026, on what you fight: "Storm and sky beasts, Salvagers and looters,
Things from below, Broken constructs", and of the dungeon "10-12 works bro... 5 bosses". The things from below are the
Gnawers, chewing the anchors; the camp has a name for them and the scholars don't.

    THE SHATTERED REACHES (6-11)
      The Spanfall          harpies and gust sprites on the landing, rift jackals
      The Holdfast          rift jackals and the deserters picking over the fort
      The Fallen Quarter    Lowmere's looters and thugs, the rubble that walks, ruin shades       rare: The Bridge-Breaker
      The Stormreach        storm rocs, stormreach harpies, spark imps                            rare: Mother Thunderbeak
      The Pylon Fields      the pylons' sentinels, cracked golems, arc orbs, shard drones         rare: The Sundered Warden
      The Boneshelf         packleaders, mourning spectres, grave matrons, vapour haunts
      The Chainwalk         the first Gnawers, chain crawlers, mist prowlers                      rare: Chainsnapper
      The Tether            Gnawers on the anchor-head, cloud lurkers
      The Longspan          the bridge south: harpies and Gnawers
      The Severed Vein (cave, 8-9)                                                      boss: The Root-Gnawer
      The Hanging Deep (dungeon, 10-12)    five bosses: Foreman Corvin Ash, Old Galewing, The Anchor-Warden,
                                           Brood-Mother Skarn, The Underjaw

SPRITES. Kyle's CS10, CS11, CS13 and CS18 (28 Nov 2026: the Gnawers, the dungeon's five bosses, the Root-Gnawer and the
rest of the Reaches' own looks; docs/caelora_canopy_art_prompts.md), and the sky's stock.

THE NUMBERS are the start route's (the White Expanse's): a creature's basic hit 14 + 4 x its level, a rare's or a
boss's 30 + 7 x its level, rares at x1.8, the cave boss x2.3, the dungeon's bosses x2.5 and x2.8 for the last; ONE item
per kill from four, item level the creature's level + 3 (+ 2 for the cave boss, + 3 for the dungeon's). The dungeon's
bosses pay the Aetherians 75 a kill, as the Citadel's do.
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
from tools.build_plaguelands_dungeons_content import opener, stun_hit, shell, heal, hit_with  # noqa: E402
from tools.build_white_expanse_content import build_loot, fishing  # noqa: E402

RARE_LOOT = ROOT / "data/loot/shattered_reaches_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/severed_vein_boss_loot.json"
DEEP_LOOT = ROOT / "data/loot/hanging_deep_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
FACTIONS = ROOT / "data/factions/factions.json"
SR = "The Shattered Reaches"
TOWN = "Anchorhold"
VEIN, DEEP = "The Severed Vein", "The Hanging Deep"
ZONE_LEVELS = {SR: [6, 11], TOWN: [6, 11], VEIN: [8, 9], DEEP: [10, 12], "The Lowfold": [11, 12]}


def T(level):
    return 14 + 4 * level


def B(level):
    return 30 + 7 * level


#: name -> (template, lo, hi, rare/boss multiplier or None, sprite, kit shape, school, [ability names])
ROSTER = {
    # ---- storm and sky beasts
    "Spanfall Harpy":       ("beast_fast", 6, 7, None, "cs_spanfall_harpy", "beast", "physical",
                             ["Raking Talons", "Diving Swoop", "Torn Feathers"]),
    "Gale Sprite":          ("elemental_caster", 6, 7, None, "cs_gale_sprite", "caster", "nature",
                             ["Gust", "Sudden Squall", "Windburnt"]),
    "Rift Jackal":          ("beast_fast", 6, 7, None, "cs_rift_jackal", "beast", "physical",
                             ["Snapping Bite", "Pack Lunge", "Gnawed"]),
    "Storm Roc":            ("beast_large", 8, 9, None, "cs_storm_roc", "bruiser", "nature",
                             ["Thunder Beak", "Gale Wings", "Deafened"]),
    "Stormreach Harpy":     ("beast_fast", 8, 9, None, "cs_stormreach_harpy", "beast", "nature",
                             ["Charged Talons", "Storm Dive", "Static Scratches"]),
    "Spark Imp":            ("elemental_caster", 8, 9, None, "cs_spark_imp", "caster", "nature",
                             ["Spark", "Chain of Sparks", "Crackling"]),
    # ---- salvagers and looters
    "Looting Deserter":     ("humanoid_warrior", 6, 7, None, "cs_deserter", "warrior", "physical",
                             ["Garrison Blade", "Shoulder Barge", "Old Drill"]),
    "Lowmere Looter":       ("humanoid_warrior", 7, 8, None, "cs_lowmere_looter", "beast", "physical",
                             ["Crowbar", "Grab and Run", "Bleeding Gash"]),
    "Salvage Thug":         ("humanoid_warrior", 7, 8, None, "cs_salvage_brute", "bruiser", "physical",
                             ["Club", "Wild Swing", "Kneecapped"]),
    "Lowmere Rubblekin":    ("elemental_bruiser", 7, 8, None, "cs_rubble_elemental", "warrior", "physical",
                             ["Falling Stone", "Rubble Slide", "Stone Skin"]),
    "Ruin Shade":           ("undead_caster", 8, 8, None, "cs_ruin_shade", "caster", "shadow",
                             ["Cold Touch", "Wail of the Fallen", "Lingering Grief"]),
    # ---- broken constructs
    "Pylon Sentinel":       ("humanoid_warrior", 8, 9, None, "cs_pylon_sentinel", "warrior", "physical",
                             ["Sentinel's Spear", "Standing Orders", "Locked Plate"]),
    "Cracked Rune Golem":   ("elemental_bruiser", 9, 10, None, "cs_cracked_rune_golem", "bruiser", "arcane",
                             ["Rune Fist", "Cracking Slam", "Rune-Burnt"]),
    "Arc Orb":              ("elemental_caster", 8, 9, None, "cs_arc_orb", "caster", "arcane",
                             ["Arc", "Overload", "Charged Air"]),
    "Shard Drone":          ("elemental_caster", 9, 10, None, "cs_crystal_drone", "caster", "arcane",
                             ["Shard Dart", "Burst of Glass", "Glass in the Wound"]),
    # ---- the Boneshelf's dead
    "Rift Jackal Packleader": ("beast_fast", 9, 10, None, "cs_rift_jackal_alpha", "beast", "physical",
                               ["Packleader's Bite", "Rallying Howl", "Hamstrung"]),
    "Mourning Spectre":     ("undead_caster", 9, 10, None, "cs_mourning_spectre", "caster", "shadow",
                             ["Mourning Touch", "Keening", "Grieving Chill"]),
    "Grave Matron":         ("undead_caster", 10, 10, None, "cs_ring_matron", "caster", "frost",
                             ["Grave Cold", "Lament", "Frost of the Barrow"]),
    "Vapour Haunt":         ("undead_caster", 9, 10, None, "cs_vapour_haunt", "caster", "frost",
                             ["Cold Breath", "Freezing Mist", "Hollow Chill"]),
    # ---- the things from below
    "Gnawer Scout":         ("beast_fast", 9, 10, None, "cs_gnawer_scout", "beast", "physical",
                             ["Gnawing Bite", "Skitter Strike", "Chewed"]),
    "Chain Crawler":        ("beast_fast", 10, 11, None, "cs_chain_crawler", "beast", "frost",
                             ["Cold Claw", "Up the Chain", "Frostbitten"]),
    "Mist Prowler":         ("beast_large", 10, 11, None, "cs_mist_prowler", "bruiser", "frost",
                             ["Fog Maw", "Rolling Fog", "Chilled Through"]),
    "Tether Gnawer":        ("beast_fast", 10, 11, None, "cs_tether_gnawer", "beast", "physical",
                             ["Gnash", "Chewing Frenzy", "Gnawed to the Bone"]),
    "Cloud Lurker":         ("beast_large", 10, 11, None, "cs_cloud_lurker", "warrior", "frost",
                             ["Shell Snap", "Undercloud Grab", "Hard Shell"]),
    # ---- the rares
    "The Bridge-Breaker":   ("elemental_bruiser", 8, 8, 1.8, "cs_rare_bridge_breaker", "rare", "physical",
                             ["Span-Splitter", "Crumbling Stomp", "Pinned Under Stone", "Breaking Fury"]),
    "Mother Thunderbeak":   ("beast_large", 9, 9, 1.8, "cs_rare_mother_thunderbeak", "rare", "nature",
                             ["Thunderclap Talons", "Storm Shriek", "Struck Down", "Storm Fury"]),
    "The Sundered Warden":  ("humanoid_warrior", 10, 10, 1.8, "cs_rare_sundered_warden", "rare", "arcane",
                             ["Sundered Blade", "Failing Sweep", "Held in Place", "Last Orders"]),
    "Chainsnapper":         ("beast_fast", 11, 11, 1.8, "cs_rare_chainsnapper", "rare", "physical",
                             ["Snapping Jaws", "Through the Links", "Dragged Down", "Gnawing Frenzy"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the Severed Vein: trash rolls from its own table, the boss is pinned by tools/handbuilt_caelora_reaches_caves.py
CAVE_ROSTER = {
    "Vein Gnawer":          ("beast_fast", 8, 9, None, "cs_gnawer_drone", "beast", "physical",
                             ["Crystal Bite", "Chewing Swarm", "Splintered"]),
    "Vein Burrower":        ("beast_large", 8, 9, None, "cs_vein_burrower", "bruiser", "physical",
                             ["Burrowing Claw", "Bore Through", "Undermined"]),
    "Splinter Shard":       ("elemental_caster", 8, 9, None, "cs_splinter_shard", "caster", "arcane",
                             ["Splinter Bolt", "Shard Spray", "Glittering Wound"]),
    "The Root-Gnawer":      ("beast_large", 9, 9, 2.3, "cs_boss_root_gnawer", "boss", "physical",
                             ["Crushing Mandibles", "Gnaw the Root", "Rock Falls", "Crystal Splinters"]),
}
CAVE_BOSSES = {n for n, r in CAVE_ROSTER.items() if r[3]}

#: the Hanging Deep: name -> (template, lo, hi, boss multiplier or None, sprite)
DEEP_ROSTER = {
    "Veyl Salvager":        ("humanoid_warrior", 10, 10, None, "cs_veyl_salvager"),
    "Salvage Bruiser":      ("humanoid_warrior", 10, 11, None, "cs_salvage_brute"),
    "Salvage Lookout":      ("humanoid_rogue", 10, 10, None, "cs_salvage_lookout"),
    "Galewing Fledgling":   ("beast_large", 10, 11, None, "cs_roc_chick"),
    "Storm Harpy":          ("beast_fast", 10, 11, None, "cs_storm_harpy"),
    "Squall Imp":           ("elemental_caster", 10, 11, None, "cs_storm_imp"),
    "Anchor Golem":         ("elemental_bruiser", 11, 11, None, "cs_anchor_golem"),
    "Anchor Tender":        ("elemental_caster", 11, 11, None, "cs_anchor_tender"),
    "Gnawer Drone":         ("beast_fast", 11, 12, None, "cs_gnawer_drone"),
    "Gnawer Spitter":       ("beast_fast", 11, 12, None, "cs_gnawer_spitter"),
    "Gnawer Burrower":      ("beast_large", 12, 12, None, "cs_gnawer_burrower"),
    "Cloudborn Shade":      ("undead_caster", 12, 12, None, "cs_cloudborn_shade"),
    "Foreman Corvin Ash":   ("humanoid_warrior", 10, 10, 2.5, "cs_boss_corvin_ash"),
    "Old Galewing":         ("beast_large", 11, 11, 2.5, "cs_boss_old_galewing"),
    "The Anchor-Warden":    ("elemental_bruiser", 11, 11, 2.5, "cs_boss_anchor_warden"),
    "Brood-Mother Skarn":   ("beast_large", 12, 12, 2.5, "cs_boss_brood_mother_skarn"),
    "The Underjaw":         ("beast_large", 12, 12, 2.8, "cs_boss_underjaw"),
}
DEEP_BOSSES = [n for n, r in DEEP_ROSTER.items() if r[3]]
DEEP_TRASH = [n for n, r in DEEP_ROSTER.items() if not r[3]]
FINAL = "The Underjaw"

ALL = {**ROSTER, **CAVE_ROSTER}


def sprite(name):
    if name in DEEP_ROSTER:
        return DEEP_ROSTER[name][4]
    return ALL[name][4]


RULES_START = "    # THE SHATTERED REACHES (generated by tools/build_shattered_reaches_content.py; do not edit by hand)\n"
RULES_END = "    # END THE SHATTERED REACHES\n"


def write_sprite_rules():
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    names = list(ALL) + list(DEEP_ROSTER)
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in names) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = "    # THE WHITE EXPANSE (generated by tools/build_white_expanse_content.py; do not edit by hand)\n"
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


def kit(name):
    template, lo, hi, mult, _s, shape, school, names = ALL[name]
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
        return [dmg(names[0], b, school=s), dmg(names[1], int(b * 1.25), cooldown=4, school=s),
                dmg(names[3], int(b * 0.7), cooldown=5, school=s, is_aoe=True),
                stun(names[2], int(b * 0.9), cooldown=6, school=s),
                dot(f"{names[1]}, Lingering", int(b * 0.35), 5, 4, school=s, dispel_type=dispel),
                dict(name="Last Stand", kind="buff", amount=0, cooldown=99, mana_cost=0, school=s, duration=30,
                     self_only=True, hp_below=0.3, stat_mods={"attack_power": int(b * 0.3)})]
    return [dmg(names[0], b, school=s), dmg(names[1], int(b * 0.8), cooldown=4, school=s, is_aoe=True),
            stun(names[2], int(b * 0.8), cooldown=5, school=s), enrage(names[3], int(b * 0.15), s)]


# ------------------------------------------------------------------------------------------- the dungeon's kits
def phase(name, level, school="physical", hp=0.35, pct=40):
    return dict(name=name, kind="buff", amount=0, cooldown=99, mana_cost=0, school=school, duration=30,
                self_only=True, hp_below=hp, stat_mods={"attack_power": int(B(level) * pct / 100)})


def last_gasp(name, level, school="physical", mult=1.6):
    return dict(dmg(name, int(B(level) * mult), cooldown=99, school=school, is_aoe=True), hp_below=0.3)


def summon(name, creature, cooldown, max_alive, max_casts):
    return dict(name=name, kind="summon", amount=0, cooldown=cooldown, mana_cost=0,
                summon={"name": creature, "template": DEEP_ROSTER[creature][0], "kit": kit_slug(creature),
                        "count": 1, "level_offset": -1, "max_alive": max_alive, "max_casts": max_casts})


def boss_kit(level, school, basic, second, heavy, spread, mechanic, phase_name, *, signature, extra=()):
    """Every boss carries something dangerous (Kyle, 16 Nov 2026: "make sure bosses are not just debuffing")."""
    b = B(level)
    kit_ = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
            dmg(heavy, int(b * 1.3), cooldown=4, school=school),
            dmg(spread, int(b * 0.68), cooldown=5, school=school, is_aoe=True)]
    if mechanic:
        kit_.append(mechanic)
    kit_.extend(extra)
    kit_.extend(signature)
    kit_.append(phase(phase_name, level, school))
    return kit_


def deep_kits():
    k = {}
    t = T
    k["Veyl Salvager"] = [dmg("Pry Bar", t(10)), dmg("Grab the Goods", int(t(10) * 0.86), cooldown=3),
                          dot("Rusty Cut", int(t(10) * 0.24), 4, 3)]
    k["Salvage Bruiser"] = [dmg("Sledge", t(11) + 4), dmg("Sweep the Floor", int(t(11) * 0.64), cooldown=5,
                                                          is_aoe=True),
                            debuff("Knocked Flat", 5, 2, {"dodge_rating": -26})]
    k["Salvage Lookout"] = [dmg("Thrown Knife", t(10)), dmg("Low Blow", int(t(10) * 1.1), cooldown=4),
                            dot("Dirty Blade", int(t(10) * 0.24), 4, 3, school="nature", dispel_type="poison")]
    k["Galewing Fledgling"] = [dmg("Hooked Beak", t(11) + 4),
                               dmg("Thrashing Wings", int(t(11) * 0.64), cooldown=5, school="nature", is_aoe=True),
                               debuff("Winded", 5, 2, {"dodge_rating": -26})]
    k["Storm Harpy"] = [dmg("Storm Talons", t(11), school="nature"),
                        dmg("Lightning Dive", int(t(11) * 0.86), cooldown=3, school="nature"),
                        dot("Static Wound", int(t(11) * 0.24), 4, 3, school="nature", dispel_type="magic")]
    k["Squall Imp"] = [dmg("Squall Bolt", t(11), school="nature"),
                       dmg("Squall", int(t(11) * 0.64), cooldown=5, school="nature", is_aoe=True),
                       dot("Soaked and Shocked", int(t(11) * 0.24), 4, 3, school="nature", dispel_type="magic")]
    k["Anchor Golem"] = [dmg("Anchor Fist", t(11) + 6), dmg("Grinding Slam", int(t(11) * 0.64), cooldown=5,
                                                            is_aoe=True),
                         stun_hit("Pinned", int(t(11) * 0.6), cooldown=6)]
    k["Anchor Tender"] = [dmg("Mending Arc", t(11), school="arcane"), heal("Patch the Golem", int(t(11) * 1.4)),
                          debuff("Static Field", 5, 3, {"haste": -15}, school="arcane")]
    k["Gnawer Drone"] = [dmg("Gnaw", t(12)), dmg("Swarming Bite", int(t(12) * 0.86), cooldown=3),
                         dot("Chewed Open", int(t(12) * 0.24), 4, 3)]
    k["Gnawer Spitter"] = [dmg("Corroding Spit", t(12), school="nature"),
                           dmg("Spray", int(t(12) * 0.64), cooldown=5, school="nature", is_aoe=True),
                           dot("Eaten Away", int(t(12) * 0.24), 4, 3, school="nature", dispel_type="poison")]
    k["Gnawer Burrower"] = [dmg("Burrowing Jaws", t(12) + 6),
                            dmg("Up Through the Floor", int(t(12) * 0.64), cooldown=5, is_aoe=True),
                            stun_hit("Dragged Under", int(t(12) * 0.6), cooldown=6)]
    k["Cloudborn Shade"] = [dmg("Cold from Below", t(12), school="frost"),
                            dmg("Cloudfall", int(t(12) * 0.64), cooldown=5, school="frost", is_aoe=True),
                            dot("Numbing Fog", int(t(12) * 0.24), 4, 3, school="frost", dispel_type="magic")]
    # ---- the bosses
    k["Foreman Corvin Ash"] = boss_kit(          # the salvagers' boss: calls his crew, and the crowbar's for you
        10, "physical", "Foreman's Sledge", "Crowbar to the Ribs", "Wrecking Blow", "Clear the Site",
        summon("Lads, Over Here", "Veyl Salvager", 4, 2, 4), "Nothing Left to Lose",
        signature=[hit_with("Hamstring the Competition", int(B(10) * 0.7), {"haste": -20}, 3, cooldown=5),
                   last_gasp("Bring the Roof Down", 10)])
    k["Old Galewing"] = boss_kit(                # the roc in the bell tower: storms, and her fledglings
        11, "nature", "Thunder Beak", "Raking Talons", "Stoop from the Bell", "Gale of Wings",
        summon("Feed the Brood", "Galewing Fledgling", 4, 2, 4), "The Storm in Her",
        signature=[stun_hit("Thunderclap", int(B(11) * 0.6), cooldown=6, school="nature"),
                   dmg("Lightning on the Bell", int(B(11) * 1.1), cooldown=6, school="nature", is_aoe=True)])
    k["The Anchor-Warden"] = boss_kit(           # the anchor's keeper, still keeping it: shields up, then the chain
        11, "arcane", "Warden's Maul", "Anchor Strike", "Chain Lash", "Pulse of the Anchor",
        shell("Warding Plates", 6, 3, int(B(11) * 1.2), school="arcane"), "Hold Fast",
        extra=[summon("Tenders, Repair", "Anchor Tender", 5, 2, 4)],
        signature=[dmg("The Anchor Holds", int(B(11) * 1.9), cooldown=5, school="arcane")])
    k["Brood-Mother Skarn"] = boss_kit(          # the Gnawers' brood-mother: the brood, and the bite that eats you
        12, "physical", "Mandibles", "Brood Bite", "Crushing Jaws", "Brood Swarm",
        summon("The Brood Wakes", "Gnawer Drone", 4, 3, 6), "Mother of the Brood",
        extra=[heal("Feed on the Crystal", int(B(12) * 1.1), cooldown=6, school="nature")],
        signature=[dot("Eaten Alive", int(B(12) * 0.5), 5, 4, school="nature", dispel_type="poison"),
                   dmg("Chewing Frenzy", int(B(12) * 1.1), cooldown=6, is_aoe=True)])
    k[FINAL] = boss_kit(                         # the thing from below with hold of the anchor, pulling Veyl down
        12, "frost", "Underjaw Bite", "Grip from Below", "Pull Them Under", "Cold of the Deep Cloud",
        stun_hit("Dragged to the Edge", int(B(12) * 0.7), cooldown=6, school="frost"), "It Lets Go of the Anchor",
        extra=[summon("They Climb Up", "Gnawer Burrower", 4, 2, 5),
               hit_with("Frozen Fog", int(B(12) * 0.7), {"haste": -15, "healing_power": -30}, 3, school="frost",
                        cooldown=5)],
        signature=[dmg("The Undercloud Opens", int(B(12) * 2.0), cooldown=6, school="frost"),
                   last_gasp("Veyl Lurches", 12, "physical", mult=1.7)])
    return k


TABLES = {
    SR: {
        "open_zone": {"Rift Jackal": 3, "Spanfall Harpy": 2, "Gale Sprite": 1},
        "subzones": {
            "The Spanfall": {"Spanfall Harpy": 5, "Gale Sprite": 4, "Rift Jackal": 3},
            "The Holdfast": {"Rift Jackal": 5, "Looting Deserter": 4, "Gale Sprite": 2},
            "The Fallen Quarter": {"Lowmere Looter": 5, "Salvage Thug": 4, "Lowmere Rubblekin": 3, "Ruin Shade": 2,
                                   "The Bridge-Breaker": 0},
            "The Stormreach": {"Storm Roc": 4, "Stormreach Harpy": 5, "Spark Imp": 4, "Mother Thunderbeak": 0},
            "The Pylon Fields": {"Pylon Sentinel": 5, "Cracked Rune Golem": 3, "Arc Orb": 4, "Shard Drone": 3,
                                 "The Sundered Warden": 0},
            "The Boneshelf": {"Rift Jackal Packleader": 4, "Mourning Spectre": 5, "Grave Matron": 2,
                              "Vapour Haunt": 3},
            "The Chainwalk": {"Gnawer Scout": 5, "Chain Crawler": 4, "Mist Prowler": 3, "Chainsnapper": 0},
            "The Tether": {"Tether Gnawer": 5, "Cloud Lurker": 4, "Chain Crawler": 2},
            "The Longspan": {"Tether Gnawer": 3, "Stormreach Harpy": 3},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "The Bridge-Breaker": [
        ("Span-Splitter Maul", "two_hand", "of Strength", ("w", "mace_2h"), "str_physical"),
        ("Mortar-Caked Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Keystone Pendant", "neck", "of Intellect", None, "int_caster"),
        ("Lowmere Rubble Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Mother Thunderbeak": [
        ("Thunderbeak's Talon", "main_hand", "of the Tiger", ("w", "fist_weapon"), "agi_physical"),
        ("Stormfeather Mantle", "shoulder", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Charged Plume Wand", "ranged", "of Intellect", ("w", "wand"), "int_caster"),
        ("Shriek-Scarred Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "The Sundered Warden": [
        ("Sundered Warden's Blade", "main_hand", "of the Bear", ("w", "sword_1h"), "str_physical"),
        ("Failing-Core Bulwark", "off_hand", "of Stamina", ("w", "shield"), "str_physical"),
        ("Pylon-Light Circlet", "head", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Rune-Etched Bracers", "wrist", "of Intellect", ("a", "cloth"), "int_caster")],
    "Chainsnapper": [
        ("Chain-Link Cord", "waist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Snapped Link Ring", "ring", "of the Owl", None, "spi_healer"),
        ("Gnawed-Haft Spear", "two_hand", "of Agility", ("w", "polearm"), "agi_physical"),
        ("Undercloud Cloak", "back", "of Intellect", None, "int_caster")],
}
CAVE_POOLS = {
    "The Root-Gnawer": [
        ("Root-Gnawer's Mandible", "main_hand", "of Agility", ("w", "dagger"), "agi_physical"),
        ("Vein-Crystal Staff", "two_hand", "of Intellect", ("w", "staff"), "int_caster"),
        ("Bore-Scraped Legplates", "legs", "of the Bear", ("a", "plate"), "str_physical"),
        ("Splinterweave Robe", "chest", "of the Owl", ("a", "cloth"), "spi_healer")],
}
DEEP_POOLS = {
    "Foreman Corvin Ash": [
        ("Foreman's Wrecking Sledge", "two_hand", "of the Bear", ("w", "mace_2h"), "str_physical"),
        ("Salvager's Hard Hat", "head", "of Stamina", ("a", "plate"), "str_physical"),
        ("Crew-Boss Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Ash's Ledger", "off_hand", "of Intellect", ("w", "tome"), "int_caster")],
    "Old Galewing": [
        ("Galewing Pinion Bow", "ranged", "of Agility", ("w", "bow"), "agi_physical"),
        ("Bell-Tower Feather Cloak", "back", "of the Owl", None, "spi_healer"),
        ("Galewing Crest Coif", "head", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Thunderbeak Totem", "off_hand", "of the Prophet", ("w", "totem"), "spi_healer")],
    "The Anchor-Warden": [
        ("Anchor-Warden's Plate", "chest", "of the Bear", ("a", "plate"), "str_physical"),
        ("Chain-Lash Flail", "main_hand", "of the Gorilla", ("w", "mace_1h"), "str_int_hybrid"),
        ("Warding Crystal Orb", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Keeper's Linked Belt", "waist", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
    "Brood-Mother Skarn": [
        ("Brood-Chitin Shoulders", "shoulder", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Skarn's Gnawing Fang", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Eggshell Wraps", "wrist", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Vein-Crystal Signet", "ring", "of the Sorcerer", None, "int_caster")],
    FINAL: [
        ("Underjaw Greatfang", "two_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Deep-Cloud Shroud", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Veyl's Last Anchor-Shard", "neck", "of the Physician", None, "spi_healer"),
        ("Grip-of-the-Below Gauntlets", "hands", "of the Hunt", ("a", "mail"), "agi_physical")],
}

#: gathering at 6-11: copper and rough iron, the start herbs and the next (as tools/retable_gathering_nodes fits them)
NODES = {
    "shattered_reaches": {"slots": 16, "active_percent": 0.5, "table": {
        "herb_silverleaf": 2, "herb_earthroot": 2, "herb_mageroyal": 3, "ore_copper": 3, "wood_ashwood": 2,
        "wood_oakheart_stump": 1, "herb_dewgrass": 3, "ore_rough_iron": 2}},
}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    bad = []
    from tools import handbuilt_caelora_shattered_reaches as M
    declared = {s[0] for s in M.SUBZONES}
    if set(TABLES[SR]["subzones"]) != declared:
        bad.append(f"subzones disagree with the map: {sorted(set(TABLES[SR]['subzones']) ^ declared)}")
    named = set(TABLES[SR]["open_zone"])
    for s in TABLES[SR]["subzones"].values():
        named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_reaches_caves as RC
    RC.build_vein_full()
    if set(RC.VEIN_BOSSES) != CAVE_BOSSES:
        bad.append(f"the Vein's boss differs: map {sorted(RC.VEIN_BOSSES)}, roster {sorted(CAVE_BOSSES)}")
    RC.build_deep()
    if set(RC.BOSSES) != set(DEEP_BOSSES):
        bad.append(f"the Deep's bosses differ: map {sorted(RC.BOSSES)}, roster {sorted(DEEP_BOSSES)}")
    on_map = {m for p in RC._trash() for (_x, _y, m, _l) in p}
    if on_map - set(DEEP_TRASH):
        bad.append(f"trash on the Deep's map with no roster entry: {sorted(on_map - set(DEEP_TRASH))}")
    if set(DEEP_POOLS) != set(DEEP_BOSSES) or set(CAVE_POOLS) != CAVE_BOSSES:
        bad.append("boss pools and bosses differ")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name in list(ALL) + list(DEEP_ROSTER):
        lo, hi = (DEEP_ROSTER[name][1:3] if name in DEEP_ROSTER else ALL[name][1:3])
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
    for name in list(ALL) + list(DEEP_ROSTER):
        tpl = DEEP_ROSTER[name][0] if name in DEEP_ROSTER else ALL[name][0]
        if CS.sprite_for(name, tpl) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, tpl)}, not {sprite(name)}")
    return bad


def _write(path, data, raw):
    indent, newline = _detect_format(json.loads(raw), raw)
    path.write_text(json.dumps(data, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "sri_")
    cave_loot, crows = build_loot(CAVE_POOLS, CAVE_ROSTER, 2, "svb_")
    deep_loot, drows = build_loot(DEEP_POOLS, DEEP_ROSTER, 3, "hdl_")
    bad = check({**rare_loot, **cave_loot, **deep_loot}) + loot_audit(rows + crows + drows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ALL) + len(DEEP_ROSTER)} creatures")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in list(ALL.items()) + list(DEEP_ROSTER.items()):
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    kits = {kit_slug(n): kit(n) for n in ALL}
    kits.update({kit_slug(n): v for n, v in deep_kits().items()})
    merge_json(KITS, "kits", kits, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: {"name": s, "creatures": dict(c)} for s, c in table["subzones"].items()}
        entry["caves"] = {}
    caves = enc["zones"][SR]["caves"]
    caves[VEIN] = {"name": VEIN, "creatures": {n: (0 if r[3] else 4) for n, r in CAVE_ROSTER.items()}}
    caves[DEEP] = {"name": DEEP, "creatures": {n: (0 if r[3] else 4) for n, r in DEEP_ROSTER.items()}}
    _write(ENCOUNTERS, enc, raw)

    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    _write(LEVELS, lv, raw)

    raw = FACTIONS.read_text(encoding="utf-8")
    fd = json.loads(raw)
    rep = fd["factions"]["aetherians"]["dungeon_rep"]
    if DEEP not in rep["dungeons"]:
        rep["dungeons"].append(DEEP)
    _write(FACTIONS, fd, raw)

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    nodes = json.loads(json.dumps(NODES))
    nodes["shattered_reaches"]["fishing"] = fishing(6, 11)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path, loot, note in (
            (RARE_LOOT, rare_loot, "The Shattered Reaches' open-world rares (6-11). ONE item per kill from the rare's "
                                   "four; item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Severed Vein (8-9). ONE item per kill from the boss's four; "
                                   "item_level = boss level + 2."),
            (DEEP_LOOT, deep_loot, "Boss loot for the Hanging Deep (10-12), the Shattered Reaches' dungeon. ONE item "
                                   "per kill from the boss's four; item_level = boss level + 3.")):
        out = {"_notes": note + " Hand-authored in tools/build_shattered_reaches_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(CAVE_ROSTER)} in the Vein, "
          f"{len(DEEP_ROSTER)} in the Hanging Deep ({len(DEEP_BOSSES)} bosses); "
          f"{len(rows) + len(crows) + len(drows)} items; gathering and fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
