#!/usr/bin/env python3
"""Crafting 300-325 in the Caverns of Time (docs/caverns_of_time_brief.md): its own materials, gear, enchantments, brews and meals. Idempotent.

    PYTHONPATH=. python3 tools/build_caverns_crafting.py

Kyle, 23 Dec 2026: "It'll contain crafting 300-325." The sea's crafting is about breathing, hiding and shielding. This one's about time: jewels and
blades that build the longer a fight goes on, food that lasts an hour where everyone else's lasts half of one, and a potion of how you were a
minute ago.

Three depths, the way the sea has them: the FIRST ages (skill 302-310, item level 66), the ages UNDERneath (315, 67) and the Red COURT (320-325, 68).
The machinery's the sea's own (tools/build_sea_materials.py and tools/build_sea_recipes.py), run as copies on these tables. Cloth comes off the ages'
people and hides off their animals (entities/material_tiers.SEA_POOLS), and what each map grows is POOLS below.

ICONS are ours, tinted, until sheet CM1 is cut (docs/caverns_art_prompts.md): slice it over assets/gathering_nodes/<folder>/cv_*.png.
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def _copy(name):
    spec = importlib.util.spec_from_file_location("caverns_" + name, ROOT / f"tools/{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


M, R = _copy("build_sea_materials"), _copy("build_sea_recipes")
FIRST, UNDER, COURT = [302, 320, 335, 350], [315, 335, 350, 365], [320, 340, 355, 370]
#: id -> (name, type, profession, skill range, price, icon, what it says)
MATERIALS = {
    "ore_upsand": ("Upsand Ore", "ore", "mining", FIRST, 340, "cv_upsand", "Grey rock with gold grains in it. If you leave it on a table the grains float up and stick to the ceiling."),
    "bar_upsand": ("Upsand Bar", "bar", "mining", FIRST, 680, "cv_upsand", "Pale gold, and it weighs a bit less every time you pick it up."),
    "ore_treaty_iron": ("Treaty Iron Ore", "ore", "mining", UNDER, 380, "cv_treaty_iron", "Black iron with a green heart. Every lump of it's been stamped by an inspector."),
    "bar_treaty_iron": ("Treaty Iron Bar", "bar", "mining", UNDER, 760, "cv_treaty_iron", "There's a thin green line right through it, and it's perfectly straight. They'd have sent it back otherwise."),
    "ore_oxblood": ("Oxblood Ore", "ore", "mining", COURT, 420, "cv_oxblood", "Glassy, and a very dark red. It's warm on the side that faces the dais."),
    "bar_oxblood": ("Oxblood Bar", "bar", "mining", COURT, 840, "cv_oxblood", "It's already polished when it comes out of the mould."),
    "ore_seaglass": ("Evening Sea-Glass", "ore", "mining", UNDER, 520, "cv_seaglass", "A piece of the last sea, with the light still in it. Jewelcrafters fight over the yellow ones."),
    "herb_first_fern": ("First Fern", "herb", "herbalism", FIRST, 310, "cv_first_fern", "There's a drop of dew on the end of it, and it's the first one."),
    "herb_lantern_violet": ("Lantern Violet", "herb", "herbalism", FIRST, 330, "cv_lantern_violet", "They only grew along the canals of the old empire. It lights up when you breathe on it."),
    "herb_rustflower": ("Rustflower", "herb", "herbalism", UNDER, 420, "cv_rustflower", "A small white flower that only grows out of old iron. Nobody planted any of them."),
    "herb_stopped_clock": ("Stopped Dandelion", "herb", "herbalism", UNDER, 440, "cv_stopped_dandelion", "Somebody was just about to blow on it."),
    "herb_blackleaf_rose": ("Blackleaf Rose", "herb", "herbalism", COURT, 520, "cv_blackleaf_rose", "It smells wonderful. Wear gloves, and count your fingers."),
    "wood_first_ash": ("First Ash Log", "wood", "woodcutting", FIRST, 300, "cv_first_ash", "You've cut it down and there are still leaves coming."),
    "plank_first_ash": ("First Ash Plank", "plank", "woodcutting", FIRST, 600, "cv_first_ash", "Pale, straight, and it's got one green leaf on it. If you pull the leaf off there's another by morning."),
    "wood_everdrift": ("Everdrift Branch", "wood", "woodcutting", UNDER, 360, "cv_everdrift", "Driftwood that was in the water for as long as there was any water."),
    "plank_everdrift": ("Everdrift Board", "plank", "woodcutting", UNDER, 720, "cv_everdrift", "Silver-grey, light as a biscuit, and so old that it's stopped getting any older."),
    "leather_dapple_hide": ("Dapplehide", "leather", "leatherworking", FIRST, 330, "cv_dapple_hide", "A spotted hide with fine gold hairs. The spots haven't quite made up their minds."),
    "leather_dapple": ("Dapple Leather", "leather", "leatherworking", FIRST, 660, "cv_dapple_leather", "Cured soft. It keeps the shape of the last thing that leaned on it."),
    "leather_moss_hide": ("Greenback Hide", "leather", "leatherworking", UNDER, 380, "cv_moss_hide", "It's as thick as a mattress and it's still growing."),
    "leather_moss": ("Greenback Leather", "leather", "leatherworking", UNDER, 760, "cv_moss_leather", "Stiff, heavy, and it doesn't mind the rain at all."),
    "cloth_evening_silk": ("Evening Silk", "cloth", "tailoring", FIRST, 360, "cv_evening_silk", "Blue thread with small lights in it. Everybody who's been in here too long has some of it on them."),
    "bolt_evening_silk": ("Bolt of Evening Silk", "bolt", "tailoring", FIRST, 1080, "cv_evening_silk_bolt", "Midnight blue. The lights move if you watch for long enough, and they're the right stars."),
    "bolt_oxblood_velvet": ("Bolt of Oxblood Velvet", "bolt", "tailoring", COURT, 2200, "cv_oxblood_velvet_bolt", "Evening silk that's been in the vat with the roses. It never looks the same red twice."),
    "gem_wave_amber": ("Wave Amber", "gem", "jewelcrafting", UNDER, 1100, "cv_wave_amber", "A drop of sea-glass, cut and polished. There's a wave inside, about to break."),
    "gem_eclipse_moonstone": ("Ninth-Night Moonstone", "gem", "mining", FIRST, 1400, "cv_eclipse_moonstone", "Round and white with a bite out of it. The bite's in a different place depending on the hour. Now and then there's one in the upsand."),
    "gem_court_garnet": ("Garnet of the Last Drop", "gem", "mining", COURT, 2600, "cv_court_garnet", "It's the shape of a drop and the colour of one. Found in oxblood ore, and not often."),
    "fish_unfinished_carp": ("Unfinished Carp", "fish", "fishing", FIRST, 90, "cv_unfinished_carp", "One side of it's a fish. The other side's going to be."),
    "fish_sunset_smelt": ("Sunset Smelt", "fish", "fishing", UNDER, 130, "cv_sunset_smelt", "You can see straight through it, and there's a very small evening in there."),
    "fish_stair_loach": ("Blind Stairfish", "fish", "fishing", UNDER, 140, "cv_stair_fish", "Pale, soft and perfectly happy. It's never seen the light and it isn't missing anything."),
    "minute_dust": ("Minute Dust", "enchant_mat", "enchanting", FIRST, 400, "cv_minute_dust", "Ground up out of sea-glass. A pinch of it lasts for exactly a minute, and then you've still got it."),
    "upward_sand": ("Vial of Upward Sand", "enchant_mat", "enchanting", COURT, 900, "cv_upward_sand", "It's got a cork at both ends, because nobody could agree on which one was the top."),
    "part_brass_escapement": ("Brass Escapement", "part", "engineering", UNDER, 700, "cv_brass_gear", "The bit of a clock that says 'not yet'."),
}
#: icon -> (folder, the picture it's made from, the hue it's turned to, how much colour, how bright)
ICONS = {
    ("ore", "cv_upsand"): ("sunforged_gold", .12, .75, 1.05), ("bars", "cv_upsand"): ("sunforged_gold", .13, .55, 1.12), ("ore", "cv_treaty_iron"): ("felslag", .36, .8, .8), ("bars", "cv_treaty_iron"): ("felslag", .36, .8, .75),
    ("ore", "cv_oxblood"): ("bloodiron", .98, 1.1, .8), ("bars", "cv_oxblood"): ("bloodiron", .98, 1.1, .85), ("ore", "cv_seaglass"): ("deepglass", .10, 1.0, 1.15),
    ("herbs", "cv_first_fern"): ("dewgrass", .30, 1.2, 1.1), ("herbs", "cv_lantern_violet"): ("nightcap", .76, 1.1, 1.1), ("herbs", "cv_rustflower"): ("peacebloom", .07, .5, 1.0), ("herbs", "cv_stopped_dandelion"): ("icecap", .13, .5, 1.1),
    ("herbs", "cv_blackleaf_rose"): ("dragons_breath_pod", .98, 1.2, .75), ("wood", "cv_first_ash"): ("silverbark_tree", .22, .7, 1.1), ("planks", "cv_first_ash"): ("plank_silverbark", .18, .7, 1.1),
    ("wood", "cv_everdrift"): ("driftwood_stump", .58, .25, 1.1), ("planks", "cv_everdrift"): ("plank_driftwood", .58, .25, 1.1), ("leather", "cv_dapple_hide"): ("leather_dreamstag", .11, .9, 1.05),
    ("leather", "cv_dapple_leather"): ("leather_nightsaber", .11, .8, 1.15), ("leather", "cv_moss_hide"): ("leather_mossback", .28, 1.1, .95), ("leather", "cv_moss_leather"): ("leather_stonebound", .28, .9, .9),
    ("cloth", "cv_evening_silk"): ("cloth_starsilk", .64, 1.1, .85), ("cloth", "cv_evening_silk_bolt"): ("bolt_starsilk", .64, 1.1, .85), ("cloth", "cv_oxblood_velvet_bolt"): ("bolt_dusk_velvet", .98, 1.2, .8),
    ("gems", "cv_wave_amber"): ("aquamarine", .10, 1.2, 1.05), ("gems", "cv_eclipse_moonstone"): ("astral_moonstone", .6, .3, 1.15), ("gems", "cv_court_garnet"): ("bloodstone", .98, 1.3, .8),
    ("fish", "cv_unfinished_carp"): ("brilliant_smallfish", .08, .4, 1.1), ("fish", "cv_sunset_smelt"): ("rainbow_fin_albacore", .07, 1.1, 1.1), ("fish", "cv_stair_fish"): ("bristle_whisker_catfish", .1, .15, 1.25),
    ("enchanting", "cv_minute_dust"): ("dream_dust", .13, .9, 1.1), ("enchanting", "cv_upward_sand"): ("eclipse_essence", .12, 1.0, 1.1), ("parts", "cv_brass_gear"): ("gear_assembly", .12, 1.1, 1.05),
}
M.MATERIALS, M.MOVED_ICONS = MATERIALS, {}
M.SMELT = {"bar_upsand": ("ore_upsand", 240), "bar_treaty_iron": ("ore_treaty_iron", 255), "bar_oxblood": ("ore_oxblood", 270)}
M.PLANKS = {"plank_first_ash": ("wood_first_ash", 305), "plank_everdrift": ("wood_everdrift", 315)}
#: what each map grows, and what's in its water. Read by tools/build_caverns_content.py too, which writes the rest of a map's gathering
POOLS = {
    "The Unnamed Shore": ({"ore_upsand": 2, "herb_first_fern": 5, "wood_first_ash": 4}, {"fish_unfinished_carp": 1}),
    "The Unfinished Hills": ({"ore_upsand": 6, "herb_first_fern": 3, "wood_first_ash": 2}, {"fish_unfinished_carp": 1}),
    "The Lantern Provinces": ({"ore_upsand": 2, "herb_lantern_violet": 5, "herb_first_fern": 1, "wood_first_ash": 3}, {"fish_unfinished_carp": 1}),
    "The Moon Road": ({"ore_upsand": 4, "herb_lantern_violet": 4, "wood_first_ash": 3}, {"fish_unfinished_carp": 1}),
    "The Quiet Azeroth": ({"ore_upsand": 4, "herb_first_fern": 2, "herb_lantern_violet": 2, "wood_first_ash": 3}, {"fish_unfinished_carp": 1}),
    "The Stopped Sea": ({"ore_seaglass": 5, "herb_stopped_clock": 3, "wood_everdrift": 4}, {"fish_sunset_smelt": 3, "fish_unfinished_carp": 1}),
    "The Long Burning": ({"ore_treaty_iron": 7, "herb_rustflower": 3, "ore_seaglass": 1}, {"fish_stair_loach": 1}),
    "The Grown-Over City": ({"herb_rustflower": 5, "wood_everdrift": 3, "ore_treaty_iron": 2, "wood_first_ash": 2}, {"fish_sunset_smelt": 1, "fish_stair_loach": 1}),
    "Under the Drag": ({"ore_treaty_iron": 5, "herb_rustflower": 3, "herb_stopped_clock": 2}, {"fish_stair_loach": 1}),
    "The Red Court": ({"ore_oxblood": 5, "herb_blackleaf_rose": 5, "ore_treaty_iron": 1}, {"fish_stair_loach": 1}),
}
M.POOLS = {}
#: gems out of the ore, one at most a swing
VEINS = {"ore_upsand": [["gem_eclipse_moonstone", 0.10]], "ore_oxblood": [["gem_court_garnet", 0.12]]}
#: the sand comes off whoever's been here too long, by name (entities/mob_materials.py)
DROPS = {"upward_sand": {"creatures": ["Sea-Glass Swimmer", "Gust Left Over", "Minute Hand", "Lamp-Smoke", "Somebody's Footsteps", "Unarrived Traveller", "Unarrived Watchman", "The First Animal", "The Last Wave",
                                       "Lord Aelthas of the Lanterns", "The Governor of Kalimdor", "The Farseer Who Noticed", "The Last Warchief", "Morrigan's Champion"],
                         "zones": ["The Stopped Sea", "The Quiet Azeroth", "The Hour That Stuck", "The Hour That Stuck: Half Past", "The Hour That Stuck: One Minute To", "The Unnamed Shore", "The Lantern Provinces", "The Long Burning",
                                   "The Grown-Over City", "The Red Court"],
                         "levels": [60, 60], "chance": 0.12, "boss_qty": [2, 4]}}

# ================================================================================================ what you make
A1, A2, A3 = 66, 67, 68
R.SKILL = {A1: 308, A2: 315, A3: 322}
R.GEAR = [
    ("cvc_upsand_girdle", "blacksmithing", "Upsand Girdle", "waist", "armor", "plate", "tank", A1, "It holds itself up."),
    ("cvc_treaty_greaves", "blacksmithing", "Treaty Iron Greaves", "feet", "armor", "plate", "strength_haste", A2, "Inspected, stamped, and cleared for use on public roads."),
    ("cvc_treaty_halberd", "blacksmithing", "Counter-Signed Halberd", "main_hand", "weapon", "polearm", "strength_hit", A2, "It needed three signatures. The smith did all of them."),
    ("cvc_oxblood_breastplate", "blacksmithing", "Oxblood Breastplate", "chest", "armor", "plate", "crusader", A3, "It came out of the mould already polished, and it won't take a dent."),
    ("cvc_oxblood_warblade", "blacksmithing", "Oxblood Warblade", "main_hand", "weapon", "sword_1h", "strength_crit", A3, "It's never been cleaned. It's never needed to be."),
    ("cvc_dapple_boots", "leatherworking", "Dapple Boots", "feet", "armor", "leather", "agility", A1, "The spots are in a different place every morning, so nobody can follow you for long."),
    ("cvc_dapple_wraps", "leatherworking", "Dapple Handwraps", "hands", "armor", "leather", "healer", A1, "They're soft enough to hold somebody's hand in."),
    ("cvc_greenback_coat", "leatherworking", "Greenback Coat", "chest", "armor", "leather", "bear", A2, "Water it once a week."),
    ("cvc_greenback_leggings", "leatherworking", "Greenback Mail Leggings", "legs", "armor", "mail", "hunter", A2, "There's a snail on the left knee. He was there first."),
    ("cvc_courtier_hauberk", "leatherworking", "Mail of the Long Spoon", "chest", "armor", "mail", "tide_healer", A3, "You'd want something between you and the hosts."),
    ("cvc_evening_slippers", "tailoring", "Evening Slippers", "feet", "armor", "cloth", "healer", A1, "Very quiet, and very comfortable, and they're made for staying out late in."),
    ("cvc_evening_hood", "tailoring", "Hood of the Right Stars", "head", "armor", "cloth", "arcane_crit", A2, "Lie on your back with it over your face and you can find north."),
    ("cvc_velvet_robe", "tailoring", "Oxblood Velvet Robe", "chest", "armor", "cloth", "shadow", A3, "She'd say that it was nearly right."),
    ("cvc_velvet_gloves", "tailoring", "Oxblood Velvet Gloves", "hands", "armor", "cloth", "haste_caster", A3, "For handling things that you'd rather nobody asked about."),
    ("cvc_first_ash_staff", "woodworking", "First Ash Staff", "main_hand", "weapon", "staff", "healer", A1, "Stick it in the ground overnight and you'll need a saw to get it back."),
    ("cvc_first_ash_bow", "woodworking", "First Ash Longbow", "ranged", "weapon", "bow", "hunter_crit", A1, "The string's nothing special. The bow's never been bent before by anybody."),
    ("cvc_everdrift_crossbow", "woodworking", "Everdrift Crossbow", "ranged", "weapon", "crossbow", "hunter", A2, "It doesn't kick, because it stopped moving a long time ago."),
    ("cvc_everdrift_staff", "woodworking", "Everdrift Quarterstaff", "main_hand", "weapon", "staff", "agility", A2, "Worn smooth all the way along by hands that weren't there."),
    ("cvc_moonstone_ring", "jewelcrafting", "Ninth-Night Ring", "ring", "armor", None, "caster_crit", A1, "The bite in the stone's in the right place for the hour. You could tell the time by it, if you knew what year it was."),
    ("cvc_amber_choker", "jewelcrafting", "Wave Amber Choker", "neck", "armor", None, "strength", A2, "The wave in it's about to break. It's been about to break since before you were born."),
    ("cvc_garnet_signet", "jewelcrafting", "Last Drop Signet", "ring", "armor", None, "healer", A3, "She doesn't waste any. This one got away."),
    ("cvc_escapement_goggles", "engineering", "Escapement Goggles", "head", "armor", "leather", "rogue_crit", A2, "One lens is a moment ahead of the other. You get used to it, or you're sick."),
    ("cvc_minute_repeater", "engineering", "The Minute Repeater", "ranged", "weapon", "gun", "hunter_precise", A3, "It goes off, and then a minute later it goes off."),
]
R.GEAR_INPUTS = {
    "blacksmithing": {A1: {"bar_upsand": 10, "gem_eclipse_moonstone": 1}, A2: {"bar_treaty_iron": 12, "gem_wave_amber": 1}, A3: {"bar_oxblood": 14, "gem_court_garnet": 1, "upward_sand": 2}},
    "leatherworking": {A1: {"leather_dapple": 10, "bar_upsand": 2}, A2: {"leather_moss": 12, "bar_treaty_iron": 2}, A3: {"leather_moss": 14, "gem_court_garnet": 1, "upward_sand": 2}},
    "tailoring": {A1: {"bolt_evening_silk": 8, "gem_eclipse_moonstone": 1}, A2: {"bolt_evening_silk": 12, "gem_wave_amber": 1}, A3: {"bolt_oxblood_velvet": 8, "gem_court_garnet": 1, "upward_sand": 2}},
    "woodworking": {A1: {"plank_first_ash": 10, "bar_upsand": 2}, A2: {"plank_everdrift": 12, "gem_wave_amber": 1}},
    "jewelcrafting": {A1: {"bar_upsand": 3, "gem_eclipse_moonstone": 3}, A2: {"bar_treaty_iron": 3, "gem_wave_amber": 3}, A3: {"bar_oxblood": 3, "gem_court_garnet": 2, "upward_sand": 2}},
    "engineering": {A2: {"bar_treaty_iron": 6, "part_brass_escapement": 3}, A3: {"bar_oxblood": 8, "part_brass_escapement": 4, "gem_wave_amber": 2}},
}


def _build(ch, icd, eid, name, turns, mods, stacks, text, trig="on_weapon_swing"):
    return {"trigger": trig, "chance": ch, "icd": icd, "describe": text,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns, "potency": 0, "stat_mods": mods, "on_target": False, "max_stacks": stacks}}


#: the pieces that get better the longer a fight goes on: recipe -> what it does
PROCS = {
    "cvc_oxblood_warblade": _build(30, 0, "cvc_running_total", "Running Total", 8, {"attack_power": 24}, 6, "Your attacks have a 30% chance to add to the Running Total: 24 Attack Power for 8 turns, stacking up to 6 times."),
    "cvc_moonstone_ring": _build(30, 0, "cvc_moonrise", "Later and Later", 8, {"spell_power": 8}, 6, "Your damaging spells have a 30% chance to make it Later and Later: 8 Spell Power for 8 turns, stacking up to 6 times.", "on_damage_cast"),
    "cvc_garnet_signet": _build(30, 0, "cvc_not_wasted", "None of It Wasted", 8, {"healing_power": 14}, 6, "Your heals have a 30% chance to waste nothing: 14 Healing Power for 8 turns, stacking up to 6 times.", "on_heal_cast"),
    "cvc_amber_choker": _build(25, 0, "cvc_about_to_break", "About to Break", 8, {"crit_rating": 7}, 6, "Your attacks have a 25% chance to bring the wave on: 0.7% critical strike for 8 turns, stacking up to 6 times."),
    "cvc_oxblood_breastplate": _build(25, 0, "cvc_no_dents", "Won't Take a Dent", 8, {"armor_pct": 2}, 5, "When you're struck you have a 25% chance to harden: 2% more armour for 8 turns, stacking up to 5 times.", "on_damage_taken"),
}
R.PROCESS = [
    ("cvc_cure_dapple", "leatherworking", "Cure Dapplehide", {"leather_dapple_hide": 2}, "leather_dapple", 1, 302, None), ("cvc_cure_moss", "leatherworking", "Cure Greenback Hide", {"leather_moss_hide": 2}, "leather_moss", 1, 315, None),
    ("cvc_cut_wave_amber", "jewelcrafting", "Wave Amber", {"ore_seaglass": 2}, "gem_wave_amber", 1, 315, "jewelers_kit"), ("cvc_escapement", "engineering", "Brass Escapement", {"bar_upsand": 3, "ore_seaglass": 1}, "part_brass_escapement", 1, 315, None),
    ("cvc_grind_minute_dust", "enchanting", "Grind Sea-Glass", {"ore_seaglass": 2}, "minute_dust", 2, 305, None),
    ("cvc_velvet_bolt", "tailoring", "Bolt of Oxblood Velvet", {"bolt_evening_silk": 2, "herb_blackleaf_rose": 2}, "bolt_oxblood_velvet", 1, 320, None),
]


def _e(name, group, skill, stats, fam, inputs, icon=None, proc=None):
    title = name.split(": ")[1]
    rec = {"name": name, "title": title, "group": group, "family": fam, "tier": 6, "rank": 1, "level": 60, "skill": skill, "stats": stats, "hybrid": proc is None}
    if proc:
        rec["proc"] = proc
    return rec, icon, inputs


R.ENCHANTS = {
    "enchant_boots_good_time": _e("Enchant Boots: Making Good Time", "boots", 308, {"haste_rating": 5, "stamina": 2}, "cvc_good_time", {"minute_dust": 8, "gem_eclipse_moonstone": 1}, "enchant_scroll_boots_swift_greater"),
    "enchant_bracer_wound_up": _e("Enchant Bracer: Wound Up", "bracer", 312, {"attack_power": 10, "crit_rating": 3}, "cvc_wound_up", {"minute_dust": 8, "part_brass_escapement": 1}),
    "enchant_gloves_steady_tick": _e("Enchant Gloves: Steady Tick", "gloves", 314, {"haste_rating": 5, "hit_rating": 3}, "cvc_steady_tick", {"minute_dust": 10, "part_brass_escapement": 1}),
    "enchant_chest_borrowed_year": _e("Enchant Chest: Borrowed Year", "chest", 318, {"stamina": 11}, "cvc_borrowed_year", {"minute_dust": 12, "gem_court_garnet": 1}),
    "enchant_cloak_hour_to_spare": _e("Enchant Cloak: An Hour to Spare", "cloak", 316, {"dodge_rating": 3, "stamina": 3}, "cvc_hour_to_spare", {"minute_dust": 10, "upward_sand": 1}),
    "enchant_ring_second_hand": _e("Enchant Ring: Second Hand", "ring", 320, {"spell_power": 5, "haste_rating": 2}, "cvc_second_hand", {"minute_dust": 10, "gem_wave_amber": 1}, "enchant_scroll_gloves_agi_greater"),
    "enchant_weapon_same_again": _e("Enchant Weapon: Same Again", "weapon", 322, {}, "cvc_same_again", {"minute_dust": 14, "upward_sand": 4, "gem_court_garnet": 1}, None,
                                    {"trigger": "on_weapon_swing", "chance": 6, "icd": 5, "extra_attack": True, "describe": "6% chance on each attack to do it again at once. Can't happen again for 5 turns."}),
    "enchant_weapon_a_minute_ago": _e("Enchant Weapon: A Minute Ago", "weapon", 322, {}, "cvc_a_minute_ago", {"minute_dust": 14, "upward_sand": 4, "gem_eclipse_moonstone": 2}, None,
                                      {"trigger": "on_heal_cast", "chance": 10, "icd": 5, "smart_heal_pct": 25, "describe": "10% chance on each heal to put somebody back how they were a minute ago: your most wounded ally is healed for 25% as much. Can't happen again for 5 turns."}),
}
R.SEA_ENCHANT_FOUND = {"enchant_weapon_same_again": "The Keeper of the Stuck Hour", "enchant_weapon_a_minute_ago": "The Guest Who Brought It", "enchant_chest_borrowed_year": "The Ninth Dance", "enchant_ring_second_hand": "The Last Stroke"}

_c, HOUR = R._c, 3600
MEALS = {"cvc_meal_fern_stew": {"stamina": 22, "spirit": 18}, "cvc_meal_yesterdays_loaf": {"strength": 21, "agility": 21}, "cvc_meal_sunset_smelt": {"spell_power": 32, "intellect": 10}}
R.CONSUMABLES = [
    ("health_potions", _c("cvc_potion_minute_ago", "Potion of a Minute Ago", "health_potion", "It puts you back how you were. You'll still remember being hit.", effect_value=1850, effect_duration=0, level_multiplier=2.2, sell_price=800)),
    ("mana_potions", _c("cvc_potion_rested", "Potion of Having Slept", "mana_potion", "Eight hours, in a small bottle. You'll want your breakfast.", effect_value=1850, effect_duration=0, level_multiplier=2.0, sell_price=800)),
    ("elixirs", _c("cvc_elixir_haste", "Elixir of the Early Start", "elixir", "+60 Haste Rating for 30 minutes. Battle elixir: one at a time.", buff_category="battle", sell_price=240, stat_bonuses={"haste_rating": 60})),
    ("elixirs", _c("cvc_elixir_oxblood", "Oxblood Elixir", "elixir", "+45 Attack Power and +20 Critical Strike Rating for 30 minutes. Battle elixir: one at a time.", buff_category="battle", sell_price=240,
                   stat_bonuses={"attack_power": 45, "crit_rating": 20})),
    ("elixirs", _c("cvc_flask_upward_sand", "Flask of Upward Sand", "elixir", "+80 Haste Rating and +20 Stamina for 1 hour. Flask (guardian).", buff_category="guardian", sell_price=2200, effect_duration=HOUR,
                   stat_bonuses={"haste_rating": 80, "stamina": 20})),
    ("elixirs", _c("cvc_flask_borrowed_year", "Flask of the Borrowed Year", "elixir", "+45 Stamina and +240 Armor for 1 hour. Flask (guardian).", buff_category="guardian", sell_price=2200, effect_duration=HOUR,
                   stat_bonuses={"stamina": 45, "armor": 240})),
    ("cooked_drinks", _c("cvc_drink_violet_cordial", "Lantern Violet Cordial", "drink", "It's still lit when you drink it. Restores mana over 36 seconds while you rest, and leaves you refreshed (+15 Intellect, +4 Mana per turn) for 1 hour. A drink's "
                         "buff stacks with a meal's.", effect_value=2400, effect_duration=36, cooldown_seconds=2, sell_price=120, buff_category="drink", stat_bonuses={"intellect": 15, "mp5": 4}, buff_duration=HOUR)),
]
for _i, _n, _d in (("cvc_meal_fern_stew", "First Fern Stew", "It's the first stew that there ever was, and Hearth-Mother Aiyana's never changed it."),
                   ("cvc_meal_yesterdays_loaf", "Yesterday's Loaf", "It comes out of the oven a day old, and it's still warm. The steam goes down."),
                   ("cvc_meal_sunset_smelt", "Smelt at Sunset", "Fry them quick, or it gets dark.")):
    R.CONSUMABLES.append(("cooked_meals", _c(_i, _n, "meal", f"{_d} Restores health over 30 seconds while you rest, and leaves you well fed ({R._food(MEALS[_i])}) for 1 hour.", effect_value=2200, effect_duration=30, cooldown_seconds=2,
                                             sell_price=130, buff_category="food", stat_bonuses=dict(MEALS[_i]), buff_duration=HOUR)))
R.CONSUMABLE_RECIPES = [
    ("cvc_brew_minute_ago", "alchemy", "cvc_potion_minute_ago", 1, 305, {"herb_first_fern": 2, "vial_crystal": 1}), ("cvc_brew_rested", "alchemy", "cvc_potion_rested", 1, 315, {"herb_stopped_clock": 1, "herb_lantern_violet": 2, "vial_crystal": 1}),
    ("cvc_brew_early_start", "alchemy", "cvc_elixir_haste", 1, 312, {"herb_lantern_violet": 2, "herb_first_fern": 1, "vial_crystal": 1}), ("cvc_brew_oxblood", "alchemy", "cvc_elixir_oxblood", 1, 320, {"herb_blackleaf_rose": 2, "herb_rustflower": 1, "vial_crystal": 1}),
    ("cvc_brew_flask_sand", "alchemy", "cvc_flask_upward_sand", 1, 322, {"herb_stopped_clock": 4, "herb_blackleaf_rose": 2, "upward_sand": 2, "vial_crystal": 1}),
    ("cvc_brew_flask_year", "alchemy", "cvc_flask_borrowed_year", 1, 322, {"herb_rustflower": 4, "herb_blackleaf_rose": 2, "upward_sand": 2, "vial_crystal": 1}),
    ("cvc_cook_cordial", "cooking", "cvc_drink_violet_cordial", 2, 305, {"herb_lantern_violet": 2, "cook_water": 1}), ("cvc_cook_fern_stew", "cooking", "cvc_meal_fern_stew", 2, 305, {"fish_unfinished_carp": 2, "herb_first_fern": 1, "salt": 1}),
    ("cvc_cook_loaf", "cooking", "cvc_meal_yesterdays_loaf", 2, 315, {"fish_stair_loach": 2, "cook_spice": 1}), ("cvc_cook_smelt", "cooking", "cvc_meal_sunset_smelt", 2, 318, {"fish_sunset_smelt": 2, "salt": 1}),
]


#: consumable -> (the bottle or the plate it's made from, hue, colour, brightness)
BOTTLES = {"cvc_potion_minute_ago": ("sea_potion_sunweed", .97, 1.1, 1.0), "cvc_potion_rested": ("sea_potion_kelpheart", .62, 1.1, 1.0), "cvc_elixir_haste": ("sea_elixir_tides", .78, 1.0, 1.1), "cvc_elixir_oxblood": ("sea_elixir_deep_sight", .98, 1.3, .8),
           "cvc_flask_upward_sand": ("sea_flask_darklight", .13, 1.1, 1.1), "cvc_flask_borrowed_year": ("sea_flask_deep", .02, .8, .95), "cvc_drink_violet_cordial": ("sea_drink_sunweed_tea", .77, 1.0, 1.0),
           "cvc_meal_fern_stew": ("sea_meal_lanternfish_chowder", .28, .8, 1.05), "cvc_meal_yesterdays_loaf": ("sea_meal_trevally_steak", .09, .7, 1.1), "cvc_meal_sunset_smelt": ("sea_meal_coral_trout", .08, 1.2, 1.05)}


def paint():
    """Our own pictures, turned to these colours. One that's already there is left alone, so a cut sheet stays."""
    import numpy as np
    from PIL import Image
    jobs = {(f"assets/gathering_nodes/{f}", n): v for (f, n), v in ICONS.items()}
    jobs.update({("assets/icons/consumables", n): v for n, v in BOTTLES.items()})
    for (folder, name), (src, hue, sat, val) in jobs.items():
        out = ROOT / folder / f"{name}.png"
        if out.exists():
            continue
        im = Image.open(ROOT / folder / f"{src}.png").convert("RGBA")
        alpha = im.getchannel("A")
        hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(float)
        hsv[..., 0] = hue * 255
        hsv[..., 1] = np.clip(np.maximum(hsv[..., 1], 60) * sat, 0, 255)
        hsv[..., 2] = np.clip(hsv[..., 2] * val, 0, 255)
        new = Image.fromarray(hsv.astype("uint8"), "HSV").convert("RGB")
        new = Image.blend(im.convert("RGB"), new, .78)
        new.putalpha(alpha)
        new.save(out)


