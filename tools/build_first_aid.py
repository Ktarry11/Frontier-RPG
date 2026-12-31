#!/usr/bin/env python3
"""First Aid: a third trade that costs nobody a slot, beside Cooking and Fishing. It's safe to run again.

    PYTHONPATH=.:tools python3 tools/build_first_aid.py

Kyle, 30 Dec 2026: "So if you have extra then I guess we can work on expanding things like cooking, fishing, and".

Cloth goes in, and bandages come out. A bandage works over three turns, so it's more healing than a potion and it's slower, and it's off the potion's wait: you can use both. Nobody can have another one for six turns. Out of a fight it all
works at once. The dressings stop bleeding or draw poison as well, a splint is worth armor, and smelling salts get somebody who's down back on their feet once the fight's over (entities/consumable.py).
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
#: (id, name, level, skill, takes, armor in percent, source, look)
SPLINTS = [("rough_splint", "Rough Splint", 14, 70, {"plank_ashwood": 1, "cloth_linen": 1}, 6, "t", (.08, .9, .8)), ("bound_splint", "Bound Splint", 34, 180, {"plank_silverbark": 1, "cloth_silk": 1}, 9, "d", (.09, 1.0, .9)),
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
        im = _hue(icons / f"{base}.png", *look)
        if what["consumable_type"] == "bandage" and base.startswith("liq_"):          # the cloth's own color: a light one, and a deeper one for the heavy
            rgb = tuple(int(255 * v) for v in colorsys.hsv_to_rgb(look[0], .3 if look[1] < .8 else .62, 1.0))
            im = Image.composite(ImageChops.multiply(im.convert("RGB"), Image.new("RGB", im.size, rgb)).convert("RGBA"), im, im.getchannel("A"))
        im.save(icons / f"fa_{cid}.png")

    for cid, name, level, skill, takes, share, clears, words, src, look in BANDAGES:
        heals = int(round(_at(HP_AT, level) * share / 3.0)) * 3
        also = {None: "", ("bleed",): " It stops any bleeding.", ("poison",): " It draws out any poison.", ("bleed", "poison"): " It stops any bleeding, and it draws out any poison."}[tuple(clears) if clears else None]
        add(cid, name, level, skill, takes, src, look, "tail_x29_poultice_30" if clears and share == DRESSING else "liq_seep_washed_bandage", consumable_type="bandage", effect_value=heals, **({"cleanse": clears} if clears else {}),
            description=f"{words + ' ' if words else ''}Heals {heals} over 3 turns, or all at once outside a fight.{also} Nobody can be bandaged again for 6 turns.")
    for cid, name, level, skill, takes, armor, src, look in SPLINTS:
        add(cid, name, level, skill, takes, src, look, "blac_x29_brace_25", consumable_type="status_potion", description=f"You strap it on where it hurts: {armor}% more armor for 5 turns.",
            apply_effect={"effect_id": "first_aid_splint", "name": name, "effect_type": "buff", "duration": 5, "stat_mods": {"armor_pct": armor}})
    for cid, name, level, skill, takes, share, src, look in SALTS:
        add(cid, name, level, skill, takes, src, look, "alch_x29_antivenom_15", consumable_type="revive", effect_value=share, description=f"One sniff, and somebody who's down gets up again with {share}% of their health and mana. It won't work in the middle of a fight.")
    use["bandages"] = [r for r in made if r["consumable_type"] == "bandage"]
    for shelf, kind in (("status_potions", "status_potion"), ("revive_items", "revive")):
        use[shelf] = [r for r in use[shelf] if not r["consumable_id"].startswith("fa_")] + [r for r in made if r["consumable_type"] == kind]
    craft["professions"]["first_aid"] = {"recipes": recipes}
    profs["professions"]["first_aid"] = {"kind": "secondary", "name": "First Aid", "description": "Turn cloth into bandages, and get your friends back on their feet."}
    for who, trades in train["profession_trainers"].items():
        if isinstance(trades, list) and "alchemy" in trades and "first_aid" not in trades:
            trades.append("first_aid")
    save(USE, use)
    save(CRAFT, craft)
    save(PROFS, profs)
    save(TRAIN, train)
    print(f"First Aid: {len(recipes)} recipes, {sum(r['source'] == 'trainer' for r in recipes.values())} of them taught, by {sum('first_aid' in v for v in train['profession_trainers'].values())} trainers")


if __name__ == "__main__":
    main()
