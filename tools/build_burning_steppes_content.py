#!/usr/bin/env python3
"""The Burning Steppes' creatures: the open world of the three maps, their rares and rare loot, the three caves and
their bosses and boss loot, encounter tables, zone levels and gathering. Idempotent.

    PYTHONPATH=. python3 tools/build_burning_steppes_content.py

claude/badlands_gorge_steppes_brief.md. Kyle, 8 Dec 2026: the Burning Steppes are 51-60, "at least one portion being
more of a 58-60", and every subzone keeps to its own narrow band ("ensure that subzones restrict levels"; checked
below, not assumed). The graft is a real steppe; the twist is the sea of grass that's always burning. In the East
Steppes: wolves and vultures in the grass, grassfire elementals, the Dreadmaul ogres at their rock and their altar, and
the first Blackrock outriders on the ridge road. In the West: the burn line, the black dragonflight's spawn and whelps,
the woken dead of the kurgans, and the Blackrock warcamp. On the Scorch: the black glass, the dragonflight hunting,
and the Blackrock stronghold at the mountain's foot.

SPRITES are the game's own (the cave bosses borrow until their sheet).

THE NUMBERS. Trash basic 4L - 10. A boss's or rare's basic follows the Searing Gorge's curve (a level and a half a
level from 47), so at 60 it sits under Winterspring's and Deadwind's. Cave bosses at multiplier 2.4 on the way through
and 2.2 optional, rares at 1.8.

LOOT. Rares: one item a kill from four, item level = the rare's level + 3. Cave bosses: four each, item level = the
boss's level + 2.

GATHERING: sungrass, purple lotus, golden sansam, dreamfoil, firebloom in the burn; mithril, truesilver and thorium
(no post-game ore, even on the Scorch); marsh willow by the river, emberwood where it burned; salmon and snapper in the
river.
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
from tools import handbuilt_burning_steppes_caves as BC  # noqa: E402

RARE_LOOT = ROOT / "data/loot/burning_steppes_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/burning_steppes_caves_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
EAST, WEST, SCORCH = "The East Steppes", "The West Steppes", "The Scorch"
OPEN = (EAST, WEST, SCORCH)
DEN, KUR, CLU = BC.DEN, BC.KURGAN, BC.CLUTCH
CAVE_LEVELS = {DEN: [53, 54], KUR: [56, 57], CLU: [59, 60]}


def T(level):
    return 4 * level - 10


def B(level):
    return int(303 + 4 * (min(level, 47) - 37) + 1.5 * max(0, level - 47))


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
#: where is EAST, WEST, SCORCH or a cave
ROSTER = {
    # ================================================================ the East Steppes (51-54)
    "Steppe Wolf":            ("beast_fast", 51, 52, None, "worg_3", "beast", "physical",
                               ["Bite", "Hamstring", "Torn Flank"], EAST),
    "Steppe Ash Vulture":            ("beast_fast", 51, 52, None, "vulture_3", "beast", "physical",
                               ["Peck", "Diving Rake", "Carrion Rot"], EAST),
    "Grassfire Elemental":    ("elemental_caster", 52, 53, None, "elemental_fire_1", "caster", "fire",
                               ["Grassfire Bolt", "Flash Fire", "Burning Stalks"], EAST),
    "Kopje Basilisk":         ("beast_large", 52, 53, None, "basilisk", "beast", "nature",
                               ["Bite", "Crystal Gaze", "Stone Rot"], EAST),
    "Granite Elemental":      ("elemental_bruiser", 52, 53, None, "golem_stone_2", "bruiser", "physical",
                               ["Granite Fist", "Rock Slide", "Grinding Weight"], EAST),
    "Camp-Raiding Whelp":     ("beast_fast", 51, 52, None, "black_whelp", "beast", "fire",
                               ["Bite", "Spit Fire", "Singed"], EAST),
    "Smoke-Choked Wraith":           ("elemental_caster", 52, 53, None, "st_ash_elemental", "caster", "fire",
                               ["Ash Bolt", "Choking Smoke", "Smoke in the Lungs"], EAST),
    "Dreadmaul Brute":        ("humanoid_warrior", 52, 54, None, "ogre_1", "warrior", "physical",
                               ["Club", "Smash", "Thick Hide"], EAST),
    "Dreadmaul Mauler":       ("humanoid_warrior", 53, 54, None, "ogre_2", "warrior", "physical",
                               ["Maul", "Overhead Smash", "Ogre Skin"], EAST),
    "Dreadmaul Warhound":     ("beast_fast", 52, 53, None, "worg_4", "beast", "physical",
                               ["Bite", "Pounce", "Mauled"], EAST),
    "Altar Stormcaller":      ("humanoid_caster", 53, 54, None, "ogre_2", "caster", "nature",
                               ["Lightning Bolt", "Chain Lightning", "Static Charge"], EAST),
    "Bound Storm Spirit":     ("elemental_caster", 53, 54, None, "wt_storm_wisp", "caster", "nature",
                               ["Storm Bolt", "Thunderclap", "Crackling"], EAST),
    "Ridge Outrunner":    ("humanoid_rogue", 53, 54, None, "br_outrunner", "beast", "physical",
                               ["Axe Throw", "Running Slash", "Bleeding"], EAST),
    "Ridge Worg Rider":       ("humanoid_warrior", 53, 54, None, "br_worg_rider", "warrior", "physical",
                               ["Lance", "Ride Down", "Worg Hide"], EAST),
    # ---- the East's rares
    "Old Greymane":           ("beast_fast", 52, 52, 1.8, "worg_6", "rare", "physical",
                               ["Greymane's Jaws", "Run Down", "Torn to the Bone", "Leader of the Pack"], EAST),
    "Volchan":                ("elemental_caster", 53, 53, 1.8, "elemental_fire_3", "rare", "fire",
                               ["Volchan's Flame", "Wildfire", "Caught in the Burn", "Fanned Higher"], EAST),
    "Gorgon'och":             ("humanoid_warrior", 54, 54, 1.8, "ogre_2", "rare", "physical",
                               ["Gorgon'och's Club", "Ground Slam", "Flattened", "Ogre Fury"], EAST),
    # ================================================================ the West Steppes (54-57)
    "Golden Edge Wolf":       ("beast_fast", 54, 55, None, "worg_5", "beast", "physical",
                               ["Bite", "Hamstring", "Torn Flank"], WEST),
    "Grassland Kite":         ("beast_fast", 54, 55, None, "st_bald_eagle", "beast", "physical",
                               ["Talons", "Stoop", "Raked"], WEST),
    "Burn Line Whelp":        ("beast_fast", 54, 55, None, "black_whelp", "beast", "fire",
                               ["Bite", "Spit Fire", "Singed"], WEST),
    "Burning Grass Elemental": ("elemental_bruiser", 55, 56, None, "elemental_fire_2", "bruiser", "fire",
                               ["Burning Fist", "Firestorm", "Seared"], WEST),
    "Black Dragonspawn Burner": ("humanoid_warrior", 55, 56, None, "black_dragonspawn", "warrior", "fire",
                               ["Burner's Blade", "Fire Breath", "Dragonscale"], WEST),
    "Burn Line Wraith":             ("elemental_caster", 55, 56, None, "cs_vapour_wraith", "caster", "fire",
                               ["Ash Bolt", "Choking Cloud", "Ash in the Lungs"], WEST),
    "Kurgan Wight":           ("humanoid_warrior", 55, 57, None, "revenant_1", "warrior", "shadow",
                               ["Grave Blade", "Barrow Chill", "Gilded Mail"], WEST),
    "Kurgan Archer":          ("humanoid_ranged", 55, 56, None, "skeleton_archer", "warrior", "physical",
                               ["Bone Arrow", "Volley", "Old Bones"], WEST),
    "Kurgan Barrow-Shade":           ("elemental_caster", 56, 57, None, "ps_barrow_shade", "caster", "shadow",
                               ["Shadow Bolt", "Wail", "Grave Cold"], WEST),
    "Black Grass Hound":           ("beast_fast", 56, 57, None, "felhound_2", "beast", "fire",
                               ["Burning Bite", "Pounce", "Smoulder"], WEST),
    "Warcamp Grunt":          ("humanoid_warrior", 56, 57, None, "br_grunt", "warrior", "physical",
                               ["Axe Chop", "Shield Bash", "Blackrock Guard"], WEST),
    "Warcamp Warcaller":      ("humanoid_warrior", 56, 57, None, "br_warcaller", "warrior", "physical",
                               ["War Axe", "Rallying Shout", "Battle Fury"], WEST),
    "Warcamp Warlock":        ("humanoid_caster", 56, 57, None, "br_warlock", "caster", "shadow",
                               ["Shadow Bolt", "Rain of Fire", "Curse of Agony"], WEST),
    # ---- the West's rares
    "Khan of Wolves":         ("beast_fast", 55, 55, 1.8, "worg_1", "rare", "physical",
                               ["The Khan's Jaws", "Call the Pack", "Dragged Down", "First of the Pack"], WEST),
    "Smokeveil":              ("elemental_caster", 56, 56, 1.8, "elemental_fire_4", "rare", "fire",
                               ["Smokeveil's Flame", "Wall of Smoke", "Blinded by Ash", "Flare Up"], WEST),
    "Unegen the Grave-Shaman": ("humanoid_caster", 57, 57, 1.8, "revenant_2", "rare", "shadow",
                               ["Unegen's Curse", "Drum of the Dead", "Grave-Bound", "The Ancestors Answer"], WEST),
    # ================================================================ the Scorch (58-60)
    "Glasshide Crawler":      ("beast_large", 58, 58, None, "sg_slag_crawler", "beast", "fire",
                               ["Pincer", "Glass Spit", "Cut to Ribbons"], SCORCH),
    "Scorch Hound":           ("beast_fast", 58, 59, None, "felhound_3", "beast", "fire",
                               ["Burning Bite", "Pounce", "Smoulder"], SCORCH),
    "Glass Golem":            ("elemental_bruiser", 58, 59, None, "sc_slagged_golem", "bruiser", "physical",
                               ["Glass Fist", "Shatter", "Glass Splinters"], SCORCH),
    "Scorch Flamewalker":     ("elemental_caster", 58, 59, None, "elemental_fire_3", "caster", "fire",
                               ["Flame Bolt", "Flame Wave", "Burning"], SCORCH),
    "Bone Field Vulture":     ("beast_fast", 58, 59, None, "vulture_2", "beast", "physical",
                               ["Peck", "Diving Rake", "Carrion Rot"], SCORCH),
    "Scorch Drake":           ("beast_large", 59, 60, None, "black_drake", "bruiser", "fire",
                               ["Drake Bite", "Fire Breath", "Wing Buffet"], SCORCH),
    "Dragonspawn Hunter":     ("humanoid_warrior", 59, 60, None, "black_dragonspawn", "warrior", "fire",
                               ["Hunter's Glaive", "Run Down", "Dragonscale"], SCORCH),
    "Dragonflight Flamecaller": ("humanoid_caster", 59, 60, None, "black_flamecaller", "caster", "fire",
                               ["Flamestrike", "Fire Nova", "Immolate"], SCORCH),
    "Brood Whelp":            ("beast_fast", 59, 60, None, "black_whelp", "beast", "fire",
                               ["Bite", "Spit Fire", "Singed"], SCORCH),
    "Stronghold Grunt":       ("humanoid_warrior", 59, 60, None, "br_grunt", "warrior", "physical",
                               ["Axe Chop", "Shield Bash", "Blackrock Guard"], SCORCH),
    "Stronghold Shadowcaster": ("humanoid_caster", 59, 60, None, "br_warlock", "caster", "shadow",
                               ["Shadow Bolt", "Shadowflame", "Curse of Weakness"], SCORCH),
    "Stronghold Warcaller":   ("humanoid_warrior", 59, 60, None, "br_warcaller", "warrior", "physical",
                               ["War Axe", "Rallying Shout", "Battle Fury"], SCORCH),
    # ---- the Scorch's rares
    "Cinderhide":             ("beast_large", 59, 59, 1.8, "black_drake", "rare", "fire",
                               ["Cinderhide's Bite", "Rain of Cinders", "Pinned to the Glass", "Molten Rage"], SCORCH),
    "The Glass Colossus":     ("elemental_bruiser", 60, 60, 1.8, "golem_stone_4", "rare", "physical",
                               ["Colossus Fist", "Glass Quake", "Shattered", "Reforged"], SCORCH),
    "Overlord Gorrok":        ("humanoid_warrior", 60, 60, 1.8, "br_overlord", "rare", "physical",
                               ["Gorrok's Axe", "Whirlwind", "Broken Shield", "Blackrock Pride"], SCORCH),
    # ================================================================ the Dreadmaul Den (53-54)
    "Den Brute":              ("humanoid_warrior", 53, 54, None, "ogre_1", "warrior", "physical",
                               ["Club", "Smash", "Thick Hide"], DEN),
    "Den Mauler":             ("humanoid_warrior", 53, 54, None, "ogre_2", "warrior", "physical",
                               ["Maul", "Overhead Smash", "Ogre Skin"], DEN),
    "Den Warhound":           ("beast_fast", 53, 54, None, "worg_4", "beast", "physical",
                               ["Bite", "Pounce", "Mauled"], DEN),
    "Old Spit":               ("humanoid_warrior", 53, 53, 2.2, "dw_ogre_brute", "boss", "fire", [], DEN),
    "Stormcaller Mok'gash":   ("humanoid_caster", 53, 53, 2.2, "dw_two_faced_ogre", "boss", "nature", [], DEN),
    "Warlord Krull Dreadmaul": ("humanoid_warrior", 54, 54, 2.4, "dw_leaking_ogre", "boss", "physical", [], DEN),
    # ================================================================ the Kurgan (56-57)
    "Kurgan Bone-Guard":      ("humanoid_warrior", 56, 57, None, "skeleton_warrior_1", "warrior", "physical",
                               ["Bronze Blade", "Shield Rush", "Old Bones"], KUR),
    "Kurgan Shade":           ("elemental_caster", 56, 57, None, "wraith_2", "caster", "shadow",
                               ["Shadow Bolt", "Wail", "Grave Cold"], KUR),
    "Barrow Horseman":        ("humanoid_warrior", 56, 57, None, "pl_skeletal_warhorse", "warrior", "physical",
                               ["Lance", "Ride Down", "Gilded Mail"], KUR),
    "The Balbal Warden":      ("elemental_bruiser", 56, 56, 2.2, "golem_stone_3", "boss", "physical", [], KUR),
    "The Horse Queen":        ("beast_large", 56, 56, 2.2, "qg_boneknit_kodo", "boss", "shadow", [], KUR),
    "Tarqitai, the Gilded Rider": ("humanoid_warrior", 57, 57, 2.4, "vz_boss_revenant", "boss", "shadow", [], KUR),
    # ================================================================ the Ember Clutch (59-60)
    "Brood-Cell Whelp":           ("beast_fast", 59, 60, None, "black_whelp", "beast", "fire",
                               ["Bite", "Spit Fire", "Singed"], CLU),
    "Clutch Guardian":        ("humanoid_warrior", 59, 60, None, "black_dragonspawn", "warrior", "fire",
                               ["Guardian's Glaive", "Fire Breath", "Dragonscale"], CLU),
    "Egg-Tender Flamecaller": ("humanoid_caster", 59, 60, None, "black_flamecaller", "caster", "fire",
                               ["Flamestrike", "Warm the Eggs", "Immolate"], CLU),
    "Scaldmaw the Clutchkeeper": ("beast_large", 59, 59, 2.2, "black_drake", "boss", "fire", [], CLU),
    "The Ashwing Twins":      ("beast_large", 59, 59, 2.2, "red_drake_loose", "boss", "fire", [], CLU),
    "Vaelathra, Brood of the Scorch": ("beast_large", 60, 60, 2.4, "red_dragon_matriarch", "boss", "fire", [], CLU),
}
RARES = {n for n, r in ROSTER.items() if r[3] and r[8] in OPEN}
BOSSES = {n for n, r in ROSTER.items() if r[3] and r[8] in BC.CAVES}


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
    # ---- the Dreadmaul Den
    k["Old Spit"] = boss(53, "fire", "Cleaver", "Hot Fat", "Into the Pot", "Spit Roast",
                         [dmg("Ogre Appetite", int(B(53) * 1.8), cooldown=4),
                          dot("Scalded", int(B(53) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["Stormcaller Mok'gash"] = boss(53, "nature", "Lightning Bolt", "Chain Lightning", "Call the Storm", "Thunderclap",
                                     [dmg("The Altar Answers", int(B(53) * 1.8), cooldown=4, school="nature"),
                                      hit_with("Struck Dumb", int(B(53) * 0.6), {"haste": -20}, 4)])
    k["Warlord Krull Dreadmaul"] = boss(54, "physical", "Warlord's Club", "Skull Crack", "Ground Slam", "Whirling Club",
                                        [dmg("Dreadmaul Fury", int(B(54) * 1.0), cooldown=5, is_aoe=True),
                                         stun_hit("Flattened", int(B(54) * 1.1), 6)],
                                        extra=[heal("Eat Something", int(B(54) * 1.2), 6, school="physical")])
    # ---- the Kurgan
    k["The Balbal Warden"] = boss(56, "physical", "Stone Fist", "Stone Stare", "Toppled On", "Rockfall",
                                  [dmg("The Watch Never Ends", int(B(56) * 1.8), cooldown=4),
                                   hit_with("Turned to Stone", int(B(56) * 0.6), {"haste": -20}, 4)])
    k["The Horse Queen"] = boss(56, "shadow", "Trample", "Grave Whinny", "Rear and Strike", "Stampede of the Dead",
                                [dmg("Buried With Her Horses", int(B(56) * 1.8), cooldown=4, school="shadow"),
                                 dot("Hoof-Broken", int(B(56) * 0.5), 5, 4, school="shadow", dispel_type="curse")])
    k["Tarqitai, the Gilded Rider"] = boss(57, "shadow", "Gilded Sword", "Golden Lance", "Ride Them Down",
                                           "The Old Kings' Charge",
                                           [dmg("First of the Riders", int(B(57) * 1.0), cooldown=5, school="shadow",
                                                is_aoe=True),
                                            dot("Gold in the Wound", int(B(57) * 0.5), 5, 4, school="shadow",
                                                dispel_type="curse"),
                                            stun_hit("Trampled", int(B(57) * 1.1), 6)])
    # ---- the Ember Clutch
    k["Scaldmaw the Clutchkeeper"] = boss(59, "fire", "Bite", "Scalding Breath", "Tail Sweep", "Brood Fire",
                                          [dmg("Keep Away From the Eggs", int(B(59) * 1.8), cooldown=4, school="fire"),
                                           dot("Scalded", int(B(59) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["The Ashwing Twins"] = boss(59, "fire", "Twin Bite", "Crossing Flames", "Wing Buffet", "Two Breaths at Once",
                                  [dmg("The Other One's Behind You", int(B(59) * 1.8), cooldown=4, school="fire"),
                                   hit_with("Buffeted", int(B(59) * 0.6), {"haste": -20}, 4)])
    k["Vaelathra, Brood of the Scorch"] = boss(60, "fire", "Brood Mother's Bite", "Black Flame", "Crushing Tail",
                                               "Fire Across the Clutch",
                                               [dmg("For the Eggs", int(B(60) * 1.0), cooldown=5, school="fire",
                                                    is_aoe=True),
                                                dot("Burned Black", int(B(60) * 0.5), 5, 4, school="fire",
                                                    dispel_type="magic"),
                                                stun_hit("Pinned in the Clutch", int(B(60) * 1.1), 6)],
                                               extra=[heal("Warmed by the Eggs", int(B(60) * 1.2), 6, school="fire")])
    return k


EAST_OPEN = {"Steppe Wolf": 3, "Steppe Ash Vulture": 3}
WEST_OPEN = {"Golden Edge Wolf": 3, "Grassland Kite": 3}
SCORCH_OPEN = {"Scorch Hound": 3, "Bone Field Vulture": 2}

#: map subzone -> its table. The band each subzone keeps to is in BANDS, and checked.
TABLES = {
    EAST: {
        "open_zone": EAST_OPEN,
        "subzones": {
            "The Grass Sea": {"Steppe Wolf": 3, "Steppe Ash Vulture": 3, "Grassfire Elemental": 2},
            "The Cauldron Road": {"Steppe Wolf": 4, "Steppe Ash Vulture": 3},
            "The Kopjes": {"Kopje Basilisk": 4, "Granite Elemental": 3, "Grassfire Elemental": 2, "Old Greymane": 0},
            "The First Camp": {"Camp-Raiding Whelp": 4, "Steppe Wolf": 2},
            "The Smoke Line": {"Grassfire Elemental": 4, "Smoke-Choked Wraith": 4, "Volchan": 0},
            "Dreadmaul Rock": {"Dreadmaul Brute": 5, "Dreadmaul Warhound": 3, "Dreadmaul Mauler": 2},
            "The Altar of Storms": {"Altar Stormcaller": 4, "Bound Storm Spirit": 4, "Dreadmaul Mauler": 2,
                                    "Gorgon'och": 0},
            "The Ridge Road": {"Ridge Outrunner": 4, "Ridge Worg Rider": 3},
        },
    },
    WEST: {
        "open_zone": WEST_OPEN,
        "subzones": {
            "The Golden Edge": {"Golden Edge Wolf": 3, "Grassland Kite": 3},
            "The Ridge Road": {"Golden Edge Wolf": 3, "Grassland Kite": 3, "Burn Line Whelp": 2},
            "The Banners' Camp": {"Burn Line Whelp": 3, "Golden Edge Wolf": 2},
            "The Burn Line": {"Burning Grass Elemental": 4, "Black Dragonspawn Burner": 3, "Burn Line Wraith": 3,
                              "Khan of Wolves": 0},
            "The Kurgan Field": {"Kurgan Wight": 4, "Kurgan Archer": 3, "Kurgan Barrow-Shade": 2,
                                 "Unegen the Grave-Shaman": 0},
            "The Black Grass": {"Black Grass Hound": 4, "Kurgan Barrow-Shade": 2, "Smokeveil": 0},
            "The Blackrock Warcamp": {"Warcamp Grunt": 5, "Warcamp Warcaller": 3, "Warcamp Warlock": 3},
        },
    },
    SCORCH: {
        "open_zone": SCORCH_OPEN,
        "subzones": {
            "The Glass Plain": {"Glass Golem": 3, "Scorch Flamewalker": 3, "Scorch Hound": 2},
            "The Scorched Road": {"Glasshide Crawler": 4, "Scorch Hound": 3},
            "The Bone Field": {"Bone Field Vulture": 4, "Glass Golem": 2, "Glasshide Crawler": 2},
            "The Hunting Ground": {"Scorch Drake": 4, "Dragonspawn Hunter": 4, "Dragonflight Flamecaller": 2,
                                   "Cinderhide": 0},
            "Blackrock Stronghold": {"Stronghold Grunt": 5, "Stronghold Shadowcaster": 3, "Stronghold Warcaller": 3,
                                     "Overlord Gorrok": 0},
            "The Ember Clutch": {"Brood Whelp": 5, "Dragonspawn Hunter": 2, "Scorch Drake": 2,
                                 "The Glass Colossus": 0},
        },
    },
}
#: the band each subzone keeps to (Kyle: "ensure that subzones restrict levels")
BANDS = {
    EAST: {"The Grass Sea": (51, 53), "The Cauldron Road": (51, 52), "The Kopjes": (52, 53),
           "The First Camp": (51, 52), "The Smoke Line": (52, 53), "Dreadmaul Rock": (52, 54),
           "The Altar of Storms": (53, 54), "The Ridge Road": (53, 54)},
    WEST: {"The Golden Edge": (54, 55), "The Ridge Road": (54, 55), "The Banners' Camp": (54, 55),
           "The Burn Line": (55, 56), "The Kurgan Field": (55, 57), "The Black Grass": (56, 57),
           "The Blackrock Warcamp": (56, 57)},
    SCORCH: {"The Glass Plain": (58, 59), "The Scorched Road": (58, 59), "The Bone Field": (58, 59),
             "The Hunting Ground": (59, 60), "Blackrock Stronghold": (59, 60), "The Ember Clutch": (59, 60)},
}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Old Greymane": [
        ("Greymane Pelt Cloak", "back", "of the Monkey", None, "agi_physical"),
        ("Pack-Leader's Treads", "feet", "of the Bear", ("a", "mail"), "str_physical"),
        ("Grey Muzzle Hood", "head", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Run-Down Wristguards", "wrist", "of the Wolf", ("a", "leather"), "agi_int_hybrid")],
    "Volchan": [
        ("Volchan's Burning Rod", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Wildfire Pauldrons", "shoulder", "of the Champion", ("a", "plate"), "str_physical"),
        ("Grassfire Leggings", "legs", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Fanned-Flame Band", "ring", "of the Prophet", None, "spi_healer")],
    "Gorgon'och": [
        ("Gorgon'och's Bone Club", "main_hand", "of the Bear", ("w", "mace_2h"), "str_physical"),
        ("Ogre-Hide Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Stormcalled Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Altar Stone Pendant", "neck", "of the Gorilla", None, "str_int_hybrid")],
    "Khan of Wolves": [
        ("The Khan's Fang", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Pack-Khan Coif", "head", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Wolf-Rider's Girdle", "waist", "of the Bear", ("a", "plate"), "str_physical"),
        ("Howl-Stitched Gloves", "hands", "of the Physician", ("a", "cloth"), "spi_healer")],
    "Smokeveil": [
        ("Smokeveil Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Ash-Blind Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Flare-Up Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Veil of Smoke Choker", "neck", "of the Owl", None, "spi_healer")],
    "Unegen the Grave-Shaman": [
        ("Unegen's Grave Drum", "off_hand", "of the Prophet", ("w", "tome"), "spi_healer"),
        ("Ancestor-Bound Leggings", "legs", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Grave-Shaman's Bracers", "wrist", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Barrow-Dust Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Cinderhide": [
        ("Cinderhide Scale Breastplate", "chest", "of the Champion", ("a", "plate"), "str_physical"),
        ("Rain of Cinders Staff", "main_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Drake-Rider's Leggings", "legs", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Molten Rage Loop", "ring", "of the Tiger", None, "agi_physical")],
    "The Glass Colossus": [
        ("Colossus Glass Shield", "off_hand", "of the Gladiator", ("w", "shield"), "str_physical"),
        ("Shattered-Glass Cowl", "head", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Reforged Spaulders", "shoulder", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Glass-Quake Girdle", "waist", "of the Sorcerer", ("a", "cloth"), "int_caster")],
    "Overlord Gorrok": [
        ("Gorrok's Overlord Axe", "main_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Blackrock Pride Helm", "head", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Stronghold Longbow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical"),
        ("Overlord's War-Robe", "chest", "of the Prophet", ("a", "cloth"), "spi_healer")],
}
#: cave boss -> four
BOSS_POOLS = {
    "Old Spit": [
        ("Old Spit's Cleaver", "main_hand", "of the Tiger", ("w", "axe_1h"), "agi_physical"),
        ("Grease-Stained Apron", "chest", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Spit-Roast Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Cook's Hot-Pot Ring", "ring", "of the Sorcerer", None, "int_caster")],
    "Stormcaller Mok'gash": [
        ("Mok'gash's Storm Totem", "off_hand", "of the Invoker", ("w", "tome"), "int_caster"),
        ("Static-Charged Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Thunderclap Treads", "feet", "of the Champion", ("a", "plate"), "str_physical"),
        ("Two-Headed Mantle", "shoulder", "of the Physician", ("a", "cloth"), "spi_healer")],
    "Warlord Krull Dreadmaul": [
        ("Krull's Skull-Cracker", "main_hand", "of the Bear", ("w", "mace_2h"), "str_physical"),
        ("Dreadmaul Warlord's Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Spiral-Deep Leggings", "legs", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Den-King's Signet", "ring", "of the Gorilla", None, "str_int_hybrid")],
    "The Balbal Warden": [
        ("Balbal Stone Bracers", "wrist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Watchful Stone Pendant", "neck", "of the Owl", None, "spi_healer"),
        ("Stone-Stare Hood", "head", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Toppled Warden's Girdle", "waist", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "The Horse Queen": [
        ("Horse Queen's Bridle-Whip", "main_hand", "of the Monkey", ("w", "sword_1h"), "agi_physical"),
        ("Stampede Greaves", "feet", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Buried Rider's Mantle", "shoulder", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Grave-Horse Leggings", "legs", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Tarqitai, the Gilded Rider": [
        ("Tarqitai's Golden Lance", "main_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Gilded Rider's Coat", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("First Rider's Bow", "ranged", "of the Tiger", ("w", "bow"), "agi_physical"),
        ("Old Kings' Gold Torque", "neck", "of the Sorcerer", None, "int_caster")],
    "Scaldmaw the Clutchkeeper": [
        ("Scaldmaw Scale Spaulders", "shoulder", "of the Bear", ("a", "plate"), "str_physical"),
        ("Clutchkeeper's Wraps", "wrist", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Scalding-Breath Jerkin", "chest", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Egg-Warm Band", "ring", "of the Wolf", None, "agi_int_hybrid")],
    "The Ashwing Twins": [
        ("Twin-Wing Glaive", "main_hand", "of the Hunt", ("w", "polearm"), "agi_physical"),
        ("Crossing-Flame Cowl", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Ashwing Chain Leggings", "legs", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Buffeting Wind Cloak", "back", "of the Bear", None, "str_physical")],
    "Vaelathra, Brood of the Scorch": [
        ("Vaelathra's Black Fang", "main_hand", "of the Sorcerer", ("w", "dagger"), "int_caster"),
        ("Brood Mother's Scale Breastplate", "chest", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Clutch-Burned Treads", "feet", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Heart of the Scorch", "neck", "of the Owl", None, "spi_healer")],
}

#: gathering for the three maps (tools/qa_gathering_legality.py holds the tiers to the band)
NODES = {
    "east_steppes": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_sungrass": 4, "herb_purple_lotus": 2, "herb_golden_sansam": 2, "herb_firebloom": 2,
        "ore_mithril": 3, "ore_truesilver": 3, "ore_thorium": 2,
        "wood_marshwillow": 2, "wood_emberwood_stump": 1}},
    "west_steppes": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_sungrass": 3, "herb_golden_sansam": 3, "herb_dreamfoil": 2, "herb_firebloom": 3,
        "ore_truesilver": 2, "ore_thorium": 4,
        "wood_marshwillow": 1, "wood_emberwood_stump": 2}},
    "scorch": {"slots": 22, "active_percent": 0.42, "table": {
        "herb_firebloom": 4, "herb_dreamfoil": 3, "herb_golden_sansam": 2,
        "ore_thorium": 5, "ore_truesilver": 2,
        "wood_emberwood_stump": 3}},
}
FISH = {"slots": 6, "active_percent": 0.6, "table": {"fish_sunscale_salmon": 3, "fish_nightfin_snapper": 2,
                                                      "fish_stonescale_eel": 2}}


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
        if p.endswith(("burning_steppes_rare_loot.json", "burning_steppes_caves_boss_loot.json")):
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
    from tools import handbuilt_east_steppes as BE, handbuilt_west_steppes as BW, handbuilt_the_scorch as BSC
    bad = []
    for zone, mod in ((EAST, BE), (WEST, BW), (SCORCH, BSC)):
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
    open_roster = {n for n, r in ROSTER.items() if r[8] in OPEN}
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
        if prev and (prev.get("ability_kit") != kit_slug(name) or prev.get("level_range") != [r[1], r[2]]):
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
    rare_loot, rows1 = _make_pool(RARE_POOLS, lambda n: ROSTER[n][2] + 3, "bs_")
    boss_loot, rows2 = _make_pool(BOSS_POOLS, lambda n: ROSTER[n][2] + 2, "bsc_")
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

    out = {"_notes": ("The Burning Steppes' open-world rares (51-60). ONE item per kill from the rare's four; "
                      "item_level = the rare's level + 3. Hand-authored in tools/build_burning_steppes_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": ("Boss loot for the Burning Steppes' three caves (53-60). ONE item per kill from the boss's four; "
                      "item_level = boss level + 2. Hand-authored in tools/build_burning_steppes_content.py.")}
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
