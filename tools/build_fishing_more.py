#!/usr/bin/env python3
"""A second helping of fish, a dish or two for each, and fish in Thunvald, where there weren't any. It's safe to run again (run it after tools/build_fishing.py).

    PYTHONPATH=.:tools python3 tools/build_fishing_more.py

Kyle, 30 Dec 2026: "So if you have extra then I guess we can work on expanding things like cooking, fishing, and". Each of the twelve below 325 only lives in its own kind of water, so it's worth looking at where you're fishing. The six in
Thunvald carry on from 326 to 348, and they're shut with it.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
SHUT = "Skarhavn"
MATS, POOLS, USE, CRAFT = "data/gathering/materials.json", "data/gathering/node_pools.json", "data/consumables/consumable_types.json", "data/crafting/recipes.json"

#: (id, name, skill, words, where: bits of the zones' names, picture and its look, [(dish, words, what it's cooked with, stats, taught or found)])
FISH = [
    ("puddle_dace", "Puddle Dace", 10, "It's about as long as your finger. You'll want a few.", ("amberleaf", "duskfall", "white_expanse", "deathknell", "valley_of_trials", "tirisfal", "underbed", "quiet_kingdom", "orchard"), ("brilliant_smallfish", .15, 1.0, 1.0),
     [("Dace on Toast", "They're so small that you eat the bones as well.", {"cook_bread": 1}, {"stamina": 4, "spirit": 2}, "t")]),
    ("copper_rudd", "Copper Rudd", 40, "It's the same color as a new penny, and it's got about as much sense.", ("durotar", "echo_isles", "thunder_ridge", "tirisfal", "gilded_canopy", "lowfold", "open_cage", "crownlands"), ("rainbow_fin_albacore", .06, 1.2, .95),
     [("Copper Rudd Pan-Fry", "It goes from copper to gold, and then you take it off.", {"cook_flour": 1}, {"strength": 5, "stamina": 3}, "d")]),
    ("oasis_barb", "Oasis Barb", 85, "They sit out the dry season in the mud, and they're in a bad mood when they come out.", ("barrens", "sunken_kraal", "thousand_needles", "salar", "desolace"), ("bristle_whisker_catfish", .11, .9, 1.1),
     [("Barb in a Clay Jacket", "You crack it open with the back of a knife.", {"cook_spice": 1, "cook_water": 1}, {"agility": 8, "stamina": 5}, "t")]),
    ("moon_bream", "Moon Bream", 122, "You'll only see them when they turn over, and then the whole pool goes white.", ("ashenvale", "moonwell", "moonless", "aspen", "darkshore", "hyacinth", "felwood"), ("spotted_yellowtail", .62, .7, 1.2),
     [("White Bream Broth", "It's so clear that you can read through it.", {"cook_water": 1, "cook_roots": 1}, {"healing_power": 32, "spirit": 5}, "d")]),
    ("hollow_char", "Hollow Char", 150, "It's a cold-water fish from under the hills, and it's nearly see-through.", ("hillsbrad", "arathi", "silverpine", "wetlands", "fenris", "theramore", "drowned_road", "under_the_wave"), ("mithril_head_trout", .55, .5, 1.1),
     [("Potted Char", "It keeps for a month under the butter. It won't last a month.", {"cook_cheese": 1, "salt": 1}, {"attack_power": 22, "stamina": 6}, "t")]),
    ("parrot_grouper", "Parrot Grouper", 178, "Nobody's ever caught two that were the same color.", ("stranglethorn", "feralas", "wilderness", "raincatch", "kapok", "boughs", "forgotten_coast", "rootwater", "drowning_floor"), ("firefin_snapper", .4, 1.3, 1.0),
     [("Grouper in Banana Leaf", "You can smell it from the other end of the beach.", {"cook_fruit": 1}, {"spell_power": 22, "stamina": 7}, "d")]),
    ("blind_cavefish", "Blind Cavefish", 200, "It hasn't got any eyes, and it always knows where your hook is.", ("underdark", "lantern", "glittervein", "slate", "hollow", "deep", "rootdark", "grand_stair", "badlands"), ("redgill", .8, .35, 1.25),
     [("Cavefish on Hot Stones", "It cooks by itself, if you've got the right cave.", {"cook_mushroom": 1}, {"intellect": 13, "spirit": 7}, "t")]),
    ("ember_gar", "Ember Gar", 222, "The water's too hot to put your hand in, and they seem to like it.", ("steppes", "cauldron", "gorge", "searing", "tanaris", "fire_plume", "lakkari", "terror_run", "smokes", "scorch"), ("oily_blackmouth", .03, 1.6, 1.15),
     [("Gar Straight Off the Coals", "It was half done when you landed it.", {"cook_spice": 2}, {"strength": 15, "stamina": 8}, "d")]),
    ("frost_grayling", "Frost Grayling", 240, "You fish for it through a hole, and you don't stand still for long.", ("winterspring", "long_winter", "singing_ice", "weeping_ice", "celestial", "stormroost", "cloudwreck"), ("sunscale_salmon", .53, .8, 1.25),
     [("Grayling and Snow Potatoes", "It's the only hot thing for ten miles.", {"cook_roots": 2}, {"agility": 16, "stamina": 9}, "t")]),
    ("lantern_perch", "Lantern Perch", 258, "They come up at dusk, and they've each got a small light under the chin.", ("plaguelands", "azshara", "sunward", "lanternmere", "ascendant", "anchorfields", "orrery", "fading"), ("nightfin_snapper", .13, 1.4, 1.2),
     [("Perch by Its Own Light", "You don't need a candle.", {"cook_honey": 1}, {"spell_power": 30, "intellect": 9}, "d")]),
    ("iron_pike", "Iron Pike", 275, "It'll take the hook, and the line, and the end of the rod.", ("ashen_reach", "black_strand", "tempest", "eastern_plaguelands", "burning_steppes", "steppes", "cloudwreck", "silithus"), ("stonescale_eel", .58, .4, .9),
     [("Pike With the Hook Still In", "Mind your teeth.", {"cook_ale": 1}, {"attack_power": 40, "stamina": 11}, "t"), ("Potted Pike", "It's the only way that anybody's found to get at the bones.", {"cook_cheese": 1, "salt": 1}, {"armor": 130, "stamina": 12}, "d")]),
    ("old_king_sturgeon", "Old King Sturgeon", 288, "There's only ever one in a pool, and it's older than you are.", ("ashen_reach", "winterspring", "eastern_plaguelands", "western_plaguelands", "ascendant", "azshara", "silithus", "steppes"), ("glossy_mightfish", .1, .6, .85),
     [("A King's Supper", "It feeds five, and nobody talks until it's gone.", {"cook_spice": 1, "cook_fruit": 1, "cook_ale": 1}, {"strength": 14, "agility": 14, "intellect": 14, "stamina": 16}, "d")]),
    ("skerry_herring", "Skerry Herring", 326, "A giant eats them by the bucket. They're as long as your arm.", None, ("slitherskin_mackerel", .57, .9, 1.15),
     [("Herring in a Bucket", "You get the bucket as well.", {"salt": 2, "cook_bread": 1}, {"attack_power": 52, "stamina": 20}, "t")]),
    ("fjord_salmon", "Fjord Salmon", 330, "It's going home, and it's not going to stop for you.", None, ("sunscale_salmon", .98, 1.2, 1.1),
     [("Salmon on a Plank", "They use a door.", {"cook_honey": 1, "cook_spice": 1}, {"agility": 33, "stamina": 28}, "t"), ("Salmon, Cured in the Wind", "It hangs up on the ridge for a week, and then you need a saw.", {"salt": 3}, {"strength": 33, "stamina": 28}, "d")]),
    ("storm_ling", "Storm Ling", 335, "They only bite in bad weather. It's always bad weather.", None, ("lightning_eel", .6, 1.0, 1.1),
     [("Ling and Barley", "It's what you get if you say that you're not hungry.", {"cook_flour": 2}, {"spell_power": 50, "stamina": 22}, "d")]),
    ("lamplit_halibut", "Lamplit Halibut", 340, "It's flat, it's the size of a table, and it's got both of its eyes on you.", None, ("redgill", .12, .7, 1.1),
     [("Halibut for a Quiet Evening", "Nobody's in any hurry, and neither's the fish.", {"cook_cheese": 1, "cook_roots": 1}, {"healing_power": 62, "spirit": 18}, "t")]),
    ("kharad_wolffish", "Kharad Wolffish", 344, "It bit the boat.", None, ("loch_frenzy", .7, .6, .85),
     [("Wolffish That Bit the Boat", "It's only fair.", {"cook_spice": 2, "cook_ale": 1}, {"stamina": 46, "defense_rating": 9}, "d")]),
    ("grandmother_cod", "Grandmother Cod", 348, "Every fisherman up there says that he's had her on the line. She's got eleven hooks in her lip.", None, ("rockscale_cod", .09, .5, 1.0),
     [("What Grandmother Would've Wanted", "There's enough for the whole hall, and there's some to take home.", {"herb_starpetal_bloom": 1, "cook_spice": 2, "cook_ale": 2}, {"strength": 26, "agility": 26, "intellect": 26, "spirit": 26, "stamina": 30}, "d")]),
]


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    raw = (ROOT / p).read_text(encoding="utf-8")
    (ROOT / p).write_text(json.dumps(d, indent=1 if raw[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")


def slug(s):
    return "".join(c if c.isalnum() else "_" for c in s.lower().replace("'", "")).strip("_").replace("__", "_")


def main():
    from build_fishing import shore_counts, window
    from build_retaliation import _hue
    from entities.consumable import bonus_text
    from world.hidden_zones import is_hidden
    from world.raid import raid_of_zone
    from world.zone_gates import sealed
    from world.zone_keys import zone_key
    md, pools, use, craft = load(MATS), load(POOLS), load(USE), load(CRAFT)
    ours = {f"fish_{f[0]}" for f in FISH}
    zones, cook = pools["zones"], craft["professions"]["cooking"]["recipes"]
    fish_art, food_art = ROOT / "assets/gathering_nodes/fish", ROOT / "assets/icons/consumables"
    for z in zones.values():
        if isinstance(z, dict) and z.get("fishing"):
            z["fishing"]["table"] = {k: v for k, v in z["fishing"]["table"].items() if k not in ours}
            if not z["fishing"]["table"]:
                z.pop("fishing")
    for rid in [r for r in cook if r.startswith("fishm_")]:
        del cook[rid]
    use["cooked_meals"] = [m for m in use["cooked_meals"] if not m["consumable_id"].startswith("fishm_")]
    levels = {zone_key(k): v for k, v in load("data/zones/zone_levels.json")["zones"].items()}
    dishes, plates = 0, [p for p in ("meal_cooked_grilled_yellowtail", "meal_cooked_redgill_steak", "meal_cooked_nightfin_soup", "meal_cooked_mightfish_steak") if (food_art / f"{p}.png").exists()]
    homes = {}
    for fid, name, skill, words, where, (base, *look), meals in FISH:
        shut = {"needs_zone": SHUT} if skill > 325 else {}
        mid, step = f"fish_{fid}", 25 if skill <= 300 else 15
        md["materials"][mid] = {"name": name, "material_type": "fish", "profession": "fishing", "tier": "early" if skill < 100 else "mid" if skill < 200 else "late" if skill < 325 else "endgame", "description": words, "stack_limit": 20,
                                "sell_price": max(4, round(4 + skill * .45)), "icon_id": fid, "skill_range": [skill + step * i for i in range(4)], **shut}
        _hue(fish_art / f"{base}.png", *look).save(fish_art / f"{fid}.png")
        homes[mid] = []
        for key, z in zones.items():
            f = z.get("fishing") if isinstance(z, dict) else None
            if not f or where is None or not any(w in key for w in where):
                continue
            lo, hi = levels.get(key, (0, 0))
            if window(lo, hi)[0] <= skill <= hi * 5:
                f["table"][mid] = 1 if fid == "old_king_sturgeon" else 2
                homes[mid].append(key)
        for dish, said, pantry, stats, src in meals:
            level, cid = min(60, max(1, skill // 5)), "fishm_" + slug(dish)
            heals = 250 + level * 38 if skill <= 325 else 3000
            use["cooked_meals"].append({"consumable_id": cid, "name": dish, "consumable_type": "meal", "description": f"{said} Restores health over 30 seconds while you rest, and leaves you well fed ({bonus_text(stats)}) for {'1 hour' if shut else '30 minutes'}.",
                                        "effect_value": heals, "effect_duration": 30, "level_multiplier": 0.0, "required_level": level, "cooldown_seconds": 2, "stack_limit": 20, "vendor_price": 0, "sell_price": 10 + level * 3, "buff_category": "food",
                                        "stat_bonuses": dict(stats), **({"buff_duration": 3600} if shut else {}), **shut})
            at = skill + 4 if skill < 346 else 350
            gap = 10 if at <= 300 else 5
            cook[cid] = {"name": dish, "inputs": {mid: 2 if len(stats) > 2 else 1, **pantry}, "skill_required": at, "output": {"kind": "consumable", "consumable_id": cid, "count": 1}, "count": 5 if len(stats) > 2 else 1, "skill_range": [at + gap * i for i in range(1, 5)],
                         "source": {"t": "trainer", "d": "drop"}[src], **shut}
            _hue(food_art / f"{plates[dishes % len(plates)]}.png", .015 + (dishes * 5 % 9) * .014, .75 + dishes % 3 * .2, .85 + dishes % 4 * .1).save(food_art / f"{cid}.png")
            dishes += 1
    # Thunvald's own water
    north = [f"fish_{f[0]}" for f in FISH if f[2] > 325]
    from world.fishing_pools import THUNVALD as OPEN          # the countries, and not the caves under them
    shores = {n: c for n, c in shore_counts().items() if sealed(n) and not is_hidden(n) and not raid_of_zone(n) and zone_key(n) in OPEN and c >= 25}
    for key in list(zones):          # an earlier run's
        if isinstance(zones[key], dict) and key not in {zone_key(n) for n in shores} and set((zones[key].get("fishing") or {}).get("table", {})) & set(north):
            zones.pop(key)
    for i, (name, n) in enumerate(sorted(shores.items())):
        table = {north[0]: 3, north[1]: 3, north[2 + i % 3]: 3, north[2 + (i + 1) % 3]: 2, **({north[5]: 1} if i % 3 == 0 else {})}
        zones.setdefault(zone_key(name), {"slots": 0, "active_percent": 0.0, "table": {}})["fishing"] = {"slots": max(4, min(14, n // 60)), "active_percent": .6, "table": table}
    for p, d in ((MATS, md), (POOLS, pools), (USE, use), (CRAFT, craft)):
        save(p, d)
    print(f"{len(FISH)} more fish, {dishes} dishes; fishing in {len(shores)} of Thunvald's countries")
    for k, v in homes.items():
        if not v and k not in north:
            print(f"  nobody can catch {k}")
    print({k[5:]: len(v) for k, v in homes.items()})


if __name__ == "__main__":
    main()
