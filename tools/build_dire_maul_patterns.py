#!/usr/bin/env python3
"""Dire Maul's crafting patterns, one or more for every trade. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_dire_maul_patterns.py

It places its own patterns in data/professions/recipe_finds.json. Don't follow it with tools/build_recipe_finds.py: that
deals every pattern in the world out again and drops the raids' flasks.

Kyle, 21 Dec 2026, on what brings people back to Dire Maul: "unique crafting patterns". Thirteen, each on its own boss
("found_on": one kill in eight, one in four on heroic, world/recipe_finds.py) and taught nowhere: nine epics at item
level 69, an enchantment, a rune, an elixir and a plate of bar snacks. They're made with the trades' own top materials
and Unfaded Gilt, which comes off everything that lives in the city.
"""
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_sea_patterns as SP  # noqa: E402
import build_sea_recipes as SR  # noqa: E402

A, W = "armor", "weapon"
EPIC, SKILL = 69, 322
GILT_ID, GILT_CHANCE = "unfaded_gilt", 0.22
GILT = {"name": "Unfaded Gilt", "material_type": "mob_reagent", "profession": "trade_goods", "tier": "endgame",
        "stack_limit": 20, "sell_price": 900, "icon_id": GILT_ID, "source": "drop",
        "description": "Gold leaf off the ceilings of Eldre'Thalas, still as bright as the evening it was laid. It gets "
                       "everywhere, so everybody who lives there is a little bit gilded."}

#: (id, trade, name, slot, kind, type, identity, the boss who has it, flavour)
GEAR = [
    ("dmp_palace_gate_visor", "blacksmithing", "Palace-Gate Visor", "head", A, "plate", "strength_crit",
     "Captain Kromcrush", "The grille's off the palace gate, and it opens and shuts. Kromcrush wanted one that made him "
     "look like a building."),
    ("dmp_gordok_doorstop", "blacksmithing", "Gordok Doorstop", "off_hand", W, "shield", "shield_tank", "Guard Mol'dar",
     "The first one was a table. This is a better table."),
    ("dmp_supper_guests_mantle", "tailoring", "Supper-Guest's Mantle", "shoulder", A, "cloth", "caster_crit",
     "The Host at Supper", "Evening blue, with stars at the hem. You'll be overdressed for everything you ever do in it."),
    ("dmp_silkbound_gloves", "tailoring", "Gloves of Bound Silk", "hands", A, "cloth", "mender", "Lethtendris",
     "Lethtendris worked out how to spin the web of hate into a thread. Somebody kinder worked out what to do with it."),
    ("dmp_grove_keepers_leggings", "leatherworking", "Grove-Keeper's Leggings", "legs", A, "leather", "mender",
     "Tendris Warpwood", "Stitched with bark fibre. They creak a little when you're standing still, like a tree does."),
    ("dmp_bear_handlers_wraps", "leatherworking", "Bear-Handler's Wraps", "wrist", A, "mail", "hunter_crit",
     "Illyanna Ravenoak", "They're double-thick on the left, because that's the side Ferra likes to hold hands with."),
    ("dmp_warpwood_crook", "woodworking", "Unwarped Shepherd's Crook", "main_hand", W, "staff", "mender",
     "Zevrim Thornhoof", "It took a month to steam the hate out of the wood, and there's still a kink in it on cold days."),
    ("dmp_restarted_clock", "engineering", "The Stopped Clock, Restarted", "trinket", A, "accessory", "haste_caster",
     "Starwright Ilthalas", "It runs. It's ten thousand years slow, and it's trying very hard to catch up."),
    ("dmp_evening_locket", "jewelcrafting", "Locket of the Last Good Evening", "neck", A, "accessory", "haste_caster",
     "Chamberlain Ilveran", "Hold it to your ear and you can hear a room full of people having a lovely time."),
]
INPUTS = {
    "blacksmithing": {"bar_sylvanite": 12, GILT_ID: 8, "gem_glacier_sapphire": 2},
    "tailoring": {"bolt_chronoweave": 10, GILT_ID: 8, "gem_glacier_sapphire": 2},
    "leatherworking": {"leather_chimera": 10, GILT_ID: 8, "gem_sylvan_emerald": 2},
    "woodworking": {"plank_dreamwillow": 12, GILT_ID: 8, "gem_sylvan_emerald": 2},
    "engineering": {"bar_sylvanite": 6, "part_pressure_valve": 4, GILT_ID: 10, "gem_glacier_sapphire": 2},
    "jewelcrafting": {"bar_sylvanite": 4, GILT_ID: 8, "gem_glacier_sapphire": 2},
}
ENCHANT_ID = "enchant_weapon_borrowed_hour"
SCROLL_ICON = "enchant_scroll_weapon_borrowed_hour"
ENCHANT = {"name": "Enchant Weapon: Borrowed Hour", "title": "Borrowed Hour", "group": "weapon",
           "family": "dm_borrowed_hour", "tier": 6, "rank": 1, "level": 60, "skill": SKILL, "stats": {}, "hybrid": False,
           "proc": {"trigger": "on_damage_cast", "chance": 10, "icd": 4,
                    "apply_effect": {"effect_id": "ench_dm_borrowed_hour", "name": "Borrowed Hour", "effect_type": "buff",
                                     "duration": 3, "stat_mods": {"haste": 60, "spell_power": 40}, "on_target": False},
                    "describe": "Your damaging spells have a chance to borrow an hour: 60 Haste Rating and 40 spell power "
                                "for 3 turns."}}
