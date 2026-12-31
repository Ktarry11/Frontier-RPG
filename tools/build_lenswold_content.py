#!/usr/bin/env python3
"""The Lenswold's creatures, rares, the two caves' bosses, encounter tables, loot, gathering and fishing (15-20).
Idempotent. The Meridian Athenaeum (the dungeon, 18-23) has its own builder.

    PYTHONPATH=. python3 tools/build_lenswold_content.py [--dry]

docs/lenswold_brief.md. Kyle, 28 Nov 2026, on what you fight: all four, "Runaway constructs", "Ascendancy wardens",
"Escaped experiments", "The Gnawers, closer"; and the thread, "A sealed academy reopens".

    THE LENSWOLD (15-20)
      The Landing Terrace      the lowest step: stray lenses, lamplighter drones, the terrace sweepers
      The Orrery Gardens       the constructs tending the gardens four hundred years out of date: clockwork owls,
                               orrery arms, topiary sentinels, overgrown topiary     rare: Head Gardener Unit Seven
      The Specimen Steps       the escaped experiments: homunculi, botched experiments, feral familiars, glass-skinned
                               specimens, loose lab hounds                          rare: The Thing in Case Twelve
      The Drift Platforms      the Gnawers, closer: underclimbers, hollowers, acid-spitters, plumb-line wisps
                                                                                     rare: The Underside Mother
      The Warden Line          the Ascendancy's cordon: legionaries, lancers, inquisitors, crate-haulers, gravity
                               binders                                               rare: Requisitioner Dace
      The Meridian Athenaeum   the academy waking up: guardians, rune golems, starchart spectres, lens wardens
      The Specimen Vaults (cave, 16-18)                                              boss: Specimen Nine
      The Undercroft (cave, 19-20), the zone's finale                                boss: The Meridian Engine

SPRITES. Most stand in on art the sky and Caelora sheets already drew (constructs, lenses, homunculi, Gnawers, the
Ascendancy). The rares and the two cave bosses each name new art they're meant to have; sprite() takes it the moment
it's on disk.

THE NUMBERS are the start route's (tools/build_gilded_canopy_content.py): a creature's basic hit 14 + 4 x its level, a
rare's or a boss's 30 + 7 x its level, rares at x1.8, Specimen Nine x2.3, the Meridian Engine x2.5; ONE item per kill
from four, item level the creature's level + 3 (+ 2 for the Vaults, + 3 for the Undercroft).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit  # noqa
from tools.build_return_voyage_content import dmg  # noqa: E402
from tools.build_plaguelands_dungeons_content import stun_hit, heal  # noqa: E402
from tools.build_white_expanse_content import build_loot, fishing  # noqa: E402

RARE_LOOT = ROOT / "data/loot/lenswold_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/lenswold_cave_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
LZ = "The Lenswold"
TOWN = "Lowstair"
VAULTS, UNDERCROFT = "The Specimen Vaults", "The Undercroft"
ZONE_LEVELS = {LZ: [15, 20], TOWN: [15, 20], VAULTS: [16, 18], UNDERCROFT: [19, 20]}

#: name -> (template, lo, hi, rare/boss multiplier or None, meant art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Landing Terrace
    "Stray Lens":            ("elemental_caster", 15, 16, None, "cs_loose_lens", "cs_loose_lens", "caster", "arcane",
                              ["Focused Glare", "Burning Point", "Lens-Burnt"]),
    "Lamplighter Drone":     ("elemental_caster", 15, 16, None, "cs_crystal_drone", "cs_crystal_drone", "caster",
                              "fire", ["Wick Flare", "Lamp Burst", "Smouldering"]),
    "Terrace Sweeper Orb":   ("elemental_bruiser", 15, 16, None, "cs_maintenance_orb", "cs_maintenance_orb", "warrior",
                              "physical", ["Brush Arm", "Sweeping Spin", "Polished Plating"]),
    # ---- the Orrery Gardens
    "Garden Clockwork Owl":  ("beast_fast", 16, 17, None, "cs_clockwork_owl", "cs_clockwork_owl", "beast", "physical",
                              ["Brass Talons", "Wound-Spring Dive", "Torn by Gears"]),
    "Orrery Arm Construct":  ("elemental_bruiser", 16, 17, None, "cs_orrery_construct", "cs_orrery_construct",
                              "bruiser", "arcane", ["Swinging Arm", "Planetary Sweep", "Knocked Out of Orbit"]),
    "Topiary Sentinel":      ("elemental_bruiser", 16, 17, None, "cs_topiary_sentinel", "cs_field_sentry", "warrior",
                              "physical", ["Shearing Blades", "Clipping Sweep", "Trimmed Guard"]),
    "Overgrown Topiary":     ("elemental_bruiser", 16, 17, None, "cs_overgrown_topiary", "cs_thorn_bramble", "bruiser",
                              "nature", ["Hedge Lash", "Burst of Clippings", "Thorn-Snared"]),
    # ---- the Specimen Steps
    "Escaped Homunculus":    ("humanoid_rogue", 16, 17, None, "cs_escaped_homunculus", "cs_escaped_homunculus",
                              "beast", "shadow", ["Grasping Little Hands", "Skitter and Bite", "Homunculus Ichor"]),
    "Botched Experiment":    ("elemental_bruiser", 17, 18, None, "cs_failed_experiment", "cs_failed_experiment",
                              "bruiser", "nature", ["Lopsided Slam", "Unstable Burst", "Mutagenic Spatter"]),
    "Feral Familiar":        ("elemental_caster", 16, 17, None, "cs_feral_familiar", "cs_spark_imp", "caster", "arcane",
                              ["Unbidden Spark", "Familiar Fizz", "Leftover Spell"]),
    "Glass-Skinned Specimen": ("beast_fast", 17, 18, None, "cs_glass_skinned_specimen", "cs_amber_mantis", "beast", "physical",
                               ["Glass Scythes", "Shatter Strike", "Glass in the Wound"]),
    "Loose Lab Hound":       ("beast_fast", 17, 18, None, "cs_loose_lab_hound", "ae_construct_hound", "beast",
                              "physical", ["Bolted Jaw", "Lunge from the Cage", "Mauled"]),
    # ---- the Drift Platforms: the Gnawers, closer
    "Gnawer Underclimber":   ("beast_fast", 17, 18, None, "cs_gnawer_climber", "cs_gnawer_climber", "beast",
                              "physical", ["Hooked Climb", "Up Over the Edge", "Crystal Grit"]),
    "Gnawer Hollower":       ("beast_large", 18, 19, None, "cs_gnawer_burrower", "cs_gnawer_burrower", "warrior",
                              "physical", ["Hollowing Jaws", "Burrow Charge", "Chitin Rind"]),
    "Gnawer Acid-Spitter":   ("beast_fast", 18, 19, None, "cs_gnawer_spitter", "cs_gnawer_spitter", "caster",
                              "nature", ["Acid Gob", "Spray from Below", "Eaten Away"]),
    "Plumb-Line Wisp":       ("elemental_caster", 17, 18, None, "cs_plumb_line_wisp", "cs_star_wisp", "caster", "arcane",
                              ["Downward Pull", "Plumbing Pulse", "Weighed Down"]),
    # ---- the Warden Line: the Ascendancy's cordon
    "Warden Line Legionary": ("humanoid_warrior", 18, 19, None, "ae_legionary", "ae_legionary", "warrior",
                              "physical", ["Crystal Spear", "Shield Drive", "Cordon Discipline"]),
    "Warden Line Lancer":    ("humanoid_warrior", 18, 19, None, "ae_sky_lancer", "ae_sky_lancer", "bruiser",
                              "physical", ["Lance Thrust", "Charging Line", "Off Balance"]),
    "Warden Line Inquisitor": ("humanoid_caster", 18, 19, None, "ae_inquisitor", "ae_inquisitor", "caster", "arcane",
                               ["Interrogating Bolt", "Searching Light", "Under Suspicion"]),
    "Crate-Hauler Construct": ("elemental_bruiser", 18, 19, None, "cs_hauling_golem", "cs_hauling_golem", "warrior",
                               "physical", ["Crate Swing", "Load Dropped", "Reinforced Frame"]),
    "Ascendancy Gravity Binder": ("humanoid_caster", 19, 20, None, "ae_gravity_binder", "ae_gravity_binder",
                                  "caster", "arcane", ["Gravity Lash", "Heavy Field", "Pinned Down"]),
    # ---- the Meridian Athenaeum's terrace
    "Athenaeum Guardian":    ("elemental_bruiser", 19, 20, None, "cs_archive_sentinel", "cs_archive_sentinel",
                              "warrior", "arcane", ["Guardian's Mace", "Ward Slam", "Four Hundred Years' Duty"]),
    "Waking Rune Golem":     ("elemental_bruiser", 19, 20, None, "cs_rune_golem", "cs_rune_golem", "bruiser",
                              "arcane", ["Rune Fist", "Rune Quake", "Rune-Marked"]),
    "Starchart Spectre":     ("undead_caster", 19, 20, None, "cs_starchart_spectre", "cs_starchart_spectre",
                              "caster", "shadow", ["Chart of Falling Stars", "Wrong Constellation", "Lost Bearing"]),
    "Athenaeum Lens Warden": ("elemental_caster", 19, 20, None, "cs_lens_warden", "cs_lens_warden", "caster",
                              "arcane", ["Lens Beam", "Refracted Sweep", "Dazzled"]),
    # ---- the rares
    "Head Gardener Unit Seven": ("elemental_bruiser", 17, 17, 1.8, "cs_rare_unit_seven", "cs_orrery_construct",
                                 "rare", "physical", ["Great Shears", "Prune the Garden", "Held for Trimming",
                                                      "Four Centuries of Upkeep"]),
    "The Thing in Case Twelve": ("elemental_bruiser", 18, 18, 1.8, "cs_rare_case_twelve", "cs_failed_experiment",
                                 "rare", "nature", ["Too Many Arms", "Splitting Seam", "Held in Something Wet",
                                                    "Out of the Case"]),
    "The Underside Mother":  ("beast_large", 19, 19, 1.8, "cs_rare_underside_mother", "cs_mite_mother", "rare",
                              "physical", ["Brood Mandibles", "Over the Edge", "Pulled Under", "Mother's Hunger"]),
    "Requisitioner Dace":    ("humanoid_warrior", 19, 19, 1.8, "cs_rare_requisitioner_dace", "ae_high_commander",
                              "rare", "arcane", ["Confiscating Blade", "Requisition Order", "Seized",
                                                 "Imperial Authority"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_lenswold_caves.py
VAULTS_ROSTER = {
    "Vault Homunculus":      ("humanoid_rogue", 16, 17, None, "cs_escaped_homunculus", "cs_escaped_homunculus",
                              "beast", "shadow", ["Needle Fingers", "Out of the Jar", "Brine-Soaked"]),
    "Unlabelled Specimen":   ("elemental_bruiser", 16, 17, None, "cs_failed_experiment", "cs_failed_experiment",
                              "bruiser", "nature", ["Malformed Blow", "Lurch", "Mutating"]),
    "Containment Construct": ("elemental_bruiser", 17, 18, None, "cs_vault_warden", "cs_vault_warden", "warrior",
                              "arcane", ["Containment Grip", "Lockdown Slam", "Sealed In"]),
    "Specimen Hound":        ("beast_fast", 17, 18, None, "cs_specimen_hound", "sk_rift_crawler", "beast", "physical",
                              ["Cage-Fed Bite", "Rabid Lunge", "Infected Wound"]),
    "Glass Mantis":          ("beast_fast", 17, 18, None, "cs_amber_mantis", "cs_amber_mantis", "beast", "physical",
                              ["Glass Forelegs", "Mantis Strike", "Splintered"]),
    "Specimen Nine":         ("elemental_bruiser", 18, 18, 2.3, "cs_boss_specimen_nine", "cs_boss_brood_mother_skarn",
                              "boss", "nature", ["Ninefold Grasp", "Rending Growth", "Pinned to the Floor",
                                                 "Burst of Spores"]),
}
UNDER_ROSTER = {
    "Measuring Construct":   ("elemental_bruiser", 19, 20, None, "cs_measuring_construct", "cs_orrery_construct",
                              "warrior", "arcane", ["Calibrating Strike", "Reading Taken", "Plated Casing"]),
    "Rift Gnawer":           ("beast_fast", 19, 20, None, "cs_gnawer_burrower", "cs_gnawer_burrower", "beast",
                              "physical", ["Rift Jaws", "Out of the Crack", "Gnawed"]),
    "Station Keeper's Echo": ("undead_caster", 19, 20, None, "cs_station_keeper_echo", "cs_arcane_echo", "caster", "shadow",
                              ["Last Reading", "Echoed Warning", "Doubt"]),
    "Downward Wisp":         ("elemental_caster", 19, 20, None, "cs_downward_wisp", "cs_star_wisp", "caster", "arcane",
                              ["Pull Below", "Dragging Pulse", "Heavy Limbs"]),
    "Rift-Wall Crawler":     ("beast_large", 19, 20, None, "cs_rift_wall_crawler", "sk_rift_crawler", "bruiser",
                              "physical", ["Crushing Legs", "Rift Rush", "Knocked Flat"]),
    "The Meridian Engine":   ("elemental_bruiser", 20, 20, 2.5, "cs_boss_meridian_engine", "ab_aegis_engine", "boss",
                              "arcane", ["Measuring Arm", "Calibration Pulse", "Held for the Reading",
                                         "The Needle Swings Down"]),
}
CAVE_ROSTERS = {VAULTS: VAULTS_ROSTER, UNDERCROFT: UNDER_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **VAULTS_ROSTER, **UNDER_ROSTER}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE LENSWOLD (generated by tools/build_lenswold_content.py; do not edit by hand)\n"
RULES_END = "    # END THE LENSWOLD\n"


def write_sprite_rules():
    import re
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = GCC.RULES_START
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


def kit(name):
    """The Canopy's kit shapes, read from this roster; the two cave bosses get their own last turns."""
    saved = GCC.ALL
    GCC.ALL = ALL
    try:
        k = GCC.kit(name)
    finally:
        GCC.ALL = saved
    b = GCC.B(ALL[name][2])
    if name == "Specimen Nine":
        # it's eaten everything else in the vaults, and at the end it splits
        k.append(heal("Feed on the Cases", int(b * 0.9), cooldown=6, school="nature"))
        k.append(dict(dmg("Ninth Division", int(b * 1.5), cooldown=99, school="nature", is_aoe=True), hp_below=0.25))
    if name == "The Meridian Engine":
        # the reading it's taking points downward, and at the end the needle swings all the way down
        k.append(stun_hit("Held Still for Measuring", int(b * 0.5), cooldown=7, school="arcane"))
        k.append(dict(dmg("Something Below Answers", int(b * 1.6), cooldown=99, school="shadow", is_aoe=True),
                      hp_below=0.25))
    return k


