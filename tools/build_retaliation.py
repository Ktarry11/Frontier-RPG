#!/usr/bin/env python3
"""Retaliation, for runecrafters and enchanters. It's safe to run again.

    PYTHONPATH=.:tools python3 tools/build_retaliation.py

Kyle, 30 Dec 2026: "Also we need to add retaliation runes and enchantments for crafting", and then "And potions or gems?" His rule for runes still goes: "Runes should still be generic. Nothing class specific." So the one key they all use, `retaliation_pct`, is worth
having for anybody who hits back at whoever hit them. It raises a Legionnaire's Retaliation (combat/force.py answer) and every flat strike back (thorns, ripostes, a blocked blow answered: combat/status_effects.py).

  the Rune of Retaliation          four ranks, and the fourth's shut with the rest of Thunvald's crafting
  the Rune of the Flinch           four ranks: being hit can put whoever did it off their swing
  the Capstone Rune of the Grudge  three ranks: a lot more Retaliation, and less of everything else
  gems                             a red cut (Spiteful) and a purple one (Grudging), for the stones that are big enough to carry it
  elixirs, a flask and two potions, for alchemists
  scrolls                          chest, gloves and shield in four ranks each, and three for a weapon that hits back by itself

An enchantment that isn't a stat has `effects` and `says` in data/enchanting/enchants.json (world/enchanting.py).
"""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
RUNES, RUNE_REC, MATS = "data/runecrafting/runes.json", "data/runecrafting/recipes.json", "data/gathering/materials.json"
ENCH, ENCH_REC = "data/enchanting/enchants.json", "data/enchanting/recipes.json"
KEY = "retaliation_pct"
WHAT = "Your Retaliation and any other strike back do {}% more damage"
GLASS, HERB, SHUT = "gem_stormglass", "herb_starpetal_bloom", "Skarhavn"

#: rank: (what it's called, required level, what it's made of, sell price, tier)
RANKS = [("Lesser {}", 20, {"rune_ink_strange": 1, "lesser_astral_essence": 1}, 400, "early"), ("{}", 40, {"rune_ink_vision": 1, "greater_mystic_essence": 2, "small_radiant_shard": 1}, 1000, "early"),
         ("Greater {}", 55, {"rune_ink_illusion": 1, "greater_eternal_essence": 3, "large_brilliant_shard": 1}, 1800, "early"),
         ("Storm-Cut {}", 60, {"rune_ink_illusion": 2, "greater_eternal_essence": 5, "nexus_crystal": 1, GLASS: 1, HERB: 4}, 2600, "endgame")]
CAPS = [("Lesser Capstone {}", 25, {"rune_ink_soul": 2, "greater_astral_essence": 2, "large_glimmering_shard": 1}, 1500, "early"), ("Capstone {}", 45, {"rune_ink_dream": 2, "greater_nether_essence": 3, "large_radiant_shard": 1}, 2700, "early"),
        ("Greater Capstone {}", 60, {"rune_ink_illusion": 2, "greater_eternal_essence": 4, "nexus_crystal": 1}, 3600, "early")]


def _flinch(n):
    say = f"When you're hit, there's a 20% chance to make whoever hit you deal {n}% less damage for 2 turns."
    return [{"trigger": "on_damage_taken", "chance": 20, "icd": 3, "describe": say + " Can't happen again for 3 turns.",
             "apply_effect": {"effect_id": "rune_flinch", "name": "Flinching", "effect_type": "debuff", "duration": 2, "stat_mods": {"damage_dealt_pct": -n}, "on_target": True}}], say


