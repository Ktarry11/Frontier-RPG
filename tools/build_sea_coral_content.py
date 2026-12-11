#!/usr/bin/env python3
"""The Deep Coral's creatures (level 60): the Reef Wall, the Coral Gardens and the Brine Marches, their rares, the Pale
Shark (the Deep Coral's leviathan) and their loot, encounter tables and the Coral's difficulty rows. Idempotent.

    PYTHONPATH=. python3 tools/build_sea_coral_content.py

claude/underwater_zone_brief.md. Harder than the Kelp. The wall has the reef's hunters, sharks, groupers, kraits and
lionfish; the gardens have what eats the coral, and a bleached thing that shouldn't be there (the deep's whisper,
hinted only); the Marches are the Brine Court's, its guard, its casters, its eel-masters and the Throne's sentinels.

THE PALE SHARK. The brief's leviathan for the Coral: "a pale ghost shark the length of a ship, cruising the reef wall",
silent, a group's kill. Like Grandmother Coil, she's a named boss in EVERY ledge's table on the Reef Wall (the Wall-Bell
excepted), so she can come up out of the blue anywhere on the wall. Kyle's LV1 art, six items at item level 68.

SPRITES: Kyle's CC1 (claude/underwater_coral_art_prompts.md), cut by tools/slice_sea_sheets.py.

LOOT. Rares: one item a kill from five, item level 67. The Pale Shark: one from six, item level 68.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_tempest_openworld import enrage, stun, shield  # noqa: E402

RARE_LOOT = ROOT / "data/loot/sea_coral_rare_loot.json"
DIFFICULTY = ROOT / "data/balance/monster_difficulty.json"
WALL, GARD, MARCH = "The Reef Wall", "The Coral Gardens", "The Brine Marches"
RARE_ILVL = 67
COIL, COIL_ILVL = "The Pale Shark", 68
#: the Coral above the Kelp (canopy 1.18 / 1.3 ... holdfasts 1.25 / 1.4), climbing toward the throne
ZONE_TUNE = {WALL: {"damage": 1.28, "health": 1.45}, GARD: {"damage": 1.3, "health": 1.5},
             MARCH: {"damage": 1.34, "health": 1.55}}


def T(level):
    return 4 * level - 10


def B(level):
    return int(303 + 4 * (min(level, 47) - 37) + 1.5 * max(0, level - 47))


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
ROSTER = {
    # ================================================================ the Reef Wall
    "Reef Shark":             ("beast_fast", 60, 60, None, "coral_reef_shark", "beast", "physical",
                               ["Bite", "Out of the Blue", "Torn Open"], WALL),
    "Wall Grouper":           ("beast_large", 60, 60, None, "coral_wall_grouper", "bruiser", "physical",
                               ["Gulp", "Jaw-Snap", "Half-Swallowed"], WALL),
    "Banded Sea Krait":       ("beast_fast", 60, 60, None, "coral_banded_sea_krait", "beast", "nature",
                               ["Fangs", "Banded Strike", "Krait Venom"], WALL),
    "Ledge Lionfish":         ("beast_fast", 60, 60, None, "coral_ledge_lionfish", "beast", "nature",
                               ["Spine", "Fan of Spines", "Lionfish Venom"], WALL),
    "Old Hammerhead":         ("beast_large", 60, 60, 1.8, "coral_old_hammerhead", "rare", "physical",
                               ["The Hammer", "Broadside", "Pinned to the Ledge", "The Hook Still In Him"], WALL),
    COIL:                     ("beast_large", 60, 60, 5.0, "lev_ghost_shark", "rare", "frost",
                               ["Out of the Pale", "The Length of a Ship", "Swallowed by the Blue", "Never a Sound"],
                               WALL),
    # ================================================================ the Coral Gardens
    "Crown-of-Thorns Devourer": ("beast_large", 60, 60, None, "coral_crown_of_thorns_devourer", "bruiser", "nature",
                                 ["Thorn", "Devour the Bed", "Thorn Venom"], GARD),
    "Bumphead Brute":         ("beast_large", 60, 60, None, "coral_bumphead_brute", "bruiser", "physical",
                               ["Headbutt", "Coral-Crush", "Dazed"], GARD),
    "Garden Octopus":         ("beast_fast", 60, 60, None, "coral_garden_octopus", "beast", "shadow",
                               ["Grasp", "Ink Cloud", "Beak Wound"], GARD),
    "Pallid Polyp":           ("elemental_caster", 60, 60, None, "coral_pallid_polyp", "caster", "shadow",
                               ["Pale Lash", "Bleaching Pulse", "The Whisper Under the Coral"], GARD),
    "Brine Court Coral-Cutter": ("humanoid_warrior", 60, 60, None, "coral_brine_court_coral_cutter", "warrior", "physical",
                                 ["Coral Saw", "Hack", "Cutter's Guard"], GARD),
    "Mother Thornback":       ("beast_large", 60, 60, 1.8, "coral_mother_thornback", "rare", "nature",
                               ["Mother's Thorns", "The Slow Devouring", "Pinned in the Bed", "Older Than the Garden"],
                               GARD),
    # ================================================================ the Brine Marches
    "Brine Court Royal Guard": ("humanoid_warrior", 60, 60, None, "coral_brine_court_royal_guard", "warrior", "physical",
                                ["Glaive", "Sweep", "Pearl-Plated"], MARCH),
    "Brine Court Tidecaller": ("humanoid_caster", 60, 60, None, "coral_brine_court_tidecaller", "caster", "frost",
                               ["Tide Bolt", "Undertow", "Drowning Cold"], MARCH),
    "Brine Court Eelmaster":  ("humanoid_warrior", 60, 60, None, "coral_brine_court_eelmaster", "warrior", "nature",
                               ["Barbed Whip", "Set the Eels On", "Eel-Bound"], MARCH),
    "Crowned Eel":            ("beast_fast", 60, 60, None, "coral_crowned_eel", "beast", "nature",
                               ["Bite", "Crown-Spark", "Shocking Grip"], MARCH),
    "Throne Sentinel":        ("elemental_bruiser", 60, 60, None, "coral_throne_sentinel", "bruiser", "physical",
                               ["Coral Blade", "Sentinel's Sweep", "Sundered"], MARCH),
    "Captain Nerezza":        ("humanoid_warrior", 60, 60, 1.8, "coral_captain_nerezza", "rare", "physical",
                               ["Twin Blades", "Red Coral Whirl", "Pinned to the Causeway", "For the Throne"], MARCH),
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


WALL_OPEN = {"Reef Shark": 3, "Wall Grouper": 2, "Banded Sea Krait": 3}
GARD_OPEN = {"Bumphead Brute": 3, "Garden Octopus": 3, "Crown-of-Thorns Devourer": 2}
MARCH_OPEN = {"Brine Court Royal Guard": 3, "Crowned Eel": 3}

#: map subzone -> its table. None is a safe subzone. The Pale Shark (weight 0, a boss) is on every ledge: she roams.
TABLES = {
    WALL: {
        "open_zone": WALL_OPEN,
        "subzones": {
            "The Reef Wall": dict(WALL_OPEN, **{COIL: 0}),
            "The Lip": {"Banded Sea Krait": 4, "Ledge Lionfish": 3, COIL: 0},
            "The Wall-Bell": None,                                    # the waystation stays clear
            "The Fan Ledges": {"Ledge Lionfish": 4, "Wall Grouper": 3, COIL: 0},
            "The Shark's Run": {"Reef Shark": 5, "Banded Sea Krait": 3, "Old Hammerhead": 0, COIL: 0},
            "The Swim-Through": {"Banded Sea Krait": 4, "Wall Grouper": 3, "Brine Court Scout": 2, COIL: 0},  # the Court scouts the wall (and drops cloth)
            "The Foot of the Wall": {"Wall Grouper": 4, "Reef Shark": 3, COIL: 0},
        },
    },
    GARD: {
        "open_zone": GARD_OPEN,
        "subzones": {
            "The Coral Gardens": GARD_OPEN,
            "The Garden Gate": {"Bumphead Brute": 4, "Garden Octopus": 3},
            "The Tended Beds": {"Crown-of-Thorns Devourer": 5, "Brine Court Coral-Cutter": 3, "Bumphead Brute": 2,
                                "Mother Thornback": 0},
            "The Lantern Grove": None,                                # the Oaren's own
            "The Spawning Terraces": {"Garden Octopus": 4, "Brine Court Coral-Cutter": 4},
            "The Lightless Shelf": {"Pallid Polyp": 5, "Garden Octopus": 2},
        },
    },
    MARCH: {
        "open_zone": MARCH_OPEN,
        "subzones": {
            "The Brine Marches": MARCH_OPEN,
            "The Pickets": {"Brine Court Royal Guard": 4, "Crowned Eel": 3},
            "The Spawning Pens": {"Brine Court Eelmaster": 5, "Crowned Eel": 4},
            "The Barracks of the Crowned Eel": {"Brine Court Royal Guard": 5, "Brine Court Tidecaller": 3,
                                                "Captain Nerezza": 0},
            "The Crowned Way": {"Throne Sentinel": 4, "Brine Court Tidecaller": 3},
            "The Throne Door": {"Throne Sentinel": 4, "Brine Court Royal Guard": 3},
        },
    },
}

#: rare -> its pool (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Old Hammerhead": [
        ("Hammerhead's Broken Hook", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Sharkskin Ledge-Runner's Vest", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Wall-Diver's Wrap", "waist", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Hammerhead Greaves", "legs", "of the Bear", ("a", "plate"), "str_physical"),
        ("Blue-Deep Coif", "head", "of the Owl", ("a", "mail"), "spi_healer")],
    "Mother Thornback": [
        ("Thornback's Crown", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Garden-Keeper's Spaulders", "shoulder", "of the Prophet", ("a", "leather"), "spi_healer"),
        ("Thorn-Studded Handguards", "hands", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Coralbed Sabatons", "feet", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Mother's Thorn", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical")],
    "Captain Nerezza": [
        ("Nerezza's Red Coral Blade", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Captain's Crowned Cloak", "back", "of the Champion", None, "str_physical"),
        ("Causeway Captain's Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Tidecaller's Sea-Silk Gloves", "hands", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Red Coral Bracers", "wrist", "of the Bear", ("a", "plate"), "str_physical"),
        ][:5],
    COIL: [
        ("Spine of the Pale Shark", "main_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Pale Shark's Hide", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Ghostfin Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Tooth of the Blue", "main_hand", "of the Owl", ("w", "mace_1h"), "spi_healer"),
        ("Ship-Length Scale Leggings", "legs", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Pale Shark Battlegirdle", "waist", "of the Bear", ("a", "plate"), "str_physical")],
}


def _make_pool(pools, ilvl_of, prefix):
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows = {}, []
    for who, items in pools.items():
        ilvl = ilvl_of(who)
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
    from tools import handbuilt_sea_reef_wall as RW, handbuilt_sea_coral_gardens as CG, handbuilt_sea_brine_marches as BM
    bad = []
    for zone, mod in ((WALL, RW), (GARD, CG), (MARCH, BM)):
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
    rare_loot, rows = _make_pool(RARE_POOLS, lambda n: COIL_ILVL if n == COIL else RARE_ILVL, "coral_")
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

    out = {"_notes": ("The Deep Coral's rares (60): ONE item per kill from the rare's five, item_level 67; the Pale Shark, "
                      "the leviathan: one from six at 68. Hand-authored in tools/build_sea_coral_content.py.")}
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
