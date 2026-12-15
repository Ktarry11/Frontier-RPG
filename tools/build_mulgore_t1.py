#!/usr/bin/env python3
"""Mulgore's T1 crafting tier (docs/mulgore_t1_tier_plan.md): Mulgore's own materials, where they come from, and the
trainer recipes that turn them into something a crafter can use. Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_t1.py

Kyle, 7 Dec 2026: "mulgore's T1 crafting should use the heroic stuff and maybe add another 2 new tiers", "have T1
stuff more unique to mulgore, i liked the old T1M sheet", "and gems as well from prospecting....also enchanting", and
"no it wont go past 325 in T1". So:
  * Mulgore's monsters and nodes give the heroic two rungs of each ladder (entities/material_tiers.LEVEL60_TOP) AND
    Mulgore's own material on top (entities/material_tiers.MULGORE_POOLS for drops; node_pools.json for nodes);
  * Mulgore's own sit at skill 315 to 325, above the heroic rungs and inside Master's cap of 325, so no new rank;
  * the higher staged rungs (Abyssal Velvet, Phoenix and the rest) are left alone, the backup for later raids.

Writes:
  * the materials (data/gathering/materials.json): Umbrite Ore and Bar, four herbs (their sprites were already
    drawn), Gloamhide, Mournweave Cloth and Bolt, Bloodbark and its Plank, three Eclipse gems and the Bloodmoon
    Diamond (prismatic: meta sockets aren't on yet, world/jewelcrafting.META_ENABLED), the four enchanting
    materials, and the Warped Kodo Flank. Art is Kyle's T1M sheet, sliced into assets/gathering_nodes/;
  * where they come from: node pools on Mulgore's five open maps, gems from Umbrite veins (gem_drops.json),
    disenchanting item level 66 and up (world/enchanting.T1_BAND, read from enchants.json "disenchant_t1");
  * the trainer recipes: smelting Umbrite, the Mournweave bolt, the Bloodbark plank, prospecting Umbrite, and the gem
    cuts. The Horn's own recipes are tools/build_unbroken_horn.py's.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sk(a):
    return [a, a + 10, a + 20, a + 30]


#: id -> material. Skill 315 to 325: above the heroic rungs (310, 320), inside Master's 325.
MATERIALS = {
    "ore_umbrite": {"name": "Umbrite Ore", "material_type": "ore", "profession": "mining", "tier": "endgame",
                    "skill_range": sk(320), "sell_price": 520, "stack_limit": 20, "icon_id": "umbrite",
                    "description": "Near-black violet ore with crimson glints in the veins. It only grows where the "
                                   "eclipse has been longest, and Mulgore's had it for three years."},
    "bar_umbrite": {"name": "Umbrite Bar", "material_type": "bar", "profession": "mining", "tier": "endgame",
                    "skill_range": sk(320), "sell_price": 1250, "stack_limit": 20, "icon_id": "umbrite",
                    "description": "Smelted Umbrite, dark as the eclipse and twice as stubborn on the anvil."},
    "herb_bloodthistle": {"name": "Bloodthistle", "material_type": "herb", "profession": "herbalism",
                          "tier": "endgame", "skill_range": sk(315), "sell_price": 420, "stack_limit": 20,
                          "icon_id": "bloodthistle",
                          "description": "A thistle with red sap that grows thickest where the dead have walked."},
    "herb_nightcap": {"name": "Nightcap", "material_type": "herb", "profession": "herbalism", "tier": "endgame",
                      "skill_range": sk(318), "sell_price": 460, "stack_limit": 20, "icon_id": "nightcap",
                      "description": "A pale mushroom that only opens in the eclipse's half-light."},
    "herb_wraithbloom": {"name": "Wraithbloom", "material_type": "herb", "profession": "herbalism",
                         "tier": "endgame", "skill_range": sk(322), "sell_price": 520, "stack_limit": 20,
                         "icon_id": "wraithbloom",
                         "description": "A grey flower that turns to face anyone who walks past it."},
    "herb_voidpetal": {"name": "Voidpetal", "material_type": "herb", "profession": "herbalism", "tier": "endgame",
                       "skill_range": sk(325), "sell_price": 900, "stack_limit": 20, "icon_id": "voidpetal",
                       "description": "Rare. Its petals are darker than the shadow it sits in."},
    "leather_gloamhide": {"name": "Gloamhide", "material_type": "leather", "profession": "leatherworking",
                          "tier": "endgame", "skill_range": sk(322), "sell_price": 560, "stack_limit": 20,
                          "icon_id": "leather_gloamhide",
                          "description": "Dark grey-violet hide with crimson veins, skinned from Mulgore's warped "
                                         "beasts."},
    "cloth_mournweave": {"name": "Mournweave Cloth", "material_type": "cloth", "profession": "tailoring",
                         "tier": "endgame", "skill_range": sk(322), "sell_price": 560, "stack_limit": 20,
                         "icon_id": "cloth_mournweave",
                         "description": "Rough dark cloth threaded with dull red, taken from the risen and the "
                                        "warped of Mulgore."},
    "bolt_mournweave": {"name": "Bolt of Mournweave", "material_type": "bolt", "profession": "tailoring",
                        "tier": "endgame", "skill_range": sk(322), "sell_price": 1300, "stack_limit": 20,
                        "icon_id": "bolt_mournweave",
                        "description": "Mournweave woven into a tight bolt, ready for tailoring."},
    "wood_bloodbark": {"name": "Bloodbark Log", "material_type": "wood", "profession": "woodcutting",
                       "tier": "endgame", "skill_range": sk(322), "sell_price": 500, "stack_limit": 20,
                       "icon_id": "bloodbark_tree",
                       "description": "Dark red wood that weeps sap when it's cut, and keeps weeping."},
    "plank_bloodbark": {"name": "Bloodbark Plank", "material_type": "plank", "profession": "woodcutting",
                        "tier": "endgame", "skill_range": sk(322), "sell_price": 1050, "stack_limit": 20,
                        "icon_id": "plank_bloodbark", "description": "Cut and squared Bloodbark."},
    "gem_eclipse_garnet": {"name": "Eclipse Garnet", "material_type": "gem", "profession": "mining",
                           "tier": "endgame", "skill_range": sk(322), "sell_price": 3900, "stack_limit": 20,
                           "icon_id": "eclipse_garnet",
                           "description": "Deep red with a dark core, like the sun during the eclipse. Found in "
                                          "Umbrite veins."},
    "gem_gloam_sapphire": {"name": "Gloam Sapphire", "material_type": "gem", "profession": "mining",
                           "tier": "endgame", "skill_range": sk(322), "sell_price": 3900, "stack_limit": 20,
                           "icon_id": "gloam_sapphire",
                           "description": "Blue going to violet, and lit from somewhere inside. Found in Umbrite "
                                          "veins."},
    "gem_sunscar_topaz": {"name": "Sunscar Topaz", "material_type": "gem", "profession": "mining",
                          "tier": "endgame", "skill_range": sk(322), "sell_price": 3900, "stack_limit": 20,
                          "icon_id": "sunscar_topaz",
                          "description": "Amber gold with a dark scar through it. Found in Umbrite veins."},
    "gem_bloodmoon_diamond": {"name": "Bloodmoon Diamond", "material_type": "gem", "profession": "mining",
                              "tier": "endgame", "skill_range": sk(325), "sell_price": 9000, "stack_limit": 20,
                              "icon_id": "bloodmoon_diamond",
                              "description": "Rare. A clear diamond with a crimson heart that beats very slowly. "
                                             "Found in Umbrite veins."},
    "umbral_dust": {"name": "Umbral Dust", "material_type": "enchant_mat", "profession": "enchanting",
                    "tier": "endgame", "sell_price": 900, "stack_limit": 20, "icon_id": "umbral_dust",
                    "description": "Disenchanted from gear of item level 66 and up. Enchanters use it."},
    "eclipse_essence": {"name": "Eclipse Essence", "material_type": "enchant_mat", "profession": "enchanting",
                        "tier": "endgame", "sell_price": 2200, "stack_limit": 20, "icon_id": "eclipse_essence",
                        "description": "Disenchanted from weapons of item level 66 and up."},
    "eclipse_shard": {"name": "Eclipse Shard", "material_type": "enchant_mat", "profession": "enchanting",
                      "tier": "endgame", "sell_price": 4800, "stack_limit": 20, "icon_id": "eclipse_shard",
                      "description": "Disenchanted from blue gear of item level 66 and up."},
    "eclipse_crystal": {"name": "Eclipse Crystal", "material_type": "enchant_mat", "profession": "enchanting",
                        "tier": "endgame", "sell_price": 16000, "stack_limit": 20, "icon_id": "eclipse_crystal",
                        "description": "Disenchanted from epic gear of item level 66 and up. Rare."},
    "meat_warped_kodo_flank": {"name": "Warped Kodo Flank", "material_type": "meat", "profession": "cooking",
                               "tier": "endgame", "sell_price": 300, "stack_limit": 20,
                               "icon_id": "meat_warped_kodo_flank",
                               "description": "A heavy flank off one of Mulgore's beasts. Cooked long enough, it's "
                                              "the best meat in Kalimdor, and Kauth won't say how long that is."},
}

#: where Mulgore's nodes grow: the heroic two of ore and wood, Umbrite and Bloodbark, and the four herbs
NODE_TABLE = {"ore_frostforged_silver": 2, "ore_sylvanite": 2, "ore_umbrite": 3,
              "wood_voidwood_tree": 2, "wood_dreamwillow": 2, "wood_bloodbark": 3,
              "herb_bloodthistle": 4, "herb_nightcap": 3, "herb_wraithbloom": 3, "herb_voidpetal": 1}
NODE_ZONES = {"the_quillboar_ground": 34, "narache": 30, "bloodhoof_approach": 26, "western_mulgore": 36,
              "the_fallen_bluff_approach": 32}

#: Umbrite veins: (gem, chance a swing) - one gem at most a swing, the way every vein works
#: (0.038, not 0.04: the four came to a gem on 12.4% of swings, over the 12% every other vein keeps under)
GEM_DROPS = {"ore_umbrite": [["gem_eclipse_garnet", 0.038], ["gem_gloam_sapphire", 0.038],
                             ["gem_sunscar_topaz", 0.038], ["gem_bloodmoon_diamond", 0.01]]}

#: raw gem -> (colour, [(cut name, stats)]). A shade over the level 60 cuts (11 of a stat), as T1 should be.
CUTS = {
    "gem_eclipse_garnet": ("red", [("Bold", {"strength": 13}), ("Delicate", {"agility": 13}),
                                   ("Runed", {"spell_power": 20}), ("Teardrop", {"healing_power": 27}),
                                   ("Bright", {"attack_power": 27})]),
    "gem_gloam_sapphire": ("blue", [("Solid", {"stamina": 13}), ("Sparkling", {"spirit": 13}),
                                    ("Lustrous", {"mp5": 5})]),
    "gem_sunscar_topaz": ("yellow", [("Brilliant", {"intellect": 13}), ("Smooth", {"crit_chance_physical": 13}),
                                     ("Gleaming", {"crit_chance_spell": 13}), ("Rigid", {"hit_rating": 13}),
                                     ("Thick", {"defense_rating": 17}), ("Quick", {"haste": 11})]),
    "gem_bloodmoon_diamond": ("prismatic", [("Prismatic", {"stamina": 4, "strength": 4, "agility": 4,
                                                          "intellect": 4, "spirit": 4})]),
}
STAT_NAME = {"strength": "Strength", "agility": "Agility", "spell_power": "Spell Power",
             "healing_power": "Healing Power", "attack_power": "Attack Power", "stamina": "Stamina",
             "spirit": "Spirit", "mp5": "Mana per 5", "intellect": "Intellect",
             "crit_chance_physical": "Critical Strike Rating", "crit_chance_spell": "Spell Critical Rating",
             "hit_rating": "Hit Rating", "defense_rating": "Defense Rating", "haste": "Haste Rating"}

#: item level 66 and up disenchants into Mulgore's: world/enchanting reads this
DISENCHANT_T1 = {"min_item_level": 66, "dust": "umbral_dust", "dust_count": [2, 4], "essence": "eclipse_essence",
                 "essence_count": [1, 2], "shard": "eclipse_shard", "crystal": "eclipse_crystal", "skill": 300}


def build():
    mats = load("data/gathering/materials.json")
    M = mats["materials"]
    for mid, rec in MATERIALS.items():
        M[mid] = dict(rec)
    gems = load("data/jewelcrafting/gems.json")
    jc = load("data/jewelcrafting/recipes.json")
    R = jc["recipes"]
    for raw, (colour, cuts) in CUTS.items():
        rawname = MATERIALS[raw]["name"]
        gems["raw_gems"][raw] = {"color": colour, "quality": "rare" if colour == "prismatic" else "uncommon",
                                 "level": 60, "tier": 71, "ore": "ore_umbrite", "skill": 322}
        for cut, stats in cuts:
            tail = raw.replace("gem_", "")
            cid = f"cut_{cut.lower()}_{tail}"
            name = rawname if colour == "prismatic" else f"{cut} {rawname}"
            gems["cut_gems"][cid] = {"name": name, "color": colour,
                                     "quality": "rare" if colour == "prismatic" else "uncommon", "level": 60,
                                     "tier": 71, "stats": stats, "raw": raw, "cut": cut}
            txt = ", ".join(f"+{v} {STAT_NAME.get(k, k)}" for k, v in stats.items())
            fits = "any" if colour == "prismatic" else f"a {colour}"
            M[cid] = {"name": name, "material_type": "cut_gem", "profession": "jewelcrafting", "tier": "endgame",
                      "description": f"A cut {colour} gem: {txt}. Fits {fits} socket.", "stack_limit": 20,
                      "sell_price": 5800 if colour != "prismatic" else 12000, "icon_id": MATERIALS[raw]["icon_id"],
                      "skill_range": sk(322)}
            R[f"jc_cut_{cut.lower()}_{tail}"] = {
                "name": name, "inputs": {raw: 1}, "skill_required": 325 if colour == "prismatic" else 318,
                "output": {"kind": "material", "material_id": cid}, "tool": "jewelers_kit",
                "skill_range": [318, 322, 325, 330], "source": "trainer"}
    R["jc_prospect_umbrite"] = {"name": "Prospect Umbrite Ore", "inputs": {"ore_umbrite": 5}, "skill_required": 320,
                                "output": {"kind": "prospect", "ore": "ore_umbrite"}, "tool": "jewelers_kit",
                                "skill_range": [320, 325, 330, 335], "source": "trainer"}
    gd = load("data/gathering/gem_drops.json")
    gd["drops"].update(GEM_DROPS)
    sm = load("data/gathering/smelting_recipes.json")
    book = sm.get("recipes", sm)
    book["bar_umbrite"] = {"inputs": {"ore_umbrite": 1}, "output": "bar_umbrite", "skill_required": 320}
    cr = load("data/crafting/recipes.json")
    P = cr["professions"]
    P["tailoring"]["recipes"]["t1_tail_bolt_mournweave"] = {
        "name": "Bolt of Mournweave", "inputs": {"cloth_mournweave": 3}, "skill_required": 318,
        "skill_range": [318, 322, 325, 330], "source": "trainer",
        "output": {"kind": "material", "material_id": "bolt_mournweave"}}
    P["woodcutting"]["recipes"]["plank_bloodbark"] = {
        "name": "Bloodbark Plank", "inputs": {"wood_bloodbark": 1}, "skill_required": 318,
        "skill_range": [318, 322, 325, 330], "source": "trainer",
        "output": {"kind": "material", "material_id": "plank_bloodbark"}}
    pools = load("data/gathering/node_pools.json")
    for zk, slots in NODE_ZONES.items():
        pools["zones"][zk] = {"slots": slots, "active_percent": 0.5, "table": dict(NODE_TABLE)}
    en = load("data/enchanting/enchants.json")
    en["disenchant_t1"] = dict(DISENCHANT_T1)
    for p, d in (("data/gathering/materials.json", mats), ("data/jewelcrafting/gems.json", gems),
                 ("data/jewelcrafting/recipes.json", jc), ("data/gathering/gem_drops.json", gd),
                 ("data/gathering/smelting_recipes.json", sm), ("data/crafting/recipes.json", cr),
                 ("data/gathering/node_pools.json", pools), ("data/enchanting/enchants.json", en)):
        save(p, d)
    ncut = sum(len(c) for _col, c in CUTS.values())
    print(f"Mulgore T1: {len(MATERIALS)} materials, {ncut} cuts, nodes on {len(NODE_ZONES)} maps")


if __name__ == "__main__":
    sys.exit(build())