#: family: (name, role, the picture it's tinted from, the tint, [(effects, procs, words, skill, source)])
FAMILIES = {
    "retaliation": ("Rune of Retaliation", "tank", "thorns", (232, 120, 60), [({KEY: up / 100, "magic_damage_taken_pct": cost / 100}, [], f"{WHAT.format(up)}. But you take {cost}% more magic damage.", sk, src)
                                                                             for up, cost, sk, src in ((10, 2, 22, "trainer"), (17, 3, 142, "drop"), (25, 4, 258, "trainer"), (40, 8, 334, "trainer"))]),
    "flinch": ("Rune of the Flinch", "tank", "menace", (150, 190, 120), [({"all_damage": -cost / 100}, _flinch(n)[0], f"{_flinch(n)[1]} But you deal {cost}% less damage.", sk, src)
                                                                        for n, cost, sk, src in ((5, 2, 37, "drop"), (8, 3, 157, "trainer"), (12, 4, 268, "drop"), (18, 8, 343, "drop"))]),
}
GRUDGE = ("Rune of the Grudge", "retaliation", (190, 50, 50), [({KEY: up / 100, "all_damage": -cost / 100, "rune_grudge": cost / 100}, f"{WHAT.format(up)}. But everything else you do deals {cost}% less.", sk, src)
                                                             for up, cost, sk, src in ((20, 8, 90, "drop"), (35, 13, 212, "trainer"), (50, 20, 292, "drop"))])

ROD = ["runed_copper_rod", "runed_silver_rod", "runed_golden_rod", "runed_truesilver_rod", "runed_arcanite_rod"]
#: (skill, required level, title, the first rod that can do it, what it takes, tier, source by slot)
SCROLL_RANKS = [("minor", 96, 20, "Lesser Retaliation", 1, {"strange_dust": 3, "greater_magic_essence": 1}, 1), ("plain", 190, 40, "Retaliation", 2, {"vision_dust": 4, "greater_mystic_essence": 1, "large_glowing_shard": 1}, 3),
                ("major", 288, 55, "Major Retaliation", 4, {"illusion_dust": 5, "greater_eternal_essence": 2, "large_brilliant_shard": 1}, 5), ("storm", 337, 60, "Stormborn Retaliation", 4, {"umbral_dust": 10, GLASS: 1, HERB: 5}, 7)]
#: the slot: (how much of it, by rank, the scroll's picture, trainer or found by rank)
SCROLL_SLOTS = {"chest": ((2, 3, 4, 5), "enchant_scroll_chest_sta_greater", "tdtd"), "gloves": ((1, 2, 3, 4), "enchant_scroll_gloves_agi_greater", "dtdt"), "shield": ((1, 2, 3, 4), "enchant_scroll_shield_block_greater", "tddt")}


def _back(n, chance, icd, name):
    return {"trigger": "on_damage_taken", "chance": chance, "icd": icd, "damage_flat": n, "school": "physical",
            "describe": f"When you're hit, there's a {chance}% chance to strike back for {n} damage. Can't happen again for {icd} turns."}


BLADES = [("enchant_weapon_payback", "Payback", 247, 45, 3, {"dream_dust": 6, "greater_nether_essence": 2, "large_radiant_shard": 1}, 5, _back(70, 20, 2, "Payback"), "trainer"),
          ("enchant_weapon_greater_payback", "Greater Payback", 303, 60, 4, {"illusion_dust": 10, "greater_eternal_essence": 3, "nexus_crystal": 1}, 6, _back(120, 20, 2, "Greater Payback"), "drop"),
          ("enchant_weapon_and_one_back", "And One Back", 345, 60, 4, {"umbral_dust": 14, GLASS: 2, HERB: 6}, 7, _back(210, 20, 2, "And One Back"), "trainer")]


