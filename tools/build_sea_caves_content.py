#!/usr/bin/env python3
"""The sea's four caves: creatures, kits, sprites, encounter tables, zone levels and boss loot. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=.:tools python3 tools/build_sea_caves_content.py

The maps are tools/handbuilt_sea_caves.py (its docstring has the shapes). Caves, not dungeons: bosses pinned by the
map, trash rolled from the cave's own table under its sea map's "caves", no set packs. Level 60, not heroic.

Kyle, 11 Dec 2026: "build some caves", "Ensure good loot distribution and difficulty".

THE NUMBERS. Level 60 like the rest of the sea, on the land caves' formulas (a boss's basic hit 10L - 200, trash
4L - 10), with the sea's own lift: the first boss 2.5, the optional one 2.3, the last 2.6 (the heroic dungeons' bosses
are 2.6 too, before heroic's own scaling). Every boss carries several mechanics with class-tool answers (a dispel of a
named kind, a stun, an interruptible heal, a spread). Tuned with tools/sim_dungeon_runs.py.

THE SPRITES. Trash wear the sea's own creatures (Kyle's SC1, KC1, CC1, AC1). The twelve bosses are Kyle's SB1
(11 Dec 2026, sliced by tools/slice_sea_sheets.py); STAND_INS below only fills a sprite that's missing.

LOOT. Item level 67 on the first and optional bosses and 68 on the last (the sea's rares drop 66-68 and its heroics
69). Four items a boss and five on the last, one for each of tank, healer, caster and physical on every boss, over
every armour type and weapon kind, caster lines always on two schools a class casts together (Frostfire, Volcanic
Fury, Spellstorm, Netherfire...). One item per kill.
"""
import colorsys
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, loot_audit)
from tools.build_scarlet_monastery_content import opener, stun_hit, heal, hit_with  # noqa: E402
from tools import handbuilt_sea_caves as SC  # noqa: E402

LOOT = ROOT / "data/loot/sea_caves_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
H_, G_, M_, F_ = SC.HOLE, SC.GROTTO, SC.MEANDER, SC.FALL
L = 60


def BH():
    return 10 * L - 200


def T():
    return 4 * L - 10


#: name -> (template, boss multiplier or None, sprite, cave)
ROSTER = {
    # ---- the Humming Hole
    "Hole Moray":                       ("beast_fast",        None, "sea_blue_hole_moray", H_),
    "Hum-Drunk Murloc":                 ("humanoid_warrior",  None, "sea_pearlthief_murloc", H_),
    "Hum-Drunk Brinecaller":            ("humanoid_caster",   None, "sea_murloc_brinecaller", H_),
    "Sinkhole Crab":                    ("beast_large",       None, "sea_spur_crab", H_),
    "Old Bluejaw":                      ("beast_fast",        2.5, "seacave_old_bluejaw", H_),
    "Mrrgle the Hum-Struck":            ("humanoid_caster",   2.3, "seacave_mrrgle", H_),
    "The Sleeping Note":                ("beast_large",       2.6, "seacave_sleeping_note", H_),
    # ---- the Bladder Grotto
    "Comb Crab":                        ("beast_large",       None, "kelp_kelp_crab", G_),
    "Bladder Drifter":                  ("elemental_caster",  None, "kelp_bladder_jelly", G_),
    "Comb Murloc":                      ("humanoid_warrior",  None, "kelp_kelpstrider_murloc", G_),
    "Comb Bladdercaller":               ("humanoid_caster",   None, "kelp_murloc_bladdercaller", G_),
    "Gaspgill, Keeper of the Bladders": ("humanoid_caster",   2.5, "seacave_gaspgill", G_),
    "Mother Swell":                  ("elemental_caster",  2.3, "seacave_bloated_one", G_),
    "The Listener in the Stem":         ("beast_large",       2.6, "seacave_listener", G_),
    # ---- the Pale Meander
    "Pallid Bloom":                     ("elemental_caster",  None, "coral_pallid_polyp", M_),
    "Meander Krait":                    ("beast_fast",        None, "coral_banded_sea_krait", M_),
    "Bleached Lionfish":                ("beast_fast",        None, "coral_ledge_lionfish", M_),
    "Pale Octopus":                     ("beast_fast",        None, "coral_garden_octopus", M_),
    "The Bleached Matron":              ("beast_large",       2.5, "seacave_bleached_matron", M_),
    "The Glowing Count":                ("elemental_caster",  2.3, "seacave_glowing_count", M_),
    "The Pallid Heart":                 ("elemental_bruiser", 2.6, "seacave_pallid_heart", M_),
    # ---- the Whale Fall
    "Fall Hagfish":                     ("beast_fast",        None, "abyss_trench_hagfish", F_),
    "Carcass Crawler":                  ("beast_large",       None, "abyss_vent_crawler", F_),
    "Drowned Flenser":                  ("humanoid_warrior",  None, "abyss_drowned_thrall", F_),
    "Ribcage Gulper":                   ("beast_fast",        None, "abyss_gulper_eel", F_),
    "Gnawmaw the Hagfish Queen":        ("beast_large",       2.5, "seacave_gnawmaw", F_),
    "Morrow, the Last Flenser":         ("humanoid_warrior",  2.3, "seacave_morrow", F_),
    "What Ate the Whale":               ("beast_large",       2.6, "seacave_what_ate_the_whale", F_),
}
BOSSES = {n for n, r in ROSTER.items() if r[1]}

