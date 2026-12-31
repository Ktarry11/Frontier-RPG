#!/usr/bin/env python3
"""Retaliation, for runecrafters and enchanters. It's safe to run again.

    PYTHONPATH=.:tools python3 tools/build_retaliation.py

Kyle, 30 Dec 2026: "Also we need to add retaliation runes and enchantments for crafting." His rule for runes still goes: "Runes should still be generic. Nothing class specific." So the one key they all use, `retaliation_pct`, is worth
having for anybody who hits back at whoever hit them. It raises a Legionnaire's Retaliation (combat/force.py answer) and every flat strike back (thorns, ripostes, a blocked blow answered: combat/status_effects.py).

  the Rune of Retaliation          four ranks, and the fourth's shut with the rest of Thunvald's crafting
  the Rune of the Flinch           four ranks: being hit can put whoever did it off their swing
  the Capstone Rune of the Grudge  three ranks: a lot more Retaliation, and less of everything else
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
WHAT = "Your Retaliation, and anything else of yours that strikes back at whoever hit you, does {}% more damage"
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
GRUDGE = ("Rune of the Grudge", "retaliation", (190, 50, 50), [({KEY: up / 100, "all_damage": -cost / 100, "rune_grudge": cost / 100}, f"{WHAT.format(up)}, but everything else you do deals {cost}% less.", sk, src)
                                                             for up, cost, sk, src in ((20, 8, 90, "drop"), (35, 13, 212, "trainer"), (50, 20, 292, "drop"))])

ROD = ["runed_copper_rod", "runed_silver_rod", "runed_golden_rod", "runed_truesilver_rod", "runed_arcanite_rod"]
#: (skill, required level, title, the first rod that can do it, what it takes, tier, source by slot)
SCROLL_RANKS = [("minor", 96, 20, "Lesser Retaliation", 1, {"strange_dust": 3, "greater_magic_essence": 1}, 1), ("plain", 190, 40, "Retaliation", 2, {"vision_dust": 4, "greater_mystic_essence": 1, "large_glowing_shard": 1}, 3),
                ("major", 288, 55, "Major Retaliation", 4, {"illusion_dust": 5, "greater_eternal_essence": 2, "large_brilliant_shard": 1}, 5), ("storm", 337, 60, "Stormborn Retaliation", 4, {"umbral_dust": 10, GLASS: 1, HERB: 5}, 7)]
#: the slot: (how much of it, by rank, the scroll's picture, trainer or found by rank)
SCROLL_SLOTS = {"chest": ((2, 3, 4, 6), "enchant_scroll_chest_sta_greater", "tdtd"), "gloves": ((1, 2, 3, 5), "enchant_scroll_gloves_agi_greater", "dtdt"), "shield": ((1, 2, 3, 5), "enchant_scroll_shield_block_greater", "tddt")}


def _back(n, chance, icd, name):
    return {"trigger": "on_damage_taken", "chance": chance, "icd": icd, "damage_flat": n, "school": "physical",
            "describe": f"When you're hit, there's a {chance}% chance to strike back for {n} damage. Can't happen again for {icd} turns."}


BLADES = [("enchant_weapon_payback", "Payback", 247, 45, 3, {"dream_dust": 6, "greater_nether_essence": 2, "large_radiant_shard": 1}, 5, _back(70, 20, 2, "Payback"), "trainer"),
          ("enchant_weapon_greater_payback", "Greater Payback", 303, 60, 4, {"illusion_dust": 10, "greater_eternal_essence": 3, "nexus_crystal": 1}, 6, _back(120, 20, 2, "Greater Payback"), "drop"),
          ("enchant_weapon_and_one_back", "And One Back", 345, 60, 4, {"umbral_dust": 14, GLASS: 2, HERB: 6}, 7, _back(210, 20, 2, "And One Back"), "trainer")]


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
            rune(f"rune_{fam}_{i + 1}", fam, RANKS[i][0].format(name), i + 1, eff, procs, words, skill, src, RANKS[i], role, f"rune_{base}_{min(i + 1, 3)}", color)
    name, base, color, ranks = GRUDGE
    for i, (eff, words, skill, src) in enumerate(ranks):
        rune(f"capstone_grudge_{i + 1}", "grudge", CAPS[i][0].format(name), i + 1, eff, [], words, skill, src, CAPS[i], None, "capstone_anvil_" + str(i + 1), color)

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
    for p, d in ((RUNES, runes), (RUNE_REC, rrec), (MATS, mats), (ENCH, ench), (ENCH_REC, erec)):
        save(p, d)
    print(f"{n} recipes for Retaliation")


if __name__ == "__main__":
    main()
