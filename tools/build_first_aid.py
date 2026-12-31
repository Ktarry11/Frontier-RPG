#!/usr/bin/env python3
"""Survival (it was First Aid until 31 Dec 2026, and it's still first_aid in the data and in saves): a third trade that costs nobody a slot, beside Cooking and Fishing. It's safe to run again.

    PYTHONPATH=.:tools python3 tools/build_first_aid.py

Kyle, 30 Dec 2026: "So if you have extra then I guess we can work on expanding things like cooking, fishing, and".

Cloth goes in, and bandages come out. A bandage works over three turns, so it's more healing than a potion and it's slower, and it's off the potion's wait: you can use both. The same person can't have another one for 15 turns. Out of a fight it all
works at once. The dressings stop bleeding or draw poison as well, a splint is worth armor, and smelling salts get somebody who's down back on their feet once the fight's over (entities/consumable.py).
Kyle, 31 Dec 2026: "Expand out first aid and remove food from combat". You put a bandage on your hotbar and pick who it goes on, a field kit goes round everybody, and there are dressings for burns and disease, and numbing pastes.
Then: "Maybe we can have it turn into a survival profession that adds a bit more like tents to rest in?" and "I like the tent ideas and tracking." Tents are world/camp.py, and tracking is world/tracking.py.
Whoever teaches Alchemy teaches it (data/training/trainers.json), and it goes from 1 to 350, the last of it shut with the rest of Thunvald.
"""
import colorsys
import json
import sys
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
SHUT = "Skarhavn"
USE, CRAFT, PROFS, TRAIN = "data/consumables/consumable_types.json", "data/crafting/recipes.json", "data/professions/professions.json", "data/training/trainers.json"
#: what it's worth next to what somebody of that level has got, over three turns (a potion's 40%, and it's all at once)
PLAIN, HEAVY, DRESSING = .50, .62, .45

