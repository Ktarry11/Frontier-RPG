#!/usr/bin/env python3
"""The Unbroken Horn's quartermaster, shelf and recipes (docs/unbroken_horn_shelf.md). Idempotent.

    PYTHONPATH=. python3 tools/build_unbroken_horn.py [--check]

Kyle, 6-7 Dec 2026: "the horn quartermaster will be in bloodhoof once fully restored" (after mq6_a_full_town); the
shelf ladder he picked, Friendly supplies, Honored item level 70 blues, Revered 72 epics, Exalted 75 epics; Horn recipes
for every crafting trade, four or five each, the gear trades' at 72 and 75 and alchemy, enchanting and cooking making
raid consumables, all locked behind standing and visible; "crafting reward should be hard earned and slow".

The Horn's quests stop a quarter of the way into Honored (factions.json quest_rep.cap_standing): what's past that waits
on the raid, and the shelf shows it locked so players see what they're working toward.

Writes:
  * the quartermaster's shelf (data/items/faction_rewards.json, tools/build_faction_rewards.author_unique) and the
    faction's vendor_stock (data/factions/factions.json) for bt_horn_qm, who build_mulgore_people places;
  * the Horn's consumables (data/consumables/consumable_types.json; art from Kyle's guild sheet,
    tools/slice_crafters_guild_icons.py) and four enchantments (data/enchanting/enchants.json, their scrolls in
    materials.json);
  * the recipes (rep_horn_*), source "vendor", faction unbroken_horn, made from Mulgore's T1 (tools/build_mulgore_t1.py),
    the heroic rungs and Eclipse Scrap, skill 315 to 325.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_faction_rewards as BFR  # noqa: E402

FID = "unbroken_horn"
QM = "bt_horn_qm"
BLUE, REV, EXA = 70, 72, 75
SCRAP = "eclipse_scrap"


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ------------------------------------------------------------------------------------------------------- the shelf
#: (id, name, slot, kind, type, identity, price in gold, flavour)
HONORED = [
    ("horn_braves_torc", "Brave's Torc of the Horn", "neck", "armor", None, "tank_any", 70,
     "Every brave who stood at the west wall got one, hammered out of a broken spearhead."),
    ("horn_lookout_band", "Lookout's Band", "ring", "armor", None, "caster", 70,
     "Worn by the watchers on Bloodhoof's roofs, who never once looked away."),
    ("horn_kodohide_drape", "Kodohide Drape", "back", "armor", "cloth", "agility", 70,
     "Stitched from the hide of a kodo that carried the wounded out of Narache."),
    ("horn_menders_cuffs", "Mender's Cuffs", "wrist", "armor", "cloth", "healer", 64,
     "Ramona's stitch, on cuffs that have been washed a hundred times and never come clean."),
    ("horn_stalkers_sash", "Stalker's Sash", "waist", "armor", "leather", "agility", 64,
     "The scouts tie their knives to it. The scouts tie everything to it."),
    ("horn_trail_greaves", "Trail-Runner's Greaves", "feet", "armor", "mail", "hunter", 70,
     "Lessa's own pattern. They've walked Torvah's path more times than Torvah has."),
    ("horn_breachers_grips", "Breacher's Grips", "hands", "armor", "plate", "strength", 70,
     "The plates on the knuckles are from the first gate the Horn knocked down."),
    ("horn_shamans_wristwraps", "Wristwraps of the Well", "wrist", "armor", "mail", "tide_healer", 64,
     "Blessed at the Thunderhorn well the night it ran clean again."),
]
REVERED = [
    ("horn_eclipse_mantle", "Mantle of the Waning Sun", "shoulder", "armor", "cloth", "caster_crit", 140,
     "Dyed in the eclipse's own light, which turns out to be the colour of a bruise."),
    ("horn_war_chiefs_crest", "War Chief's Crest", "head", "armor", "plate", "tank", 150,
     "A copy of the helm Torvah wore up the bluff the fourth time. He won't say what happened to his."),
    ("horn_bluffstalker_legs", "Bluffstalker Leggings", "legs", "armor", "leather", "feral", 150,
     "Cut for climbing, with patches where the rock wore through."),
    ("horn_storm_hauberk", "Hauberk of the Rising Storm", "chest", "armor", "mail", "mail_caster", 150,
     "The rings hum when the sky's about to break, which up here is most of the time."),
    ("horn_vigil_signet", "Signet of the Long Vigil", "ring", "armor", None, "healer", 130,
     "Every healer who kept a brave alive through a night on the line wears one."),
    ("horn_siegebreaker_cape", "Siegebreaker's Cape", "back", "armor", "cloth", "strength", 130,
     "Torn at the hem by every wall it's gone over."),
    ("horn_lightkeepers_girdle", "Lightkeeper's Girdle", "waist", "armor", "plate", "plate_healer", 130,
     "Its buckle holds a sliver of the old totem's wood."),
    ("horn_shadowhide_vest", "Shadowhide Vest", "chest", "armor", "leather", "rogue_crit", 150,
     "Skinned from something that came off the rises. Nobody asks what."),
]
EXALTED = [
    ("horn_unbroken_greataxe", "The Unbroken Edge", "main_hand", "weapon", "axe_2h", "strength_hit", 420,
     "Forged from the Hornbreaker's own blade, and it hasn't chipped since."),
    ("horn_gloomwalkers_staff", "Gloomwalker's Staff", "main_hand", "weapon", "staff", "caster", 420,
     "Torvah carved it in the years he wouldn't talk to anyone. It's the only thing he made."),
    ("horn_mothers_mace", "Thunderhorn Mother's Mace", "main_hand", "weapon", "mace_1h", "healer", 380,
     "The well-keepers' mace, carried in front of every healer who goes up the bluff."),
    ("horn_rise_bow", "Bow of the Four Rises", "ranged", "weapon", "bow", "hunter_crit", 400,
     "Strung with sinew from all four rises, and it pulls toward the one you aim at."),
    ("horn_scouts_fang", "Fang of the Last Scout", "main_hand", "weapon", "dagger", "assassin", 380,
     "It belonged to a scout who never came back down. Lessa found it at the foot."),
    ("horn_bulwark_blade", "Blade of the West Wall", "main_hand", "weapon", "sword_1h", "tank_weapon", 380,
     "Held the west wall for one whole night by itself, according to the braves who tell it."),
]
#: Friendly: what the Horn's army runs on, from the stores (tools/build_mulgore_people's siege stock)
FRIENDLY = ["healing_potion_sovereign", "mana_potion_sovereign", "high_table_feast", "kit_field_repair",
            "unique:tabard_unbroken_horn"]
#: THE HORN'S TABARD (Kyle, 7 Dec 2026: "that tabard idea works, but reduced rate etc. so its not faster than raids").
#: Quest rep stops a quarter into Honored and the rest is the raid's; this is the crafter's slower road. Worn while
#: handing in Crafters' Guild contracts it sends the Horn a third of what a tabard usually would (25 rep a
#: Commendation, so about 1,900 a week at the guild's cap and four months from there to Exalted). It does nothing in a
#: heroic (guild_only): the dungeons aren't a road to the Horn.
TABARD = {"name": "Tabard of the Unbroken Horn", "slot": "tabard", "item_level": 1, "rarity": "common",
          "armor_type": None, "weapon_type": None, "primary_stats": {}, "secondary_stats": {}, "armor_value": 0,
          "required_level": 1, "sell_price": 25000,
          "flavor_text": "Worn while you fill the Crafters' Guild's contracts, it sends word of your work to the Horn. "
                         "It does nothing in a dungeon.",
          "icon_id": "tabard_unbroken_horn", "price": 100000, "faction": FID, "tabard_of": FID,
          "guild_only": True, "guild_rate": 1 / 3}

# ----------------------------------------------------------------------------------------------------- consumables
#: (category, record): Kyle's guild sheet drew them (assets/icons/consumables/<id>.png)
CONSUMABLES = [
    ("health_potions", {"consumable_id": "horn_potion_wraithbloom", "name": "Wraithbloom Healing Potion",
                        "consumable_type": "health_potion",
                        "description": "A grey flower steeped until the water stops being grey. It brings you back "
                                       "faster than anything Lotus-Heart ever did.",
                        "effect_value": 2000, "effect_duration": 0, "level_multiplier": 2.4, "required_level": 60,
                        "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 900,
                        "buff_category": None}),
    ("mana_potions", {"consumable_id": "horn_potion_nightcap", "name": "Nightcap Mana Potion",
                      "consumable_type": "mana_potion",
                      "description": "Pressed from the mushrooms that only open in the eclipse's half-light.",
                      "effect_value": 2000, "effect_duration": 0, "level_multiplier": 2.2, "required_level": 60,
                      "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 900,
                      "buff_category": None}),
    ("elixirs", {"consumable_id": "horn_elixir_bloodthistle", "name": "Bloodthistle Battle Elixir",
                 "consumable_type": "elixir",
                 "description": "+22 Strength and +22 Agility for 30 minutes. Battle elixir: one at a time.",
                 "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
                 "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 260,
                 "buff_category": "battle", "stat_bonuses": {"strength": 22, "agility": 22}}),
    ("elixirs", {"consumable_id": "horn_elixir_voidpetal", "name": "Voidpetal Guardian Elixir",
                 "consumable_type": "elixir",
                 "description": "+36 Stamina and +14 Defense Rating for 30 minutes. Guardian elixir: one at a time.",
                 "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
                 "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 260,
                 "buff_category": "guardian", "stat_bonuses": {"stamina": 36, "defense_rating": 14}}),
    ("elixirs", {"consumable_id": "horn_flask_eclipse", "name": "Flask of the Eclipse", "consumable_type": "elixir",
                 "description": "+90 Attack Power and +12 Strength and +12 Agility for 30 minutes. Flask (guardian).",
                 "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
                 "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 2600,
                 "buff_category": "guardian",
                 "stat_bonuses": {"attack_power": 90, "strength": 12, "agility": 12}}),
    ("elixirs", {"consumable_id": "horn_flask_gloam", "name": "Flask of the Gloam", "consumable_type": "elixir",
                 "description": "+90 Spell Power and +90 Healing and +12 Intellect for 30 minutes. Flask (guardian).",
                 "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
                 "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 2600,
                 "buff_category": "guardian",
                 "stat_bonuses": {"spell_power": 90, "healing_power": 90, "intellect": 12}}),
    ("elixirs", {"consumable_id": "horn_flask_unbroken", "name": "Flask of the Unbroken", "consumable_type": "elixir",
                 "description": "+60 Stamina and +22 Defense Rating for 30 minutes. Flask (guardian).",
                 "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
                 "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 2600,
                 "buff_category": "guardian", "stat_bonuses": {"stamina": 60, "defense_rating": 22}}),
    ("weapon_oils", {"consumable_id": "horn_oil_umbral", "name": "Umbral Weapon Oil", "consumable_type": "elixir",
                     "description": "Rub it on your weapon: +36 Attack Power, +24 Spell Power for 30 minutes. One "
                                    "weapon oil at a time.",
                     "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
                     "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 420,
                     "buff_category": "oil", "stat_bonuses": {"attack_power": 36, "spell_power": 24}}),
    ("explosives", {"consumable_id": "horn_bomb_umbrite", "name": "Umbrite Bomb", "consumable_type": "explosive",
                    "description": "Umbrite cracks when it's hot, and so does whatever it's thrown at. Hits every "
                                   "enemy for 800 shadow damage. Uses your turn.",
                    "effect_value": 800, "effect_duration": 0, "level_multiplier": 0.0, "required_level": 60,
                    "cooldown_seconds": 30, "stack_limit": 20, "vendor_price": 0, "sell_price": 1800,
                    "damage_school": "shadow"}),
    ("cooked_meals", {"consumable_id": "horn_feast_warped_kodo", "name": "Warped Kodo Feast",
                      "consumable_type": "meal",
                      "description": "Enough for the whole line. Restores health over 30 seconds while you rest, and "
                                     "leaves you well fed (+22 Strength, +22 Agility, +22 Intellect, +22 Spirit, +22 "
                                     "Stamina) for 30 minutes.",
                      "effect_value": 2800, "effect_duration": 30, "level_multiplier": 0.0, "required_level": 60,
                      "cooldown_seconds": 2, "stack_limit": 20, "vendor_price": 0, "sell_price": 160,
                      "buff_category": "food",
                      "stat_bonuses": {"strength": 22, "agility": 22, "intellect": 22, "spirit": 22, "stamina": 22}}),
    ("cooked_meals", {"consumable_id": "horn_meal_eclipse_kodo_steak", "name": "Eclipse-Seared Kodo Steak",
                      "consumable_type": "meal",
                      "description": "Seared black on the outside and red all the way through. Restores health over "
                                     "30 seconds while you rest, and leaves you well fed (+28 Stamina, +14 Strength, "
                                     "+14 Agility, +14 Intellect) for 30 minutes.",
                      "effect_value": 2400, "effect_duration": 30, "level_multiplier": 0.0, "required_level": 60,
                      "cooldown_seconds": 2, "stack_limit": 20, "vendor_price": 0, "sell_price": 130,
                      "buff_category": "food",
                      "stat_bonuses": {"stamina": 28, "strength": 14, "agility": 14, "intellect": 14}}),
    ("cooked_drinks", {"consumable_id": "horn_drink_wraithbloom", "name": "Wraithbloom Spirit Draught",
                       "consumable_type": "drink",
                       "description": "Cold, grey and faintly floral. Restores mana over 36 seconds while you rest, "
                                      "and leaves you refreshed (+16 Spirit, +6 Mana per turn) for 30 minutes. A "
                                      "drink's buff stacks with a meal's.",
                       "effect_value": 2600, "effect_duration": 36, "level_multiplier": 0.0, "required_level": 60,
                       "cooldown_seconds": 2, "stack_limit": 20, "vendor_price": 0, "sell_price": 130,
                       "buff_category": "drink", "stat_bonuses": {"spirit": 16, "mp5": 6}}),
    ("cooked_meals", {"consumable_id": "horn_meal_bloodthistle_ribs", "name": "Bloodthistle-Rubbed Ribs",
                      "consumable_type": "meal",
                      "description": "Kauth's own rub, and he won't say what's in it besides the thistle. Restores "
                                     "health over 30 seconds while you rest, and leaves you well fed (+22 Strength, "
                                     "+22 Agility) for 30 minutes.",
                      "effect_value": 2400, "effect_duration": 30, "level_multiplier": 0.0, "required_level": 60,
                      "cooldown_seconds": 2, "stack_limit": 20, "vendor_price": 0, "sell_price": 120,
                      "buff_category": "food", "stat_bonuses": {"strength": 22, "agility": 22}}),
]
#: the one dish without its own picture: a copy of Kauth's ember-glazed ribs at assets/icons/consumables/
#: horn_meal_bloodthistle_ribs.png (the cooking QA and the bag both read the file named after the dish)
ICON_ALIAS = {}

#: enchantment id -> (record for enchants.json, scroll icon)
ENCHANTS = {
    "enchant_weapon_eclipse_might": ({"name": "Enchant Weapon: Eclipse Might", "title": "Eclipse Might",
                                      "group": "weapon", "family": "horn_might", "tier": 6, "rank": 1, "level": 60,
                                      "skill": 320, "stats": {"strength": 9, "agility": 9}, "hybrid": True},
                                     "enchant_scroll_weapon_storm_greater"),
    "enchant_weapon_gloam_sorcery": ({"name": "Enchant Weapon: Gloam Sorcery", "title": "Gloam Sorcery",
                                      "group": "weapon", "family": "horn_sorcery", "tier": 6, "rank": 1, "level": 60,
                                      "skill": 320, "stats": {"spell_power": 16, "intellect": 6}, "hybrid": True},
                                     "enchant_scroll_weapon_storm_greater"),
    "enchant_2h_eclipse": ({"name": "Enchant 2H Weapon: Eclipse", "title": "Eclipse", "group": "2h",
                            "family": "horn_eclipse", "tier": 6, "rank": 1, "level": 60, "skill": 325,
                            "stats": {"strength": 16, "agility": 16}, "hybrid": True},
                           "enchant_scroll_2h_valor_greater"),
    "enchant_chest_unbroken": ({"name": "Enchant Chest: Unbroken", "title": "Unbroken", "group": "chest",
                                "family": "horn_unbroken", "tier": 6, "rank": 1, "level": 60, "skill": 325,
                                "stats": {"stamina": 10, "strength": 4, "agility": 4, "intellect": 4},
                                "hybrid": True},
                               "enchant_scroll_chest_stats_greater"),
}

# ---------------------------------------------------------------------------------------------------------- recipes
#: gear: (id, trade, name, slot, kind, type, identity, item level, standing, flavour)
GEAR = [
    ("rep_horn_umbrite_breastplate", "blacksmithing", "Umbrite Breastplate", "chest", "armor", "plate", "tank", REV,
     "revered", "Hammered in Bloodhoof's own forge, from ore that only grows where the eclipse has been longest."),
    ("rep_horn_umbrite_legplates", "blacksmithing", "Umbrite Legplates", "legs", "armor", "plate", "strength", REV,
     "revered", "Heavy enough that the braves call them the second wall."),
    ("rep_horn_eclipsed_crown", "blacksmithing", "Eclipsed Crown", "head", "armor", "plate", "plate_healer", EXA,
     "exalted", "A dark sun set in a dark ring, and it gives off more light than it should."),
    ("rep_horn_bluffbreaker", "blacksmithing", "Bluffbreaker", "main_hand", "weapon", "mace_2h", "strength", EXA,
     "exalted", "Made to knock rock off the bluff. It does the same to whatever stands on it."),
    ("rep_horn_gloamhide_tunic", "leatherworking", "Gloamhide Tunic", "chest", "armor", "leather", "agility", REV,
     "revered", "Gloamhide holds the dark the way other leather holds the rain."),
    ("rep_horn_gloamscale_leggings", "leatherworking", "Gloamscale Leggings", "legs", "armor", "mail", "hunter", REV,
     "revered", "Scaled over with hide from the rises, and quiet as the night they were cut in."),
    ("rep_horn_wildheart_grips", "leatherworking", "Wildheart Grips of the Horn", "hands", "armor", "leather",
     "feral", EXA, "exalted", "The druids who went up the fourth time wore these. They're the reason anyone came down."),
    ("rep_horn_well_tenders_hauberk", "leatherworking", "Well-Tender's Hauberk", "chest", "armor", "mail",
     "tide_healer", EXA, "exalted", "The Thunderhorn well's keepers wove water-charms into every scale."),
    ("rep_horn_mournweave_robe", "tailoring", "Mournweave Robe", "chest", "armor", "cloth", "caster", REV, "revered",
     "Dark cloth with dull red thread, sewn for the ones who sing the dead back down."),
    ("rep_horn_mournweave_trousers", "tailoring", "Mournweave Trousers", "legs", "armor", "cloth", "healer", REV,
     "revered", "Comfortable enough to kneel in all night, and the Horn's healers do."),
    ("rep_horn_veil_of_the_waning_sun", "tailoring", "Veil of the Waning Sun", "head", "armor", "cloth", "shadow",
     EXA, "exalted", "Woven in the eclipse's light. It hides the wearer's face and nothing else."),
    ("rep_horn_spellbinders_gloves", "tailoring", "Spellbinder's Gloves of the Horn", "hands", "armor", "cloth",
     "arcane_crit", EXA, "exalted", "Each finger is stitched with a different ward. Nobody remembers which is which."),
    ("rep_horn_eclipse_goggles", "engineering", "Eclipse Goggles", "head", "armor", "mail", "mail_caster", REV,
     "revered", "Smoked lenses so you can look straight at the dark sun. Not that anyone wants to."),
    ("rep_horn_umbrite_handcannon", "engineering", "Umbrite Handcannon", "ranged", "weapon", "gun", "hunter", REV,
     "revered", "It kicks like a kodo and it's loud enough to wake the rises."),
    ("rep_horn_stalkers_lenses", "engineering", "Stalker's Lenses", "head", "armor", "leather", "agility", EXA,
     "exalted", "One lens finds the target, the other finds the gap in its armour."),
    ("rep_horn_siege_repeater", "engineering", "Siege Repeater", "ranged", "weapon", "gun", "hunter_crit", EXA,
     "exalted", "Three barrels and a crank. Drogga wanted forty for the climb and got six."),
    ("rep_horn_bloodbark_staff", "woodworking", "Bloodbark Staff", "main_hand", "weapon", "staff", "caster", REV,
     "revered", "The wood still weeps sap when it's cast through."),
    ("rep_horn_bloodbark_longbow", "woodworking", "Bloodbark Longbow", "ranged", "weapon", "bow", "hunter", REV,
     "revered", "Strung tight enough to put an arrow over the bluff's lip."),
    ("rep_horn_elders_rootstaff", "woodworking", "Elder's Rootstaff", "main_hand", "weapon", "staff", "healer", EXA,
     "exalted", "Carved from the last living root on Elder Rise. It grew back in the shape of a staff."),
    ("rep_horn_bloodbark_spear", "woodworking", "Bloodbark War-Spear", "main_hand", "weapon", "polearm",
     "strength_crit", EXA, "exalted", "Long enough to keep the rises at a distance, which isn't far enough."),
    ("rep_horn_eclipse_garnet_band", "jewelcrafting", "Eclipse Garnet Band", "ring", "armor", None, "caster", REV,
     "revered", "The garnet's dark core pulses in time with the wearer's heart."),
    ("rep_horn_sunscar_pendant", "jewelcrafting", "Sunscar Pendant", "neck", "armor", None, "agility", REV, "revered",
     "A topaz with a dark scar through it, set the way the eclipse set the sky."),
    ("rep_horn_bloodmoon_signet", "jewelcrafting", "Bloodmoon Signet", "ring", "armor", None, "strength", EXA,
     "exalted", "The diamond's crimson heart beats very slowly, and a little faster in a fight."),
    ("rep_horn_gloam_choker", "jewelcrafting", "Gloam Sapphire Choker", "neck", "armor", None, "healer", EXA,
     "exalted", "Blue going to violet, and it glows brightest when someone near it is hurt."),
]
#: what each gear trade's Horn work is made of: (revered inputs, exalted inputs)
GEAR_INPUTS = {
    "blacksmithing": ({"bar_umbrite": 12, "bar_sylvanite": 4, SCRAP: 6},
                      {"bar_umbrite": 18, "bar_sylvanite": 6, "eclipse_crystal": 2, SCRAP: 10}),
    "leatherworking": ({"leather_gloamhide": 14, "leather_chimera": 4, SCRAP: 6},
                       {"leather_gloamhide": 20, "leather_chimera": 6, "eclipse_crystal": 2, SCRAP: 10}),
    "tailoring": ({"bolt_mournweave": 10, "bolt_chronoweave": 3, SCRAP: 6},
                  {"bolt_mournweave": 15, "bolt_chronoweave": 5, "eclipse_crystal": 2, SCRAP: 10}),
    "engineering": ({"bar_umbrite": 8, "bar_sylvanite": 4, "part_gear_assembly": 4, SCRAP: 6},
                    {"bar_umbrite": 12, "bar_sylvanite": 6, "part_gear_assembly": 6, "eclipse_crystal": 2,
                     SCRAP: 10}),
    "woodworking": ({"plank_bloodbark": 12, "plank_voidwood": 4, SCRAP: 6},
                    {"plank_bloodbark": 18, "plank_voidwood": 6, "eclipse_crystal": 2, SCRAP: 10}),
    "jewelcrafting": ({"bar_umbrite": 4, "gem_eclipse_garnet": 2, "gem_gloam_sapphire": 1, SCRAP: 6},
                      {"bar_umbrite": 6, "gem_bloodmoon_diamond": 1, "gem_sunscar_topaz": 2, "eclipse_crystal": 2,
                       SCRAP: 10}),
}
#: consumables: (id, trade, makes, count, standing, skill, inputs)
CONSUMABLE_RECIPES = [
    ("rep_horn_potion_wraithbloom", "alchemy", "horn_potion_wraithbloom", 1, "honored", 315,
     {"herb_wraithbloom": 2, "herb_bloodthistle": 1, "vial_crystal": 1}),
    ("rep_horn_potion_nightcap", "alchemy", "horn_potion_nightcap", 1, "honored", 315,
     {"herb_nightcap": 2, "herb_bloodthistle": 1, "vial_crystal": 1}),
    ("rep_horn_elixir_bloodthistle", "alchemy", "horn_elixir_bloodthistle", 1, "honored", 318,
     {"herb_bloodthistle": 3, "herb_nightcap": 1, "vial_crystal": 1}),
    ("rep_horn_elixir_voidpetal", "alchemy", "horn_elixir_voidpetal", 1, "revered", 320,
     {"herb_voidpetal": 1, "herb_wraithbloom": 2, "vial_crystal": 1}),
    ("rep_horn_flask_eclipse", "alchemy", "horn_flask_eclipse", 1, "revered", 325,
     {"herb_voidpetal": 1, "herb_bloodthistle": 4, "herb_nightcap": 2, SCRAP: 2, "vial_crystal": 1}),
    ("rep_horn_flask_gloam", "alchemy", "horn_flask_gloam", 1, "revered", 325,
     {"herb_voidpetal": 1, "herb_nightcap": 4, "herb_wraithbloom": 2, SCRAP: 2, "vial_crystal": 1}),
    ("rep_horn_flask_unbroken", "alchemy", "horn_flask_unbroken", 1, "exalted", 325,
     {"herb_voidpetal": 2, "herb_wraithbloom": 4, "herb_bloodthistle": 2, SCRAP: 3, "vial_crystal": 1}),
    ("rep_horn_bomb_umbrite", "engineering", "horn_bomb_umbrite", 2, "honored", 318,
     {"bar_umbrite": 2, "part_unstable_trigger": 1, SCRAP: 1}),
    ("rep_horn_oil_umbral", "enchanting", "horn_oil_umbral", 1, "honored", 318,
     {"umbral_dust": 3, "herb_nightcap": 2, "vial_crystal": 1}),
    ("rep_horn_ribs", "cooking", "horn_meal_bloodthistle_ribs", 2, "honored", 315,
     {"meat_warped_kodo_flank": 2, "herb_bloodthistle": 1, "salt": 1}),
    ("rep_horn_drink_wraithbloom", "cooking", "horn_drink_wraithbloom", 2, "honored", 315,
     {"herb_wraithbloom": 2, "herb_nightcap": 1, "salt": 1}),
    ("rep_horn_kodo_steak", "cooking", "horn_meal_eclipse_kodo_steak", 2, "revered", 320,
     {"meat_warped_kodo_flank": 3, "herb_bloodthistle": 2, "cook_spice": 1}),
    ("rep_horn_kodo_feast", "cooking", "horn_feast_warped_kodo", 5, "exalted", 325,
     {"meat_warped_kodo_flank": 8, "herb_bloodthistle": 3, "herb_wraithbloom": 2, "herb_voidpetal": 1,
      "cook_spice": 2}),
]
#: enchantments: (recipe id, enchantment id, standing, inputs)
ENCHANT_RECIPES = [
    ("rep_horn_ench_weapon_eclipse_might", "enchant_weapon_eclipse_might", "revered",
     {"umbral_dust": 10, "eclipse_essence": 4, "eclipse_shard": 2}),
    ("rep_horn_ench_weapon_gloam_sorcery", "enchant_weapon_gloam_sorcery", "revered",
     {"umbral_dust": 10, "eclipse_essence": 4, "eclipse_shard": 2}),
    ("rep_horn_ench_2h_eclipse", "enchant_2h_eclipse", "exalted",
     {"umbral_dust": 16, "eclipse_essence": 6, "eclipse_shard": 3, "eclipse_crystal": 1}),
    ("rep_horn_ench_chest_unbroken", "enchant_chest_unbroken", "exalted",
     {"umbral_dust": 14, "eclipse_essence": 5, "eclipse_crystal": 1}),
]
#: the upgrade-kit metal each trade's Horn gear takes (world/upgrade_manager.MATERIAL_KITS; Umbrite has no kit yet, so
#: the heroic second rung it's worked alongside)
KIT_TIER = {"blacksmithing": "sylvanite", "engineering": "sylvanite", "jewelcrafting": "sylvanite",
            "leatherworking": "chimera", "tailoring": "chronoweave", "woodworking": "dreamwillow"}
TRADE_FILE = {**BFR.TRADE_FILE, "alchemy": "crafting", "cooking": "crafting", "enchanting": "enchanting"}


def _book(docs, trade):
    path = ROOT / "data" / TRADE_FILE[trade] / "recipes.json"
    d = docs.setdefault(path, json.loads(path.read_text(encoding="utf-8")))
    return d["professions"][trade]["recipes"] if "professions" in d else d["recipes"]


def build(bad):
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    from curve_pass import fix_armour
    C.PICKER = Picker()
    fr = load("data/items/faction_rewards.json")
    items = fr["items"]
    for rows, ilvl, rarity in ((HONORED, BLUE, "rare"), (REVERED, REV, "epic"), (EXALTED, EXA, "epic")):
        for (iid, name, slot, kind, typ, ident, price, flav) in rows:
            items[iid], b = BFR.author_unique(iid, name, slot, kind, typ, ident, ilvl, rarity, flav, price)
            items[iid]["faction"] = FID
            unclash(items[iid])
            fit_to_curve(items[iid])           # the authored mix kept, the size on the item curve
            fix_armour(items[iid])
            bad += b
    # consumables, enchantments and their scrolls
    cd = load("data/consumables/consumable_types.json")
    from world.consumable_prices import floor_for
    for cat, rec in CONSUMABLES:
        rec = dict(rec)
        # nobody sells them, but a vendor price is what the auction house and the floor read
        rec["vendor_price"] = max(rec.get("vendor_price") or 0, int(floor_for(cat, rec) or 0) * 5 // 4)
        cd[cat][:] = [x for x in cd[cat] if x.get("consumable_id") != rec["consumable_id"]] + [rec]
    en = load("data/enchanting/enchants.json")
    mats = load("data/gathering/materials.json")
    for eid, (rec, icon) in ENCHANTS.items():
        en["enchants"][eid] = dict(rec)
        what = en["groups"][rec["group"]]["label"].lower()
        mats["materials"][eid] = {"name": rec["name"], "material_type": "enchant_scroll", "profession": "enchanting",
                                  "tier": "endgame", "stack_limit": 20, "sell_price": 3200, "icon_id": icon,
                                  "description": f"A scroll holding an enchantment for {what if what.endswith('s') else what + 's'}. Read it onto gear "
                                                 f"with the Enchant button in your bags."}
    # recipes
    docs = {}
    picks = load("data/items/crafted_icons.json")
    stock = {"friendly": list(FRIENDLY), "honored": [f"unique:{r[0]}" for r in HONORED],
             "revered": [f"unique:{r[0]}" for r in REVERED], "exalted": [f"unique:{r[0]}" for r in EXALTED]}
    for (rid, trade, name, slot, kind, typ, ident, ilvl, standing, flav) in GEAR:
        book = _book(docs, trade)
        inputs = GEAR_INPUTS[trade][0 if ilvl == REV else 1]
        mtier = KIT_TIER[trade]
        out = {"kind": kind, "slot": slot, "stat_template": C.IDENTITIES[ident][1], "item_level": ilvl,
               "rarity": "epic", "material_tier": mtier, "identity": ident, "flavor": flav,
               "fixed_item_level": True, "required_level": BFR.WORN_AT}
        gid = ident
        if kind == "weapon":
            out["weapon_type"] = typ
            gid = C.weapon_identity(typ, ident)
        else:
            out["armor_type"] = typ
        item = C.author(rid, {"name": name, "output": dict(out)}, gid, flav)
        bad += C.audit_item("reputation recipe", rid, item)
        item["required_level"] = BFR.WORN_AT
        unclash(item)
        fit_to_curve(item)
        fix_armour(item)
        out["item"] = item
        skill = 320 if ilvl == REV else 325
        book[rid] = {"name": name, "inputs": dict(inputs), "skill_required": skill, "output": out,
                     "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "vendor", "faction": FID}
        picks["icons"][name] = item.get("icon_id")
        stock[standing].append(rid)
    for (rid, trade, cid, n, standing, skill, inputs) in CONSUMABLE_RECIPES:
        rec = next(r for _c, r in CONSUMABLES if r["consumable_id"] == cid)
        _book(docs, trade)[rid] = {"name": rec["name"], "inputs": dict(inputs), "skill_required": skill,
                                   "output": {"kind": "consumable", "consumable_id": cid, "count": n},
                                   "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "vendor",
                                   "faction": FID}
        stock[standing].append(rid)
    for (rid, eid, standing, inputs) in ENCHANT_RECIPES:
        rec = ENCHANTS[eid][0]
        _book(docs, "enchanting")[rid] = {"name": rec["name"], "inputs": dict(inputs),
                                          "skill_required": rec["skill"],
                                          "output": {"kind": "material", "material_id": eid},
                                          "tool": ["runed_arcanite_rod"],
                                          "skill_range": [rec["skill"], rec["skill"] + 5, rec["skill"] + 10,
                                                          rec["skill"] + 15],
                                          "source": "vendor", "faction": FID}
        stock[standing].append(rid)
    fd = load("data/factions/factions.json")
    rw = fd["factions"][FID].setdefault("rewards", {})
    rw["vendor_stock"] = {QM: stock}
    rw["_comment"] = ["Gates, not a displayed ladder (the faction panel stays information only).",
                      "The Horn's shelf (tools/build_unbroken_horn.py, 7 Dec 2026): friendly the army's stores, "
                      "honored item level 70 blues and the Horn's everyday recipes, revered 72 epics and recipes, "
                      "exalted 75 epics and recipes. Quest rep stops a quarter into Honored; the rest waits on the "
                      "raid, and shows locked."]
    rw.setdefault("quests", {})
    return fr, cd, en, mats, docs, picks, fd, stock


def write_tabard():
    tb = load("data/items/tabards.json")
    tb["items"]["tabard_unbroken_horn"] = dict(TABARD)
    save("data/items/tabards.json", tb)
    icon = ROOT / "assets/icons/gear/tabard_unbroken_horn.png"
    if icon.exists():
        return
    # a stand-in until Kyle's own: Thunder Bluff's tabard with its cloth dyed eclipse violet, the totem left gold
    import colorsys
    from PIL import Image
    im = Image.open(ROOT / "assets/icons/gear/tabard_thunder_bluff.png").convert("RGBA")
    px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if not a:
                continue
            h, s_, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if v < 0.62:
                h, s_, v = (0.80 + (h - 0.07) * 0.5) % 1.0, min(1.0, s_ * 1.1), v * 0.85
            r2, g2, b2 = colorsys.hsv_to_rgb(h, s_, v)
            px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)
    im.save(icon)


def write_icon_alias():
    p = ROOT / "entities/consumable_icons.py"
    s = p.read_text(encoding="utf-8")
    anchor = "CONSUMABLE_ICONS = {\n"
    for cid, icon in ICON_ALIAS.items():
        line = f'    "{cid}": "{icon}",     # tools/build_unbroken_horn.ICON_ALIAS\n'
        if f'"{cid}"' not in s:
            assert anchor in s
            s = s.replace(anchor, anchor + line, 1)
    p.write_text(s, encoding="utf-8")


def main():
    bad = []
    fr, cd, en, mats, docs, picks, fd, stock = build(bad)
    known = set(mats["materials"]) | {r.get("consumable_id") for c in cd.values() if isinstance(c, list) for r in c}
    for trade, (a, b) in GEAR_INPUTS.items():
        for i in list(a) + list(b):
            if i not in known:
                bad.append(f"{trade}: {i} isn't a material")
    for row in CONSUMABLE_RECIPES:
        for i in row[-1]:
            if i not in known:
                bad.append(f"{row[0]}: {i} isn't a material")
    for row in ENCHANT_RECIPES:
        for i in row[-1]:
            if i not in known:
                bad.append(f"{row[0]}: {i} isn't a material")
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    n = {k: len(v) for k, v in stock.items()}
    print(f"Unbroken Horn: shelf {n}, {len(GEAR)} gear recipes, {len(CONSUMABLE_RECIPES)} consumables, "
          f"{len(ENCHANT_RECIPES)} enchantments")
    if "--check" in sys.argv:
        return 0
    save("data/items/faction_rewards.json", fr)
    save("data/consumables/consumable_types.json", cd)
    save("data/enchanting/enchants.json", en)
    save("data/gathering/materials.json", mats)
    save("data/items/crafted_icons.json", picks)
    save("data/factions/factions.json", fd)
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_icon_alias()
    write_tabard()
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
