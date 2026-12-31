#!/usr/bin/env python3
"""What only they can make: eight things for each recruit, two to a tier, at 50, 75, 125, 150, 200, 225, 275 and 300. Safe to run again.

    PYTHONPATH=.:tools python3 tools/build_signatures.py

Kyle, 31 Dec 2026: "I'd be fine with signature recipes but maybe around 75, 150, 225, and 300. Nothing for raid level". The things are written by hand in tools/signature_list.py, and this gives each one its numbers, what it
takes and a picture. They're in data/crafting/signatures.json on their own and in no other list, so no shop, chest, letter or auction can turn one up: the only way to get one is to know the person (world/signatures.py).
NOTHING HERE IS BETTER THAN WHAT ANYBODY CAN MAKE. Gear is tools/build_crafted_gear.py's own maths at item level 17, 32, 47 and 60, never over a rare. The one at 300 has a small proc and pays for it with 15% of its stats. An enchantment, gem,
kit or leg lining spends the ordinary budget for its level on a mix nobody else sells. A rune is a bit over half of each of two ordinary runes, the good and the bad, and a soul takes only one from each person.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from signature_list import LIST  # noqa: E402
from signature_list_two import LIST as MORE  # noqa: E402

OUT = ROOT / "data/crafting/signatures.json"
SKILL, LEVEL, ILVL = (50, 75, 125, 150, 200, 225, 275, 300), (10, 15, 25, 30, 40, 45, 54, 58), (12, 17, 27, 32, 42, 47, 56, 60)
#: the tables below are written for 75, 150, 225 and 300. eight() fills in the four between.


def eight(t):
    """(a, b, c, d) -> the eight: a step before each, a third of the way back to the last one"""
    whole = all(isinstance(v, int) for v in t)
    out = []
    for i, v in enumerate(t):
        before = t[i - 1] if i else v * .4
        x = v - (v - before) / 3
        out += [round(x) if whole else round(x, 2), v]
    return tuple(out)



STAT = {"str": ("strength", 7, 12, 17, 22), "agi": ("agility", 7, 12, 17, 22), "int": ("intellect", 8, 12, 17, 22), "sta": ("stamina", 9, 14, 20, 28), "spi": ("spirit", 8, 12, 18, 24), "ap": ("attack_power", 15, 27, 40, 52),
        "sp": ("spell_power", 11, 22, 33, 42), "heal": ("healing_power", 22, 42, 62, 84), "mp5": ("mp5", 3, 5, 7, 10), "hp5": ("hp5", 4, 7, 11, 14), "arm": ("armor", 50, 95, 150, 220), "def": ("defense_rating", 4, 7, 11, 15),
        "crit": ("crit_rating", 5, 9, 14, 18), "haste": ("haste_rating", 12, 22, 34, 46), "dodge": ("dodge_rating", 8, 14, 22, 30), "hit": ("hit_rating", 4, 7, 10, 12)}
#: in a fight, for a few turns: (effect, turns, the four sizes, words)
TURNS = {"haste": ("haste_rating", 5, (40, 80, 130, 180), "{n} Haste Rating for 5 turns"), "crit": ("crit_rating", 5, (20, 38, 60, 85), "{n} Crit Rating for 5 turns"), "dodge": ("dodge_rating", 4, (20, 38, 60, 80), "{n} Dodge Rating for 4 turns"),
         "guard": ("damage_taken_pct", 4, (.07, .1, .13, .16), "{n}% less damage taken for 4 turns"), "arm": ("armor_pct", 6, (7, 10, 13, 16), "{n}% more armor for 6 turns"), "free": ("cc_immune", None, (2, 3, 3, 4), "nothing can stun you or hold you for {n} turns"),
         "shield": ("absorb", 4, (150, 480, 1000, 1550), "a shield that soaks {n} damage for 4 turns")}
BOMB = (130, 290, 450, 650)
ROLE = {"str": ({"strength": (3, 6, 9, 13), "stamina": (1, 3, 5, 8)}, {"attack_power": (8, 15, 26, 40)}, "str_physical", "strength"), "agi": ({"agility": (3, 6, 9, 13), "stamina": (1, 3, 5, 8)}, {"attack_power": (8, 15, 26, 40)}, "agi_physical", "agility"),
        "int": ({"intellect": (3, 6, 9, 13), "stamina": (1, 3, 5, 8)}, {"spell_power": (6, 11, 18, 28)}, "int_caster", "caster"), "heal": ({"intellect": (2, 4, 7, 10), "spirit": (2, 4, 6, 9)}, {"healing_power": (10, 20, 34, 52)}, "spi_healer", "healer"),
        "tank": ({"stamina": (5, 11, 16, 24)}, {"defense_rating": (3, 7, 10, 15), "dodge_rating": (2, 5, 7, 10)}, "str_physical", "tank_any")}
SCHOOL = {"strike": "physical", "spark": "nature", "burn": "fire", "frost": "frost", "shadow": "shadow", "holy": "holy", "arcane": "arcane"}
HIT, WARD, MANA, HEAL = (30, 60, 100, 140), (.05, .05, .06, .06), (28, 50, 90, 140), (14, 34, 62, 95)
#: what each trade makes its own out of, at each step
OF = {"tailoring": ({"cloth_wool": 4, "thread_coarse": 1}, {"cloth_silk": 5, "thread_fine": 1}, {"cloth_mageweave": 6, "thread_silken": 1}, {"cloth_runecloth": 8, "thread_silken": 2}),
      "leatherworking": ({"leather_light": 6, "thread_coarse": 1}, {"leather_heavy": 4, "thread_fine": 1}, {"leather_thick": 6, "thread_silken": 1}, {"leather_rugged": 8, "thread_silken": 2}),
      "skinning": ({"leather_light": 7, "sinew": 1}, {"leather_heavy": 5, "sinew": 1}, {"leather_thick": 7, "sinew": 2}, {"leather_rugged": 9, "sinew": 2}),
      "blacksmithing": ({"bar_bronze": 4, "coal": 1}, {"bar_iron": 5, "coal": 2}, {"bar_mithril": 5, "coal": 2}, {"bar_thorium": 6, "coal": 3}), "engineering": ({"bar_bronze": 3, "part_copper_bolts": 2}, {"bar_iron": 3, "part_copper_bolts": 3},
      {"bar_mithril": 3, "part_coiled_spring": 2}, {"bar_thorium": 4, "part_gear_assembly": 2}), "mining": ({"ore_tin": 5, "coal": 1}, {"ore_iron": 6, "coal": 2}, {"ore_mithril": 6, "coal": 2}, {"ore_thorium": 8, "coal": 3}),
      "woodworking": ({"plank_bramblewood": 4, "glue": 1}, {"plank_duskwood": 4, "glue": 1}, {"plank_felbark": 5, "glue": 2}, {"plank_stormoak": 6, "glue": 2}), "woodcutting": ({"plank_bramblewood": 5, "resin": 1}, {"plank_duskwood": 5, "resin": 1},
      {"plank_felbark": 6, "resin": 1}, {"plank_stormoak": 8, "resin": 2}), "herbalism": ({"herb_briarthorn": 4}, {"herb_liferoot": 5}, {"herb_sungrass": 5}, {"herb_dreamfoil": 6}),
      "alchemy": ({"herb_briarthorn": 3, "vial_empty": 1}, {"herb_liferoot": 3, "vial_leaded": 1}, {"herb_sungrass": 4, "vial_crystal": 1}, {"herb_dreamfoil": 5, "vial_crystal": 1}),
      "jewelcrafting": ({"gem_lesser_moonstone": 1, "bar_bronze": 2}, {"gem_citrine": 1, "bar_silver": 2}, {"gem_aquamarine": 1, "bar_gold": 2}, {"gem_large_opal": 1, "bar_truesilver": 2}),
      "enchanting": ({"strange_dust": 4}, {"soul_dust": 4, "lesser_astral_essence": 1}, {"vision_dust": 5, "lesser_mystic_essence": 1}, {"dream_dust": 5, "greater_nether_essence": 1}),
      "runecrafting": ({"strange_dust": 3, "parchment": 1}, {"soul_dust": 3, "parchment": 2}, {"vision_dust": 4, "parchment": 2}, {"dream_dust": 5, "parchment": 3})}
MEAL = ({"meat_thick": 3, "cook_spice": 1}, {"meat_prime": 3, "cook_spice": 1}, {"meat_marbled": 4, "cook_spice": 2}, {"meat_select": 4, "cook_spice": 2})
DRINK = ({"herb_mageroyal": 2, "cook_water": 1}, {"herb_kingsblood": 2, "cook_water": 1}, {"herb_khadgar": 3, "cook_honey": 1}, {"herb_golden_sansam": 3, "cook_honey": 1})

STAT = {k: (v[0], *eight(v[1:])) for k, v in STAT.items()}
TURNS = {k: (v[0], v[1], eight(v[2]), v[3]) for k, v in TURNS.items()}
ROLE = {k: ({a: eight(b) for a, b in v[0].items()}, {a: eight(b) for a, b in v[1].items()}, v[2], v[3]) for k, v in ROLE.items()}
BOMB, HIT, WARD, MANA, HEAL = map(eight, (BOMB, HIT, WARD, MANA, HEAL))
BUFFS = {"bloom": ("healing_power", eight((16, 28, 44, 64)), "Healing Power"), "holy": ("crit_rating", eight((14, 26, 40, 56)), "Crit Rating"), "fury": ("haste_rating", eight((18, 34, 54, 76)), "Haste Rating")}
OWN = {"int": ("spell_power", eight((16, 30, 48, 70)), "Spell Power"), "tank": ("armor_pct", eight((5, 7, 9, 11)), "% more armor"), "str": ("attack_power", eight((24, 44, 72, 105)), "Attack Power")}


def number(n):
    return f"{n:,}"


def proc(role, what, i, name, pid):
    """(the proc, its words)"""
    swing = role in ("str", "agi")
    when, words = ("on_weapon_swing", "Your attacks have a {c}% chance to ") if swing else ("on_heal_cast", "Your healing spells have a {c}% chance to ") if role == "heal" else ("on_damage_taken", "When you're struck you have a {c}% chance to ") if role == "tank" \
        else ("on_damage_cast", "Your damaging spells have a {c}% chance to ")
    c, icd = (12, 3) if swing else (10, 4)

    def buff(stats, turns=3, **more):
        return {"effect_id": pid, "name": name, "effect_type": "buff", "duration": turns, "stat_mods": stats, "on_target": False, **more}
    p = {"trigger": when, "chance": c, "icd": icd}
    if what in SCHOOL and not (role == "heal"):
        p.update(damage_flat=HIT[i], school=SCHOOL[what], **({"power": "attack"} if swing else {}))
        tail = f"{'hit whoever did it' if role == 'tank' else 'strike'} for {HIT[i]} {SCHOOL[what].title()} damage."
    elif what == "ward":
        if role != "tank":
            p.update(trigger="on_damage_taken")
            words = "When you're struck you have a {c}% chance to "
        p.update(chance=10, icd=5, apply_effect=buff({}, absorb_pct_max_health=WARD[i]))
        c, icd, tail = 10, 5, f"absorb {WARD[i] * 100:.0f}% of your maximum health for 3 turns."
    elif what == "calm" and role in ("int", "heal"):
        p.update(grant_resource={"resource": "mana", "amount": MANA[i]})
        tail = f"restore {MANA[i]} Mana."
    elif what in ("bloom", "calm") and role != "heal":
        p.update(apply_effect={"effect_id": pid, "name": name, "effect_type": "hot", "duration": 3, "potency": HEAL[i], "stat_mods": {}, "on_target": False})
        tail = f"heal you for {HEAL[i]} a turn for 3 turns."
    else:
        stat, sizes, label = BUFFS[what] if role == "heal" else OWN.get(role, OWN["str"])
        p.update(apply_effect=buff({stat: sizes[i]}))
        tail = f"give you {sizes[i]}{label if label[0] == '%' else ' ' + label} for 3 turns."
    p["describe"] = words.format(c=c) + tail + f" Can't happen again for {icd} turns."
    return p


#: what a bandage heals, and what comes with it
BANDAGE, PARTY = eight((216, 350, 600, 880)), eight((140, 250, 380, 520))
FOOD, MANA_POTION, QUICK, SLOW = eight((520, 880, 1400, 2200)), eight((380, 660, 960, 1200)), eight((125, 220, 320, 400)), eight((80, 140, 205, 255))
CLEARS = {"bleed": "It stops any bleeding.", "poison": "It draws out any poison.", "burn": "It puts out any burning.", "disease": "It clears any disease."}
CLOTH = ({"cloth_wool": 2}, {"cloth_silk": 2}, {"cloth_mageweave": 2}, {"cloth_runecloth": 2})
TENT = ((None,), ({"cloth_wool": 14, "plank_oakheart": 5, "leather_medium": 4}, 45, "assets/buildings/dw_canvas_tent.png", "fa_wool_tent"), ({"cloth_mageweave": 16, "plank_duskwood": 5, "leather_thick": 5}, 65, "assets/buildings/fm_field_tent.png", "fa_silk_pavilion"),
        ({"cloth_runecloth": 20, "plank_duskwood": 6, "leather_rugged": 6}, 85, "assets/buildings/mg_tauren_tent.png", "fa_runecloth_tent"))
#: how much of a slot's stuff a piece takes
BIG = {"chest": 1.6, "legs": 1.4, "head": 1.2, "shoulder": 1.1, "back": 1.0, "mace_2h": 1.7, "sword_2h": 1.7, "axe_2h": 1.7, "polearm": 1.6, "staff": 1.6}
SLOTS = ("head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet", "back", "ring", "neck")
#: stats by spec, one for each step, so nobody's four are alike
MIX = {"str": ("vanguard", "strength_hit", "strength_crit", "strength_haste"), "tank": ("melee_starter", "tank", "warden", "tank"), "tank_shield": ("shield_tank", "bulwark", "shield_tank", "bulwark"), "agi": ("agility", "skirmisher", "rogue_crit", "marksman"), "agi_tank": ("agility", "bear", "bear", "bear"),
       "hunt": ("agility", "trailblazer", "hunter_crit", "sharpshooter"), "int": ("sturdy_caster", "caster", "haste_caster", "caster_crit"), "heal": ("spirit_healer", "tide_healer", "healer", "high_healer"), "mixed": ("agility", "wildheart", "hunter", "wildheart"), "crus": ("crusader", "crusader_crit", "earthen", "crusader")}
#: a rune's words: (key, what a good one says, what a bad one says)
SAYS = {"all_damage": ("you deal {n}% more damage", "you deal {n}% less damage"), "aoe_damage": ("your area attacks do {n}% more", "your area attacks do {n}% less"), "low_health_damage_pct": ("you do {n}% more damage to targets under 35% health", None), "crit_chance": ("+{r}% critical strike chance", "you crit {r}% less often"),
        "crit_damage_pct": ("your crits do {n}% more", "your crits do {n}% less"), "all_ability_cost_pct": ("abilities cost {n}% less", "abilities cost {n}% more"), "max_health_pct": ("your health is {n}% higher", "your health is {n}% lower"), "gold_find_pct": ("you find {n}% more gold", None),
        "spell_penetration": ("+{r} spell penetration", None), "low_health_healing_pct": ("your heals are {n}% stronger on allies under 35% health", None), "dot_damage": ("your damage over time does {n}% more", None), "physical_damage_taken_pct": ("you take {n}% less physical damage", "you take {n}% more physical damage"), "magic_damage_taken_pct": ("you take {n}% less magic damage", "you take {n}% more magic damage"),
        "armor": ("+{r} armor", None), "dodge_rating": (None, "you dodge {r}% less often"), "low_health_damage_reduction_pct": ("you take {n}% less damage while you're under 35% health", None), "threat_generation_pct": ("you make {n}% more threat", None), "stun_duration_reduction_pct": ("stuns on you last {n}% shorter", None)}
LESS_IS_GOOD = {"physical_damage_taken_pct", "magic_damage_taken_pct"}


#: what a trinket looks like: a word in its name, and a picture we've already got. The rest are wooden carvings.
PICTURES = {"master locksmith": "qi_key_brass", "barometer": "fq_inv_misc_pocketwatch_02", "eyepiece": "goggle_lens_spare", "lockpick": "qi_key_iron", "pressure gauge": "device_compass", "bicycle bell": "fq_inv_misc_bell_01", "espresso machine": "device_x16_rangefinder_18", "torch": "gear_inv_torch_lit", "radiation": "qi_dog_tag",
            "lockbox": "qi_strongbox", "avalanche beacon": "device_lantern", "racing drone": "cb_drone_core", "geothermal gauge": "device_x16_ticker_42", "insulator": "cb_brass_fitting", "detonator": "device_overdrive_ticker", "anglerfish": "fq_inv_misc_lantern_01", "key ring": "ej_car_keys", "weather radio": "device_x16_focuser_18", "star chart": "deepglass_lens",
            "motor": "cb_gear", "spring-loaded": "coiled_spring", "valve": "cb_brass_tube", "battery": "cb_storm_cell", "bicycle gear": "cb_gear", "coffee grinder": "ej_coffee_mug", "traffic light": "qi_lantern", "geiger": "device_x16_focuser_42", "combination lock": "qi_shackle", "patrol radio": "device_recall", "propeller": "device_x16_plating_18",
            "fuse": "inv_misc_ammo_gunpowder_04", "siren": "qi_horn", "dive computer": "ej_wristwatch", "glass fish": "fish", "seahorse": "qi_coral", "pocket watch": "fq_inv_misc_pocketwatch_01", "alarm clock": "fq_inv_misc_pocketwatch_01", "coin": "fq_inv_misc_coin_01", "magnif": "goggle_lens_spare", "dentist's mirror": "deepglass_lens", "globe": "fq_inv_misc_orb_05",
            "skull": "fq_inv_misc_bone_humanskull_01", "marigold": "fq_inv_misc_flower_04", "candle": "qi_lantern", "compass": "col_keepsake_carolina", "seagull": "fq_inv_feather_05", "fish hook": "qi_harpoon", "mate cup": "col_keepsake_joaquin", "whistle": "col_keepsake_luka", "whale": "col_keepsake_sione", "dolphin": "col_keepsake_sione", "boat": "boat", "canoe": "boat", "hurling ball": "col_keepsake_saoirse", "pelota": "col_keepsake_saoirse", "santo": "col_keepsake_gilberto", "lucky block": "col_keepsake_tomas", "javelin": "col_keepsake_vikram"}
CARVED = ("qi_totem", "cb_plank")
#: what a dish or a drink looks like: a word in its name, and what to look for among everybody's
DISHES = {"Coconut Rice": "night_watch_pie", "Curry Leaf Dal": "ironpot_stew", "Kerala Fish Curry": "x29_fire_35", "Student's Lentil Curry": "x29_frost_35", "Suresh's Good Dal": "ironpot_stew", "Coconut Bread": "x16_pie_33", "Night Bakery Rolls": "honey_cakes", "Spanish Town Bun": "cheese_toastie", "Kingston Patties": "x16_stew_26", "Jamaican Breakfast": "cooks_own_table",
          "Shepherd's Flatbread": "x16_skewers_5", "Shepherd's Cheese": "x16_omelette_53", "Mountain Dumplings": "trail_dumplings", "Shepherd's Lamb Stew": "fern_stew", "Caucasus Roast Lamb": "herb_roast", "Georgian Shepherd's Feast": "high_table_feast", "Guesthouse Flatbread": "x16_skewers_5", "Hostel Breakfast": "x16_stew_12", "Guesthouse Lentil Soup": "ladder_stew", "Aqaba Fish Stew": "broth", "Aqaba Breakfast Table": "id_feast_forge_hall",
          "Grilled Provolone": "x16_pie_53", "Argentine Steak": "marbled_steak", "Short Rib Sandwich": "fire_run_ribs", "Grandmother's Chimichurri": "x29_nature_35", "Black Pepper Sausage": "house_jerky", "Grillmaster's Ribs": "ember_glazed_ribs", "Palermo Mixed Grill": "warband_grill", "Sunday Asado": "nters_brace_platter", "Date Bread": "chaplain_s_platter", "Date Syrup Cake": "vigil_pudding", "Grilled River Fish": "trevally_skewers",
          "Friday Lamb and Rice": "shepherd_s_bake", "Al-Tamimi Family Feast": "seafarers_feast", "Honey Cornbread": "marrow_pie", "Truck Stop Honey": "x16_omelette_47", "Honey Grilled Fish": "lanternfish_fillet", "Honey Glazed Ham": "banquet_service", "Beekeeper's Honey Cake": "orchard_tart", "Campfire Beans": "stockade_hotpot", "Stockman's Damper": "x16_chowder_47", "Kimberley Beef Pie": "hunter_s_pie", "Outback Beef Stew": "spiced_stew",
          "Cattle Station Roast": "roast_royale", "Jack's Pub Steak": "bloodspice_steak", "Vine Leaf Rolls": "x16_ribs_40", "Cellar Stew": "x29_frost_35", "Moldovan Corn Porridge": "grandmothers_porridge", "Winemaker's Roast": "black_ale_roast", "Moldovan Sour Soup": "ironpot_stew", "Bunker Toast": "x16_pie_33", "Lake Trout Stew": "coral_trout", "Lakeside Grilled Fish": "salt_crust_viper", "Bunker Cafe Breakfast": "x16_stew_12",
          "Shkoder Baked Lamb": "keg_braised_shank", "Albanian Lake Feast": "chieftains_table",
          "Pune Milk Tea": "drink_cooked_x16_cider_59", "Strong Bush Tea": "drink_cooked_x16_infusion_12", "Sorrel Punch": "drink_cooked_x16_tea_5", "Shepherd's Yogurt Drink": "drink_cooked_x16_infusion_53", "Honey Coffee": "bucket_of_coffee", "Drover's Black Tea": "bucket_of_coffee", "Billy Tea": "consomme", "Desert Well Water": "drink_waterskin", "Vineyard Grape Juice": "drink_starfall_wine", "Winemaker's White Wine": "drink_cooked_x16_cider_5", "Moldovan Red Wine": "drink_cooked_x16_tea_59",
          "Strong Bunker Espresso": "drink_cooked_x16_infusion_19", "Bunker Iced Coffee": "bucket_of_coffee", "Fever Tea": "thc_drink_cloud_tea"}
TEAS = ("drink_cooked_x16_tea_40", "sunweed_tea", "drink_cooked_x16_infusion_19", "darklight_lily_tea", "northlight_cordial", "thc_drink_cloud_tea")


def cap(t):
    return t[0].upper() + t[1:]


def stat_keys(what, healer_or_caster):
    """'sta+crit' -> the stats' real names, for an enchantment or a gem"""
    crit = "crit_chance_spell" if healer_or_caster else "crit_chance_physical"
    names = {"str": "strength", "agi": "agility", "int": "intellect", "sta": "stamina", "spi": "spirit", "sp": "spell_power", "heal": "healing_power", "mp5": "mp5", "arm": "armor", "def": "defense_rating", "crit": crit, "ap": "attack_power", "hit": "hit_rating"}
    return [names[k] for k in what.split("+")]


