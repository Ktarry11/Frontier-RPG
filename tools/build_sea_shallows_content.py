#!/usr/bin/env python3
"""The Shallows' creatures (level 60): the Pearl Lagoon and the Outer Reef, their rares and rare loot, encounter tables
and the sea's difficulty row. Idempotent.

    PYTHONPATH=. python3 tools/build_sea_shallows_content.py

claude/underwater_zone_brief.md. Kyle, 9 Dec 2026: the sea is "a fun farming area as our first main lvl 60 zone",
harder than levelling "but not raid tier like a story-driven mulgore", and harder the deeper you go. The Shallows are
the safe start: no leviathan, mostly the reef's own beasts, with the first of the Brine Court's naga scouting the outer
reef and something nesting in the old wrecks.

THE NUMBERS are the open world's (the Gorge's curve carried to 60: trash basic 4L - 10, a rare's basic 303 + 4 a level to
47 and a level and a half at a time after), and the sea sits above levelling through a per-zone row in
data/balance/monster_difficulty.json "zones" (the Shallows' is the gentlest; the deeper tiers will each climb from it).

SPRITES are Kyle's SC1 sheet (claude/underwater_art_prompts.md, 9 Dec 2026): assets/creatures/sea_*.png.

LOOT. Rares: one item a kill from five, item level 66 (the brief: sea gear runs 66-69).

GATHERING comes with the sea's own materials (build order step 5).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_tempest_openworld import enrage, stun, shield  # noqa: E402

RARE_LOOT = ROOT / "data/loot/sea_shallows_rare_loot.json"
DIFFICULTY = ROOT / "data/balance/monster_difficulty.json"
LAGOON, REEF = "The Pearl Lagoon", "The Outer Reef"
RARE_ILVL = 66
#: the sea above levelling: the Shallows' row (the Kelp, the Coral and the Abyss will each climb from it)
ZONE_TUNE = {LAGOON: {"damage": 1.12, "health": 1.2}, REEF: {"damage": 1.15, "health": 1.25}}


def T(level):
    return 4 * level - 10


def B(level):
    return int(303 + 4 * (min(level, 47) - 37) + 1.5 * max(0, level - 47))


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
ROSTER = {
    # ================================================================ the Pearl Lagoon
    "Clambed Crab":          ("beast_large", 60, 60, None, "sea_clambed_crab", "bruiser", "physical",
                              ["Pinch", "Shell Crush", "Torn Tendon"], LAGOON),
    "Lagoon Jelly":          ("elemental_caster", 60, 60, None, "sea_lagoon_jelly", "caster", "nature",
                              ["Sting", "Drifting Lash", "Lingering Venom"], LAGOON),
    "Seagrass Ray":          ("beast_fast", 60, 60, None, "sea_seagrass_ray", "beast", "physical",
                              ["Barb", "Sand Flurry", "Barbed Wound"], LAGOON),
    "Pearlthief Murloc":     ("humanoid_warrior", 60, 60, None, "sea_pearlthief_murloc", "warrior", "physical",
                              ["Rusty Spear", "Clamshell Bash", "Hardened Scales"], LAGOON),
    "Murloc Brinecaller":    ("humanoid_caster", 60, 60, None, "sea_murloc_brinecaller", "caster", "frost",
                              ["Brine Bolt", "Tidal Splash", "Chilling Spray"], LAGOON),
    "Blue Hole Moray":       ("beast_fast", 60, 60, None, "sea_blue_hole_moray", "beast", "nature",
                              ["Bite", "Lunge from the Dark", "Shocking Grip"], LAGOON),
    # ---- the Lagoon's rare
    "Old Shellgrin":         ("beast_large", 60, 60, 1.8, "sea_old_shellgrin", "rare", "physical",
                              ["Shellgrin's Claw", "Sand Burst", "Pinned to the Floor", "Older Than the Reef"],
                              LAGOON),
    # ================================================================ the Outer Reef
    "Spur Crab":             ("beast_large", 60, 60, None, "sea_spur_crab", "bruiser", "physical",
                              ["Pinch", "Coral Crush", "Cracked Shell"], REEF),
    "Reef Moray":            ("beast_fast", 60, 60, None, "sea_reef_moray", "beast", "nature",
                              ["Bite", "Lunge", "Shocking Grip"], REEF),
    "Spur Serpent":          ("beast_fast", 60, 60, None, "sea_spur_serpent", "beast", "nature",
                              ["Fangs", "Coil", "Reef Venom"], REEF),
    "Wreck Lurker":          ("beast_large", 60, 60, None, "sea_wreck_lurker", "bruiser", "physical",
                              ["Rend", "Hull-Slam", "Barnacle Rash"], REEF),
    "Barnacled Lurker":      ("beast_large", 60, 60, None, "sea_barnacled_lurker", "bruiser", "shadow",
                              ["Rend", "Silt Cloud", "Something Whispers"], REEF),
    "Brine Court Scout":     ("humanoid_warrior", 60, 60, None, "sea_brine_court_scout", "warrior", "physical",
                              ["Trident Thrust", "Tail Sweep", "Scaled Guard"], REEF),
    "Brine Court Sea-Witch": ("humanoid_caster", 60, 60, None, "sea_brine_court_sea_witch", "caster", "frost",
                              ["Frost Lance", "Undertow", "Chill of the Deep"], REEF),
    # ---- the Reef's rare
    "Ironjaw":               ("beast_fast", 60, 60, 1.8, "sea_ironjaw", "rare", "nature",
                              ["Ironjaw's Bite", "Out of the Groove", "Locked Jaws", "Ninety Years Hungry"], REEF),
}
RARES = {n for n, r in ROSTER.items() if r[3]}


def kit(name):
    """Open-world kits by shape (the Gorge's pattern, carried to 60)."""
    template, lo, hi, mult, _s, shape, school, names, _w = ROSTER[name]
    t = T(hi)
    s = school
    dispel = {"nature": "poison", "shadow": "curse"}.get(s, "magic")
    if shape == "beast":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                dot(names[2], int(t * 0.27), 3, 3, school=s, **({"dispel_type": dispel} if s != "physical" else {}))]
    if shape == "warrior":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.86), cooldown=3, school=s),
                buff(names[2], 6, 3, {"armor": 160})]
    if shape == "caster":
        return [dmg(names[0], t, school=s), dmg(names[1], int(t * 0.84), cooldown=5, school=s, is_aoe=True),
                dot(names[2], int(t * 0.27), 3, 3, school=s, dispel_type=dispel)]
    if shape == "bruiser":
        return [dmg(names[0], t + 6, school=s), dmg(names[1], int(t * 0.84), cooldown=4, school=s, is_aoe=True),
                debuff(names[2], 5, 2, {"dodge_rating": -16}, school=s)]
    b = B(hi)
    last = (shield(names[3], int(b * 1.2), school=s) if s in ("arcane", "frost") else enrage(names[3], int(b * 0.15), s))
    return [dmg(names[0], b, school=s), dmg(names[1], int(b * 0.8), cooldown=4, school=s, is_aoe=True),
            stun(names[2], int(b * 0.85), cooldown=5, school=s), dmg(f"{names[0]}, Again", int(b * 1.7), cooldown=5,
                                                                   school=s), last]