#: a rune with no lesser ranks (rank four belongs to the raids: Kyle, 14 Dec 2026)
RUNE_ID = "rune_patience_3"
RUNE = {"name": "Shen'dralar Rune of Patience", "family": "patience", "rank": 3, "capstone": False, "role": "any",
        "level": 60, "dungeon": "Dire Maul", "effects": {"crit_chance": -3},
        "procs": [{"trigger": "on_cast", "chance": 12, "icd": 4, "reset_cooldown": {"all": True, "turns": 1}}],
        "text": "Every ability you use has a 12% chance to take a turn off all your cooldowns. But you crit 3% less often."}
ELIXIR = SR._c("dm_elixir_long_evening", "Elixir of the Long Evening", "elixir",
               "+24 Haste Rating for 30 minutes. Battle elixir: one at a time.", buff_category="battle", sell_price=900,
               stat_bonuses={"haste": 24})
SNACKS = SR._c("dm_meal_kreegs_bar_snacks", "Kreeg's Bar Snacks", "meal",
               "Something fried, something pickled, and something that might be a boot. Restores health over 30 seconds "
               "while you rest, and leaves you well fed (+14 Haste Rating, +16 Stamina) for 30 minutes.",
               effect_value=2400, effect_duration=30, cooldown_seconds=2, sell_price=130, buff_category="food",
               stat_bonuses={"haste": 14, "stamina": 16})
#: (id, book, name, inputs, output, tool, the boss who has it)
OTHER = [
    ("dmp_" + ENCHANT_ID, "enchanting", ENCHANT["name"], {"nexus_crystal": 2, "greater_eternal_essence": 6, GILT_ID: 8},
     {"kind": "material", "material_id": ENCHANT_ID}, ["runed_arcanite_rod"], "Magister Kalendris"),
    ("dmp_brew_long_evening", "alchemy", ELIXIR["name"], {"herb_sunweed": 3, GILT_ID: 1, "vial_crystal": 1},
     {"kind": "consumable", "consumable_id": ELIXIR["consumable_id"], "count": 2}, None, "Glasskeeper Naevrin"),
    ("dmp_cook_bar_snacks", "cooking", SNACKS["name"], {"meat_select": 2, "cook_spice": 1, "salt": 1},
     {"kind": "consumable", "consumable_id": SNACKS["consumable_id"], "count": 3}, None, "Stomper Kreeg"),
]
RUNE_RECIPE = ("rc_" + RUNE_ID, {"rune_ink_illusion": 2, "greater_eternal_essence": 5, "nexus_crystal": 1, GILT_ID: 6},
               "Captain Thalendir")


def stand_in(folder, name, source):
    """A picture until Kyle's sheet CB4 is sliced (tools/slice_dire_maul_icons.py)."""
    out = ROOT / folder / f"{name}.png"
    if not out.exists():
        src = next(iter(sorted((ROOT / "assets").rglob(f"{source}.png"))), None)
        assert src, f"no picture called {source}"
        shutil.copyfile(src, out)