def main():
    import build_crafted_gear as G
    from build_enchanting import budget as enchant_budget
    from build_retaliation import _hue
    from entities.consumable import bonus_text
    from entities.item_budget import fit_to_curve
    from entities.loot_generator import LootGenerator
    from world import enchanting as E
    from world import jewelcrafting as J
    from world.recruit_manager import get_recruit_manager
    G._GEN = getattr(G, "_GEN", None) or LootGenerator()
    trades = json.loads((ROOT / "data/npcs/recruit_trades.json").read_text(encoding="utf-8"))["trades"]
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    gear = json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8"))
    runes = json.loads((ROOT / "data/runecrafting/runes.json").read_text(encoding="utf-8"))["runes"]
    share = E.data()["groups"]
    people = get_recruit_manager().recruits
    from entities.consumable_icons import icon_for
    from entities.consumable_manager import get_consumable_manager
    icons = ROOT / "assets/icons/consumables"
    for old in icons.glob("sig_*.png"):
        old.unlink()
    for old in (ROOT / "assets/icons/gear").glob("gear_sig_*.png"):
        old.unlink()
    costs = J.stat_costs()
    out = {"recipes": {}, "consumables": {}, "materials": {}, "enchants": {}, "runes": {}, "gems": {}}
    bad = []

    pictures = {}
    for f in ("crafting", "blacksmithing", "leatherworking", "jewelcrafting"):
        d = json.loads((ROOT / f"data/{f}/recipes.json").read_text(encoding="utf-8"))
        for made, x in [(f, d)] if "recipes" in d else d["professions"].items():
            for o in x["recipes"].values():
                it = o["output"].get("item") or {}
                if it.get("icon_id") and it.get("rarity") in ("uncommon", "rare"):
                    pictures.setdefault((made, it["slot"]) if it["slot"] in ("trinket", "head") and made in ("engineering", "woodworking", "jewelcrafting") else (it["slot"], it.get("weapon_type") or it.get("armor_type") or "accessory"), set()).add((it["item_level"], it["icon_id"]))

    def spend(keys, points, low=1):
        """an even split of the points over the stats: whole numbers, and armor at an enchantment's price"""
        got = {}
        for k in keys:
            got[k] = max(low, int(points / len(keys) / (costs.get(k, 0.2) / (E.ENCHANT_ARMOR_SCALE if k == "armor" else 1)) + .5))
        return got

    def by_family(fam, rank):
        return next(r["effects"] for r in runes.values() if r["family"] == fam and r["rank"] == rank and not r["capstone"])

    for n, (row, more) in enumerate(zip(LIST.strip().split("\n"), MORE.strip().split("\n"))):
        rid, *late, line = row.split("|")
        other, *early = more.split("|")
        assert rid == other and len(late) == len(early) == 4, rid
        things = [t for pair in zip(early, late) for t in pair]
        main_trade, second = (list(trades[rid]) + [None])[:2]
        trade = main_trade if main_trade not in ("mining", "herbalism", "skinning", "woodcutting") else second
        assert trade in ("cooking", "first_aid") or trade == main_trade, (rid, trade)
        me = gear[people[rid].spec]
        template, tank, worn = me["stat_template"], me["role"] == "tank", me["armor_type"]
        magic = template in ("int_caster", "spi_healer")
        kind_of = "int" if template == "int_caster" else "heal" if template == "spi_healer" else ("agi_tank" if template.startswith("agi") else "tank") if tank else "mixed" if template == "agi_int_hybrid" else "crus" if template == "str_int_hybrid" else "hunt" if me["role"] == "ranged_dps" and template.startswith("agi") \
            else "agi" if template.startswith("agi") else "str"
        does_for = "tank" if tank else {"int": "int", "heal": "heal", "agi": "agi", "hunt": "agi", "mixed": "agi", "str": "str", "crus": "str"}[kind_of]
        own = {v: k for k, v in SCHOOL.items()}.get(me.get("school"), "strike")      # what their spec hits with
        for i, t in enumerate(things):
            name, code = t.rsplit("=", 1)
            kind, _, what = code.partition(":")
            sid = f"sig_{rid}_{SKILL[i]}"
            r = {"name": name, "inputs": {}, "skill_required": SKILL[i], "skill_range": [SKILL[i] + 15, SKILL[i] + 30, SKILL[i] + 45, SKILL[i] + 60], "count": 1, "source": "signature", "recruit": rid, "trade": trade}
            r["inputs"] = dict(OF.get(trade, CLOTH)[i // 2])
            said = line if i == 7 else ""
            hue = ((n * 0.618 + i * .13) % 1.0, .8, 1.0)

            def material(mtype, text, icon, stack=20):
                out["materials"][sid] = {"name": r["name"], "material_type": mtype, "profession": trade, "tier": ("early", "early", "mid", "late")[i // 2], "description": text + (" " + said if said else ""), "stack_limit": stack, "sell_price": 0, "icon_id": icon}
                r["output"] = {"kind": "material", "material_id": sid}

            weapon = kind in G._GEN.weapon_types["weapon_types"]
            if kind in SLOTS or weapon:
                r["inputs"] = {k: max(1, round(v * BIG.get(kind, .9))) if j == 0 else v for j, (k, v) in enumerate(r["inputs"].items())}
                o = {"kind": "weapon" if weapon else "armor", "item_level": ILVL[i], "rarity": "uncommon" if i < 2 else "rare", "material_tier": None}
                if weapon:
                    wd = G._GEN.weapon_types["weapon_types"][kind]
                    slot = "off_hand" if kind in ("shield", "tome", "orb") else "ranged" if kind in ("bow", "gun", "crossbow", "wand", "thrown", "totem", "idol", "libram") else "main_hand"
                    ident = what or ("shield_tank" if kind == "shield" and tank and i % 4 < 2 else "bulwark" if kind == "shield" and tank else "tank_weapon" if tank and wd["hand"] != "two_hand" and slot == "main_hand" else "bear_weapon" if kind_of == "agi_tank" and slot == "main_hand"
                                     else "strength" if kind == "shield" and not magic else MIX[kind_of][(i // 2 + i % 2 * 2) % 4 if i > 2 else 0])
                    o.update(slot=slot, weapon_type=kind)
                else:
                    arm = "accessory" if kind in ("ring", "neck") else "cloth" if kind == "back" or trade == "tailoring" else ("mail" if worn != "plate" else "plate") if trade == "blacksmithing" else ("mail" if worn == "mail" else "leather") if trade == "leatherworking" else worn
                    ident = what or ("tank_any" if tank and kind in ("back", "ring", "neck") else MIX[kind_of][(i // 2 + i % 2 * 2) % 4 if i > 2 else 0])
                    if arm != "plate" and ident in ("tank", "warden", "melee_starter"):
                        ident = "bear"
                    if arm == "leather" and ident == "bear" and not tank and not what:
                        ident = "agility"
                    o.update(slot=kind, armor_type=arm)
                o["stat_template"] = G.IDENTITIES[ident][1]
                if ILVL[i] < 17 and kind in ("ring", "neck", "wand"):      # too small for any power yet
                    o["item_level"] = 11
                r["output"] = o
                o["item"] = item = G.author(sid, r, ident, said)
                item["identity"] = ident
                bad += G.audit_item(trade, sid, item)
                item["required_level"], item["sell_price"] = LEVEL[i], (300, 1500, 4000, 8000)[i // 2]
                fit_to_curve(item, .85 if i == 7 or (kind in ("totem", "idol", "libram") and LEVEL[i] >= 40) else 1.0)      # the same budget as anybody's, to the point
                like = (trade == "engineering" and pictures.get((trade, o["slot"]))) or pictures.get((o["slot"], o.get("armor_type") if not weapon else kind)) or pictures.get((o["slot"], None if weapon else "cloth"))
                if like:
                    near = sorted(like, key=lambda x: (abs(x[0] - ILVL[i]), x[1]))[:12]
                    item["icon_id"] = near[(n * 5 + i) % len(near)][1]
                if trade == "engineering" and kind == "head":
                    item["icon_id"] = f"gear_wow_head_goggles_{worn}_{(15, 24, 33, 42, 51, 58)[(n + (i > 2) * 3) % 6]}"
                relic = kind in ("totem", "idol", "libram") and LEVEL[i] >= 40       # a relic does something, like a trinket (qa_quest_overhaul)
                if i == 7 or relic:                             # a little something of its own, and it pays for it
                    fits = "heal" if "heal" in ident or ident == "mender" else "int" if G.IDENTITIES[ident][1] == "int_caster" else does_for if does_for not in ("int", "heal") else "tank" if ident in ("tank_any", "bear") else "agi"
                    item["proc"] = proc(fits, {"tank": ("bloom", "ward", own), "heal": ("calm", "bloom", "holy"), "int": (own, "calm", own, "fury"), "agi": (own, "fury"), "str": (own, "fury")}[fits][n % (4 if fits == "int" else 3 if fits in ("tank", "heal") else 2)], 3 if i == 7 else i // 2, name, sid)
            elif kind == "trinket":
                role, does = what.split("-")
                look = next((v for k, v in PICTURES.items() if k in name.lower()), None) or CARVED[(n * 3 + i) % len(CARVED)]
                src = next((p for d in ("assets/icons", "assets/gathering_nodes") for p in sorted((ROOT / d).rglob(f"{look}.png"))), None)
                assert src, (sid, look)
                _hue(src, *hue).convert("RGBA").resize((64, 64), 1).save(ROOT / f"assets/icons/gear/gear_{sid}.png") if look in CARVED else __import__("shutil").copyfile(src, ROOT / f"assets/icons/gear/gear_{sid}.png")
                prim, sec, tmpl, who = ROLE[role]
                r["output"] = {"kind": "fixed", "item": {"name": name, "slot": "trinket", "item_level": ILVL[i], "rarity": "uncommon" if i < 2 else "rare", "armor_type": "accessory", "weapon_type": None, "stat_template": tmpl, "primary_stats": {k: v[i] for k, v in prim.items()},
                                                         "secondary_stats": {k: v[i] for k, v in sec.items()}, "armor_value": 0, "required_level": LEVEL[i], "sell_price": (400, 2200, 6500, 14000)[i // 2], "identity": who, "icon_id": f"gear_{sid}", "flavor_text": said, "proc": proc(role, does, i, name, sid)}}
            elif kind in ("ench", "kit", "thread"):
                group, _, stats = what.partition(":") if kind == "ench" else ({"kit": "armor_kit", "thread": "legs"}[kind], "", what)
                e = {"title": name, "group": group, "family": f"sig_{rid}_{i}", "tier": i // 2 + 1, "rank": 0, "level": LEVEL[i], "skill": SKILL[i], "stats": {}, "hybrid": True}
                where = {"armor_kit": "a chest, legs, gloves or boots", "legs": "legs", "2h": "a two-handed weapon", "weapon": "a weapon", "bracer": "bracers", "off_hand": "an off-hand that isn't a weapon"}.get(group, group)
                where = "a " + where if group in ("cloak", "chest", "ring", "shield") else where
                if stats.startswith("proc-"):
                    _, role, does = stats.split("-")
                    e["proc"] = proc(role, does, 3, name, sid)
                    text = e["proc"]["describe"]
                else:
                    e["stats"] = spend(stat_keys(stats, magic), enchant_budget(LEVEL[i], share[group]["share"] * (.8 if kind == "kit" else 1)), 2)
                    text = bonus_text(e["stats"]) + "."
                if kind == "ench":
                    e["name"] = r["name"] = f"Enchant {share[group]['label']}: {name}"
                else:
                    e["name"] = name
                out["enchants"][sid] = e
                like = [m["icon_id"] for k, m in mats.items() if (E.data()["enchants"].get(k) or {}).get("group") == group and m.get("icon_id") and not E.data()["enchants"][k].get("faction")] if kind != "thread" else [m["icon_id"] for k, m in mats.items() if k.startswith("thread_")]
                material("enchant_scroll", f"Goes on {where}: {text} Put it on with the Enchant button in your bags. It replaces any enchantment that's already there.", like[(n * 7 + i) % len(like)])
            elif kind == "rune":
                fams = what.split("+")
                eff = {}
                for f in fams:
                    a, b = [(1, 1), (1, 1), (1, 2), (1, 2), (2, 2), (2, 3), (2, 3), (3, 3)][i]
                    lo, hi = by_family(f, a), by_family(f, b)
                    for k in lo:
                        eff[k] = eff.get(k, 0) + (lo[k] + hi[k]) / 2 * .55
                eff = {k: (round(v, 2) if k not in ("crit_chance", "armor", "dodge_rating", "spell_penetration") else int(round(v))) for k, v in eff.items()}
                eff = {k: v for k, v in eff.items() if v}
                good = [k for k, v in eff.items() if (v < 0) == (k in LESS_IS_GOOD)]
                say = {k: SAYS[k][0 if k in good else 1].format(n=round(abs(eff[k]) * 100), r=abs(eff[k])) for k in eff}
                assert good, (sid, eff)
                text = cap(" and ".join(say[k] for k in good)) + "." + (" But " + " and ".join(say[k] for k in eff if k not in good) + "." if len(good) < len(eff) else "")
                role = "tanking" if tank else "healing" if kind_of == "heal" else "damage"
                role = next(x["role"] for x in runes.values() if x["family"] == fams[0])
                out["runes"][sid] = {"name": name, "family": f"sig_{rid}", "rank": i // 2 + 1, "capstone": False, "role": role, "level": max(20, LEVEL[i]), "effects": eff, "procs": [], "text": text, "upside": good}
                r["inputs"] = [{"rune_ink_strange": 1, "lesser_astral_essence": 1}, {"rune_ink_vision": 1, "greater_mystic_essence": 2}, {"rune_ink_vision": 2, "greater_mystic_essence": 3, "small_radiant_shard": 1}, {"rune_ink_illusion": 2, "greater_eternal_essence": 3, "large_brilliant_shard": 1}][i // 2]
                material("rune", f"{text} Imprint it on a soul (level {max(20, LEVEL[i])}) from the Soul screen.", f"rune_{fams[0]}_{i // 2 + 1}", 5)
            elif kind == "gem":
                color, _, stats = what.partition(":")
                g = {"name": name, "color": color, "quality": "uncommon", "level": LEVEL[i], "tier": LEVEL[i], "stats": spend(stat_keys(stats, magic), J.gem_budget(LEVEL[i]), 1), "raw": "gem_citrine", "cut": "Signature"}
                out["gems"][sid] = g
                r["inputs"] = {"gem_citrine" if color == "yellow" else "gem_lesser_moonstone": 1}
                r["tool"] = "jewelers_kit"
                pool = [m["icon_id"] for k, m in mats.items() if (J.data()["cut_gems"].get(k) or {}).get("color") == color and 20 <= J.data()["cut_gems"][k]["level"] <= 45]
                material("cut_gem", f"A cut {color} gem: {J.stat_text(g['stats'])}. Fits a {color} socket.", pool[n % len(pool)])
            else:
                r["count"] = 3
                r["output"] = {"kind": "consumable", "consumable_id": sid}
                c = {"consumable_id": sid, "name": name, "effect_value": 0, "effect_duration": 0, "level_multiplier": 0.0, "required_level": LEVEL[i], "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0, "sell_price": 0, "buff_category": None}
                src = None
                if kind in "bgomd":
                    keys = what.split("+")
                    if keys == ["heal"] and kind == "d" or len(keys) == 1:
                        part = 1
                    else:
                        part = .6
                    stats = {STAT[k][0]: max(1, round(STAT[k][1 + i] * part)) for k in keys}
                    c.update(stat_bonuses=stats, buff_category={"b": "battle", "g": "guardian", "o": "oil", "m": "food", "d": "drink"}[kind])
                    if kind in "md":
                        r["inputs"] = dict((MEAL if kind == "m" else DRINK)[i // 2])
                        c.update(consumable_type="meal" if kind == "m" else "drink", effect_value=FOOD[i], effect_duration=20, description=f"{bonus_text(stats)} for 30 minutes.")
                        if i in (3, 7):                          # his best two are for the whole table (Kyle, 31 Dec 2026: "we need cooking feasts that buff whole party")
                            c["party"], r["count"] = True, 1
                            r["inputs"] = {k: v + 1 for k, v in r["inputs"].items()}
                            c["description"] += " Shared with the whole party."
                        look = DISHES.get(name) or TEAS[(n * 3 + i) % len(TEAS)]
                        src = next((f for f in sorted(icons.glob("*.png")) if f.stem.endswith(look) and not f.stem.startswith("sig_")), None)
                        assert src, (name, look)
                    else:
                        c.update(consumable_type="elixir", effect_duration=3600, description=f"{bonus_text(stats)} for 1 hour." + (" It goes on your weapon." if kind == "o" else ""), verb="Rubbed on" if kind == "o" else "Drank")
                        src = "alch_x29_antivenom_15" if kind == "o" else "guardian_elixir_standard" if kind == "g" else "battle_elixir_standard"
                elif kind == "p" and what in ("heal", "regen", "mana"):
                    if what == "mana":
                        c.update(consumable_type="mana_potion", effect_value=MANA_POTION[i], description=f"Restores {number(MANA_POTION[i])} mana.")
                        src = "mana_potion_greater"
                    else:
                        turns, each = (3, QUICK[i]) if what == "heal" else (5, SLOW[i])
                        c.update(consumable_type="status_potion", apply_effect={"effect_id": sid, "name": name, "effect_type": "hot", "duration": turns, "potency": each}, description=f"Heals {each} a turn for {turns} turns.")
                        src = "healing_potion_greater"
                elif kind == "p":
                    stat, turns, sizes, words = TURNS[what]
                    size = sizes[i]
                    words = words.format(n=round(size * 100) if stat == "damage_taken_pct" else number(size))
                    e = {"effect_id": sid, "name": name, "effect_type": "buff", "duration": turns or size}
                    e.update({"absorb": size} if stat == "absorb" else {"stat_mods": {stat: 1 if stat == "cc_immune" else -size if stat == "damage_taken_pct" else size}})
                    c.update(consumable_type="status_potion", apply_effect=e, description=cap(words) + ".")
                    herb = [{"herb_briarthorn": 2}, {"herb_liferoot": 2}, {"herb_sungrass": 2}, {"herb_dreamfoil": 2}][i // 2]
                    if trade == "first_aid":
                        r["inputs"] = {**herb, "salt" if what == "free" else "vial_empty": 1}
                    src = {"first_aid": "fa_strong_numbing_paste" if what != "free" else "fa_wake_the_dead", "engineering": "device_target_dummy"}.get(trade, "alch_x29_antivenom_15")
                elif kind == "x":
                    c.update(consumable_type="explosive", effect_value=BOMB[i], damage_school=what, cooldown_seconds=30, description=f"Hits every enemy for {BOMB[i]} {what} damage (more as you level). Uses your turn.")
                    src = "bomb_static"
                elif kind == "h":
                    each = PARTY[i] if what == "party" else round(BANDAGE[i] * (.9 if i < 7 else 1))
                    c.update(consumable_type="bandage", effect_value=each)
                    if what == "party":
                        r["inputs"] = {**{k: v * 2 for k, v in r["inputs"].items()}, "leather_rugged": 1}
                        c.update(whole_party=True, description=f"There's enough in it for the whole party: {each} health each over 3 turns, or all at once outside a fight. Nobody who's had some can be bandaged again for 15 turns.")
                    else:
                        r["inputs"].update([{"herb_briarthorn": 1}, {"herb_liferoot": 1}, {"herb_goldthorn": 1}, {"herb_dreamfoil": 1}][i // 2])
                        if what in CLEARS:
                            c["cleanse"] = [what]
                            more = CLEARS[what]
                        elif what == "mana":
                            c["mana_pct"], more = 6, "It gives back 6% of their mana too."
                        else:
                            c["grants"], more = {"armor": ({"armor_pct": 8}, "It gives 8% more armor while it's working."), "dodge": ({"dodge_rating": 40}, "It gives 40 Dodge Rating while it's working.")}[what]
                        c["description"] = f"Heals {each} over 3 turns, or all at once outside a fight. {more} Whoever you put it on can't be bandaged again for 15 turns."
                    src = ["fa_wool_bandage", "fa_silk_bandage", "fa_heavy_silk_bandage", "fa_runecloth_bandage"][i // 2] if what != "party" else "fa_runecloth_kit"
                elif kind == "n":
                    r["inputs"], good, picture, src = dict(TENT[i // 2][0]), *TENT[i // 2][1:]
                    r["count"] = 1
                    like = next(x for x in get_consumable_manager().consumables_db.values() if x.get("consumable_type") == "tent" and x["effect_value"] == {45: 40, 65: 70, 85: 85}[good])
                    c.update(consumable_type="tent", effect_value=good, stack_limit=1, picture=picture, description=like["description"].replace(f"{like['effect_value']}%", f"{good}%"))
                    src = like["consumable_id"]
                if said:
                    c["description"] += " " + said
                out["consumables"][sid] = c
                f = src if isinstance(src, Path) else icons / f"{src}.png"
                if not f.is_file():
                    f = icons / f"{icon_for(src)}.png"
                if not f.is_file():
                    bad.append(f"{sid}: no picture {src}")
                    continue
                _hue(f, *hue).convert("RGBA").resize((64, 64), 1).save(icons / f"{sid}.png") if kind not in "nmd" else __import__("shutil").copyfile(f, icons / f"{sid}.png")
            for m in r["inputs"]:
                if m not in mats:
                    bad.append(f"{sid}: no such thing as {m}")
            out["recipes"][sid] = r
    OUT.write_text(json.dumps({"_comment": "Written by tools/build_signatures.py out of tools/signature_list.py", **out}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    import collections
    print(collections.Counter(r["output"]["kind"] for r in out["recipes"].values()))
    print(f"{len(out['recipes'])} signature recipes; {len(bad)} to look at")
    for b in bad:
        print("  -", b)


if __name__ == "__main__":
    main()