GEMS, GEM_REC, USE, CRAFT = "data/jewelcrafting/gems.json", "data/jewelcrafting/recipes.json", "data/consumables/consumable_types.json", "data/crafting/recipes.json"
PURE, HALF = {"retaliation": 1.0}, {"retaliation": .5, "stamina": .5}
#: (stone, cut, what the budget goes on, where the pattern's from)
CUTS = [("gem_garnet", "Spiteful", PURE, "drop"), ("gem_star_ruby", "Spiteful", PURE, "trainer"), ("gem_eclipse_garnet", "Spiteful", PURE, "trainer"), ("gem_wyrmheart_ruby", "Spiteful", PURE, "trainer"), ("gem_amethyst", "Grudging", HALF, "drop"), ("gem_ebon_spinel", "Grudging", HALF, "trainer")]
#: (kind, id, name, level, skill, what it does, words, takes, source, the bottle and its hue, color and brightness)
BREWS = [("elixirs", "ret_elixir_nettles", "Elixir of Nettles", 22, 122, {"retaliation": 4}, "", {"herb_briarthorn": 2, "herb_bruiseweed": 1, "vial_leaded": 1}, "trainer", ("alch_x16_vigor_20", .24, 1.1, 1.0)),
         ("elixirs", "ret_elixir_hornets", "Elixir of Hornets", 42, 212, {"retaliation": 7}, "", {"herb_goldthorn": 2, "herb_firebloom": 1, "vial_leaded": 1}, "drop", ("alch_x16_vigor_40", .13, 1.2, 1.1)),
         ("elixirs", "ret_elixir_kicked_hive", "Elixir of the Kicked Hive", 58, 288, {"retaliation": 10}, "", {"herb_golden_sansam": 2, "herb_goldthorn": 2, "vial_crystal": 1}, "trainer", ("spc_elixir_stonewall", .09, 1.3, 1.1)),
         ("elixirs", "ret_elixir_slammed_door", "Elixir of the Slammed Door", 60, 336, {"retaliation": 13}, "", {HERB: 3, "herb_goldthorn": 2, "vial_crystal": 1}, "trainer", ("sea_elixir_tides", .02, 1.2, 1.0)),
         ("flask", "ret_flask_last_word", "Flask of the Last Word", 60, 300, {"retaliation": 14, "stamina": 30}, "", {"herb_black_lotus": 1, "herb_golden_sansam": 6, "herb_goldthorn": 6, "vial_crystal": 1}, "drop", ("sea_flask_deep", .99, 1.3, 1.0)),
         ("potion", "ret_potion_backhand", "Bottled Backhand", 35, 176, 25, "It tastes like being slapped.", {"herb_kingsblood": 2, "herb_briarthorn": 2, "vial_leaded": 1}, "trainer", ("sea_potion_sunweed", .05, 1.2, 1.0)),
         ("potion", "ret_potion_try_me", "Bottle of Try Me", 58, 284, 40, "You'll want to be holding something when it kicks in.", {"herb_golden_sansam": 2, "herb_dreamfoil": 1, "vial_crystal": 1}, "drop", ("sea_potion_sunweed", .93, 1.3, 1.0))]


def _hue(src, hue, color, bright):
    """The same picture in another color."""
    import numpy as np
    from PIL import ImageEnhance
    im = Image.open(src).convert("RGBA")
    h = np.asarray(im.convert("RGB").convert("HSV")).copy()
    h[..., 0] = int(hue * 255)
    out = Image.fromarray(h, "HSV").convert("RGB")
    out = ImageEnhance.Brightness(ImageEnhance.Color(out).enhance(color)).enhance(bright)
    out.putalpha(im.getchannel("A"))
    return out