#: (id, name, level, skill, what it takes, share, what else it does, words, trainer or found, (hue, color, brightness))
BANDAGES = [
    ("linen_bandage", "Linen Bandage", 1, 1, {"cloth_linen": 1}, PLAIN, None, "", "t", (.11, .4, 1.0)),
    ("heavy_linen_bandage", "Heavy Linen Bandage", 8, 35, {"cloth_linen": 2}, HEAVY, None, "", "t", (.11, .6, .85)),
    ("hempen_dressing", "Hempen Pressure Dressing", 12, 55, {"cloth_hempen": 2, "herb_earthroot": 1}, DRESSING, ["bleed"], "", "d", (.0, .9, .9)),
    ("wool_bandage", "Wool Bandage", 15, 75, {"cloth_wool": 1}, PLAIN, None, "", "t", (.08, .5, 1.05)),
    ("heavy_wool_bandage", "Heavy Wool Bandage", 20, 105, {"cloth_wool": 2}, HEAVY, None, "", "d", (.08, .8, .85)),
    ("nettle_dressing", "Nettle Dressing", 23, 120, {"cloth_wool": 2, "herb_briarthorn": 1}, DRESSING, ["poison"], "", "d", (.33, .9, .95)),
    ("silk_bandage", "Silk Bandage", 27, 145, {"cloth_silk": 1}, PLAIN, None, "", "t", (.14, .5, 1.15)),
    ("heavy_silk_bandage", "Heavy Silk Bandage", 32, 170, {"cloth_silk": 2}, HEAVY, None, "", "d", (.14, .9, .95)),
    ("gossamer_dressing", "Gossamer Pressure Dressing", 36, 190, {"cloth_gossamer": 2, "herb_kingsblood": 1}, DRESSING, ["bleed"], "", "d", (.97, .9, 1.0)),
    ("mageweave_bandage", "Mageweave Bandage", 38, 205, {"cloth_mageweave": 1}, PLAIN, None, "", "t", (.6, .5, 1.1)),
    ("heavy_mageweave_bandage", "Heavy Mageweave Bandage", 43, 230, {"cloth_mageweave": 2}, HEAVY, None, "", "t", (.62, .9, .9)),
    ("goldthorn_dressing", "Goldthorn Dressing", 46, 245, {"cloth_mageweave": 2, "herb_goldthorn": 1}, DRESSING, ["poison"], "", "d", (.36, 1.1, 1.0)),
    ("runecloth_bandage", "Runecloth Bandage", 50, 262, {"cloth_runecloth": 1}, PLAIN, None, "", "t", (.78, .5, 1.1)),
    ("heavy_runecloth_bandage", "Heavy Runecloth Bandage", 55, 286, {"cloth_runecloth": 2}, HEAVY, None, "", "d", (.78, .9, .9)),
    ("mourners_bandage", "Mournweave Bandage", 60, 315, {"cloth_mournweave": 2}, .75, None, "", "t", (.55, .3, .8)),
    ("stormweave_bandage", "Stormweave Bandage", 60, 328, {"cloth_stormweave": 2}, .85, None, "", "t", (.55, 1.1, 1.05)),
    ("giants_handkerchief", "Giant's Handkerchief", 60, 344, {"cloth_titanweave": 3, "herb_starpetal_bloom": 1}, 1.0, ["bleed", "poison"], "It's clean. It'll go round you about four times.", "d", (.0, .7, 1.15)),
]
BANDAGES += [
    ("cooling_dressing", "Cooling Dressing", 18, 90, {"cloth_wool": 2, "herb_mageroyal": 1}, DRESSING, ["burn"], "", "t", (.55, .7, 1.1)),
    ("fever_dressing", "Fever Dressing", 28, 150, {"cloth_silk": 2, "herb_liferoot": 1}, DRESSING, ["disease"], "", "t", (.13, 1.1, .95)),
    ("kelp_dressing", "Kelp Dressing", 35, 185, {"cloth_silk": 2, "herb_stranglekelp": 1}, DRESSING, ["burn"], "", "t", (.45, .9, .9)),
    ("icecap_dressing", "Icecap Dressing", 52, 270, {"cloth_runecloth": 2, "herb_icecap": 1}, DRESSING, ["burn"], "", "d", (.6, .8, 1.15)),
    ("plague_dressing", "Plague Dressing", 56, 292, {"cloth_runecloth": 2, "herb_dreamfoil": 1}, DRESSING, ["disease"], "", "t", (.8, .8, .95)),
]
#: Kyle's sheet of 36 (31 Dec 2026: "We can do normal and heavy, we have lots of cloth"): a plain roll and a heavy one of every cloth, assets/icons/consumables/sv_<cloth>_plain.png and _heavy.png
ART = {"linen_bandage": "linen_plain", "heavy_linen_bandage": "linen_heavy", "wool_bandage": "wool_plain", "heavy_wool_bandage": "wool_heavy", "silk_bandage": "silk_plain", "heavy_silk_bandage": "silk_heavy",
       "mageweave_bandage": "mageweave_plain", "heavy_mageweave_bandage": "mageweave_heavy", "runecloth_bandage": "runecloth_plain", "heavy_runecloth_bandage": "runecloth_heavy", "mourners_bandage": "mournweave_plain",
       "stormweave_bandage": "stormweave_plain", "giants_handkerchief": "titanweave_heavy"}
#: what a cloth does besides, for the three turns that it's working: (stat, how much, the words for it)
DOES = {"hempen": ("armor_pct", 5, "5% more armor"), "gossamer": ("dodge_rating", 25, "25 Dodge Rating"), "thistledown": ("damage_taken_pct", -.05, "5% less damage taken"), "dusk_velvet": ("shadow_resistance", 25, "25 Shadow Resistance"),
        "emberweave": ("frost_resistance", 25, "25 Frost Resistance"), "felcloth": ("fire_resistance", 25, "25 Fire Resistance"), "stormweave": ("haste_rating", 60, "60 Haste Rating"), "titanweave": ("armor_pct", 12, "12% more armor")}
CLEARS = {"spidersilk": ["bleed"], "frostweave": ["burn"]}
#: moonsilk gives back this share of somebody's mana along with the health
MANA = {"moonsilk": 8}
#: (cloth, its name, level, skill for the plain one, skill for the heavy one, heavy one's from)
CLOTHS = [("cotton", "Cotton", 6, 20, 50, "t"), ("hempen", "Hempen", 13, 60, 80, "d"), ("spidersilk", "Spidersilk", 25, 135, 165, "d"), ("gossamer", "Gossamer", 34, 178, 200, "d"), ("thistledown", "Thistledown", 41, 215, 240, "d"),
          ("dusk_velvet", "Dusk Velvet", 43, 222, 248, "d"), ("frostweave", "Frostweave", 47, 252, 272, "d"), ("emberweave", "Emberweave", 48, 256, 276, "d"), ("moonsilk", "Moonsilk", 54, 280, 305, "d"), ("felcloth", "Felcloth", 57, 290, 310, "d")]
