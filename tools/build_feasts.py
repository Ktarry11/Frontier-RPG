#!/usr/bin/env python3
"""A feast or a keg for the whole party at every level (Kyle, 31 Dec 2026: "we need cooking feasts that buff whole party", "And "kegs" that'd do same with drinks"). Safe to run again.

    PYTHONPATH=.:tools python3 tools/build_feasts.py

There were 15 party meals and drinks and the first came at level 32. This adds two feasts and two kegs at each of nine levels from 10 to 58. One use feeds everybody (entities/consumable.py, "party": true), and the table or the keg stands beside you on
the map until you leave (world/camp.lay). A feast's buff and a keg's stack, the way a meal's and a drink's do.

THE NUMBERS. Each stat is about 60% of what a meal or drink for one person gives at that skill, because there's one in it for everybody: damage and healing on the first of each pair, and Stamina or Spirit on the other. It costs about what three ordinary dishes do.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
CON, REC = ROOT / "data/consumables/consumable_types.json", ROOT / "data/crafting/recipes.json"
STEPS = [(10, 45), (16, 80), (22, 115), (28, 150), (34, 185), (40, 215), (46, 245), (52, 272), (58, 296)]
MEATS = ["meat_lean", "meat_lean", "meat_thick", "meat_rich", "meat_rich", "meat_prime", "meat_marbled", "meat_aged", "meat_select"]
SIDES = ["cook_flour", "cook_roots", "cook_stock", "cook_mushroom", "cook_cheese", "cook_roots", "cook_ale", "cook_honey", "cook_spice"]
#: (name, its line, the table on the map)
FEASTS = [("Campfire Supper", "One big pan, and everybody brings a fork.", "caverns/cv_picnic"), ("Roadside Cookout", "You can smell it from the next bend.", "caverns/cv_picnic"), ("Hunter's Table", "Whatever was caught today, and plenty of it.", "caverns/cv_feast_table"),
          ("Caravan Dinner", "The drivers eat first. That's the rule.", "caverns/cv_feast_table"), ("Harvest Supper", "There's always too much, and that's the idea.", "fp_feast_table"), ("Warband Dinner", "It's loud, it's hot, and nobody's saved you a seat.", "fp_feast_table"),
          ("Tavern Spread", "Everything on the board, and two of the pies.", "fp_feast_table"), ("Victory Dinner", "It's best after the fight. It's not bad before it.", "ab_banquet_table"), ("Champion's Banquet", "The good plates are out.", "ab_banquet_table")]
HEARTY = [("Farmhand's Breakfast", "sta", "Eggs, bread and more eggs."), ("Fisher's Chowder Pot", "spi", "It's thick enough to stand a spoon in."), ("Barracks Stew Pot", "sta", "It's been on since Tuesday, and it's better for it."), ("Herbalist's Table", "spi", "Green things, mostly. They're good for you."),
          ("Miner's Lunch", "sta", "It's heavy, and so's the work."), ("Sunday Soup Pot", "spi", "There's enough for seconds."), ("Iron Kettle Supper", "sta", "It takes two people to lift."), ("Scholar's Dinner", "spi", "It's easy to eat with a book open."), ("Fortress Banquet", "sta", "You could sit out a siege on this.")]
ALES = [("Keg of Small Ale", "It's weak, so have two."), ("Keg of Brown Ale", "It's the one that everybody can agree on."), ("Keg of Amber Ale", "It's the color of a good afternoon."), ("Keg of Red Ale", "It's got a bite to it."), ("Keg of Strong Ale", "Sit down first."), ("Keg of Black Ale", "You can't see the bottom of the mug."),
        ("Keg of Old Ale", "It was put down before the war, whichever one you mean."), ("Keg of Winter Ale", "It's spiced, and it's warm all the way down."), ("Keg of Champion's Ale", "They only tap one of these a year.")]
OTHERS = [("Keg of Barley Stout", "sta", "It's practically bread."), ("Barrel of Apple Cider", "spi", "It's sharp and cold, and it wakes you up."), ("Keg of Oat Stout", "sta", "It's as thick as porridge."), ("Barrel of Pear Cider", "spi", "It's sweeter than it looks."), ("Keg of Smoked Stout", "sta", "It tastes of the fire, in a good way."),
          ("Barrel of Clover Mead", "spi", "It hums a bit when you lean on it."), ("Keg of Iron Stout", "sta", "It leaves a ring on the table."), ("Barrel of Spiced Mead", "spi", "It's gone straight to your head, and your head likes it."), ("Keg of Mountain Stout", "sta", "It was carried down by hand.")]
KEGS = ["th_barrel_and_mug", "ip_barrel_stack", "ip_keg_rack"]


def picture(stem):
    return next(str(p.relative_to(ROOT)) for d in ("assets/props", "assets/tiles") for p in sorted((ROOT / d).rglob(f"{stem.split('/')[-1]}.png")))


def main():
    from entities.consumable import bonus_text
    import pygame
    con, rec = json.loads(CON.read_text(encoding="utf-8")), json.loads(REC.read_text(encoding="utf-8"))
    con["feasts"], con["kegs"] = [], []
    book = rec["professions"]["cooking"]["recipes"]
    for k in [k for k in book if k.startswith("feast_")]:
        del book[k]
    taken = {c["name"] for v in con.values() if isinstance(v, list) for c in v}
    made = 0
    for i, (level, skill) in enumerate(STEPS):
        ap, ale = 5 + .125 * skill, 4 + .078 * skill                # one person's Attack Power from a meal, and from a drink
        sta, spi = 4 + .06 * skill, 4 + .055 * skill
        plate = [(FEASTS[i][0], FEASTS[i][1], {"attack_power": ap * .6, "spell_power": ap * .45, "healing_power": ap * .85}, FEASTS[i][2], "meal", 0),
                 (HEARTY[i][0], HEARTY[i][2], {"stamina": sta * .85, "hp5": sta * .3} if HEARTY[i][1] == "sta" else {"spirit": spi * .85, "mp5": spi * .3}, FEASTS[i][2], "meal", 1),
                 (ALES[i][0], ALES[i][1], {"attack_power": ale * .6, "spell_power": ale * .5, "healing_power": ale}, KEGS[i % 3], "drink", 0),
                 (OTHERS[i][0], OTHERS[i][2], {"stamina": sta * .6, "hp5": sta * .2} if OTHERS[i][1] == "sta" else {"spirit": spi * .6, "mp5": spi * .25}, KEGS[(i + 1) % 3], "drink", 1)]
        for name, line, stats, art, kind, second in plate:
            assert name not in taken, name
            cid = "feast_" + name.lower().replace("'", "").replace(" ", "_")
            stats = {k: max(1, round(v)) for k, v in stats.items()}
            secs, total = (20 + i * 2, [450, 580, 740, 900, 1100, 1300, 1550, 1850, 2200][i])
            what = "health" if kind == "meal" else "mana"
            row = {"consumable_id": cid, "name": name, "consumable_type": kind,
                   "description": f"{line} Restores {what} over {secs} seconds while you rest, and leaves you {'well fed' if kind == 'meal' else 'refreshed'} ({bonus_text(stats)}) for 30 minutes. Shared with the whole party.",
                   "effect_value": total, "effect_duration": secs, "level_multiplier": 0.0, "required_level": level, "cooldown_seconds": 2, "stack_limit": 20, "vendor_price": 0, "sell_price": 12 + skill, "_source": "31 Dec 2026, tools/build_feasts.py",
                   "buff_category": "food" if kind == "meal" else "drink", "stat_bonuses": stats, "party": True, "picture": picture(art)}
            con["feasts" if kind == "meal" else "kegs"].append(row)
            need = {MEATS[i]: 5 if not second else 4, SIDES[(i + second * 3) % 9]: 3, "salt": 1} if kind == "meal" else {"cook_ale" if not second or "Stout" in name else "cook_honey" if "Mead" in name else "cook_fruit": 4, "cook_water": 2, "cook_spice" if i > 3 else "cook_flour": 1}
            if kind == "drink" and i:                                     # from skill 75 up something in it has to be picked (tools/qa_cooking_vendor_gate.py)
                need[("herb_mageroyal", "herb_bruiseweed", "herb_kingsblood", "herb_wild_steelbloom", "herb_goldthorn", "herb_firebloom", "herb_sungrass", "herb_golden_sansam")[i - 1]] = 2
            taught = (i + second + (kind == "drink")) % 2 == 0
            at = skill + (4 if second else 0) + (2 if kind == "drink" else 0)
            book[cid] = {"name": name, "inputs": need, "skill_required": min(300, at), "output": {"kind": "consumable", "consumable_id": cid}, "count": 1, "skill_range": [at + 15, at + 35, at + 55, at + 75], "source": "trainer" if taught else "drop"}
            pygame.display.init() if not pygame.display.get_init() else None
            im = pygame.image.load(str(ROOT / picture(art)))
            im = im.subsurface(im.get_bounding_rect())
            k = 62 / max(im.get_size())
            im = pygame.transform.smoothscale(im.convert_alpha() if pygame.display.get_surface() else im, (max(1, int(im.get_width() * k)), max(1, int(im.get_height() * k))))
            box = pygame.Surface((64, 64), pygame.SRCALPHA)
            box.blit(im, im.get_rect(center=(32, 32)))
            out = ROOT / f"assets/icons/consumables/{cid}.png"
            shade = pygame.Color(0)
            shade.hsva = ((30 + i * 40 + second * 180) % 360, 38, 100, 100)
            box.fill((*tuple(shade)[:3], 255), special_flags=pygame.BLEND_RGBA_MULT)       # the wood and the food keep their own colors
            pygame.image.save(box, str(out))
            made += 1
    CON.write_text(json.dumps(con, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    REC.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{made} feasts and kegs")


if __name__ == "__main__":
    main()
