#!/usr/bin/env python3
"""The Crownlands' creatures, rares, the two caves' bosses, encounter tables, loot, gathering and fishing (18-24).
Idempotent.

    PYTHONPATH=. python3 tools/build_crownlands_content.py [--dry]

docs/crownlands_brief.md. Kyle, 29 Nov 2026, on what you fight: "Ascendancy forces, Garden beasts, Woken guardians".

    THE CROWNLANDS (18-24)
      The Crown Stair Foot   the estates' hunting stock loose at the stair's foot          rare: The Emperor Stag
      The Hanging Gardens    the gardens of fled houses gone wild, and what lived in them   rare: The Hedge Wyrm
      The Sun Road           the Ascendancy's checkpoints and levy patrols                  rare: Tollmaster Aurin Daskell
      Ardenhall's Gate       House Ardenne's island: nothing spawns
      The Founders' Isles    the houses' founders in marble, and the guardians under them   rare: The First Founder
      The Valcrest Bastide   the garrison in a house's estate                               rare: Castellan Dovrin Quell
      The Gate Approach      the last checkpoints before Aurelion's north gate              rare: Gate-Captain Lysenne Orrow
      The Folly Grottoes (cave, 20-21)                                                      boss: Sovereign
      The Levy Vaults (cave, 23-24), the finale                                             boss: Lord-Warden Ilvane Kestrane

SPRITES. The Ascendancy keeps the art already drawn (legionaries, lancers, binders, inquisitors, sentinels, wardens,
officers, walkers). Everything else stands in on borrowed art and names its own for the Crownlands' creature sheet;
sprite() takes it the moment it's on disk.

THE NUMBERS are the start route's (tools/build_gilded_canopy_content.py): rares at x1.8, Sovereign x2.3, the
Lord-Warden x2.5; ONE item per kill from four, item level the creature's level + 3 (+ 2 for the Folly Grottoes, + 3 for
the Levy Vaults).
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

RARE_LOOT = ROOT / "data/loot/crownlands_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/crownlands_cave_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
CL, TOWN = "The Crownlands", "Ardenhall"
GROTTOES, VAULTS = "The Folly Grottoes", "The Levy Vaults"
ZONE_LEVELS = {CL: [18, 24], TOWN: [20, 20], GROTTOES: [20, 21], VAULTS: [23, 24]}

#: name -> (template, lo, hi, rare/boss multiplier or None, meant art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Crown Stair Foot (18-19): the estates' hunting stock, loose
    "Gilded Hart":             ("beast_large", 18, 19, None, "cw_gilded_hart", "cs_sap_stag", "bruiser", "physical",
                                ["Gold-Tipped Antlers", "Bounding Charge", "Trampled"]),
    "Estate Hunting Lynx":     ("beast_fast", 18, 19, None, "cw_hunting_lynx", "cs_canopy_lynx", "beast", "physical",
                                ["Collar-Torn Claws", "Pounce", "Bled"]),
    "Sunwing Falcon":          ("beast_fast", 18, 19, None, "cw_sunwing_falcon", "cs_quillwing", "beast", "physical",
                                ["Hooded Strike", "Stoop", "Raked"]),
    # ---- the Hanging Gardens (19-20): the fled houses' gardens gone wild
    "Runaway Topiary":         ("elemental_bruiser", 19, 20, None, "cw_runaway_topiary", "cs_thorn_bramble",
                                "bruiser", "nature", ["Clipped Branch", "Hedge Wall", "Snagged"]),
    "Gilded Peafowl":          ("beast_fast", 19, 20, None, "cw_gilded_peafowl", "cs_thornwing", "caster", "arcane",
                                ["Dazzling Fan", "Shriek", "Dazzled"]),
    "Honeyguard Wasp":         ("beast_fast", 19, 20, None, "cw_honeyguard_wasp", "cs_honeywing_wasp", "beast",
                                "nature", ["Honey Sting", "Swarm", "Swollen"]),
    "Menagerie Ape":           ("beast_large", 19, 20, None, "cw_menagerie_ape", "cs_goldback_ape", "bruiser",
                                "physical", ["Chain-Fist", "Rattle the Bars", "Pummelled"]),
    # ---- the Sun Road (20-22): the Ascendancy's checkpoints and patrols
    "Sun Road Legionary":      ("humanoid_warrior", 20, 21, None, "ae_legionary", "ae_legionary", "warrior",
                                "physical", ["Sunburst Blade", "Shield Line", "Drilled Stance"]),
    "Levy Assessor":           ("humanoid_caster", 20, 21, None, "cw_levy_assessor", "ae_officer", "caster", "arcane",
                                ["Assessed Bolt", "Levy Seal", "Taxed"]),
    "Road Sky Lancer":         ("humanoid_warrior", 21, 22, None, "ae_sky_lancer", "ae_sky_lancer", "warrior",
                                "physical", ["Lance Thrust", "Dive from Above", "Run Through"]),
    "Checkpoint Construct":    ("elemental_bruiser", 20, 22, None, "cw_checkpoint_construct", "ae_scout_construct",
                                "bruiser", "arcane", ["Barrier Arm", "Halt", "Held at the Gate"]),
    # ---- the Founders' Isles (21-22): the guardians that woke under the founders
    "Woken Founder's Statue":  ("elemental_bruiser", 21, 22, None, "cw_founder_statue", "cs_archive_sentinel",
                                "bruiser", "physical", ["Marble Fist", "Founder's Weight", "Cracked Ribs"]),
    "Monument Sentinel":       ("elemental_bruiser", 21, 22, None, "cw_monument_sentinel", "cs_pylon_sentinel",
                                "warrior", "arcane", ["Gilded Halberd", "Stand Watch", "Braced"]),
    "Plinth Wisp":             ("elemental_caster", 21, 22, None, "cw_plinth_wisp", "cs_star_wisp", "caster",
                                "holy", ["Remembrance", "Votive Flare", "Dazed"]),
    "Marble Hound":            ("elemental_bruiser", 21, 22, None, "cw_marble_hound", "ae_construct_hound", "beast",
                                "physical", ["Stone Bite", "Guard the Plinth", "Worried"]),
    # ---- the Valcrest Bastide (22-23): the garrison in a house's estate
    "Valcrest Household Guard": ("humanoid_warrior", 22, 23, None, "cw_valcrest_guard", "ae_city_guard", "warrior",
                                 "physical", ["House Halberd", "For Valcrest", "Pinned"]),
    "Bastide Gravity Binder":  ("humanoid_caster", 22, 23, None, "ae_gravity_binder", "ae_gravity_binder", "caster",
                                "arcane", ["Weight of Orders", "Gravity Well", "Leaden"]),
    "Bastide Inquisitor":      ("humanoid_caster", 22, 23, None, "ae_inquisitor", "ae_inquisitor", "caster", "arcane",
                                ["Searching Light", "Interrogate", "Marked for Inspection"]),
    "Bastide Siege Walker":    ("elemental_bruiser", 22, 23, None, "ae_siege_walker", "ae_siege_walker", "bruiser",
                                "physical", ["Stamping Leg", "Bombard", "Shaken"]),
    # ---- the Gate Approach (23-24): the last checkpoints
    "North Gate Sentinel":     ("humanoid_warrior", 23, 24, None, "ae_sentinel", "ae_sentinel", "warrior", "physical",
                                ["Gate Halberd", "Hold the Road", "Braced"]),
    "Gate Storm Caller":       ("humanoid_caster", 23, 24, None, "ae_storm_caller", "ae_storm_caller", "caster",
                                "nature", ["Called Lightning", "Gale", "Static"]),
    "North Gate Warden":       ("humanoid_warrior", 23, 24, None, "ae_warden", "ae_warden", "warrior", "physical",
                                ["Warden's Baton", "Hold the Line", "Sworn to the Gate"]),
    # ---- the rares
    "The Emperor Stag":        ("beast_large", 19, 19, 1.8, "cw_rare_emperor_stag", "cs_mossback_elder", "rare",
                                "physical", ["Crowned Antlers", "Imperial Charge", "Gored", "The Hunt's Prize"]),
    "The Hedge Wyrm":          ("beast_large", 20, 20, 1.8, "cw_rare_hedge_wyrm", "cs_gilded_serpent", "rare",
                                "nature", ["Coil Through the Hedge", "Thorned Bite", "Constricted", "Overgrowth"]),
    "Tollmaster Aurin Daskell": ("humanoid_caster", 21, 21, 1.8, "cw_rare_tollmaster", "ae_officer", "rare",
                                 "arcane", ["Toll Stamp", "Double the Levy", "Indebted", "Everyone Pays Twice"]),
    "The First Founder":       ("elemental_bruiser", 22, 22, 1.8, "cw_rare_first_founder", "cs_rune_golem", "rare",
                                "holy", ["Founder's Sceptre", "The Old Oath", "Humbled", "Nine Hundred Years"]),
    "Castellan Dovrin Quell":  ("humanoid_warrior", 23, 23, 1.8, "cw_rare_castellan", "ae_high_commander", "rare",
                                "physical", ["Castellan's Blade", "Close the Gates", "Held", "The Bastide Stands"]),
    "Gate-Captain Lysenne Orrow": ("humanoid_warrior", 24, 24, 1.8, "cw_rare_gate_captain", "ae_lancer_mounted",
                                   "rare", "physical", ["Captain's Lance", "Charge the Road", "Ridden Down",
                                                        "No One Passes"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_crownlands_caves
GROT_ROSTER = {
    "Grotto Lynx":             ("beast_fast", 20, 21, None, "cw_hunting_lynx", "cs_canopy_lynx", "beast", "physical",
                                ["Out of the Dark", "Pounce", "Bled"]),
    "Shell-Room Crawler":      ("beast_large", 20, 21, None, "cw_shell_crawler", "cs_glasswater_crab", "bruiser",
                                "physical", ["Shell-Crusted Claw", "Scuttle", "Pinched"]),
    "Folly Wisp":              ("elemental_caster", 20, 21, None, "cw_folly_wisp", "cs_water_wisp", "caster", "frost",
                                ["Fountain Spray", "Party Lights", "Chilled"]),
    "Menagerie Escapee":       ("beast_large", 20, 21, None, "cw_menagerie_ape", "cs_goldback_ape", "bruiser",
                                "physical", ["Chain-Fist", "Rattle the Bars", "Pummelled"]),
    "Sovereign":               ("beast_large", 21, 21, 2.3, "cw_boss_sovereign", "cs_royal_skyhound", "boss",
                                "physical", ["Gilded Mane", "Sovereign's Roar", "Pinned Beneath", "Last of the Menagerie"]),
}
VAULT_ROSTER = {
    "Vault Assessor":          ("humanoid_caster", 23, 24, None, "ae_officer", "ae_officer", "caster", "arcane",
                                ["Stamped Bolt", "Countermand", "Filed"]),
    "Levy Strongroom Construct": ("elemental_bruiser", 23, 24, None, "cs_strongroom_sentinel", "cs_strongroom_sentinel",
                                  "warrior", "arcane", ["Lock-Fist", "Seal the Door", "Plated"]),
    "Levy Vault Legionary":    ("humanoid_warrior", 23, 24, None, "ae_legionary", "ae_legionary", "warrior",
                                "physical", ["Sunburst Blade", "Shield Line", "Drilled Stance"]),
    "Seal Warden":             ("humanoid_warrior", 23, 24, None, "ae_warden", "ae_warden", "warrior", "physical",
                                ["Warden's Baton", "Hold the Line", "Sworn to the Seals"]),
    "Lord-Warden Ilvane Kestrane": ("humanoid_warrior", 24, 24, 2.5, "cw_boss_kestrane", "ae_high_commander", "boss",
                                    "arcane", ["Lord-Warden's Blade", "The Levy Falls Due", "Held in Bond",
                                               "By Right of the Ascendancy"]),
}
CAVE_ROSTERS = {GROTTOES: GROT_ROSTER, VAULTS: VAULT_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **GROT_ROSTER, **VAULT_ROSTER}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE CROWNLANDS (generated by tools/build_crownlands_content.py; do not edit by hand)\n"
RULES_END = "    # END THE CROWNLANDS\n"


def write_sprite_rules():
    # a quote in a name ("Crowbar" Dunn) is written \x22: the rules are double-quoted raw strings
    import re
    from tools import build_shardcut_content as CRC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower()).replace(chr(34), chr(92) + "x22")}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = CRC.RULES_START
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
    if name == "Sovereign":
        # the last of the menagerie: it pins you under a paw, and at the end it roars the whole grotto down on you
        k.append(stun_hit("Pinned Beneath", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dict(dmg("Last of the Menagerie", int(b * 1.5), cooldown=99, school="physical", is_aoe=True),
                      hp_below=0.25))
    if name == "Lord-Warden Ilvane Kestrane":
        # he binds you in the levy's bond, heals off what's been levied, and at the end he burns the seals sooner
        # than give them back
        k.append(stun_hit("Held in Bond", int(b * 0.5), cooldown=7, school="arcane"))
        k.append(heal("Draw on the Levy", int(b * 0.8), cooldown=7, school="arcane"))
        k.append(dict(dmg("Burn the Seals", int(b * 1.6), cooldown=99, school="fire", is_aoe=True),
                      hp_below=0.25))
    return k


TABLES = {
    CL: {
        "open_zone": {"Gilded Hart": 3, "Estate Hunting Lynx": 2, "Sunwing Falcon": 2},
        "subzones": {
            "The Crown Stair Foot": {"Gilded Hart": 5, "Estate Hunting Lynx": 4, "Sunwing Falcon": 4,
                                     "The Emperor Stag": 0},
            "The Hanging Gardens": {"Runaway Topiary": 4, "Gilded Peafowl": 4, "Honeyguard Wasp": 4,
                                    "Menagerie Ape": 3, "The Hedge Wyrm": 0},
            "The Sun Road": {"Sun Road Legionary": 5, "Levy Assessor": 3, "Road Sky Lancer": 3,
                             "Checkpoint Construct": 3, "Tollmaster Aurin Daskell": 0},
            "Ardenhall's Gate": {},
            "The Founders' Isles": {"Woken Founder's Statue": 4, "Monument Sentinel": 4, "Plinth Wisp": 3,
                                    "Marble Hound": 4, "The First Founder": 0},
            "The Valcrest Bastide": {"Valcrest Household Guard": 5, "Bastide Gravity Binder": 3,
                                     "Bastide Inquisitor": 3, "Bastide Siege Walker": 2, "Castellan Dovrin Quell": 0},
            "The Gate Approach": {"North Gate Sentinel": 5, "Gate Storm Caller": 3, "North Gate Warden": 4,
                                  "Gate-Captain Lysenne Orrow": 0},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "The Emperor Stag": [
        ("Emperor's Antler Crown", "head", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Stag-Hide Cloak", "back", "of the Bear", None, "str_physical"),
        ("Hart's-Heart Charm", "trinket", "of the Owl", None, "spi_healer"),
        ("Gold-Tipped Bow", "ranged", "of the Wolf", ("w", "bow"), "agi_int_hybrid")],
    "The Hedge Wyrm": [
        ("Hedge-Scale Leggings", "legs", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Clipped-Thorn Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Coiled Girdle", "waist", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Overgrowth Sabatons", "feet", "of the Bear", ("a", "plate"), "str_physical")],
    "Tollmaster Aurin Daskell": [
        ("Tollmaster's Ledger", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Levy-Gold Signet", "ring", "of the Sorcerer", None, "int_caster"),
        ("Toll-Road Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Assessor's Cord", "waist", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "The First Founder": [
        ("Founder's Scepter", "main_hand", "of the Prophet", ("w", "mace_1h"), "spi_healer"),
        ("Marble Mantle", "shoulder", "of the Champion", ("a", "plate"), "str_physical"),
        ("Oath-Carved Vambraces", "wrist", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Plinth-Stone Pendant", "neck", "of Intellect", None, "int_caster")],
    "Castellan Dovrin Quell": [
        ("Castellan's Blade", "main_hand", "of the Champion", ("w", "sword_1h"), "str_physical"),
        ("Bastide Keyring", "trinket", "of the Monkey", None, "agi_physical"),
        ("Valcrest Tabard-Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Garrison Greaves", "legs", "of the Wolf", ("a", "leather"), "agi_int_hybrid")],
    "Gate-Captain Lysenne Orrow": [
        ("Gate-Captain's Lance", "two_hand", "of the Tiger", ("w", "polearm"), "agi_physical"),
        ("North Gate Pauldrons", "shoulder", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Captain's Sash", "waist", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Gatewarden's Bulwark", "off_hand", "of the Bear", ("w", "shield"), "str_physical")],
}
CAVE_POOLS = {
    "Sovereign": [
        ("Sovereign's Gilded Mane", "back", "of the Wolf", None, "agi_int_hybrid"),
        ("Menagerie Keeper's Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Grotto-Pearl Diadem", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Lion-Tamer's Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical")],
    "Lord-Warden Ilvane Kestrane": [
        ("Lord-Warden's Blade", "two_hand", "of the Champion", ("w", "sword_2h"), "str_physical"),
        ("Seal of the Approaches Pendant", "neck", "of the Physician", None, "spi_healer"),
        ("Kestrane's Levy Robes", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Approach-Warden's Hauberk", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
}

#: gathering at 18-24: iron, silver and gold; kingsblood, liferoot, fadeleaf and goldthorn; the estates' ironbark
NODES = {
    "crownlands": {"slots": 20, "active_percent": 0.5, "table": {
        "herb_kingsblood": 2, "herb_liferoot": 3, "herb_fadeleaf": 2, "herb_goldthorn": 2,
        "ore_iron": 3, "ore_silver": 1, "ore_gold": 1, "wood_ironbark_stump": 2, "wood_ashwood": 1}},
}
FISH_LEVELS = {"crownlands": (18, 24)}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_crownlands as N
    for zone, mod in ((CL, N),):
        declared = {s[0] for s in mod.SUBZONES}
        if set(TABLES[zone]["subzones"]) != declared:
            bad.append(f"{zone}: subzones disagree with the map: {sorted(set(TABLES[zone]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_crownlands_caves as CC
    CC.build_grottoes_full()
    CC.build_vaults_full()
    for cave, mapped in ((GROTTOES, CC.GROT_BOSSES), (VAULTS, CC.VAULT_BOSSES)):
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
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "cli_")
    work_loot, wrow = build_loot({"Sovereign": CAVE_POOLS["Sovereign"]}, GROT_ROSTER, 2, "clb_")
    heart_loot, hrow = build_loot({"Lord-Warden Ilvane Kestrane": CAVE_POOLS["Lord-Warden Ilvane Kestrane"]},
                                  VAULT_ROSTER, 3, "clb_")
    cave_loot = {**work_loot, **heart_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + wrow + hrow)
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
        # an empty table is a settlement (Ardenhall's Gate): flag it safe, or it falls through to the open zone's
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
    for k, (lo, hi) in FISH_LEVELS.items():
        nodes[k]["fishing"] = fishing(lo, hi)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path, loot, note in (
            (RARE_LOOT, rare_loot, "The Crownlands' open-world rares (18-24). ONE item per kill from the rare's "
                                   "four; item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Crownlands' caves: Sovereign (the Folly Grottoes, 21, item level "
                                   "+ 2) and Lord-Warden Ilvane Kestrane (the Levy Vaults, 24, item level + 3). ONE item "
                                   "per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_crownlands_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(GROT_ROSTER)} in the Folly Grottoes, "
          f"{len(VAULT_ROSTER)} in the Levy Vaults; {len(rows) + len(wrow) + len(hrow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