for _c, _n, _lv, _a, _b, _src in CLOTHS:
    BANDAGES += [(f"{_c}_bandage", f"{_n} Bandage", _lv, _a, {f"cloth_{_c}": 1}, PLAIN, None, "", "t" if _c in ("cotton", "hempen", "spidersilk", "thistledown", "moonsilk") else "d", None),
                 (f"heavy_{_c}_bandage", f"Heavy {_n} Bandage", min(60, _lv + 4), _b, {f"cloth_{_c}": 2}, HEAVY, None, "", _src, None)]
    ART[f"{_c}_bandage"], ART[f"heavy_{_c}_bandage"] = f"{_c}_plain", f"{_c}_heavy"
BANDAGES += [("heavy_mournweave_bandage", "Heavy Mournweave Bandage", 60, 321, {"cloth_mournweave": 3}, .85, None, "", "d", None), ("heavy_stormweave_bandage", "Heavy Stormweave Bandage", 60, 334, {"cloth_stormweave": 3}, .95, None, "", "d", None),
             ("titanweave_bandage", "Titanweave Bandage", 60, 338, {"cloth_titanweave": 2}, .9, None, "", "t", None)]
ART.update(heavy_mournweave_bandage="mournweave_heavy", heavy_stormweave_bandage="stormweave_heavy", titanweave_bandage="titanweave_plain")
#: a tent's yours to keep (world/camp.py): (id, name, level, skill, takes, how good a night it is out of 100, source, picture, how many tiles across)
TENTS = [("linen_tent", "Linen Tent", 10, 65, {"cloth_linen": 12, "plank_ashwood": 4, "leather_light": 4}, 25, "t", "assets/buildings/moj_tent_small.png"),
         ("wool_tent", "Wool Tent", 20, 110, {"cloth_wool": 14, "plank_oakheart": 5, "leather_medium": 4}, 40, "t", "assets/buildings/dw_canvas_tent.png"),
         ("silk_pavilion", "Silk Pavilion", 32, 172, {"cloth_silk": 16, "plank_silverbark": 5, "leather_heavy": 5}, 55, "t", "assets/buildings/fm_field_tent.png"),
         ("mageweave_pavilion", "Mageweave Pavilion", 45, 238, {"cloth_mageweave": 18, "plank_duskwood": 5, "leather_thick": 6}, 70, "d", "assets/tiles/sky/props/ff_patched_tent.png"),
         ("runecloth_tent", "Runecloth Tent", 55, 288, {"cloth_runecloth": 20, "plank_duskwood": 6, "leather_rugged": 6}, 85, "t", "assets/buildings/mg_tauren_tent.png"),
         ("stormweave_pavilion", "Stormweave Pavilion", 60, 346, {"cloth_stormweave": 16, "plank_sylvanheart": 6, "leather_rugged": 8}, 100, "t", "assets/buildings/lh_command_tent.png")]
#: a kit goes round the whole party: (id, name, level, skill, takes, share for each of them, source, look)
KIT = .32
KITS = [("travelers_kit", "Traveler's Field Kit", 16, 85, {"cloth_wool": 3, "leather_light": 1}, KIT, "t", (.08, .8, 1.0)), ("soldiers_kit", "Soldier's Field Kit", 30, 160, {"cloth_silk": 3, "leather_heavy": 1}, KIT, "d", (.0, .9, .85)),
        ("surgeons_kit", "Surgeon's Field Kit", 44, 235, {"cloth_mageweave": 3, "leather_thick": 1}, KIT, "t", (.6, .8, .95)), ("runecloth_kit", "Runecloth Field Kit", 56, 296, {"cloth_runecloth": 4, "leather_rugged": 1}, KIT, "d", (.78, .8, .95)),
        ("stormweave_kit", "Stormweave Field Kit", 60, 336, {"cloth_stormweave": 4, "leather_rugged": 1}, .5, "d", (.52, 1.0, 1.05))]
#: (id, name, level, skill, takes, percent less damage, source, look)
PASTES = [("numbing_paste", "Numbing Paste", 22, 115, {"herb_bruiseweed": 2, "vial_empty": 1}, 10, "t", (.33, .6, 1.0)), ("strong_numbing_paste", "Strong Numbing Paste", 42, 225, {"herb_blindweed": 2, "vial_leaded": 1}, 14, "d", (.72, .7, 1.0)),
          ("giants_numbing_paste", "Giant's Numbing Paste", 60, 342, {"herb_frostveil_bloom": 2, "vial_crystal": 1}, 18, "d", (.55, .9, 1.1))]