#: each cave's own fit (creatures.json "tune", world/difficulty.creature_tune), from tools/sim_dungeon_runs.py: cave ->
#: (trash health, trash damage, boss health, boss damage). The target (Kyle's, for level 50+ normals): a careless party
#: that chains straight through wins 60-70%, one that rests between pulls nearly always.
TUNE = {H_: (1.43, 1.73, 1.48, 1.86), G_: (1.2, 1.35, 1.25, 1.45), M_: (1.35, 1.6, 1.4, 1.7), F_: (1.55, 1.9, 1.6, 2.0)}

#: the stand-in boss sprites: id -> (source sprite, hue shift, saturation, size)
STAND_INS = {
    "seacave_old_bluejaw": ("sea_blue_hole_moray", 0.55, 1.3, 300),
    "seacave_mrrgle": ("sea_murloc_brinecaller", 0.75, 1.2, 230),
    "seacave_sleeping_note": ("sea_spur_serpent", 0.35, 1.1, 360),
    "seacave_gaspgill": ("kelp_murloc_bladdercaller", 0.12, 1.3, 230),
    "seacave_bloated_one": ("kelp_bladder_jelly", 0.85, 1.2, 300),
    "seacave_listener": ("kelp_kelp_lurker", 0.6, 0.6, 340),
    "seacave_bleached_matron": ("coral_crown_of_thorns_devourer", 0.0, 0.25, 320),
    "seacave_glowing_count": ("coral_pallid_polyp", 0.45, 1.6, 260),
    "seacave_pallid_heart": ("coral_pallid_polyp", 0.0, 0.15, 360),
    "seacave_gnawmaw": ("abyss_trench_hagfish", 0.9, 1.3, 320),
    "seacave_morrow": ("abyss_drowned_deepcaller", 0.08, 0.8, 250),
    "seacave_what_ate_the_whale": ("abyss_gulper_eel", 0.5, 1.4, 380),
}


def trash(basic, second, third, school="physical"):
    t = T()
    return [dmg(basic, t, school=school), second(t), third(t)]


def boss(school, basic, second, heavy, spread, signature, *, aoe=True, extra=()):
    b = BH()
    kit = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
           dmg(heavy, int(b * 1.3), cooldown=4, school=school)]
    kit.append(dmg(spread, int(b * 0.7), cooldown=5, school=school, is_aoe=True) if aoe
               else dot(spread, int(b * 0.4), 5, 4, school=school))
    kit.extend(extra)
    kit.extend(signature)
    kit.append(dict(name="Last Stand", kind="buff", amount=0, cooldown=99, mana_cost=0, school=school,
                    duration=30, self_only=True, hp_below=0.3, stat_mods={"attack_power": int(b * 0.4)}))
    return kit


