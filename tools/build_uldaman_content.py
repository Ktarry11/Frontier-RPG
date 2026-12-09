#!/usr/bin/env python3
"""Uldaman, the Badlands' dungeon: creatures, fighting kits, encounter tables, zone levels and boss loot. Idempotent.

    PYTHONPATH=. python3 tools/build_uldaman_content.py

The maps are tools/handbuilt_uldaman.py; the rules each boss plays by are combat/encounters/uldaman.py; the lore is
data/atlas/lore.json. claude/badlands_gorge_steppes_brief.md: "Uldaman (dungeon, about 40-45, 4-6 bosses): the vault
that woke. Its records describe a world that isn't Azeroth (no hint of why)".

    THE EXCAVATION          Revelosh 40 | Galgann Firehammer 41 | Ironaya 42 (the floor's last)
    THE HALL OF RECORDS     The Obsidian Sentinel 43 | The Archivist 44 | Archaedas 45 (the last)

THE NUMBERS are Scarlet Monastery's, the dungeon on the same rung of the ladder (30-42): boss basic 10L - 40, trash
basic 4L - 10, boss health 2.5 a boss and 2.8 the last of a floor. Every boss carries something dangerous
(tools/qa_dungeon_boss_turns.py).

LOOT. Four items a boss, item level = boss level + 3, spread over every armour type and the six stat templates.

REPUTATION. Every boss kill pays Orgrimmar (Kargath's faction), the road to exalted.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_plaguelands_dungeons_content import opener, stun_hit, shell, heal, hit_with  # noqa: E402
from tools import handbuilt_uldaman as U  # noqa: E402

LOOT = ROOT / "data/loot/uldaman_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
FACTIONS = ROOT / "data/factions/factions.json"
E1, E2 = U.EXC, U.HALL
ZONE_LEVELS = {E1: [40, 43], E2: [43, 45]}


def B(level):
    return 10 * level - 40


def T(level):
    return 4 * level - 10


#: name -> (template, lo, hi, boss multiplier or None, sprite, floors it walks)
ROSTER = {
    # ---- the Excavation: the troggs out of the deep galleries, the Shadowforge, and the first of the vault's earthen
    "Stonevault Ambusher":        ("humanoid_rogue", 40, 41, None, "trogg", (E1,)),
    "Stonevault Oracle":          ("humanoid_caster", 40, 41, None, "trogg", (E1,)),
    "Stonevault Brute":           ("humanoid_warrior", 40, 42, None, "trogg", (E1,)),
    "Shadowforge Surveyor":       ("humanoid_warrior", 41, 42, None, "dark_iron_digger", (E1,)),
    "Shadowforge Sharpshooter":   ("humanoid_ranged", 41, 42, None, "dark_iron_cutthroat", (E1,)),
    "Earthen Custodian":          ("elemental_bruiser", 41, 42, None, "kh_temple_guardian", (E1,)),
    "Revelosh":                   ("humanoid_caster", 40, 40, 2.5, "uld_revelosh", (E1,)),
    "Galgann Firehammer":         ("humanoid_warrior", 41, 41, 2.5, "uld_galgann_firehammer", (E1,)),
    "Ironaya":                    ("elemental_bruiser", 42, 42, 2.8, "uld_ironaya", (E1,)),
    # ---- the Hall of Records: the vault's keepers, still at work
    "Stone Steward":              ("elemental_bruiser", 43, 44, None, "kh_stonewarden", (E2,)),
    "Vault Warder":               ("elemental_bruiser", 43, 45, None, "kh_sentinel_construct", (E2,)),
    "Record Keeper":              ("elemental_caster", 43, 45, None, "titan_stone_keeper", (E2,)),
    "Waking Earthen":             ("elemental_bruiser", 44, 45, None, "st_pumice_golem", (E2,)),
    "The Obsidian Sentinel":      ("elemental_bruiser", 43, 43, 2.5, "uld_obsidian_sentinel", (E2,)),
    "The Archivist":              ("elemental_caster", 44, 44, 2.5, "uld_the_archivist", (E2,)),
    "Archaedas":                  ("elemental_bruiser", 45, 45, 2.8, "uld_archaedas", (E2,)),
}
BOSSES = [n for n, r in ROSTER.items() if r[3]]
FINALS = {E1: "Ironaya", E2: "Archaedas"}


def summon(name, creature, cooldown, max_alive, max_casts):
    return dict(name=name, kind="summon", amount=0, cooldown=cooldown, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature),
                        "count": 1, "level_offset": -1, "max_alive": max_alive, "max_casts": max_casts})


def phase(name, level, school="physical", hp=0.35, pct=40):
    return dict(name=name, kind="buff", amount=0, cooldown=99, mana_cost=0, school=school, duration=30,
                self_only=True, hp_below=hp, stat_mods={"attack_power": int(B(level) * pct / 100)})


def last_gasp(name, level, school="physical", mult=1.6):
    return dict(dmg(name, int(B(level) * mult), cooldown=99, school=school, is_aoe=True), hp_below=0.3)


def boss_kit(level, school, basic, second, heavy, spread, mechanic, phase_name, *, signature, aoe=True, extra=()):
    b = B(level)
    kit = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
           dmg(heavy, int(b * 1.3), cooldown=4, school=school)]
    kit.append(dmg(spread, int(b * 0.68), cooldown=5, school=school, is_aoe=True) if aoe
               else dot(spread, int(b * 0.36), 5, 4, school=school))
    if mechanic:
        kit.append(mechanic)
    kit.extend(extra)
    kit.extend(signature)
    kit.append(phase(phase_name, level, school))
    return kit


def kits():
    k = {}
    t = T
    # ---- the Excavation's trash
    k["Stonevault Ambusher"] = [dmg("Jagged Club", t(41)), dmg("From Behind", int(t(41) * 0.9), cooldown=3),
                                dot("Rusted Shiv", int(t(41) * 0.26), 3, 3)]
    k["Stonevault Oracle"] = [dmg("Earth Shock", t(41), school="nature"),
                              dmg("Stone Spray", int(t(41) * 0.64), cooldown=5, school="nature", is_aoe=True),
                              heal("Mud Poultice", int(t(41) * 1.4), school="nature")]
    k["Stonevault Brute"] = [dmg("Stone Maul", t(42) + 6), dmg("Ground Smash", int(t(42) * 0.64), cooldown=5,
                                                               is_aoe=True),
                             buff("Thick Skull", 6, 3, {"armor": 160})]
    k["Shadowforge Surveyor"] = [dmg("Survey Pick", t(42)), dmg("Shoulder Charge", int(t(42) * 0.86), cooldown=3),
                                 debuff("Marked for the Dig", 5, 3, {"dodge_rating": -16})]
    k["Shadowforge Sharpshooter"] = [dmg("Blunderbuss", t(42)), dmg("Scattershot", int(t(42) * 0.64), cooldown=5,
                                                                    is_aoe=True),
                                     dot("Powder Burn", int(t(42) * 0.26), 3, 3, school="fire", dispel_type="magic")]
    k["Earthen Custodian"] = [dmg("Stone Fist", t(42) + 6), dmg("Custodian's Sweep", int(t(42) * 0.64), cooldown=5,
                                                                is_aoe=True),
                              stun_hit("Hold Still", int(t(42) * 0.6), cooldown=6)]
    # ---- the Hall's trash
    k["Stone Steward"] = [dmg("Stone Fist", t(44) + 6), dmg("Tidying Sweep", int(t(44) * 0.64), cooldown=5,
                                                            is_aoe=True),
                          buff("Granite Skin", 6, 3, {"armor": 180})]
    k["Vault Warder"] = [dmg("Warding Strike", t(45) + 6), dmg("Ward Pulse", int(t(45) * 0.64), cooldown=5,
                                                               school="arcane", is_aoe=True),
                         stun_hit("Sealed In", int(t(45) * 0.6), cooldown=6, school="arcane")]
    k["Record Keeper"] = [dmg("Cataloguing Beam", t(45), school="arcane"),
                          dot("Recorded", int(t(45) * 0.26), 4, 3, school="arcane", dispel_type="magic"),
                          debuff("Petrifying Light", 5, 3, {"haste": -15}, school="arcane")]
    k["Waking Earthen"] = [dmg("Sandstone Fist", t(45) + 6), dmg("Shake Off the Dust", int(t(45) * 0.64),
                                                                 cooldown=5, is_aoe=True),
                           buff("Waking Anger", 6, 3, {"attack_power": 40})]
    # ---- the Excavation's bosses
    k["Revelosh"] = boss_kit(                    # the troggs' shaman, who talks to the rock and it answers
        40, "nature", "Earthen Rod", "Lightning Bolt", "Chain Lightning", "Stone Spray",
        stun_hit("The Rock Holds You", int(B(40) * 0.7), cooldown=6, school="nature"), "The Deep Answers",
        extra=[summon("Up From the Galleries", "Stonevault Brute", 5, 2, 4)],
        signature=[dmg("Earthquake", int(B(40) * 1.2), cooldown=6, school="nature", is_aoe=True),
                   last_gasp("The Galleries Collapse", 40, "nature")])
    k["Galgann Firehammer"] = boss_kit(          # the Shadowforge's foreman, who came for the vault's iron
        41, "fire", "Firehammer", "Amplify Flames", "Fire Nova", "Flame Spike",
        hit_with("Branded", int(B(41) * 0.7), {"healing_power": -40}, 3, school="fire", cooldown=5),
        "Stoke the Forge",
        extra=[shell("Forged Plate", 6, 3, int(B(41) * 1.3), school="fire")],
        signature=[dmg("Molten Swing", int(B(41) * 2.0), cooldown=6, school="fire"),
                   dot("Burning Slag", int(B(41) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["Ironaya"] = boss_kit(                     # the stone keeper at the sealed stair, the first thing in here that woke
        42, "physical", "Stone Fist", "Arcing Smash", "Knock Away", "War Stomp",
        stun_hit("Turned to Stone", int(B(42) * 0.75), cooldown=6, school="arcane"), "The Stair Stays Shut",
        extra=[summon("Custodians, Wake", "Earthen Custodian", 5, 2, 4)],
        signature=[dmg("Every Fist at Once", int(B(42) * 1.2), cooldown=6, is_aoe=True),
                   dmg("Ironaya's Verdict", int(B(42) * 2.0), cooldown=6),
                   last_gasp("Shatter the Stair", 42, "physical", mult=1.7)])
    # ---- the Hall's bosses
    k["The Obsidian Sentinel"] = boss_kit(       # cracks off shards of itself, and they come back
        43, "arcane", "Crystal Fist", "Shard Spray", "Obsidian Crush", "Splinter Burst",
        stun_hit("Encased", int(B(43) * 0.7), cooldown=6, school="arcane"), "Pulled Back Together",
        extra=[shell("Reform", 6, 3, int(B(43) * 1.3), school="arcane")],
        signature=[dmg("A Thousand Shards", int(B(43) * 1.2), cooldown=6, school="arcane", is_aoe=True),
                   dot("Splinters", int(B(43) * 0.5), 5, 4, dispel_type="bleed")])
    k["The Archivist"] = boss_kit(               # writes you down, and what it writes, you become
        44, "arcane", "Stylus", "Entry", "Correction", "Reading Aloud",
        hit_with("Written Down", int(B(44) * 0.7), {"haste": -15, "spell_power": -40}, 3, school="arcane",
                 cooldown=5),
        "The Record Is Closed",
        extra=[heal("Revise the Record", int(B(44) * 1.2), cooldown=6, school="arcane")],
        signature=[dmg("Filed Away", int(B(44) * 1.3), cooldown=6, school="arcane", is_aoe=True),
                   dmg("Struck From the Record", int(B(44) * 2.0), cooldown=6, school="arcane")])
    k["Archaedas"] = boss_kit(                   # the vault's maker-keeper, who wakes the rest
        45, "physical", "Maker's Fist", "Ground Tremor", "Stone Wrath", "Wake the Vault",
        stun_hit("Held in the Stone", int(B(45) * 0.75), cooldown=6, school="arcane"), "Every Keeper Wakes",
        extra=[summon("Rise, Stewards", "Stone Steward", 4, 2, 5),
               hit_with("Earthen Judgement", int(B(45) * 0.7), {"healing_power": -60, "haste": -10}, 3,
                        school="arcane", cooldown=5)],
        signature=[dmg("The Vault Shakes", int(B(45) * 1.3), cooldown=6, is_aoe=True),
                   dmg("Maker's Wrath", int(B(45) * 2.0), cooldown=6),
                   last_gasp("Everything in the Record", 45, "arcane", mult=1.8)])
    return k


#: boss -> [(item, slot, suffix, (a|w, type) or None, stat template)], four each, spread over every type
POOLS = {
    "Revelosh": [
        ("Revelosh's Earthen Rod", "main_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Trogg-Oracle Bracers", "wrist", "of the Prophet", ("a", "leather"), "spi_healer"),
        ("Deep Gallery Boots", "feet", "of the Bear", ("a", "plate"), "str_physical"),
        ("Stonevault Fetish", "neck", "of the Hunt", None, "agi_physical")],
    "Galgann Firehammer": [
        ("Galgann's Firehammer", "main_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Shadowforge Forge-Apron", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Slag-Stained Gauntlets", "hands", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Foreman's Ember Band", "ring", "of the Owl", None, "spi_healer")],
    "Ironaya": [
        ("Ironaya's Stair Key", "off_hand", "of the Gladiator", ("w", "shield"), "str_physical"),
        ("Stone-Keeper's Girdle", "waist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Sealed Stair Mantle", "shoulder", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Verdict-Plate Legguards", "legs", "of the Gorilla", ("a", "plate"), "str_int_hybrid")],
    "The Obsidian Sentinel": [
        ("Obsidian Shard Blade", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Reforged Obsidian Helm", "head", "of the Champion", ("a", "plate"), "str_physical"),
        ("Splinter-Woven Cloak", "back", "of the Sorcerer", None, "int_caster"),
        ("Sentinel's Glassy Hauberk", "chest", "of the Prophet", ("a", "mail"), "spi_healer")],
    "The Archivist": [
        ("The Archivist's Stylus", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("Reading Room Robe", "chest", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Tablet-Bearer's Gloves", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Margin-Note Leggings", "legs", "of the Hunt", ("a", "mail"), "agi_physical")],
    "Archaedas": [
        ("Archaedas's Earthen Maul", "main_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Maker-Keeper's Vestments", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Khaz'mul Stoneguard Boots", "feet", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Signet of the Other Record", "ring", "of the Wolf", None, "agi_int_hybrid")],
}


def build_loot():
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows, moved = {}, [], 0
    for b, items in POOLS.items():
        ilvl = ROSTER[b][2] + 3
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
            d["item_id"] = "uld_" + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
                moved += 1
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[b] = built
    return out, rows, moved


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("uldaman_boss_loot.json"):
            continue
        names.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8")))
    return names


def check(k, loot):
    bad = []
    if set(k) != set(ROSTER):
        bad.append(f"kits and roster differ: {sorted(set(k) ^ set(ROSTER))}")
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    for fl in U.FLOORS:
        placed = set(U.BOSSES[fl])
        ours = {n for n in BOSSES if fl in ROSTER[n][5]}
        if placed != ours:
            bad.append(f"{fl}: bosses on the map {sorted(placed)} differ from the roster {sorted(ours)}")
        on_map = {m for p in U._trash(fl) for (_x, _y, m, _l) in p}
        theirs = {n for n, r in ROSTER.items() if fl in r[5] and not r[3]}
        if on_map - theirs:
            bad.append(f"{fl}: trash on the map that isn't this floor's: {sorted(on_map - theirs)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, (_t, lo_, hi_, _m, sprite, _f) in ROSTER.items():
        prior = existing.get(name)
        if prior and prior.get("level_range") != [lo_, hi_]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite}.png").exists():
            bad.append(f"{name}'s sprite {sprite} is not on disk")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    clash = sorted(set(names) & _other_item_names())
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
    return bad


def _write(path, data, raw):
    indent, newline = _detect_format(json.loads(raw), raw)
    path.write_text(json.dumps(data, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")


def main():
    for fl in U.FLOORS:
        U.build_floor(fl)
    k = kits()
    loot, rows, moved = build_loot()
    bad = check(k, loot)
    problems = loot_audit(rows)
    if bad or problems:
        print("FAILED - fix the data, not the check:")
        for b in bad + problems:
            print("  -", b)
        return 1
    creatures = {}
    for name, (template, lo, hi, mult, _s, _f) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): v for n, v in k.items()}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    caves = enc["zones"].setdefault(U.REGION, {"name": U.REGION}).setdefault("caves", {})
    for fl in U.FLOORS:
        caves[fl] = {"name": fl, "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items() if fl in r[5]}}
    _write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    _write(LEVELS, lv, raw)
    raw = FACTIONS.read_text(encoding="utf-8")
    fd = json.loads(raw)
    org = fd["factions"]["orgrimmar"]["dungeon_rep"]["dungeons"]
    for fl in U.FLOORS:
        if fl not in org:
            org.append(fl)
    _write(FACTIONS, fd, raw)
    out = {"_notes": ("Boss loot for Uldaman (40-45), the Badlands' dungeon, two floors off Badlands North. ONE item "
                      "per kill from the boss's four; item_level = boss level + 3. Hand-authored in "
                      "tools/build_uldaman_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import os
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items "
          f"({moved} put on the item curve)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