LAGOON_OPEN = {"Clambed Crab": 3, "Seagrass Ray": 3, "Lagoon Jelly": 2}
REEF_OPEN = {"Spur Crab": 3, "Reef Moray": 3, "Spur Serpent": 2}

#: map subzone -> its table. None is a safe subzone: nothing spawns there.
TABLES = {
    LAGOON: {
        "open_zone": LAGOON_OPEN,
        "subzones": {
            "The Pearl Lagoon": LAGOON_OPEN,
            "The Anchor Line": None,                                  # under the platform: the way up stays clear
            "The Clam Beds": {"Clambed Crab": 4, "Pearlthief Murloc": 5, "Murloc Brinecaller": 3},
            "The Seagrass Meadows": {"Seagrass Ray": 5, "Lagoon Jelly": 4},
            "The Blue Holes": {"Blue Hole Moray": 5, "Lagoon Jelly": 3},
            "The Bommie Field": {"Clambed Crab": 4, "Blue Hole Moray": 3, "Seagrass Ray": 2, "Old Shellgrin": 0},
            "The Lagoon Mouth": {"Lagoon Jelly": 4, "Seagrass Ray": 3},
        },
    },
    REEF: {
        "open_zone": REEF_OPEN,
        "subzones": {
            "The Outer Reef": REEF_OPEN,
            "The Back Reef": {"Spur Crab": 4, "Reef Moray": 3, "Spur Serpent": 3},
            "The Brass Graveyard": {"Wreck Lurker": 5, "Barnacled Lurker": 4},
            "The Spurs": {"Reef Moray": 4, "Spur Serpent": 4, "Brine Court Scout": 3, "Ironjaw": 0},
            "The Drop-off": {"Brine Court Scout": 5, "Brine Court Sea-Witch": 4},
        },
    },
}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Old Shellgrin": [
        ("Shellgrin's Carapace Shield", "off_hand", "of the Crusader", ("w", "shield"), "str_int_hybrid"),
        ("Clambed Diver's Wraps", "wrist", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Pearlback Spaulders", "shoulder", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Bommie-Plate Girdle", "waist", "of the Bear", ("a", "plate"), "str_physical"),
        ("Clamdigger's Jerkin", "chest", "of the Tiger", ("a", "leather"), "agi_physical")],
    "Ironjaw": [
        ("Ironjaw's Tooth", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Groove-Runner's Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Eelskin Gloves of the Spurs", "hands", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Reef-Wall Greaves", "feet", "of the Champion", ("a", "plate"), "str_physical"),
        ("Moray-Scale Hauberk", "chest", "of the Prophet", ("a", "mail"), "spi_healer")],
}