TABLES = {
    LZ: {
        "open_zone": {"Stray Lens": 3, "Lamplighter Drone": 2, "Terrace Sweeper Orb": 2},
        "subzones": {
            "The Landing Terrace": {"Stray Lens": 5, "Lamplighter Drone": 4, "Terrace Sweeper Orb": 4},
            "The Orrery Gardens": {"Garden Clockwork Owl": 4, "Orrery Arm Construct": 4, "Topiary Sentinel": 4,
                                   "Overgrown Topiary": 3, "Head Gardener Unit Seven": 0},
            "The Specimen Steps": {"Escaped Homunculus": 5, "Botched Experiment": 3, "Feral Familiar": 4,
                                   "Glass-Skinned Specimen": 3, "Loose Lab Hound": 3,
                                   "The Thing in Case Twelve": 0},
            "The Drift Platforms": {"Gnawer Underclimber": 5, "Gnawer Hollower": 3, "Gnawer Acid-Spitter": 3,
                                    "Plumb-Line Wisp": 3, "The Underside Mother": 0},
            "The Warden Line": {"Warden Line Legionary": 5, "Warden Line Lancer": 3, "Warden Line Inquisitor": 3,
                                "Crate-Hauler Construct": 3, "Ascendancy Gravity Binder": 2,
                                "Requisitioner Dace": 0},
            "The Meridian Athenaeum": {"Athenaeum Guardian": 4, "Waking Rune Golem": 3, "Starchart Spectre": 4,
                                       "Athenaeum Lens Warden": 3},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Head Gardener Unit Seven": [
        ("Unit Seven's Pruning Shears", "two_hand", "of Strength", ("w", "polearm"), "str_physical"),
        ("Gardener's Brass Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Topiary-Trimmed Mantle", "shoulder", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Clockwork Seed Pouch", "trinket", "of Intellect", None, "int_caster")],
    "The Thing in Case Twelve": [
        ("Specimen Jar Lid", "off_hand", "of the Owl", ("w", "shield"), "str_int_hybrid"),
        ("Specimen Label Pendant", "neck", "of Intellect", None, "int_caster"),
        ("Brine-Soaked Wraps", "wrist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Glass-Shard Shiv", "main_hand", "of Agility", ("w", "dagger"), "agi_physical")],
    "The Underside Mother": [
        ("Underside Brood Carapace", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Mother's Mandible Axe", "main_hand", "of the Tiger", ("w", "axe_1h"), "agi_physical"),
        ("Hollow-Chitin Boots", "feet", "of the Bear", ("a", "plate"), "str_physical"),
        ("Crystal-Grit Ring", "ring", "of the Owl", None, "spi_healer")],
    "Requisitioner Dace": [
        ("Dace's Requisition Seal", "ring", "of the Eagle", None, "str_int_hybrid"),
        ("Confiscated Scholar's Staff", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Warden Line Greaves", "legs", "of the Bear", ("a", "plate"), "str_physical"),
        ("Requisitioner's Cloak", "back", "of the Monkey", None, "agi_physical")],
}
CAVE_POOLS = {
    "Specimen Nine": [
        ("Ninth Specimen's Spore Sac", "off_hand", "of the Owl", ("w", "tome"), "spi_healer"),
        ("Containment Breaker", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Vault-Keeper's Gloves", "hands", "of the Hunt", ("a", "leather"), "agi_physical"),
        ("Glass-Lined Cowl", "head", "of Intellect", ("a", "cloth"), "int_caster")],
    "The Meridian Engine": [
        ("Meridian Needle", "main_hand", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Engine-Plate Hauberk", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Calibrated Bracers", "wrist", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Plumb-Line Pendant", "neck", "of the Physician", None, "spi_healer")],
}

#: gathering at 15-20: tin, silver and the first iron; steelbloom, kingsblood and liferoot in the gardens; silverbark
NODES = {
    "lenswold": {"slots": 18, "active_percent": 0.5, "table": {
        "herb_bruiseweed": 2, "herb_wild_steelbloom": 3, "herb_kingsblood": 2, "herb_liferoot": 1,
        "herb_briarthorn": 1, "ore_tin": 2, "ore_silver": 1, "ore_iron": 2, "wood_silverbark_tree": 3,
        "wood_oakheart_stump": 1}},
}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_lenswold as M
    declared = {s[0] for s in M.SUBZONES}
    if set(TABLES[LZ]["subzones"]) != declared:
        bad.append(f"subzones disagree with the map: {sorted(set(TABLES[LZ]['subzones']) ^ declared)}")
    named = set(TABLES[LZ]["open_zone"])
    for s in TABLES[LZ]["subzones"].values():
        named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_lenswold_caves as LC
    LC.build_vaults_full()
    LC.build_undercroft_full()
    for cave, mapped in ((VAULTS, LC.VAULTS_BOSSES), (UNDERCROFT, LC.UNDER_BOSSES)):
        if set(mapped) != CAVE_BOSSES[cave]:
            bad.append(f"{cave}'s boss differs: map {sorted(mapped)}, roster {sorted(CAVE_BOSSES[cave])}")
    if set(CAVE_POOLS) != set().union(*CAVE_BOSSES.values()):
        bad.append("boss pools and bosses differ")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name in ALL:
        lo, hi = ALL[name][1:3]
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
        prev = existing.get(name)
        if prev and list(prev.get("level_range") or [])[:2] != [lo, hi]:
            bad.append(f"{name} is already a different creature in creatures.json")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    import creature_sprites as CS
    for name in ALL:
        if CS.sprite_for(name, ALL[name][0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, ALL[name][0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "lzi_")
    vaults_loot, vrow = build_loot({"Specimen Nine": CAVE_POOLS["Specimen Nine"]}, VAULTS_ROSTER, 2, "lzb_")
    under_loot, urow = build_loot({"The Meridian Engine": CAVE_POOLS["The Meridian Engine"]}, UNDER_ROSTER, 3, "lzb_")
    cave_loot = {**vaults_loot, **under_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + vrow + urow)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ALL)} creatures")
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
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: {"name": s, "creatures": dict(c)} for s, c in table["subzones"].items()}
        entry.setdefault("caves", {}).update(  # update, not replace: the Athenaeum's floors live here too
            {cave: {"name": cave, "creatures": {n: (0 if r[3] else 4) for n, r in roster.items()}}
             for cave, roster in CAVE_ROSTERS.items()})
    GCC._write(ENCOUNTERS, enc, raw)

    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    GCC._write(LEVELS, lv, raw)

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    nodes = json.loads(json.dumps(NODES))
    nodes["lenswold"]["fishing"] = fishing(15, 20)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path, loot, note in (
            (RARE_LOOT, rare_loot, "The Lenswold's open-world rares (15-20). ONE item per kill from the rare's four; "
                                   "item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Lenswold's caves: Specimen Nine (the Specimen Vaults, 18, item "
                                   "level + 2) and the Meridian Engine (the Undercroft, 20, item level + 3). ONE item "
                                   "per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_lenswold_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(VAULTS_ROSTER)} in the Specimen Vaults, "
          f"{len(UNDER_ROSTER)} in the Undercroft; {len(rows) + len(vrow) + len(urow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
