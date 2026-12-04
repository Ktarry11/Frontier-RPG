#!/usr/bin/env python3
"""Winterspring's three caves: creatures, kits, encounter tables, zone levels and boss loot. Idempotent.

    PYTHONPATH=. python3 tools/build_winterspring_caves_content.py

The maps are tools/handbuilt_winterspring_caves.py (its docstring has the shapes). Caves, not dungeons: bosses pinned
by the map, trash rolled from the cave's own table under its parent map's "caves", no set packs.

  THE FROSTFIRE GROTTO   55-57  the first Winterfall to go bad, holed up in the steam; the spring's angry water
                                Ragepaw the Steam-Mad; the Scalding Spring (optional)
  THE ICE THISTLE CAVES  56-58  the yetis and the bears that share their cave
                                Matriarch Icemaw; Old Shatterhide (optional)
  THE WINTERFALL DEEPS   58-60  the Winterfall's deep dens, the rot's first home, and the ice beyond. One cave with
                                two doors, so five bosses (Kyle, 4 Dec 2026: "make it have a few boss spawns"):
                                Den-Warden Ursok and the Thaw-Mother (both optional, up either side), Grumbar the
                                Rot-Speaker, Rimecaller Vosh, High Chieftain Snowmaw

THE NUMBERS are Azshara's caves' (the game's 52-58 caves): a boss's basic hit 10L - 200, trash 4L - 10, boss health 2.5
for the ones on the way through and 2.3 for the optional ones. Every boss carries something dangerous, and
tools/qa_dungeon_boss_turns.py holds them to it.

THE SPRITES are the game's own, except Icemaw's and Snowmaw's (Kyle's WD1 sheet, 4 Dec 2026) (Kyle: "Use what we have before adding more art"): the rot furbolgs and shamans from
Azshara and Felwood, the yetis, the cave and fel bears, Stonetalon's steam elemental.

LOOT. Four items a boss, item level = the boss's level + 2 (the caves' lift), spread over every armour type and the six
stat templates. No trinkets.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, loot_audit)
from tools.build_scarlet_monastery_content import opener, stun_hit, heal, hit_with  # noqa: E402
from tools import handbuilt_winterspring_caves as WC  # noqa: E402

LOOT = ROOT / "data/loot/winterspring_caves_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
G_, T_, D_ = WC.GROTTO, WC.THISTLE, WC.DEEPS
ZONE_LEVELS = {G_: [55, 57], T_: [56, 58], D_: [58, 60]}


def BH(level):
    return 10 * level - 200


def T(level):
    return 4 * level - 10


#: name -> (template, lo, hi, boss multiplier or None, sprite, cave)
ROSTER = {
    # ---- the Frostfire Grotto
    "Winterfall Steam-Rager":      ("humanoid_warrior",  55, 56, None, "az_rot_furbolg", G_),
    "Winterfall Hotspring Shaman": ("humanoid_caster",   55, 57, None, "az_rot_shaman", G_),
    "Scaldwater Elemental":        ("elemental_caster",  55, 56, None, "st_steam_elemental", G_),
    "Steamwing Bat":               ("beast_fast",        55, 56, None, "bat", G_),
    "Ragepaw the Steam-Mad":       ("humanoid_warrior",  57, 57, 2.5, "furbolg", G_),
    "The Scalding Spring":         ("elemental_bruiser", 57, 57, 2.3, "elemental_water", G_),
    # ---- the Ice Thistle Caves
    "Ice Thistle Yeti":            ("beast_large",       56, 57, None, "yeti_1", T_),
    "Ice Thistle Matron":          ("beast_large",       57, 58, None, "yeti_1", T_),
    "Rimecave Bear":               ("beast_large",       56, 57, None, "ps_cave_bear", T_),
    "Thistle Cave Prowler":        ("beast_fast",        56, 58, None, "ps_dire_wolf", T_),
    "Matriarch Icemaw":            ("beast_large",       58, 58, 2.5, "wd_matriarch_icemaw", T_),
    "Old Shatterhide":             ("beast_large",       58, 58, 2.3, "yeti_2", T_),
    # ---- the Winterfall Deeps
    "Winterfall Denkeeper":        ("humanoid_warrior",  58, 59, None, "az_rot_furbolg", D_),
    "Winterfall Rotcaller":        ("humanoid_caster",   58, 59, None, "az_rot_shaman", D_),
    "Winterfall Pathfinder":       ("humanoid_ranged",   58, 60, None, "furbolg", D_),
    "Rot-Gnawed Den Bear":         ("beast_large",       58, 59, None, "fw_fel_bear", D_),
    "Glacier-Born Elemental":      ("elemental_bruiser", 59, 60, None, "elemental_water", D_),
    "Den-Warden Ursok":            ("humanoid_warrior",  59, 59, 2.3, "furbolg", D_),
    "The Thaw-Mother":             ("beast_large",       59, 59, 2.3, "ps_cave_bear", D_),
    "Grumbar the Rot-Speaker":     ("humanoid_caster",   59, 59, 2.5, "fw_deadwood_shaman", D_),
    "Rimecaller Vosh":             ("humanoid_caster",   60, 60, 2.5, "az_rot_shaman", D_),
    "High Chieftain Snowmaw":      ("humanoid_warrior",  60, 60, 2.5, "wd_high_chieftain_snowmaw", D_),
}
BOSSES = {n for n, r in ROSTER.items() if r[3]}


def trash(level, basic, second, third, school="physical"):
    t = T(level)
    return [dmg(basic, t, school=school), second(t), third(t)]


def boss(level, school, basic, second, heavy, spread, signature, *, aoe=True, extra=()):
    b = BH(level)
    kit = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
           dmg(heavy, int(b * 1.3), cooldown=4, school=school)]
    kit.append(dmg(spread, int(b * 0.7), cooldown=5, school=school, is_aoe=True) if aoe
               else dot(spread, int(b * 0.4), 5, 4, school=school))
    kit.extend(extra)
    kit.extend(signature)
    kit.append(dict(name="Last Stand", kind="buff", amount=0, cooldown=99, mana_cost=0, school=school,
                    duration=30, self_only=True, hp_below=0.3, stat_mods={"attack_power": int(b * 0.4)}))
    return kit


def kits():
    k = {}
    # ---- the Frostfire Grotto (55-57)
    k["Winterfall Steam-Rager"] = trash(56, "Scalded Claw", lambda t: dmg("Frenzied Maul", int(t * 1.3), cooldown=4),
                                        lambda t: hit_with("Boiling Rage", int(t * 0.8), {"attack_power": 90}, 3,
                                                           on="buff"))
    k["Winterfall Hotspring Shaman"] = trash(57, "Rot Bolt", lambda t: dot("Festering Steam", int(t * 0.3), 4, 3,
                                                                           school="nature", dispel_type="disease"),
                                             lambda t: heal("Mending Mud", int(t * 1.4), 5, school="nature"),
                                             school="nature")
    k["Scaldwater Elemental"] = trash(56, "Scald", lambda t: dmg("Geyser", int(t * 0.7), cooldown=4, school="fire",
                                                                 is_aoe=True),
                                      lambda t: dot("Blistered Skin", int(t * 0.3), 4, 3, school="fire",
                                                    dispel_type="magic"), school="fire")
    k["Steamwing Bat"] = trash(56, "Bite", lambda t: hit_with("Screech", int(t * 0.8), {"haste": -12}, 3),
                               lambda t: dmg("Dive", int(t * 1.25), cooldown=4))
    k["Ragepaw the Steam-Mad"] = boss(57, "physical", "Mad Claw", "Rending Paw", "Boiled Fury", "Steam Burst",
                                      [dmg("Out of His Mind", int(BH(57) * 1.8), cooldown=4),
                                       stun_hit("Bowled Into the Water", int(BH(57) * 1.1), 6)])
    k["The Scalding Spring"] = boss(57, "fire", "Scalding Splash", "Geyser", "Boil Over", "Steam Cloud",
                                    [dmg("The Spring Erupts", int(BH(57) * 1.0), cooldown=5, school="fire",
                                         is_aoe=True),
                                     dot("Cooked Through", int(BH(57) * 0.5), 5, 4, school="fire",
                                         dispel_type="magic")],
                                    extra=[heal("Fed by the Vent", int(BH(57) * 1.2), 6, school="fire")])
    # ---- the Ice Thistle Caves (56-58)
    k["Ice Thistle Yeti"] = trash(57, "Pound", lambda t: dmg("Snowball Hurl", int(t * 1.2), cooldown=4,
                                                              school="frost"),
                                  lambda t: stun_hit("Bear Hug", int(t * 1.1), 5))
    k["Ice Thistle Matron"] = trash(58, "Swipe", lambda t: hit_with("Protect the Young", int(t * 0.8), {"armor": 180}, 3,
                                                                    on="buff"),
                                    lambda t: dmg("Frost Roar", int(t * 0.7), cooldown=5, school="frost", is_aoe=True))
    k["Rimecave Bear"] = trash(57, "Maul", lambda t: dot("Deep Wound", int(t * 0.3), 4, 3, dispel_type="bleed"),
                               lambda t: dmg("Crushing Swat", int(t * 1.3), cooldown=4))
    k["Thistle Cave Prowler"] = trash(57, "Bite", lambda t: hit_with("Hamstring", int(t * 0.8), {"haste": -15}, 3),
                                      lambda t: dmg("Pounce", int(t * 1.25), cooldown=4))
    k["Matriarch Icemaw"] = boss(58, "frost", "Icy Fist", "Avalanche Swipe", "Glacial Slam", "Frost Breath",
                                 [dmg("The Whole Mountain Comes Down", int(BH(58) * 1.0), cooldown=5, school="frost",
                                      is_aoe=True),
                                  stun_hit("Frozen Solid", int(BH(58) * 1.1), 6, school="frost")])
    k["Old Shatterhide"] = boss(58, "physical", "Stone Fist", "Shatter", "Rockfall", "Quake",
                                [dmg("Shatterhide's Bellow", int(BH(58) * 1.8), cooldown=4),
                                 hit_with("Hide Like Granite", int(BH(58) * 0.6), {"armor": 600}, 4, on="buff")])
    # ---- the Winterfall Deeps (58-60)
    k["Winterfall Denkeeper"] = trash(59, "Rot-Claw", lambda t: dmg("Den Fury", int(t * 1.3), cooldown=4),
                                      lambda t: dot("Rotting Scratch", int(t * 0.3), 4, 3, school="nature",
                                                    dispel_type="disease"))
    k["Winterfall Rotcaller"] = trash(59, "Rot Bolt", lambda t: dmg("Call the Rot", int(t * 0.7), cooldown=4,
                                                                    school="nature", is_aoe=True),
                                      lambda t: hit_with("Sap Strength", int(t * 0.8), {"attack_power": -70}, 3,
                                                         school="nature"), school="nature")
    k["Winterfall Pathfinder"] = trash(59, "Thrown Spear", lambda t: stun_hit("Bola", int(t * 1.1), 5),
                                       lambda t: dmg("Aimed Throw", int(t * 1.3), cooldown=4))
    k["Rot-Gnawed Den Bear"] = trash(59, "Maul", lambda t: dot("Festering Bite", int(t * 0.3), 4, 3, school="nature",
                                                                 dispel_type="disease"),
                                     lambda t: dmg("Rot Swipe", int(t * 0.7), cooldown=5, is_aoe=True))
    k["Glacier-Born Elemental"] = trash(60, "Ice Crash", lambda t: hit_with("Numbing Cold", int(t * 0.8), {"haste": -15},
                                                                           3, school="frost"),
                                        lambda t: dmg("Calving", int(t * 0.7), cooldown=5, school="frost", is_aoe=True),
                                        school="frost")
    k["Den-Warden Ursok"] = boss(59, "physical", "Warden's Maul", "Guard the Den", "Earthen Slam", "Den Tremor",
                                 [dmg("No One Passes", int(BH(59) * 1.8), cooldown=4),
                                  stun_hit("Thrown Into the Wall", int(BH(59) * 1.1), 6)])
    k["The Thaw-Mother"] = boss(59, "physical", "Great Paw", "Rending Claws", "Mother's Wrath", "Shake the Den",
                                [dmg("Wake From the Long Sleep", int(BH(59) * 1.8), cooldown=4),
                                 dot("Torn Open", int(BH(59) * 0.5), 5, 4, dispel_type="bleed")])
    k["Grumbar the Rot-Speaker"] = boss(59, "nature", "Rot Bolt", "Speak the Rot", "Rot Surge", "Spreading Blight",
                                        [dmg("The Rot Answers", int(BH(59) * 1.0), cooldown=5, school="nature",
                                             is_aoe=True),
                                         dot("Rot in the Blood", int(BH(59) * 0.5), 5, 4, school="nature",
                                             dispel_type="disease")],
                                        extra=[heal("Drink the Rot", int(BH(59) * 1.2), 6, school="nature")])
    k["Rimecaller Vosh"] = boss(60, "frost", "Rime Bolt", "Ice Lance", "Call the Glacier", "Blizzard",
                                [dmg("The Throat Freezes", int(BH(60) * 1.0), cooldown=5, school="frost",
                                     is_aoe=True),
                                 stun_hit("Rimebound", int(BH(60) * 1.1), 6, school="frost")],
                                extra=[heal("Frozen Mend", int(BH(60) * 1.2), 6, school="frost")])
    k["High Chieftain Snowmaw"] = boss(60, "physical", "Chieftain's Club", "Crush the Weak", "Rotten Strength",
                                       "War Stomp",
                                       [dmg("All the Winterfall's Rage", int(BH(60) * 1.8), cooldown=4),
                                        stun_hit("Hurled Across the Ice", int(BH(60) * 1.1), 6),
                                        dot("Rot-Ridden Wounds", int(BH(60) * 0.5), 5, 4, school="nature",
                                            dispel_type="disease")])
    return k


#: boss -> [(item, slot, suffix, (a|w, type) or None, stat template)], four each, spread over every type
POOLS = {
    "Ragepaw the Steam-Mad": [
        ("Steam-Mad Pelt", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Ragepaw's Boiled Knuckles", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Hotspring Shaman's Stave", "main_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Scalded Mail Coif", "head", "of the Hunt", ("a", "mail"), "agi_int_hybrid")],
    "The Scalding Spring": [
        ("Mineral-Crust Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Boiling Wellspring Girdle", "waist", "of the Owl", ("a", "mail"), "spi_healer"),
        ("Vent-Tempered Greaves", "feet", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Steamheart Cloak", "back", "of the Tiger", None, "agi_physical")],
    "Matriarch Icemaw": [
        ("Icemaw's Hide Leggings", "legs", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Avalanche Breaker", "main_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Frostrime Robes", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Yeti-Claw Pendant", "neck", "of the Tiger", None, "agi_physical")],
    "Old Shatterhide": [
        ("Granite-Hide Pauldrons", "shoulder", "of the Champion", ("a", "plate"), "str_physical"),
        ("Shatterhide Wristguards", "wrist", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Rockfall Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Pebble of the Old Ones", "ring", "of the Sorcerer", None, "int_caster")],
    "Den-Warden Ursok": [
        ("Den-Warden's Bulwark", "off_hand", "of the Gladiator", ("w", "shield"), "str_physical"),
        ("Burrow-Stalker Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Rootbound Cord", "waist", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Ursok's Den Collar", "neck", "of the Gorilla", None, "str_int_hybrid")],
    "The Thaw-Mother": [
        ("Thaw-Mother's Fur Mantle", "shoulder", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Long Sleep Leggings", "legs", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Mother's-Claw Gauntlets", "hands", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Den-Bone Band", "ring", "of the Bear", None, "str_physical")],
    "Grumbar the Rot-Speaker": [
        ("Rot-Speaker's Vestments", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Hollow-Rot Treads", "feet", "of the Owl", ("a", "mail"), "spi_healer"),
        ("Tongue of the Rot", "main_hand", "of the Invoker", ("w", "dagger"), "int_caster"),
        ("Fel-Soaked Helm", "head", "of the Gorilla", ("a", "plate"), "str_int_hybrid")],
    "Rimecaller Vosh": [
        ("Rimecaller's Hood", "head", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Throat of the Glacier", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Rimebound Bracers", "wrist", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Glacier-Wrapped Sabatons", "feet", "of the Champion", ("a", "plate"), "str_physical")],
    "High Chieftain Snowmaw": [
        ("Snowmaw's Rotten Crown", "head", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Chieftain's Rot-Club", "main_hand", "of the Bear", ("w", "mace_2h"), "str_physical"),
        ("Winterfall Elder Mantle", "shoulder", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Breastplate of the Fallen Tribe", "chest", "of the Gorilla", ("a", "plate"), "str_int_hybrid")],
}


def build_loot():
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows, moved = {}, [], 0
    for b, items in POOLS.items():
        ilvl = ROSTER[b][2] + 2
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
            d["item_id"] = "wsc_" + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
                moved += 1
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[b] = built
    return out, rows, moved


def _all_item_names():
    import glob
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("winterspring_caves_boss_loot.json"):
            continue
        try:
            s = Path(p).read_text(encoding="utf-8")
        except Exception:
            continue
        if '"name"' not in s:
            continue
        import re
        names.update(re.findall(r'"name": "([^"]+)"', s))
    return names


def check(k, loot):
    bad = []
    if set(k) != set(ROSTER):
        bad.append(f"kits and roster differ: {sorted(set(k) ^ set(ROSTER))}")
    if set(POOLS) != BOSSES:
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ BOSSES)}")
    for cave in WC.CAVES:
        placed = set(WC.BOSSES[cave])
        ours = {n for n in BOSSES if ROSTER[n][5] == cave}
        if placed != ours:
            bad.append(f"{cave}: bosses on the map {sorted(placed)} differ from the roster {sorted(ours)}")
        lo, hi = ZONE_LEVELS[cave]
        for n, r in ROSTER.items():
            if r[5] == cave and not (lo <= r[1] and r[2] <= hi):
                bad.append(f"{n} ({r[1]}-{r[2]}) sits outside {cave} {lo}-{hi}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, (_t, lo, hi, _m, sprite, _c) in ROSTER.items():
        prior = existing.get(name)
        if prior and prior.get("level_range") != [lo, hi]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite}.png").exists():
            bad.append(f"{name}'s sprite {sprite} is not on disk")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    clash = sorted(set(names) & _all_item_names())
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
    return bad


def main():
    for cave in WC.CAVES:              # the map places the bosses; build it once so the check can read them
        WC.build(cave)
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
    for name, (template, lo, hi, mult, _s, _c) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): v for n, v in k.items()}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(enc, raw)
    for cave in WC.CAVES:
        caves = enc["zones"].setdefault(WC.PARENT[cave], {}).setdefault("caves", {})
        caves[cave] = {"name": cave, "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items() if r[5] == cave}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""),
                          encoding="utf-8")
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    indent, newline = _detect_format(lv, raw)
    lv["zones"].update(ZONE_LEVELS)
    LEVELS.write_text(json.dumps(lv, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")
    out = {"_notes": ("Boss loot for Winterspring's three caves (55-60). ONE item per kill from the boss's four; "
                      "item_level = boss level + 2. Hand-authored in tools/build_winterspring_caves_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    # and onto the game's one item curve, like every other item (the QA gate's rule; protected files are skipped)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**__import__("os").environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses) in {len(WC.CAVES)} caves; "
          f"{sum(len(v) for v in loot.values())} boss items ({moved} put on the item curve)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