def _make_pool(pools, ilvl, prefix):
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows = {}, []
    for who, items in pools.items():
        built = []
        for (name, slot, suffix, typ, template) in items:
            kw = {}
            if typ and typ[0] == "a":
                kw["armor_type"] = typ[1]
            elif typ:
                kw["weapon_type"] = typ[1]
            d = make(name, slot, suffix, ilvl, "", **kw)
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


def check():
    from tools import handbuilt_sea_pearl_lagoon as PL, handbuilt_sea_outer_reef as OR
    bad = []
    for zone, mod in ((LAGOON, PL), (REEF, OR)):
        declared = {s[0] for s in mod.SUBZONES}
        tabled = set(TABLES[zone]["subzones"])
        if declared != tabled:
            bad.append(f"{zone}: subzones and tables disagree: {sorted(declared ^ tabled)}")
        for sub, t in TABLES[zone]["subzones"].items():
            for n in (t or {}):
                if n not in ROSTER:
                    bad.append(f"{zone}/{sub}: {n} isn't in the roster")
                elif ROSTER[n][8] != zone:
                    bad.append(f"{zone}/{sub}: {n} belongs to {ROSTER[n][8]}")
    for n in RARES:
        if n not in RARE_POOLS:
            bad.append(f"rare {n} has no loot")
    spr = (ROOT / "creature_sprites.py").read_text(encoding="utf-8")
    for n, r in ROSTER.items():
        if not (ROOT / f"assets/creatures/{r[4]}.png").exists():
            bad.append(f"{n}: no sprite {r[4]}")
        pat = "^" + n.lower().replace(" ", r"\ ").replace("-", r"\-") + "$"
        if f'(r"{pat}", "{r[4]}")' not in spr:
            bad.append(f"{n}: creature_sprites.py has no exact rule (r\"{pat}\", \"{r[4]}\")")
    return bad


def main():
    rare_loot, rows = _make_pool(RARE_POOLS, RARE_ILVL, "sea_")
    bad = check() + loot_audit(rows)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(enc, raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: ({"name": s, "safe": True, "creatures": {}} if c is None else
                                 {"name": s, "creatures": dict(c)}) for s, c in table["subzones"].items()}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""),
                          encoding="utf-8")

    dd = json.loads(DIFFICULTY.read_text(encoding="utf-8"))
    for zone, row in ZONE_TUNE.items():
        dd["zones"][zone] = dict(row)
    DIFFICULTY.write_text(json.dumps(dd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    out = {"_notes": ("The Shallows' open-world rares (60). ONE item per kill from the rare's five; item_level 66. "
                      "Hand-authored in tools/build_sea_shallows_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    import os
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(RARES)} rares); {len(rows)} rare items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
