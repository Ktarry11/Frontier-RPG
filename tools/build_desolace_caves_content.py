#!/usr/bin/env python3
"""Desolace's three caves: their creatures, boss kits, boss loot, encounter tables and levels. Idempotent.

    PYTHONPATH=. python3 tools/build_desolace_caves_content.py

The maps are tools/handbuilt_desolace_caves.py (Kyle, 20 Dec 2026: organic caves from his page of hand-drawn maps). The
open world is tools/build_desolace_content.py, and this borrows its numbers, kits and pool maker so the caves sit on the
same curve.

  HOOFROCK HOLLOW (32-34)      the Kolkar's den under their camp in Desolace North. Den-guards and pen-keepers, the
                               stormspeakers at the spring, the hyenas they keep. Gnashmaw in the pens and Windcaller
                               Teshra at the spring are optional; Khan Ozhar holds the hall.
  THE SALT SINK (35-37)        the salt cavern under the Saltglass in Desolace Middle. Salt walkers that were people once,
                               crabs in the brine, bats in the roof. Old Greyshell in the east lobe is optional; the Brine
                               Mourner waits on the lake's shore.
  THE HOLLOW OF MASKS (38-40)  the satyrs' hollow under the Coven's rim in Desolace South. The Coven's satyrs, their
                               mask-weavers and their hounds. Sister Zyrelle and Sister Qethra keep a lobe each and are
                               optional; the Masklord hangs the rest of the masks.

SPRITES: the game's own (Kyle: "use existing for what we can"). Bosses wear the nearest thing the game has.
LOOT: one item a kill from four, item level = the boss's level + 2, every pool covers at least three roles.
"""
import json
import subprocess
import sys
import os
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, loot_audit)
from tools.build_scarlet_monastery_content import opener, stun_hit, heal, hit_with  # noqa: E402
from tools import build_desolace_content as DC  # noqa: E402
from tools import handbuilt_desolace_caves as CV  # noqa: E402

CAVE_LOOT = ROOT / "data/loot/desolace_caves_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
HOOF, SINK, MASKS = CV.HOOF, CV.SINK, CV.MASKS
CAVE_LEVELS = {HOOF: [32, 34], SINK: [35, 37], MASKS: [38, 40]}
B = DC.B

#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], cave)
ROSTER = {
    # ================================================================ Hoofrock Hollow (32-34)
    "Kolkar Den-Guard":       ("humanoid_warrior", 32, 33, None, "centaur_1", "warrior", "physical",
                               ["Spear Thrust", "Rear and Strike", "Hide Shield"], HOOF),
    "Kolkar Pen-Keeper":      ("humanoid_warrior", 33, 34, None, "centaur_2", "warrior", "physical",
                               ["Goad", "Drive the Pack", "Pen-Keeper's Hide"], HOOF),
    "Kolkar Stormspeaker":     ("humanoid_caster", 33, 34, None, "centaur_3", "caster", "nature",
                               ["Lightning Bolt", "Rolling Thunder", "Static Grit"], HOOF),
    "Den Hyena":              ("beast_fast", 32, 33, None, "fe_hyena", "beast", "physical",
                               ["Bite", "Pack Lunge", "Torn Hamstring"], HOOF),
    "Gnashmaw":               ("beast_fast", 33, 33, 2.2, "dch_boss_gnashmaw", "boss", "physical", [], HOOF),
    "Windcaller Teshra":      ("humanoid_caster", 33, 33, 2.2, "dch_boss_teshra", "boss", "nature", [], HOOF),
    "Khan Ozhar":             ("humanoid_warrior", 34, 34, 2.4, "dch_boss_ozhar", "boss", "physical", [], HOOF),
    # ================================================================ the Salt Sink (35-37)
    "Salt Sink Wanderer":     ("elemental_bruiser", 35, 36, None, "sa_salt_walker", "bruiser", "physical",
                               ["Salt-Crusted Fist", "Crumbling Weight", "Stiffening Salt"], SINK),
    "Brine Spur Crab":        ("beast_large", 35, 36, None, "sea_spur_crab", "beast", "physical",
                               ["Pincer", "Spur Jab", "Brine Sting"], SINK),
    "Saltwing Bat":           ("beast_fast", 35, 37, None, "bat", "beast", "physical",
                               ["Bite", "Shrieking Dive", "Salt-Raw Wound"], SINK),
    "Sink Crawler":           ("beast_large", 36, 37, None, "crab_giant_1", "bruiser", "physical",
                               ["Crushing Claw", "Shell Slam", "Brittle Crust"], SINK),
    "Old Greyshell":          ("beast_large", 36, 36, 2.2, "crab_giant_2", "boss", "physical", [], SINK),
    "The Brine Mourner":         ("elemental_caster", 37, 37, 2.4, "sa_boss_salt_memory", "boss", "frost", [], SINK),
    # ================================================================ the Hollow of Masks (38-40)
    "Masked Satyr":           ("humanoid_warrior", 38, 39, None, "az_satyr_cursed", "warrior", "physical",
                               ["Claw", "Goring Horns", "Borrowed Face"], MASKS),
    "Mask-Weaver":            ("humanoid_caster", 38, 40, None, "az_satyr_sorcerer", "caster", "shadow",
                               ["Shadow Bolt", "A Face of Fel", "Stolen Likeness"], MASKS),
    "Hollow Felhound":        ("beast_fast", 38, 39, None, "felhound_3", "beast", "shadow",
                               ["Bite", "Mana Gnaw", "Fel Slaver"], MASKS),
    "Mask Hellcaller":        ("humanoid_caster", 39, 40, None, "fw_satyr_hellcaller", "caster", "fire",
                               ["Fel Fire", "Rain of Fel", "Burning Mask"], MASKS),
    "Sister Zyrelle":          ("humanoid_caster", 39, 39, 2.2, "dch_boss_zyrelle", "boss", "shadow", [], MASKS),
    "Sister Qethra":           ("humanoid_caster", 39, 39, 2.2, "dch_boss_qethra", "boss", "shadow", [], MASKS),
    "Masklord Xal'thoren":    ("humanoid_caster", 40, 40, 2.4, "dch_boss_xalthoren", "boss", "shadow", [], MASKS),
}
BOSSES = {n for n, r in ROSTER.items() if r[3]}