#: (id, name, level, skill, takes, armor in percent, source, look)
SPLINTS = [("oakheart_splint", "Oakheart Splint", 24, 130, {"plank_oakheart": 1, "cloth_wool": 1}, 7, "d", (.07, 1.1, 1.0)), ("rough_splint", "Rough Splint", 14, 70, {"plank_ashwood": 1, "cloth_linen": 1}, 6, "t", (.08, .9, .8)), ("bound_splint", "Bound Splint", 34, 180, {"plank_silverbark": 1, "cloth_silk": 1}, 9, "d", (.09, 1.0, .9)),
           ("sylvanheart_splint", "Sylvanheart Splint", 60, 340, {"plank_sylvanheart": 1, "cloth_stormweave": 1}, 15, "t", (.35, .9, .9)),
           ("runecloth_splint", "Runecloth Splint", 54, 275, {"plank_duskwood": 1, "cloth_runecloth": 1}, 12, "t", (.76, .9, .8))]
#: (id, name, level, skill, takes, how much health they get up with, source, look)
SALTS = [("smelling_salts", "Smelling Salts", 18, 95, {"salt": 2, "herb_mageroyal": 1, "vial_empty": 1}, 25, "t", (.5, .4, 1.2)), ("strong_salts", "Strong Smelling Salts", 40, 218, {"salt": 3, "herb_khadgar": 1, "vial_leaded": 1}, 35, "d", (.3, .8, 1.15)),
         ("wake_the_dead", "Wake-the-Dead Salts", 58, 298, {"salt": 4, "herb_dreamfoil": 1, "vial_crystal": 1}, 45, "d", (.85, .9, 1.1))]


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    raw = (ROOT / p).read_text(encoding="utf-8")
    (ROOT / p).write_text(json.dumps(d, indent=1 if raw[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    from build_retaliation import _hue
    from entities.consumable import HP_AT, _at
    use, craft, profs, train = load(USE), load(CRAFT), load(PROFS), load(TRAIN)
    mats = load("data/gathering/materials.json")["materials"]
    icons = ROOT / "assets/icons/consumables"
    made, recipes = [], {}

    def add(cid, name, level, skill, takes, src, look, base, **what):
        shut = {"needs_zone": SHUT} if skill > 325 else {}
        gone = [m for m in takes if m not in mats]
        assert not gone, (cid, gone)
        made.append({"consumable_id": "fa_" + cid, "name": name, "effect_value": 0, "effect_duration": 0, "level_multiplier": 0.0, "required_level": level, "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 0,
                     "sell_price": 8 + level * 3, "buff_category": None, **what, **shut})
        step = 5 if skill > 300 else 10
        recipes["fa_" + cid] = {"name": name, "inputs": dict(takes), "skill_required": skill, "skill_range": [skill + (step + 8 if skill < 300 else step) + step * i for i in range(4)], "count": 1, "output": {"kind": "consumable", "consumable_id": "fa_" + cid},
                                "source": {"t": "trainer", "d": "drop"}[src], **shut}
        if look is None or cid in ART or isinstance(look, str):
            if isinstance(look, str):                                   # a tent: its own picture, small
                im = Image.open(ROOT / look).convert("RGBA")
                im = im.crop(im.getbbox())
                im.thumbnail((90, 90), Image.LANCZOS)
                box = Image.new("RGBA", (96, 96))
                box.paste(im, ((96 - im.width) // 2, (96 - im.height) // 2), im)
                box.save(icons / f"fa_{cid}.png")
            else:
                Image.open(icons / f"sv_{ART[cid]}.png").save(icons / f"fa_{cid}.png")
            return
        im = _hue(ROOT / f"assets/icons/{base}.png" if "/" in base else icons / f"{base}.png", *look)
        if what["consumable_type"] == "bandage" and base.startswith("liq_"):          # the cloth's own color: a light one, and a deeper one for the heavy
            rgb = tuple(int(255 * v) for v in colorsys.hsv_to_rgb(look[0], .3 if look[1] < .8 else .62, 1.0))
            im = Image.composite(ImageChops.multiply(im.convert("RGB"), Image.new("RGB", im.size, rgb)).convert("RGBA"), im, im.getchannel("A"))
        im.save(icons / f"fa_{cid}.png")

    for cid, name, level, skill, takes, share, clears, words, src, look in BANDAGES:
        heals = int(round(_at(HP_AT, level) * share / 3.0)) * 3
        cloth = ART.get(cid, "").rsplit("_", 1)[0]
        clears = clears or CLEARS.get(cloth)
        does = DOES.get(cloth)
        extra = f" It gives {does[2]} while it's working." if does else f" It gives back {MANA[cloth]}% of their mana too." if cloth in MANA else ""
        more = {**({"grants": {does[0]: does[1]}} if does else {}), **({"mana_pct": MANA[cloth]} if cloth in MANA else {})}
        ends = {"bleed": "stops any bleeding", "poison": "draws out any poison", "burn": "puts out any burning", "disease": "clears any disease"}
        also = f" It {', and it '.join(ends[c] for c in clears)}." if clears else ""
        add(cid, name, level, skill, takes, src, look, "tail_x29_poultice_30" if clears and share == DRESSING else "liq_seep_washed_bandage", consumable_type="bandage", effect_value=heals, **more, **({"cleanse": clears} if clears else {}),
            description=f"{words + ' ' if words else ''}Heals {heals} over 3 turns, or all at once outside a fight.{also}{extra} Whoever you put it on can't be bandaged again for 15 turns.")
    for cid, name, level, skill, takes, share, src, look in KITS:
        heals = int(round(_at(HP_AT, level) * share / 3.0)) * 3
        add(cid, name, level, skill, takes, src, look, "collection/col_satchel_reagents", consumable_type="bandage", effect_value=heals, whole_party=True,
            description=f"There's enough in it for the whole party: {heals} health each over 3 turns, or all at once outside a fight. Nobody who's had some can be bandaged again for 15 turns.")
    for cid, name, level, skill, takes, good, src, look in TENTS:
        add(cid, name, level, skill, takes, src, look, "", consumable_type="tent", effect_value=good, picture=look, sell_price=0, stack_limit=1,
            description="Yours to keep. Pitch it anywhere outdoors: everybody's back to full health and mana, and anybody who's down gets up. Under level 60 you wake rested, and at 60 it's 10 Stamina and 10 Spirit for an hour.".replace("10 Stamina and 10 Spirit", f"{good // 5} Stamina and {good // 5} Spirit")
            + " You can camp once every 20 minutes.")
    for cid, name, level, skill, takes, less, src, look in PASTES:
        add(cid, name, level, skill, takes, src, look, "quest_items/qi_clay_jar", consumable_type="status_potion", description=f"Rub it in and you'll feel less of it: you take {less}% less damage for 4 turns.",
            apply_effect={"effect_id": "first_aid_numb", "name": name, "effect_type": "buff", "duration": 4, "stat_mods": {"damage_taken_pct": -less / 100}})
    for cid, name, level, skill, takes, armor, src, look in SPLINTS:
        add(cid, name, level, skill, takes, src, look, "blac_x29_brace_25", consumable_type="status_potion", description=f"You strap it on where it hurts: {armor}% more armor for 5 turns.",
            apply_effect={"effect_id": "first_aid_splint", "name": name, "effect_type": "buff", "duration": 5, "stat_mods": {"armor_pct": armor}})
    for cid, name, level, skill, takes, share, src, look in SALTS:
        add(cid, name, level, skill, takes, src, look, "alch_x29_antivenom_15", consumable_type="revive", effect_value=share, description=f"One sniff, and somebody who's down gets up again with {share}% of their health and mana. It won't work in the middle of a fight.")
    use["bandages"] = [r for r in made if r["consumable_type"] == "bandage"]
    for shelf, kind in (("status_potions", "status_potion"), ("revive_items", "revive"), ("tents", "tent")):
        use[shelf] = [r for r in use.get(shelf, []) if not r["consumable_id"].startswith("fa_")] + [r for r in made if r["consumable_type"] == kind]
    craft["professions"]["first_aid"] = {"recipes": recipes}
    profs["professions"]["first_aid"] = {"kind": "secondary", "name": "Survival", "description": "Tents to rest in, tracks to follow, and bandages for when it goes wrong."}
    for who, trades in train["profession_trainers"].items():
        if isinstance(trades, list) and "alchemy" in trades and "first_aid" not in trades:
            trades.append("first_aid")
    save(USE, use)
    save(CRAFT, craft)
    save(PROFS, profs)
    save(TRAIN, train)
    print(f"Survival: {len(recipes)} recipes, {sum(r['source'] == 'trainer' for r in recipes.values())} of them taught, by {sum('first_aid' in v for v in train['profession_trainers'].values())} trainers")


if __name__ == "__main__":
    main()