def gems(mats):
    from world import jewelcrafting as J
    g, r = load(GEMS), load(GEM_REC)
    d = ROOT / "assets/gathering_nodes/gems"
    for raw, cut, weights, src in CUTS:
        stone, stem = g["raw_gems"][raw], raw[4:]
        name, cid = f"{cut} {mats['materials'][raw]['name']}", f"cut_{cut.lower()}_{stem}"
        twin = next(v for v in g["cut_gems"].values() if v["raw"] == raw)
        stats = J.stats_for(weights, J.gem_budget(stone["tier"], stone["quality"], cap=None))
        g["cut_gems"][cid] = {**twin, "name": name, "stats": stats, "cut": cut}
        base = f"cut_{twin['cut'].lower()}_{stem}"
        like, rec = mats["materials"][base], next(v for v in r["recipes"].values() if v["output"].get("material_id") == base)
        mats["materials"][cid] = {**like, "name": name, "description": f"{like['description'].split(':')[0]}: {J.stat_text(stats)}.{like['description'].split('.', 1)[1]}", "icon_id": cid}
        skill, step = rec["skill_required"] + 6, rec["skill_range"][1] - rec["skill_range"][0]
        r["recipes"]["jc_" + cid] = {**rec, "name": name, "inputs": {raw: 1}, "skill_required": skill, "output": {"kind": "material", "material_id": cid}, "skill_range": [skill + step * i for i in range(4)], "source": src}
        _hue(next(q for q in (d / f"{base}.png", d / f"{like['icon_id']}.png") if q.exists()), .045 if cut == "Spiteful" else .87, 1.35, .82).save(d / f"{cid}.png")
    save(GEMS, g)
    save(GEM_REC, r)
    return len(CUTS)


