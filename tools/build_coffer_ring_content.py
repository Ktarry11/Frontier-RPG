#!/usr/bin/env python3
"""The Coffer Ring's creatures, rares, the two caves' bosses, encounter tables, loot, gathering and fishing (18-22).
Idempotent.

    PYTHONPATH=. python3 tools/build_coffer_ring_content.py [--dry]

docs/coffer_ring_brief.md. Kyle, 28 Nov 2026, on what you fight: all four, "Ascendancy forces", "Loose artifacts",
"Sky beasts", "The Gnawers".

    THE COFFER RING (18-22)
      The Lightbridge Landing  where the bridge lands: gulls and skates off the cloud, wind sprites on the bridge
      Farbeacon                the lighthouse post: nothing spawns inside the wall
      The Wrack Shore          the storm-torn east: rocs, harpies, squalls        rare: The Squallmother
      The Gnawed Rim           the chewed west rim: the Gnawers coming up        rare: The Rim's Mouth
      The Tithe Yards          the Ascendancy depot: legionaries, binders, lifters, inquisitors
                                                                                  rare: Tallymaster Benedek Penhallow
      The Bonded Stores        the store-houses: what the Ascendancy took, woken up in storage
                                                                                  rare: Item Four Hundred and Six
      The Sunward Causeway     the road on to the capital: the Causeway's sentinels and the storm
      The Underhang (cave, 19-20)                                                 boss: The Rim-Eater
      The Bonded Vaults (cave, 21-22), the island's finale                        boss: Depot-Marshal Hadria Vence

SPRITES. Most stand in on art the sky and Caelora sheets already drew. The rares and the two cave bosses each name new
art they're meant to have; sprite() takes it the moment it's on disk.

THE NUMBERS are the start route's (tools/build_gilded_canopy_content.py): a creature's basic hit 14 + 4 x its level, a
rare's or a boss's 30 + 7 x its level, rares at x1.8, the Rim-Eater x2.3, Hadria Vence x2.5; ONE item per kill from
four, item level the creature's level + 3 (+ 2 for the Underhang, + 3 for the Bonded Vaults).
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

RARE_LOOT = ROOT / "data/loot/coffer_ring_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/coffer_ring_cave_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
CR = "The Coffer Ring"
UNDERHANG, VAULTS = "The Underhang", "The Bonded Vaults"
ZONE_LEVELS = {CR: [18, 22], UNDERHANG: [19, 20], VAULTS: [21, 22]}

#: name -> (template, lo, hi, rare/boss multiplier or None, meant art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Lightbridge Landing
    "Stormcrest Gull":       ("beast_fast", 18, 19, None, "cs_stormcrest_gull", "cs_quillwing", "beast", "physical",
                              ["Hooked Beak", "Dive from the Wind", "Pecked Raw"]),
    "Cloudskate":            ("beast_fast", 18, 19, None, "cs_cloudskate", "cs_cloud_ray_gold", "beast", "nature",
                              ["Wing-Edge", "Glide Past", "Stinging Tail"]),
    "Bridge-Wind Sprite":    ("elemental_caster", 18, 19, None, "cs_bridge_wind_sprite", "cs_wind_sprite", "caster",
                              "nature", ["Gust", "Shove off the Edge", "Windburn"]),
    # ---- the Wrack Shore
    "Wrack Roc":             ("beast_large", 18, 19, None, "cs_wrack_roc", "cs_storm_roc", "bruiser", "physical",
                              ["Talon Rake", "Wingbeat", "Battered"]),
    "Wrack Harpy":           ("humanoid_caster", 18, 19, None, "cs_wrack_harpy", "cs_storm_harpy", "caster",
                              "nature", ["Shriek", "Storm Call", "Deafened"]),
    "Squall Wraith":         ("elemental_caster", 19, 20, None, "cs_squall_wraith", "cs_vapour_wraith", "caster",
                              "frost", ["Freezing Rain", "Squall Line", "Soaked Through"]),
    "Nesting Thunderbeak":   ("beast_fast", 19, 20, None, "cs_nesting_thunderbeak", "cs_roc_chick", "beast",
                              "nature", ["Static Peck", "Crackling Screech", "Jolted"]),
    # ---- the Gnawed Rim
    "Gnawer Rimclimber":     ("beast_fast", 19, 20, None, "cs_gnawer_climber", "cs_gnawer_climber", "beast",
                              "physical", ["Hooked Climb", "Over the Rim", "Gnawed"]),
    "Rim Gnawer Drone":      ("beast_fast", 19, 20, None, "cs_gnawer_drone", "cs_gnawer_drone", "beast", "physical",
                              ["Grinding Mouth", "Swarm Up", "Crystal Dust"]),
    "Rim Spitter":           ("beast_fast", 19, 20, None, "cs_gnawer_spitter", "cs_gnawer_spitter", "caster",
                              "nature", ["Spit", "Acid Arc", "Eaten Through"]),
    "Chewed Rock Elemental": ("elemental_bruiser", 19, 20, None, "cs_chewed_rock_elemental", "cs_rubble_elemental",
                              "bruiser", "physical", ["Holed Fist", "Collapse", "Grit in the Joints"]),
    # ---- the Tithe Yards
    "Tithe Yard Legionary":  ("humanoid_warrior", 19, 21, None, "ae_legionary", "ae_legionary", "warrior", "physical",
                              ["Sunburst Blade", "Shield Line", "Drilled Stance"]),
    "Tithe Yard Inquisitor": ("humanoid_caster", 20, 21, None, "ae_inquisitor", "ae_inquisitor", "caster", "arcane",
                              ["Searching Light", "Interrogate", "Marked for Inspection"]),
    "Cargo Lifter Construct": ("elemental_bruiser", 19, 21, None, "cs_cargo_lifter", "cs_worker_golem", "bruiser",
                               "physical", ["Lifting Arm", "Drop the Load", "Pinned Under Crates"]),
    "Yard Gravity Binder":   ("humanoid_caster", 20, 21, None, "ae_gravity_binder", "ae_gravity_binder", "caster",
                              "arcane", ["Weight of Orders", "Gravity Well", "Leaden"]),
    # ---- the Bonded Stores
    "Woken Instrument":      ("elemental_caster", 20, 21, None, "cs_woken_instrument", "cs_loose_lens", "caster",
                              "arcane", ["Taking a Reading", "Calibration Flare", "Measured"]),
    "Wandering Orrery":      ("elemental_bruiser", 20, 21, None, "cs_wandering_orrery", "cs_orrery_construct",
                              "bruiser", "arcane", ["Swinging Arm", "Orbiting Rings", "Knocked Out of True"]),
    "Crated Specimen":       ("beast_large", 20, 22, None, "cs_crated_specimen", "cs_failed_experiment", "beast",
                              "nature", ["Out of the Crate", "Splintering Lunge", "Leaking"]),
    "Animated Ledger":       ("elemental_bruiser", 20, 22, None, "cs_animated_ledger", "cs_page_golem", "warrior",
                              "physical", ["Bound Fist", "Ledger Slam", "Entered in the Book"]),
    # ---- the Sunward Causeway
    "Causeway Sentinel":     ("humanoid_warrior", 21, 22, None, "ae_sentinel", "ae_sentinel", "warrior", "physical",
                              ["Causeway Halberd", "Hold the Road", "Braced"]),
    # ---- the rares
    "The Squallmother":      ("beast_large", 19, 19, 1.8, "cs_rare_squallmother", "cs_storm_roc", "rare", "nature",
                              ["Storm Talons", "Squall Wings", "Struck Down", "The Storm Comes Home"]),
    "The Rim's Mouth":       ("beast_large", 20, 20, 1.8, "cs_rare_rims_mouth", "cs_tether_gnawer", "rare",
                              "physical", ["Ring of Teeth", "Chew Through", "Dragged to the Edge", "Hunger"]),
    "Tallymaster Benedek Penhallow": ("humanoid_caster", 21, 21, 1.8, "cs_rare_tallymaster", "ae_officer", "rare",
                                      "arcane", ["Stamp of Office", "Audit", "Bonded", "Everything Accounted For"]),
    "Item Four Hundred and Six": ("elemental_caster", 21, 21, 1.8, "cs_rare_item_406", "cs_lens_blind", "rare",
                                  "arcane", ["Unlisted Beam", "Contents Unknown", "Held for Inventory",
                                             "Do Not Open"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_coffer_ring_caves
HANG_ROSTER = {
    "Underhang Gnawer":      ("beast_fast", 19, 20, None, "cs_gnawer_burrower", "cs_gnawer_burrower", "beast",
                              "physical", ["Underside Jaws", "Up Through the Rock", "Gnawed"]),
    "Underhang Crawler":     ("beast_large", 19, 20, None, "cs_underhang_crawler", "cs_chain_crawler", "bruiser",
                              "physical", ["Clinging Legs", "Drop on You", "Knocked Loose"]),
    "Drop Spitter":          ("beast_fast", 19, 20, None, "cs_gnawer_spitter", "cs_gnawer_spitter", "caster",
                              "nature", ["Spit Upward", "Acid Rain", "Eaten Through"]),
    "Drop Shade":            ("undead_caster", 19, 20, None, "cs_drop_shade", "cs_cloudborn_shade", "caster",
                              "shadow", ["Pull of the Drop", "Vertigo", "Falling Feeling"]),
    "The Rim-Eater":         ("beast_large", 20, 20, 2.3, "cs_boss_rim_eater", "cs_boss_underjaw", "boss",
                              "physical", ["Crystal-Grinding Maw", "Chew the Ledge", "Held in the Teeth",
                                           "The Rim Gives Way"]),
}
VAULTS_ROSTER = {
    "Vault Bondsman":        ("humanoid_warrior", 21, 22, None, "ae_warden", "ae_warden", "warrior", "physical",
                              ["Bondsman's Baton", "Hold the Line", "Sworn to the Stores"]),
    "Strongroom Sentinel":   ("elemental_bruiser", 21, 22, None, "cs_strongroom_sentinel", "cs_vault_warden",
                              "warrior", "arcane", ["Lock-Fist", "Seal the Door", "Plated"]),
    "Tallied Specimen":      ("beast_large", 21, 22, None, "cs_tallied_specimen", "cs_failed_experiment", "beast",
                              "nature", ["Tag-Torn Swipe", "Thrash", "Leaking Label"]),
    "Woken Lens":            ("elemental_caster", 21, 22, None, "cs_woken_lens", "cs_lens_warden", "caster",
                              "arcane", ["Downward Beam", "Refraction", "Glare"]),
    "Bonded Clerk":          ("humanoid_caster", 21, 22, None, "ae_officer", "ae_officer", "caster", "arcane",
                              ["Stamped Bolt", "Countermand", "Filed"]),
    "Depot-Marshal Hadria Vence": ("humanoid_warrior", 22, 22, 2.5, "cs_boss_hadria_vence", "ae_high_commander",
                                   "boss", "arcane", ["Marshal's Blade", "Seal of the Capital", "Held in Bond",
                                                      "By Order of Aurelion"]),
}
CAVE_ROSTERS = {UNDERHANG: HANG_ROSTER, VAULTS: VAULTS_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **HANG_ROSTER, **VAULTS_ROSTER}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE COFFER RING (generated by tools/build_coffer_ring_content.py; do not edit by hand)\n"
RULES_END = "    # END THE COFFER RING\n"


def write_sprite_rules():
    import re
    from tools import build_lenswold_content as LZC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = LZC.RULES_START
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
    if name == "The Rim-Eater":
        # it eats the ledge you're standing on, and at the end the whole rim goes
        k.append(heal("Chew the Crystal", int(b * 0.9), cooldown=6, school="nature"))
        k.append(dict(dmg("The Rim Gives Way", int(b * 1.5), cooldown=99, school="physical", is_aoe=True),
                      hp_below=0.25))
    if name == "Depot-Marshal Hadria Vence":
        # she binds you in the Ascendancy's seal, and at the end she breaks the strongroom's seal rather than lose it
        k.append(stun_hit("Bound by Order", int(b * 0.5), cooldown=7, school="arcane"))
        k.append(dict(dmg("Break the Seal", int(b * 1.6), cooldown=99, school="arcane", is_aoe=True),
                      hp_below=0.25))
    return k


TABLES = {
    CR: {
        "open_zone": {"Stormcrest Gull": 3, "Cloudskate": 2, "Bridge-Wind Sprite": 2},
        "subzones": {
            "The Lightbridge Landing": {"Stormcrest Gull": 5, "Cloudskate": 4, "Bridge-Wind Sprite": 4},
            "Farbeacon": {},
            "The Wrack Shore": {"Wrack Roc": 4, "Wrack Harpy": 5, "Squall Wraith": 3, "Nesting Thunderbeak": 4,
                                "The Squallmother": 0},
            "The Gnawed Rim": {"Gnawer Rimclimber": 5, "Rim Gnawer Drone": 4, "Rim Spitter": 3,
                               "Chewed Rock Elemental": 3, "The Rim's Mouth": 0},
            "The Tithe Yards": {"Tithe Yard Legionary": 5, "Tithe Yard Inquisitor": 3, "Cargo Lifter Construct": 4,
                                "Yard Gravity Binder": 2, "Tallymaster Benedek Penhallow": 0},
            "The Bonded Stores": {"Woken Instrument": 4, "Wandering Orrery": 3, "Crated Specimen": 4,
                                  "Animated Ledger": 3, "Item Four Hundred and Six": 0},
            "The Sunward Causeway": {"Causeway Sentinel": 4, "Squall Wraith": 2, "Wrack Roc": 1},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "The Squallmother": [
        ("Squallmother's Pinion Cloak", "back", "of the Eagle", None, "str_int_hybrid"),
        ("Storm-Laid Eggshell Charm", "trinket", "of the Owl", None, "spi_healer"),
        ("Wrack-Feather Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Thunderbeak Talon", "main_hand", "of the Sorcerer", ("w", "dagger"), "int_caster")],
    "The Rim's Mouth": [
        ("Rim-Chewed Greaves", "feet", "of the Bear", ("a", "plate"), "str_physical"),
        ("Ring of Grinding Teeth", "ring", "of the Wolf", None, "agi_int_hybrid"),
        ("Crystal-Dust Shroud", "chest", "of Intellect", ("a", "cloth"), "int_caster"),
        ("Gnawed Anchor Pick", "two_hand", "of the Tiger", ("w", "polearm"), "agi_physical")],
    "Tallymaster Benedek Penhallow": [
        ("Tallymaster's Stamp", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Bonded Clerk's Gloves", "hands", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Yard-Issue Hauberk", "chest", "of the Bear", ("a", "mail"), "str_physical"),
        ("Inventory Seal Ring", "ring", "of the Eagle", None, "str_int_hybrid")],
    "Item Four Hundred and Six": [
        ("Unlisted Lens", "trinket", "of the Invoker", None, "int_caster"),
        ("Packing-Straw Wraps", "wrist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Crate-Lid Bulwark", "off_hand", "of the Bear", ("w", "shield"), "str_physical"),
        ("Do-Not-Open Mantle", "shoulder", "of the Prophet", ("a", "mail"), "spi_healer")],
}
CAVE_POOLS = {
    "The Rim-Eater": [
        ("Rim-Eater's Crystal Maw", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Underhang Spaulders", "shoulder", "of the Bear", ("a", "plate"), "str_physical"),
        ("Drop-Walker's Boots", "feet", "of the Hunt", ("a", "leather"), "agi_physical"),
        ("Ledge-Hold Gauntlets", "hands", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "Depot-Marshal Hadria Vence": [
        ("Marshal's Sunburst Blade", "main_hand", "of the Champion", ("w", "sword_1h"), "str_physical"),
        ("Bonded Strongroom Key", "neck", "of the Physician", None, "spi_healer"),
        ("Depot Seal Breastplate", "chest", "of the Eagle", ("a", "plate"), "str_int_hybrid"),
        ("Vence's Requisition Robes", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster")],
}

#: gathering at 18-22: iron, silver and the first gold; kingsblood, liferoot, fadeleaf and goldthorn; ironbark
NODES = {
    "coffer_ring": {"slots": 18, "active_percent": 0.5, "table": {
        "herb_kingsblood": 2, "herb_liferoot": 2, "herb_fadeleaf": 2, "herb_goldthorn": 1,
        "ore_iron": 3, "ore_silver": 1, "ore_gold": 1, "wood_ironbark_stump": 2, "wood_ashwood": 2}},
}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_coffer_ring as M
    declared = {s[0] for s in M.SUBZONES}
    if set(TABLES[CR]["subzones"]) != declared:
        bad.append(f"subzones disagree with the map: {sorted(set(TABLES[CR]['subzones']) ^ declared)}")
    named = set(TABLES[CR]["open_zone"])
    for s in TABLES[CR]["subzones"].values():
        named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_coffer_ring_caves as CC
    CC.build_underhang_full()
    CC.build_vaults_full()
    for cave, mapped in ((UNDERHANG, CC.HANG_BOSSES), (VAULTS, CC.VAULTS_BOSSES)):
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
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "cri_")
    hang_loot, hrow = build_loot({"The Rim-Eater": CAVE_POOLS["The Rim-Eater"]}, HANG_ROSTER, 2, "crb_")
    vault_loot, vrow = build_loot({"Depot-Marshal Hadria Vence": CAVE_POOLS["Depot-Marshal Hadria Vence"]},
                                  VAULTS_ROSTER, 3, "crb_")
    cave_loot = {**hang_loot, **vault_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + hrow + vrow)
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
        # an empty table is a settlement (Farbeacon): flag it safe, or it falls through to the open zone's table
        entry["subzones"] = {s: dict({"name": s, "creatures": dict(c)}, **({"safe": True} if not c else {}))
                             for s, c in table["subzones"].items()}
        entry.setdefault("caves", {}).update(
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
    nodes["coffer_ring"]["fishing"] = fishing(18, 22)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path, loot, note in (
            (RARE_LOOT, rare_loot, "The Coffer Ring's open-world rares (18-22). ONE item per kill from the rare's "
                                   "four; item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Coffer Ring's caves: the Rim-Eater (the Underhang, 20, item "
                                   "level + 2) and Depot-Marshal Hadria Vence (the Bonded Vaults, 22, item level + 3). "
                                   "ONE item per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_coffer_ring_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(HANG_ROSTER)} in the Underhang, "
          f"{len(VAULTS_ROSTER)} in the Bonded Vaults; {len(rows) + len(hrow) + len(vrow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
