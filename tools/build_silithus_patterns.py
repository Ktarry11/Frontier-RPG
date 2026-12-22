#!/usr/bin/env python3
"""Silithus's crafting: seven materials off the desert and the hive, and twenty five recipes made with them. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_silithus_patterns.py

It places its own patterns in data/professions/recipe_finds.json; don't follow it with tools/build_recipe_finds.py.

Kyle, 21 Dec 2026: "we need to ensure crafting is keeping up with everything we build." Every recipe is skill 280 to 300 and
makes something a crafter wears or drinks at 56 to 60. Most are found, one a rare or a boss ("found_on",
world/recipe_finds.py), and four are taught by any trainer. The shape is tools/build_ungoro_patterns.py's.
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

import build_faction_rewards as BFR  # noqa: E402
import build_sea_patterns as SP  # noqa: E402
import build_sea_recipes as SR  # noqa: E402

A, W = "armor", "weapon"
AMBER, CHITIN, SALT, GLASS, SKIN, WING, INDIGO = ("si_silithid_amber", "si_black_chitin", "si_rock_salt", "si_desert_glass",
                                                  "si_viper_skin", "si_smoke_wing", "si_indigo_cloth")


def mat(name, price, desc):
    return {"name": name, "material_type": "mob_reagent", "profession": "trade_goods", "tier": "late", "stack_limit": 20,
            "sell_price": price, "source": "drop", "description": desc}


MATERIALS = {
    AMBER: mat("Silithid Amber", 520, "A lump of the hive's amber. Hold it to your ear and there's somebody a long way off saying "
               "half of something."),
    CHITIN: mat("Black Chitin", 560, "A plate of ink-black shell with a bronze edge. It'll blunt a file before it takes a mark."),
    SALT: mat("Rock Salt", 440, "A corner of a slab off the White Pans. The caravan can tell you which pan by the taste."),
    GLASS: mat("Desert Glass", 500, "Sand that melted the moment the Sahara landed. It's as clear as water, and it's always cool."),
    SKIN: mat("Dune Viper Skin", 540, "A long dry skin the colour of the road. It still tries to coil up when you put it down."),
    WING: mat("Smoke-Grey Wing", 520, "A wasp's wing as long as your arm. It weighs nothing, and it hums when the wind gets up."),
    INDIGO: mat("Indigo Cloth", 480, "Blue cloth, beaten until it shines. The colour comes off on your hands, and that's how you know "
                "it's the real thing."),
}
#: what drops what: (creature names, material, chance)
HIVE = ["Post Digger", "Hive Digger", "Hive Shieldhead", "Throat Digger", "Throat Shieldhead"]
SPIT = ["Post Spitter", "Row Spitter", "Throat Spitter", "Word-Carrier"]
DROPS = [(HIVE, CHITIN, 0.40), (SPIT, AMBER, 0.42), (["Salt Devil", "Saltback Scorpid"], SALT, 0.35),
         (["Glass Scorpid", "Glass Devil"], GLASS, 0.42), (["Road Viper", "Dune Viper"], SKIN, 0.42),
         (["Post Wasp", "Hive Wasp", "Throat Wasp"], WING, 0.42),
         (["Borrowed Neighbour", "Street Neighbour", "Tamat Neighbour", "Tamat Houseguest"], INDIGO, 0.42)]

TIER = {"blacksmithing": "thorium", "engineering": "thorium", "jewelcrafting": "thorium", "leatherworking": "rugged",
        "tailoring": "soulcloth", "woodworking": "starleaf"}
#: (id, trade, name, slot, kind, type, identity, item level, skill, inputs, who has it or None for a trainer, flavour)
GEAR = [
    ("sip_black_chitin_breastplate", "blacksmithing", "Black Chitin Breastplate", "chest", A, "plate", "tank", 62, 298,
     {CHITIN: 8, "bar_thorium": 10, "flux_strong": 3}, "Shut-the-Door", "It closes with a click, and then it doesn't want to open again."),
    ("sip_doorkeepers_wall", "blacksmithing", "Doorkeeper's Wall", "off_hand", W, "shield", "shield_tank", 63, 300,
     {CHITIN: 6, AMBER: 3, "bar_thorium": 8, "flux_strong": 2}, "Doorkeeper Ikkat", "If you knock on it, something inside knocks back."),
    ("sip_amber_edged_cleaver", "blacksmithing", "Amber-Edged Cleaver", "main_hand", W, "axe_1h", "strength_crit", 61, 294,
     {AMBER: 5, "bar_thorium": 10, "flux_strong": 2}, "Constable Same", "The edge is one long flake of amber. It repeats the last thing it heard."),
    ("sip_salt_road_greaves", "blacksmithing", "Salt Road Greaves", "feet", A, "plate", "plate_healer", 59, 284,
     {SALT: 5, "bar_thorium": 8, "flux_strong": 2}, None, "Rubbed all over with salt, so they squeak, but they'll never rust."),
    ("sip_listening_goggles", "engineering", "Listening Goggles", "head", A, "cloth", "precise_caster", 62, 298,
     {AMBER: 6, GLASS: 3, "part_precision_sight": 1, "bar_thorium": 2}, "Amberheart", "You see with them, but mostly you hear with them. "
     "Nobody's been able to explain it."),
    ("sip_desert_glass_longrifle", "engineering", "Desert-Glass Longrifle", "ranged", W, "gun", "hunter", 61, 292,
     {GLASS: 5, "bar_thorium": 6, "part_precision_sight": 1, "part_wooden_stock": 1}, "Glasswake", "The sight's so clear that people "
     "reach out to touch whatever you're aiming at."),
    ("sip_hello_box", "engineering", "Hello Box", "trinket", A, "accessory", "haste_caster", 62, 296,
     {AMBER: 4, WING: 2, "part_resonant_core": 1, "bar_arcanite": 2}, "Second Word", "You open the lid and it says hello. You shut the "
     "lid and it says it again."),
    ("sip_sidewinder_boots", "leatherworking", "Sidewinder Boots", "feet", A, "leather", "rogue_crit", 61, 292,
     {SKIN: 6, "leather_rugged": 6, "thread_silken": 2}, "Mother of Knots", "They leave a row of slanted lines, and no footprints at all."),
    ("sip_viperscale_leggings", "leatherworking", "Viperscale Leggings", "legs", A, "mail", "hunter_crit", 62, 296,
     {SKIN: 9, "leather_rugged": 8, "bar_thorium": 2}, "Aunt Many-Knees", "They shed once a year. You're advised to be somewhere private."),
    ("sip_saddlers_jerkin", "leatherworking", "Saddler's Jerkin", "chest", A, "leather", "mender", 60, 288,
     {SKIN: 4, INDIGO: 4, "leather_rugged": 8}, "The Helpful One", "Cut from a camel saddle, tassels and all. The camels stare."),
    ("sip_chitin_shoulderguards", "leatherworking", "Chitin-Backed Shoulders", "shoulder", A, "leather", "assassin", 63, 300,
     {CHITIN: 6, "leather_rugged": 6, "thread_silken": 2}, "Clerk Ossik", "Black shell on the outside. From behind, in poor light, you're one of them."),
    ("sip_indigo_robe", "tailoring", "Robe of Beaten Indigo", "chest", A, "cloth", "caster_crit", 62, 296,
     {INDIGO: 10, "bolt_soulcloth": 6, "thread_silken": 3}, "Fair Price", "Your neck'll be blue for a month. Wear it proudly."),
    ("sip_tuareg_veil", "tailoring", "Desert Walker's Veil", "head", A, "cloth", "high_healer", 61, 292,
     {INDIGO: 7, SALT: 2, "bolt_soulcloth": 4}, "Tax Collector", "Six yards of blue cloth. There's a right way to wind it, and Bilal will tell "
     "you that isn't it."),
    ("sip_smokewing_cloak", "tailoring", "Smoke-Wing Cape", "back", A, "cloth", "caster", 63, 300,
     {WING: 8, "bolt_soulcloth": 5, "thread_silken": 2}, "The Low Note", "It hums a little when you're about to be hit from behind."),
    ("sip_acacia_greatstaff", "woodworking", "Acacia Greatstaff", "main_hand", W, "staff", "healer", 61, 292,
     {"plank_starleaf": 10, AMBER: 3, "resin": 2}, "The Leaning Watcher", "It's a hard wood that grows slowly and holds a grudge."),
    ("sip_wing_strung_bow", "woodworking", "Wing-Strung Bow", "ranged", W, "bow", "marksman", 62, 296,
     {"plank_starleaf": 8, WING: 4, "resin": 2}, "The Loud One", "The string's drawn out of a wasp's wing, and it sings two notes at once."),
    ("sip_silver_cross_of_here", "jewelcrafting", "Silver Cross of Here", "neck", A, "accessory", "caster", 62, 296,
     {GLASS: 3, SALT: 2, "bar_thorium": 3}, "The Lodger", "Mina's own pattern. It's meant to tell a stranger where to carry you home to."),
    ("sip_ring_of_clear_sand", "jewelcrafting", "Ring of Clear Sand", "ring", A, "accessory", "agility", 58, 282,
     {GLASS: 4, "bar_thorium": 2}, None, "There's a whole small dune in it, and if you wear it long enough it moves."),
]


def _c(cid, name, ctype, level, desc, **kw):
    return dict(SR._c(cid, name, ctype, desc, **kw), required_level=level)


ELIXIRS = [
    _c("si_elixir_first_glass", "Elixir of the First Glass", "elixir", 56, "+30 Attack Power for 30 minutes. Battle elixir: one at a time. "
       "It's bitter like life.", buff_category="battle", sell_price=430, stat_bonuses={"attack_power": 30}),
    _c("si_elixir_second_glass", "Elixir of the Second Glass", "elixir", 58, "+48 Healing Power for 30 minutes. Battle elixir: one at a "
       "time. It's sweet like love.", buff_category="battle", sell_price=440, stat_bonuses={"healing_power": 48}),
    _c("si_elixir_third_glass", "Elixir of the Third Glass", "elixir", 60, "+24 Stamina for 30 minutes. Guardian elixir: one at a time. "
       "It's gentle like the other thing.", buff_category="guardian", sell_price=450, stat_bonuses={"stamina": 24}),
]
MEALS = [
    _c("si_meal_taguella", "Bread From the Ashes", "meal", 55, "Flat bread baked under hot sand, broken up in broth. Restores health over "
       "30 seconds while you rest, and leaves you well fed (+18 Stamina, +12 Strength) for 30 minutes.", effect_value=2000,
       effect_duration=30, cooldown_seconds=2, sell_price=120, buff_category="food", stat_bonuses={"stamina": 18, "strength": 12}),
    _c("si_meal_stuffed_dates", "Stuffed Dates", "meal", 57, "One's never enough, and nine's a mistake. Restores health over 30 seconds "
       "while you rest, and leaves you well fed (+20 Spell Power, +10 Intellect) for 30 minutes.", effect_value=2050,
       effect_duration=30, cooldown_seconds=2, sell_price=122, buff_category="food", stat_bonuses={"spell_power": 20, "intellect": 10}),
    _c("si_meal_salt_crust_viper", "Viper in a Salt Crust", "meal", 59, "You crack it open with a hammer at the table. Restores health over "
       "30 seconds while you rest, and leaves you well fed (+16 Agility, +12 Stamina) for 30 minutes.", effect_value=2100,
       effect_duration=30, cooldown_seconds=2, sell_price=125, buff_category="food", stat_bonuses={"agility": 16, "stamina": 12}),
]
#: (id, book, name, inputs, consumable, how many, skill, who has it or None for a trainer)
OTHER = [
    ("sip_brew_first_glass", "alchemy", ELIXIRS[0], {AMBER: 1, "herb_firebloom": 2, "vial_crystal": 1}, 2, 286, None),
    ("sip_brew_second_glass", "alchemy", ELIXIRS[1], {GLASS: 1, "herb_dreamfoil": 2, "herb_golden_sansam": 1, "vial_crystal": 1}, 2, 294,
     "The Teacher"),
    ("sip_brew_third_glass", "alchemy", ELIXIRS[2], {SALT: 2, "herb_golden_sansam": 2, "vial_crystal": 1}, 2, 298, "The Thing in the Well"),
    ("sip_cook_taguella", "cooking", MEALS[0], {"cook_flour": 2, SALT: 1, "meat_select": 1}, 2, 280, None),
    ("sip_cook_stuffed_dates", "cooking", MEALS[1], {"cook_fruit": 2, "cook_honey": 1, SALT: 1}, 2, 288, "Crown-of-Dusk"),
    ("sip_cook_salt_crust_viper", "cooking", MEALS[2], {SKIN: 1, SALT: 2, "meat_select": 2}, 2, 295, "Row-Keeper Ixith"),
]
#: taught ones among the consumables and gear carry no found_on. The enchantments:
ENCHANT_ID, SCROLL_ICON = "enchant_gloves_steady_word", "enchant_scroll_gloves_steady_word"
ENCHANT = {"name": "Enchant Gloves: Steady Word", "title": "Steady Word", "group": "gloves", "family": "si_steady_word", "tier": 5,
           "rank": 1, "level": 58, "skill": 292, "stats": {"spell_power": 12, "stamina": 5}, "hybrid": True}
ENCHANT_IN = {"illusion_dust": 6, "greater_eternal_essence": 2, AMBER: 4}
ENCHANT_FROM = "Eight O'Clock"


#: material -> (the picture it borrows, how far its colour's turned, how bright, the part of the picture used or None)
ICONS = {AMBER: ("mob_sequoia_amber", 247, 1.0, None), CHITIN: ("mob_crustback_plate", 150, 0.34, None),
         SALT: ("si_salt_stack", 0, 1.05, None), GLASS: ("mob_fading_starglass", 238, 1.25, None),
         SKIN: ("mob_coilvine_scale", 245, 0.95, None), WING: ("si_wasp", 0, 1.1, (40, 0, 167, 122)),
         INDIGO: ("bolt_shadowsilk", 232, 1.5, None)}


def stand_in(folder, name, source):
    out = ROOT / folder / f"{name}.png"
    if not out.exists():
        src = next(iter(sorted((ROOT / "assets").rglob(f"{source}.png"))), None)
        assert src, f"no picture called {source}"
        shutil.copyfile(src, out)


def tinted(folder, name, source, hue, bright=1.0, box=None):
    """An existing picture in another colour (Kyle: "tinting or reusing existing icons is fine")."""
    from PIL import Image
    out = ROOT / folder / f"{name}.png"
    if out.exists():
        return
    src = next(iter(sorted((ROOT / "assets").rglob(f"{source}.png"))), None)
    assert src, f"no picture called {source}"
    im = Image.open(src).convert("RGBA")
    im = im.crop(box) if box else im
    im.thumbnail((96, 96))
    h, s, v = im.convert("RGB").convert("HSV").split()
    h = h.point(lambda x: (x + hue) % 256)
    v = v.point(lambda x: min(255, int(x * bright)))
    rgb = Image.merge("HSV", (h, s, v)).convert("RGB")
    rgb.putalpha(im.getchannel("A"))
    rgb.save(out)


def main():
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from world.consumable_prices import floor_for
    C.PICKER = Picker()
    bad, docs = [], {}
    picks = SR.load("data/items/crafted_icons.json")
    mats = SR.load("data/gathering/materials.json")
    M = mats["materials"]
    for mid, rec in MATERIALS.items():
        M[mid] = dict(rec, icon_id=mid)
    known = set(M) | {"cook_flour", "cook_fruit", "vial_crystal", "salt", "cook_spice", "cook_water", "cook_roots", "cook_honey"}
    creatures = SR.load("data/creatures/creatures.json")["creatures"]
    others = {r["name"] for r in M.values()}
    finds, saved_level, saved_tier = {}, BFR.WORN_AT, dict(SR.KIT_TIER)
    SR.KIT_TIER.update(TIER)
    for (rid, trade, name, slot, kind, typ, ident, ilvl, skill, inputs, boss, flav) in GEAR:
        if boss and not (creatures.get(boss) or {}).get("is_boss"):
            bad.append(f"{rid}: no boss {boss}")
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        BFR.WORN_AT = ilvl - 3
        SP.author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, ilvl, "rare", flav, inputs, skill, boss)
        SR._book(docs, trade)[rid].pop("sea", None)
        if boss:
            finds[boss] = rid
    BFR.WORN_AT = saved_level
    SR.KIT_TIER.update(saved_tier)
    cons = SR.load("data/consumables/consumable_types.json")
    for (rid, trade, rec, inputs, count, skill, boss) in OTHER:
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        if boss and not (creatures.get(boss) or {}).get("is_boss"):
            bad.append(f"{rid}: no boss {boss}")
        r = {"name": rec["name"], "inputs": inputs, "skill_required": skill,
             "output": {"kind": "consumable", "consumable_id": rec["consumable_id"], "count": count},
             "skill_range": [skill, skill + 10, skill + 20, skill + 30], "source": "drop" if boss else "trainer"}
        if boss:
            r["found_on"] = boss
            finds[boss] = rid
        SR._book(docs, trade)[rid] = r
        cat = "elixirs" if trade == "alchemy" else "cooked_meals"
        rec = dict(rec)
        rec["vendor_price"] = int(floor_for(cat, rec) or 0) * 5 // 4
        cons[cat][:] = [x for x in cons[cat] if x.get("consumable_id") != rec["consumable_id"]] + [rec]
    en = SR.load("data/enchanting/enchants.json")
    en["enchants"][ENCHANT_ID] = ENCHANT
    M[ENCHANT_ID] = {"name": ENCHANT["name"], "material_type": "enchant_scroll", "profession": "enchanting", "tier": "late",
                     "stack_limit": 20, "sell_price": 1200, "icon_id": SCROLL_ICON,
                     "description": "A scroll holding an enchantment for gloves. Read it onto gear with the Enchant button in your bags."}
    rid = "sip_" + ENCHANT_ID
    SR._book(docs, "enchanting")[rid] = {
        "name": ENCHANT["name"], "inputs": ENCHANT_IN, "skill_required": ENCHANT["skill"],
        "output": {"kind": "material", "material_id": ENCHANT_ID}, "skill_range": [292, 295, 298, 300], "source": "drop",
        "found_on": ENCHANT_FROM, "tool": ["runed_truesilver_rod"]}
    finds[ENCHANT_FROM] = rid
    drops = SR.load("data/creatures/quest_drops.json")
    for names, mid, chance in DROPS:
        for n in names:
            if n not in creatures:
                bad.append(f"{mid}: no creature {n}")
                continue
            rows = [d for d in drops["drops"].get(n, []) if d.get("item_id") != mid]
            rows.append({"item_id": mid, "name": M[mid]["name"], "category": "material", "chance": chance,
                         "description": M[mid]["description"], "icon_id": mid, "rarity": "uncommon", "sell_price": M[mid]["sell_price"]})
            drops["drops"][n] = rows
    if len(others) and len({r["name"] for r in M.values()}) < 1:
        bad.append("materials went missing")
    for mid, (src, hue, bright, box) in ICONS.items():
        tinted("assets/gathering_nodes/mob_reagents", mid, src, hue, bright, box)
    stand_in("assets/gathering_nodes/enchanting", SCROLL_ICON, "enchant_scroll_weapon_sp_greater")
    for rec, src, hue in ((ELIXIRS[0], "sea_elixir_tides", 140), (ELIXIRS[1], "sea_elixir_tides", 180), (ELIXIRS[2], "sea_elixir_tides", 90),
                          (MEALS[0], "sea_meal_coral_trout", 20), (MEALS[1], "sea_meal_coral_trout", 200), (MEALS[2], "sea_meal_coral_trout", 60)):
        tinted("assets/icons/consumables", rec["consumable_id"], src, hue)
    rf = SR.load("data/professions/recipe_finds.json")
    taken = {b: r for b, r in rf["creatures"].items() if b in finds and not str(r).startswith("sip_")}
    if taken:
        bad.append(f"already hold a pattern: {taken}")
    rf["creatures"] = dict(sorted({**{b: r for b, r in rf["creatures"].items() if not str(r).startswith("sip_")}, **finds}.items()))
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p, d in (("data/items/crafted_icons.json", picks), ("data/gathering/materials.json", mats),
                 ("data/enchanting/enchants.json", en), ("data/consumables/consumable_types.json", cons),
                 ("data/creatures/quest_drops.json", drops)):
        SR.save(p, d)
    (ROOT / "data/professions/recipe_finds.json").write_text(json.dumps(rf, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(GEAR) + len(OTHER) + 1} recipes ({len(finds)} found on somebody), {len(MATERIALS)} materials")
    return 0


if __name__ == "__main__":
    sys.exit(main())
