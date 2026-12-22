#!/usr/bin/env python3
"""Silithus's creatures: the three outside maps, their rares and rare loot, encounter tables, zone levels and gathering.
The dungeons come with their own builder. Idempotent.

    PYTHONPATH=. python3 tools/build_silithus_content.py

docs/silithus_brief.md. Kyle, 21-22 Dec 2026: 55-60 over three maps; the hive is one mind and it's learning to talk, a
piece of the Sahara came through, and one hive changed sides. "Like a bug trying. Some are smart and some are dumb", so
the hive's attacks are named with words it has picked up and got wrong. The Unjoined are never in a fight table.

THE NUMBERS are Desolace's, as Un'Goro's were (tools/build_ungoro_content.py). After this run tools/build_silithus_all.py.
"""
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools import build_desolace_content as D  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, loot_audit)

RARE_LOOT = ROOT / "data/loot/silithus_rare_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
EAST, SOUTH, WEST = "The Salt Road", "The Drowned Dunes", "The Hivelands"
ZONE_LEVELS = {EAST: [55, 57], SOUTH: [56, 58], WEST: [58, 60], "Cenarion Hold": [55, 60]}

#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
ROSTER = {
    # ================================================================ the Salt Road (55-57)
    "Saltback Scorpid":       ("beast_fast", 55, 56, None, "scorpion", "beast", "nature",
                               ["Pincer", "Whipping Sting", "Salt in the Wound"], EAST),
    "Road Viper":             ("beast_fast", 55, 56, None, "si_viper", "beast", "nature",
                               ["Fang", "Sidewinding Strike", "Slow Venom"], EAST),
    "Dry Wash Hyena":         ("beast_fast", 55, 56, None, "hyena_2", "beast", "physical",
                               ["Bite", "Snapping Rush", "Worried Leg"], EAST),
    "Pan Vulture":            ("beast_fast", 55, 56, None, "vulture_2", "beast", "physical",
                               ["Hooked Beak", "Stooping Dive", "Picked At"], EAST),
    "Dry Wash Pincer":        ("beast_large", 56, 57, None, "crawler_shell_3", "bruiser", "physical",
                               ["Crushing Pincer", "Shell Slam", "Dragged Into the Gravel"], EAST),
    "Salt Devil":             ("elemental_bruiser", 56, 57, None, "sc_heap_dust_devil", "bruiser", "nature",
                               ["Stinging Salt", "Whirl of Grit", "Eyes Full of Sand"], EAST),
    "Column Watcher":         ("elemental_bruiser", 56, 57, None, "mountain_giant_sandstone", "bruiser", "arcane",
                               ["Sandstone Fist", "Shake Off the Dust", "Looked Straight At"], EAST),
    "Post Scuttler":          ("beast_fast", 55, 56, None, "si_scuttler", "beast", "nature",
                               ["Hello", "Hello, Hello", "Goodbye"], EAST),
    "Post Digger":            ("beast_large", 56, 57, None, "si_digger", "bruiser", "physical",
                               ["Spade Claw", "Dig Here", "Hole With You In It"], EAST),
    "Post Spitter":           ("beast_large", 56, 57, None, "si_spitter", "beast", "nature",
                               ["Spit", "Drink This", "Is It Hot"], EAST),
    "Post Wasp":              ("beast_fast", 56, 57, None, "si_wasp", "beast", "nature",
                               ["Sting", "Darting Sting", "Swelling Venom"], EAST),
    # ---- the Road's rares
    "Mother of Knots":        ("beast_large", 56, 56, 1.8, "si_viper", "rare", "nature",
                               ["The Mother's Fangs", "Every Coil at Once", "Tied Up Tight", "Shed Skin, Bad Temper"], EAST),
    "Second Word":            ("beast_large", 57, 57, 1.8, "si_spitter", "rare", "nature",
                               ["Please", "Thank You, Everybody", "Wait Here", "It Has Forgotten the First Word"], EAST),
    "The Leaning Watcher":    ("elemental_bruiser", 57, 57, 1.8, "mountain_giant_sandstone", "rare", "arcane",
                               ["The Watcher's Fist", "Column Falls", "Held to the Light", "Still at Its Post"], EAST),
    "Tax Collector":          ("beast_fast", 56, 56, 1.8, "hyena_2", "rare", "physical",
                               ["The Collector's Bite", "Everything You're Carrying", "Pulled Off the Camel", "Paid in Full"], EAST),
    # ================================================================ the Drowned Dunes (56-58)
    "Dune Addax":             ("beast_large", 56, 57, None, "si_addax", "bruiser", "physical",
                               ["Spiral Horn", "Lowered Head", "Tossed Aside"], SOUTH),
    "Dune Viper":             ("beast_fast", 56, 57, None, "si_viper", "beast", "nature",
                               ["Fang", "Up Out of the Sand", "Quick Venom"], SOUTH),
    "Glass Scorpid":          ("beast_fast", 57, 58, None, "scorpion", "beast", "fire",
                               ["Glass Pincer", "Splintering Sting", "Slivers"], SOUTH),
    "Glass Devil":            ("elemental_bruiser", 57, 58, None, "si_haboob", "bruiser", "fire",
                               ["Scouring Fist", "Hot Glass Gust", "Sandblasted"], SOUTH),
    "Haboob":                 ("elemental_bruiser", 57, 58, None, "si_haboob", "bruiser", "nature",
                               ["Wall of Sand", "Roaring Gust", "Lost in the Brown"], SOUTH),
    "Dune Longleg":           ("beast_fast", 57, 58, None, "si_longleg", "beast", "physical",
                               ["Pinprick Foot", "Step Over, Step On", "Stuck Through"], SOUTH),
    "Roof Scuttler":          ("beast_fast", 56, 57, None, "si_scuttler", "beast", "nature",
                               ["Knock Knock", "Who Is There", "Nobody"], SOUTH),
    "Borrowed Neighbour":     ("humanoid_rogue", 57, 58, None, "si_borrowed_man", "beast", "nature",
                               ["Shake Hands", "How Is Your Mother", "Come In, Come In"], SOUTH),
    "Borrowed Watchman":      ("humanoid_warrior", 57, 58, None, "si_borrowed_guard", "warrior", "physical",
                               ["Wrong End of the Spear", "Move Along", "Who Goes Where"], SOUTH),
    # THE ONE THAT WALKS (world/roaming.py): the worm under the Long Dunes
    "The Landlord":           ("beast_large", 60, 60, 2.6, "si_boss_dune_worm", "rare", "nature",
                               ["The Landlord's Teeth", "The Ground Goes", "Halfway Down", "Rent Is Due"], SOUTH),
    # ---- the Dunes' rares
    "Crown-of-Dusk":          ("beast_large", 57, 57, 1.8, "si_addax", "rare", "physical",
                               ["The Long Horns", "Run Through the Herd", "Lifted Clean Off", "Last of the Whites"], SOUTH),
    "The Helpful One":        ("humanoid_rogue", 58, 58, 1.8, "si_borrowed_man", "rare", "nature",
                               ["Let Me Carry That", "Tea for Everyone", "Sit, Sit", "You Are Not Being Helped Enough"], SOUTH),
    "Glasswake":              ("elemental_bruiser", 58, 58, 1.8, "si_haboob", "rare", "fire",
                               ["Glasswake's Edge", "Molten Gale", "Set Hard", "The Hour It Landed"], SOUTH),
    "The Lodger":             ("beast_fast", 58, 58, 1.8, "si_longleg", "rare", "physical",
                               ["The Lodger's Foot", "All Six at Once", "Pinned to the Stairs", "Top Floor, No Visitors"], SOUTH),
    # ================================================================ the Hivelands (58-60)
    "Hive Digger":            ("beast_large", 58, 59, None, "si_digger", "bruiser", "physical",
                               ["Spade Claw", "Throw the Dirt", "Dug Out From Under"], WEST),
    "Hive Shieldhead":        ("beast_large", 59, 60, None, "si_shieldhead", "warrior", "physical",
                               ["Flat of the Head", "Shut the Door", "Door Is Shut"], WEST),
    "Hive Longleg":           ("beast_fast", 58, 59, None, "si_longleg", "beast", "physical",
                               ["Pinprick Foot", "Long Way Down", "Stuck Through"], WEST),
    "Row Spitter":           ("beast_large", 58, 59, None, "si_spitter", "beast", "nature",
                               ["Spit", "We Made You Soup", "Too Much Soup"], WEST),
    "Hive Wasp":              ("beast_fast", 58, 59, None, "si_wasp", "beast", "nature",
                               ["Sting", "Darting Sting", "Swelling Venom"], WEST),
    "Hive Scuttler":          ("beast_fast", 58, 59, None, "si_scuttler", "beast", "nature",
                               ["We", "We, We, We", "You"], WEST),
    "Street Neighbour":       ("humanoid_rogue", 59, 60, None, "si_borrowed_man", "beast", "nature",
                               ["Good Morning", "Good Morning Again", "Lovely Weather"], WEST),
    "Street Constable":       ("humanoid_warrior", 59, 60, None, "si_borrowed_guard", "warrior", "physical",
                               ["Blunt End", "You Are Arrested, Maybe", "Badge"], WEST),
    # ---- the Hivelands' rares
    "Constable Same":         ("humanoid_warrior", 60, 60, 1.8, "si_borrowed_guard", "rare", "physical",
                               ["The Constable's Spear", "Everybody Is Arrested", "Stay In Your House", "This Is the Law, He Thinks"], WEST),
    "Shut-the-Door":          ("beast_large", 60, 60, 1.8, "si_shieldhead", "rare", "physical",
                               ["Shut the Door!", "Shut Every Door", "In or Out", "It Only Knows the One"], WEST),
    "The Loud One":           ("beast_fast", 59, 59, 1.8, "si_wasp", "rare", "nature",
                               ["HELLO", "CAN YOU HEAR", "LISTEN", "NOBODY LIKES HOW LOUD"], WEST),
    "Row-Keeper Ixith":       ("beast_large", 60, 60, 1.8, "si_digger", "rare", "nature",
                               ["Ixith's Trowel", "Straighten the Rows", "Planted", "You Have Stepped On One"], WEST),
}
WALKERS = {"The Landlord"}         # listed at weight 0: world/roaming.py puts it on the map
RARES = {n for n, r in ROSTER.items() if r[3]}

