#!/usr/bin/env python3
"""The Underforge's crafting patterns. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_underforge_patterns.py
    then: PYTHONPATH=. python3 tools/build_crafted_sets.py; PYTHONPATH=. python3 tools/build_recipe_finds.py

Kyle, 13 Dec 2026: "And crafting recipes too! Don't skimp out bro", and his standing rule that the raid drops "a few
bonus patterns crafters can learn" (7 Dec 2026). Every boss carries one (Kaedris too), found the way the leviathans'
raid patterns are (world/recipe_finds: a share of kills, and now and then the auction house). Each is an epic at item
level 72, the level the leviathans' raid patterns sit at, made with the raid's own Storm-Forged Ingot and the sky's
own top materials, all of which can be had (world/crafting_sources): sylvanite bars, chronoweave, chimera leather,
Stormoak and glacier sapphires. Six trades, each piece a different
slot and role, and none in a slot a boss here already drops for the same role:

  Skarnvald      blacksmithing   plate legs, tank
  Vey'thrar      tailoring       cloth head, healer
  the Sentinel   blacksmithing   plate hands, strength
  Calyx          tailoring       cloth legs, caster
  Corvane        leatherworking  leather chest, agility
  Kaedris        leatherworking  mail shoulders, hunter
  Ilvane         engineering     a gun
  Thrundvar      woodworking     a caster's staff (general spell power: no single-school pieces, Kyle 11 Dec 2026)
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_sea_recipes as SR  # noqa: E402
import build_sea_patterns as SP  # noqa: E402

A, W = "armor", "weapon"
EPIC = 72
SKILL = 325  # the T1 skill cap (Kyle, 14 Dec 2026: "325 is cap for T1")

#: the raid's material, a crafting reagent from now on (the trash drops it, tools/build_underforge_loot.MATERIAL)
INGOT = {"name": "Storm-Forged Ingot", "material_type": "mob_reagent", "profession": "trade_goods",
         "tier": "endgame", "stack_limit": 20, "sell_price": 1400, "icon_id": "storm_forged_ingot", "source": "raid",
         "description": "A bar of the First House's storm-steel, still faintly charged. It hums against your palm like "
                        "a bee in a closed hand."}

#: (id, trade, name, slot, kind, type, identity, boss, flavour)
PATTERNS = [
    ("uf_gate_thane_legplates", "blacksmithing", "Gate-Thane's Granite Legplates", "legs", A, "plate", "tank",
     "Skarnvald, the Gate-Thane",
     "Storm-steel faced with granite from the gate. They're heavy, and they mean you aren't moving."),
    ("uf_verse_woven_hood", "tailoring", "Verse-Woven Skald's Hood", "head", A, "cloth", "high_healer",
     "Skald-Chief Vey'thrar",
     "Stormweave stitched with the skalds' verses in storm-thread. The hurt hear the words, even if you don't."),
    ("uf_sentinel_gauntlets", "blacksmithing", "Sentinel-Forged Gauntlets", "hands", A, "plate", "strength_crit",
     "The Foundry Sentinel",
     "Made to the Sentinel's own pattern, finger for finger. The knuckles are the heaviest part."),
    ("uf_crucible_glass_leggings", "tailoring", "Crucible-Glass Leggings", "legs", A, "cloth", "haste_caster",
     "Calyx, the Living Crucible",
     "Stormweave run through the melt and drawn out as glass thread. They ripple like the pour when you walk."),
    ("uf_graft_grown_jerkin", "leatherworking", "Graft-Grown Jerkin", "chest", A, "leather", "rogue_crit",
     "Corvane the Grafted",
     "Leather with a lattice of storm-steel grown through it the way the crystal grew through the smiths. It "
     "doesn't move on its own. Probably."),
    ("uf_mirrorscale_spaulders", "leatherworking", "Mirrorscale Spaulders", "shoulder", A, "mail", "hunter_crit",
     "Lancer Prime Kaedris",
     "Scales polished to a mirror and riveted in rows. Whatever's aiming at you sees itself first."),
    ("uf_rivet_cannon", "engineering", "Ilvane's Rivet-Cannon", "ranged", W, "gun", "marksman",
     "Forgemaster Ilvane Ostra",
     "Built from her notes, which assume you know what you're doing. The recoil assumes you don't."),
    ("uf_conduit_staff", "woodworking", "Stormoak Conduit Staff", "main_hand", W, "staff", "caster",
     "Thrundvar, the Engine That Hungers",
     "Stormoak bound with a length of the Engine's conduit. It crackles in your hands, and it's glad of you."),
]

INPUTS = {
    "blacksmithing": {"bar_sylvanite": 14, "storm_forged_ingot": 6, "gem_glacier_sapphire": 2},
    "tailoring": {"bolt_chronoweave": 12, "storm_forged_ingot": 4, "gem_glacier_sapphire": 2},
    "leatherworking": {"leather_chimera": 8, "leather_leviathan_scale": 6, "storm_forged_ingot": 5},
    "engineering": {"bar_sylvanite": 8, "part_pressure_valve": 4, "storm_forged_ingot": 6, "gem_glacier_sapphire": 2},
    "woodworking": {"plank_stormoak": 14, "storm_forged_ingot": 5, "gem_glacier_sapphire": 2},
}


def main():
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    C.PICKER = Picker()
    bad, docs = [], {}
    picks = SR.load("data/items/crafted_icons.json")
    mats_doc = SR.load("data/gathering/materials.json")
    mats_doc["materials"]["storm_forged_ingot"] = dict(INGOT)
    known = set(mats_doc["materials"])
    creatures = set(SR.load("data/creatures/creatures.json")["creatures"])
    for (rid, trade, name, slot, kind, typ, ident, boss, flav) in PATTERNS:
        if boss not in creatures:
            bad.append(f"{rid}: no creature {boss}")
        if ident not in C.IDENTITIES:
            bad.append(f"{rid}: no identity {ident}")
            continue
        inputs = {m: max(1, round(n * SP.SHARE.get(slot, 0.8))) for m, n in INPUTS[trade].items()}
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        SP.author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, EPIC, "epic", flav, inputs, SKILL,
                  boss)
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "data/items/crafted_icons.json").write_text(json.dumps(picks, indent=2, ensure_ascii=False) + "\n",
                                                        encoding="utf-8")
    (ROOT / "data/gathering/materials.json").write_text(json.dumps(mats_doc, indent=2, ensure_ascii=False) + "\n",
                                                        encoding="utf-8")
    print(f"{len(PATTERNS)} Underforge patterns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
