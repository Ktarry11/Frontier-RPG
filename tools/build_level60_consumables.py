#!/usr/bin/env python3
"""Level-60 drinks, meals and engineering (icon sheet CE1, claude/level60_cooking_engineering_prompts.md).

    PYTHONPATH=. python3 tools/build_level60_consumables.py

Kyle, 11 Dec 2026: "fill in weak areas... Add more engineering", then "first aid we can leave out". At 55+ there were
7 drinks and 2 gadgets, and the sea's fish fed almost nothing. These 24 are made from materials that already exist.
Shapes are the ones the game runs (entities/consumable.py): a drink restores mana and buffs, a meal restores health
and buffs (a drink's and a meal's stack), a gadget is a 30-minute buff in its own slot, a bomb hits every enemy and can
leave an effect on each, ammo is a buff in its pouch, a revive raises a fallen ally.

ADDITIVE: merges by id into data/consumables/consumable_types.json and the cooking and engineering books of
data/crafting/recipes.json. Icons are assets/icons/consumables/<id>.png (tools/asset_pipeline/slice_collection_icons.py).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CON = ROOT / "data/consumables/consumable_types.json"
REC = ROOT / "data/crafting/recipes.json"


def _rec(cid, name, ctype, desc, **kw):
    r = {"consumable_id": cid, "name": name, "consumable_type": ctype, "description": desc, "effect_value": 0,
         "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60, "cooldown_seconds": 2,
         "stack_limit": 20, "vendor_price": 0, "sell_price": 130, "_source": "11 Dec 2026, tools/build_level60_consumables.py"}
    r.update(kw)
    return r


def _bonus(stats):
    lab = {"mp5": "Mana per turn", "spell_power": "Spell Power", "healing_power": "Healing Power", "attack_power":
           "Attack Power", "crit_chance_spell": "Spell Crit Rating", "crit_chance_physical": "Crit Rating",
           "hit_rating": "Hit Rating", "haste": "Haste Rating", "dodge_rating": "Dodge Rating", "armor": "Armor"}
    return ", ".join(f"+{v} {lab.get(k, k.title())}" for k, v in stats.items())


def drink(cid, name, flav, stats):
    return ("cooked_drinks", _rec(cid, name, "drink", f"{flav} Restores mana over 36 seconds while you rest, and leaves "
                                  f"you refreshed ({_bonus(stats)}) for 30 minutes. A drink's buff stacks with a meal's.",
                                  effect_value=2400, effect_duration=36, buff_category="drink", stat_bonuses=stats))


def meal(cid, name, flav, stats):
    return ("cooked_meals", _rec(cid, name, "meal", f"{flav} Restores health over 30 seconds while you rest, and leaves "
                                 f"you well fed ({_bonus(stats)}) for 30 minutes.",
                                 effect_value=2600, effect_duration=30, buff_category="food", stat_bonuses=stats))


def gadget(cid, name, flav, stats):
    return ("gadgets", _rec(cid, name, "gadget", f"{flav} Strap it on: {_bonus(stats)} for 30 minutes. Gadget (one at a "
                            "time).", cooldown_seconds=0, buff_category="gadget", stat_bonuses=stats, sell_price=300))


def bomb(cid, name, flav, dmg, school, effect=None, what=""):
    r = _rec(cid, name, "explosive", f"{flav} Hits every enemy for {dmg} {school} damage (more as you level){what}. "
             "Uses your turn.", effect_value=dmg, effect_duration=0, cooldown_seconds=30, vendor_price=5200,
             sell_price=1300, damage_school=school)
    if effect:
        r["apply_effect_targets"] = effect
    return ("explosives", r)


def ammo(cid, name, flav, ap):
    return ("ammos", _rec(cid, name, "ammo", f"{flav} Grants +{ap} Attack Power for 30 minutes. Ammo buff (one pouch at "
                          "a time).", cooldown_seconds=0, stack_limit=200, vendor_price=4000, sell_price=1000,
                          buff_category="ammo", stat_bonuses={"attack_power": ap}))


ITEMS = [
    drink("drink_darklight_lily_tea", "Darklight Lily Tea", "Steeped from an Abyss lily. It glows faintly in the cup.",
          {"mp5": 8}),
    drink("drink_kelpheart_tonic", "Kelpheart Tonic", "Bitter, green and good for you, the Oaren swear.",
          {"spirit": 14, "intellect": 14}),
    drink("drink_everlook_frost_ale", "Everlook Frost Ale", "Brewed in Everlook and served colder than it should be.",
          {"stamina": 24}),
    drink("drink_glowwater_cordial", "Glowwater Cordial", "The Oaren's glowwater, sweetened for surface throats.",
          {"spell_power": 30}),
    drink("drink_booty_bay_black_rum", "Booty Bay Black Rum", "Nobody asks where the bottles come from.",
          {"agility": 22}),
    drink("drink_bluff_plains_mead", "Bluff Plains Mead", "Honey from the plains, horn-poured the old way.",
          {"strength": 14, "stamina": 14}),
    meal("meal_lanternfish_fillet", "Lanternfish Fillet", "The lure's still lit when it comes off the grill.",
         {"crit_chance_spell": 14, "intellect": 8}),
    meal("meal_trevally_skewers", "Trevally Skewers", "Charred on a reef-coral fire.", {"hit_rating": 14, "stamina": 8}),
    meal("meal_darkclaw_thermidor", "Darkclaw Thermidor", "Rich enough to make a priest forget their vows.",
         {"healing_power": 40, "mp5": 4}),
    meal("meal_thunder_bluff_roast", "Thunder Bluff Roast", "A tauren cut, roasted slow over an open fire.",
         {"stamina": 22, "spirit": 16}),
    meal("meal_abyssal_lantern_stew", "Abyssal Lantern Stew", "Little lights float in it. Eat them anyway.",
         {"intellect": 20, "spirit": 16}),
    meal("meal_seafarers_feast", "Seafarer's Feast", "Everything the nets brought in, on one platter.",
         {"crit_chance_physical": 12, "crit_chance_spell": 12, "stamina": 10}),
    gadget("device_deepglass_scope_goggles", "Deepglass Scope Goggles", "A deepglass lens that sees through murk.",
           {"crit_chance_physical": 24}),
    gadget("device_brinesilver_plating", "Brinesilver Bolt-On Plating", "Bolted on over whatever you're wearing.",
           {"armor": 320, "stamina": 12}),
    gadget("device_overdrive_ticker", "Gnomish Overdrive Ticker", "The needle's pinned. That's the point.",
           {"haste": 48}),
    gadget("device_rocket_harness", "Goblin Rocket Harness", "Two rockets and a prayer, for getting out of the way.",
           {"dodge_rating": 20}),
    gadget("device_arcanite_focus_lens", "Arcanite Focus Lens", "Hold it up to the target and squint.",
           {"spell_power": 28, "crit_chance_spell": 12}),
    bomb("bomb_thorium_grenade", "Thorium Grenade", "Heavy, cold and very final.", 520, "physical",
         {"effect_id": "bomb_thorium_stagger", "name": "Staggered", "effect_type": "debuff", "duration": 1,
          "is_stun": True}, " and staggers them for 1 turn"),
    bomb("bomb_goblin_sapper", "Goblin Sapper Charge", "The timer's mostly for show.", 820, "fire"),
    bomb("bomb_deepfire_charge", "Deepfire Charge", "Packed with ore that keeps burning.", 420, "fire",
         {"effect_id": "bomb_deepfire_burn", "name": "Deepfire", "effect_type": "dot", "duration": 3, "potency": 90,
          "damage_school": "fire"}, " and leaves them burning for 3 turns"),
    bomb("bomb_pressure_valve", "Pressure-Valve Bomb", "Turn the valve. Throw. Don't wait for the hiss.", 650,
         "physical", {"effect_id": "bomb_pressure_stagger", "name": "Staggered", "effect_type": "debuff",
                      "duration": 2, "is_stun": True}, " and staggers them for 2 turns"),
    ammo("shot_brinesilver", "Brinesilver Shell", "Sea-silver rounds. They don't rust.", 32),
    ammo("arrow_deepfire", "Deepfire Arrow", "The head's still hot from the forge.", 32),
    ("gadgets", _rec("device_jumper_cables_xl", "Goblin Jumper Cables XL", "revive",
                     "Bigger leads, a bigger crank and a bigger bang. Use it on a fallen ally: they get back up with "
                     "50% of their health.", effect_value=50, effect_duration=0, cooldown_seconds=0, vendor_price=6000,
                     sell_price=1500)),
]

#: (recipe id, trade, consumable id, count, skill, source, inputs)
RECIPES = [
    ("cook300_darklight_lily_tea", "cooking", "drink_darklight_lily_tea", 2, 300, "trainer",
     {"herb_darklight_lily": 1, "cook_water": 2}),
    ("cook300_kelpheart_tonic", "cooking", "drink_kelpheart_tonic", 2, 302, "trainer", {"herb_kelpheart": 2, "cook_water": 2}),
    ("cook300_everlook_frost_ale", "cooking", "drink_everlook_frost_ale", 2, 305, "vendor",
     {"herb_icecap": 1, "cook_water": 2, "cook_spice": 1}),
    ("cook300_glowwater_cordial", "cooking", "drink_glowwater_cordial", 2, 310, "vendor",
     {"herb_darklight_lily": 1, "herb_kelpheart": 1, "cook_water": 2}),
    ("cook300_black_rum", "cooking", "drink_booty_bay_black_rum", 2, 306, "drop", {"herb_sunweed": 2, "cook_spice": 2}),
    ("cook300_bluff_plains_mead", "cooking", "drink_bluff_plains_mead", 2, 304, "trainer",
     {"meat_select": 1, "cook_spice": 1, "cook_water": 2}),
    ("cook300_lanternfish_fillet", "cooking", "meal_lanternfish_fillet", 1, 318, "trainer",
     {"fish_abyssal_lanternfish": 1, "salt": 1}),
    ("cook300_trevally_skewers", "cooking", "meal_trevally_skewers", 1, 312, "trainer",
     {"fish_giant_trevally": 1, "cook_spice": 1}),
    ("cook300_darkclaw_thermidor", "cooking", "meal_darkclaw_thermidor", 1, 300, "vendor",
     {"fish_darkclaw_lobster": 2, "cook_spice": 1, "salt": 1}),
    ("cook300_thunder_bluff_roast", "cooking", "meal_thunder_bluff_roast", 1, 300, "trainer",
     {"meat_select": 2, "salt": 1}),
    ("cook300_abyssal_lantern_stew", "cooking", "meal_abyssal_lantern_stew", 1, 320, "drop",
     {"fish_abyssal_lanternfish": 1, "herb_darklight_lily": 1, "cook_water": 1}),
    ("cook300_seafarers_feast", "cooking", "meal_seafarers_feast", 1, 322, "drop",
     {"fish_coral_trout": 1, "fish_giant_trevally": 1, "fish_darkclaw_lobster": 1, "cook_spice": 2}),
    ("eng300_deepglass_scope_goggles", "engineering", "device_deepglass_scope_goggles", 1, 312, "trainer",
     {"bar_brinesilver": 2, "gem_deepglass_lens": 1, "part_gear_assembly": 1}),
    ("eng300_brinesilver_plating", "engineering", "device_brinesilver_plating", 1, 305, "trainer",
     {"bar_brinesilver": 4, "part_coiled_spring": 1}),
    ("eng300_overdrive_ticker", "engineering", "device_overdrive_ticker", 1, 310, "vendor",
     {"bar_arcanite": 1, "part_gear_assembly": 2, "part_coiled_spring": 1}),
    ("eng300_rocket_harness", "engineering", "device_rocket_harness", 1, 308, "drop",
     {"bar_thorium": 4, "part_unstable_trigger": 1, "leather_rugged": 2}),
    ("eng300_arcanite_focus_lens", "engineering", "device_arcanite_focus_lens", 1, 315, "drop",
     {"bar_arcanite": 1, "crystal_arcane": 1, "gem_deepglass_lens": 1}),
    ("eng300_thorium_grenade", "engineering", "bomb_thorium_grenade", 2, 300, "trainer",
     {"bar_thorium": 2, "part_unstable_trigger": 1}),
    ("eng300_goblin_sapper", "engineering", "bomb_goblin_sapper", 1, 310, "vendor",
     {"bar_thorium": 3, "part_unstable_trigger": 2, "crystal_arcane": 1}),
    ("eng300_deepfire_charge", "engineering", "bomb_deepfire_charge", 2, 318, "trainer",
     {"bar_deepfire": 1, "part_unstable_trigger": 1}),
    ("eng300_pressure_valve_bomb", "engineering", "bomb_pressure_valve", 2, 316, "trainer",
     {"part_pressure_valve": 1, "bar_brinesilver": 1, "part_unstable_trigger": 1}),
    ("eng300_brinesilver_shell", "engineering", "shot_brinesilver", 200, 302, "trainer", {"bar_brinesilver": 2}),
    ("eng300_deepfire_arrow", "engineering", "arrow_deepfire", 200, 320, "trainer", {"bar_deepfire": 1, "wood_ironkelp_stalk": 2}),
    ("eng300_jumper_cables_xl", "engineering", "device_jumper_cables_xl", 1, 314, "trainer",
     {"bar_brinesilver": 3, "part_gear_assembly": 1, "crystal_arcane": 1}),
]


def main():
    con = json.loads(CON.read_text(encoding="utf-8"))
    rec = json.loads(REC.read_text(encoding="utf-8"))
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    icons = ROOT / "assets/icons/consumables"
    bad = []
    for cat, r in ITEMS:
        con.setdefault(cat, [])
        con[cat][:] = [x for x in con[cat] if x.get("consumable_id") != r["consumable_id"]] + [r]
        if not (icons / f"{r['consumable_id']}.png").exists():
            bad.append(f"{r['consumable_id']}: no icon")
    ids = {r["consumable_id"] for _c, r in ITEMS}
    for rid, trade, cid, n, skill, src, inputs in RECIPES:
        if cid not in ids:
            bad.append(f"{rid}: makes unknown {cid}")
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in mats]
        name = next(r["name"] for _c, r in ITEMS if r["consumable_id"] == cid)
        rec["professions"][trade]["recipes"][rid] = {
            "name": name, "skill_required": skill, "skill_range": [skill, skill + 10, skill + 20, skill + 30],
            "source": src, "inputs": inputs, "output": {"kind": "consumable", "consumable_id": cid}, "count": n}
    if bad:
        raise SystemExit("\n".join(bad))
    CON.write_text(json.dumps(con, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    REC.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(ITEMS)} consumables and {len(RECIPES)} recipes written")


if __name__ == "__main__":
    main()