EAST_OPEN = {"Saltback Scorpid": 4, "Road Viper": 3, "Pan Vulture": 3, "Dry Wash Hyena": 2}
SOUTH_OPEN = {"The Landlord": 0, "Dune Addax": 4, "Dune Viper": 3, "Haboob": 2}
WEST_OPEN = {"Hive Scuttler": 4, "Hive Longleg": 3, "Hive Wasp": 3, "Hive Digger": 2}
#: map subzone -> its table (None = safe)
TABLES = {
    EAST: {"open_zone": EAST_OPEN, "subzones": {
        "Un'Goro's Pass": {"Saltback Scorpid": 4, "Road Viper": 3},
        "First Well": None,
        "The White Pans": {"Salt Devil": 4, "Pan Vulture": 3, "Saltback Scorpid": 3},
        "The Listening Posts": {"Post Scuttler": 4, "Post Digger": 3, "Post Spitter": 3, "Post Wasp": 3, "Second Word": 0},
        "The Broken Column": {"Column Watcher": 5, "Road Viper": 2, "The Leaning Watcher": 0},
        "The Foot of the Hold": {"Road Viper": 3, "Dry Wash Hyena": 3, "Mother of Knots": 0},
        "The Dry Wash": {"Dry Wash Pincer": 4, "Dry Wash Hyena": 4, "Tax Collector": 0}}},
    SOUTH: {"open_zone": SOUTH_OPEN, "subzones": {
        "The Caravan": None,
        "The Quiet Mounds": None,
        "The Buried Town's Roofs": {"Roof Scuttler": 4, "Borrowed Neighbour": 4, "Borrowed Watchman": 3,
                                    "The Helpful One": 0, "The Lodger": 0},
        "The Glass Field": {"Glass Scorpid": 4, "Glass Devil": 4, "Glasswake": 0},
        "The Long Dunes": {"Dune Longleg": 4, "Haboob": 3, "Dune Addax": 3, "Crown-of-Dusk": 0},
        "Second Well": {"Dune Addax": 4, "Dune Viper": 3}}},
    WEST: {"open_zone": WEST_OPEN, "subzones": {
        "The Last Camp": None,
        "The Copied Street": {"Street Neighbour": 5, "Street Constable": 3, "Constable Same": 0},
        "The Crystal Rows": {"Hive Digger": 4, "Row Spitter": 4, "Row-Keeper Ixith": 0},
        "The Practice Wall": {"Hive Scuttler": 5, "Row Spitter": 3, "Hive Wasp": 2, "The Loud One": 0},
        "The Throat": {"Hive Shieldhead": 4, "Hive Longleg": 3, "Hive Wasp": 3},
        "The Shut Gate": {"Hive Shieldhead": 5, "Hive Digger": 3, "Shut-the-Door": 0}}},
}
BANDS = {EAST: (55, 57), SOUTH: (56, 58), WEST: (58, 60)}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Mother of Knots": [
        ("Knotted Fang", "main_hand", "of the Viper", ("w", "dagger"), "agi_physical"),
        ("Seven-Coil Girdle", "waist", "of the Restorer", ("a", "leather"), "spi_healer"),
        ("Shed-Scale Leggings", "legs", "of the Longbow", ("a", "mail"), "agi_physical"),
        ("Coldblood Circlet", "head", "of the Pyre", ("a", "cloth"), "int_caster")],
    "Second Word": [
        ("Amber Throat-Stone", "neck", "of the Witchfire", None, "int_caster"),
        ("Mispronounced Mace", "main_hand", "of the Lifebloom", ("w", "mace_1h"), "spi_healer"),
        ("Post-Shell Sabatons", "feet", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Gloves of the Long Pause", "hands", "of the Nightstalker", ("a", "leather"), "agi_physical")],
    "The Leaning Watcher": [
        ("Watcher's Capstone", "off_hand", "of the Bulwark", ("w", "shield"), "str_physical"),
        ("Column-Dust Mantle", "shoulder", "of the Hourglass", ("a", "cloth"), "int_caster"),
        ("Band of Worn Letters", "ring", "of the Hierophant", None, "spi_healer"),
        ("Sun-Split Pauldrons", "shoulder", "of the Crusade", ("a", "plate"), "str_int_hybrid")],
    "Tax Collector": [
        ("The Collector's Jawbone", "main_hand", "of the Berserker", ("w", "axe_1h"), "str_physical"),
        ("Stolen Saddle Belt", "waist", "of the Falcon", ("a", "leather"), "agi_physical"),
        ("Someone Else's Good Boots", "feet", "of the Tidecaller", ("a", "mail"), "int_caster"),
        ("Unpaid Silver Ring", "ring", "of the Quickblade", None, "agi_physical")],
    "The Landlord": [
        ("Tooth From the Third Row", "trinket", "of the Executioner", None, "str_physical"),
        ("Worm-Ring Breastplate", "chest", "of the Ramparts", ("a", "plate"), "str_physical"),
        ("Staff of the Shifting Ground", "two_hand", "of the Oracle", ("w", "staff"), "spi_healer"),
        ("Swallowed Prince's Signet", "ring", "of the Archmage", None, "int_caster")],
    "Crown-of-Dusk": [
        ("Spiral-Horn Polearm", "two_hand", "of the Longbow", ("w", "polearm"), "agi_physical"),
        ("White Herd Shawl", "back", "of the Dawn", ("a", "cloth"), "spi_healer"),
        ("Dusk-Hide Tunic", "chest", "of the Thornhide", ("a", "leather"), "agi_physical"),
        ("Horn-Tip Pendant", "neck", "of the Vanquisher", None, "str_physical")],
    "The Helpful One": [
        ("Borrowed Indigo Robe", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Tea Tray of the Helpful One", "off_hand", "of the Ramparts", ("w", "shield"), "str_physical"),
        ("Badly Tied Turban", "head", "of the Void", ("a", "cloth"), "int_caster"),
        ("Too Many Bracelets", "wrist", "of the Assassin", ("a", "leather"), "agi_physical")],
    "Glasswake": [
        ("Glasswake Shard-Blade", "main_hand", "of the Pyre", ("w", "sword_1h"), "int_caster"),
        ("Fused-Sand Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Clear-Glass Band", "ring", "of the Moon", None, "int_caster"),
        ("Wind-Scoured Hauberk", "chest", "of the Stormcaller", ("a", "mail"), "agi_int_hybrid")],
    "The Lodger": [
        ("The Lodger's Shin", "ranged", "of the Longbow", ("w", "bow"), "agi_physical"),
        ("Top-Stair Slippers", "feet", "of the Swift Hand", ("a", "cloth"), "spi_healer"),
        ("Tower-Beam Greatclub", "two_hand", "of the Unbroken", ("w", "mace_2h"), "str_physical"),
        ("Spindle-Leg Bracers", "wrist", "of the Beastmaster", ("a", "mail"), "agi_physical")],
    "Constable Same": [
        ("The Constable's Upside-Down Spear", "two_hand", "of the Warmonger", ("w", "polearm"), "str_physical"),
        ("Long Coat of the Law", "chest", "of the Nightstalker", ("a", "leather"), "agi_physical"),
        ("Badge With No Name", "trinket", "of the Bulwark", None, "str_physical"),
        ("Arresting Gloves", "hands", "of the Dawn", ("a", "mail"), "spi_healer")],
    "Shut-the-Door": [
        ("Door That Bit Back", "off_hand", "of the Unbroken", ("w", "shield"), "str_physical"),
        ("Bolted Helm", "head", "of the Soldier", ("a", "plate"), "str_physical"),
        ("Hinge-Shell Spaulders", "shoulder", "of the Tinkerer", ("a", "mail"), "agi_int_hybrid"),
        ("Doorstep Charm", "neck", "of the Archmage", None, "int_caster")],
    "The Loud One": [
        ("Smoke-Wing Cloak", "back", "of the Assassin", ("a", "cloth"), "agi_physical"),
        ("Shouting Horn", "off_hand", "of the Physician", None, "spi_healer"),
        ("Needle-Tail Rapier", "main_hand", "of the Quickblade", ("w", "sword_1h"), "agi_physical"),
        ("Ringing-Ear Cowl", "head", "of the Tempest", ("a", "cloth"), "int_caster")],
    "Row-Keeper Ixith": [
        ("Ixith's Planting Spade", "two_hand", "of the Executioner", ("w", "axe_2h"), "str_physical"),
        ("Crystal-Row Leggings", "legs", "of the Archmage", ("a", "cloth"), "int_caster"),
        ("Seed-Amber Ring", "ring", "of the Lifebloom", None, "spi_healer"),
        ("Straight-Furrow Belt", "waist", "of the Champion", ("a", "plate"), "str_physical")],
}

#: gathering (tools/qa_gathering_legality.py holds the tiers to the band)
NODES = {
    "the_salt_road": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_firebloom": 3, "herb_golden_sansam": 3, "herb_dreamfoil": 3, "ore_thorium": 4, "ore_truesilver": 1,
        "ore_ashen_steel": 2, "wood_ebonthorn_stump": 3}},
    "the_drowned_dunes": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_firebloom": 3, "herb_golden_sansam": 3, "herb_dreamfoil": 3, "ore_thorium": 4, "ore_ashen_steel": 3,
        "wood_ebonthorn_stump": 2}},
    "the_hivelands": {"slots": 24, "active_percent": 0.42, "table": {
        "herb_dreamfoil": 4, "herb_golden_sansam": 2, "ore_thorium": 5, "ore_dark_iron": 2, "ore_ashen_steel": 3,
        "wood_ebonthorn_stump": 2}},
}


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if not p.endswith("silithus_rare_loot.json"):
            names.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8", errors="ignore")))
    return names