def main():
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from world.consumable_prices import floor_for
    C.PICKER = Picker()
    bad, docs = [], {}
    picks = SR.load("data/items/crafted_icons.json")
    mats = SR.load("data/gathering/materials.json")
    M = mats["materials"]
    M[GILT_ID] = dict(GILT)
    for g in GEAR:                                   # each wears its own picture, sheet CB4
        picks["icons"][g[2]] = C.epic_icon_id(g[2])
    C._ASSIGNED = picks["icons"]
    known = set(M) | {"vial_crystal", "salt", "cook_spice", "cook_water"}
    creatures = SR.load("data/creatures/creatures.json")["creatures"]
    for (rid, trade, name, slot, kind, typ, ident, boss, flav) in GEAR:
        if not (creatures.get(boss) or {}).get("is_boss"):
            bad.append(f"{rid}: no boss {boss}")
        inputs = {m: max(1, round(n * SP.SHARE.get(slot, 0.8))) for m, n in INPUTS[trade].items()}
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        SP.author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, EPIC, "epic", flav, inputs, SKILL, boss)
        SR._book(docs, trade)[rid].pop("sea", None)
    for (rid, trade, name, inputs, output, tool, boss) in OTHER:
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        rec = {"name": name, "inputs": inputs, "skill_required": SKILL, "output": output,
               "skill_range": [SKILL, SKILL + 5, SKILL + 10, SKILL + 15], "source": "drop", "found_on": boss}
        if tool:
            rec["tool"] = tool
        SR._book(docs, trade)[rid] = rec
    en = SR.load("data/enchanting/enchants.json")
    en["enchants"][ENCHANT_ID] = ENCHANT
    M[ENCHANT_ID] = {"name": ENCHANT["name"], "material_type": "enchant_scroll", "profession": "enchanting",
                     "tier": "endgame", "stack_limit": 20, "sell_price": 2400,
                     "icon_id": SCROLL_ICON,
                     "description": "A scroll holding an enchantment for weapons. Read it onto gear with the Enchant "
                                    "button in your bags."}
    runes, books = SR.load("data/runecrafting/runes.json"), SR.load("data/runecrafting/recipes.json")
    runes["runes"][RUNE_ID] = RUNE
    M.pop("rune_focus_4", None)
    M[RUNE_ID] = dict(M["rune_thunder_4"], name=RUNE["name"], icon_id=RUNE_ID,
                      description=RUNE["text"] + " Imprint it on a soul (level 60) from the Soul screen.")
    rid, inputs, boss = RUNE_RECIPE
    bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
    books["recipes"][rid] = {"name": RUNE["name"], "inputs": inputs, "skill_required": SKILL,
                             "output": {"kind": "material", "material_id": RUNE_ID}, "count": 1,
                             "skill_range": [SKILL, SKILL + 5, SKILL + 10, SKILL + 15], "source": "drop", "found_on": boss}
    cons = SR.load("data/consumables/consumable_types.json")
    for cat, rec in (("elixirs", dict(ELIXIR)), ("cooked_meals", dict(SNACKS))):
        rec["vendor_price"] = int(floor_for(cat, rec) or 0) * 5 // 4
        cons[cat][:] = [x for x in cons[cat] if x.get("consumable_id") != rec["consumable_id"]] + [rec]
    # the gilt, off everything in the city that isn't a boss
    drops = SR.load("data/creatures/quest_drops.json")
    for n in SR.load("data/items/class_books.json")["creatures"]:
        rows = [d for d in drops["drops"].get(n, []) if d.get("item_id") != GILT_ID]
        rows.append({"item_id": GILT_ID, "name": GILT["name"], "category": "material", "chance": GILT_CHANCE,
                     "description": GILT["description"], "icon_id": GILT_ID, "rarity": "uncommon",
                     "sell_price": GILT["sell_price"]})
        drops["drops"][n] = rows
    stand_in("assets/gathering_nodes/mob_reagents", GILT_ID, "storm_forged_ingot")
    stand_in("assets/icons/materials", GILT_ID, "storm_forged_ingot")
    stand_in("assets/gathering_nodes/enchanting", SCROLL_ICON, "enchant_scroll_weapon_sp_greater")
    stand_in("assets/gathering_nodes/runes", RUNE_ID, "rune_serenity_3")
    stand_in("assets/icons/consumables", ELIXIR["consumable_id"], "sea_elixir_tides")
    stand_in("assets/icons/consumables", SNACKS["consumable_id"], "sea_meal_coral_trout")
    finds = SR.load("data/professions/recipe_finds.json")
    mine = {g[7]: g[0] for g in GEAR} | {o[6]: o[0] for o in OTHER} | {RUNE_RECIPE[2]: RUNE_RECIPE[0]}
    finds["creatures"] = dict(sorted({**finds["creatures"], **mine}.items()))
    finds["exclusive"] = sorted(set(finds["exclusive"]) | {g[0] for g in GEAR})
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p, d in (("data/items/crafted_icons.json", picks), ("data/gathering/materials.json", mats),
                 ("data/enchanting/enchants.json", en), ("data/runecrafting/runes.json", runes),
                 ("data/runecrafting/recipes.json", books), ("data/consumables/consumable_types.json", cons),
                 ("data/creatures/quest_drops.json", drops)):
        SR.save(p, d)
    (ROOT / "data/professions/recipe_finds.json").write_text(json.dumps(finds, indent=1, ensure_ascii=False) + "\n",
                                                             encoding="utf-8")
    print(f"{len(GEAR) + len(OTHER) + 1} Dire Maul patterns, and Unfaded Gilt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