def kits():
    k, b = {}, BH()
    # ---- the Humming Hole
    k["Hole Moray"] = trash("Bite", lambda t: dmg("Lunge From the Wall", int(t * 1.3), cooldown=4),
                            lambda t: dot("Torn", int(t * 0.3), 4, 3, dispel_type="bleed"))
    k["Hum-Drunk Murloc"] = trash("Spear Jab", lambda t: dmg("Mrrgl Rush", int(t * 1.25), cooldown=4),
                                  lambda t: hit_with("Hum-Drunk Frenzy", int(t * 0.8), {"attack_power": 90}, 3,
                                                     on="buff"))
    k["Hum-Drunk Brinecaller"] = trash("Brine Bolt", lambda t: heal("Hum Along", int(t * 1.4), 5, school="nature"),
                                       lambda t: hit_with("Dizzying Note", int(t * 0.8), {"haste": -15}, 3,
                                                          school="nature"), school="nature")
    k["Sinkhole Crab"] = trash("Pinch", lambda t: stun_hit("Clamped", int(t * 1.1), 5),
                               lambda t: hit_with("Shell Up", int(t * 0.6), {"armor": 400}, 3, on="buff"))
    k["Old Bluejaw"] = boss("physical", "Blue Jaws", "Lunge", "Death Roll", "Thrash in the Crack",
                            [stun_hit("Dragged Into the Crack", int(b * 1.1), 6),
                             dot("Jaws Locked", int(b * 0.5), 5, 4, dispel_type="bleed")])
    k["Mrrgle the Hum-Struck"] = boss("nature", "Hum Bolt", "Mrrgl Chant", "The Note Answers", "Chorus",
                                      [dot("Hum in the Skull", int(b * 0.5), 5, 4, school="nature",
                                           dispel_type="magic"),
                                       stun_hit("Struck Dumb", int(b * 1.0), 6, school="nature")],
                                      extra=[heal("Sing It Better", int(b * 1.2), 6, school="nature")])
    k["The Sleeping Note"] = boss("nature", "Coil", "Low Hum", "The Note Rises", "The Hole Rings",
                                  [dmg("Woken", int(b * 1.8), cooldown=4),
                                   stun_hit("Pressed to the Floor", int(b * 1.1), 6, school="nature"),
                                   dot("Ringing Ears", int(b * 0.5), 5, 4, school="nature", dispel_type="magic")])
    # ---- the Bladder Grotto
    k["Comb Crab"] = trash("Pinch", lambda t: dmg("Shell Slam", int(t * 1.3), cooldown=4),
                           lambda t: hit_with("Hardened Shell", int(t * 0.6), {"armor": 400}, 3, on="buff"))
    k["Bladder Drifter"] = trash("Sting", lambda t: dot("Bladder Venom", int(t * 0.3), 4, 3, school="nature",
                                                        dispel_type="poison"),
                                 lambda t: dmg("Burst", int(t * 0.7), cooldown=5, school="nature", is_aoe=True),
                                 school="nature")
    k["Comb Murloc"] = trash("Barbed Spear", lambda t: dmg("Mrrgl Charge", int(t * 1.25), cooldown=4),
                             lambda t: stun_hit("Net Toss", int(t * 1.0), 5))
    k["Comb Bladdercaller"] = trash("Gas Bolt", lambda t: heal("Bladder Breath", int(t * 1.4), 5, school="nature"),
                                    lambda t: dot("Choking Gas", int(t * 0.3), 4, 3, school="nature",
                                                  dispel_type="poison"), school="nature")
    k["Gaspgill, Keeper of the Bladders"] = boss(
        "nature", "Gas Bolt", "Inflate", "Pop", "Bladder Burst",
        [dot("Choking Cloud", int(b * 0.5), 5, 4, school="nature", dispel_type="poison"),
         stun_hit("Bubbled", int(b * 1.0), 6, school="nature")],
        extra=[heal("Breathe Deep", int(b * 1.2), 6, school="nature")])
    k["Mother Swell"] = boss("nature", "Slap", "Swell", "Rupture", "Gas Leak",
                                [dmg("Burst Wide Open", int(b * 1.0), cooldown=5, school="nature", is_aoe=True),
                                 hit_with("Swollen", int(b * 0.6), {"armor": 600}, 4, on="buff")])
    k["The Listener in the Stem"] = boss(
        "shadow", "Barnacled Claw", "Head Cocked", "It Heard You", "The Whisper Spreads",
        [dmg("Answer the Whisper", int(b * 1.8), cooldown=4),
         dot("Something in Your Ear", int(b * 0.5), 5, 4, school="shadow", dispel_type="magic"),
         stun_hit("Listening Still", int(b * 1.1), 6, school="shadow")])
    # ---- the Pale Meander
    k["Pallid Bloom"] = trash("Pale Glow", lambda t: dot("Bleaching", int(t * 0.3), 4, 3, school="arcane",
                                                         dispel_type="magic"),
                              lambda t: dmg("Pulse", int(t * 0.7), cooldown=5, school="arcane", is_aoe=True),
                              school="arcane")
    k["Meander Krait"] = trash("Bite", lambda t: dot("Krait Venom", int(t * 0.3), 4, 3, school="nature",
                                                     dispel_type="poison"),
                               lambda t: dmg("Strike From the Groove", int(t * 1.25), cooldown=4))
    k["Bleached Lionfish"] = trash("Spines", lambda t: dot("Venom Spines", int(t * 0.3), 4, 3, school="nature",
                                                            dispel_type="poison"),
                                   lambda t: hit_with("Fan Out", int(t * 0.8), {"haste": -15}, 3))
    k["Pale Octopus"] = trash("Grasp", lambda t: stun_hit("Wrapped", int(t * 1.0), 5),
                              lambda t: hit_with("Ink", int(t * 0.8), {"hit_rating": -60}, 3))
    k["The Bleached Matron"] = boss("physical", "Thorned Arm", "Crawl Over", "Digest", "Shed Spines",
                                    [dot("Thorn Venom", int(b * 0.5), 5, 4, school="nature", dispel_type="poison"),
                                     stun_hit("Pinned to the Coral", int(b * 1.1), 6)])
    k["The Glowing Count"] = boss("arcane", "Count Pulse", "One", "Two", "Three",
                                  [dmg("The Count Goes Up", int(b * 1.0), cooldown=5, school="arcane", is_aoe=True),
                                   dot("Counted", int(b * 0.5), 5, 4, school="arcane", dispel_type="magic")],
                                  extra=[heal("Glow Brighter", int(b * 1.2), 6, school="arcane")])
    k["The Pallid Heart"] = boss("arcane", "Pale Beat", "Bleach", "The Pattern", "Glow Through the Folds",
                                 [dmg("A Pattern That Isn't Theirs", int(b * 1.8), cooldown=4, school="arcane"),
                                  stun_hit("Held in the Light", int(b * 1.1), 6, school="arcane"),
                                  dot("Bleached to the Bone", int(b * 0.5), 5, 4, school="arcane",
                                      dispel_type="magic")],
                                 extra=[heal("The Polyps Feed It", int(b * 1.2), 6, school="arcane")])
    # ---- the Whale Fall
    k["Fall Hagfish"] = trash("Rasp", lambda t: hit_with("Slime", int(t * 0.8), {"haste": -15}, 3),
                              lambda t: dot("Burrowed In", int(t * 0.3), 4, 3, dispel_type="bleed"))
    k["Carcass Crawler"] = trash("Claw", lambda t: dmg("Pick the Bones", int(t * 1.3), cooldown=4),
                                 lambda t: hit_with("Shell of Bone", int(t * 0.6), {"armor": 400}, 3, on="buff"))
    k["Drowned Flenser"] = trash("Flensing Knife", lambda t: dot("Flayed", int(t * 0.3), 4, 3, dispel_type="bleed"),
                                 lambda t: dmg("Hook and Haul", int(t * 1.25), cooldown=4))
    k["Ribcage Gulper"] = trash("Gulp", lambda t: stun_hit("Swallowed", int(t * 1.0), 5),
                                lambda t: dmg("Lash", int(t * 0.7), cooldown=5, is_aoe=True))
    k["Gnawmaw the Hagfish Queen"] = boss(
        "physical", "Rasping Tongue", "Burrow", "Bore In", "Slime Cloud",
        [hit_with("Drowned in Slime", int(b * 0.8), {"haste": -25}, 4),
         dot("Eaten From the Inside", int(b * 0.5), 5, 4, dispel_type="bleed")])
    k["Morrow, the Last Flenser"] = boss(
        "physical", "Flensing Knife", "Hook", "Render", "Swing the Blubber-Hook",
        [stun_hit("Hooked and Hauled", int(b * 1.1), 6),
         dot("Flayed to the Fat", int(b * 0.5), 5, 4, dispel_type="bleed")],
        extra=[heal("Ambergris Salve", int(b * 1.2), 6)])
    k["What Ate the Whale"] = boss(
        "shadow", "Gulp", "Lash", "Swallow Whole", "The Dark Opens",
        [dmg("Still Hungry", int(b * 1.8), cooldown=4),
         stun_hit("Inside It", int(b * 1.1), 6, school="shadow"),
         dot("Digested", int(b * 0.5), 5, 4, school="shadow", dispel_type="magic")])
    return k


