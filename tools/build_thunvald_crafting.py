#!/usr/bin/env python3
"""Crafting 325 to 350: Thunvald's. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=.:tools python3 tools/build_thunvald_crafting.py

Kyle, 29 Dec 2026: "Expand out crafting from.325 to 350...I guess new.materials?", "open world in the entire continent should have crafting materials etc.", and then "Not every country. Too much. Treat it like a few new materials max."
So it's four, the same four in every country: STORMVEINED ORE (with a Stormglass in it now and then), STORMWEAVE CLOTH off people, BEHEMOTH LEATHER off beasts, and one herb, the STARPETAL BLOOM. He drew all of their pictures a long time ago, and nothing had ever
used them. What the raids leave behind (cooled_iron_band, unforged_link, drowned_iron, crown_gold) goes into the best of it.

THREE STEPS   328  rare, item level 80, from the trainer      338  rare, item level 83, from the trainer      350  epic, item level 86, and the pattern's on a raid's boss
THE RANK is Grandmaster, and it goes to 350. Nobody's trainer mentions it, or any of this, until Thunvald's open (world/profession_manager.shut).
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_sea_patterns as SP  # noqa: E402
import build_sea_recipes as SR  # noqa: E402

A, W, HOUR = "armor", "weapon", 3600
S1, S2, S3 = (328, 80, "rare"), (338, 83, "rare"), (350, 86, "epic")
COUNTRIES = ("skarhavn", "vidmark", "sunnavang", "barskog", "kvernfoss", "haugland", "stenhald", "regndal", "holmgang", "stenmel", "tordenvik", "myrvann", "glodmark", "nordglim", "isbrodd", "dypnatt", "sotviken", "hjarteslag", "kongsfall")
#: the four, as they'll be from now on: id -> what changes in its record
MATERIALS = {
    "ore_stormveined": {"skill_range": [325, 340, 355, 370], "sell_price": 460, "description": "Blue-gray rock with a vein of lightning down the middle, and it's still going. It hums. Thunvald's full of it, and nobody leaves it near a compass."},
    "bar_stormveined": {"skill_range": [325, 340, 355, 370], "sell_price": 920, "description": "You've got to pour it in between the flashes. It's lighter than steel, and your hair stands up."},
    "cloth_stormweave": {"skill_range": [325, 340, 355, 370], "sell_price": 420},
    "bolt_stormweave": {"skill_range": [330, 345, 360, 375], "sell_price": 1300},
    "leather_behemoth": {"skill_range": [325, 340, 355, 370], "sell_price": 460, "description": "It's off something as big as a barn. It's as thick as your hand, and it's been rained on by experts."},
    "herb_starpetal_bloom": {"name": "Starpetal Bloom", "material_type": "herb", "profession": "herbalism", "tier": "endgame", "skill_range": [325, 340, 355, 370], "sell_price": 560, "stack_limit": 20, "icon_id": "starpetal_bloom",
                             "description": "It only opens above the clouds, and it shuts if you talk to it. There's a bit of light left on your fingers afterward."},
}
IRON, LINK, DROWNED, GOLD = "cooled_iron_band", "unforged_link", "drowned_iron", "crown_gold"
BAR, BOLT, HIDE, HERB, GLASS, PLANK = "bar_stormveined", "bolt_stormweave", "leather_behemoth", "herb_starpetal_bloom", "gem_stormglass", "plank_dreamwillow"
#: what each trade puts into a piece at each step. The raid's own is added to the last one
INPUTS = {
    "blacksmithing": ({BAR: 12}, {BAR: 16, GLASS: 1}, {BAR: 20, GLASS: 2}), "leatherworking": ({HIDE: 14, BAR: 2}, {HIDE: 18, BAR: 3}, {HIDE: 22, BAR: 4, GLASS: 1}), "tailoring": ({BOLT: 8}, {BOLT: 11, HERB: 3}, {BOLT: 14, HERB: 6, GLASS: 1}),
    "woodworking": ({PLANK: 12, BAR: 4}, {PLANK: 16, BAR: 6}, {PLANK: 18, BAR: 10, GLASS: 1}), "jewelcrafting": ({BAR: 4, GLASS: 1}, {BAR: 5, GLASS: 2}, {BAR: 6, GLASS: 3}), "engineering": ({BAR: 10, "part_pressure_valve": 2}, {BAR: 12, "part_pressure_valve": 3, GLASS: 1}, {BAR: 16, "part_pressure_valve": 4, GLASS: 2}),
}
RAID_SHARE = 5
#: whose color they're turned to: the whale's, the Three Nights', the deep's, and the kings'
FROM = {"thc_last_giant_shield": "gear_epic_shield_2", "thc_unforged_blade": "gear_epic_sword_2h_2", "thc_long_evening_cloak": "gear_epic_fq_banner_cloak_of_the_silver_vow", "thc_house_eaters_goggles": "gear_epic_crafted_sylvanite_gyro_goggles"}
HUES = {IRON: 0.55, LINK: 0.78, DROWNED: 0.46, GOLD: 0.12}
#: (id, trade, name, slot, kind, type, identity, step, what it says, the boss with the pattern, and what that raid leaves behind)
GEAR = [
    ("thc_stormveined_greaves", "blacksmithing", "Stormveined Greaves", "feet", A, "plate", "strength_hit", S1, "They spark when you're in a hurry.", None, None),
    ("thc_stormveined_girdle", "blacksmithing", "Stormveined Girdle", "waist", A, "plate", "tank", S1, "It hums against your ribs. You'll miss it when it's off.", None, None),
    ("thc_stormveined_warhelm", "blacksmithing", "Stormveined Warhelm", "head", A, "plate", "crusader", S2, "It's a good helm, in any weather, and it's usually brought some.", None, None),
    ("thc_stormveined_longblade", "blacksmithing", "Stormveined Longblade", "main_hand", W, "sword_1h", "strength_haste", S2, "There's a flash, and then there's the sword.", None, None),
    ("thc_behemoth_boots", "leatherworking", "Behemoth-Hide Boots", "feet", A, "leather", "agility", S1, "They've left some very deep footprints, and not by themselves.", None, None),
    ("thc_behemoth_coif", "leatherworking", "Behemoth-Hide Coif", "head", A, "mail", "hunter_crit", S1, "It's got an ear on. It isn't yours.", None, None),
    ("thc_behemoth_wraps", "leatherworking", "Behemoth-Hide Wraps", "wrist", A, "leather", "arcane_crit", S2, "The runes had to be put on with a chisel.", None, None),
    ("thc_behemoth_harness", "leatherworking", "Behemoth-Hide Harness", "chest", A, "leather", "bear", S2, "You could be sat on, in that, and you'd only be annoyed.", None, None),
    ("thc_stormweave_sash", "tailoring", "Stormweave Sash", "waist", A, "cloth", "haste_caster", S1, "It ties itself. You've got to hold still.", None, None),
    ("thc_stormweave_mitts", "tailoring", "Stormweave Mitts", "hands", A, "cloth", "healer", S1, "They tingle. Whoever you've got hold of says so as well.", None, None),
    ("thc_stormweave_cowl", "tailoring", "Stormweave Cowl", "head", A, "cloth", "caster_crit", S2, "It's always just about to rain in there.", None, None),
    ("thc_storm_strung_bow", "woodworking", "Storm-Strung Longbow", "ranged", W, "bow", "hunter_crit", S1, "The string's a bit of the vein, drawn out. Don't pluck it for fun.", None, None),
    ("thc_storm_shod_staff", "woodworking", "Storm-Shod Staff", "main_hand", W, "staff", "caster_crit", S2, "It's got an iron foot on, so you're always holding on to one end of it.", None, None),
    ("thc_stormglass_band", "jewelcrafting", "Stormglass Band", "ring", A, None, "strength_crit", S1, "The fork of lightning in it's pointing at somebody.", None, None),
    ("thc_stormglass_pendant", "jewelcrafting", "Stormglass Pendant", "neck", A, None, "high_healer", S2, "It gets warm a minute or so before you're needed.", None, None),
    ("thc_storm_coil_rifle", "engineering", "Storm-Coil Rifle", "ranged", W, "gun", "marksman", S2, "You don't pull the trigger. You let go of it.", None, None),
    # ---------------------------------------------------------------- and with something out of a raid in it
    ("thc_band_breaker_plate", "blacksmithing", "Breastplate of the Broken Bands", "chest", A, "plate", "strength_crit", S3, "There used to be four of them, and they'd gone round something. Now they go round you.", "Vargrind, the Iron Warden", IRON),
    ("thc_oath_iron_legguards", "blacksmithing", "Oath-Iron Legguards", "legs", A, "plate", "tank", S3, "They'd never let anybody by. They've promised.", "Vardulf Chainbearer", GOLD),
    ("thc_unforged_blade", "blacksmithing", "The Blade That Wasn't", "main_hand", W, "sword_2h", "strength_hit", S3, "Look at it from the one side, and you're only holding a handle.", "Haldan, the Forge King", LINK),
    ("thc_dawn_warden_helm", "blacksmithing", "Helm of the Open Window", "head", A, "plate", "plate_healer", S3, "Somebody's left a light on in it.", "Aurvald, Light of Lysby", GOLD),
    ("thc_drowned_jerkin", "leatherworking", "Four-Mile Jerkin", "chest", A, "leather", "rogue_crit", S3, "Nothing's as quiet as four miles down.", "Moragh the Lurker", DROWNED),
    ("thc_hart_king_leggings", "leatherworking", "Leggings of the Hart-King", "legs", A, "leather", "arcane_crit", S3, "There's a different month down each leg.", "Eirvind Hartsblood", GOLD),
    ("thc_heartsong_hauberk", "leatherworking", "Heartsong Hauberk", "chest", A, "mail", "tide_healer", S3, "It goes about once a minute, if you leave it be.", "Perlind, the Pearl Warden", IRON),
    ("thc_black_tide_leggings", "leatherworking", "Blacktide Mail Leggings", "legs", A, "mail", "hunter_crit", S3, "Four hundred voices, and they're all holding their breath.", "Velissa Blacktide", DROWNED),
    ("thc_three_nights_robe", "tailoring", "Robe of the Three Nights", "chest", A, "cloth", "haste_caster", S3, "It's gold, and it's violet, and it's red, and it depends on what you've been dreaming about.", "Morkvind, the Night Lord", LINK),
    ("thc_net_menders_raiment", "tailoring", "Net-Mender's Raiment", "chest", A, "cloth", "high_healer", S3, "\"If you fall,\" it says round the hem.", "Nobody's King", GOLD),
    ("thc_long_evening_cloak", "tailoring", "Cloak of the Long Evening", "back", A, "cloth", "caster_crit", S3, "It was a sail. It's been a good way up.", "Hrafnir Ironhook", IRON),
    ("thc_last_giant_shield", "woodworking", "The Last Giant's Door", "off_hand", W, "shield", "shield_tank", S3, "He'd held the bridge with it, until there wasn't a bridge.", "Vigmar, the Last Giant", LINK),
    ("thc_storm_crown_staff", "woodworking", "Staff of the Struck Oak", "main_hand", W, "staff", "caster", S3, "Nine times. It's still got its leaves on.", "Hrodgar Stormcrown", GOLD),
    ("thc_long_fall_bow", "woodworking", "The Long Fall", "ranged", W, "bow", "deadeye", S3, "You let go, and you count, and a good while later something lands.", "Uthgar, King of the Deep", DROWNED),
    ("thc_link_number_two", "jewelcrafting", "Link Number Two", "ring", A, None, "strength_haste", S3, "They never made another. You did.", "The Kings' Champions", LINK),
    ("thc_moonburn_choker", "jewelcrafting", "Moonburn Choker", "neck", A, None, "arcane_crit", S3, "She rolled a pearl out under the door for you, and you cut a stone to go with it.", "Sligra, the Lamprey Queen", IRON),
    ("thc_eighteen_signet", "jewelcrafting", "Signet of the Eighteen", "ring", A, None, "high_healer", S3, "There's a small crown cut in it, and it's got a dent.", "Thorkel, the Winter King", GOLD),
    ("thc_shell_cracker", "engineering", "Gholm's Tower Gun", "ranged", W, "gun", "sharpshooter", S3, "\"Something moved,\" it says on the stock, in somebody's best handwriting.", "Gholm Shellbreaker", DROWNED),
    ("thc_house_eaters_goggles", "engineering", "Goggles for Seeing Under the Bed", "head", A, "leather", "agility", S3, "There's nothing there. That's what they're for. You can go to sleep.", "Nidgrim, the House-Eater", LINK),
]


def _proc(trig, ch, icd, eid, name, turns, mods, text, stacks=1):
    return {"trigger": trig, "chance": ch, "icd": icd, "describe": text,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns, "potency": 0, "stat_mods": mods, "on_target": False, "max_stacks": stacks}}


#: what some of the raids' pieces do
PROCS = {
    "thc_band_breaker_plate": _proc("on_weapon_swing", 15, 4, "thc_a_band_goes", "A Band Goes", 4, {"crit_rating": 120}, "Your attacks have a 15% chance to break a band: 12% critical strike for 4 turns. Can't happen again for 4 turns."),
    "thc_unforged_blade": {"trigger": "on_weapon_swing", "chance": 12, "icd": 3, "extra_attack": True, "describe": "12% chance on each attack for the side that isn't there to land as well, and you attack again at once. Can't happen again for 3 turns."},
    "thc_oath_iron_legguards": _proc("on_damage_taken", 20, 5, "thc_promised", "I Promised", 4, {"damage_taken_pct": -0.08}, "When you're struck you have a 20% chance to keep your promise: 8% less damage taken for 4 turns. Can't happen again for 5 turns."),
    "thc_drowned_jerkin": _proc("on_weapon_swing", 25, 0, "thc_four_miles", "Four Miles Down", 8, {"attack_power": 30}, "Your attacks have a 25% chance to take you a bit further down: 30 Attack Power for 8 turns, stacking up to 6 times.", 6),
    "thc_hart_king_leggings": _proc("on_damage_cast", 25, 0, "thc_months", "Another Month", 8, {"spell_power": 12}, "Your damaging spells have a 25% chance to turn the month over: 12 Spell Power for 8 turns, stacking up to 6 times.", 6),
    "thc_three_nights_robe": _proc("on_damage_cast", 15, 5, "thc_third_night", "The Third Night", 4, {"haste_rating": 150}, "Your damaging spells have a 15% chance to bring on the Third Night: 150 Haste Rating for 4 turns. Can't happen again for 5 turns."),
    "thc_net_menders_raiment": {"trigger": "on_heal_cast", "chance": 20, "icd": 3, "smart_heal_pct": 35, "describe": "20% chance on each heal to catch somebody else: your most wounded ally is healed for 35% as much. Can't happen again for 3 turns."},
    "thc_heartsong_hauberk": _proc("on_heal_cast", 25, 0, "thc_heartbeat", "Once a Minute", 8, {"healing_power": 18}, "Your heals have a 25% chance to fall in with the heartbeat: 18 Healing Power for 8 turns, stacking up to 6 times.", 6),
    "thc_last_giant_shield": _proc("on_damage_taken", 15, 5, "thc_holds_the_bridge", "Holding the Bridge", 3, {"block_rating": 200, "armor_pct": 10}, "When you're struck you have a 15% chance to hold the bridge: 200 Block Rating and 10% more armor for 3 turns. Can't happen again for 5 turns."),
    "thc_storm_crown_staff": {"trigger": "on_damage_cast", "chance": 12, "icd": 4, "splash_damage": {"pct": 0.5, "school": "nature", "max_targets": 2}, "describe": "12% chance on each damaging spell for the oak to be struck again, hitting up to 2 other enemies for half as much nature damage. Can't happen again for 4 turns."},
    "thc_long_fall_bow": _proc("on_weapon_swing", 15, 4, "thc_still_falling", "Still Falling", 4, {"damage_dealt_pct": 6}, "Your attacks have a 15% chance to still be falling: 6% more damage for 4 turns. Can't happen again for 4 turns."),
    "thc_link_number_two": _proc("on_weapon_swing", 12, 5, "thc_and_another", "And Another", 5, {"attack_power": 170}, "Your attacks have a 12% chance to add a link: 170 Attack Power for 5 turns. Can't happen again for 5 turns."),
}
#: (id, trade, name, inputs, output, how many, skill)
PROCESS = [("thc_bolt_stormweave", "tailoring", "Bolt of Stormweave", {"cloth_stormweave": 3}, BOLT, 1, 325, None)]


def _e(name, group, skill, stats, fam, inputs, proc=None, icon=None):
    rec = {"name": name, "title": name.split(": ")[1], "group": group, "family": fam, "tier": 7, "rank": 1, "level": 60, "skill": skill, "stats": stats, "hybrid": proc is None}
    if proc:
        rec["proc"] = proc
    return rec, icon, inputs


DUST = "eclipse_essence"
ENCHANTS = {
    "enchant_bracer_storm_grip": (_e("Enchant Bracer: Grip of the Storm", "bracer", 330, {"attack_power": 13, "crit_rating": 4}, "thc_storm_grip", {DUST: 8, HERB: 4}), None),
    "enchant_chest_giants_breath": (_e("Enchant Chest: Giant's Breath", "chest", 338, {"stamina": 14}, "thc_giants_breath", {DUST: 10, HERB: 6}), None),
    "enchant_ring_starpetal": (_e("Enchant Ring: Starpetal", "ring", 344, {"spell_power": 7, "haste_rating": 2}, "thc_starpetal", {DUST: 10, HERB: 8, GLASS: 1}, icon="enchant_scroll_gloves_agi_greater"), None),
    "enchant_weapon_held_breath": (_e("Enchant Weapon: The Space Before the Thunder", "weapon", 350, {}, "thc_before_the_thunder", {DUST: 16, GLASS: 3, LINK: 5},
                                      {"trigger": "on_weapon_swing", "chance": 8, "icd": 4, "splash_damage": {"pct": 0.5, "school": "nature", "max_targets": 2}, "describe": "8% chance on each attack for the thunder to catch up with it, striking up to 2 other enemies for half as much nature damage. Can't happen again for 4 turns."}), "High King Eystein"),
    "enchant_weapon_her_song": (_e("Enchant Weapon: What She Was Singing", "weapon", 350, {}, "thc_her_song", {DUST: 16, GLASS: 3, IRON: 5},
                                   {"trigger": "on_heal_cast", "chance": 12, "icd": 4, "smart_heal_pct": 30, "describe": "12% chance on each heal for somebody else to hear it: your most wounded ally is healed for 30% as much. Can't happen again for 4 turns."}), "Blodvarr, the Red Tide"),
    "enchant_weapon_every_window": (_e("Enchant Weapon: A Light in Every Window", "weapon", 350, {}, "thc_every_window", {DUST: 16, GLASS: 3, GOLD: 5},
                                       {"trigger": "on_damage_cast", "chance": 12, "icd": 5, "apply_effect": {"effect_id": "thc_window", "name": "A Light in Every Window", "effect_type": "buff", "duration": 3, "potency": 0, "stat_mods": {"damage_dealt_pct": 6}, "on_target": False},
                                        "describe": "12% chance on each damaging spell to light a window: 6% more damage for 3 turns. Can't happen again for 5 turns."}), "Aurvald, the Lantern King"),
}
_c = SR._c
CONSUMABLES = [
    ("health_potions", _c("thc_potion_big_swig", "Giant's Swig", "health_potion", "It's one swallow, for a giant. You'll want both hands.", effect_value=2500, effect_duration=0, level_multiplier=2.6, sell_price=1100)),
    ("mana_potions", _c("thc_potion_clear_night", "Bottle of a Clear Night", "mana_potion", "There's nothing in it but dark, and it's very refreshing.", effect_value=2500, effect_duration=0, level_multiplier=2.4, sell_price=1100)),
    ("elixirs", _c("thc_elixir_long_arm", "Elixir of the Long Arm", "elixir", "+60 Attack Power and +25 Critical Strike Rating for 30 minutes. Battle elixir: one at a time.", buff_category="battle", sell_price=320, stat_bonuses={"attack_power": 60, "crit_rating": 25})),
    ("elixirs", _c("thc_elixir_starpetal", "Starpetal Elixir", "elixir", "+45 Spell Power and +20 Haste Rating for 30 minutes. Battle elixir: one at a time.", buff_category="battle", sell_price=320, stat_bonuses={"spell_power": 45, "haste_rating": 20})),
    ("elixirs", _c("thc_flask_standing_ground", "Flask of the Standing Ground", "elixir", "+60 Stamina and +300 Armor for 1 hour. Flask (guardian).", buff_category="guardian", sell_price=2600, effect_duration=HOUR, stat_bonuses={"stamina": 60, "armor": 300})),
]
#: off the beasts up there. There's a lot of meat on them
MEALS = {
    "thc_meal_behemoth_rib": ("A Rib, Between Six", {"strength": 31, "stamina": 31}, "You'd need a cart for a whole one."), "thc_meal_ladder_stew": ("Ladder Stew", {"agility": 31, "stamina": 31}, "You can't reach the pot without one."),
    "thc_meal_starpetal_roll": ("Starpetal Roll", {"spell_power": 47, "intellect": 17}, "It's as big as a cartwheel, and it glows. Start from the outside."), "thc_meal_grandmothers_porridge": ("Porridge With the Spoon Standing Up", {"healing_power": 57, "spirit": 17}, "If the spoon falls over, you've got to start again."),
}
for _i, (_n, _s, _d) in MEALS.items():
    CONSUMABLES.append(("cooked_meals", _c(_i, _n, "meal", f"{_d} Restores health over 30 seconds while you rest, and leaves you well fed ({SR._food(_s)}) for 1 hour.", effect_value=3000, effect_duration=30, cooldown_seconds=2,
                                           sell_price=170, buff_category="food", stat_bonuses=dict(_s), buff_duration=HOUR)))
RECIPES = [
    ("thc_brew_big_swig", "alchemy", "thc_potion_big_swig", 1, 328, {HERB: 2, "herb_golden_sansam": 1, "vial_crystal": 1}), ("thc_brew_clear_night", "alchemy", "thc_potion_clear_night", 1, 330, {HERB: 2, "herb_dreamfoil": 1, "vial_crystal": 1}),
    ("thc_brew_long_arm", "alchemy", "thc_elixir_long_arm", 1, 335, {HERB: 3, "herb_golden_sansam": 2, "vial_crystal": 1}), ("thc_brew_starpetal", "alchemy", "thc_elixir_starpetal", 1, 340, {HERB: 4, "herb_dreamfoil": 2, "vial_crystal": 1}),
    ("thc_brew_standing_ground", "alchemy", "thc_flask_standing_ground", 1, 350, {HERB: 10, GLASS: 1, DROWNED: 2, "vial_crystal": 1}),
    ("thc_cook_rib", "cooking", "thc_meal_behemoth_rib", 2, 328, {"meat_select": 3, "cook_spice": 1}), ("thc_cook_ladder_stew", "cooking", "thc_meal_ladder_stew", 2, 333, {"meat_aged": 3, "herb_golden_sansam": 1, "cook_water": 1}),
    ("thc_cook_starpetal_roll", "cooking", "thc_meal_starpetal_roll", 2, 339, {"egg_giant": 2, HERB: 1, "salt": 1}), ("thc_cook_porridge", "cooking", "thc_meal_grandmothers_porridge", 2, 344, {"meat_marbled": 2, HERB: 1, "cook_water": 1, "salt": 1}),
]
#: four rune families that never had a fourth rank. It's the way the T1 raids' go (tools/build_raid_crafting.py): twice the good of it, and twice the cost. (family, skill, effects, procs, what it says)
RUNES = [
    ("focus", 328, {"all_damage": 0.14, "aoe_damage": -0.4}, [], "You deal 14% more damage. But your area attacks do 40% less."),
    ("serenity", 333, {"heal_cost_pct": 0.24, "healing_done": -0.11}, [], "Your heals cost 24% less. But your heals are 11% weaker."),
    ("bulwark", 338, {"physical_damage_taken_pct": -0.15, "magic_damage_taken_pct": 0.1}, [], "You take 15% less physical damage. But you take 10% more magic damage."),
    ("rupture", 344, {"all_ability_cost_pct": -0.12}, [{"trigger": "on_damage_cast", "chance": 15, "icd": 0, "describe": "Your attacks can tear the target for 220 more damage.", "damage_flat": 220, "school": "physical"}],
     "Your attacks have a chance to tear for 220 more damage. But abilities cost 12% more."),
]
RUNE_INPUTS = {"rune_ink_illusion": 2, "greater_eternal_essence": 5, "nexus_crystal": 1, GLASS: 1, HERB: 4}
#: consumable -> (the bottle it's made from, hue, color, brightness)
BOTTLES = {"thc_potion_big_swig": ("sea_potion_sunweed", .99, 1.2, 1.0), "thc_potion_clear_night": ("sea_potion_kelpheart", .68, 1.2, .8), "thc_elixir_long_arm": ("sea_elixir_tides", .05, 1.2, 1.0), "thc_elixir_starpetal": ("sea_elixir_deep_sight", .14, 1.0, 1.2),
           "thc_flask_standing_ground": ("sea_flask_deep", .33, .7, 1.0),
           "thc_meal_behemoth_rib": ("raid_meal_tidewardens_steak", .02, 1.1, .95), "thc_meal_ladder_stew": ("sea_meal_lanternfish_chowder", .07, 1.1, .9), "thc_meal_starpetal_roll": ("meal_cooked_x16_pie_59", .14, 1.0, 1.1), "thc_meal_grandmothers_porridge": ("raid_meal_survey_camp_stew", .1, .5, 1.15)}
FLASK_FROM = "The Heart of Himmelhval"


def _save(p, d):
    raw = (ROOT / p).read_text(encoding="utf-8")
    (ROOT / p).write_text(json.dumps(d, indent=1 if raw[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")


def nodes(table):
    """What grows in a country, with Thunvald's own two in it. tools/levelling_zone.py asks for this as well, so a zone that's built again keeps them."""
    if "ore_stormveined" in table:
        return dict(table)
    # (sixteen of them had been asking for a Mountain Silversage, and there's no such thing in the game, so those spots came up empty)
    kept = {k: max(1, v // 2) if k == "ore_thorium" else v for k, v in table.items() if k not in ("herb_starpetal_bloom", "herb_mountain_silversage")}
    return {**kept, "ore_stormveined": 4, "herb_starpetal_bloom": 3}


def _cuts():
    """Stormglass has four cuts, and nobody had ever been able to mine one."""
    g, r = SR.load("data/jewelcrafting/gems.json"), SR.load("data/jewelcrafting/recipes.json")
    for i, cid in enumerate(k for k, c in g["cut_gems"].items() if c["raw"] == GLASS):
        s = 326 + 5 * i
        r["recipes"]["jc_" + cid] = {"name": g["cut_gems"][cid]["name"], "inputs": {GLASS: 1}, "skill_required": s, "output": {"kind": "material", "material_id": cid}, "tool": "jewelers_kit",
                                     "skill_range": [s, s + 5, s + 10, s + 15], "source": "trainer", "needs_zone": "Skarhavn"}
    _save("data/jewelcrafting/recipes.json", r)
    return i + 1


def _runes():
    from PIL import Image
    from slice_rune_sheets import tint
    rd, md, rc = SR.load("data/runecrafting/runes.json"), SR.load("data/gathering/materials.json"), SR.load("data/runecrafting/recipes.json")
    for fam, skill, eff, prs, text in RUNES:
        three, rid = rd["runes"][f"rune_{fam}_3"], f"rune_{fam}_4"
        name = "Storm-Cut " + three["name"].replace("Greater ", "")
        rd["runes"][rid] = {"name": name, "family": fam, "rank": 4, "capstone": False, "role": three["role"], "level": 60, "effects": dict(eff), "procs": [dict(p) for p in prs], "text": text}
        md["materials"][rid] = {"name": name, "material_type": "rune", "profession": "runecrafting", "tier": "endgame", "description": f"{text} Imprint it on a soul (level 60) from the Soul screen.", "stack_limit": 5, "sell_price": 2600,
                                "icon_id": rid, "needs_zone": "Skarhavn"}
        rc["recipes"]["rc_" + rid] = {"name": name, "inputs": dict(RUNE_INPUTS), "skill_required": skill, "output": {"kind": "material", "material_id": rid}, "count": 1, "skill_range": [skill, skill + 5, skill + 10, skill + 15],
                                      "source": "trainer", "needs_zone": "Skarhavn"}
        out = ROOT / f"assets/gathering_nodes/runes/{rid}.png"
        if not out.exists():
            tint(Image.open(ROOT / f"assets/gathering_nodes/runes/rune_{fam}.png").convert("RGBA"), (120, 190, 255), 1.0).save(out)
    for p, d in (("data/runecrafting/runes.json", rd), ("data/gathering/materials.json", md), ("data/runecrafting/recipes.json", rc)):
        _save(p, d)


def main():
    import build_caverns_crafting as CV
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    C.PICKER = Picker()
    bad, docs = [], {}
    CV.ICONS, CV.BOTTLES = {}, BOTTLES
    CV.paint()
    md = SR.load("data/gathering/materials.json")
    for k, v in MATERIALS.items():
        md["materials"][k] = {**md["materials"].get(k, {}), **v, "needs_zone": "Skarhavn"}
    _save("data/gathering/materials.json", md)
    sm = SR.load("data/gathering/smelting_recipes.json")
    sm["recipes"]["bar_stormveined"].update(inputs={"ore_stormveined": 1}, skill_required=325)
    _save("data/gathering/smelting_recipes.json", sm)
    nd = SR.load("data/gathering/node_pools.json")
    for z in COUNTRIES:
        t = nd["zones"][z]["table"]
        if "ore_stormveined" not in t:
            nd["zones"][z]["table"] = nodes(t)
    _save("data/gathering/node_pools.json", nd)
    gd = SR.load("data/gathering/gem_drops.json")
    gd["drops"]["ore_stormveined"] = [["gem_stormglass", 0.10]]
    _save("data/gathering/gem_drops.json", gd)
    pr = SR.load("data/professions/professions.json")
    pr["tiers"] = [t for t in pr["tiers"] if t["name"] != "Grandmaster"] + [{"name": "Grandmaster", "cap": 350, "required_level": 60, "cost": 3000000, "needs_zone": "Skarhavn"}]
    _save("data/professions/professions.json", pr)
    # ---- the gear
    picks = SR.load("data/items/crafted_icons.json")
    known = set(md["materials"])
    creatures = set(SR.load("data/creatures/creatures.json")["creatures"])
    found, names = {}, set()
    for (rid, trade, name, slot, kind, typ, ident, (skill, ilvl, rarity), flav, boss, extra) in GEAR:
        if name in names:
            bad.append(f"{name}: twice")
        names.add(name)
        if ident not in C.IDENTITIES:
            bad.append(f"{rid}: no identity {ident}")
            continue
        if boss and boss not in creatures:
            bad.append(f"{rid}: no creature {boss}")
        base = dict(INPUTS[trade][(S1, S2, S3).index((skill, ilvl, rarity))])
        inputs = {m: max(1, round(n * SP.SHARE.get(slot, 0.8))) for m, n in base.items()}
        if extra:
            inputs[extra] = RAID_SHARE
        bad += [f"{rid}: unknown {m}" for m in inputs if m not in known]
        SP.author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, ilvl, rarity, flav, inputs, skill, boss)
        if boss:
            found[boss] = rid
    # ---- and the rest of it, by the sea's writer
    SR.GEAR, SR.PROCESS, SR.ENCHANTS = [], PROCESS, {k: v[0] for k, v in ENCHANTS.items()}
    SR.SEA_ENCHANT_FOUND = {k: b for k, (_r, b) in ENCHANTS.items() if b}
    SR.CONSUMABLES, SR.CONSUMABLE_RECIPES = CONSUMABLES, RECIPES
    kept = dict(picks["icons"])
    _load = SR.load
    more, _p, en, mats, cd = SR.build(bad)
    for path, d in more.items():
        if path in docs:                                        # the gear's gone into the one copy, and these into another
            for a, b in ((docs[path], d),):
                rows = [(p, x) for p, x in b["professions"].items()] if "professions" in b else [(None, b)]
                for p, x in rows:
                    here = a["professions"][p]["recipes"] if p else a["recipes"]
                    here.update({k: v for k, v in x["recipes"].items() if (k.startswith("thc_") and k not in {g[0] for g in GEAR}) or k in {"sea_" + e for e in ENCHANTS}})
        else:
            docs[path] = d
    picks["icons"].update(kept)
    from tools.reward_icons import own_icon
    EXTRA = {g[0]: g[10] for g in GEAR if g[10]}
    n = 0
    for d in docs.values():
        for book in ([p["recipes"] for p in d["professions"].values()] if "professions" in d else [d["recipes"]]):
            for rid, r in book.items():
                if rid.startswith("thc_") or rid in {"sea_" + e for e in ENCHANTS}:
                    r["needs_zone"] = "Skarhavn"
                    n += 1
                    if r["output"].get("consumable_id") == "thc_flask_standing_ground":
                        r.update(source="drop", found_on=FLASK_FROM)
                        found[FLASK_FROM] = rid
                    if "jewelcrafting" in str(rid) or rid in {g[0] for g in GEAR if g[1] == "jewelcrafting"}:
                        r["tool"] = "jewelers_kit"
                    if rid in EXTRA:                          # one of the raids': a picture that nothing else has got
                        it = r["output"]["item"]
                        picks["icons"][it["name"]] = own_icon(it, rid, HUES[EXTRA[rid]], 0.62, prefix="gear_epic_", start=FROM.get(rid))
                    if rid in PROCS:
                        r["output"]["item"]["proc"] = dict(PROCS[rid])
    for e, (_r, b) in ENCHANTS.items():
        if b:
            found[b] = "sea_" + e
    if bad:
        print("PROBLEMS:\n  " + "\n  ".join(bad))
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p, d in (("data/items/crafted_icons.json", picks), ("data/enchanting/enchants.json", en), ("data/gathering/materials.json", mats), ("data/consumables/consumable_types.json", cd)):
        _save(p, d)
    rf = SR.load("data/professions/recipe_finds.json")
    clash = [b for b, r in found.items() if rf["creatures"].get(b, r) != r]
    if clash:
        print("PROBLEMS: these have a pattern already:", clash)
        return 1
    rf["creatures"].update(found)
    rf["exclusive"] = sorted(set(rf["exclusive"]) | set(found.values()))
    _save("data/professions/recipe_finds.json", rf)
    _runes()
    n += _cuts()
    print(f"Thunvald's crafting: 4 materials in {len(COUNTRIES)} countries, {n + len(RUNES)} recipes, {len(found)} of them on a raid's boss")
    return 0


if __name__ == "__main__":
    sys.exit(main())
