#!/usr/bin/env python3
"""The Darklight Abyss's creatures (level 60, elite-heavy): the Glow Plains and the Lantern Trench, their rares, the
Abyss's two leviathans (the Lure and the Trench Ghost) and their loot, encounter tables and difficulty rows. Idempotent.

    PYTHONPATH=. python3 tools/build_sea_abyss_content.py

claude/underwater_zone_brief.md. The hardest of the sea's ground, a clear step over the Coral. Everything here makes its
own light or lives by somebody else's: lanternfish, gulpers, siphonophores, the vents' crawlers and smoke; and the
whisper's own, hinted only: divers it drowned and kept, wisps of wrong light, the things that come up the trench.

THE LEVIATHANS. The brief's two for the Abyss: "an abyssal angler on the glow plains whose lure looks like the Oaren's
lights" (the Lure) and "a ghost leviathan in the trench, the Subnautica nod" (the Trench Ghost). Silent, a group's kill,
each a named boss in EVERY table of its map (the Last Bell excepted), so it can come out of the dark anywhere. Kyle's
LV1 art, six items each at item level 68.

SPRITES: Kyle's AC1 (claude/underwater_abyss_art_prompts.md), cut by tools/slice_sea_sheets.py.

LOOT. Rares: one item a kill from five, item level 68. The leviathans: one from six, item level 68.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_tempest_openworld import enrage, stun, shield  # noqa: E402

RARE_LOOT = ROOT / "data/loot/sea_abyss_rare_loot.json"
DIFFICULTY = ROOT / "data/balance/monster_difficulty.json"
PLAINS, TRENCH = "The Glow Plains", "The Lantern Trench"
RARE_ILVL = 68
LURE, GHOST, COIL_ILVL = "The Lure", "The Trench Ghost", 68
LEVIATHANS = {LURE, GHOST}
#: the Abyss over the Coral (wall 1.28 / 1.45 ... marches 1.34 / 1.55): elite-heavy, a clear step harder
ZONE_TUNE = {PLAINS: {"damage": 1.42, "health": 1.7}, TRENCH: {"damage": 1.48, "health": 1.8}}


def T(level):
    return 4 * level - 10


def B(level):
    return int(303 + 4 * (min(level, 47) - 37) + 1.5 * max(0, level - 47))


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
ROSTER = {
    # ================================================================ the Glow Plains
    "Abyssal Lanternfish":    ("beast_fast", 60, 60, None, "abyss_abyssal_lanternfish", "beast", "arcane",
                               ["Bite", "Lantern Flash", "Dazzled"], PLAINS),
    "Gulper Eel":             ("beast_large", 60, 60, None, "abyss_gulper_eel", "bruiser", "physical",
                               ["Gulp", "Unhinged Jaw", "Swallowed Whole"], PLAINS),
    "Vent Crawler":           ("beast_large", 60, 60, None, "abyss_vent_crawler", "bruiser", "fire",
                               ["Scalding Claw", "Vent-Heated Shell", "Scalded"], PLAINS),
    "Darklight Siphonophore": ("beast_fast", 60, 60, None, "abyss_darklight_siphonophore", "caster", "arcane",
                               ["Stinging Chain", "Darklight Pulse", "Paralysing Sting"], PLAINS),
    "Drowned Deepcaller":     ("undead_warrior", 60, 60, None, "abyss_drowned_deepcaller", "warrior", "shadow",
                               ["Rusted Knife", "Drowning Grip", "The Whisper Speaks"], PLAINS),
    "Smoker Elemental":       ("elemental_caster", 60, 60, None, "abyss_smoker_elemental", "caster", "fire",
                               ["Black Smoke", "Vent Burst", "Boiling Water"], PLAINS),
    "The Vent King":          ("beast_large", 60, 60, 1.8, "abyss_the_vent_king", "rare", "fire",
                               ["Chimney Claw", "Black Smoker", "Scalded to the Shell", "King of the Vents"], PLAINS),
    LURE:                     ("beast_large", 60, 60, 5.0, "lev_abyssal_angler", "rare", "arcane",
                               ["The Lure's Light", "Jaws Out of the Dark", "Drawn In", "Never a Sound"], PLAINS),
    # ================================================================ the Lantern Trench
    "Trench Hagfish":         ("beast_fast", 60, 60, None, "abyss_trench_hagfish", "beast", "nature",
                               ["Rasp", "Slime Cloud", "Knotted"], TRENCH),
    "Whisperspawn":           ("elemental_caster", 60, 60, None, "abyss_whisperspawn",
                               "caster", "shadow", ["Grasping Murmur", "The Voice Under", "Whispered To"], TRENCH),
    "Drowned Thrall":         ("undead_warrior", 60, 60, None, "abyss_drowned_thrall", "warrior", "shadow",
                               ["Drowned Fists", "Cold Embrace", "Kept"], TRENCH),
    "Whisper Wisp":           ("elemental_caster", 60, 60, None, "abyss_whisper_wisp", "caster", "shadow",
                               ["Wrong Light", "Lure Astray", "Lost in the Dark"], TRENCH),
    "Trench Horror":          ("elemental_bruiser", 60, 60, None, "abyss_trench_horror", "bruiser", "shadow",
                               ["Crushing Coil", "Up From Below", "Pinned to the Ledge"], TRENCH),
    "The Hollow Diver":       ("undead_warrior", 60, 60, 1.8, "abyss_the_hollow_diver", "rare", "shadow",
                               ["Diver's Knife", "Last Breath", "He Went Down First", "What He Heard"], TRENCH),
    GHOST:                    ("beast_large", 60, 60, 5.0, "lev_trench_ghost", "rare", "frost",
                               ["Out of the Trench", "Pale Coils", "Taken Down", "Never a Sound"], TRENCH),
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


PLAINS_OPEN = {"Abyssal Lanternfish": 3, "Gulper Eel": 3, "Darklight Siphonophore": 2}
TRENCH_OPEN = {"Trench Hagfish": 3, "Drowned Thrall": 3}

#: map subzone -> its table. None is a safe subzone. Each map's leviathan (weight 0, a boss) is in every table but the
#: bell's: it comes out of the dark anywhere.
TABLES = {
    PLAINS: {
        "open_zone": PLAINS_OPEN,
        "subzones": {
            "The Glow Plains": dict(PLAINS_OPEN, **{LURE: 0}),
            "The Last Bell": None,                                    # the waystation stays clear
            "The Glowfields": {"Abyssal Lanternfish": 4, "Darklight Siphonophore": 3, "Gulper Eel": 2, LURE: 0},
            "The Vent Fields": {"Vent Crawler": 5, "Smoker Elemental": 3, "The Vent King": 0, LURE: 0},
            "The Rift": {"Gulper Eel": 4, "Darklight Siphonophore": 3, LURE: 0},
            "The Sinkholes": {"Drowned Deepcaller": 4, "Gulper Eel": 3, LURE: 0},
            "The Trench Mouth": {"Drowned Deepcaller": 4, "Abyssal Lanternfish": 3, "Drowned Thrall": 2, LURE: 0},  # thralls climb up out of the trench (and drop cloth)
        },
    },
    TRENCH: {
        "open_zone": TRENCH_OPEN,
        "subzones": {
            "The Lantern Trench": dict(TRENCH_OPEN, **{GHOST: 0}),
            "The Trench Lip": {"Trench Hagfish": 4, "Drowned Thrall": 3, GHOST: 0},
            "The Descent": {"Drowned Thrall": 4, "Whisper Wisp": 3, "Trench Hagfish": 2, GHOST: 0},
            "The Ghost's Hollow": {"Whisper Wisp": 4, "Trench Horror": 2, GHOST: 0},
            "The Whispering Ledges": {"Whisperspawn": 4, "Trench Horror": 3, "The Hollow Diver": 0, GHOST: 0},
            "The Lantern Floor": {"Whisperspawn": 4, "Drowned Thrall": 3, GHOST: 0},
        },
    },
}

#: rare -> its pool (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "The Vent King": [
        ("Chimney-Claw Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Vent King's Carapace", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Black Smoker Cowl", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Scalded Shell Spaulders", "shoulder", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Ventglass Rod", "main_hand", "of the Prophet", ("w", "mace_1h"), "spi_healer")],
    "The Hollow Diver": [
        ("The Hollow Diver's Knife", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Drowned Diver's Weights", "waist", "of the Bear", ("a", "plate"), "str_physical"),
        ("Last Breath Wrappings", "wrist", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Deepcaller's Sea-Silk Robe", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Drowned Diver's Fins", "feet", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    LURE: [
        ("Anglerfish Lure Staff", "main_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Angler's Jawbone", "main_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Darklight Lantern-Hide", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Undertow Grips", "hands", "of the Prophet", ("a", "leather"), "spi_healer"),
        ("Abyssal Angler Scales", "legs", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Light-Eater Pauldrons", "shoulder", "of the Bear", ("a", "plate"), "str_physical")],
    GHOST: [
        ("Trench Ghost's Spine", "main_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Pale Coil Belt", "waist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Ghostlight Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Dragged-Under Greaves", "legs", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Trench Fin", "off_hand", "of the Owl", None, "spi_healer"),
        ("Silent Coil Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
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
    from tools import handbuilt_sea_glow_plains as GP, handbuilt_sea_lantern_trench as LT
    bad = []
    for zone, mod in ((PLAINS, GP), (TRENCH, LT)):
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
    rare_loot, rows = _make_pool(RARE_POOLS, lambda n: COIL_ILVL if n in LEVIATHANS else RARE_ILVL, "abyss_")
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

    out = {"_notes": ("The Darklight Abyss's rares (60): ONE item per kill from the rare's five, item_level 68; the Lure and "
                      "the Trench Ghost, the leviathans: one from six at 68. Hand-authored in "
                      "tools/build_sea_abyss_content.py.")}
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