#: boss -> [(item, slot, suffix, (a|w, type) or None, stat template)]: tank, healer, caster, physical on every boss
POOLS = {
    "Old Bluejaw": [
        ("Bluejaw's Jawbone Club", "main_hand", "of the Gladiator", ("w", "mace_1h"), "str_physical"),
        ("Sinkhole Diver's Hauberk", "chest", "of the Ironfur", ("a", "mail"), "agi_physical"),
        ("Lagoon-Glass Circlet", "head", "of the Wellspring", ("a", "cloth"), "spi_healer"),
        ("Blue-Hole Mantle", "shoulder", "of Frostfire", ("a", "cloth"), "int_caster")],
    "Mrrgle the Hum-Struck": [
        ("Mrrgle's Listening Shell", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Hum-Struck Sandals", "feet", "of the Hunt", ("a", "mail"), "agi_int_hybrid"),
        ("Brinecaller's Scale Bracers", "wrist", "of the Defender", ("a", "plate"), "str_physical"),
        ("Mrrgle's Humming Wand", "ranged", "of Spellstorm", ("w", "wand"), "int_caster")],
    "The Sleeping Note": [
        ("The Sleeping Note's Coil", "waist", "of the Warder", ("a", "leather"), "agi_physical"),
        ("Deep Note Greatstaff", "main_hand", "of the Restorer", ("w", "staff"), "spi_healer"),
        ("Hum of the Deep", "neck", "of the Invoker", None, "int_caster"),
        ("Bottom-of-the-Hole Legplates", "legs", "of the Vanquisher", ("a", "plate"), "str_physical"),
        ("Undertow Longbow", "ranged", "of the Sharpshooter", ("w", "bow"), "agi_physical")],
    "Gaspgill, Keeper of the Bladders": [
        ("Gaspgill's Bladder-Shield", "off_hand", "of the Bulwark", ("w", "shield"), "str_physical"),
        ("Comb-Keeper's Robe", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Gaspgill's Bubbling Staff", "main_hand", "of Volcanic Fury", ("w", "staff"), "int_caster"),
        ("Comb-Runner's Leggings", "legs", "of the Assassin", ("a", "leather"), "agi_physical")],
    "Mother Swell": [
        ("Bloated Bladder Girdle", "waist", "of the Juggernaut", ("a", "plate"), "str_physical"),
        ("Drifter's Silk Gloves", "hands", "of the Wellspring", ("a", "cloth"), "spi_healer"),
        ("Gas-Lit Coif", "head", "of the Hunt", ("a", "mail"), "agi_int_hybrid"),
        ("Swollen Signet", "ring", "of the Mind's Eye", None, "int_caster")],
    "The Listener in the Stem": [
        ("Stem-Listener's Chestguard", "chest", "of the Defender", ("a", "plate"), "str_physical"),
        ("Whisper-Woven Wraps", "wrist", "of the Physician", ("a", "leather"), "spi_healer"),
        ("Listener's Hollow Tome", "off_hand", "of the Plague", ("w", "tome"), "int_caster"),
        ("Kelp-Stem Glaive", "main_hand", "of the Gladiator", ("w", "polearm"), "str_physical"),
        ("Comb-Spun Cloak", "back", "of the Bandit", None, "agi_physical")],
    "The Bleached Matron": [
        ("Matron's Bleached Spaulders", "shoulder", "of the Warder", ("a", "mail"), "agi_physical"),
        ("Pale Fold Vestments", "chest", "of the Restorer", ("a", "leather"), "spi_healer"),
        ("Bleached Coral Wand", "ranged", "of Holyfire", ("w", "wand"), "int_caster"),
        ("Thornback Knuckles", "main_hand", "of the Assassin", ("w", "fist_weapon"), "agi_physical")],
    "The Glowing Count": [
        ("The Count's Ledger", "off_hand", "of the Tactician", ("w", "tome"), "int_caster"),
        ("Glow-Pattern Sash", "waist", "of the Prophet", ("a", "mail"), "spi_healer"),
        ("Fold-Walker Boots", "feet", "of the Ironfur", ("a", "leather"), "agi_physical"),
        ("Pallid Choker", "neck", "of the Gorilla", None, "str_int_hybrid")],
    "The Pallid Heart": [
        ("Heart-Glow Crown", "head", "of Divine Twilight", ("a", "cloth"), "int_caster"),
        ("Pallid Bulwark", "off_hand", "of the Bulwark", ("w", "shield"), "str_physical"),
        ("Brain-Coral Legguards", "legs", "of the Wellspring", ("a", "mail"), "spi_healer"),
        ("Meander-Cut Gauntlets", "hands", "of the Vanquisher", ("a", "plate"), "str_physical"),
        ("Pale Fold Dirk", "main_hand", "of the Sharpshooter", ("w", "dagger"), "agi_physical")],
    "Gnawmaw the Hagfish Queen": [
        ("Gnawmaw's Slime-Slick Treads", "feet", "of the Assassin", ("a", "leather"), "agi_physical"),
        ("Hagfish Queen's Carapace", "chest", "of the Juggernaut", ("a", "plate"), "str_physical"),
        ("Bone-Worm Bracers", "wrist", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Whalebone Wand", "ranged", "of Shadowfrost", ("w", "wand"), "int_caster")],
    "Morrow, the Last Flenser": [
        ("Morrow's Flensing Knife", "main_hand", "of the Sharpshooter", ("w", "dagger"), "agi_physical"),
        ("Last Flenser's Apron", "chest", "of the Physician", ("a", "mail"), "spi_healer"),
        ("Ambergris-Stained Gloves", "hands", "of the Archmage", ("a", "cloth"), "int_caster"),
        ("Whaler's Oilskin Hood", "head", "of the Ironfur", ("a", "mail"), "agi_physical")],
    "What Ate the Whale": [
        ("Jaw of What Ate the Whale", "main_hand", "of the Vanquisher", ("w", "axe_2h"), "str_physical"),
        ("Whale-Rib Greaves", "legs", "of the Warder", ("a", "plate"), "str_physical"),
        ("Spermaceti Candle", "off_hand", "of Netherfire", ("w", "tome"), "int_caster"),
        ("Ambergris Locket", "neck", "of the Wellspring", None, "spi_healer"),
        ("Baleen Harpoon Gun", "ranged", "of the Sharpshooter", ("w", "crossbow"), "agi_physical")],
}


def ilvl_of(b):
    return 68 if ROSTER[b][1] == 2.6 else 67


def build_loot():
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows, moved = {}, [], 0
    for b, items in POOLS.items():
        built = []
        for (name, slot, suffix, typ, template) in items:
            kw = {}
            if typ and typ[0] == "a":
                kw["armor_type"] = typ[1]
            elif typ:
                kw["weapon_type"] = typ[1]
            d = make(name, slot, suffix, ilvl_of(b), "", req=60, **kw)
            d.pop("flavor_text", None)
            d["stat_template"] = template
            d["item_id"] = "seacave_" + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
                moved += 1
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[b] = built
    return out, rows, moved


def sprites():
    """The bosses' stand-in sprites, recoloured and enlarged from the sea's own; one already on disk (Kyle's art,
    once it's sliced in) is never touched."""
    from PIL import Image
    made = 0
    for sid, (src, hue, sat, size) in STAND_INS.items():
        out = ROOT / "assets/creatures" / f"{sid}.png"
        if out.exists():
            continue
        im = Image.open(ROOT / "assets/creatures" / f"{src}.png").convert("RGBA")
        s = size / max(im.size)
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, b, a = px[x, y]
                if a:
                    h, li, sv = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
                    r2, g2, b2 = colorsys.hls_to_rgb((h + hue) % 1.0, li, min(1.0, sv * sat))
                    px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)
        im.save(out)
        made += 1
    return made


def _all_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("sea_caves_boss_loot.json"):
            continue
        try:
            s = Path(p).read_text(encoding="utf-8")
        except Exception:
            continue
        if '"name"' in s:
            names.update(re.findall(r'"name": "([^"]+)"', s))
    return names


def check(k, loot):
    bad = []
    if set(k) != set(ROSTER):
        bad.append(f"kits and roster differ: {sorted(set(k) ^ set(ROSTER))}")
    if set(POOLS) != BOSSES:
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ BOSSES)}")
    for cave in SC.CAVES:
        placed = set(SC.BOSSES[cave])
        ours = {n for n in BOSSES if ROSTER[n][3] == cave}
        if placed != ours:
            bad.append(f"{cave}: bosses on the map {sorted(placed)} differ from the roster {sorted(ours)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, (_t, _m, sprite, _c) in ROSTER.items():
        prior = existing.get(name)
        if prior and prior.get("level_range") != [L, L]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite}.png").exists():
            bad.append(f"{name}'s sprite {sprite} is not on disk")
    names = [i["name"] for v in loot.values() for i in v]
    bad += [f"duplicate item name {n}" for n, c in Counter(names).items() if c > 1]
    clash = sorted(set(names) & _all_item_names())
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != r[2]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[2]}")
    # every boss's pool spread across the roles (Kyle: "dont pigeon hole people")
    from spread_boss_loot import leans
    bad += [f"{b}'s loot leans to one role" for b, v in loot.items() if leans(v)]
    return bad


