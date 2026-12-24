#!/usr/bin/env python3
"""Raid crafting for tier one: every profession, all three raids. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_raid_crafting.py          (check only)
    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_raid_crafting.py --write

Kyle, 14 Dec 2026: "Feel free to expand out raid crafting a lot. For all professions bro!", with "325 is cap for T1",
"Rank 4 of old families" for runes, and for the brewing and cooking "You can add a few more that's fine."

WHERE IT COMES FROM
  * each raid's own material, off its trash (world/raid.trash_drops): Storm-Forged Ingot (the Underforge),
    Zero-Glass (Gallery Zero) and Stormtide Pearl (the Sunless Call), registered here as crafting reagents;
  * the sky's and the sea's top materials beside it, all of which can be had (world/crafting_sources).

HOW YOU FIND THE PATTERNS
  * NAMED: Gallery Zero's and the Sunless Call's bosses each carry one of their own (data/professions/
    recipe_finds.json "creatures", the way the Underforge's eight do: tools/build_underforge_patterns.py);
  * THE RAID'S POOL: everything else here is in the raid's pool (recipe_finds.json "raids"), which its bosses and its
    trash drop now and then (world/raid.roll_pattern). None of it is taught by a trainer or found anywhere else, so
    it's all listed "exclusive" too (out of the anonymous drop pool).

WHAT'S IN IT, PER RAID
  * gear patterns for the six gear trades (no single-school piece: Kyle wants a school piece to boost two schools a
    class casts together, and no identity does that, so the casters' pieces are general spell power): item level 72 epics, a step under the bosses' own 75s, in slots and roles
    the bosses' pools are thin on. Trinkets, totems, idols and librams carry procs that grow with gear and say their
    chance and cooldown (Kyle's rule for loot at this level);
  * enchantments: stat ones and procs, every proc scaling, read off scrolls like every other;
  * alchemy and cooking: flasks, elixirs, potions, meals and a feast. Each needs its own icon (Kyle: one icon per
    item), so one with no icon on disk yet is held back, recipe and all, and listed as waiting on art;
  * runecrafting: a fourth rank of nine existing rune families, raid only, level 60, with about twice rank three's
    upside AND twice its cost, so it's a choice for a build and not a straight upgrade (Kyle, 14 Dec 2026). Each raid
    tints its own (tools/slice_rune_sheets.tint over the family's art).
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_sea_recipes as SR  # noqa: E402
import build_sea_patterns as SP  # noqa: E402

A, W = "armor", "weapon"
EPIC = 72
SKILL = 325            # the tier one cap (Kyle, 14 Dec 2026)
UF, GZ, SC, FB = "underforge", "gallery_zero", "sunless_call", "fallen_bluff"
INGOT, GLASS, PEARL, EMBER = "storm_forged_ingot", "zero_glass", "stormtide_pearl", "eclipse_ember"
MAT = {UF: INGOT, GZ: GLASS, SC: PEARL, FB: EMBER}

#: the two newer raid materials, crafting reagents from now on (their loot files already drop them)
REAGENTS = {
    GLASS: {"name": "Zero-Glass", "material_type": "mob_reagent", "profession": "trade_goods", "tier": "endgame",
            "stack_limit": 20, "sell_price": 1200, "icon_id": "zero_glass", "source": "raid",
            "description": "Violet glass prised from the antechamber's walls. It's older than the Underdark around it, "
                           "and it's still warm."},
    PEARL: {"name": "Stormtide Pearl", "material_type": "mob_reagent", "profession": "trade_goods", "tier": "endgame",
            "stack_limit": 20, "sell_price": 1200, "icon_id": "stormtide_pearl", "source": "raid",
            "description": "A pearl from the vortex, grey as a storm cloud. Hold it up and there's lightning moving "
                           "inside it."},
    EMBER: {"name": "Eclipse Ember", "material_type": "mob_reagent", "profession": "trade_goods", "tier": "endgame",
            "stack_limit": 20, "sell_price": 1600, "icon_id": "eclipse_ember", "source": "raid",
            "description": "A coal that burns black, with a thin gold edge. It was the sun's, and it wants to go back."},
}

# ------------------------------------------------------------------------------------------------------------ procs
def proc(trigger, chance, icd, text, **keys):
    p = {"trigger": trigger, "chance": chance, "icd": icd, "describe": text}
    p.update(keys)
    return p


def buff(trigger, chance, icd, eid, name, turns, mods, text):
    return {"trigger": trigger, "chance": chance, "icd": icd, "describe": text,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns,
                             "stat_mods": mods, "on_target": False}}


def hot(trigger, chance, icd, eid, name, turns, coef, text):
    return {"trigger": trigger, "chance": chance, "icd": icd, "describe": text,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "hot", "duration": turns,
                             "heal_total": 0, "heal_power_coef": coef, "on_healed": True, "on_target": False}}


# ------------------------------------------------------------------------------------------------------------- gear
#: (id, raid, trade, name, slot, kind, type, identity, named boss or None for the raid's pool, flavour, proc or None)
GEAR = [
    # ---- the Underforge's pool (its eight bosses already carry one each)
    ("uf_thunderwrought_bulwark", UF, "blacksmithing", "Thunderwrought Bulwark", "off_hand", W, "shield",
     "shield_tank", None,
     "Faced with storm-steel and riveted to a granite core. Lightning that hits it goes looking for somewhere else.",
     None),
    ("uf_forgewarden_sabatons", UF, "blacksmithing", "Forgewarden's Sabatons", "feet", A, "plate", "strength_haste",
     None, "Built for standing in the pour all shift. The soles are still scorched in the shape of the floor grate.",
     None),
    ("uf_skald_line_torc", UF, "jewelcrafting", "Torc of the Skald-Lines", "neck", A, None, "high_healer", None,
     "A twist of storm-steel with every skald's name stamped along it, the newest nearest the clasp.", None),
    ("uf_first_house_seal_ring", UF, "jewelcrafting", "Seal-Ring of the First House", "ring", A, None,
     "strength_hit", None,
     "The house's mark cut deep into the bezel. Press it into wax and the wax comes away warm.", None),
    ("uf_galvanic_coil", UF, "engineering", "Galvanic Coil", "trinket", A, None, "caster", None,
     "A spool of storm-steel wire that never quite stops humming. Don't wear it near your teeth.",
     proc("on_damage_cast", 12, 4, "Your damaging spells have a 12% chance to Discharge, striking up to two other "
          "enemies for 35% as much as nature damage. Can't happen again for 4 turns.",
          splash_damage={"pct": 0.35, "school": "nature", "max_targets": 2})),
    ("uf_stormstep_slippers", UF, "tailoring", "Stormstep Slippers", "feet", A, "cloth", "caster_crit", None,
     "Stormweave over cork, so the floor's charge never reaches the feet. Mostly.", None),
    ("uf_ingot_handlers_grips", UF, "leatherworking", "Ingot-Handler's Grips", "hands", A, "leather", "feral", None,
     "Thick chimera hide, double stitched, for lifting bars straight out of the quench.", None),
    ("uf_stormoak_greatbow", UF, "woodworking", "Stormoak Greatbow", "ranged", W, "bow", "hunter_precise", None,
     "Strung with drawn storm-steel. The arrow leaves with a crack you feel in your back teeth.", None),

    # ---- Gallery Zero: each boss's own, then the raid's pool
    ("gz_overseers_survey_mantle", GZ, "tailoring", "Overseer's Survey Mantle", "shoulder", A, "cloth",
     "precise_caster", "Overseer Sannoreth",
     "Cut to her pattern, with the survey marks she stitched into her own shoulders sewn in glass thread.", None),
    ("gz_counterparts_hauberk", GZ, "leatherworking", "Counterpart's Mirrored Hauberk", "chest", A, "mail", "hunter",
     "The Counterpart",
     "Scale backed with zero-glass, so every scale shows someone a little like you. Nobody likes the way they move.",
     None),
    ("gz_hinge_pin_maul", GZ, "blacksmithing", "Hinge-Pin Maul", "main_hand", W, "mace_2h", "strength", "The Hinge",
     "The head is one of the Inner Door's own pins, hammered round. It still wants to turn.", None),
    ("gz_lattice_cut_choker", GZ, "jewelcrafting", "Lattice-Cut Choker", "neck", A, None, "caster_crit", None,
     "Zero-glass cut to the lattice's own angles. Look down through it and the floor goes on a long way.", None),
    ("gz_band_of_the_second_face", GZ, "jewelcrafting", "Band of the Second Face", "ring", A, None, "rogue_crit",
     None, "There's a face in the glass, and it's yours, and it's looking a moment behind you.", None),
    ("gz_zero_glass_seer_lenses", GZ, "engineering", "Zero-Glass Seer's Lenses", "head", A, "cloth", "sturdy_caster", None,
     "Two lenses of violet glass on a brass frame. Everything looks older through them, including your friends.",
     None),
    ("gz_surveyors_compass", GZ, "engineering", "Surveyor's Compass", "trinket", A, None, "healer", None,
     "Its needle points at whoever's hurt worst. It took the surveyors a long time to work out what it was for.",
     hot("on_heal_cast", 15, 3, "gz_compass_mended", "Found", 4, 0.45,
         "Your heals have a 15% chance to leave the ally Found, healing them again over 4 turns, growing with your "
         "healing power. Can't happen again for 3 turns.")),
    ("gz_violet_glass_wand", GZ, "woodworking", "Violet-Glass Wand", "ranged", W, "wand", "death", None,
     "Stormoak with a rod of zero-glass down its heart. What comes out the end is older than the wand.", None),
    ("gz_libram_of_the_inner_door", GZ, "woodworking", "Libram of the Inner Door", "ranged", W, "libram",
     "crusader", None, "Oak boards round pages of glass. The last page is a door, and it's shut.",
     buff("on_damage_or_heal_cast", 12, 5, "gz_libram_held", "The Door Holds", 3, {"healing_done_pct": 6,
                                                                                  "damage_dealt_pct": 6},
          "Your spells and attacks have a 12% chance to make the Door Hold: 6% more damage and healing for 3 turns. "
          "Can't happen again for 5 turns.")),
    ("gz_breach_runners_treads", GZ, "leatherworking", "Breach-Runner's Treads", "feet", A, "leather", "agility",
     None, "Soft soles for the long stair. The runners who wore them never let their footsteps echo.", None),
    ("gz_doorwatch_pauldrons", GZ, "blacksmithing", "Doorwatch Pauldrons", "shoulder", A, "plate", "tank", None,
     "Plate in the Colossus's own shape, scaled down. The glass inlay catches light from nowhere.", None),

    # ---- the Sunless Call: each boss's own, then the raid's pool
    ("sc_cloak_of_nine_voices", SC, "tailoring", "Cloak of Nine Voices", "back", A, "cloth", "spirit_healer",
     "The Chorus of Nine",
     "Nine threads of pearl-grey silk, one for each voice. In a quiet room you can hear them hum.", None),
    ("sc_tidewardens_helm", SC, "blacksmithing", "Tidewarden's Helm", "head", A, "plate", "shield_tank",
     "Tidewarden Ssarath",
     "A full helm in the naga's old style, crested like a wave about to break. It's always a little damp inside.",
     None),
    ("sc_drowning_hand_gauntlets", SC, "leatherworking", "Drowning-Hand Gauntlets", "hands", A, "mail",
     "hunter_crit", "The Drowning Hand",
     "Mail cuffs over sharkskin, the fingers long and webbed. Whatever you grab, you keep.", None),
    ("sc_ysandras_tidecalling_totem", SC, "woodworking", "Ysandra's Tidecalling Totem", "ranged", W, "totem",
     "tide_healer", "High Tidecaller Ysandra",
     "Driftwood carved into a cresting wave, a stormtide pearl set in its curl. It's never dry.",
     proc("on_heal_cast", 12, 4, "Your heals have a 12% chance to call the Tide, carrying them to up to two other "
          "allies for 30% as much. Can't happen again for 4 turns.", splash_heal={"pct": 0.3, "max_targets": 2})),
    ("sc_shadow_tempered_fang", SC, "blacksmithing", "Shadow-Tempered Fang", "main_hand", W, "dagger", "rogue_crit",
     "Shadow of Tethys",
     "Quenched in the black water under the Hush. It's colder than the room, and it doesn't reflect anything.", None),
    ("sc_stormtide_pendant", SC, "jewelcrafting", "Stormtide Pendant", "neck", A, None, "shield_tank", None,
     "A single grey pearl on a chain of sylvanite. When something hits you, the lightning inside it flinches.", None),
    ("sc_drowned_signet", SC, "jewelcrafting", "Drowned Signet", "ring", A, None, "spirit_caster", None,
     "A drowned captain's ring, reset with a stormtide pearl. The crest on it belonged to a fleet nobody remembers.",
     None),
    ("sc_pressure_chronometer", SC, "engineering", "Pressure Chronometer", "trinket", A, None, "tank_any", None,
     "A diver's watch that measures the weight above you instead of the time. It's never been wrong.",
     proc("on_damage_taken", 12, 5, "When you're struck, a 12% chance to Equalise: a ward absorbs 40% as much as the "
          "blow you just took, for 3 turns. Can't happen again for 5 turns.",
          shield_pct={"pct": 0.4, "name": "Equalised", "duration": 3})),
    ("sc_vortex_spring_crossbow", SC, "engineering", "Vortex-Spring Crossbow", "ranged", W, "crossbow", "deadeye",
     None, "Wound by a spring that turns the way the vortex does. It never needs cranking twice.", None),
    ("sc_undertow_robe", SC, "tailoring", "Undertow Robe", "chest", A, "cloth", "haste_caster", None,
     "Grey silk that drags at your ankles like water going out. Spells come off it fast, as if pulled.", None),
    ("sc_deepkelp_leggings", SC, "leatherworking", "Deepkelp Leggings", "legs", A, "leather", "bear", None,
     "Ironkelp cured and quilted in layers. Something heavy has to push a long way to get through.", None),
    ("sc_wavebreaker_vambraces", SC, "blacksmithing", "Wavebreaker Vambraces", "wrist", A, "plate", "plate_healer",
     None, "Sylvanite bracers ridged like a breakwater. Water never gets past the wrist.", None),
    ("sc_idol_of_the_stormtide", SC, "woodworking", "Idol of the Stormtide", "ranged", W, "idol", "feral", None,
     "A little carved seal with a grey pearl for an eye. Rub it before a fight and you'll feel the swell.",
     buff("on_weapon_swing", 15, 4, "sc_idol_swell", "The Swell", 3, {"damage_dealt_pct": 8},
          "Your attacks have a 15% chance to catch the Swell: 8% more damage for 3 turns. Can't happen again for 4 "
          "turns.")),

    # ---- the Fallen Bluff: one a boss, fourteen in all, over the six trades (23 Dec 2026)
    ("fb_lift_gang_harness", FB, "leatherworking", "Lift-Gang Harness", "chest", A, "leather", "agility", "The Lift-Warden",
     "It's got a ring on the back for the rope, and you'll want to keep the ring.", None),
    ("fb_three_headed_torc", FB, "jewelcrafting", "Three-Headed Torc", "neck", A, None, "feral", "The Hungering Pack",
     "A wolf, a lion and a kodo, and each of them has got hold of the next one's ear.", None),
    ("fb_tanners_masterpiece", FB, "tailoring", "The Tanner's Masterpiece", "chest", A, "cloth", "shadow", "Skorrag the Tanner",
     "It's cloth. Everybody asks, so it's written on the label.", None),
    ("fb_nahari_recurve", FB, "woodworking", "Recurve of the Risen Huntress", "ranged", W, "bow", "hunter_crit",
     "Nahari, the Huntress Who Rises", "It's been broken twice and it's grown back stronger both times.", None),
    ("fb_strung_totem", FB, "woodworking", "The Strung Totem", "ranged", W, "totem", "tide_healer", "Oroken, the Strung Shaman",
     "It hangs from your belt on four little chains, and it's never still.",
     hot("on_heal_cast", 15, 3, "fb_strung_totem", "Strung Up", 4, 0.5,
         "Your heals have a 15% chance to leave the ally Strung Up, healing them again over 4 turns, growing with your healing "
         "power. Can't happen again for 3 turns.")),
    ("fb_foresight_goggles", FB, "engineering", "Foresight Goggles", "head", A, "leather", "nature", "The Vision-Drinker",
     "They show you the next second of everything. It's mostly people blinking.", None),
    ("fb_mothers_embrace", FB, "leatherworking", "The Mother's Embrace", "chest", A, "mail", "mail_caster", "The Mourning Mother",
     "It does up at the back, by itself, and it gives you a squeeze.", None),
    ("fb_choir_robe", FB, "tailoring", "Robe for One Voice", "chest", A, "cloth", "high_healer", "The Choir of Elders",
     "The same cut as theirs with three of the necks left out.", None),
    ("fb_little_wheel", FB, "engineering", "The Little Wheel", "trinket", A, None, "strength", "The Ancestor-Engine",
     "It goes round when you hit things. There's nobody on this one, and it was checked.",
     proc("on_weapon_swing", 14, 4, "Your attacks have a 14% chance to bring the Little Wheel round: a free attack at once. Can't "
          "happen again for 4 turns.", extra_attack=True)),
    ("fb_first_flower_ring", FB, "jewelcrafting", "Ring of the First Flower", "ring", A, None, "high_healer",
     "Neyani Gloomwalker, the Unbloomed", "The stone's cut like a bud, and there's a line of light down the middle where it's started to open.", None),
    ("fb_gag_of_iron", FB, "blacksmithing", "The Iron Gag", "head", A, "plate", "tank", "The Totem of Mouths",
     "It's a very good helm, and whoever's in it can't be heard complaining.", None),
    ("fb_butchers_block", FB, "blacksmithing", "The Butcher's Block", "off_hand", W, "shield", "shield_tank",
     "Vorghast, the Butcher of the Bluff", "It's had a lot of practice being hit with something sharp.", None),
    ("fb_matrons_hooks", FB, "blacksmithing", "The Matron's Good Hooks", "main_hand", W, "fist_weapon", "rogue_crit",
     "Ixaveth, Mother of Hooks", "They're sold as a set and she'd be cross if you lost one.", None),
    ("fb_runespear_haft", FB, "blacksmithing", "Runespear, Reforged", "main_hand", W, "polearm", "strength_crit",
     "Cairne Bloodhoof, Unmade", "It's made to his grandfather's pattern, for whoever has to go up there next.", None),
]

#: a trade's inputs for one raid's piece, before the slot's share (tools/build_sea_patterns.SHARE)
def gear_inputs(trade, raid):
    m = MAT[raid]
    extra = {UF: {}, GZ: {"gem_deepglass_lens": 2}, SC: {"gem_lagoon_pearl": 2}, FB: {"gem_glacier_sapphire": 4}}[raid]
    base = {
        "blacksmithing": {"bar_sylvanite": 14, m: 6, "gem_glacier_sapphire": 2},
        "tailoring": {"bolt_chronoweave": 12, m: 4, "gem_glacier_sapphire": 2},
        "leatherworking": {"leather_chimera": 8, "leather_leviathan_scale": 6, m: 5},
        "engineering": {"bar_sylvanite": 8, "part_pressure_valve": 4, m: 6, "gem_glacier_sapphire": 2},
        "woodworking": {"plank_stormoak": 14, m: 5, "gem_glacier_sapphire": 2},
        "jewelcrafting": {"bar_sylvanite": 5, "gem_glacier_sapphire": 3, m: 5},
    }[trade]
    out = dict(base)
    if trade in ("jewelcrafting", "engineering"):
        out.update(extra)
    return out


SHARE = {**SP.SHARE, "neck": 0.8, "ring": 0.7, "trinket": 0.9, "wrist": 0.55, "back": 0.6}

# ----------------------------------------------------------------------------------------------------- enchantments
#: enchantment id -> (raid, record for enchants.json, inputs). Every proc grows with what it rides (the blow, the
#: heal, the healing power, a share of the damage) and says its chance and cooldown.
def _ench(name, title, group, skill, stats, hybrid=True, pr=None):
    rec = {"name": name, "title": title, "group": group, "family": "raid_" + title.lower().replace(" ", "_")
           .replace("'", "").replace("-", "_"), "tier": 6, "rank": 1, "level": 60, "skill": skill,
           "stats": dict(stats), "hybrid": hybrid}
    if pr:
        rec["proc"] = pr
    return rec


ENCHANTS = {
    "enchant_weapon_thunderwrought": (UF, _ench(
        "Enchant Weapon: Thunderwrought", "Thunderwrought", "weapon", 325, {}, False,
        proc("on_weapon_swing", 12, 3, "Your attacks have a 12% chance to be Thunderwrought, arcing into up to two "
             "other enemies for 40% as much as nature damage. Can't happen again for 3 turns.",
             splash_damage={"pct": 0.4, "school": "nature", "max_targets": 2})),
        {"umbral_dust": 14, "eclipse_essence": 4, INGOT: 3}),
    "enchant_shield_gate_ward": (UF, _ench(
        "Enchant Shield: Gate-Ward", "Gate-Ward", "shield", 323, {"stamina": 4}, True,
        proc("on_block", 25, 5, "When you block, a 25% chance the Gate-Ward rises: a ward absorbs 40% as much as the "
             "blow you blocked, for 3 turns. Can't happen again for 5 turns.",
             shield_pct={"pct": 0.4, "name": "Gate-Ward", "duration": 3})),
        {"umbral_dust": 12, "eclipse_shard": 2, INGOT: 3}),
    "enchant_gloves_forgehand": (UF, _ench(
        "Enchant Gloves: Forgehand", "Forgehand", "gloves", 321, {"strength": 9, "hit_rating": 6}),
        {"umbral_dust": 10, "eclipse_essence": 2, INGOT: 2}),
    "enchant_bracer_skald_song": (UF, _ench(
        "Enchant Bracer: Skald-Song", "Skald-Song", "bracer", 321, {"healing_power": 16, "spirit": 5}),
        {"umbral_dust": 10, "eclipse_essence": 2, INGOT: 2}),

    "enchant_2h_mirrorstroke": (GZ, _ench(
        "Enchant 2H Weapon: Mirrorstroke", "Mirrorstroke", "2h", 325, {"stamina": 6}, True,
        proc("on_crit", 15, 4, "Your critical strikes have a 15% chance to be Mirrored: a free attack at once. "
             "Can't happen again for 4 turns.", extra_attack=True)),
        {"umbral_dust": 16, "eclipse_essence": 4, GLASS: 3}),
    "enchant_cloak_counterparts_veil": (GZ, _ench(
        "Enchant Cloak: Counterpart's Veil", "Counterpart's Veil", "cloak", 323, {"stamina": 5}, True,
        proc("on_damage_taken", 10, 6, "When you're struck, a 10% chance the Veil takes your place: a ward absorbs "
             "50% as much as the blow you just took, for 3 turns. Can't happen again for 6 turns.",
             shield_pct={"pct": 0.5, "name": "Counterpart's Veil", "duration": 3})),
        {"umbral_dust": 12, "eclipse_shard": 2, GLASS: 3}),
    "enchant_ring_lattice": (GZ, _ench(
        "Enchant Ring: Lattice", "Lattice", "ring", 321, {"spell_power": 6, "intellect": 3}),
        {"umbral_dust": 8, "eclipse_essence": 2, GLASS: 2}),
    "enchant_off_hand_zero_sight": (GZ, _ench(
        "Enchant Off-Hand: Zero-Sight", "Zero-Sight", "off_hand", 322, {"spell_power": 10, "intellect": 5}),
        {"umbral_dust": 10, "eclipse_essence": 3, GLASS: 2}),

    "enchant_weapon_undertow_hymn": (SC, _ench(
        "Enchant Weapon: Undertow Hymn", "Undertow Hymn", "weapon", 325, {}, False,
        hot("on_heal_cast", 12, 4, "ench_sc_undertow_hymn", "Undertow Hymn", 4, 0.4,
            "Your heals have a 12% chance to sing the Undertow Hymn over the ally, healing them again over 4 turns, "
            "growing with your healing power. Can't happen again for 4 turns.")),
        {"pearl_dust": 14, "tide_essence": 4, PEARL: 3}),
    "enchant_weapon_drowning_grip": (SC, _ench(
        "Enchant Weapon: Drowning Grip", "Drowning Grip", "weapon", 324, {}, False,
        proc("on_weapon_swing", 15, 3, "Your attacks have a 15% chance to take a Drowning Grip, healing you for 25% "
             "of the damage they deal. Can't happen again for 3 turns.", leech_pct=0.25)),
        {"pearl_dust": 14, "tide_essence": 4, PEARL: 3}),
    "enchant_chest_stormtide": (SC, _ench(
        "Enchant Chest: Stormtide", "Stormtide", "chest", 322, {"stamina": 8, "intellect": 6, "spirit": 6}),
        {"pearl_dust": 12, "tide_essence": 3, PEARL: 2}),
    "enchant_boots_riptide_stride": (SC, _ench(
        "Enchant Boots: Riptide Stride", "Riptide Stride", "boots", 321, {"agility": 8, "stamina": 8}),
        {"pearl_dust": 10, "tide_essence": 2, PEARL: 2}),
    # (no leg or shoulder enchant: those come from reputation, Kyle 11 Dec 2026)
    "enchant_gloves_pearl_divers_touch": (SC, _ench(
        "Enchant Gloves: Pearl-Diver's Touch", "Pearl-Diver's Touch", "gloves", 322,
        {"spell_power": 10, "spell_hit_rating": 5}),
        {"pearl_dust": 12, "tide_essence": 3, PEARL: 2}),

    "enchant_weapon_corona": (FB, _ench(
        "Enchant Weapon: Corona", "Corona", "weapon", 325, {}, False,
        buff("on_crit", 18, 1, "ench_fb_corona", "Corona", 4, {"damage_dealt_pct": 2},
             "Your critical strikes have an 18% chance to light the Corona: 2% more damage for 4 turns, stacking up to 3 times. Can't "
             "happen again for 1 turn.")),
        {"umbral_dust": 16, "eclipse_essence": 5, EMBER: 3}),
    "enchant_shield_last_post": (FB, _ench(
        "Enchant Shield: Last Post", "Last Post", "shield", 324, {"stamina": 5}, True,
        buff("on_block", 25, 1, "ench_fb_last_post", "Last Post", 4, {"armor_pct": 4},
             "When you block, a 25% chance to hold the Last Post: 4% more armour for 4 turns, stacking up to 3 times. Can't happen "
             "again for 1 turn.")),
        {"umbral_dust": 14, "eclipse_shard": 3, EMBER: 3}),
    "enchant_chest_eleventh_name": (FB, _ench(
        "Enchant Chest: The Last Name", "The Last Name", "chest", 323, {"stamina": 14, "strength": 6, "agility": 6}),
        {"umbral_dust": 12, "eclipse_shard": 2, EMBER: 2}),
    "enchant_boots_long_stair": (FB, _ench(
        "Enchant Boots: The Long Stair", "The Long Stair", "boots", 322, {"stamina": 12, "haste_rating": 6}),
        {"umbral_dust": 12, "eclipse_essence": 3, EMBER: 2}),
    "enchant_ring_black_sun": (FB, _ench(
        "Enchant Ring: Black Sun", "Black Sun", "ring", 322, {"attack_power": 12, "hit_rating": 4}),
        {"umbral_dust": 10, "eclipse_essence": 3, EMBER: 2}),
}
for _k in ("enchant_weapon_corona", "enchant_shield_last_post"):
    ENCHANTS[_k][1]["proc"]["apply_effect"]["max_stacks"] = 3

#: a group with no scroll art of its own borrows the one for its stat, as the existing ones do
SCROLL = {"enchant_ring_black_sun": "enchant_scroll_weapon_sp_greater", "enchant_ring_lattice": "enchant_scroll_weapon_sp_greater",
          "enchant_off_hand_zero_sight": "enchant_scroll_bracer_int_greater"}

# ----------------------------------------------------------------------------------------------------- consumables
#: (raid, category, record, recipe id, trade, count, skill, inputs). Each needs its own icon at
#: assets/icons/consumables/<id>.png; until it's there, it waits (WAITING_ON_ART).
def _stat_text(stats):
    words = {"mp5": "Mana per turn", "hp5": "Health per turn"}
    return " and ".join(f"+{v} {words.get(k, k.replace('_', ' ').title())}" for k, v in stats.items())


def _elixir(cid, name, kind, stats, desc, price=None):
    """A battle or guardian elixir (one slot), or a FLASK (both slots, an hour; Kyle, 14 Dec 2026: "proper raid flasks
    (battle + guardian) or independent guardian and battle elixirs")."""
    if kind == "flask":
        return SR._c(cid, name, "elixir", f"{desc} {_stat_text(stats)} for an hour. Flask: it holds both your battle "
                                          f"and guardian elixir slots.", buff_category="flask", effect_duration=3600,
                     sell_price=price or 4000, stat_bonuses=dict(stats))
    tail = "Guardian elixir: one at a time." if kind == "guardian" else "Battle elixir: one at a time."
    return SR._c(cid, name, "elixir", f"{desc} {_stat_text(stats)} for 30 minutes. {tail}", buff_category=kind,
                 sell_price=price or 320, stat_bonuses=dict(stats))


def _meal(cid, name, stats, desc, hp=2600):
    return SR._c(cid, name, "meal", f"{desc} Restores health over 30 seconds while you rest, and leaves you well fed "
                                    f"({_stat_text(stats)}) for 30 minutes.",
                 effect_value=hp, effect_duration=30, cooldown_seconds=2, sell_price=160, buff_category="food",
                 stat_bonuses=dict(stats))


def _drink(cid, name, stats, desc, mana=2800):
    return SR._c(cid, name, "drink", f"{desc} Restores mana over 36 seconds while you rest, and leaves you refreshed "
                                     f"({_stat_text(stats)}) for 30 minutes. A drink's buff stacks with a meal's.",
                 effect_value=mana, effect_duration=36, cooldown_seconds=2, sell_price=140, buff_category="drink",
                 stat_bonuses=dict(stats))


def _r(raid, cat, rec, trade, n, skill, inputs):
    rid = rec["consumable_id"].replace("raid_", "raid_brew_" if trade == "alchemy" else "raid_cook_", 1)
    return (raid, cat, rec, rid, trade, n, skill, inputs)


VIAL = {"vial_crystal": 1}
#: THE RAID KIT: four flasks (tank, physical, caster, healer), four battle and three guardian elixirs to mix instead, a
#: health and a mana potion, six meals (one a party feast) and three drinks, every one a step past the sea's
CONSUMABLES = [
    # ---- flasks: both elixir slots, an hour
    _r(UF, "elixirs", _elixir("raid_flask_storm_forge", "Flask of the Storm-Forge", "flask",
                              {"stamina": 90, "defense_rating": 30},
                              "Thick as poured metal, and it tingles going down."),
       "alchemy", 1, 325, {"herb_bloodthistle": 5, "herb_nightcap": 3, INGOT: 2, **VIAL}),
    _r(UF, "elixirs", _elixir("raid_flask_thunderhall", "Flask of the Thunderhall", "flask",
                              {"strength": 30, "agility": 30, "attack_power": 50},
                              "Brewed in the longhall's own copper. It goes down like a hammer blow."),
       "alchemy", 1, 325, {"herb_bloodthistle": 5, "herb_wraithbloom": 2, INGOT: 2, **VIAL}),
    _r(GZ, "elixirs", _elixir("raid_flask_zero_light", "Flask of Zero Light", "flask",
                              {"spell_power": 120, "intellect": 18},
                              "Violet, and darker at the bottom than a flask that size should be."),
       "alchemy", 1, 325, {"herb_voidpetal": 3, "herb_nightcap": 3, GLASS: 2, **VIAL}),
    _r(SC, "elixirs", _elixir("raid_flask_undertow", "Flask of the Undertow", "flask",
                              {"healing_power": 120, "mp5": 12},
                              "Grey-green and never still. It pulls at the glass like a tide going out."),
       "alchemy", 1, 325, {"herb_kelpheart": 5, "herb_darklight_lily": 3, PEARL: 2, **VIAL}),
    # ---- battle elixirs
    _r(UF, "elixirs", _elixir("raid_elixir_thanes_draught", "Thane's Battle Draught", "battle",
                              {"strength": 26, "attack_power": 40},
                              "What the gate-guard drank before a shift, by the smell of it."),
       "alchemy", 1, 322, {"herb_bloodthistle": 3, "herb_wraithbloom": 1, INGOT: 1, **VIAL}),
    _r(SC, "elixirs", _elixir("raid_elixir_drowned_eye", "Elixir of the Drowned Eye", "battle",
                              {"agility": 26, "hit_rating": 10},
                              "Salt-sharp. Everything goes very clear and a little far away."),
       "alchemy", 1, 322, {"herb_kelpheart": 2, "herb_sunweed": 2, PEARL: 1, **VIAL}),
    _r(GZ, "elixirs", _elixir("raid_elixir_lattice_sight", "Elixir of Lattice Sight", "battle",
                              {"spell_power": 55, "spell_hit_rating": 8},
                              "Every line in the room goes straight and bright, and you can see where they meet."),
       "alchemy", 1, 322, {"herb_voidpetal": 1, "herb_nightcap": 2, GLASS: 1, **VIAL}),
    _r(GZ, "elixirs", _elixir("raid_elixir_mirror_tonic", "Mirror Tonic", "battle", {"healing_power": 65, "spirit": 14},
                              "Clear as glass, and your reflection in it drinks first."),
       "alchemy", 1, 322, {"herb_wraithbloom": 2, "herb_nightcap": 2, GLASS: 1, **VIAL}),
    # ---- guardian elixirs
    _r(UF, "elixirs", _elixir("raid_elixir_gate_thane", "Elixir of the Gate-Thane", "guardian",
                              {"stamina": 50, "armor": 450},
                              "Granite dust in honey. Your skin feels like it would turn a chisel."),
       "alchemy", 1, 322, {"herb_bloodthistle": 2, "herb_nightcap": 2, INGOT: 1, **VIAL}),
    _r(GZ, "elixirs", _elixir("raid_elixir_glass_skin", "Glass-Skin Elixir", "guardian",
                              {"intellect": 26, "stamina": 26},
                              "Gold and very cold. For a while the light seems to go round you instead of in."),
       "alchemy", 1, 322, {"herb_wraithbloom": 1, "herb_voidpetal": 1, GLASS: 1, **VIAL}),
    _r(SC, "elixirs", _elixir("raid_elixir_pearl_calm", "Elixir of Pearl Calm", "guardian", {"mp5": 10, "spirit": 18},
                              "Deep blue and very still. Your breathing slows to match it."),
       "alchemy", 1, 322, {"herb_darklight_lily": 2, "herb_kelpheart": 1, PEARL: 1, **VIAL}),
    # ---- potions
    _r(GZ, "mana_potions", SR._c("raid_potion_zero_glass_mana", "Zero-Glass Mana Potion", "mana_potion",
                                 "A sliver of zero-glass dissolved slow in the dark. It gives back more than it should.",
                                 effect_value=2300, effect_duration=0, level_multiplier=2.2, sell_price=900),
       "alchemy", 2, 323, {"herb_voidpetal": 1, "herb_nightcap": 2, GLASS: 1, "vial_crystal": 2}),
    _r(SC, "health_potions", SR._c("raid_potion_stormtide_healing", "Stormtide Healing Potion", "health_potion",
                                   "A pearl's worth of storm in a bottle. It hits like a wave and brings you back up.",
                                   effect_value=2300, effect_duration=0, level_multiplier=2.4, sell_price=900),
       "alchemy", 2, 323, {"herb_sunweed": 2, "herb_kelpheart": 1, PEARL: 1, "vial_crystal": 2}),
    # ---- meals
    _r(UF, "cooked_meals", _meal("raid_feast_forge_hall", "Forge-Hall Feast",
                                 {"strength": 22, "agility": 22, "intellect": 22, "spirit": 22, "stamina": 22},
                                 "A whole roast turned over the forge's own coals, with dark bread for the gravy.",
                                 hp=2800), "cooking", 5, 325,
       {"meat_warped_kodo_flank": 6, "herb_bloodthistle": 2, INGOT: 1, "cook_spice": 2}),
    _r(GZ, "cooked_meals", _meal("raid_meal_survey_camp_stew", "Survey Camp Stew", {"stamina": 26, "spirit": 26},
                                 "The surveyors' own pot: kodo, roots and whatever was in the pack, cooked a long "
                                 "time."), "cooking", 2, 322,
       {"meat_warped_kodo_flank": 3, "herb_wraithbloom": 1, GLASS: 1, "cook_water": 1}),
    _r(GZ, "cooked_meals", _meal("raid_meal_saffron_bisque", "Saffron Pearl Bisque", {"healing_power": 48, "spirit": 14},
                                 "Golden and rich, with a little zero-glass salt that makes it taste of somewhere far "
                                 "older."), "cooking", 2, 323,
       {"fish_coral_trout": 2, "herb_sunweed": 1, GLASS: 1, "cook_water": 1}),
    _r(SC, "cooked_meals", _meal("raid_meal_pearl_divers_chowder", "Pearl-Diver's Chowder",
                                 {"spell_power": 40, "intellect": 14},
                                 "Lanternfish and clams in cream, the pearl-diver's reward for a good haul."),
       "cooking", 2, 323, {"fish_abyssal_lanternfish": 2, "fish_coral_trout": 1, PEARL: 1, "cook_water": 1}),
    _r(SC, "cooked_meals", _meal("raid_meal_tidewardens_steak", "Tidewarden's Steak", {"strength": 26, "stamina": 26},
                                 "A slab of trevally seared hard, the way the naga guards ate on the long watch."),
       "cooking", 2, 322, {"fish_giant_trevally": 2, "cook_spice": 1, PEARL: 1}),
    _r(SC, "cooked_meals", _meal("raid_meal_stormfin_steak", "Smoked Stormfin Steak", {"agility": 26, "stamina": 26},
                                 "Smoked over driftwood until the skin goes copper. It tastes faintly of lightning."),
       "cooking", 2, 322, {"fish_giant_trevally": 2, "herb_sunweed": 1, PEARL: 1}),
    # ---- drinks
    _r(UF, "cooked_drinks", _drink("raid_drink_thunderhall_mead", "Thunderhall Mead",
                                   {"strength": 14, "agility": 14, "stamina": 10},
                                   "Gold and heavy, poured from the horn the way the skalds poured it."),
       "cooking", 3, 322, {"herb_bloodthistle": 1, INGOT: 1, "cook_water": 2}),
    _r(GZ, "cooked_drinks", _drink("raid_drink_zero_glass_tea", "Zero-Glass Tea", {"spell_power": 28, "mp5": 6},
                                   "Steeped over a shard of the glass, so it never quite cools."),
       "cooking", 3, 322, {"herb_nightcap": 1, GLASS: 1, "cook_water": 2}),
    _r(FB, "elixirs", _elixir("raid_elixir_bluff_guard", "Bluff-Guard's Bitter", "guardian", {"stamina": 40, "defense_rating": 14},
                              "The guards had a tot of it at the change of every watch. They haven't changed the watch in a while."),
       "alchemy", 1, 322, {"herb_bloodthistle": 2, "herb_nightcap": 2, EMBER: 1, **VIAL}),
    _r(FB, "elixirs", _elixir("raid_elixir_black_sun", "Black Sun Cordial", "battle", {"spell_power": 40, "healing_power": 40, "intellect": 10},
                              "It's black until you hold it to the light, and then there's a gold ring round it."),
       "alchemy", 1, 323, {"herb_voidpetal": 1, "herb_bloodthistle": 2, EMBER: 1, **VIAL}),
    _r(FB, "cooked_meals", _meal("raid_meal_chieftains_table", "The Chieftain's Table",
                                 {"strength": 20, "agility": 20, "intellect": 20, "spirit": 20, "stamina": 30},
                                 "Kodo flank, prairie roots and a place set at the end for whoever comes in late.", hp=2900), "cooking", 5, 325,
       {"meat_warped_kodo_flank": 6, "herb_wraithbloom": 2, EMBER: 1, "cook_spice": 2}),
    _r(FB, "cooked_drinks", _drink("raid_drink_long_watch", "Long-Watch Coffee", {"stamina": 16, "attack_power": 20, "spell_power": 12},
                                   "Boiled twice in a helmet, the way they had it at the siege camp."),
       "cooking", 3, 322, {"herb_nightcap": 1, EMBER: 1, "cook_water": 2}),
    _r(SC, "cooked_drinks", _drink("raid_drink_deep_eye_grog", "Deep-Eye Grog", {"spirit": 22, "mp5": 8},
                                   "Dark rum cut with kelp water. The sailors swear it lets you see in the dark."),
       "cooking", 3, 322, {"herb_kelpheart": 1, PEARL: 1, "cook_water": 2}),
]
FEASTS = {"raid_feast_forge_hall", "raid_meal_chieftains_table"}

# ------------------------------------------------------------------------------------------------------------ runes
#: (raid, family, rank four's effects, its procs, its text). Kyle, 14 Dec 2026: "Increase the penalty. Let's have
#: raids increase buffs and penalties by a larger margin each. So the reward vs tradeoff becomes more of a choice....like
#: 'do I want this?' Or 'does THIS suit my build'". So rank four isn't a straight upgrade: the upside about doubles over
#: rank three's, and so does the cost.
RAID_RANK = 4
RUNE_PREFIX = {FB: "Black Sun", UF: "First House", GZ: "Zero-Glass", SC: "Stormtide"}
#: each raid's glyph colour over the family's own art (tools/slice_rune_sheets.tint)
RUNE_TINT = {FB: (255, 170, 90), UF: (175, 225, 255), GZ: (205, 140, 255), SC: (90, 225, 210)}
RUNES = [
    (UF, "thunder", {"crit_damage_pct": -0.2},
     [{"trigger": "on_crit", "chance": 100, "icd": 1, "describe": "Your critical hits call down lightning for 190 "
       "nature damage.", "damage_flat": 190, "school": "nature"}],
     "Critical hits call down lightning for 190. But your crits do 20% less."),
    (UF, "bastion", {"max_health_pct": 0.18, "all_damage": -0.1}, [],
     "Your health is 18% higher. But you deal 10% less damage."),
    (UF, "radiance", {"all_ability_cost_pct": -0.15},
     [{"trigger": "on_heal_cast", "chance": 100, "icd": 0, "describe": "Your heals spill 28% onto up to three other "
       "allies.", "splash_heal": {"pct": 0.28, "max_targets": 3}}],
     "Your heals spill 28% onto up to three other allies. But abilities cost 15% more."),
    (GZ, "chain_reaction", {"threat_generation_pct": 0.45},
     [{"trigger": "on_crit", "chance": 100, "icd": 1, "describe": "Your critical hits splash 85% onto two other "
       "enemies.", "splash_damage": {"pct": 0.85, "max_targets": 2}}],
     "Critical hits splash 85% onto two other enemies. But you make 45% more threat."),
    (GZ, "evasion", {"dodge_rating": 6, "armor": -800}, [],
     "You dodge 6% more often. But you lose 800 armour."),
    (GZ, "communion", {"healing_done": -0.15},
     [{"trigger": "on_heal_cast", "chance": 100, "icd": 0, "describe": "Your heals also heal another ally for 60%.",
       "splash_heal": {"pct": 0.6, "max_targets": 1}}],
     "Your heals also heal one more ally for 60%. But your heals are 15% weaker."),
    (SC, "rot", {"dot_damage": 0.45, "all_damage": -0.12}, [],
     "Your damage over time does 45% more. But everything else does 12% less."),
    (SC, "riposte", {"magic_damage_taken_pct": 0.1},
     [{"trigger": "on_avoid", "chance": 100, "icd": 0, "describe": "When you dodge or parry, you strike back for "
       "260.", "damage_flat": 260, "school": "physical"}],
     "Dodging or parrying strikes back for 260. But you take 10% more magic damage."),
    (SC, "triage", {"low_health_healing_pct": 0.45, "healing_done": -0.12}, [],
     "Your heals are 45% stronger on allies under 35% health. But your heals are 12% weaker all the time."),
    (FB, "execution", {"low_health_damage_pct": 0.3, "all_damage": -0.08}, [],
     "30% more damage to targets under 35% health. But you deal 8% less damage all the time."),
    (FB, "devourer", {"all_damage": -0.08},
     [{"trigger": "on_damage_cast", "chance": 100, "icd": 0, "describe": "12% of the damage you deal heals you.", "leech_pct": 0.12}],
     "12% of your damage heals you. But you deal 8% less damage."),
    (FB, "pack", {"pet_damage": 0.3, "all_damage": -0.08}, [],
     "Your pets and summons do 30% more damage. But you deal 8% less yourself."),
]
RUNE_INPUTS = {FB: {"rune_ink_illusion": 2, "greater_eternal_essence": 5, "nexus_crystal": 1, EMBER: 2}, UF: {"rune_ink_illusion": 2, "greater_eternal_essence": 5, "nexus_crystal": 1, INGOT: 2},
               GZ: {"rune_ink_illusion": 2, "greater_eternal_essence": 5, "nexus_crystal": 1, GLASS: 2},
               SC: {"rune_ink_illusion": 2, "greater_eternal_essence": 5, "nexus_crystal": 1, PEARL: 2}}
RUNE_ICONS = ROOT / "assets/gathering_nodes/runes"


def rune_id(fam):
    return f"rune_{fam}_{RAID_RANK}"


# -------------------------------------------------------------------------------------------------------- the build
def build(bad, waiting):
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    C.PICKER = Picker()
    docs, pools, named = {}, {UF: [], GZ: [], SC: [], FB: []}, {}
    picks = SR.load("data/items/crafted_icons.json")
    mats_doc = SR.load("data/gathering/materials.json")
    mats_doc["materials"].update({k: dict(v) for k, v in REAGENTS.items()})
    known = set(mats_doc["materials"]) | {"vial_crystal", "salt", "cook_spice", "cook_water"}
    creatures = set(SR.load("data/creatures/creatures.json")["creatures"])
    raids = SR.load("data/raids/raids.json")["raids"]

    # gear
    for (rid, raid, trade, name, slot, kind, typ, ident, boss, flav, pr) in GEAR:
        if boss and (boss not in creatures or boss not in raids[raid]["bosses"]):
            bad.append(f"{rid}: {boss} isn't a boss of {raid}")
        if ident not in C.IDENTITIES:
            bad.append(f"{rid}: no identity {ident}")
            continue
        inputs = {m: max(1, round(n * SHARE.get(slot, 0.8))) for m, n in gear_inputs(trade, raid).items()}
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        SP.author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, EPIC, "epic", flav, inputs, SKILL, boss)
        rec = SR._book(docs, trade)[rid]
        rec.pop("sea", None)
        rec.update(source="drop", raid=raid)
        if trade == "jewelcrafting":
            rec["tool"] = "jewelers_kit"
        if pr:
            rec["output"]["item"]["proc"] = pr
        if raid == FB:                                  # the eclipse's red, and a picture nothing else has
            from tools.reward_icons import own_icon
            picks["icons"][name] = own_icon(rec["output"]["item"], rid, 0.99, 0.6, prefix="gear_epic_crafted_")
        if boss:
            named[boss] = rid
        else:
            pools[raid].append(rid)
        if slot in ("trinket",) or typ in ("totem", "idol", "libram"):
            if not pr:
                bad.append(f"{rid}: a {typ or slot} at this level needs a proc")

    # enchantments
    en = SR.load("data/enchanting/enchants.json")
    scrolls = {v["icon_id"] for v in mats_doc["materials"].values() if v.get("material_type") == "enchant_scroll"}
    for eid, (raid, rec, inputs) in ENCHANTS.items():
        icon = SCROLL.get(eid) if SCROLL.get(eid) in scrolls else SR._scroll_icon(rec["group"], scrolls)
        if not icon:
            bad.append(f"{eid}: no scroll icon for {rec['group']}")
            continue
        if rec["group"] not in en["groups"]:
            bad.append(f"{eid}: no enchanting group {rec['group']}")
            continue
        p = rec.get("proc")
        if p and not ("%" in p["describe"] and "turn" in p["describe"]):
            bad.append(f"{eid}: its proc doesn't say its chance and cooldown")
        bad += [f"{eid}: unknown {m}" for m in inputs if m not in known]
        en["enchants"][eid] = {**rec, "raid": raid}
        what = en["groups"][rec["group"]]["label"].lower()
        mats_doc["materials"][eid] = {"name": rec["name"], "material_type": "enchant_scroll",
                                      "profession": "enchanting", "tier": "endgame", "stack_limit": 20,
                                      "sell_price": 3000, "icon_id": icon,
                                      "description": f"A scroll holding an enchantment for {what if what.endswith('s') else what + 's'}. Read it onto "
                                                     f"gear with the Enchant button in your bags."}
        s = rec["skill"]
        SR._book(docs, "enchanting")["raid_" + eid] = {
            "name": rec["name"], "inputs": dict(inputs), "skill_required": s,
            "output": {"kind": "material", "material_id": eid}, "tool": ["runed_arcanite_rod"],
            "skill_range": [s, s + 5, s + 10, s + 15], "source": "drop", "raid": raid}
        pools[raid].append("raid_" + eid)

    # brewing and cooking: each waits for its own icon
    from entities.consumable_icons import icon_for
    from world.consumable_prices import floor_for
    from build_party_feasts import NOTE
    cd = SR.load("data/consumables/consumable_types.json")
    # anything this builder made before and doesn't make now goes (a renamed recipe, a dropped brew)
    want_c = {rec["consumable_id"] for (_r1, _c, rec, *_x) in CONSUMABLES}
    want_r = {rid for (_r1, _c, _rec, rid, *_x) in CONSUMABLES}
    for cat, rows in cd.items():
        if isinstance(rows, list):
            rows[:] = [x for x in rows if not (str(x.get("consumable_id", "")).startswith("raid_")
                                               and x["consumable_id"] not in want_c)]
    for trade in ("alchemy", "cooking"):
        book = SR._book(docs, trade)
        for rid in [k for k, v in book.items() if v.get("raid") and k not in want_r]:
            del book[rid]
    for (raid, cat, rec, rid, trade, n, skill, inputs) in CONSUMABLES:
        cid = rec["consumable_id"]
        bad += [f"{rid}: unknown {m}" for m in inputs if m not in known]
        live = icon_for(cid) == cid
        if not live:
            waiting.append(cid)
            # held back: nothing of it in the game until its icon lands
            cd[cat][:] = [x for x in cd[cat] if x.get("consumable_id") != cid]
            SR._book(docs, trade).pop(rid, None)
            continue
        rec = dict(rec)
        rec["vendor_price"] = max(rec.get("vendor_price") or 0, int(floor_for(cat, rec) or 0) * 5 // 4)
        if cid in FEASTS:
            rec["party"] = True
            rec["description"] = rec["description"].rstrip() + NOTE
        at = next((i for i, x in enumerate(cd[cat]) if x.get("consumable_id") == cid), None)
        if at is None:
            cd[cat].append(rec)
        else:
            cd[cat][at] = rec
        SR._book(docs, trade)[rid] = {"name": rec["name"], "inputs": dict(inputs), "skill_required": skill,
                                      "output": {"kind": "consumable", "consumable_id": cid,
                                                 **({"count": n} if n > 1 else {})},
                                      "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "drop",
                                      "raid": raid}
        pools[raid].append(rid)

    # runes: rank four
    runes_doc = SR.load("data/runecrafting/runes.json")
    rc = json.loads((ROOT / "data/runecrafting/recipes.json").read_text(encoding="utf-8"))
    icons = []
    for (raid, fam, eff, prs, text) in RUNES:
        three = runes_doc["runes"].get(f"rune_{fam}_3")
        if not three or three.get("capstone"):
            bad.append(f"rune family {fam} has no regular rank three")
            continue
        if " But " not in text:
            bad.append(f"{fam}: rank four has no trade-off")
        rid = rune_id(fam)
        base = three["name"].replace("Greater ", "")
        name = f"{RUNE_PREFIX[raid]} {base}"
        runes_doc["runes"][rid] = {"name": name, "family": fam, "rank": RAID_RANK, "capstone": False,
                                   "role": three["role"], "level": 60, "effects": dict(eff),
                                   "procs": [dict(p) for p in prs], "text": text, "raid": raid}
        mats_doc["materials"][rid] = {"name": name, "material_type": "rune", "profession": "runecrafting",
                                      "tier": "endgame", "description": f"{text} Imprint it on a soul (level 60) "
                                                                        f"from the Soul screen.",
                                      "stack_limit": 5, "sell_price": 2600, "icon_id": rid}
        rc["recipes"]["rc_" + rid] = {"name": name, "inputs": dict(RUNE_INPUTS[raid]), "skill_required": SKILL,
                                      "output": {"kind": "material", "material_id": rid}, "count": 1,
                                      "skill_range": [SKILL, SKILL + 5, SKILL + 10, SKILL + 15], "source": "drop",
                                      "raid": raid}
        bad += [f"rc_{rid}: unknown {m}" for m in RUNE_INPUTS[raid] if m not in known]
        pools[raid].append("rc_" + rid)
        icons.append((raid, fam, rid))
    return dict(docs=docs, picks=picks, mats=mats_doc, en=en, cd=cd, runes=runes_doc, rc=rc, pools=pools,
                named=named, icons=icons)


def rune_icons(icons):
    from PIL import Image
    from slice_rune_sheets import tint
    made = 0
    for raid, fam, rid in icons:
        src = RUNE_ICONS / f"rune_{fam}.png"
        if not src.exists():
            continue
        tint(Image.open(src).convert("RGBA"), RUNE_TINT[raid], 1.0).save(RUNE_ICONS / f"{rid}.png")
        made += 1
    return made


def place(pools, named):
    """recipe_finds.json: each boss's own, each raid's pool, all of them exclusive. Hand-placed, sorted, as the file is
    kept (tools/build_recipe_finds.py has drifted from it, so it isn't rerun)."""
    path = ROOT / "data/professions/recipe_finds.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    d["creatures"].update(named)
    d["creatures"] = dict(sorted(d["creatures"].items()))
    d.setdefault("raids", {})
    stale = {i for ids in d["raids"].values() for i in ids}       # last run's pools, replaced below
    d["exclusive"] = [i for i in d.get("exclusive", []) if i not in stale]
    for raid, ids in pools.items():
        d["raids"][raid] = sorted(ids)
    d["raids"] = dict(sorted(d["raids"].items()))
    ex = set(d.get("exclusive", [])) | set(named.values()) | {i for ids in pools.values() for i in ids}
    # a held-back consumable recipe (waiting on art) isn't in any pool, so it isn't listed either
    d["exclusive"] = sorted(ex)
    return path, d


def main():
    bad, waiting = [], []
    out = build(bad, waiting)
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1
    print(f"raid crafting: {len(GEAR)} gear patterns ({len(out['named'])} named), {len(ENCHANTS)} enchantments, "
          f"{len(CONSUMABLES) - len(waiting)} of {len(CONSUMABLES)} brews and meals live, {len(RUNES)} rank four runes")
    for raid, ids in out["pools"].items():
        print(f"  {raid}: {len(ids)} in the pool")
    if waiting:
        print(f"  waiting on art: {', '.join(waiting)}")
    if "--write" not in sys.argv:
        print("  (check only: --write to write)")
        return 0
    for path, d in out["docs"].items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    SR.save("data/items/crafted_icons.json", out["picks"])
    SR.save("data/gathering/materials.json", out["mats"])
    SR.save("data/enchanting/enchants.json", out["en"])
    SR.save("data/consumables/consumable_types.json", out["cd"])
    SR.save("data/runecrafting/runes.json", out["runes"])
    (ROOT / "data/runecrafting/recipes.json").write_text(json.dumps(out["rc"], indent=2, ensure_ascii=False) + "\n",
                                                          encoding="utf-8")
    path, d = place(out["pools"], out["named"])
    path.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"  {rune_icons(out['icons'])} rune icons tinted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