def check(rare_loot):
    from tools import handbuilt_silithus_east as A, handbuilt_silithus_south as B, handbuilt_silithus_west as C
    import creature_sprites as CS
    bad = []
    named = set()
    for zone, mod in ((EAST, A), (SOUTH, B), (WEST, C)):
        t = TABLES[zone]
        declared = {s[0] for s in mod.SUBZONES}
        if set(t["subzones"]) != declared:
            bad.append(f"{zone} subzones disagree with the map: {sorted(set(t['subzones']) ^ declared)}")
        lo, hi = BANDS[zone]
        for sz, table in [("open", t["open_zone"])] + list(t["subzones"].items()):
            named |= set(table or {})
            for n in table or {}:
                r = ROSTER[n]
                if n in WALKERS:
                    continue            # above the map on purpose
                if r[1] < lo or r[2] > hi or r[8] != zone:
                    bad.append(f"{zone} / {sz}: {n} is {r[1]}-{r[2]} and rostered to {r[8]}")
    if named != set(ROSTER):
        bad.append(f"tables and roster differ: {sorted(named ^ set(ROSTER))}")
    if set(RARE_POOLS) != RARES:
        bad.append(f"rare pools and rares differ: {sorted(set(RARE_POOLS) ^ RARES)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        if not (ROOT / "assets/creatures" / f"{r[4]}.png").exists():
            bad.append(f"{name}'s sprite {r[4]} is not on disk")
        prev = existing.get(name)
        if prev and (prev.get("ability_kit"), prev.get("template")) != (kit_slug(name), r[0]) or \
                prev and abs(prev["level_range"][1] - r[2]) > 2:      # the kit id alone let a namesake through once
            bad.append(f"{name} is already a different creature in creatures.json")
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
    names = [i["name"] for v in rare_loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    clash = sorted(set(names) & _other_item_names())
    if dup or clash:
        bad.append(f"item names: twice here {dup}, used elsewhere {clash}")
    return bad


SPRITE_HEAD = "    # SILITHUS (generated by tools/build_silithus_content.py; do not edit by hand)\n"
SPRITE_FOOT = "    # end of Silithus\n"


def write_sprite_rules(roster=None):
    """Each creature's exact name -> its art, at the top of creature_sprites.py's rules."""
    import re
    p = ROOT / "creature_sprites.py"
    s = p.read_text(encoding="utf-8")
    block = SPRITE_HEAD + "".join(f'    (r"^{re.escape(n)}$", "{r[4]}"),\n' for n, r in (roster or ROSTER).items()) + SPRITE_FOOT
    if SPRITE_HEAD in s:
        a, b = s.index(SPRITE_HEAD), s.index(SPRITE_FOOT) + len(SPRITE_FOOT)
        s = s[:a] + block + s[b:]
    else:
        s = s.replace("_RULES = [\n", "_RULES = [\n" + block, 1)
    p.write_text(s, encoding="utf-8")


def main():
    write_sprite_rules()
    D.ROSTER = ROSTER                    # Desolace's kit maker reads its module's roster
    rare_loot, rows = D._make_pool(RARE_POOLS, lambda n: ROSTER[n][2] + 3, "sil_")
    bad = check(rare_loot) + loot_audit(rows)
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
        if name in WALKERS:
            e["tune"] = {"health": 2.0, "damage": 6.5}       # Un'Goro's giants' numbers: a party of five
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): D.kit(n) for n in ROSTER}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(enc, raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: ({"name": s, "safe": True, "creatures": {}} if c is None else
                                 {"name": s, "creatures": dict(c)}) for s, c in table["subzones"].items()}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")

    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    indent, newline = _detect_format(lv, raw)
    lv["zones"].update(ZONE_LEVELS)
    LEVELS.write_text(json.dumps(lv, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    for key, pool in NODES.items():
        nd["zones"][key] = dict(pool)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    out = {"_notes": ("Silithus's open-world rares (55-60). ONE item per kill from the rare's four; item_level = the "
                      "rare's level + 3. Hand-authored in tools/build_silithus_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(RARES)} rares); {len(rows)} rare items; gathering on {', '.join(NODES)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