def brews():
    from entities.consumable import bonus_text
    use, craft = load(USE), load(CRAFT)
    d = ROOT / "assets/icons/consumables"
    for kind, cid, name, level, skill, does, words, takes, src, (bottle, hue, color, bright) in BREWS:
        shut = {"needs_zone": SHUT} if skill > 325 else {}
        rec = {"consumable_id": cid, "name": name, "effect_value": 0, "effect_duration": 0 if kind == "potion" else 3600 if kind == "flask" else 1800, "level_multiplier": 0.0, "required_level": level, "cooldown_seconds": 5, "stack_limit": 20,
               "vendor_price": 0, "sell_price": 2100 if kind == "flask" else 30 + level * 4, **shut}
        if kind == "potion":
            rec.update(consumable_type="status_potion", buff_category=None, description=f"{words} For 4 turns your Retaliation and any other strike back do {does}% more damage.",
                       apply_effect={"effect_id": cid, "name": name, "effect_type": "buff", "duration": 4, "stat_mods": {"retaliation": does}})
        else:
            rec.update(consumable_type="elixir", buff_category="flask" if kind == "flask" else "battle", stat_bonuses=does,
                       description=f"{bonus_text(does)} for {'1 hour. Flask' if kind == 'flask' else '30 minutes. Battle elixir'}: one at a time.")
        from world.consumable_prices import floor_for
        rec["vendor_price"] = floor_for("status_potions" if kind == "potion" else "elixirs", rec) or 0
        shelf = use["status_potions" if kind == "potion" else "elixirs"]
        shelf[:] = [x for x in shelf if x["consumable_id"] != cid] + [rec]
        step = 5 if skill > 300 else 10
        craft["professions"]["alchemy"]["recipes"]["alch_" + cid] = {"name": name, "inputs": dict(takes), "skill_required": skill, "skill_range": [skill + step * i for i in range(4)], "count": 1, "output": {"kind": "consumable", "consumable_id": cid}, "source": src, **shut}
        _hue(d / f"{bottle}.png", hue, color, bright).save(d / f"{cid}.png")
    save(USE, use)
    save(CRAFT, craft)
    return len(BREWS)


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    raw = (ROOT / p).read_text(encoding="utf-8")
    (ROOT / p).write_text(json.dumps(d, indent=1 if raw[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    from slice_rune_sheets import tint
    runes, rrec, mats, ench, erec = (load(p) for p in (RUNES, RUNE_REC, MATS, ENCH, ENCH_REC))
    n = 0

    def rune(rid, fam, name, rank, eff, procs, words, skill, src, row, role=None, base="thorns", color=(255, 255, 255)):
        nonlocal n
        _nm, level, takes, price, tier = row
        shut = {"needs_zone": SHUT} if skill > 325 else {}
        runes["runes"][rid] = {"name": name, "family": fam, "rank": rank, "capstone": role is None, **({"role": role} if role else {}), "level": level, "effects": eff, "procs": procs, **({} if role else {"capstone_effect": {"kind": "stats"}}), "text": words}
        mats["materials"][rid] = {"name": name, "material_type": "rune", "profession": "runecrafting", "tier": tier, "description": f"{words} {'' if role else 'A Capstone: one per soul. '}Imprint it on a soul (level {level}) from the Soul screen.",
                                  "stack_limit": 5, "sell_price": price, "icon_id": rid, **shut}
        step = 5 if skill > 300 else 10
        rrec["recipes"]["rc_" + rid] = {"name": name, "inputs": dict(takes), "skill_required": skill, "output": {"kind": "material", "material_id": rid}, "count": 1, "skill_range": [skill + step * i for i in range(4)], "source": src, **shut}
        d = ROOT / "assets/gathering_nodes/runes"
        tint(Image.open(d / f"{base}.png").convert("RGBA"), color, 1.0).save(d / f"{rid}.png")
        n += 1

    for fam, (name, role, base, color, ranks) in FAMILIES.items():
        for i, (eff, procs, words, skill, src) in enumerate(ranks):
            rune(f"rune_{fam}_{i + 1}", fam, RANKS[i][0].format(name), i + 1, eff, procs, words, skill, src, RANKS[i], role, f"rune_{base}", color)
    name, base, color, ranks = GRUDGE
    for i, (eff, words, skill, src) in enumerate(ranks):
        rune(f"capstone_grudge_{i + 1}", "grudge", CAPS[i][0].format(name), i + 1, eff, [], words, skill, src, CAPS[i], None, "rune_anvil", color)

    def scroll(eid, group, title, family, tier, rank, level, skill, rod, takes, icon, src, **what):
        nonlocal n
        label = f"Enchant {ench['groups'][group]['label']}: {title}"
        shut = {"needs_zone": SHUT} if skill > 325 else {}
        ench["enchants"][eid] = {"name": label, "title": title, "group": group, "family": family, "tier": tier, "rank": rank, "level": level, "skill": skill, "stats": {}, "hybrid": False, **what}
        where = {"chest": "chest armor", "gloves": "gloves", "shield": "shields", "weapon": "weapons"}[group]
        mats["materials"][eid] = {"name": label, "material_type": "enchant_scroll", "profession": "enchanting", "tier": "endgame" if skill > 300 else "early", "stack_limit": 20, "sell_price": 60 + skill * 8, "icon_id": icon,
                                  "description": f"A scroll holding an enchantment for {where}. Read it onto gear with the Enchant button in your bags.", **shut}
        step = 5 if skill > 300 else 10
        erec["recipes"]["ench_" + eid[8:]] = {"name": label, "inputs": dict(takes), "skill_required": skill, "output": {"kind": "material", "material_id": eid}, "tool": ROD[rod:], "skill_range": [skill + step * i for i in range(4)], "source": src, **shut}
        n += 1

    for k, (group, (sizes, icon, src)) in enumerate(SCROLL_SLOTS.items()):
        for r, (slug, skill, level, title, rod, takes, tier) in enumerate(SCROLL_RANKS):
            scroll(f"enchant_{group}_{title.lower().replace(' ', '_')}", group, title, "retaliation", tier, r, level, skill + 3 * k, rod, takes, icon, {"t": "trainer", "d": "drop"}[src[r]], effects={KEY: sizes[r] / 100}, says=f"+{sizes[r]}% Retaliation damage")
    for r, (eid, title, skill, level, rod, takes, tier, proc, src) in enumerate(BLADES):
        scroll(eid, "weapon", title, "payback", tier, r, level, skill, rod, takes, "enchant_scroll_weapon_str_greater", src, proc=proc)
    n += gems(mats) + brews()
    for p, d in ((RUNES, runes), (RUNE_REC, rrec), (MATS, mats), (ENCH, ench), (ENCH_REC, erec)):
        save(p, d)
    print(f"{n} recipes for Retaliation")


if __name__ == "__main__":
    main()
