#!/usr/bin/env python3
"""The Spire's Root (60): creatures, fighting kits, the encounter tables, boss loot and the Atlas lore. Idempotent.

    PYTHONPATH=. python3 tools/build_spires_root_content.py [--dry]

Aurelion's third dungeon, the pure-60 one (Kyle's pick, 17 Dec 2026), three floors (Kyle: "make bigger dungeons
multi-floor"). The map is tools/handbuilt_spires_root.py and the fights are combat/encounters/spires_root.py. No
dungeon-wide rule; two mechanics a boss on normal, no answer repeated except in the last boss's phases.

  THE UNDERVAULTS    Siege-Marshal Helmund Bramm, The Root Sentinel; heroic only: Halverd, the Last Spireguard
  THE BRACE HALLS    The Stone Hand, Grand Artificer Isembard Tolle
  THE ANCHOR HEART   Cutter-General Odalys Vantren, Hierarch Cassius Morvaine

THE MYSTERY PIECE stays where the map puts it: three braces, two holding, the third cut away. No lore here says more.
THE NUMBERS: bosses at x2.5, the Hierarch x2.8. Packs of 4 and 5, all 60. LOOT: one item per kill from the boss's
four, item level 63. The Hierarch has two epics of his own at 5% (tools/epic_table.py).
ART: each creature names its own "sr_" sprite, with a stand-in until the Aurelion dungeons' second sheet lands.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg)
from tools.build_white_expanse_content import build_loot  # noqa: E402
from tools import handbuilt_spires_root as LP  # noqa: E402

LOOT = ROOT / "data/loot/spires_root_boss_loot.json"
PARENT = LP.REGION
FINAL = "Hierarch Cassius Morvaine"
HEROIC_ONLY = ("Halverd, the Last Spireguard",)

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
TRASH = {
    # the Undervaults
    "Ascendancy Vanguard":    ("humanoid_warrior", 60, 60, None, "sr_asc_vanguard", "ae_guard_lysse", "warrior",
                               "physical", ["Vanguard's Blade", "Hold the Stair", "Driven Back"]),
    "Ascendancy Vault-Sapper": ("humanoid_caster", 60, 60, None, "sr_vault_sapper", "cs_asc_sap_tapper", "caster",
                                "fire", ["Blasting Charge", "Mine the Vault", "Scorched"]),
    "Undervault Warden":      ("elemental_bruiser", 60, 60, None, "sr_undervault_warden", "cs_founders_warden",
                               "bruiser", "physical", ["Foundation Fist", "Guard the Vault", "Crushed"]),
    # the Brace Halls
    "Ascendancy Brace-Cutter": ("humanoid_warrior", 60, 60, None, "sr_brace_cutter", "cs_asc_feller", "warrior",
                                "physical", ["Cutting Saw", "Score the Brace", "Sawn"]),
    "Ascendancy Lens-Adept":  ("humanoid_caster", 60, 60, None, "sr_lens_adept", "ae_inquisitor", "caster", "arcane",
                               ["Focused Beam", "Burn the Join", "Seared"]),
    "Brace-Stone Golem":      ("elemental_bruiser", 60, 60, None, "sr_brace_golem", "cs_anchor_golem", "bruiser",
                               "physical", ["Stone Arm", "Bear the Weight", "Pressed"]),
    # the Anchor Heart
    "Ascendancy Anchor-Binder": ("humanoid_caster", 60, 60, None, "sr_anchor_binder", "sc_tp_inquisitor", "caster",
                                 "arcane", ["Binding Bolt", "Tie It Down", "Bound"]),
    "Choir Shard":            ("elemental_caster", 60, 60, None, "sr_choir_shard", "cs_crystal_drone", "caster",
                               "arcane", ["Resonant Note", "Sing Back", "Ringing"]),
    "Heart-Crystal Elemental": ("elemental_bruiser", 60, 60, None, "sr_heart_elemental", "sc_geode_guardian",
                                "bruiser", "physical", ["Crystal Fist", "Grow Over", "Encased"]),
}
ADDS = {
    "Ascendancy Shock-Trooper": ("humanoid_warrior", 60, 60, None, "sr_shock_trooper", "ab_intake_warden", "warrior",
                                 "physical", ["Shock Baton", "Push Through", "Jolted"]),
    "Brace-Stone Fist":       ("elemental_bruiser", 60, 60, None, "sr_brace_fist", "sc_bound_golem", "bruiser",
                               "physical", ["Knuckle", "Grip", "Gripped"]),
    "Lens Construct":         ("elemental_caster", 60, 60, None, "sr_lens_construct", "ae_shield_drone", "caster",
                               "arcane", ["Lens Flash", "Refocus", "Dazzled"]),
    "Anchor-Heart Shard":           ("elemental_caster", 60, 60, None, "sr_anchor_shard", "sc_loose_shardling", "caster",
                               "arcane", ["Shard Flick", "Break Away", "Splintered"]),
}
BOSSES_ROSTER = {
    "Siege-Marshal Helmund Bramm":  ("humanoid_warrior", 60, 60, 2.5, "sr_boss_bramm", "vh_honour_guard", "boss",
                                     "physical", ["Siege Hammer"]),
    "The Root Sentinel":            ("elemental_bruiser", 60, 60, 2.5, "sr_boss_root_sentinel",
                                     "cs_boss_wellstone_warden", "boss", "physical", ["Sentinel's Fist"]),
    "Halverd, the Last Spireguard": ("humanoid_warrior", 60, 60, 2.5, "sr_boss_halverd", "ae_city_guard", "boss",
                                     "physical", ["Spireguard's Glaive"]),
    "The Stone Hand":               ("elemental_bruiser", 60, 60, 2.5, "sr_boss_stone_hand", "ae_construct_titan",
                                     "boss", "physical", ["Open Palm"]),
    "Grand Artificer Isembard Tolle": ("humanoid_caster", 60, 60, 2.5, "sr_boss_tolle", "ae_magister", "boss",
                                       "arcane", ["Artificer's Bolt"]),
    "Cutter-General Odalys Vantren": ("humanoid_warrior", 60, 60, 2.5, "sr_boss_vantren", "cs_asc_camp_warden",
                                      "boss", "physical", ["Cutter's Edge"]),
    "Hierarch Cassius Morvaine":    ("humanoid_caster", 60, 60, 2.8, "sr_boss_morvaine", "ae_inquisitor", "boss",
                                     "arcane", ["Hierarch's Word"]),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)
FLOOR_TRASH = {f: {m for p in LP.trash(f) for (_x, _y, m, _l) in p} for f in LP.FLOORS}


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE SPIRE'S ROOT (generated by tools/build_spires_root_content.py; do not edit by hand)\n"
RULES_END = "    # END THE SPIRE'S ROOT\n"


def write_sprite_rules():
    import re
    from tools import build_oubliette_content as ER
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        assert ER.RULES_START in s
        s = s.replace(ER.RULES_START, block + ER.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


#: each boss's heavier hit (its basic attack is the first name in the roster)
HEAVY = {"Siege-Marshal Helmund Bramm": "Breach the Door", "The Root Sentinel": "Foundation Strike",
         "Halverd, the Last Spireguard": "Last Stand", "The Stone Hand": "Closing Fist",
         "Grand Artificer Isembard Tolle": "Cutting Lens", "Cutter-General Odalys Vantren": "General's Cut",
         "Hierarch Cassius Morvaine": "Weight of the City"}


def _summon(ability, creature, count=1, max_alive=2, casts=3):
    return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": count,
                        "level_offset": -1, "max_alive": max_alive, "max_casts": casts})


def kit(name):
    """Trash: the shared kit shapes. Bosses: lean (a basic and one heavier hit), plus the summon a fixate mechanic in
    the script needs. The script makes the fight."""
    if not ROSTER[name][3]:
        saved = GCC.ALL
        GCC.ALL = {n: r[:9] for n, r in ROSTER.items()}
        try:
            return GCC.kit(name)
        finally:
            GCC.ALL = saved
    b = GCC.B(ROSTER[name][2])
    s = ROSTER[name][7]
    k = [dmg(ROSTER[name][8][0], int(b * 1.25), school=s), dmg(HEAVY[name], int(b * 1.6), cooldown=4, school=s)]
    extra = {"The Stone Hand": [_summon("The Braces Wake", "Brace-Stone Fist")]}.get(name, [])
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template); every pool covers three roles or more
POOLS = {
    "Siege-Marshal Helmund Bramm": [
        ("Siege-Marshal's Breaching Hammer", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Bramm's Campaign Coat", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Palace-Stair Treads", "feet", "of the Hunt", ("a", "leather"), "agi_physical"),
        ("Undervault Field Dressing", "off_hand", "of the Physician", ("w", "tome"), "spi_healer")],
    "The Root Sentinel": [
        ("Root Sentinel's Bulwark", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Foundation-Stone Pendant", "neck", "of the Sorcerer", None, "int_caster"),
        ("Gatewarden's Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Oldest Vault's Mantle", "shoulder", "of the Prophet", ("a", "cloth"), "spi_healer")],
    "Halverd, the Last Spireguard": [
        ("Glaive of the Last Spireguard", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Treasury Keeper's Band", "ring", "of the Physician", None, "spi_healer"),
        ("Spireguard's Gauntlets", "hands", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Halverd's Oath-Book", "off_hand", "of the Invoker", ("w", "tome"), "int_caster")],
    "The Stone Hand": [
        ("Knuckle of the Brace", "main_hand", "of the Champion", ("w", "fist_weapon"), "str_physical"),
        ("Giant-Hewn Girdle", "waist", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Brace-Stone Signet", "ring", "of the Sorcerer", None, "int_caster"),
        ("Palm-Worn Wraps", "wrist", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "Grand Artificer Isembard Tolle": [
        ("Tolle's Cutting Lens", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Artificer's Brace-Calipers", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Grand Artificer's Robes", "chest", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Brace-Cutter's Pauldrons", "shoulder", "of the Defender", ("a", "plate"), "str_physical")],
    "Cutter-General Odalys Vantren": [
        ("Vantren's Anchor-Saw", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Cutter-General's Helm", "head", "of the Champion", ("a", "plate"), "str_physical"),
        ("Choir-Glass Choker", "neck", "of the Physician", None, "spi_healer"),
        ("Ledge-Walker's Cowl", "head", "of the Invoker", ("a", "cloth"), "int_caster")],
    "Hierarch Cassius Morvaine": [
        ("Hierarch's Anchor-Staff", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Morvaine's Bound Vestments", "chest", "of the Prophet", ("a", "mail"), "spi_healer"),
        ("Anchor-Heart Greatsword", "two_hand", "of the Champion", ("w", "sword_2h"), "str_physical"),
        ("Hierarch's Seal of Office", "ring", "of the Hunt", None, "agi_physical")],
}

LORE_TEXT = {
    LP.NAME: "Under the Spire Palace is the crystal anchor that holds Aurelion in the sky, and the Ascendancy has come "
             "for it. They came down the palace's own stair, through the foundations, and they mean to take the anchor "
             "and the city with it. The anchor is held by three great braces. One was cut for a Kharad's hands, one "
             "was bored with a Veyr's wind-channels, and one is Aetherian. Only two still hold. The third was cut away "
             "long ago, on purpose.",
    "Siege-Marshal Helmund Bramm": "Bramm led the Ascendancy down through the palace's foundations, and he keeps "
                                   "sending another wave down the stair behind him until someone thins it out. He "
                                   "fires his siege crews' volleys across a whole row of the party.",
    "The Root Sentinel": "The palace's oldest guardian stood asleep at the Foundation Gate for longer than the palace has "
                         "stood on top of it, and the siege woke it. It trusts nobody now. It seals itself in and most "
                         "blows glance off until the seal opens, and it sounds the foundations, which the whole party "
                         "feels unless someone stops it.",
    "Halverd, the Last Spireguard": "Halverd is the last of the palace guard, and on a heroic run he's holding the "
                                    "treasury vault against everyone, the Ascendancy and you alike. His glaive comes "
                                    "down on whoever's in front of him, and the longer he holds the harder he fights.",
    "The Stone Hand": "Something was carved to tend the brace that was cut for giant hands, and it's still tending it. "
                      "When the braces wake, stone fists go for whoever's healing until someone pulls them off, and the "
                      "Hand closes on one of the party and holds them until it's hurt enough to let go.",
    "Grand Artificer Isembard Tolle": "Tolle is cutting the Aetherian brace, slowly and carefully, because the Hierarch "
                                      "wants the anchor whole. He works a solvent into whoever's in front of him, and "
                                      "it builds until it's cured. While his lenses are up, spells cast at him come "
                                      "straight back.",
    "Cutter-General Odalys Vantren": "Vantren runs the crews working at the anchor itself. She marks someone for the "
                                     "cutters, and the mark moves to someone new every turn until it's lifted. The "
                                     "crystal dust from the cutting settles in the lungs of whoever stands at the "
                                     "back, and it builds until it's cured.",
    "Hierarch Cassius Morvaine": "Morvaine leads the Ascendancy's last push, and he has bound himself to the anchor to "
                                 "take it. His word lays a binding on the party's healer that builds until it's "
                                 "dispelled. When he's half spent, shards of the anchor break off to defend him, and at "
                                 "the end everything he does gets worse by the moment.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    LP.build_all()
    if LP.SKIPPED:
        bad.append(f"props with no floor: {LP.SKIPPED}")
    if set(LP.BOSSES) != set(BOSSES):
        bad.append(f"bosses on the map {sorted(LP.BOSSES)} differ from the roster {sorted(BOSSES)}")
    heroic = {n for f in LP.FLOORS for (_x, _y, n) in LP.FLOOR[f]["heroic_bosses"]}
    if heroic != set(HEROIC_ONLY):
        bad.append("the map's heroic-only bosses aren't HEROIC_ONLY")
    if LP.trash_names() ^ set(TRASH):
        bad.append(f"trash on the map and the roster differ: {sorted(LP.trash_names() ^ set(TRASH))}")
    for f in LP.FLOORS:
        for p in LP.trash(f):
            if not 4 <= len(p) <= 5:
                bad.append(f"a pack of {len(p)} on {f}")
            for (_x, _y, c, lvl) in p:
                if not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                    bad.append(f"{c} placed at {lvl}, outside {ROSTER[c][1]}-{ROSTER[c][2]}")
    if LP.FLOOR[LP.HEART]["bosses"][-1][2] != FINAL:
        bad.append(f"the last boss on the last floor isn't {FINAL}")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and list(prior.get("level_range") or [])[:2] != [r[1], r[2]]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
    from entities.monster import Monster
    for name, r in ROSTER.items():
        try:
            Monster(name, r[0], r[2])
        except Exception as e:                       # noqa: BLE001
            bad.append(f"{name} doesn't spawn: {type(e).__name__}: {e}"[:200])
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    from tools.build_tempest_quests import voice_problems
    for k, t in LORE_TEXT.items():
        bad += [f"lore {k}: {p}" for p in voice_problems(t)]
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    loot, rows = build_loot(POOLS, ROSTER, 3, "srt_")
    bad = check(loot) + loot_audit(rows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ROSTER)} creatures")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        if name in HEROIC_ONLY:
            e["heroic_only"] = True                 # world/atlas.heroic_only: a normal clear doesn't count it
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    caves = enc["zones"].setdefault(PARENT, {"name": PARENT}).setdefault("caves", {})
    # each floor: its own trash at 4; the bosses and the scripts' adds that fight there at 0 (never rolled as trash)
    # in the map's order: the Atlas lists a run's bosses as the table names them, and the callboard's daily asks for
    # the last one every run has, so the final boss must come after the floor's others and before the heroic-only
    adds = {LP.VAULTS: ["Ascendancy Shock-Trooper"], LP.BRACES: ["Brace-Stone Fist", "Lens Construct"],
            LP.HEART: ["Anchor-Heart Shard"]}
    for f in LP.FLOORS:
        order = [n for (_x, _y, n) in LP.FLOOR[f]["bosses"] + LP.FLOOR[f]["heroic_bosses"]] + adds[f]
        caves[f] = {"name": f, "creatures": {**{n: 4 for n in sorted(FLOOR_TRASH[f])}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for the Spire's Root (60), Aurelion's third dungeon, all three floors and its "
                      "heroic-only boss. ONE item per kill from the boss's four; item_level 63. Hierarch Cassius "
                      "Morvaine's two epics are in tools/epic_table.py. Hand-authored in tools/build_spires_root_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
