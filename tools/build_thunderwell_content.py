#!/usr/bin/env python3
"""The Thunderwell: creatures, fighting kits, encounter table, boss loot, the final boss's epic roll and the Atlas lore
(30-34). Idempotent.

    PYTHONPATH=. python3 tools/build_thunderwell_content.py [--dry]

The map is tools/handbuilt_thunderwell.py (its docstring has the rooms). Kyle, 15 Dec 2026: the Stormbelt is an
"Endless thunderstorm" with crystal mines run by Ascendancy press-gangs. The Thunderwell is the reason: the Kharad's
old storm-engine, restarted and turned round by the Ascendancy to pull the storm down and charge crystal for the
Admiralty's warships.

      Press-Captain Orrel Dask 31    the press-gangs' captain. Shackles a player, calls his gang off the press floor,
                                     drives the line forward, and at the end puts every hand on the floor at once.
      The Bottled Tempest 32         a storm they caught and stoppered in crystal, loose now in the capacitor banks.
                                     Chains lightning through the party, leaves static that has to be cleansed, hides
                                     in a crystal shell to mend, and at the end it uncorks.
      Chief Artificer Maren Coyle 33 who rebuilt the engine and turned it round. Overloads a player's gear, sends her
                                     constructs in, welds an arc to one player, and at the end shorts the gallery.
      Stormwright Ilsabeth Quist 33  the storm-caller who keeps the engine pulling. Calls a bolt down on one player,
                                     draws the storm through the relay, feeds on the charge, and at the end the storm
                                     answers her.
      The Thunderwell's Heart 34     the storm the engine has pulled down, caught at the bottom of the well. Strikes a
                                     player senseless, rolls thunder through the room, throws off loose sparks, pulls
                                     down another bolt to mend, and at the end every bolt in the well lands at once.

THE NUMBERS are the route's: bosses at x2.5, the Heart x2.8. Every boss throws something dangerous
(tools/qa_dungeon_boss_turns.py). Packs of 4 and 5.

LOOT. ONE item per kill from the boss's four, item level = the boss's level + 3, every armour type and the six
templates. The Heart is a 30-39 final boss: it rolls the shared dungeon epic at 2% (data/loot/epic_drops.json).
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg, dot)
from tools.build_plaguelands_dungeons_content import stun_hit, heal, hit_with  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402
from tools import handbuilt_thunderwell as TW  # noqa: E402

LEVELS = ROOT / "data/zones/zone_levels.json"
EPICS = ROOT / "data/loot/epic_drops.json"
LORE = ROOT / "data/atlas/lore.json"
LOOT = ROOT / "data/loot/thunderwell_boss_loot.json"
PARENT = TW.REGION
FINAL = "The Thunderwell's Heart"

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
ROSTER = {
    "Press-Ganger":            ("humanoid_warrior", 30, 33, None, "tw_press_ganger", "ae_legionary", "warrior",
                                "physical", ["Weighted Net", "Drag Them Under", "Dazed"]),
    "Ascendancy Artificer":    ("humanoid_caster", 30, 34, None, "tw_artificer", "ae_engineer", "caster",
                                "nature", ["Arc Torch", "Patch the Construct", "Static Shock"]),
    "Storm Construct":         ("elemental_bruiser", 31, 34, None, "tw_storm_construct", "ae_storm_construct",
                                "bruiser", "nature", ["Coil Fist", "Discharge Plate", "Jolted"]),
    "Loose Spark":             ("elemental_caster", 30, 34, None, "tw_loose_spark", "cs_storm_imp", "caster",
                                "nature", ["Spark Toss", "Jump the Trace", "Static Shock"]),
    "Charged Elemental":       ("elemental_bruiser", 32, 34, None, "tw_charged_elemental", "sk_lightning_elemental",
                                "bruiser", "nature", ["Grounding Fist", "Overflow", "Jolted"]),
    "Press-Captain Orrel Dask": ("humanoid_warrior", 31, 31, 2.5, "tw_boss_dask", "ae_warden", "boss", "physical",
                                 ["Hooked Cudgel", "Shackled", "Drive the Line", "Every Hand to the Floor"]),
    "The Bottled Tempest":     ("elemental_caster", 32, 32, 2.5, "tw_boss_bottled_tempest", "sk_hollow_storm", "boss",
                                "nature", ["Chain Lightning", "Static Cling", "Crystal Shell", "Uncorked"]),
    "Chief Artificer Maren Coyle": ("humanoid_caster", 33, 33, 2.5, "tw_boss_coyle", "ab_gravity_wright", "boss",
                                    "nature", ["Arc Welder", "Overload", "Constructs, Forward",
                                               "Short the Gallery"]),
    "Stormwright Ilsabeth Quist": ("humanoid_caster", 33, 33, 2.5, "tw_boss_quist", "ab_storm_choir", "boss",
                                   "nature", ["Called Bolt", "Draw the Storm", "Feed on the Charge",
                                              "The Storm Answers"]),
    "The Thunderwell's Heart": ("elemental_bruiser", 34, 34, 2.8, "tw_boss_heart", "sk_storm_elemental", "boss",
                                "nature", ["Thunderhead", "Struck Senseless", "Another Bolt",
                                           "Every Bolt at Once"]),
}
BOSSES = [n for n, r in ROSTER.items() if r[3]]


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE THUNDERWELL (generated by tools/build_thunderwell_content.py; do not edit by hand)\n"
RULES_END = "    # END THE THUNDERWELL\n"


def write_sprite_rules():
    import re
    from tools import build_stormbelt_content as SBC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = SBC.RULES_START
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


def summon(name, creature, cooldown, max_alive, max_casts):
    return dict(name=name, kind="summon", amount=0, cooldown=cooldown, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature),
                        "count": 1, "level_offset": -1, "max_alive": max_alive, "max_casts": max_casts})


def last_turn(name, b, mult, school):
    return dict(dmg(name, int(b * mult), cooldown=99, school=school, is_aoe=True), hp_below=0.25)


def kit(name):
    saved = GCC.ALL
    GCC.ALL = {n: r[:9] for n, r in ROSTER.items()}
    try:
        k = GCC.kit(name)
    finally:
        GCC.ALL = saved
    if not ROSTER[name][3]:
        return k
    b = GCC.B(ROSTER[name][2])
    extra = {
        "Press-Captain Orrel Dask": [
            stun_hit("Shackled", int(b * 0.6), cooldown=7, school="physical"),
            summon("Gang, to Me", "Press-Ganger", 6, 2, 3),
            dmg("Drive the Line", int(b * 1.0), cooldown=5, school="physical", is_aoe=True),
            last_turn("Every Hand to the Floor", b, 1.6, "physical")],
        "The Bottled Tempest": [
            dmg("Chain Lightning", int(b * 1.1), cooldown=5, school="nature", is_aoe=True),
            dot("Static Cling", int(b * 0.4), 5, 4, school="nature", dispel_type="magic"),
            heal("Crystal Shell", int(b * 0.9), cooldown=8, school="nature"),
            last_turn("Uncorked", b, 1.7, "nature")],
        "Chief Artificer Maren Coyle": [
            hit_with("Overload", int(b * 0.7), {"haste": -12, "armor": -60}, 3, school="nature", cooldown=5),
            summon("Constructs, Forward", "Storm Construct", 6, 2, 3),
            dot("Arc Welder", int(b * 0.5), 5, 4, school="fire", dispel_type="magic"),
            last_turn("Short the Gallery", b, 1.7, "nature")],
        "Stormwright Ilsabeth Quist": [
            stun_hit("Called Bolt", int(b * 0.7), cooldown=7, school="nature"),
            dmg("Draw the Storm", int(b * 1.1), cooldown=5, school="nature", is_aoe=True),
            heal("Feed on the Charge", int(b * 1.0), cooldown=8, school="nature"),
            last_turn("The Storm Answers", b, 1.8, "nature")],
        "The Thunderwell's Heart": [
            stun_hit("Struck Senseless", int(b * 0.8), cooldown=7, school="nature"),
            dmg("Thunderhead", int(b * 1.2), cooldown=5, school="nature", is_aoe=True),
            heal("Another Bolt", int(b * 1.0), cooldown=8, school="nature"),
            summon("Throw Off Sparks", "Loose Spark", 6, 2, 3),
            last_turn("Every Bolt at Once", b, 1.9, "nature")],
    }[name]
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Press-Captain Orrel Dask": [
        ("Dask's Hooked Cudgel", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Muster-Floor Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Captain's Ledger Satchel", "waist", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Press-Gang Net Gauntlets", "hands", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "The Bottled Tempest": [
        ("Tempest Stopper Pendant", "neck", "of the Sorcerer", None, "int_caster"),
        ("Bottled-Storm Breastplate", "chest", "of the Defender", ("a", "plate"), "str_physical"),
        ("Capacitor-Coil Bow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical"),
        ("Rainglass Mantle", "shoulder", "of the Prophet", ("a", "cloth"), "spi_healer")],
    "Chief Artificer Maren Coyle": [
        ("Coyle's Arc Welder", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("Artificer's Rivet Hammer", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Insulated Work Leggings", "legs", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Schematic-Stitched Bracers", "wrist", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "Stormwright Ilsabeth Quist": [
        ("Stormwright's Calling Staff", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Relay-Tender Coif", "head", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Quist's Charged Signet", "ring", "of the Eagle", None, "str_int_hybrid"),
        ("Rodweave Cloak", "back", "of the Restorer", None, "spi_healer")],
    "The Thunderwell's Heart": [
        ("Heart of the Thunderwell", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Thunderhead Greathelm", "head", "of the Champion", ("a", "plate"), "str_physical"),
        ("Bolt-Fused Longblade", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Stormcore Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster")],
}

LORE_TEXT = {
    TW.NAME: "The Kharad built the Thunderwell under the Eye a very long time ago. It was a storm-engine: it drew the "
             "lightning down into a well of crystal, so the storms broke over the well and not over their islands. "
             "The Ascendancy found it, restarted it and turned it round. Now it pulls the storm down on purpose, every "
             "bolt charging crystal for the Admiralty's warships, and it never stops pulling, which is why the storm "
             "over the Stormbelt never stops either. The press-gangs bring the miners in through the intake, the "
             "artificers keep the coils whole, and at the bottom of the well the storm the engine's caught is "
             "throwing itself against the walls.",
    "Press-Captain Orrel Dask": "Dask runs the press-gangs, and every miner in the Stormbelt who didn't choose to be "
                                "there went past him on the press floor. He shackles whoever reaches him, calls his "
                                "gang off the floor, drives the line forward with his cudgel, and when he's losing he "
                                "puts every hand in the room on the floor at once.",
    "The Bottled Tempest": "The artificers caught a storm elemental out over the Eyewall and stoppered it in a column "
                           "of crystal to hold the charge. It didn't stay stoppered. It chains its lightning through "
                           "everyone in the capacitor banks, leaves a static on the skin that has to be cleansed, hides "
                           "in a shell of crystal to mend itself, and at the end it uncorks the whole room.",
    "Chief Artificer Maren Coyle": "Coyle is the one who worked out what the Kharad engine was for, and the one who "
                                   "worked out how to turn it round. She overloads whatever her target's wearing, "
                                   "sends her constructs out of the gallery, welds an arc to one player that burns "
                                   "until it's cleansed, and when she's losing she shorts every coil in the gallery "
                                   "at once.",
    "Stormwright Ilsabeth Quist": "Quist is the Ascendancy's storm-caller, and the engine only keeps pulling because "
                                  "she keeps calling. She brings a bolt down on whoever she's watching, draws the "
                                  "storm through the relay into everyone, feeds on the charge to mend, and at the end "
                                  "the storm answers her all at once.",
    "The Thunderwell's Heart": "At the bottom of the well is the storm the engine's pulled down for years, caught "
                               "between the crystal walls and furious about it. It strikes whoever's nearest "
                               "senseless, rolls thunder through the well, throws off loose sparks that have to be "
                               "dealt with, and pulls down another bolt to mend itself. When it knows it's losing, "
                               "every bolt in the well lands at once.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    TW.build()
    if set(TW.BOSSES) - {n for (_x, _y, n) in TW.SPEC["heroic_bosses"]} != set(BOSSES):     # heroic only: build_route_heroic_bosses
        bad.append(f"bosses on the map {sorted(TW.BOSSES)} differ from the roster {sorted(BOSSES)}")
    theirs = {n for n, r in ROSTER.items() if not r[3]}
    if TW.trash_names() ^ theirs:
        bad.append(f"trash on the map and the roster differ: {sorted(TW.trash_names() ^ theirs)}")
    for p in TW.trash():
        if not 4 <= len(p) <= 5:
            bad.append(f"a pack of {len(p)}")
        for (_x, _y, c, lvl) in p:
            if not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                bad.append(f"{c} placed at {lvl}, outside {ROSTER[c][1]}-{ROSTER[c][2]}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and list(prior.get("level_range") or [])[:2] != [r[1], r[2]]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "thw_")
    bad = check(loot) + loot_audit(rows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ROSTER)} creatures")
        return 1 if bad else 0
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
    caves = enc["zones"].setdefault(PARENT, {"name": PARENT}).setdefault("caves", {})
    caves[TW.NAME] = {"name": TW.NAME, "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items()}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = EPICS.read_text(encoding="utf-8")
    ep = json.loads(raw)
    ep["final_bosses"][FINAL] = {"dungeon": TW.NAME, "chance": 0.02}
    GCC._write(EPICS, ep, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for the Thunderwell (30-34), the Stormbelt's dungeon. ONE item per kill from the "
                      "boss's four; item_level = boss level + 3. Hand-authored in tools/build_thunderwell_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    # the bosses keep lean kits (Kyle, 17 Dec 2026, on one-note dungeons): tools/lean_boss_kits.py
    subprocess.run([sys.executable, str(ROOT / "tools/lean_boss_kits.py")], check=True, stdout=subprocess.DEVNULL)
    # and the route's heroic-only bosses go back into the encounter rows this builder just rewrote
    subprocess.run([sys.executable, str(ROOT / "tools/build_route_heroic_bosses.py")], check=True,
                   stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