def main():
    paint()
    bad = M.check()
    if bad:
        print("PROBLEMS:\n  " + "\n  ".join(bad))
        return 1
    M.CLAM_PEARLS = M.load("data/gathering/gem_drops.json")["drops"]["ore_giant_clam"]
    silk = M.load("data/crafting/recipes.json")["professions"]["tailoring"]["recipes"].get("sea_bolt_sea_silk")
    M.SEA_DROPS = {}
    M.write()
    cr = M.load("data/crafting/recipes.json")               # the sea's writer puts its own bolt in, so it goes back as it was
    cr["professions"]["tailoring"]["recipes"].update({"sea_bolt_sea_silk": silk, "cvc_bolt_evening_silk": {
        "name": "Bolt of Evening Silk", "skill_required": 305, "skill_range": [305, 320, 330, 340], "source": "trainer", "inputs": {"cloth_evening_silk": 3},
        "output": {"kind": "material", "material_id": "bolt_evening_silk"}}})
    M.save("data/crafting/recipes.json", cr)
    mob = M.load("data/creatures/sea_mob_materials.json")
    mob["materials"].update({k: {"name": MATERIALS[k][0], **v} for k, v in DROPS.items()})
    M.save("data/creatures/sea_mob_materials.json", mob)
    gd = M.load("data/gathering/gem_drops.json")
    gd["drops"].update(VEINS)
    M.save("data/gathering/gem_drops.json", gd)
    from world.zone_keys import zone_key
    nd = M.load("data/gathering/node_pools.json")
    for zone, (table, fish) in POOLS.items():
        nd["zones"].setdefault(zone_key(zone), {"slots": 24, "active_percent": 0.42}).update(caverns=True, table=dict(table), fishing={"slots": 6, "active_percent": 0.5, "table": dict(fish)})
    M.save("data/gathering/node_pools.json", nd)
    # ---- the recipes, by the sea's writer, and then the pieces that build
    bad = []
    docs, picks, en, mats, cd = R.build(bad)
    if bad:
        print("PROBLEMS:\n  " + "\n  ".join(bad))
        return 1
    n = 0
    for d in docs.values():
        for book in ([p["recipes"] for p in d["professions"].values()] if "professions" in d else [d["recipes"]]):
            for rid in [g[0] for g in R.GEAR if g[1] == "jewelcrafting" and g[0] in book]:
                book[rid]["tool"] = "jewelers_kit"
            for rid, pr in PROCS.items():
                if rid in book:
                    book[rid]["output"]["item"]["proc"] = dict(pr)
                    n += 1
    if n != len(PROCS):
        print(f"PROBLEMS: {n} of {len(PROCS)} effects found their recipe")
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p, d in (("data/items/crafted_icons.json", picks), ("data/enchanting/enchants.json", en), ("data/gathering/materials.json", mats), ("data/consumables/consumable_types.json", cd)):
        R.save(p, d)
    print(f"the Caverns' crafting: {len(MATERIALS)} materials, {len(R.GEAR)} pieces of gear, {len(R.PROCESS)} to work them, {len(R.ENCHANTS)} enchantments, {len(R.CONSUMABLES)} brews and meals")
    return 0


if __name__ == "__main__":
    sys.exit(main())