def boss(level, school, basic, second, heavy, spread, signature, *, aoe=True, extra=()):
    """The Badlands' cave boss shape (tools/build_badlands_content.py), so the caves hit the same."""
    b = B(level)
    k = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
         dmg(heavy, int(b * 1.3), cooldown=4, school=school)]
    k.append(dmg(spread, int(b * 0.7), cooldown=5, school=school, is_aoe=True) if aoe
             else dot(spread, int(b * 0.4), 5, 4, school=school))
    k.extend(extra)
    k.extend(signature)
    k.append(dict(name="Last Stand", kind="buff", amount=0, cooldown=99, mana_cost=0, school=school,
                  duration=30, self_only=True, hp_below=0.3, stat_mods={"attack_power": int(b * 0.4)}))
    return k


def boss_kits():
    k = {}
    k["Gnashmaw"] = boss(33, "physical", "Gnash", "Shake the Bone", "Lockjaw", "The Pack Answers",
                         [dmg("Gnaw to the Marrow", int(B(33) * 1.8), cooldown=4),
                          hit_with("Hamstrung", int(B(33) * 0.6), {"haste": -18}, 4)])
    k["Windcaller Teshra"] = boss(33, "nature", "Lightning Bolt", "Spring Squall", "Called Down", "Rolling Storm",
                                  [dmg("The Spring Answers", int(B(33) * 1.0), cooldown=5, school="nature",
                                       is_aoe=True),
                                   dot("Grit in the Wind", int(B(33) * 0.5), 5, 4, school="nature",
                                       dispel_type="magic")],
                                  extra=[heal("Last of the Water", int(B(33) * 1.2), 6, school="nature")])
    k["Khan Ozhar"] = boss(34, "physical", "War Lance", "Trampling Charge", "Overhead Gore", "War Fire's Call",
                           [dmg("The Khan's Charge", int(B(34) * 1.8), cooldown=4),
                            stun_hit("Ridden Down", int(B(34) * 1.1), 6)])
    k["Old Greyshell"] = boss(36, "physical", "Crushing Claw", "Shell Bash", "Pinned Under the Shell",
                              "Brine Spray",
                              [dmg("Crack the Shell", int(B(36) * 1.8), cooldown=4),
                               hit_with("Salt in the Wound", int(B(36) * 0.6), {"haste": -18}, 4)])
    k["The Brine Mourner"] = boss(37, "frost", "Brine Lash", "Tears of Salt", "Drawn Into the Lake", "The Lake Rises",
                               [dmg("Mourning Wave", int(B(37) * 1.0), cooldown=5, school="frost", is_aoe=True),
                                dot("Salted Over", int(B(37) * 0.5), 5, 4, school="frost", dispel_type="magic"),
                                stun_hit("Held in the Brine", int(B(37) * 1.1), 6)])
    k["Sister Zyrelle"] = boss(39, "shadow", "Shadow Bolt", "The Smiling Mask", "Laughter in the Dark",
                              "Fel Pool Splash",
                              [dmg("A Face Too Many", int(B(39) * 1.0), cooldown=5, school="shadow", is_aoe=True),
                               dot("Borrowed Smile", int(B(39) * 0.5), 5, 4, school="shadow", dispel_type="curse")])
    k["Sister Qethra"] = boss(39, "shadow", "Shadow Bolt", "The Weeping Mask", "Sorrow Strike", "Fel Pool Splash",
                             [dot("Borrowed Tears", int(B(39) * 0.5), 5, 4, school="shadow", dispel_type="curse"),
                              stun_hit("Grief-Struck", int(B(39) * 1.1), 6)],
                             extra=[heal("Drink From the Pool", int(B(39) * 1.2), 6, school="shadow")])
    k["Masklord Xal'thoren"] = boss(40, "shadow", "Shadow Bolt", "A Hundred Faces", "The Mask Takes Hold",
                                    "Rain of Fel",
                                    [dmg("Every Face Screams", int(B(40) * 1.0), cooldown=5, school="shadow",
                                         is_aoe=True),
                                     dot("Worn Like a Mask", int(B(40) * 0.5), 5, 4, school="shadow",
                                         dispel_type="curse"),
                                     stun_hit("Faceless", int(B(40) * 1.1), 6)],
                                    extra=[heal("Feed on a Face", int(B(40) * 1.2), 6, school="shadow")])
    return k