def main():
    for cave in SC.CAVES:              # the map places the bosses; build it once so the check can read them
        SC.build(cave)
    made = sprites()
    k = kits()
    loot, rows, moved = build_loot()
    bad = check(k, loot)
    problems = loot_audit(rows)
    if bad or problems:
        print("FAILED - fix the data, not the check:")
        for b in bad + problems:
            print("  -", b)
        return 1
    creatures = {}
    for name, (template, mult, _s, _c) in ROSTER.items():
        e = {"template": template, "level_range": [L, L], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        th, td, bh, bd = TUNE[_c]
        e["tune"] = {"health": bh, "damage": bd} if mult else {"health": th, "damage": td}
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): v for n, v in k.items()}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(enc, raw)
    for cave in SC.CAVES:
        caves = enc["zones"].setdefault(SC.PARENT[cave], {}).setdefault("caves", {})
        caves[cave] = {"name": cave, "creatures": {n: (0 if r[1] else 4) for n, r in ROSTER.items() if r[3] == cave}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""),
                          encoding="utf-8")
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    indent, newline = _detect_format(lv, raw)
    lv["zones"].update({c: [L, L] for c in SC.CAVES})
    LEVELS.write_text(json.dumps(lv, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")
    out = {"_notes": ("Boss loot for the sea's four caves (level 60). ONE item per kill from the boss's pool; item "
                      "level 67, 68 on each cave's last boss. Hand-authored in tools/build_sea_caves_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import os
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses, {made} stand-in sprites made) in {len(SC.CAVES)} caves; "
          f"{sum(len(v) for v in loot.values())} boss items ({moved} put on the item curve)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
