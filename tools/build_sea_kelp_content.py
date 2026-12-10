#!/usr/bin/env python3
"""The Kelp Forest's creatures (level 60): the Sunlit Canopy, the Kelp Halls and the Holdfasts, their rares, Grandmother
Coil (the Kelp Forest's leviathan) and their loot, encounter tables and the Kelp's difficulty rows. Idempotent.

    PYTHONPATH=. python3 tools/build_sea_kelp_content.py

claude/underwater_zone_brief.md. Harder than the Shallows and harder again toward the floor. The canopy has the forest's
own beasts and a murloc tribe in the Tangle; the halls have the Coil's young, morays, lurkers and the Brine Court's
stalkers; the floor is the Court's, round its two outposts.

GRANDMOTHER COIL. The brief's leviathan for the Kelp: "a vast eel-serpent coiling through the kelp halls", silent
("you wont hear the leviathans"), "killable world bosses with a group". The game has no roaming bosses, so she's a named
boss in EVERY hall's table: the rare roll can bring her up anywhere in the Halls, unannounced, and that's the roam.
Her multiplier is a group's (5.0), and her loot is six pieces at item level 68.

SPRITES: game and Shallows sprites stand in until the Kelp's creature sheet (claude/underwater_art_prompts.md); Grandmother
Coil is Kyle's LV1 leviathan.

LOOT. Rares: one item a kill from five, item level 66. Grandmother Coil: one from six, item level 68.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_tempest_openworld import enrage, stun, shield  # noqa: E402

RARE_LOOT = ROOT / "data/loot/sea_kelp_rare_loot.json"
DIFFICULTY = ROOT / "data/balance/monster_difficulty.json"
CAN, HALLS, HOLD = "The Sunlit Canopy", "The Kelp Halls", "The Holdfasts"
RARE_ILVL = 66
COIL, COIL_ILVL = "Grandmother Coil", 68
#: the Kelp above the Shallows (lagoon 1.12 / 1.2, reef 1.15 / 1.25), climbing toward the floor
ZONE_TUNE = {CAN: {"damage": 1.18, "health": 1.3}, HALLS: {"damage": 1.22, "health": 1.35},
             HOLD: {"damage": 1.25, "health": 1.4}}


def T(level):
    return 4 * level - 10


def B(level):
    return int(303 + 4 * (min(level, 47) - 37) + 1.5 * max(0, level - 47))


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
ROSTER = {
    # ================================================================ the Sunlit Canopy
    "Bladder Jelly":          ("elemental_caster", 60, 60, None, "sea_lagoon_jelly", "caster", "nature",
                               ["Sting", "Gas Burst", "Bladder Venom"], CAN),
    "Kelp Crab":              ("beast_large", 60, 60, None, "sea_spur_crab", "bruiser", "physical",
                               ["Pinch", "Frond Snip", "Torn Tendon"], CAN),
    "Frond Ray":              ("beast_fast", 60, 60, None, "sea_seagrass_ray", "beast", "physical",
                               ["Barb", "Frond Flurry", "Barbed Wound"], CAN),
    "Kelpstrider Murloc":     ("humanoid_warrior", 60, 60, None, "murloc_3", "warrior", "physical",
                               ["Bone Spear", "Stalk Swing", "Kelp-Wrapped"], CAN),
    "Murloc Bladdercaller":   ("humanoid_caster", 60, 60, None, "murloc_4", "caster", "frost",
                               ["Brine Bolt", "Bladder Pop", "Chilling Spray"], CAN),
    "The Drifting Queen":     ("elemental_caster", 60, 60, 1.8, "sk_cloud_jelly", "rare", "nature",
                               ["The Queen's Sting", "Veil of Tendrils", "Paralysed", "Drifting On"], CAN),
    # ================================================================ the Kelp Halls
    "Hall Moray":             ("beast_fast", 60, 60, None, "sea_blue_hole_moray", "beast", "nature",
                               ["Bite", "Out of the Stalks", "Shocking Grip"], HALLS),
    "Kelp Lurker":            ("beast_large", 60, 60, None, "tide_lurker_2", "bruiser", "physical",
                               ["Rend", "Stalk-Slam", "Tangled"], HALLS),
    "Coilspawn":              ("beast_fast", 60, 60, None, "az_serpent_hatchling", "beast", "nature",
                               ["Fangs", "Coil", "Young Venom"], HALLS),
    "Kelp Stalker":           ("humanoid_warrior", 60, 60, None, "fe_naga_raider", "warrior", "physical",
                               ["Barbed Trident", "Tail Lash", "Kelp-Cloaked"], HALLS),
    "Seven-Fangs":            ("beast_fast", 60, 60, 1.8, "serpent_2", "rare", "nature",
                               ["Seven Fangs", "Whip Through the Kelp", "Venom-Locked", "Older Than the Halls"],
                               HALLS),
    COIL:                     ("beast_large", 60, 60, 5.0, "lev_kelp_serpent", "rare", "nature",
                               ["The Coil Closes", "Thrash of the Ages", "Swallowed Whole", "Grandmother's Patience"],
                               HALLS),
    # ================================================================ the Holdfasts
    "Silt Eel":               ("beast_fast", 60, 60, None, "eel_electric_2", "beast", "nature",
                               ["Bite", "Out of the Silt", "Shocking Grip"], HOLD),
    "Holdfast Crawler":       ("beast_large", 60, 60, None, "fe_makrura", "bruiser", "physical",
                               ["Claw", "Root-Crush", "Cracked Shell"], HOLD),
    "Brine Court Myrmidon":   ("humanoid_warrior", 60, 60, None, "naga_myrmidon_1", "warrior", "physical",
                               ["Crowned Trident", "Shield Bash", "Court Discipline"], HOLD),
    "Brine Court Siren":      ("humanoid_caster", 60, 60, None, "az_naga_siren", "caster", "shadow",
                               ["Siren's Note", "Drowning Song", "Enthralled"], HOLD),
    "Brine Court Tidehunter": ("humanoid_warrior", 60, 60, None, "az_naga_tidehunter", "warrior", "frost",
                               ["Tide-Spear", "Riptide", "Tidehunter's Guard"], HOLD),
    "Commander Ithrissa":     ("humanoid_warrior", 60, 60, 1.8, "az_naga_royal_guard", "rare", "frost",
                               ["Ithrissa's Trident", "Wall of Brine", "Pinned to the Floor", "For the Queen"], HOLD),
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


CAN_OPEN = {"Kelp Crab": 3, "Frond Ray": 3, "Bladder Jelly": 2}
HALLS_OPEN = {"Hall Moray": 3, "Coilspawn": 3, "Kelp Lurker": 2}
HOLD_OPEN = {"Silt Eel": 3, "Holdfast Crawler": 3}

#: map subzone -> its table. None is a safe subzone. Grandmother Coil (weight 0, a boss) is in every hall: she roams.
TABLES = {
    CAN: {
        "open_zone": CAN_OPEN,
        "subzones": {
            "The Sunlit Canopy": CAN_OPEN,
            "The Air-Bell": None,                                     # the waystation stays clear
            "The Landing": {"Kelp Crab": 4, "Frond Ray": 3},
            "The Bladder Fields": {"Bladder Jelly": 5, "Kelp Crab": 3, "The Drifting Queen": 0},
            "The Sunshafts": {"Frond Ray": 5, "Kelpstrider Murloc": 3},
            "The Tangle": {"Kelpstrider Murloc": 5, "Murloc Bladdercaller": 4},
            "The Way Down": {"Bladder Jelly": 3, "Frond Ray": 3},
        },
    },
    HALLS: {
        "open_zone": HALLS_OPEN,
        "subzones": {
            "The Kelp Halls": dict(HALLS_OPEN, **{COIL: 0}),
            "The Gate of Stalks": {"Hall Moray": 4, "Coilspawn": 3, COIL: 0},
            "The Cathedral": {"Kelp Lurker": 4, "Hall Moray": 3, "Kelp Stalker": 2, COIL: 0},
            "The Bladder Grotto": {"Kelp Lurker": 4, "Coilspawn": 3, COIL: 0},
            "The Long Hall": {"Kelp Stalker": 5, "Hall Moray": 3, "Seven-Fangs": 0, COIL: 0},
            "The Serpent's Coil": {"Coilspawn": 5, "Kelp Lurker": 3, COIL: 0},
            "The Hollow": {"Kelp Stalker": 4, "Kelp Lurker": 3, COIL: 0},
        },
    },
    HOLD: {
        "open_zone": HOLD_OPEN,
        "subzones": {
            "The Holdfasts": HOLD_OPEN,
            "The Root-Stair": {"Silt Eel": 4, "Holdfast Crawler": 3},
            "The Crowned Eel Camp": {"Brine Court Myrmidon": 5, "Brine Court Siren": 4, "Commander Ithrissa": 0},
            "The Tide-Spire Outpost": {"Brine Court Tidehunter": 5, "Brine Court Siren": 3},
            "The Silt Fields": {"Holdfast Crawler": 5, "Silt Eel": 3},
            "The Brink": {"Brine Court Myrmidon": 3, "Silt Eel": 3, "Holdfast Crawler": 2},
        },
    },
}

#: rare -> its pool (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "The Drifting Queen": [
        ("Veil of the Drifting Queen", "back", "of the Invoker", None, "int_caster"),
        ("Bladder-Silk Robe", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Tendril-Wrapped Grips", "hands", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Canopy-Light Coif", "head", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Gasbladder Girdle", "waist", "of the Bear", ("a", "plate"), "str_physical")],
    "Seven-Fangs": [
        ("Seventh Fang", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Hallrunner's Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Serpentscale Leggings", "legs", "of the Owl", ("a", "mail"), "spi_healer"),
        ("Coilwatch Cuffs", "wrist", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Fangbreaker Pauldrons", "shoulder", "of the Gorilla", ("a", "plate"), "str_int_hybrid")],
    "Commander Ithrissa": [
        ("Ithrissa's Crowned Trident", "main_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Brine Court Officer's Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Tide-Spire Jerkin", "chest", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Court-Forged Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Eel-Crest Hauberk", "chest", "of the Tiger", ("a", "mail"), "agi_physical")],
    COIL: [
        ("Grandmother's Patience", "main_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Coilscale Battleplate", "chest", "of the Champion", ("a", "plate"), "str_physical"),
        ("Fang of the Coil", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Coil-Hide Leggings", "legs", "of the Owl", ("a", "leather"), "spi_healer"),
        ("Shed Skin of the Coil", "back", "of the Wolf", None, "agi_int_hybrid"),
        ("Kelpwoven Coil Vestments", "chest", "of the Prophet", ("a", "cloth"), "spi_healer")],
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
    from tools import handbuilt_sea_sunlit_canopy as SC, handbuilt_sea_kelp_halls as KH, handbuilt_sea_holdfasts as HF
    bad = []
    for zone, mod in ((CAN, SC), (HALLS, KH), (HOLD, HF)):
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
    rare_loot, rows = _make_pool(RARE_POOLS, lambda n: COIL_ILVL if n == COIL else RARE_ILVL, "kelp_")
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

    out = {"_notes": ("The Kelp Forest's rares (60): ONE item per kill from the rare's five, item_level 66; Grandmother "
                      "Coil, the leviathan: one from six at 68. Hand-authored in tools/build_sea_kelp_content.py.")}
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