#: cave boss -> four
BOSS_POOLS = {
    "Gnashmaw": [
        ("Gnashmaw's Gnawed Collar", "neck", "of the Tempest", None, "agi_physical"),
        ("Pen-Keeper's Hide Vest", "chest", "of the Swift Hand", ("a", "leather"), "spi_healer"),
        ("Hyena-Tooth Bracers", "wrist", "of the Berserker", ("a", "plate"), "str_physical"),
        ("Den-Reek Mantle", "shoulder", "of the Torrent", ("a", "cloth"), "int_caster")],
    "Windcaller Teshra": [
        ("Teshra's Storm-Carved Staff", "main_hand", "of the Stormcaller", ("w", "staff"), "int_caster"),
        ("Spring-Silt Leggings", "legs", "of the Lifebloom", ("a", "cloth"), "spi_healer"),
        ("Windcaller's Feathered Hauberk", "chest", "of the Tempest", ("a", "mail"), "agi_physical"),
        ("Rain-Dance Girdle", "waist", "of the Crusade", ("a", "plate"), "str_int_hybrid")],
    "Khan Ozhar": [
        ("Ozhar's War Lance", "main_hand", "of the Executioner", ("w", "polearm"), "str_physical"),
        ("Hoofrock Khan's Helm", "head", "of the Quickblade", ("a", "leather"), "agi_physical"),
        ("War-Fire Ember Wand", "ranged", "of the Witchfire", ("w", "wand"), "int_caster"),
        ("Chieftain's Bead-Strung Boots", "feet", "of the Oracle", ("a", "mail"), "spi_healer")],
    "Old Greyshell": [
        ("Greyshell's Shell Buckler", "off_hand", "of the Ramparts", ("w", "shield"), "str_physical"),
        ("Salt-Scoured Greaves", "legs", "of the Nightstalker", ("a", "mail"), "agi_physical"),
        ("Brine-Dried Gloves", "hands", "of the Lifebloom", ("a", "leather"), "spi_healer"),
        ("Sink Pearl Ring", "ring", "of the Hourglass", None, "int_caster")],
    "The Brine Mourner": [
        ("Mourner's Veil of Salt", "head", "of the Swift Hand", ("a", "cloth"), "spi_healer"),
        ("Salt-Tear Pendant", "neck", "of the Pyre", None, "int_caster"),
        ("Mourner's Grief-Hammer", "main_hand", "of the Warmonger", ("w", "mace_1h"), "str_physical"),
        ("Brine-Lake Bracers", "wrist", "of the Longbow", ("a", "leather"), "agi_physical")],
    "Sister Zyrelle": [
        ("Zyrelle's Mask of Smiles", "head", "of the Grave", ("a", "cloth"), "int_caster"),
        ("Fel-Pool Wading Boots", "feet", "of the Beastmaster", ("a", "leather"), "agi_physical"),
        ("Left Eye Pauldrons", "shoulder", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Sister's Pale Ring", "ring", "of the Dawn", None, "spi_healer")],
    "Sister Qethra": [
        ("Qethra's Mask of Tears", "head", "of the Physician", ("a", "mail"), "spi_healer"),
        ("Weeping Fel Dagger", "main_hand", "of the Nightstalker", ("w", "dagger"), "agi_physical"),
        ("Right Eye Shroud", "back", "of the Moon", None, "int_caster"),
        ("Racked Mask Gauntlets", "hands", "of the Unbroken", ("a", "plate"), "str_physical")],
    "Masklord Xal'thoren": [
        ("Xal'thoren's Hundred-Face Glaive", "main_hand", "of the Executioner", ("w", "axe_2h"), "str_physical"),
        ("Masklord's Mantle", "shoulder", "of the Bloodpact", ("a", "cloth"), "int_caster"),
        ("Mask-Hall Leggings", "legs", "of the Prophet", ("a", "leather"), "spi_healer"),
        ("Coven-Forged Hauberk", "chest", "of the Viper", ("a", "mail"), "agi_int_hybrid")],
}


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("desolace_caves_boss_loot.json"):
            continue
        try:
            s = Path(p).read_text(encoding="utf-8")
        except Exception:
            continue
        names.update(re.findall(r'"name": "([^"]+)"', s))
    return names


def check(boss_loot):
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    bad = []
    if set(BOSS_POOLS) != BOSSES:
        bad.append(f"boss pools and bosses differ: {sorted(set(BOSS_POOLS) ^ BOSSES)}")
    clash = set(ROSTER) & set(DC.ROSTER)
    if clash:
        bad.append(f"names already in the open world: {sorted(clash)}")
    for cave in CV.CAVES:
        CV.build(cave)
        placed = set(CV.BOSSES[cave])
        ours = {n for n in BOSSES if ROSTER[n][8] == cave}
        if placed != ours:
            bad.append(f"{cave}: bosses on the map {sorted(placed)} differ from the roster {sorted(ours)}")
        lo, hi = CAVE_LEVELS[cave]
        for n, r in ROSTER.items():
            if r[8] == cave and not (lo <= r[1] and r[2] <= hi):
                bad.append(f"{n} ({r[1]}-{r[2]}) sits outside {cave} {lo}-{hi}")
        if not any(r[8] == cave and not r[3] for r in ROSTER.values()):
            bad.append(f"{cave} has no trash")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        if not (ROOT / "assets/creatures" / f"{r[4]}.png").exists():
            bad.append(f"{name}'s sprite {r[4]} is not on disk")
        prev = existing.get(name)
        if prev and prev.get("ability_kit") != kit_slug(name):
            bad.append(f"{name} is already a different creature in creatures.json")
    names = [i["name"] for v in boss_loot.values() for i in v]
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


def main():
    boss_loot, rows = DC._make_pool(BOSS_POOLS, lambda n: ROSTER[n][2] + 2, "desc_")
    bad = check(boss_loot) + loot_audit(rows)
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
    DC.ROSTER.update({n: r for n, r in ROSTER.items() if r[5] != "boss"})   # the open world's kit shapes, in memory
    kits = {kit_slug(n): DC.kit(n) for n, r in ROSTER.items() if r[5] != "boss"}
    kits.update({kit_slug(n): v for n, v in boss_kits().items()})
    merge_json(KITS, "kits", kits, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(enc, raw)
    for cave in CV.CAVES:
        caves = enc["zones"].setdefault(CV.PARENT[cave], {}).setdefault("caves", {})
        caves[cave] = {"name": cave,
                       "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items() if r[8] == cave}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""),
                          encoding="utf-8")
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    indent, newline = _detect_format(lv, raw)
    lv["zones"].update(CAVE_LEVELS)
    LEVELS.write_text(json.dumps(lv, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")

    out = {"_notes": ("Boss loot for Desolace's three caves (32-40). ONE item per kill from the boss's four; "
                      "item_level = boss level + 2. Hand-authored in tools/build_desolace_caves_content.py.")}
    out.update(boss_loot)
    CAVE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} cave bosses); {len(rows)} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
