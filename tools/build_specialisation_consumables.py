#!/usr/bin/env python3
"""Crafting specialisations, stage 2b: exclusives for the six specialisations that make consumables, materials and
gems (idempotent; everything it writes is keyed "spc_").

    PYTHONPATH=. python3 tools/build_specialisation_consumables.py

Kyle, 2 Dec 2026: "some exclusive recipies" (the gear specialisations' are tools/build_specialisation_recipes.py).
Each new thing is written out here by hand: its name, what it does and what it's made from. Each one is the best of
its kind at its level, a step above the general recipe it grew out of (the BASE: its recipe's materials plus one more
of the dearest, its icon, its shape in the data). RUN AFTER tools/build_jewelcrafting.py, which rewrites gems.json.

  ELIXIR MASTER   two-stat elixirs a general alchemist can't make, and three flasks at 60
  POTION MASTER   concentrated healing and mana potions, two panaceas that clear two schools at once, and a
                  chromatic protection potion
  TRANSMUTER      transmutes: dark iron to truesilver, thorium to ashen steel, arcanite at twice the yield,
                  elementium, opal to skyglass diamond, dreamfoil to icecap, and black lotus at 60
  GEM CUTTER      Flawless cuts: the same stone cut better (about 30% more), from level 54 stones
  GOBLIN          heavier bombs, rockets and charges, each a school's worth, the last two stagger
  GNOMISH         gadgets: three that strap on for half an hour, three that put a turn-long effect on you (which
                  Gnomish Engineering's own perk stretches by a turn)

Sources (Kyle: "most of it is from open world"): three in ten from the specialisation's trainer, the rest world drops
and vendors.
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

TAG = "2 Dec 2026 specialisation exclusives (tools/build_specialisation_consumables.py)"
CONS = ROOT / "data/consumables/consumable_types.json"
RECIPES = ROOT / "data/crafting/recipes.json"
JC_RECIPES = ROOT / "data/jewelcrafting/recipes.json"
GEMS = ROOT / "data/jewelcrafting/gems.json"
MATS = ROOT / "data/gathering/materials.json"
CICONS = ROOT / "assets/icons/consumables"
GICONS = ROOT / "assets/gathering_nodes/gems"


def skill_of(level):
    return 320 if level >= 60 else max(225, 5 * level - 5)


SOURCES = ["trainer", "drop", "vendor", "drop", "vendor", "trainer", "drop", "vendor", "drop", "trainer"]

# (new id, name, base consumable, category list, level, changes, description)
CONSUMABLES = {
    "elixir_master": [
        ("spc_elixir_striking_serpent", "Elixir of the Striking Serpent", "alch_x16_grace_45", "elixirs", 48,
         {"stat_bonuses": {"agility": 24, "crit_chance_physical": 12}},
         "Quick as a snake-killer: +24 Agility and +12 Crit Rating for 1 hour. Battle elixir."),
        ("spc_elixir_giants", "Elixir of Giants", "alch_x16_might_45", "elixirs", 48,
         {"stat_bonuses": {"strength": 24, "stamina": 10}},
         "You feel a head taller: +24 Strength and +10 Stamina for 1 hour. Battle elixir."),
        ("spc_elixir_arcane_mind", "Elixir of the Arcane Mind", "alch_x16_sorcery_50", "elixirs", 52,
         {"stat_bonuses": {"spell_power": 46, "intellect": 8}},
         "The world goes sharp at the edges: +46 Spell Power and +8 Intellect for 1 hour. Battle elixir."),
        ("spc_elixir_sages", "Elixir of the Sages", "alch_x16_calm_50", "elixirs", 52,
         {"stat_bonuses": {"intellect": 22, "spirit": 22}},
         "Clear and calm: +22 Intellect and +22 Spirit for 1 hour. Guardian elixir."),
        ("spc_elixir_stonewall", "Elixir of the Stonewall", "alch_x16_vigor_55", "elixirs", 55,
         {"stat_bonuses": {"stamina": 32, "defense_rating": 12}},
         "Your skin goes grey and hard: +32 Stamina and +12 Defense Rating for 1 hour. Guardian elixir."),
        ("spc_flask_distilled_might", "Flask of Distilled Might", "flask_x16_giant", "elixirs", 60,
         {"stat_bonuses": {"strength": 50, "stamina": 20}},
         "+50 Strength and +20 Stamina for 2 hours, and it lasts through death. Flask (guardian)."),
        ("spc_flask_starlight", "Flask of Starlight", "flask_x16_power", "elixirs", 60,
         {"stat_bonuses": {"spell_power": 80, "intellect": 10}},
         "+80 Spell Power and +10 Intellect for 2 hours, and it lasts through death. Flask (guardian)."),
        ("spc_flask_lifebloom", "Flask of Lifebloom", "flask_x16_restoration", "elixirs", 60,
         {"stat_bonuses": {"healing_power": 170, "spirit": 15}},
         "+170 Healing Power and +15 Spirit for 2 hours, and it lasts through death. Flask (guardian)."),
    ],
    "potion_master": [
        ("spc_potion_concentrated_healing", "Concentrated Healing Potion", "healing_potion_sansam",
         "health_potions", 50, {"effect_value": 1500}, "Restores 1500 health, more as you level. Thick and red."),
        ("spc_potion_concentrated_mana", "Concentrated Mana Potion", "mana_potion_dreamfoil", "mana_potions", 50,
         {"effect_value": 1500}, "Restores 1500 mana, more as you level. It fizzes on the tongue."),
        ("spc_potion_masters_healing", "Master's Healing Potion", "healing_potion_lotus_heart", "health_potions",
         58, {"effect_value": 1750}, "Restores 1750 health, more as you level. The best a potion can do."),
        ("spc_potion_masters_mana", "Master's Mana Potion", "mana_potion_lotus_heart", "mana_potions", 58,
         {"effect_value": 1750}, "Restores 1750 mana, more as you level. The best a potion can do."),
        ("spc_cure_panacea", "Panacea", "alch_x29_antivenom_45", "cures", 48,
         {"cleanse": ["poison", "disease"]},
         "Clears every poison and every disease from whoever drinks it. Tastes of nothing at all."),
        ("spc_cure_greater_panacea", "Greater Panacea", "alch_x29_antivenom_58", "cures", 58,
         {"cleanse": ["poison", "disease", "curse"]},
         "Clears every poison, disease and curse from whoever drinks it."),
        ("spc_potion_chromatic_protection", "Chromatic Protection Potion", "alch_x16_fire_protection_55",
         "elixirs", 56, {"stat_bonuses": {"fire_resistance": 30, "frost_resistance": 30, "nature_resistance": 30,
                                          "shadow_resistance": 30, "arcane_resistance": 30}},
         "+30 to every resistance for 1 hour. Guardian elixir."),
    ],
    "goblin": [
        ("spc_bomb_goblin_sapper", "Goblin Sapper Charge", "bomb_truesilver", "explosives", 46,
         {"effect_value": 470, "damage_school": "fire"},
         "A box of powder with a very short fuse. Hits every enemy for 470 fire damage (more as you level). "
         "Uses your turn."),
        ("spc_bomb_goblin_cryo", "Goblin Cryo-Bomb", "bomb_x16_frost_54", "explosives", 50,
         {"effect_value": 500, "damage_school": "frost"},
         "It's cold, then it's very cold. Hits every enemy for 500 frost damage (more as you level). Uses your "
         "turn."),
        ("spc_bomb_goblin_rocket", "Goblin Rocket Barrage", "bomb_x16_fire_54", "explosives", 54,
         {"effect_value": 540, "damage_school": "fire"},
         "Six rockets, roughly pointed. Hits every enemy for 540 fire damage (more as you level). Uses your turn."),
        ("spc_bomb_goblin_shock", "Goblin Shock Canister", "bomb_x16_thunder_54", "explosives", 56,
         {"effect_value": 560, "damage_school": "nature"},
         "Lightning in a can. Hits every enemy for 560 nature damage (more as you level). Uses your turn."),
        ("spc_bomb_goblin_mega", "Goblin Mega-Charge", "bomb_dark_iron", "explosives", 58,
         {"effect_value": 600, "damage_school": "fire"},
         "Far too much powder. Hits every enemy for 600 fire damage (more as you level) and staggers them for 1 "
         "turn. Uses your turn."),
        ("spc_bomb_goblin_demolition", "Goblin Demolition Charge", "bomb_arcanite", "explosives", 60,
         {"effect_value": 650, "damage_school": "fire",
          "apply_effect_targets": {"effect_id": "spc_demolition_stagger", "name": "Staggered", "effect_type": "debuff",
                                   "duration": 1, "is_stun": True}},
         "It brings down walls, and whatever's standing near them. Hits every enemy for 650 fire damage (more as "
         "you level) and staggers them for 1 turn. Uses your turn."),
    ],
    "gnomish": [
        ("spc_gadget_battle_goggles", "Gnomish Battle Goggles", "device_x16_visor_42", "gadgets", 48,
         {"stat_bonuses": {"hit_rating": 22, "crit_chance_physical": 22}, "effect_duration": 1800},
         "Strap them on: +22 Hit Rating and +22 Crit Rating for 30 minutes. Gadget (one at a time)."),
        ("spc_gadget_mind_amplifier", "Gnomish Mind Amplifier", "device_x16_focuser_42", "gadgets", 52,
         {"stat_bonuses": {"spell_power": 40, "crit_chance_spell": 18}, "effect_duration": 1800},
         "A brass halo with a hum: +40 Spell Power and +18 Spell Crit Rating for 30 minutes. Gadget (one at a "
         "time)."),
        ("spc_gadget_aegis_plating", "Gnomish Aegis Plating", "device_x16_plating_42", "gadgets", 55,
         {"stat_bonuses": {"armor": 320, "stamina": 18}, "effect_duration": 1800},
         "Bolt it on: +320 Armor and +18 Stamina for 30 minutes. Gadget (one at a time)."),
        ("spc_gadget_cloaking_field", "Gnomish Cloaking Field", "device_decoy", "gadgets", 50,
         {"apply_effect": {"effect_id": "spc_cloaking_field", "name": "Cloaking Field", "effect_type": "buff",
                           "duration": 2, "stat_mods": {"dodge_rating": 60}}},
         "You flicker in and out: +60 Dodge Rating for 2 turns."),
        ("spc_gadget_shield_projector", "Gnomish Shield Projector", "device_decoy", "gadgets", 54,
         {"apply_effect": {"effect_id": "spc_shield_projector", "name": "Projected Shield", "effect_type": "buff",
                           "duration": 2, "stat_mods": {"damage_taken_pct": -0.35}}},
         "A shimmering wall springs up in front of you: you take 35% less damage for 2 turns."),
        ("spc_gadget_overclock", "Gnomish Overclocker", "device_x16_ticker_42", "gadgets", 58,
         {"apply_effect": {"effect_id": "spc_overclock", "name": "Overclocked", "effect_type": "buff",
                           "duration": 3, "stat_mods": {"haste": 80}}},
         "Everything runs a bit too fast, including you: +80 Haste for 3 turns."),
    ],
}

# (recipe id, name, level, inputs, output material id, count)
TRANSMUTES = [
    ("spc_transmute_truesilver", "Transmute: Dark Iron to Truesilver", 47,
     {"bar_dark_iron": 2, "herb_sungrass": 1, "vial_crystal": 1}, "bar_truesilver", 1),
    ("spc_transmute_ashen_steel", "Transmute: Thorium to Ashen Steel", 52,
     {"bar_thorium": 2, "herb_golden_sansam": 1, "vial_crystal": 1}, "bar_ashen_steel", 1),
    ("spc_transmute_opal_diamond", "Transmute: Opal to Skyglass Diamond", 52,
     {"gem_large_opal": 2, "vial_crystal": 1}, "gem_azure_diamond", 1),
    ("spc_transmute_arcanite_refined", "Transmute: Refined Arcanite", 56,
     {"bar_thorium": 2, "crystal_arcane": 1, "vial_crystal": 1}, "bar_arcanite", 2),
    ("spc_transmute_icecap", "Transmute: Dreamfoil to Icecap", 57,
     {"herb_dreamfoil": 3, "vial_crystal": 1}, "herb_icecap", 1),
    ("spc_transmute_elementium", "Transmute: Elementium", 60,
     {"bar_arcanite": 1, "bar_thorium": 2, "crystal_arcane": 1, "vial_crystal": 1}, "bar_elementium", 1),
    ("spc_transmute_black_lotus", "Transmute: Black Lotus", 60,
     {"herb_golden_sansam": 4, "herb_dreamfoil": 2, "crystal_arcane": 1, "vial_crystal": 1}, "herb_black_lotus", 1),
]

#: Gem Cutter: Flawless cuts of these (a level 54+ stone), about 30% more than the general cut
FLAWLESS = ["cut_potent_cinder_agate", "cut_inscribed_cinder_agate", "cut_glinting_cinder_agate",
            "cut_luminous_cinder_agate", "cut_prismatic_elementium_prism", "cut_prismatic_prismatic_shard"]
FLAWLESS_MULT = 1.3


def main():
    from build_jewelcrafting import skill_range
    cons = json.loads(CONS.read_text(encoding="utf-8"))
    rdoc = json.loads(RECIPES.read_text(encoding="utf-8"))
    jdoc = json.loads(JC_RECIPES.read_text(encoding="utf-8"))
    gdoc = json.loads(GEMS.read_text(encoding="utf-8"))
    mdoc = json.loads(MATS.read_text(encoding="utf-8"))
    profs = rdoc["professions"]
    bad = []

    # clean the last run
    for cat, lst in cons.items():
        if isinstance(lst, list):
            cons[cat] = [x for x in lst if not str(x.get("consumable_id", "")).startswith("spc_")]
    for p in profs.values():
        for rid in [r for r in p.get("recipes", {}) if r.startswith("spc_")]:
            del p["recipes"][rid]
    for rid in [r for r in jdoc["recipes"] if r.startswith("spc_")]:
        del jdoc["recipes"][rid]
    for k in [k for k in gdoc["cut_gems"] if k.startswith("cut_spc_")]:
        del gdoc["cut_gems"][k]
    for k in [k for k in mdoc["materials"] if k.startswith("cut_spc_")]:
        del mdoc["materials"][k]

    index = {x["consumable_id"]: x for lst in cons.values() if isinstance(lst, list) for x in lst}
    makes = {}                                   # consumable id -> (trade, recipe) that makes it
    for trade, p in profs.items():
        for rid, r in p.get("recipes", {}).items():
            cid = (r.get("output") or {}).get("consumable_id")
            if cid:
                makes.setdefault(cid, (trade, r))
    names = {x["name"] for x in index.values()}
    counts = {}

    # ---- consumables
    trade_of = {"elixir_master": "alchemy", "potion_master": "alchemy", "goblin": "engineering",
                "gnomish": "engineering"}
    for sid, rows in CONSUMABLES.items():
        trade = trade_of[sid]
        for k, (cid, name, base_id, cat, L, changes, desc) in enumerate(rows):
            base = index.get(base_id)
            if base is None:
                bad.append(f"{sid}: base {base_id} doesn't exist")
                continue
            if name in names:
                bad.append(f"{sid}: {name} is already a name")
                continue
            item = {k2: v for k2, v in base.items() if not k2.startswith("_")}
            item.update(json.loads(json.dumps(changes)))
            if "apply_effect" in changes:
                # a turn-long gadget, not a strap-on: none of its base's half-hour buff
                item.pop("stat_bonuses", None)
                item["effect_duration"] = 0
                item["buff_category"] = None
            item.update(consumable_id=cid, name=name, description=desc, required_level=L, _source=TAG)
            item["sell_price"] = int(round(base.get("sell_price", 0) * 1.4))
            item.pop("vendor_price", None)
            item["vendor_price"] = 0
            cons[cat].append(item)
            names.add(name)
            src_icon = CICONS / f"{base_id}.png"
            if src_icon.exists():
                shutil.copyfile(src_icon, CICONS / f"{cid}.png")
            else:
                bad.append(f"{name}: no icon at {src_icon.name} to copy")
            how = makes.get(base_id)
            if how is None or how[0] != trade:
                bad.append(f"{name}: nothing in {trade} makes {base_id}, so no materials to start from")
                continue
            inputs = {m: n for m, n in how[1]["inputs"].items() if not m.startswith("mob_")}
            dear = max(inputs, key=lambda m: (mdoc["materials"].get(m, {}).get("skill_range") or [0])[0])
            inputs[dear] += 1
            sk = skill_of(L)
            rec = {"name": name, "inputs": inputs, "skill_required": sk, "skill_range": skill_range(sk),
                   "output": {"kind": "consumable", "consumable_id": cid}, "source": SOURCES[k % len(SOURCES)],
                   "specialisation": sid, "_source": TAG}
            if how[1].get("count"):
                rec["count"] = how[1]["count"]
            profs[trade]["recipes"][cid] = rec
            counts[sid] = counts.get(sid, 0) + 1

    # ---- transmutes
    for k, (rid, name, L, inputs, out_id, n) in enumerate(TRANSMUTES):
        for m in inputs:
            if m not in mdoc["materials"]:
                bad.append(f"{name}: needs {m}, which doesn't exist")
        if out_id not in mdoc["materials"]:
            bad.append(f"{name}: makes {out_id}, which doesn't exist")
        sk = skill_of(L)
        rec = {"name": name, "inputs": dict(inputs), "skill_required": sk, "skill_range": skill_range(sk),
               "output": {"kind": "material", "material_id": out_id}, "source": SOURCES[k % len(SOURCES)],
               "specialisation": "transmuter", "_source": TAG}
        if n > 1:
            rec["count"] = n
        profs["alchemy"]["recipes"][rid] = rec
        counts["transmuter"] = counts.get("transmuter", 0) + 1

    # ---- Flawless cuts
    from world.jewelcrafting import stat_text
    for k, base_id in enumerate(FLAWLESS):
        base = gdoc["cut_gems"].get(base_id)
        bmat = mdoc["materials"].get(base_id)
        brec = next(((rid, r) for rid, r in jdoc["recipes"].items()
                     if (r.get("output") or {}).get("material_id") == base_id), None)
        if not base or not bmat or not brec:
            bad.append(f"Gem Cutter: no {base_id} (cut, material or recipe)")
            continue
        cid = "cut_spc_flawless_" + base_id[len("cut_"):]
        name = f"Flawless {base['name']}"
        stats = {s: max(v + 1, int(round(v * FLAWLESS_MULT))) for s, v in base["stats"].items()}
        gdoc["cut_gems"][cid] = dict(base, name=name, stats=stats, quality="rare", cut=f"Flawless {base['cut']}")
        mdoc["materials"][cid] = dict(bmat, name=name, icon_id=bmat.get("icon_id", base_id),
                                      sell_price=int(round(bmat.get("sell_price", 0) * 1.5)),
                                      description=bmat["description"].split(":")[0] + ": " + stat_text(stats)
                                      + "." + (bmat["description"].split(".")[-2] + "." if bmat["description"].count(".") > 1 else ""))
        r0 = brec[1]
        inputs = dict(r0["inputs"])
        raw = next(iter(inputs))
        inputs[raw] += 1                              # a flawless cut wastes more of the stone
        sk = max(skill_of(base.get("level", 54)), r0.get("skill_required", 0) + 15)
        rec = {"name": name, "inputs": inputs, "skill_required": sk, "skill_range": skill_range(sk),
               "output": {"kind": "material", "material_id": cid}, "source": SOURCES[k % len(SOURCES)],
               "specialisation": "gem_cutter", "_source": TAG}
        if r0.get("tool"):
            rec["tool"] = r0["tool"]
        jdoc["recipes"]["spc_" + cid] = rec
        counts["gem_cutter"] = counts.get("gem_cutter", 0) + 1

    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  -", b)
    print(f"{sum(counts.values())} exclusives: {counts}")
    CONS.write_text(json.dumps(cons, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    RECIPES.write_text(json.dumps(rdoc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    JC_RECIPES.write_text(json.dumps(jdoc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    GEMS.write_text(json.dumps(gdoc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    MATS.write_text(json.dumps(mdoc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
