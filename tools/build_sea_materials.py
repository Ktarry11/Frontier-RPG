#!/usr/bin/env python3
"""The sea's materials (claude/underwater_zone_brief.md "Materials", the finishing list's step 6, stage 1). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_materials.py

Writes, all from the tables below:
  data/gathering/materials.json          the 39 materials, on Kyle's M1/M2 art (tools/slice_sea_materials.py)
  data/gathering/smelting_recipes.json   the three bars
  data/crafting/recipes.json             the three planks (woodcutting) and the Sea Silk bolt (tailoring)
  data/gathering/node_pools.json         the ten sea maps' nodes, by depth
  data/gathering/gem_drops.json          the pearls, out of the Giant Clam (Kyle, 10 Dec 2026: "Pearls can be a
                                         mining node, yes")
  data/creatures/sea_mob_materials.json  Leviathan Scale, Ambergris and Tide Essence, off creatures by name

Cloth and leather come from entities/material_tiers.SEA_POOLS (Kyle: "Silk from humanoids, yup"; leather from beasts).
Skill climbs with depth: the Shallows and the Kelp 302-310 (above 300, so entities/material_tiers holds every one of them
to level 60), the Coral 315, the Abyss 320-325. Fishing is casting off a ledge into the open blue: each sea map
records its drop (tilemap.sea_drop) and world/gathering_manager.is_water counts it as water, so the pools float out over
the deep.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

SHALLOW, KELP, CORAL, ABYSS = [302, 320, 335, 350], [305, 325, 340, 355], [315, 335, 350, 365], [320, 340, 355, 370]
DEEP = [325, 345, 360, 375]

#: id -> (name, material_type, profession, skill_range, sell_price, icon_id, description)
MATERIALS = {
    # ---- ore and bars (mining, smelting)
    "ore_brinesilver": ("Brinesilver Ore", "ore", "mining", SHALLOW, 340, "brinesilver",
                        "Silver grown into lagoon rock, tarnished green-blue wherever the sea has touched it."),
    "bar_brinesilver": ("Brinesilver Bar", "bar", "mining", SHALLOW, 680, "brinesilver",
                        "Smelted bright, and the sea-green sheen never quite comes out of it."),
    "ore_reefiron": ("Reefiron Ore", "ore", "mining", CORAL, 380, "reefiron",
                     "Red iron that grew through dead coral, branch by branch, like rust with a plan."),
    "bar_reefiron": ("Reefiron Bar", "bar", "mining", CORAL, 760, "reefiron",
                     "Dark iron with a rust-red glow in it. The coral's pattern still shows on the top."),
    "ore_deepfire": ("Deepfire Ore", "ore", "mining", DEEP, 420, "deepfire",
                     "Metal crusted round the mouth of a black smoker, still hot enough to boil the water near it."),
    "bar_deepfire": ("Deepfire Ingot", "bar", "mining", DEEP, 840, "deepfire",
                     "Near-black metal with orange veins that never quite cool."),
    "ore_giant_clam": ("Mother-of-Pearl", "ore", "mining", KELP, 300, "giant_clam",
                       "Pried from a giant clam's shell, rainbow-bright, and now and then there's a pearl with it."),
    "ore_red_coral": ("Red Coral", "ore", "mining", CORAL, 520, "red_coral",
                      "Precious coral, deep red all the way through. Jewelcrafters cut it into cabochons."),
    "ore_abalone": ("Abalone Shell", "ore", "mining", KELP, 360, "abalone",
                    "A heavy shell with a rainbow sheen inside, blue and green and violet, that never shows twice "
                    "the same."),
    "ore_deepglass": ("Deepglass", "ore", "mining", DEEP, 560, "deepglass",
                      "Black volcanic glass from the vents, with a faint blue-green glow trapped inside."),
    # ---- herbs
    "herb_sunweed": ("Sunweed", "herb", "herbalism", SHALLOW, 310, "sunweed",
                     "A golden frond from the shallows, the colour of the light it grew in."),
    "herb_kelpheart": ("Kelpheart", "herb", "herbalism", CORAL, 420, "kelpheart",
                       "The resin core of a giant kelp, warm and amber and smelling of the sea."),
    "herb_darklight_lily": ("Darklight Lily", "herb", "herbalism", DEEP, 520, "darklight_lily",
                            "An anemone-flower from the glow plains. It's still glowing in your bag."),
    # ---- wood and planks (woodcutting)
    "wood_ironkelp_stalk": ("Ironkelp Stalk", "wood", "woodcutting", KELP, 300, "ironkelp_stalk",
                            "A kelp stalk grown as stiff as timber. It takes an axe, not a knife."),
    "plank_ironkelp": ("Ironkelp Plank", "plank", "woodcutting", KELP, 600, "ironkelp_plank",
                       "Olive-bronze wood with a fine lengthwise grain that never warps in water."),
    "wood_staghorn_coral": ("Staghorn Coral", "wood", "woodcutting", CORAL, 360, "staghorn_coral",
                            "Antler-shaped coral, hard and light, cut from the reef in branches."),
    "plank_staghorn": ("Staghorn Timber", "plank", "woodcutting", CORAL, 720, "staghorn_timber",
                       "Coral squared into billets. Light as cork and harder than oak."),
    "wood_black_coral": ("Black Coral", "wood", "woodcutting", DEEP, 420, "black_coral",
                         "Glossy black coral from the deep, with tiny polyps that still glow along it."),
    "plank_black_coral": ("Black Coral Heartwood", "plank", "woodcutting", DEEP, 840, "black_coral_heartwood",
                          "Black heartwood with cyan specks in the grain, the finest wood in the sea."),
    # ---- hides and leather (skinning, leatherworking)
    "leather_reefshark_hide": ("Reefshark Hide", "leather", "leatherworking", SHALLOW, 330, "reefshark_hide",
                               "Rough grey shark skin. Cured, it makes a leather like fine sandpaper."),
    "leather_sharkskin": ("Sharkskin Leather", "leather", "leatherworking", KELP, 660, "sharkskin_leather",
                          "Cured shark skin, smooth one way and rough the other."),
    "leather_stingray_hide": ("Stingray Hide", "leather", "leatherworking", CORAL, 380, "stingray_hide",
                              "Sand-brown stingray skin with blue spots, beaded under the surface."),
    "leather_stingray": ("Stingray Leather", "leather", "leatherworking", CORAL, 760, "stingray_leather",
                         "Tan leather pebbled with tiny pearly beads. It's what the old kings wrapped sword hilts in."),
    "leather_leviathan_scale": ("Leviathan Scale", "leather", "leatherworking", DEEP, 2400, "leviathan_scale",
                                "A scale as wide as a dinner plate, bone-white and frost-blue, off something that "
                                "should never have been killed."),
    # ---- pearls and the jewelcrafter's sea stones
    "gem_lagoon_pearl": ("Lagoon Pearl", "gem", "mining", KELP, 900, "lagoon_pearl",
                         "A flawless white pearl with a soft rainbow lustre. Found in giant clams."),
    "gem_black_lip_pearl": ("Black-lip Pearl", "gem", "mining", CORAL, 1800, "black_lip_pearl",
                            "A dark pearl, peacock green and grey. Found in giant clams, more rarely."),
    "gem_darklight_pearl": ("Darklight Pearl", "gem", "mining", DEEP, 3600, "darklight_pearl",
                            "A deep blue pearl that glows from inside. Found in giant clams, almost never."),
    "gem_red_coral_cabochon": ("Red Coral Cabochon", "gem", "jewelcrafting", CORAL, 1100, "red_coral_cabochon",
                               "Red coral polished into a glossy dome, ready for a setting."),
    "gem_abalone_inlay": ("Abalone Inlay", "gem", "jewelcrafting", KELP, 800, "abalone_inlay",
                          "A flat oval of polished abalone, its rainbow sheen ready to set into silver."),
    "gem_deepglass_lens": ("Deepglass Lens", "gem", "jewelcrafting", DEEP, 1300, "deepglass_lens",
                           "A lens of polished deepglass in a brass ring, with a glow in its centre."),
    # ---- fish: cast off a ledge into the open blue (world/gathering_manager.is_water, each map's sea_drop)
    "fish_coral_trout": ("Coral Trout", "fish", "fishing", SHALLOW, 90, "coral_trout",
                         "Orange-red with tiny blue spots, and the best eating on the reef."),
    "fish_giant_trevally": ("Giant Trevally", "fish", "fishing", CORAL, 130, "giant_trevally",
                            "A heavy silver hunter with a dark blue back. It fights the whole way up."),
    "fish_abyssal_lanternfish": ("Abyssal Lanternfish", "fish", "fishing", DEEP, 180, "abyssal_lanternfish",
                                 "A small dark fish with rows of blue lights along its side. They stay lit for hours."),
    # ---- tailoring, enchanting, engineering, the rare reagent
    "cloth_sea_silk": ("Sea Silk", "cloth", "tailoring", KELP, 360, "sea_silk",
                       "Golden-bronze threads the Brine Court spin from shells. Their naga carry it, and so do the "
                       "deep's other folk."),
    "bolt_sea_silk": ("Bolt of Sea Silk", "bolt", "tailoring", KELP, 1080, "sea_silk_bolt",
                      "Sea silk woven into cloth that shimmers like the water over a reef."),
    "pearl_dust": ("Pearl Dust", "enchant_mat", "enchanting", KELP, 400, "pearl_dust",
                   "Glittering white dust, left behind when sea-made gear is disenchanted."),
    "tide_essence": ("Tide Essence", "enchant_mat", "enchanting", DEEP, 900, "tide_essence",
                     "A swirl of glowing water that holds itself together. The Abyss's lit things carry it."),
    "part_pressure_valve": ("Pressure Valve", "part", "engineering", CORAL, 700, "pressure_valve",
                            "A goblin brass valve with a little dial gauge, built to keep the sea on the outside."),
    "mob_ambergris": ("Ambergris", "mob_reagent", "trade_goods", DEEP, 4000, "ambergris",
                      "A waxy grey lump from the belly of something enormous. Cooks and alchemists fight over it."),
}

#: where each icon lives (world/gathering_manager.MATERIAL_TYPE_FOLDERS); tools/slice_sea_materials.py cut two of them
#: into folders the game doesn't read from for their type, so they're moved here
MOVED_ICONS = {"essences/tide_essence": "enchanting/tide_essence", "reagents/ambergris": "mob_reagents/ambergris"}

#: smelting skill_required sits on its own scale (Thorium 90, Frostforged Silver 250)
SMELT = {"bar_brinesilver": ("ore_brinesilver", 240), "bar_reefiron": ("ore_reefiron", 255),
         "bar_deepfire": ("ore_deepfire", 270)}
PLANKS = {"plank_ironkelp": ("wood_ironkelp_stalk", 305), "plank_staghorn": ("wood_staghorn_coral", 315),
          "plank_black_coral": ("wood_black_coral", 325)}

#: the ten sea maps' nodes, by depth: (slots, active_percent, table)
#: young ironkelp grows at the reef's edge in the Shallows too, so Woodcutting has something from the first dive
SHALLOWS_T = {"ore_brinesilver": 3, "ore_giant_clam": 3, "ore_abalone": 1, "herb_sunweed": 4, "wood_ironkelp_stalk": 2}
KELP_T = {"ore_brinesilver": 2, "ore_giant_clam": 2, "ore_abalone": 2, "herb_sunweed": 1, "herb_kelpheart": 2,
          "wood_ironkelp_stalk": 4}
CORAL_T = {"ore_reefiron": 3, "ore_red_coral": 2, "ore_giant_clam": 2, "herb_kelpheart": 3, "wood_staghorn_coral": 3}
ABYSS_T = {"ore_deepfire": 3, "ore_deepglass": 2, "ore_giant_clam": 1, "herb_darklight_lily": 3,
           "wood_black_coral": 3}
POOLS = {
    "The Pearl Lagoon": (22, 0.5, SHALLOWS_T), "The Outer Reef": (24, 0.5, SHALLOWS_T),
    "The Sunlit Canopy": (22, 0.5, KELP_T), "The Kelp Halls": (24, 0.5, KELP_T), "The Holdfasts": (24, 0.5, KELP_T),
    "The Reef Wall": (24, 0.5, CORAL_T), "The Coral Gardens": (24, 0.5, CORAL_T), "The Brine Marches": (22, 0.45, CORAL_T),
    "The Glow Plains": (26, 0.5, ABYSS_T), "The Lantern Trench": (24, 0.5, ABYSS_T),
}

#: fishing, by depth (node_pools.json "fishing", the shape tools/build_fishing.py writes) and the pools' art
FISHING = {"shallows": {"fish_coral_trout": 1}, "kelp": {"fish_coral_trout": 1},
           "coral": {"fish_giant_trevally": 3, "fish_coral_trout": 1},
           "abyss": {"fish_abyssal_lanternfish": 3, "fish_giant_trevally": 1}}
TIER_OF = {"The Pearl Lagoon": "shallows", "The Outer Reef": "shallows", "The Sunlit Canopy": "kelp",
           "The Kelp Halls": "kelp", "The Holdfasts": "kelp", "The Reef Wall": "coral", "The Coral Gardens": "coral",
           "The Brine Marches": "coral", "The Glow Plains": "abyss", "The Lantern Trench": "abyss"}

#: pearls out of the clam, rarer with the colour, one at most a swing (world/gathering_manager.roll_vein_gem)
CLAM_PEARLS = [["gem_lagoon_pearl", 0.3], ["gem_black_lip_pearl", 0.1], ["gem_darklight_pearl", 0.03]]

#: creature materials by name (entities/mob_materials.py reads this file beside mob_materials.json)
SEA_DROPS = {
    "leather_leviathan_scale": {"creatures": ["Grandmother Coil", "The Pale Shark", "Anglerfish Lure Staff", "The Trench Ghost",
                                              "The Walking Hill", "The Bell Mother", "The Boiling Fist",
                                              "The Vent King", "Gulper Eel", "Trench Hagfish"],
                                "zones": ["The Kelp Halls", "The Reef Wall", "The Glow Plains", "The Lantern Trench",
                                          "The Holdfasts", "The Coral Gardens", "The Brine Marches"],
                                "levels": [60, 60], "chance": 0.04, "boss_qty": [2, 4]},
    "mob_ambergris": {"creatures": ["Grandmother Coil", "The Pale Shark", "The Lure", "The Trench Ghost",
                                    "The Walking Hill", "The Bell Mother", "The Boiling Fist",
                                    "Bumphead Brute", "Wall Grouper"],
                      "zones": ["The Kelp Halls", "The Reef Wall", "The Coral Gardens", "The Glow Plains",
                                "The Lantern Trench", "The Holdfasts", "The Brine Marches"],
                      "levels": [60, 60], "chance": 0.03, "boss_qty": [1, 2]},
    "tide_essence": {"creatures": ["Darklight Siphonophore", "Whisper Wisp", "Smoker Elemental",
                                   "Abyssal Lanternfish"],
                     "zones": ["The Glow Plains", "The Lantern Trench"],
                     "levels": [60, 60], "chance": 0.15, "boss_qty": [1, 2]},
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def check():
    from world.gathering_manager import MATERIAL_TYPE_FOLDERS
    bad = []
    for old, new in MOVED_ICONS.items():
        o, n = ROOT / f"assets/gathering_nodes/{old}.png", ROOT / f"assets/gathering_nodes/{new}.png"
        if o.exists():
            n.parent.mkdir(parents=True, exist_ok=True)
            o.replace(n)
    for mid, (name, mtype, *_r, icon, _d) in MATERIALS.items():
        folder = MATERIAL_TYPE_FOLDERS.get(mtype, mtype)
        if not (ROOT / f"assets/gathering_nodes/{folder}/{icon}.png").exists():
            bad.append(f"{mid}: no icon at {folder}/{icon}.png")
    known = set(load("data/gathering/materials.json")["materials"]) | set(MATERIALS)
    for zone, (_s, _a, table) in POOLS.items():
        bad += [f"{zone}: unknown {m}" for m in table if m not in known]
    return bad


def write():
    from world.zone_keys import zone_key
    md = load("data/gathering/materials.json")
    for mid, (name, mtype, prof, rng, price, icon, desc) in MATERIALS.items():
        md["materials"][mid] = {"name": name, "material_type": mtype, "profession": prof, "tier": "endgame",
                                "skill_range": list(rng), "sell_price": price, "stack_limit": 20, "icon_id": icon,
                                "description": desc, "sea": True}
    save("data/gathering/materials.json", md)

    sm = load("data/gathering/smelting_recipes.json")
    for bar, (ore, skill) in SMELT.items():
        sm["recipes"][bar] = {"inputs": {ore: 1}, "output": bar, "skill_required": skill}
    save("data/gathering/smelting_recipes.json", sm)

    cr = load("data/crafting/recipes.json")
    wc = cr["professions"]["woodcutting"]["recipes"]
    for plank, (wood, skill) in PLANKS.items():
        wc[plank] = {"name": MATERIALS[plank][0], "inputs": {wood: 1}, "skill_required": skill,
                     "output": {"kind": "material", "material_id": plank}, "source": "trainer"}
    cr["professions"]["tailoring"]["recipes"]["sea_bolt_sea_silk"] = {
        "name": "Bolt of Sea Silk", "skill_required": 305, "skill_range": [305, 320, 330, 340], "source": "trainer",
        "inputs": {"cloth_sea_silk": 3}, "output": {"kind": "material", "material_id": "bolt_sea_silk"}}
    save("data/crafting/recipes.json", cr)

    np_ = load("data/gathering/node_pools.json")
    for zone, (slots, active, table) in POOLS.items():
        np_["zones"][zone_key(zone)] = {"slots": slots, "active_percent": active, "table": dict(table), "sea": True,
                                        "fishing": {"slots": 8, "active_percent": 0.5,
                                                    "table": dict(FISHING[TIER_OF[zone]])}}
    save("data/gathering/node_pools.json", np_)

    gd = load("data/gathering/gem_drops.json")
    gd["drops"]["ore_giant_clam"] = CLAM_PEARLS
    save("data/gathering/gem_drops.json", gd)

    out = {"_about": "The sea's creature materials (tools/build_sea_materials.py). Read beside mob_materials.json by "
                     "entities/mob_materials.py; kept apart because tools/build_mob_materials.py rewrites that file.",
           "materials": {mid: {"name": MATERIALS[mid][0], **d} for mid, d in SEA_DROPS.items()}}
    # the Unwound Hours keep theirs in here too (tools/build_caverns_crafting.py)
    out["materials"].update({k: v for k, v in load("data/creatures/sea_mob_materials.json")["materials"].items() if k not in SEA_DROPS})
    save("data/creatures/sea_mob_materials.json", out)


def main():
    bad = check()
    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  ", b)
        return 1
    write()
    print(f"sea materials: {len(MATERIALS)} materials, {len(POOLS)} node tables, {len(SMELT)} bars, "
          f"{len(PLANKS)} planks, 1 bolt, {len(SEA_DROPS)} creature drops")
    return 0


if __name__ == "__main__":
    sys.exit(main())
