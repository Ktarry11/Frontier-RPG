#!/usr/bin/env python3
"""The White Expanse's creatures, rares, cave bosses, encounter tables, loot, gathering and fishing (1-6): the open map
and its two caves. Idempotent.

    PYTHONPATH=. python3 tools/build_white_expanse_content.py [--dry]

claude/white_expanse_brief.md. Kyle, 28 Nov 2026, on what you fight: "All four" - sky wildlife, crystal creatures
waking as the crystal fails, old constructs waking up wrong, and things that climb up out of the cloud at the island
edges (the cloud things stay at the edges). Sprites are Kyle's CS10 and CS11 (docs/caelora_start_art_prompts.md) and the
sky's stock.

    THE WHITE EXPANSE (1-6)
      The Finding Terraces    skyhares and gust sprites on the old terraces
      The Brightfurrow        goldcrests and striders in the wheat, the fieldwork golems    rare: The Chaff-King
      Lowwater Cove           striders and the gold cloud rays that skim the stream
      The Fallen Arches       glasswing moths and crystalback tortoises in the monuments
      Sunfold Isle            sunhorn stags, highland goats                                  rare: Old Goldenhorn
      The Glasswater Terraces crystal-mites, waking shards and glassback boars
      The Stillworks          the works' sentries, tending orbs and gearhounds               rare: The Rusted Steward
      The Mistrim             what climbs up out of the cloud                               rare: Gloomtail
      The Southspan           cloud things and roc chicks on the great bridge
      The Shardlight Grotto (cave)                                                     boss: The Crystal Queen
      The Wellstone Cistern (cave)                                                     boss: The Wellstone's Warden

THE NUMBERS are the start zones' (Dawnhaven's): a creature's basic hit 14 + 4 x its level, a rare's or a boss's
30 + 7 x its level, rares at x1.8, cave bosses at x2.2 to x2.4; ONE item per kill from four, item level the creature's
level + 3 (+ 2 for cave bosses), primary stats only below item level 10.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_tempest_openworld import enrage, stun  # noqa: E402

RARE_LOOT = ROOT / "data/loot/white_expanse_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/white_expanse_caves_boss_loot.json"
WE = "The White Expanse"
CISTERN, GROTTO = "The Wellstone Cistern", "The Shardlight Grotto"


def T(level):
    return 14 + 4 * level


def B(level):
    return 30 + 7 * level


#: name -> (template, lo, hi, rare/boss multiplier or None, sprite, kit shape, school, [ability names])
ROSTER = {
    # ---- sky wildlife
    "Downy Skyhare":        ("beast_basic", 1, 2, None, "sk_sky_hare", "beast", "physical",
                             ["Nip", "Bounding Kick", "Scratched"]),
    "Gust Sprite":          ("elemental_caster", 1, 2, None, "cs_wind_sprite", "caster", "nature",
                             ["Puff of Wind", "Little Gale", "Windburn"]),
    "Wild Goldcrest":       ("beast_basic", 2, 3, None, "sk_meadow_fowl", "beast", "physical",
                             ["Peck", "Flapping Rush", "Pecked Raw"]),
    "Meadow Strider":       ("beast_fast", 2, 3, None, "cs_meadow_strider", "beast", "physical",
                             ["Stab of the Bill", "Long-Legged Kick", "Bill Wound"]),
    "Gold Cloud Ray":       ("beast_fast", 2, 3, None, "cs_cloud_ray_gold", "beast", "nature",
                             ["Wing Slap", "Low Glide", "Tail Sting"]),
    "Glasswing Moth":       ("beast_fast", 3, 4, None, "sk_sky_moth", "caster", "arcane",
                             ["Glittering Dust", "Wingbeat of Shards", "Glass in the Eyes"]),
    "Sunhorn Stag":         ("beast_large", 3, 4, None, "sk_golden_stag", "beast", "physical",
                             ["Antler Thrust", "Charging Horns", "Gored"]),
    "Highland Goat":        ("beast_basic", 3, 4, None, "sk_sky_goat", "bruiser", "physical",
                             ["Headbutt", "Ramming Charge", "Knocked Back"]),
    # ---- crystal waking
    "Crystalback Tortoise": ("beast_large", 3, 4, None, "cs_crystal_tortoise", "warrior", "physical",
                             ["Snap", "Shell Bash", "Shell Up"]),
    "Crystal-Mite":         ("beast_basic", 4, 5, None, "cs_crystal_mite", "beast", "arcane",
                             ["Crystal Bite", "Skittering Swarm", "Shard Splinter"]),
    "Waking Shard":         ("elemental_caster", 4, 5, None, "cs_shard_elemental_dim", "caster", "arcane",
                             ["Shard Bolt", "Burst of Splinters", "Grey Glow"]),
    "Glassback Boar":       ("beast_large", 4, 5, None, "sk_crystal_boar", "bruiser", "physical",
                             ["Gore", "Glass-Spined Charge", "Shattered Footing"]),
    # ---- old constructs waking wrong
    "Fieldwork Golem":      ("elemental_bruiser", 3, 4, None, "cs_worker_golem", "bruiser", "physical",
                             ["Tilling Fist", "Furrow Sweep", "Ploughed Under"]),
    "Stillworks Sentry":    ("humanoid_warrior", 4, 5, None, "cs_field_sentry", "warrior", "physical",
                             ["Sentry's Lance", "Old Orders", "Plated Shell"]),
    "Tending Orb":          ("elemental_caster", 4, 5, None, "cs_maintenance_orb", "caster", "arcane",
                             ["Repair Spark", "Arc of Sparks", "Overcharged"]),
    "Gearhound":            ("beast_fast", 5, 5, None, "ae_construct_hound", "beast", "physical",
                             ["Brass Bite", "Lunging Gears", "Torn by Teeth"]),
    # ---- what climbs out of the cloud
    "Cloud Crawler":        ("beast_fast", 5, 6, None, "cs_cloud_crawler", "beast", "frost",
                             ["Misty Claw", "Over the Rim", "Cold Grip"]),
    "Mist Lurker":          ("beast_large", 5, 6, None, "cs_mist_lurker", "bruiser", "frost",
                             ["Fog Bite", "Rolling Mist", "Chilled to the Bone"]),
    "Chasm Skitter":        ("beast_fast", 5, 6, None, "cs_chasm_skitter", "beast", "physical",
                             ["Hooked Leg", "Skitter Strike", "Stinging Barb"]),
    "Vapour Wraith":        ("undead_caster", 6, 6, None, "cs_vapour_wraith", "caster", "frost",
                             ["Cold Breath", "Freezing Fog", "Hollow Chill"]),
    "Storm Roc Chick":      ("beast_large", 5, 6, None, "cs_roc_chick", "bruiser", "nature",
                             ["Hooked Beak", "Thrashing Wings", "Winded"]),
    # ---- the rares
    "The Chaff-King":       ("elemental_bruiser", 3, 3, 1.8, "scarecrow_golem", "rare", "physical",
                             ["Crooked Scythe", "Storm of Chaff", "Pinned to the Pole", "The Harvest Fury"]),
    "Old Goldenhorn":       ("beast_large", 4, 4, 1.8, "cs_rare_goldenhorn", "rare", "physical",
                             ["Crown of Antlers", "Golden Charge", "Trampled", "Old King's Fury"]),
    "The Rusted Steward":   ("humanoid_warrior", 5, 5, 1.8, "kh_sentinel_construct", "rare", "physical",
                             ["Steward's Hammer", "Sweeping Orders", "Locked in Place", "Overdriven"]),
    "Gloomtail":            ("beast_large", 6, 6, 1.8, "cs_rare_gloomtail", "rare", "nature",
                             ["Lightning Lash", "Thunderwing", "Struck Dumb", "Storm Fury"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: cave -> {name: row}; trash rolls from the cave's table, bosses are pinned by tools/handbuilt_caelora_caves.py
CAVE_ROSTERS = {
    GROTTO: {
        "Shardlight Mite":      ("beast_basic", 3, 4, None, "sk_thistle_beetle", "beast", "arcane",
                                 ["Glassy Bite", "Swarm Up", "Splintered"]),
        "Mite Brooder":         ("beast_large", 4, 5, None, "cs_mite_mother", "bruiser", "arcane",
                                 ["Brood Claw", "Shell Quake", "Crusted Over"]),
        "Grotto Shardling":     ("elemental_caster", 4, 5, None, "crystal_shardling_1", "caster", "arcane",
                                 ["Shard Spit", "Crystal Burst", "Glittering Wound"]),
        "The Crystal Queen":    ("beast_large", 5, 5, 2.3, "cs_boss_crystal_queen", "boss", "arcane",
                                 ["Queen's Mandibles", "Crown of Shards", "Brood Rises", "Glass Storm"]),
    },
    CISTERN: {
        "Cistern Wisp":         ("elemental_caster", 5, 6, None, "cs_water_wisp", "caster", "frost",
                                 ["Cold Splash", "Undertow", "Drenched"]),
        "Pump-Guardian":        ("elemental_bruiser", 5, 6, None, "cs_pump_guardian", "bruiser", "physical",
                                 ["Valve Hand", "Pressure Burst", "Locked Joints"]),
        "Grey-Cored Shard":     ("elemental_caster", 5, 6, None, "crystal_shardling_2", "caster", "arcane",
                                 ["Dull Bolt", "Grey Pulse", "Fading Light"]),
        "The Wellstone's Warden": ("elemental_bruiser", 6, 6, 2.4, "cs_boss_wellstone_warden", "boss", "arcane",
                                   ["Warden's Fist", "Cracked Core", "Pressure Wave", "Light Breaking"]),
    },
}
CAVE_ROSTER = {n: r for d in CAVE_ROSTERS.values() for n, r in d.items()}
CAVE_BOSSES = {n for n, r in CAVE_ROSTER.items() if r[3]}
ALL = {**ROSTER, **CAVE_ROSTER}


def sprite(name):
    return ALL[name][4]


RULES_START = "    # THE WHITE EXPANSE (generated by tools/build_white_expanse_content.py; do not edit by hand)\n"
RULES_END = "    # END THE WHITE EXPANSE\n"


def write_sprite_rules():
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = "    # DAWNHAVEN (generated by tools/build_dawnhaven_content.py; do not edit by hand)\n"
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


def kit(name):
    template, lo, hi, mult, _s, shape, school, names = ALL[name]
    t = T(hi)
    s = school
    dispel = {"nature": "poison", "shadow": "curse"}.get(s, "magic")
    if shape == "beast":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                dot(names[2], max(2, int(t * 0.27)), 3, 3, school=s,
                    **({"dispel_type": dispel} if s != "physical" else {}))]
    if shape == "warrior":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                buff(names[2], 6, 3, {"armor": 12 * hi})]
    if shape == "caster":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.84), cooldown=5, school=s, is_aoe=True),
                dot(names[2], max(2, int(t * 0.27)), 3, 3, school=s, dispel_type=dispel)]
    if shape == "bruiser":
        return [dmg(names[0], t + 4, school=s), dmg(names[1], int(t * 0.84), cooldown=4, school=s, is_aoe=True),
                debuff(names[2], 5, 2, {"dodge_rating": -(4 + 2 * hi)}, school=s)]
    b = B(hi)
    if shape == "boss":
        return [dmg(names[0], b, school=s), dmg(names[1], int(b * 1.25), cooldown=4, school=s),
                dmg(names[3], int(b * 0.7), cooldown=5, school=s, is_aoe=True),
                stun(names[2], int(b * 0.9), cooldown=6, school=s),
                dot(f"{names[1]}, Lingering", int(b * 0.35), 5, 4, school=s, dispel_type=dispel),
                dict(name="Last Stand", kind="buff", amount=0, cooldown=99, mana_cost=0, school=s, duration=30,
                     self_only=True, hp_below=0.3, stat_mods={"attack_power": int(b * 0.3)})]
    return [dmg(names[0], b, school=s), dmg(names[1], int(b * 0.8), cooldown=4, school=s, is_aoe=True),
            stun(names[2], int(b * 0.8), cooldown=5, school=s), enrage(names[3], int(b * 0.15), s)]


TABLES = {
    WE: {
        "open_zone": {"Downy Skyhare": 3, "Wild Goldcrest": 2, "Gust Sprite": 1},
        "subzones": {
            "The Finding Terraces": {"Downy Skyhare": 6, "Gust Sprite": 4},
            "The Reach Gate": {"Downy Skyhare": 5, "Gust Sprite": 3},
            "The Spillgate": {"Downy Skyhare": 3, "Gust Sprite": 3, "Wild Goldcrest": 2},
            "The Brightfurrow": {"Wild Goldcrest": 5, "Meadow Strider": 3, "Fieldwork Golem": 3, "The Chaff-King": 0},
            "Lowwater Cove": {"Meadow Strider": 4, "Gold Cloud Ray": 4},
            "The Fallen Arches": {"Glasswing Moth": 5, "Crystalback Tortoise": 4, "Fieldwork Golem": 2},
            "Sunfold Isle": {"Sunhorn Stag": 5, "Highland Goat": 4, "Gust Sprite": 1, "Old Goldenhorn": 0},
            "The Glasswater Terraces": {"Crystal-Mite": 5, "Waking Shard": 4, "Glassback Boar": 3},
            "The Stillworks": {"Stillworks Sentry": 5, "Tending Orb": 4, "Gearhound": 3, "The Rusted Steward": 0},
            "The Mistrim": {"Cloud Crawler": 5, "Mist Lurker": 4, "Chasm Skitter": 3, "Vapour Wraith": 2,
                            "Gloomtail": 0},
            "The Southspan": {"Cloud Crawler": 4, "Chasm Skitter": 3, "Storm Roc Chick": 3},
        },
    },
}
CAVE_PARENT = {GROTTO: WE, CISTERN: WE}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template); the spread runs across the four armours,
#: shields, wands, bows, polearms, fist weapons and every stat template, so no class or spec is left out
POOLS = {
    "The Chaff-King": [
        ("Chaff-King's Straw Crown", "head", "of the Bear", ("a", "leather"), "str_physical"),
        ("Crooked Harvest Scythe", "two_hand", "of Strength", ("w", "polearm"), "str_physical"),
        ("Faded Field-Robe", "chest", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Crystal-Eyed Wristguards", "wrist", "of Intellect", ("a", "mail"), "int_caster")],
    "Old Goldenhorn": [
        ("Goldenhorn Antler Bow", "ranged", "of Agility", ("w", "bow"), "agi_physical"),
        ("Sunhorn Hide Mantle", "shoulder", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Antler-Tip Pendant", "neck", "of the Eagle", None, "str_int_hybrid"),
        ("Gilded Stag Greaves", "legs", "of Stamina", ("a", "plate"), "str_physical")],
    "The Rusted Steward": [
        ("Steward's Brass Knuckles", "main_hand", "of the Tiger", ("w", "fist_weapon"), "agi_physical"),
        ("Rust-Bitten Shoulderplates", "shoulder", "of the Bear", ("a", "plate"), "str_physical"),
        ("Order-Etched Bulwark", "off_hand", "of Intellect", ("w", "shield"), "int_caster"),
        ("Gearwork Girdle", "waist", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "Gloomtail": [
        ("Gloomtail's Storm Wand", "ranged", "of Intellect", ("w", "wand"), "int_caster"),
        ("Thunderwing Cloak", "back", "of the Owl", None, "spi_healer"),
        ("Stormskin Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Lightning-Scar Ring", "ring", "of Strength", None, "str_physical")],
}
CAVE_POOLS = {
    "The Crystal Queen": [
        ("Queen's Shard Crown", "head", "of Intellect", ("a", "cloth"), "int_caster"),
        ("Brood-Chitin Hauberk", "chest", "of the Bear", ("a", "mail"), "str_physical"),
        ("Glass-Mandible Dirk", "main_hand", "of Agility", ("w", "dagger"), "agi_physical"),
        ("Shardlight Sceptre", "main_hand", "of the Owl", ("w", "mace_1h"), "spi_healer")],
    "The Wellstone's Warden": [
        ("Warden's Cracked Core", "off_hand", "of the Owl", ("w", "tome"), "spi_healer"),
        ("Wellstone-Ward Breastplate", "chest", "of Stamina", ("a", "plate"), "str_physical"),
        ("Sluice-Gate Staff", "two_hand", "of Intellect", ("w", "staff"), "int_caster"),
        ("Cistern-Walker Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical")],
}

#: gathering at 1-6: the start zones' herbs and copper, ashwood and oakheart in the groves
NODES = {
    "white_expanse": {"slots": 14, "active_percent": 0.5, "table": {
        "herb_peacebloom": 3, "herb_silverleaf": 3, "herb_earthroot": 2, "ore_copper": 3, "ore_weakstone": 2,
        "wood_ashwood": 2, "wood_oakheart_stump": 1}},
}


def fishing(lo, hi):
    from tools.build_fishing import FISH, window
    s_lo, s_hi = window(lo, hi)
    fits = sorted([(fid, sk) for fid, _n, sk, _i, _d in FISH if s_lo <= sk <= s_hi], key=lambda f: f[1])[:4]
    return {"slots": 5, "active_percent": 0.6, "table": {fid: 3 if n else 2 for n, (fid, _s) in enumerate(fits)}}


def build_loot(pools, roster, lift, prefix):
    from tools.build_deathknell_content import mk
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows = {}, []
    for who, items in pools.items():
        ilvl = roster[who][2] + lift
        built = []
        for (name, slot, suffix, typ, template) in items:
            kw = {}
            if typ and typ[0] == "a":
                kw["armor_type"] = typ[1]
            elif typ:
                kw["weapon_type"] = typ[1]
            d = mk(name, slot, suffix, ilvl, "", **kw)
            d.pop("flavor_text", None)
            d["stat_template"] = template
            d["item_id"] = prefix + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[who] = built
    return out, rows


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    bad = []
    from tools import handbuilt_caelora_white_expanse as M
    declared = {s[0] for s in M.SUBZONES}
    if set(TABLES[WE]["subzones"]) != declared:
        bad.append(f"subzones disagree with the map: {sorted(set(TABLES[WE]['subzones']) ^ declared)}")
    if RARES & set(TABLES[WE]["open_zone"]):
        bad.append("a rare is in the open-zone table")
    named = set(TABLES[WE]["open_zone"])
    for s in TABLES[WE]["subzones"].values():
        named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_caves as CC
    for cave in CC.CAVES:
        CC.build(cave)
        want = {n for n, r in CAVE_ROSTERS[cave].items() if r[3]}
        if set(CC.BOSSES[cave]) != want:
            bad.append(f"{cave}'s bosses differ: map {sorted(CC.BOSSES[cave])}, roster {sorted(want)}")
    if set(CAVE_POOLS) != CAVE_BOSSES:
        bad.append(f"cave pools and bosses differ: {sorted(set(CAVE_POOLS) ^ CAVE_BOSSES)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ALL.items():
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
        prev = existing.get(name)
        if prev and (prev.get("ability_kit") != kit_slug(name) or list(prev.get("level_range") or [])[:2] != list(r[1:3])):
            bad.append(f"{name} is already a different creature in creatures.json")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    import creature_sprites as CS
    for name, r in ALL.items():
        if CS.sprite_for(name, r[0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "wei_")
    cave_loot, crows = build_loot(CAVE_POOLS, CAVE_ROSTER, 2, "wec_")
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + crows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ALL)} creatures, {len(RARES)} rares, "
                                         f"{len(CAVE_BOSSES)} cave bosses")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ALL.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ALL}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(json.loads(raw), raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: ({"name": s, "safe": True, "creatures": {}} if c is None else
                                 {"name": s, "creatures": dict(c)}) for s, c in table["subzones"].items()}
        entry["caves"] = {}
    for cave, roster in CAVE_ROSTERS.items():
        enc["zones"][CAVE_PARENT[cave]]["caves"][cave] = {
            "name": cave, "creatures": {n: (0 if r[3] else 4) for n, r in roster.items()}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""),
                          encoding="utf-8")
    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    nodes = json.loads(json.dumps(NODES))
    nodes["white_expanse"]["fishing"] = fishing(1, 6)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": ("The White Expanse's open-world rares (1-6). ONE item per kill from the rare's four; item_level = "
                      "the rare's level + 3. Hand-authored in tools/build_white_expanse_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": ("Boss loot for the White Expanse's two caves. ONE item per kill from the boss's four; item_level "
                      "= boss level + 2. Hand-authored in tools/build_white_expanse_content.py.")}
    out.update(cave_loot)
    CAVE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(CAVE_ROSTER)} in the caves "
          f"({len(CAVE_BOSSES)} bosses); {len(rows) + len(crows)} items; gathering and fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
