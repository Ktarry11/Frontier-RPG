#!/usr/bin/env python3
"""The sea's recipes (claude/underwater_zone_brief.md, the finishing list's step 6, stage 2). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_recipes.py

Everything here is trainer-taught and made from the sea's own materials (tools/build_sea_materials.py), so a crafter
who dives can make something of every depth:
  * gear for the six gear trades, four each (engineering three), rare, at item level 66 off the Shallows and the Kelp,
    67 off the Coral and 68 off the Abyss. The two heroic dungeons drop 69, and the factions' shelves (step 8) sit above;
  * curing the hides (leatherworking), cutting the sea stones (jewelcrafting), the Pressure Valve (engineering) and
    grinding Mother-of-Pearl into Pearl Dust (enchanting). Disenchanting item level 66 and up already gives Mulgore's
    dust (world/enchanting.T1_BAND), so the sea's dust is ground, not disenchanted;
  * twenty enchantments a step under the Unbroken Horn's reputation ones, on every slot enchanting reaches: eight
    taught, twelve found on the sea caves' bosses (four weapon procs among them).
  * brewing and cooking, twelve consumables on Kyle's C1 sheet (tools/slice_sea_materials.py), a step under the Horn's
    reputation ones: potions, elixirs and flasks off the sea's herbs and Ambergris, and meals off the fish you cast for
    off the ledges.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_faction_rewards as BFR  # noqa: E402

SHALLOW, CORAL, ABYSS = 66, 67, 68
SKILL = {SHALLOW: 308, CORAL: 315, ABYSS: 322}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------------------------------------- gear
#: (id, trade, name, slot, kind, type, identity, item level, flavour)
GEAR = [
    ("sea_brinesilver_breastplate", "blacksmithing", "Brinesilver Breastplate", "chest", "armor", "plate", "tank",
     SHALLOW, "The sea-green never quite comes out of it, and the dents never quite go in."),
    ("sea_reefiron_legplates", "blacksmithing", "Reefiron Legplates", "legs", "armor", "plate", "strength", CORAL,
     "The coral's branching pattern still shows on the greaves, like rust with a plan."),
    ("sea_deepfire_greatsword", "blacksmithing", "Deepfire Greatsword", "main_hand", "weapon", "sword_2h", "strength",
     ABYSS, "Quenched in a black smoker's mouth. The orange veins in the blade never cool."),
    ("sea_deepfire_crown", "blacksmithing", "Deepfire Crown", "head", "armor", "plate", "plate_healer", ABYSS,
     "A ring of dark metal set with a lens of deepglass that holds a little of the Abyss's light."),
    ("sea_sharkskin_jerkin", "leatherworking", "Sharkskin Jerkin", "chest", "armor", "leather", "agility", SHALLOW,
     "Smooth one way and rough the other, so nothing gets a grip on the wearer."),
    ("sea_stingray_grips", "leatherworking", "Stingray Grips", "hands", "armor", "leather", "feral", CORAL,
     "Pebbled with tiny pearly beads, the way the old kings wrapped their sword hilts."),
    ("sea_stingray_hauberk", "leatherworking", "Stingray Hauberk", "chest", "armor", "mail", "hunter", CORAL,
     "Sand-brown scale with blue spots. On the reef floor it's very hard to see."),
    ("sea_leviathan_mantle", "leatherworking", "Leviathan Scale Mantle", "shoulder", "armor", "mail", "tide_healer",
     ABYSS, "Two scales off something that should never have been killed, and the tide still answers to them."),
    ("sea_silk_robe", "tailoring", "Sea Silk Robe", "chest", "armor", "cloth", "caster", SHALLOW,
     "It shimmers like the water over a reef and dries the moment you surface."),
    ("sea_silk_leggings", "tailoring", "Sea Silk Leggings", "legs", "armor", "cloth", "healer", CORAL,
     "Woven loose enough to swim in, which is the first thing a Deepcaller asks of any cloth."),
    ("sea_coralweave_gloves", "tailoring", "Coralweave Gloves", "hands", "armor", "cloth", "arcane_crit", CORAL,
     "Sea silk stitched with red coral beads at every knuckle."),
    ("sea_darklight_cowl", "tailoring", "Darklight Cowl", "head", "armor", "cloth", "shadow", ABYSS,
     "Lined with deepglass threads. In the dark, your eyes are the only thing anyone sees."),
    ("sea_ironkelp_longbow", "woodworking", "Ironkelp Longbow", "ranged", "weapon", "bow", "hunter", SHALLOW,
     "Kelp grown as stiff as timber. It never warps, wet or dry."),
    ("sea_staghorn_staff", "woodworking", "Staghorn Staff", "main_hand", "weapon", "staff", "caster", CORAL,
     "Branched at the top like an antler, light as cork and harder than oak."),
    ("sea_staghorn_war_spear", "woodworking", "Staghorn War-Spear", "main_hand", "weapon", "polearm", "strength_crit",
     CORAL, "Long enough to keep a reef shark at a distance, which is never quite far enough."),
    ("sea_black_coral_rootstaff", "woodworking", "Black Coral Rootstaff", "main_hand", "weapon", "staff", "healer",
     ABYSS, "The polyps along it still glow, faintly, when someone near it is hurt."),
    ("sea_lagoon_pearl_necklace", "jewelcrafting", "Lagoon Pearl Necklace", "neck", "armor", None, "caster", SHALLOW,
     "A string of white pearls from Pearlwatch's own clams, each one chosen by Danilo's rules."),
    ("sea_black_lip_pearl_ring", "jewelcrafting", "Black-lip Pearl Ring", "ring", "armor", None, "agility", CORAL,
     "A single dark pearl in reefiron, peacock green where the light catches it."),
    ("sea_red_coral_band", "jewelcrafting", "Red Coral Band", "ring", "armor", None, "strength", CORAL,
     "Red coral polished to a dome and set in a heavy band. It's warm to the touch."),
    ("sea_darklight_pearl_choker", "jewelcrafting", "Darklight Pearl Choker", "neck", "armor", None, "healer", ABYSS,
     "A deep blue pearl that glows from inside, brightest when someone near it needs it."),
    ("sea_deepglass_goggles", "engineering", "Deepglass Goggles", "head", "armor", "mail", "mail_caster", CORAL,
     "Goblin brass, two deepglass lenses and a pressure valve so your eyes don't pop on the way down."),
    ("sea_pressure_harpoon", "engineering", "Pressure Harpoon", "ranged", "weapon", "gun", "hunter", ABYSS,
     "It fires a barbed bolt on a jet of trapped water. Fizzik insists it's not a gun. It's a gun."),
    ("sea_divers_lenses", "engineering", "Diver's Lenses", "head", "armor", "leather", "agility", ABYSS,
     "One lens sees through the dark, the other through the silt. Nobody's sure which is which."),
]
#: what each trade's sea gear is made of, by depth
GEAR_INPUTS = {
    "blacksmithing": {SHALLOW: {"bar_brinesilver": 10, "gem_abalone_inlay": 1},
                      CORAL: {"bar_reefiron": 12, "gem_red_coral_cabochon": 1},
                      ABYSS: {"bar_deepfire": 14, "gem_deepglass_lens": 1, "tide_essence": 2}},
    "leatherworking": {SHALLOW: {"leather_sharkskin": 10, "bar_brinesilver": 2},
                       CORAL: {"leather_stingray": 12, "bar_reefiron": 2},
                       ABYSS: {"leather_stingray": 10, "leather_leviathan_scale": 4, "tide_essence": 2}},
    "tailoring": {SHALLOW: {"bolt_sea_silk": 8, "gem_abalone_inlay": 1},
                  CORAL: {"bolt_sea_silk": 12, "gem_red_coral_cabochon": 1},
                  ABYSS: {"bolt_sea_silk": 14, "gem_deepglass_lens": 1, "tide_essence": 2}},
    "woodworking": {SHALLOW: {"plank_ironkelp": 10, "bar_brinesilver": 2},
                    CORAL: {"plank_staghorn": 12, "gem_red_coral_cabochon": 1},
                    ABYSS: {"plank_black_coral": 14, "tide_essence": 2}},
    "jewelcrafting": {SHALLOW: {"bar_brinesilver": 3, "gem_lagoon_pearl": 2, "ore_giant_clam": 2},
                      CORAL: {"bar_reefiron": 3, "gem_black_lip_pearl": 2, "gem_red_coral_cabochon": 1},
                      ABYSS: {"bar_deepfire": 3, "gem_darklight_pearl": 2, "tide_essence": 2}},
    "engineering": {CORAL: {"bar_reefiron": 6, "part_pressure_valve": 3, "gem_deepglass_lens": 1},
                    ABYSS: {"bar_deepfire": 8, "part_pressure_valve": 4, "gem_deepglass_lens": 2}},
}
#: the upgrade-kit metal each trade's gear takes (world/upgrade_manager.MATERIAL_KITS: the sea has no kits, so the
#: heroic rungs, as the Horn does)
KIT_TIER = {"blacksmithing": "sylvanite", "engineering": "sylvanite", "jewelcrafting": "sylvanite",
            "leatherworking": "chimera", "tailoring": "chronoweave", "woodworking": "dreamwillow"}

# ---------------------------------------------------------------------------------------------------- processing
#: (id, trade, name, inputs, output material, count, skill, tool)
PROCESS = [
    ("sea_cure_sharkskin", "leatherworking", "Cure Sharkskin", {"leather_reefshark_hide": 2}, "leather_sharkskin", 1,
     302, None),
    ("sea_cure_stingray", "leatherworking", "Cure Stingray Leather", {"leather_stingray_hide": 2}, "leather_stingray",
     1, 315, None),
    ("sea_cut_abalone_inlay", "jewelcrafting", "Abalone Inlay", {"ore_abalone": 2}, "gem_abalone_inlay", 1, 305,
     "jewelers_kit"),
    ("sea_cut_red_coral_cabochon", "jewelcrafting", "Red Coral Cabochon", {"ore_red_coral": 2},
     "gem_red_coral_cabochon", 1, 315, "jewelers_kit"),
    ("sea_cut_deepglass_lens", "jewelcrafting", "Deepglass Lens", {"ore_deepglass": 2, "bar_brinesilver": 1},
     "gem_deepglass_lens", 1, 320, "jewelers_kit"),
    ("sea_pressure_valve", "engineering", "Pressure Valve", {"bar_brinesilver": 3, "ore_deepglass": 1},
     "part_pressure_valve", 1, 315, None),
    ("sea_grind_pearl_dust", "enchanting", "Grind Mother-of-Pearl", {"ore_giant_clam": 2}, "pearl_dust", 1, 305,
     None),
]

# --------------------------------------------------------------------------------------------------- enchantments
#: enchantment id -> (record for enchants.json, scroll icon, inputs)
ENCHANTS = {
    "enchant_boots_current_rider": (
        {"name": "Enchant Boots: Current-Rider", "title": "Current-Rider", "group": "boots", "family": "sea_current",
         "tier": 6, "rank": 1, "level": 60, "skill": 310, "stats": {"stamina": 7, "agility": 7}, "hybrid": True},
        "enchant_scroll_boots_swift_greater", {"pearl_dust": 8, "ore_abalone": 2}),
    "enchant_cloak_tidewall": (
        {"name": "Enchant Cloak: Tidewall", "title": "Tidewall", "group": "cloak", "family": "sea_tidewall",
         "tier": 6, "rank": 1, "level": 60, "skill": 315, "stats": {"stamina": 8, "armor": 240}, "hybrid": True},
        None, {"pearl_dust": 10, "gem_red_coral_cabochon": 1}),
    "enchant_bracer_pearlglow": (
        {"name": "Enchant Bracer: Pearlglow", "title": "Pearlglow", "group": "bracer", "family": "sea_pearlglow",
         "tier": 6, "rank": 1, "level": 60, "skill": 318, "stats": {"intellect": 6, "healing_power": 12},
         "hybrid": True},
        "enchant_scroll_bracer_heal_greater", {"pearl_dust": 10, "gem_lagoon_pearl": 1}),
    "enchant_gloves_darklight": (
        {"name": "Enchant Gloves: Darklight", "title": "Darklight", "group": "gloves", "family": "sea_darklight",
         "tier": 6, "rank": 1, "level": 60, "skill": 322, "stats": {"spell_power": 14}, "hybrid": True},
        None, {"pearl_dust": 12, "tide_essence": 3}),
    # THE SEA'S ENCHANTING, filled out (11 Dec 2026; Kyle: "Then do enchanting expansion"): only four of enchanting's
    # high recipes used the sea's own materials. Sixteen more, still a step under the Unbroken Horn's: four taught
    # by the trainer, twelve found on the sea caves' bosses (SEA_ENCHANT_FOUND), the four weapon procs on each cave's
    # last boss, so a cave pays the enchanter who dives it.
    "enchant_bracer_kelpgrip": (
        {'name': 'Enchant Bracer: Kelpgrip', 'title': 'Kelpgrip', 'group': 'bracer', 'family': 'sea_kelpgrip', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 308, 'stats': {'stamina': 6, 'agility': 6}, 'hybrid': True},
        None, {'pearl_dust': 8, 'gem_abalone_inlay': 1}),
    "enchant_boots_tideglide": (
        {'name': 'Enchant Boots: Tideglide', 'title': 'Tideglide', 'group': 'boots', 'family': 'sea_tideglide', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 312, 'stats': {'intellect': 6, 'mp5': 2}, 'hybrid': True},
        None, {'pearl_dust': 8, 'gem_lagoon_pearl': 1}),
    "enchant_ring_abyssal_sight": (
        {'name': 'Enchant Ring: Abyssal Sight', 'title': 'Abyssal Sight', 'group': 'ring', 'family': 'sea_abyssal_sight', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 316, 'stats': {'hit_rating': 10}, 'hybrid': True},
        "enchant_scroll_gloves_agi_greater", {'pearl_dust': 10, 'gem_deepglass_lens': 1}),
    "enchant_chest_brineguard": (
        {'name': 'Enchant Chest: Brineguard', 'title': 'Brineguard', 'group': 'chest', 'family': 'sea_brineguard', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 320, 'stats': {'stamina': 10, 'defense_rating': 10}, 'hybrid': True},
        None, {'pearl_dust': 12, 'leather_leviathan_scale': 1}),
    "enchant_gloves_harpooner": (
        {'name': 'Enchant Gloves: Harpooner', 'title': 'Harpooner', 'group': 'gloves', 'family': 'sea_harpooner', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 314, 'stats': {'attack_power': 14, 'hit_rating': 6}, 'hybrid': True},
        None, {'pearl_dust': 10, 'gem_red_coral_cabochon': 1}),
    "enchant_cloak_lanternlight": (
        {'name': 'Enchant Cloak: Lanternlight', 'title': 'Lanternlight', 'group': 'cloak', 'family': 'sea_lanternlight', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 314, 'stats': {'spell_power': 9, 'intellect': 4}, 'hybrid': True},
        None, {'pearl_dust': 10, 'tide_essence': 2}),
    "enchant_ring_pearl_patience": (
        {'name': 'Enchant Ring: Pearl of Patience', 'title': 'Pearl of Patience', 'group': 'ring', 'family': 'sea_pearl_patience', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 316, 'stats': {'healing_power': 8, 'mp5': 2}, 'hybrid': True},
        "enchant_scroll_bracer_heal_greater", {'pearl_dust': 10, 'gem_black_lip_pearl': 1}),
    "enchant_shield_coralback": (
        {'name': 'Enchant Shield: Coralback', 'title': 'Coralback', 'group': 'shield', 'family': 'sea_coralback', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 316, 'stats': {'block_value': 14, 'stamina': 4}, 'hybrid': True},
        None, {'pearl_dust': 10, 'gem_red_coral_cabochon': 1}),
    "enchant_off_hand_darklight_focus": (
        {'name': 'Enchant Off-Hand: Darklight Focus', 'title': 'Darklight Focus', 'group': 'off_hand', 'family': 'sea_darklight_focus', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 318, 'stats': {'spell_power': 9, 'spell_penetration': 8}, 'hybrid': True},
        "enchant_scroll_weapon_sp_greater", {'pearl_dust': 10, 'gem_darklight_pearl': 1}),
    "enchant_chest_deep_current": (
        {'name': 'Enchant Chest: Deep Current', 'title': 'Deep Current', 'group': 'chest', 'family': 'sea_deep_current', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 318, 'stats': {'healing_power': 18, 'mp5': 3}, 'hybrid': True},
        None, {'pearl_dust': 12, 'tide_essence': 2, 'gem_lagoon_pearl': 1}),
    "enchant_2h_leviathans_wake": (
        {'name': "Enchant 2H Weapon: Leviathan's Wake", 'title': "Leviathan's Wake", 'group': '2h', 'family': 'sea_leviathans_wake', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 320, 'stats': {'attack_power': 38, 'stamina': 8}, 'hybrid': True},
        None, {'pearl_dust': 14, 'leather_leviathan_scale': 2, 'mob_ambergris': 1}),
    "enchant_shield_pearlwall": (
        {'name': 'Enchant Shield: Pearlwall', 'title': 'Pearlwall', 'group': 'shield', 'family': 'sea_pearlwall', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 320, 'stats': {'stamina': 6, 'armor': 120}, 'hybrid': True},
        None, {'pearl_dust': 10, 'gem_abalone_inlay': 1}),
    "enchant_weapon_riptide": (
        {'name': 'Enchant Weapon: Riptide', 'title': 'Riptide', 'group': 'weapon', 'family': 'sea_riptide', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 322, 'stats': {}, 'hybrid': False, 'proc': {'trigger': 'on_weapon_swing', 'chance': 12, 'icd': 3, 'apply_effect': {'effect_id': 'ench_sea_riptide', 'name': 'Riptide', 'effect_type': 'buff', 'duration': 3, 'stat_mods': {'haste': 60, 'attack_power': 60}, 'on_target': False}, 'describe': 'Your attacks have a chance to catch the Riptide: 60 Haste Rating and 60 attack power for 3 turns.'}},
        None, {'pearl_dust': 14, 'tide_essence': 3, 'mob_ambergris': 1}),
    "enchant_weapon_lure_light": (
        {'name': 'Enchant Weapon: Lure-Light', 'title': 'Lure-Light', 'group': 'weapon', 'family': 'sea_lure_light', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 322, 'stats': {}, 'hybrid': False, 'proc': {'trigger': 'on_damage_cast', 'chance': 10, 'icd': 4, 'apply_effect': {'effect_id': 'ench_sea_lure_light', 'name': 'Lure-Light', 'effect_type': 'buff', 'duration': 3, 'stat_mods': {'spell_power': 90}, 'on_target': False}, 'describe': 'Your damaging spells have a chance to kindle the Lure-Light: 90 spell power for 3 turns.'}},
        None, {'pearl_dust': 14, 'tide_essence': 3, 'gem_darklight_pearl': 1}),
    "enchant_weapon_swell_of_the_tide": (
        {'name': 'Enchant Weapon: Swell of the Tide', 'title': 'Swell of the Tide', 'group': 'weapon', 'family': 'sea_swell_tide', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 322, 'stats': {}, 'hybrid': False, 'proc': {'trigger': 'on_heal_cast', 'chance': 10, 'icd': 4, 'apply_effect': {'effect_id': 'ench_sea_swell_tide', 'name': 'Swell of the Tide', 'effect_type': 'buff', 'duration': 3, 'stat_mods': {'healing_power': 80}, 'on_target': False}, 'describe': 'Your heals have a chance to bring the Swell of the Tide: 80 healing power for 3 turns.'}},
        None, {'pearl_dust': 14, 'tide_essence': 3, 'gem_lagoon_pearl': 2}),
    "enchant_weapon_undertow": (
        {'name': 'Enchant Weapon: Undertow', 'title': 'Undertow', 'group': 'weapon', 'family': 'sea_undertow', 'tier': 6, 'rank': 1, 'level': 60, 'skill': 322, 'stats': {}, 'hybrid': False, 'proc': {'trigger': 'on_avoid', 'chance': 20, 'icd': 3, 'apply_effect': {'effect_id': 'ench_sea_undertow', 'name': 'Undertow', 'effect_type': 'buff', 'duration': 3, 'stat_mods': {'armor_pct': 15}, 'on_target': False}, 'describe': 'When you dodge or parry, you have a chance to drag your attacker into the Undertow: 15% more armour for 3 turns.'}},
        None, {'pearl_dust': 14, 'tide_essence': 3, 'leather_leviathan_scale': 1}),
}
#: enchantment -> the cave boss it's found on (tools/build_recipe_finds.py places "found_on" by hand); the rest train
SEA_ENCHANT_FOUND = {
    "enchant_gloves_harpooner": "Old Bluejaw", "enchant_cloak_lanternlight": "Mrrgle the Hum-Struck",
    "enchant_ring_pearl_patience": "Gaspgill, Keeper of the Bladders", "enchant_shield_coralback": "Mother Swell",
    "enchant_off_hand_darklight_focus": "The Glowing Count", "enchant_chest_deep_current": "The Bleached Matron",
    "enchant_2h_leviathans_wake": "Gnawmaw the Hagfish Queen", "enchant_shield_pearlwall": "Morrow, the Last Flenser",
    "enchant_weapon_riptide": "What Ate the Whale", "enchant_weapon_lure_light": "The Pallid Heart",
    "enchant_weapon_swell_of_the_tide": "The Sleeping Note", "enchant_weapon_undertow": "The Listener in the Stem",
}


# --------------------------------------------------------------------------------------------------- consumables
def _c(cid, name, ctype, desc, **kw):
    rec = {"consumable_id": cid, "name": name, "consumable_type": ctype, "description": desc, "effect_value": 0,
           "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60, "cooldown_seconds": 5,
           "stack_limit": 20, "vendor_price": 0, "sell_price": 200, "buff_category": None}
    rec.update(kw)
    return rec


def _food(stats):
    return ", ".join(f"+{v} {k.replace('_', ' ').title().replace('Mp5', 'Mana per turn')}" for k, v in stats.items())


MEALS = {"sea_meal_coral_trout": {"stamina": 20, "spirit": 20}, "sea_meal_trevally_steak": {"strength": 20, "agility": 20},
         "sea_meal_lanternfish_chowder": {"spell_power": 30, "intellect": 12},
         "sea_feast_deepcaller": {"strength": 18, "agility": 18, "intellect": 18, "spirit": 18, "stamina": 18}}
#: (category, record)
CONSUMABLES = [
    ("health_potions", _c("sea_potion_sunweed", "Sunweed Healing Potion", "health_potion",
                          "Golden as the shallows it came from, and it brings you back almost as fast as the Horn's.",
                          effect_value=1800, effect_duration=0, level_multiplier=2.2, sell_price=800)),
    ("mana_potions", _c("sea_potion_kelpheart", "Kelpheart Mana Potion", "mana_potion",
                        "A bead of kelpheart resin hangs in the middle and never sinks.",
                        effect_value=1800, effect_duration=0, level_multiplier=2.0, sell_price=800)),
    ("elixirs", _c("sea_elixir_tides", "Elixir of the Tides", "elixir",
                   "+18 Strength and +18 Agility for 30 minutes. Battle elixir: one at a time.",
                   buff_category="battle", sell_price=240, stat_bonuses={"strength": 18, "agility": 18})),
    ("elixirs", _c("sea_elixir_deep_sight", "Elixir of Deep Sight", "elixir",
                   "+30 Spell Power and +10 Intellect for 30 minutes. Battle elixir: one at a time.",
                   buff_category="battle", sell_price=240, stat_bonuses={"spell_power": 30, "intellect": 10})),
    ("elixirs", _c("sea_flask_deep", "Flask of the Deep", "elixir",
                   "+50 Stamina and +18 Defense Rating for 30 minutes. Flask (guardian).",
                   buff_category="guardian", sell_price=2200, stat_bonuses={"stamina": 50, "defense_rating": 18})),
    ("elixirs", _c("sea_flask_darklight", "Flask of Darklight", "elixir",
                   "+75 Spell Power and +75 Healing and +10 Intellect for 30 minutes. Flask (guardian).",
                   buff_category="guardian", sell_price=2200,
                   stat_bonuses={"spell_power": 75, "healing_power": 75, "intellect": 10})),
    ("elixirs", _c("sea_tonic_ambergris", "Ambergris Tonic", "elixir",
                   "+12 to Strength, Agility, Intellect, Spirit and Stamina for 30 minutes. Battle elixir: one at "
                   "a time.", buff_category="battle", sell_price=900,
                   stat_bonuses={"strength": 12, "agility": 12, "intellect": 12, "spirit": 12, "stamina": 12})),
    ("cooked_drinks", _c("sea_drink_sunweed_tea", "Sunweed Tea", "drink",
                         "Golden and a little salty. Restores mana over 36 seconds while you rest, and leaves you "
                         "refreshed (+14 Spirit, +5 Mana per turn) for 30 minutes. A drink's buff stacks with a "
                         "meal's.", effect_value=2400, effect_duration=36, cooldown_seconds=2, sell_price=120,
                         buff_category="drink", stat_bonuses={"spirit": 14, "mp5": 5})),
]
for _cid, _name, _desc, _hp in [
        ("sea_meal_coral_trout", "Grilled Coral Trout", "Charred on a leaf with a squeeze of lime, the way Pearlwatch "
                                                        "does it.", 2200),
        ("sea_meal_trevally_steak", "Trevally Steak", "A thick seared steak off the reef's hardest fighter.", 2200),
        ("sea_meal_lanternfish_chowder", "Lanternfish Chowder", "The little fish keep glowing in the bowl, which "
                                                               "puts some people off. Not divers.", 2200),
        ("sea_feast_deepcaller", "Deepcaller's Feast", "Enough for the whole bell: three kinds of fish, golden "
                                                       "seaweed and ambergris butter.", 2600)]:
    CONSUMABLES.append(("cooked_meals", _c(
        _cid, _name, "meal", f"{_desc} Restores health over 30 seconds while you rest, and leaves you well fed "
                             f"({_food(MEALS[_cid])}) for 30 minutes.",
        effect_value=_hp, effect_duration=30, cooldown_seconds=2, sell_price=130, buff_category="food",
        stat_bonuses=dict(MEALS[_cid]))))
#: (id, trade, makes, count, skill, inputs)
CONSUMABLE_RECIPES = [
    ("sea_brew_potion_sunweed", "alchemy", "sea_potion_sunweed", 1, 305, {"herb_sunweed": 2, "vial_crystal": 1}),
    ("sea_brew_potion_kelpheart", "alchemy", "sea_potion_kelpheart", 1, 315,
     {"herb_kelpheart": 2, "herb_sunweed": 1, "vial_crystal": 1}),
    ("sea_brew_elixir_tides", "alchemy", "sea_elixir_tides", 1, 310, {"herb_sunweed": 3, "vial_crystal": 1}),
    ("sea_brew_elixir_deep_sight", "alchemy", "sea_elixir_deep_sight", 1, 320,
     {"herb_darklight_lily": 2, "herb_kelpheart": 1, "vial_crystal": 1}),
    ("sea_brew_flask_deep", "alchemy", "sea_flask_deep", 1, 322,
     {"herb_kelpheart": 4, "herb_darklight_lily": 2, "mob_ambergris": 1, "vial_crystal": 1}),
    ("sea_brew_flask_darklight", "alchemy", "sea_flask_darklight", 1, 322,
     {"herb_darklight_lily": 4, "herb_kelpheart": 2, "mob_ambergris": 1, "vial_crystal": 1}),
    ("sea_brew_tonic_ambergris", "alchemy", "sea_tonic_ambergris", 1, 318,
     {"mob_ambergris": 1, "herb_sunweed": 2, "vial_crystal": 1}),
    ("sea_cook_sunweed_tea", "cooking", "sea_drink_sunweed_tea", 2, 305, {"herb_sunweed": 2, "salt": 1}),
    ("sea_cook_coral_trout", "cooking", "sea_meal_coral_trout", 2, 305, {"fish_coral_trout": 2, "salt": 1}),
    ("sea_cook_trevally_steak", "cooking", "sea_meal_trevally_steak", 2, 315,
     {"fish_giant_trevally": 2, "cook_spice": 1}),
    ("sea_cook_lanternfish_chowder", "cooking", "sea_meal_lanternfish_chowder", 2, 320,
     {"fish_abyssal_lanternfish": 2, "herb_kelpheart": 1, "cook_water": 1}),
    ("sea_cook_deepcaller_feast", "cooking", "sea_feast_deepcaller", 5, 322,
     {"fish_coral_trout": 3, "fish_giant_trevally": 2, "fish_abyssal_lanternfish": 2, "herb_sunweed": 2,
      "mob_ambergris": 1, "cook_spice": 2}),
]


def _book(docs, trade):
    path = ROOT / "data" / {**BFR.TRADE_FILE, "enchanting": "enchanting", "alchemy": "crafting",
                            "cooking": "crafting"}[trade] / "recipes.json"
    d = docs.setdefault(path, json.loads(path.read_text(encoding="utf-8")))
    return d["professions"][trade]["recipes"] if "professions" in d else d["recipes"]


def _scroll_icon(group, icons):
    """A greater scroll of the right group: the one named, else the first that exists."""
    return next((i for i in sorted(icons) if i.startswith(f"enchant_scroll_{group}_") and i.endswith("_greater")),
                None)


def build(bad):
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    from curve_pass import fix_armour
    C.PICKER = Picker()
    docs = {}
    picks = load("data/items/crafted_icons.json")
    known = set(load("data/gathering/materials.json")["materials"])
    for (rid, trade, name, slot, kind, typ, ident, ilvl, flav) in GEAR:
        inputs = GEAR_INPUTS[trade][ilvl]
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        out = {"kind": kind, "slot": slot, "stat_template": C.IDENTITIES[ident][1], "item_level": ilvl,
               "rarity": "rare", "material_tier": KIT_TIER[trade], "identity": ident, "flavor": flav,
               "fixed_item_level": True, "required_level": BFR.WORN_AT}
        gid = ident
        if kind == "weapon":
            out["weapon_type"] = typ
            gid = C.weapon_identity(typ, ident)
        else:
            out["armor_type"] = typ
        item = C.author(rid, {"name": name, "output": dict(out)}, gid, flav)
        bad += C.audit_item("sea recipe", rid, item)
        item["required_level"] = BFR.WORN_AT
        unclash(item)
        fit_to_curve(item)
        fix_armour(item)
        out["item"] = item
        skill = SKILL[ilvl]
        _book(docs, trade)[rid] = {"name": name, "inputs": dict(inputs), "skill_required": skill, "output": out,
                                   "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "trainer",
                                   "sea": True}
        picks["icons"][name] = item.get("icon_id")
    for (rid, trade, name, inputs, mid, n, skill, tool) in PROCESS:
        bad += [f"{rid}: unknown {m}" for m in list(inputs) + [mid] if m not in known]
        rec = {"name": name, "inputs": dict(inputs), "skill_required": skill,
               "output": {"kind": "material", "material_id": mid, **({"count": n} if n > 1 else {})},
               "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "trainer", "sea": True}
        if tool:
            rec["tool"] = tool
        _book(docs, trade)[rid] = rec
    en = load("data/enchanting/enchants.json")
    mats = load("data/gathering/materials.json")
    scrolls = {v["icon_id"] for v in mats["materials"].values() if v.get("material_type") == "enchant_scroll"}
    for eid, (rec, icon, inputs) in ENCHANTS.items():
        icon = icon if icon in scrolls else _scroll_icon(rec["group"], scrolls)
        if not icon:
            bad.append(f"{eid}: no scroll icon for {rec['group']}")
            continue
        bad += [f"{eid}: unknown {m}" for m in inputs if m not in known]
        en["enchants"][eid] = dict(rec)
        what = en["groups"][rec["group"]]["label"].lower()
        mats["materials"][eid] = {"name": rec["name"], "material_type": "enchant_scroll", "profession": "enchanting",
                                  "tier": "endgame", "stack_limit": 20, "sell_price": 2400, "icon_id": icon,
                                  "description": f"A scroll holding an enchantment for {what if what.endswith('s') else what + 's'}. Read it onto gear "
                                                 f"with the Enchant button in your bags."}
        s = rec["skill"]
        _book(docs, "enchanting")["sea_" + eid] = {
            "name": rec["name"], "inputs": dict(inputs), "skill_required": s,
            "output": {"kind": "material", "material_id": eid}, "tool": ["runed_arcanite_rod"],
            "skill_range": [s, s + 5, s + 10, s + 15], "source": "trainer", "sea": True}
        if eid in SEA_ENCHANT_FOUND:
            _book(docs, "enchanting")["sea_" + eid].update(source="drop", found_on=SEA_ENCHANT_FOUND[eid])
    # brewing and cooking
    cd = load("data/consumables/consumable_types.json")
    from world.consumable_prices import floor_for
    from entities.consumable_icons import icon_for
    for cat, rec in CONSUMABLES:
        rec = dict(rec)
        rec["vendor_price"] = max(rec.get("vendor_price") or 0, int(floor_for(cat, rec) or 0) * 5 // 4)
        if icon_for(rec["consumable_id"]) != rec["consumable_id"]:
            bad.append(f"{rec['consumable_id']}: no icon of its own")
        # a party feast stays one (tools/build_party_feasts.py, 11 Dec 2026)
        from build_party_feasts import FEASTS, NOTE
        if rec["consumable_id"] in FEASTS:
            rec["party"] = True
            if NOTE.strip() not in rec["description"]:
                rec["description"] = rec["description"].rstrip() + NOTE
        cd[cat][:] = [x for x in cd[cat] if x.get("consumable_id") != rec["consumable_id"]] + [rec]
    known |= {"vial_crystal", "salt", "cook_spice", "cook_water"}
    names = {r["consumable_id"]: r["name"] for _c2, r in CONSUMABLES}
    for (rid, trade, cid, n, skill, inputs) in CONSUMABLE_RECIPES:
        bad += [f"{rid}: unknown {m}" for m in inputs if m not in known]
        _book(docs, trade)[rid] = {"name": names[cid], "inputs": dict(inputs), "skill_required": skill,
                                   "output": {"kind": "consumable", "consumable_id": cid, **({"count": n} if n > 1
                                                                                              else {})},
                                   "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "trainer",
                                   "sea": True}
    return docs, picks, en, mats, cd


def main():
    bad = []
    docs, picks, en, mats, cd = build(bad)
    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  ", b)
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    save("data/items/crafted_icons.json", picks)
    save("data/enchanting/enchants.json", en)
    save("data/gathering/materials.json", mats)
    save("data/consumables/consumable_types.json", cd)
    print(f"sea recipes: {len(CONSUMABLES)} consumables, {len(CONSUMABLE_RECIPES)} brewing and cooking; ", end="")
    print(f"sea recipes: {len(GEAR)} gear, {len(PROCESS)} processing, {len(ENCHANTS)} enchantments")
    return 0


if __name__ == "__main__":
    sys.exit(main())
