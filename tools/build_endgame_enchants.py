#!/usr/bin/env python3
"""Enchanting's missing pieces: ring and off-hand enchantments, the level-60 shield step, and the weapon procs'
greater ranks.

    PYTHONPATH=. python3 tools/build_endgame_enchants.py

Kyle, 11 Dec 2026: "fill in weak areas. Ring enchanting is fine", "We can build in the cool weapon enchants. Also
off hand enchants we are missing! Like caster off hands (not weapons)", "Even things like 'greater crusader' or
'greater mongoose'".

  RING        a new group: Strength, Agility, Intellect, Spell Power, Healing, Stamina and two hybrids, from the
              Greater tier (38) to the top (60).
  OFF-HAND    a new group for tomes, a caster's off-hand: Intellect, Spirit, Spell Power, Healing, Mana
              Regeneration and Sagacity, from the plain tier (28) up.
  SHIELD 60   the one slot with nothing at 60: Stamina, Blocking and Warding.
  PROCS       a Greater rank at 60 of every weapon proc the game had, plus Mongoose, Lifeward (a healer's) and
              Guardian (a tank's) at 58 with their Greater ranks.

Stat enchantments are worth exactly what tools/qa_enchanting.py's formula says (level x 0.36 x 1.3 x the group's
share, through each stat's cost), so a ring is a small step and a 60 is a step over a 58, as on every other slot.
Formulas are taught by the enchanting trainers. ADDITIVE: merges by id into data/enchanting/enchants.json, its
recipes and data/gathering/materials.json, so it is safe to run twice. world/enchanting.groups_for knows the groups.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT))

NEW_GROUPS = {"ring": ("Ring", 0.20, 1.0), "off_hand": ("Off-Hand", 0.24, 1.0)}
#: tier -> (prefix, level, skill, rod, dust, essence, shard); 6 is the level-60 step (the Horn's disenchant band)
TOP = ("Sovereign", 60, 305, "runed_arcanite_rod", "umbral_dust", "eclipse_essence", "eclipse_shard")
LADDERS = {
    "ring": (["str", "agi", "int", "sp", "heal", "sta", "valor", "wild"], [3, 4, 5, 6]),
    "off_hand": (["int", "spi", "sp", "heal", "mp5", "sagacity"], [2, 3, 4, 5, 6]),
    "shield": (["sta", "block", "warding"], [6]),
}
#: a level-60 formula takes one creature material too (tools/build_mob_materials.py sheet two)
TOP_MOB = {"str": "mob_frost_giant_rime", "agi": "mob_scorchglass_scale", "int": "mob_fading_starglass",
           "sp": "mob_leyline_essence", "heal": "mob_court_pearl_comb", "sta": "mob_winterfall_spirit_bead",
           "spi": "mob_spectral_ink", "mp5": "mob_aether_cell", "block": "mob_dark_iron_rivet",
           "warding": "mob_dark_iron_rivet", "valor": "mob_frost_giant_rime", "wild": "mob_scorchglass_scale",
           "sagacity": "mob_fading_starglass"}
#: the scroll art each family borrows (an existing greater scroll of the same stat)
ICON_FAMILY = {"str": "bracer_str", "agi": "bracer_agi", "int": "bracer_int", "sp": "weapon_sp", "heal": "bracer_heal",
               "sta": "bracer_sta", "spi": "bracer_spi", "mp5": "bracer_mp5", "valor": "bracer_valor",
               "wild": "bracer_wild", "sagacity": "chest_sagacity", "block": "shield_block",
               "warding": "shield_warding"}


def _swing_buff(eid, name, stats, chance=12, icd=3, dur=3, heal=0):
    p = {"trigger": "on_weapon_swing", "chance": chance, "icd": icd,
         "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": dur,
                          "stat_mods": stats, "on_target": False}}
    if heal:
        p["heal_flat"] = heal
    return p


#: (family, title, tier, skill, inputs beyond the tier's, proc, describe)
PROCS = [
    ("greater_fiery", "Greater Fiery Weapon", 6, 306, {"crystal_emberglass": 3, "mob_cauldron_slag_glass": 2},
     {"trigger": "on_weapon_swing", "chance": 15, "icd": 0, "damage_flat": 110, "school": "fire"},
     "Your attacks have a chance to burn the target for 110 fire damage."),
    ("greater_bladesong", "Greater Bladesong", 6, 308, {"crystal_azure": 3, "mob_leyline_essence": 2},
     {"trigger": "on_weapon_swing", "chance": 15, "icd": 3,
      "apply_effect": {"effect_id": "ench_greater_bladesong", "name": "Greater Bladesong", "effect_type": "buff",
                       "duration": 3, "stat_mods": {"spell_power": 70}, "on_target": False}},
     "Your attacks have a chance to grant 70 spell power for 3 turns."),
    ("greater_spellblade", "Greater Spellblade", 6, 310, {"crystal_arcane": 2, "mob_aether_cell": 2},
     {"trigger": "on_damage_cast", "chance": 15, "icd": 3,
      "apply_effect": {"effect_id": "ench_greater_spellblade", "name": "Greater Spellblade", "effect_type": "buff",
                       "duration": 3, "stat_mods": {"attack_power": 150}, "on_target": False}},
     "Your damaging spells have a chance to grant 150 attack power for 3 turns."),
    ("greater_lifestealing", "Greater Lifestealing", 6, 312, {"crystal_voidglass": 3, "mob_putrid_ichor": 2},
     {"trigger": "on_weapon_swing", "chance": 12, "icd": 0, "damage_flat": 85, "school": "shadow", "heal_flat": 85},
     "Your attacks have a chance to steal 85 health from the target."),
    ("greater_spellsurge", "Greater Spellsurge", 6, 314, {"crystal_tideglass": 3, "mob_meltwater_core": 2},
     {"trigger": "on_cast", "chance": 10, "icd": 3, "grant_resource": {"resource": "mana", "amount": 150}},
     "Your spells have a chance to give you back 150 mana."),
    ("greater_battlemaster", "Greater Battlemaster", 6, 316, {"herb_golden_sansam": 6, "mob_ogre_knucklebone": 2},
     {"trigger": "on_weapon_swing", "chance": 10, "icd": 2, "heal_flat": 150},
     "Your attacks have a chance to heal you for 150."),
    ("mongoose", "Mongoose", 5, 286, {"herb_golden_sansam": 2, "mob_hydra_bile": 1},
     _swing_buff("ench_mongoose", "Lightning Speed", {"agility": 60, "haste": 15}),
     "Your attacks have a chance to grant 60 Agility and 15 Haste Rating for 3 turns."),
    ("lifeward", "Lifeward", 5, 288, {"herb_golden_sansam": 2, "mob_court_pearl_comb": 1},
     {"trigger": "on_heal_cast", "chance": 12, "icd": 3, "smart_heal_pct": 25},
     "Your heals have a chance to send a quarter as much again to your most wounded ally."),
    ("guardian", "Guardian", 5, 289, {"herb_golden_sansam": 2, "mob_dark_iron_rivet": 2},
     {"trigger": "on_damage_taken", "chance": 10, "icd": 4,
      "apply_effect": {"effect_id": "ench_guardian", "name": "Guardian", "effect_type": "buff", "duration": 3,
                       "stat_mods": {"armor_pct": 10}, "on_target": False}},
     "When you're struck, you have a chance to raise your armour by 10% for 3 turns."),
    ("greater_crusader", "Greater Crusader", 6, 318, {"herb_black_lotus": 2, "mob_scarlet_insignia": 2},
     _swing_buff("ench_greater_crusader", "Greater Holy Strength", {"strength": 140}, icd=2, heal=110),
     "Your attacks have a chance to heal you for 110 and grant 140 Strength for 3 turns."),
    ("greater_mongoose", "Greater Mongoose", 6, 320, {"herb_black_lotus": 1, "mob_scorchglass_scale": 2},
     _swing_buff("ench_greater_mongoose", "Greater Lightning Speed", {"agility": 140, "haste": 35}),
     "Your attacks have a chance to grant 140 Agility and 35 Haste Rating for 3 turns."),
    ("greater_lifeward", "Greater Lifeward", 6, 321, {"herb_black_lotus": 1, "mob_court_pearl_comb": 2},
     {"trigger": "on_heal_cast", "chance": 12, "icd": 3, "smart_heal_pct": 40},
     "Your heals have a chance to send 40% as much again to your most wounded ally."),
    ("greater_guardian", "Greater Guardian", 6, 322, {"herb_black_lotus": 1, "mob_frost_giant_rime": 2},
     {"trigger": "on_damage_taken", "chance": 10, "icd": 4,
      "apply_effect": {"effect_id": "ench_greater_guardian", "name": "Greater Guardian", "effect_type": "buff",
                       "duration": 3, "stat_mods": {"armor_pct": 22}, "on_target": False}},
     "When you're struck, you have a chance to raise your armour by 22% for 3 turns."),
]


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


B = None


def main():
    global B
    import build_enchanting as B
    from world import jewelcrafting as J
    costs = J.stat_costs()
    en, rec, mats = load("data/enchanting/enchants.json"), load("data/enchanting/recipes.json"), \
        load("data/gathering/materials.json")
    M = mats["materials"]
    scrolls = {v["icon_id"] for v in M.values() if v.get("material_type") == "enchant_scroll"}
    bad, n = [], 0
    for g, (label, share, _m) in NEW_GROUPS.items():
        en["groups"][g] = {"label": label, "share": share}
    tiers = list(B.TIERS) + [TOP]

    def add(eid, e, inputs, rod, icon, source="trainer"):
        nonlocal n
        en["enchants"][eid] = e
        what = en["groups"][e["group"]]["label"].lower()
        M[eid] = {"name": e["name"], "material_type": "enchant_scroll", "profession": "enchanting",
                  "tier": "endgame" if e["tier"] >= 5 else "early", "stack_limit": 20,
                  "sell_price": 60 * e["level"] * (2 if e["tier"] >= 6 else 1), "icon_id": icon,
                  "description": f"A scroll holding an enchantment for {what if what.endswith('s') else what + 's'}. Read it onto gear with the "
                                 f"Enchant button in your bags."}
        s = e["skill"]
        rec["recipes"]["ench_" + eid[len("enchant_"):]] = {
            "name": e["name"], "inputs": inputs, "skill_required": s, "output": {"kind": "material", "material_id": eid},
            "tool": B.rods_for_tier(min(e["tier"], 5)), "skill_range": [s, s + 5, s + 10, s + 15], "source": source}
        for m in inputs:
            if m not in M:
                bad.append(f"{eid}: unknown material {m}")
        n += 1

    for group, (fams, tier_ids) in LADDERS.items():
        share = en["groups"][group]["share"]
        mat_mult = NEW_GROUPS.get(group, B.GROUPS.get(group, ("", 0, 1.0)))[2]
        for t in tier_ids:
            prefix, level, skill0, rod, dust, ess, shard = tiers[t]
            for i, fam in enumerate(fams):
                fname, weights, vmult, hybrid = B.FAMILIES[fam]
                want = level * 0.36 * 1.3 * share * vmult
                stats = {k: max(1, round(want * w / sum(weights.values()) / costs.get(k, 1.0)))
                         for k, w in weights.items()}
                from world.enchanting import fill_armor          # armour at the enchantment price (8x)
                fill_armor(stats, want)
                title = f"{prefix} {fname}".strip()
                label = en["groups"][group]["label"]
                eid = f"enchant_{group}_{(prefix + '_') if prefix else ''}{B.slug(fname)}".lower()
                e = {"name": f"Enchant {label}: {title}", "title": title, "group": group, "family": fam,
                     "tier": t, "rank": 1, "level": level, "skill": min(325, skill0 + 2 * i + (4 if t < 6 else 0)),
                     "stats": stats, "hybrid": hybrid}
                inputs = {dust: max(1, round((2 + t) * mat_mult)), ess: 1}
                if shard:
                    inputs[shard] = 1
                if t == 6:
                    inputs = {dust: 8, ess: 2, shard: 1, TOP_MOB[fam]: 1}
                icon_base = f"enchant_scroll_{ICON_FAMILY[fam]}"
                icon = next((c for c in (f"{icon_base}_greater", icon_base) if c in scrolls),
                            next((c for c in sorted(scrolls) if c.endswith(f"_{fam}_greater")), None))
                if not icon:
                    bad.append(f"{eid}: no scroll art for {fam}")
                    continue
                # build_enchanting.source_for's rule, so enchanting stays 50-55% trainer-taught: hybrids are found,
                # and the best single-stat formulas at the top are found too (entities/recipe_drops places them)
                found = hybrid or (t == 6 and fam in ("str", "agi", "sp", "heal"))
                add(eid, e, inputs, rod, icon, "drop" if found else "trainer")
    for fam, title, t, skill, extra, proc, words in PROCS:
        prefix, level, _s, rod, dust, ess, shard = tiers[t]
        proc = dict(proc, describe=words)
        e = {"name": f"Enchant Weapon: {title}", "title": title, "group": "weapon", "family": fam, "tier": t,
             "rank": 0, "level": level, "skill": skill, "stats": {}, "proc": proc, "hybrid": False}
        base = fam.replace("greater_", "")
        icon = f"enchant_scroll_weapon_{base}" if f"enchant_scroll_weapon_{base}" in scrolls else \
            {"mongoose": "enchant_scroll_weapon_agi_greater", "lifeward": "enchant_scroll_weapon_heal_greater",
             "guardian": "enchant_scroll_shield_warding_greater"}.get(base, "enchant_scroll_weapon_valor_greater")
        add(f"enchant_weapon_{fam}", e, dict({dust: 8 if t == 6 else 7, ess: 2 if t == 6 else 1, shard: 1}, **extra),
            rod, icon, "drop")                 # procs are all found, as build_enchanting has them
    if bad:
        raise SystemExit("\n".join(bad))
    save("data/enchanting/enchants.json", en)
    save("data/enchanting/recipes.json", rec)
    save("data/gathering/materials.json", mats)
    print(f"{n} enchantments written")


if __name__ == "__main__":
    main()
