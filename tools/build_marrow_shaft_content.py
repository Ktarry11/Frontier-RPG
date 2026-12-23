#!/usr/bin/env python3
"""The Marrow Shaft: creatures, fighting kits, encounter table, zone levels, boss loot, the final boss's epic roll and
the Atlas lore (26-30). Idempotent.

    PYTHONPATH=. python3 tools/build_marrow_shaft_content.py [--dry]

The map is tools/handbuilt_marrow_shaft.py (its docstring has the rooms). Kyle, 15 Dec 2026: "caelora will eventually be
a full 1 to 60 path so we should ensure proper Dungeons for proper loot", and the Hangfolk are losing "a long war" with
the Gnawers.

      Tunnelmaster Krrik 27        the old borer that drives the rest. Calls borers out of the walls, buries a player
                                   under a collapse, and at the end brings the whole boring down.
      The Grindstone 27            chewed rock the Gnawers turn like a millstone. Grinds one player down with a long
                                   bleed of grit, mends itself from the drifts, and spins up at the end.
      Brood Matron Ssiv 28         the warren's mother. Hatches broodlings, acid that has to be cleansed, and at the
                                   end the whole brood hatches at once.
      Warden-Captain Orrin Vale 29 the wardens' captain, taken alive in the Hollow's fall and kept. Still fights like a
                                   warden: holds the line (a stun), curses the healer's hands, calls broodbound wardens,
                                   and at the end remembers his oath, all at once.
      The Marrowmaw 30             grown fat on the island's heart. Swallows a player whole (a long stun with a hard
                                   hit), drinks the marrow to mend, sprays crystal, and at the end bites into the
                                   marrow itself and the whole room shakes.

THE NUMBERS are the start route's (tools/build_gilded_canopy_content.py): bosses at x2.5 and the Marrowmaw at x2.8.
Every boss throws something dangerous (tools/qa_dungeon_boss_turns.py). Packs of 4 and 5.

LOOT. ONE item per kill from the boss's four, item level = the boss's level + 3, every armour type and the six
templates. The Marrowmaw is a 30-39 final boss: it rolls the shared dungeon epic at 2% (data/loot/epic_drops.json).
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
from tools import handbuilt_marrow_shaft as MS  # noqa: E402

LOOT = ROOT / "data/loot/marrow_shaft_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
EPICS = ROOT / "data/loot/epic_drops.json"
LORE = ROOT / "data/atlas/lore.json"
NAME, PARENT = MS.NAME, MS.REGION
ZONE_LEVELS = {NAME: [26, 30]}

#: name -> (template, lo, hi, boss multiplier or None, meant art, stand-in, kit shape, school, [ability names])
ROSTER = {
    "Shaft Borer":             ("beast_fast", 26, 27, None, "ms_shaft_borer", "cs_gnawer_root_borer", "beast",
                                "physical", ["Bore", "Out of the Wall", "Chewed"]),
    "Shaft Drone":             ("beast_large", 26, 29, None, "ms_shaft_drone", "cs_gnawer_drone", "bruiser",
                                "physical", ["Crushing Jaws", "Swarm the Tunnel", "Mauled"]),
    "Marrow Mite":             ("beast_fast", 26, 30, None, "ms_marrow_mite", "cs_crystal_mite", "beast", "arcane",
                                ["Crystal Mandibles", "Skitter", "Grazed"]),
    "Grit Hauler":             ("beast_large", 26, 28, None, "ms_grit_hauler", "cs_gnawer_burrower", "bruiser",
                                "physical", ["Shovel-Head", "Dump the Grit", "Buried"]),
    "Marrow Spitter":          ("beast_fast", 27, 30, None, "ms_marrow_spitter", "cs_gnawer_spitter", "caster",
                                "nature", ["Acid Glob", "Spit and Scuttle", "Burning"]),
    "Chewed Shard":            ("elemental_bruiser", 27, 30, None, "ms_chewed_shard", "cs_splinter_shard", "bruiser",
                                "arcane", ["Splintered Edge", "Shed Shards", "Cut"]),
    "Brood Nurse":             ("beast_fast", 28, 29, None, "ms_brood_nurse", "cs_gnawer_scout", "caster", "nature",
                                ["Regurgitate", "Tend the Eggs", "Slimed"]),
    "Broodling":               ("beast_fast", 28, 29, None, "ms_broodling", "spider_hatchling", "beast", "physical",
                                ["Needle Teeth", "Swarm", "Nipped"]),
    "Crystal-Fed Hulk":        ("beast_large", 29, 30, None, "ms_crystal_hulk", "ps_boss_breach_gnawer", "warrior",
                                "physical", ["Crystal-Plated Bite", "Shoulder Through", "Flattened"]),
    "Broodbound Warden":       ("humanoid_warrior", 29, 29, None, "ms_broodbound_warden", "cs_warden_thrall",
                                "warrior", "physical", ["Rusted Ward-Blade", "Hold the Post", "Held"]),
    # ---- the bosses
    "Tunnelmaster Krrik":      ("beast_large", 27, 27, 2.5, "ms_boss_krrik", "cs_rare_chainsnapper", "boss",
                                "physical", ["Bore Through", "Drive the Borers", "Buried", "Bring It Down"]),
    "The Grindstone":          ("elemental_bruiser", 27, 27, 2.5, "ms_boss_grindstone", "cs_rubble_elemental", "boss",
                                "physical", ["Millstone Fist", "Grind", "Ground Down", "Spin Up"]),
    "Brood Matron Ssiv":       ("beast_large", 28, 28, 2.5, "ms_boss_ssiv", "cs_boss_brood_mother_skarn", "boss",
                                "nature", ["Matron's Bite", "Hatch", "Acid Bath", "Every Egg at Once"]),
    "Warden-Captain Orrin Vale, Broodbound": ("humanoid_warrior", 29, 29, 2.5, "ms_boss_orrin_vale",
                                              "cs_boss_anchor_warden", "boss", "physical",
                                              ["Captain's Blade", "Hold the Line", "Held", "He Remembers"]),
    "The Marrowmaw":           ("beast_large", 30, 30, 2.8, "ms_boss_marrowmaw", "seacave_gnawmaw", "boss",
                                "physical", ["Marrow-Crusted Maw", "Swallow Whole", "Swallowed", "Bite the Marrow"]),
}
BOSSES = [n for n, r in ROSTER.items() if r[3]]
FINAL = "The Marrowmaw"


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE MARROW SHAFT (generated by tools/build_marrow_shaft_content.py; do not edit by hand)\n"
RULES_END = "    # END THE MARROW SHAFT\n"


def write_sprite_rules():
    import re
    from tools import build_rootdark_content as RDC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = RDC.RULES_START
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
        "Tunnelmaster Krrik": [
            summon("Drive the Borers", "Shaft Borer", 5, 2, 4),
            stun_hit("Buried", int(b * 0.6), cooldown=7, school="physical"),
            last_turn("Bring It Down", b, 1.6, "physical")],
        "The Grindstone": [
            dot("Ground Down", int(b * 0.5), 5, 4, school="physical", dispel_type="bleed"),
            heal("Mend from the Drifts", int(b * 0.9), cooldown=7, school="arcane"),
            last_turn("Spin Up", b, 1.6, "physical")],
        "Brood Matron Ssiv": [
            summon("Hatch", "Broodling", 5, 3, 4),
            dot("Acid Bath", int(b * 0.45), 5, 4, school="nature", dispel_type="poison"),
            last_turn("Every Egg at Once", b, 1.6, "nature")],
        "Warden-Captain Orrin Vale, Broodbound": [
            stun_hit("Hold the Line", int(b * 0.6), cooldown=7, school="physical"),
            hit_with("Broodbound Curse", int(b * 0.7), {"healing_power": -12, "haste": -10}, 3, school="shadow",
                     cooldown=5),
            summon("Wardens, to Me", "Broodbound Warden", 6, 2, 3),
            last_turn("He Remembers", b, 1.7, "holy")],
        "The Marrowmaw": [
            stun_hit("Swallow Whole", int(b * 0.9), cooldown=7, school="physical"),
            heal("Drink the Marrow", int(b * 1.0), cooldown=7, school="arcane"),
            dmg("Crystal Spray", int(b * 1.1), cooldown=5, school="arcane", is_aoe=True),
            last_turn("Bite the Marrow", b, 1.8, "arcane")],
    }[name]
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Tunnelmaster Krrik": [
        ("Tunnelmaster's Auger", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Borer's Chitin Vest", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Bore-Lamp Circlet", "head", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Krrik's Grinding Band", "ring", "of the Wolf", None, "agi_int_hybrid")],
    "The Grindstone": [
        ("Millstone Buckler", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Grit-Packed Gloves", "hands", "of the Invoker", ("a", "mail"), "int_caster"),
        ("Grindstone Hauberk", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Crystal-Dust Cloak", "back", "of the Hunt", None, "agi_physical")],
    "Brood Matron Ssiv": [
        ("Matron's Egg-Tooth", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Brood-Warm Robes", "chest", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Acid-Etched Greaves", "legs", "of the Gorilla", ("a", "plate"), "str_physical"),
        ("Ssiv's Hatching Grips", "hands", "of the Owl", ("a", "leather"), "agi_int_hybrid")],
    "Warden-Captain Orrin Vale, Broodbound": [
        ("Orrin Vale's Ward-Blade", "main_hand", "of the Champion", ("w", "sword_1h"), "str_physical"),
        ("Captain's Oath-Signet", "ring", "of the Physician", None, "spi_healer"),
        ("Broodbound Pauldrons", "shoulder", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Last Warden's Lantern", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster")],
    "The Marrowmaw": [
        ("Marrowmaw's Jawbone", "two_hand", "of the Tiger", ("w", "mace_2h"), "agi_physical"),
        ("Heart-Crystal Staff", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Marrow-Plated Breastplate", "chest", "of the Defender", ("a", "plate"), "str_physical"),
        ("Island's Heart Pendant", "neck", "of the Restorer", None, "spi_healer")],
}

LORE_TEXT = {
    NAME: "The Hangfolk have always known the Gnawers were digging, and for most of their history the Gnawers dug down "
          "and out, after rock and root. A generation ago the borings started climbing. The Marrow Shaft is where they "
          "go: a bore chewed straight up from the Crystal Heart through the island's insides toward its marrow, the "
          "great crystal at the core that keeps the island in the sky. Along the way the Gnawers have set up a whole "
          "country. There are borings where new tunnels start, a mill where they grind the crystal they've chewed, "
          "and halls where they breed. They also swallowed the last ward-post the Hangfolk ever built down here, with "
          "its captain inside. Lanternhang sends nobody up the Shaft any more. Whatever is at the top has been eating "
          "the island they hang from.",
    "Tunnelmaster Krrik": "Krrik is old for a Gnawer, worn smooth at the jaw from a lifetime of boring, and every new "
                          "tunnel in the Shaft starts with it. It drives the younger borers out of the walls ahead of "
                          "it and buries anyone it can't chew under a fall of rock. When it's losing it brings the "
                          "whole boring down.",
    "The Grindstone": "The Gnawers can't eat crystal whole, so they grind it. The Grindstone was a lump of chewed rock "
                      "they rolled round the mill for generations until it started rolling on its own. It grinds what "
                      "it catches into grit, packs itself back together from the drifts, and at the end it spins.",
    "Brood Matron Ssiv": "Every Gnawer in the Shaft came out of Ssiv's halls, and the eggs are warm because the "
                         "crystal is. She hatches her brood onto anyone who reaches her, bathes them in acid that has "
                         "to be washed off before it eats through, and when she's dying every egg in the hall hatches "
                         "at once.",
    "Warden-Captain Orrin Vale, Broodbound": "Orrin Vale led the Hangfolk's wardens when the Hollow fell, and nobody in "
                                             "Lanternhang knows he lived. The Gnawers took him alive and kept him in "
                                             "the ward-post they swallowed, and whatever they did to him, he fights "
                                             "for them now. He still fights like a warden. He holds the line, calls "
                                             "his broodbound wardens and curses the hands of whoever's keeping the "
                                             "party alive. At the very end he remembers his oath, and he swings at "
                                             "everything near him at once.",
    "The Marrowmaw": "The Marrowmaw is what all the climbing was for. It's grown huge on the island's marrow, crystal "
                     "crusted into its jaws, and it's the reason the Hangfolk's islands have been settling for a "
                     "generation. It swallows whoever's in front of it, drinks from the marrow to close its wounds and "
                     "sprays crystal across the room. When it knows it's beaten, it bites into the marrow itself, and "
                     "the whole island shakes.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    MS.build()
    if set(MS.BOSSES) - {n for (_x, _y, n) in MS.SPEC["heroic_bosses"]} != set(BOSSES):     # heroic only: build_route_heroic_bosses
        bad.append(f"bosses on the map {sorted(MS.BOSSES)} differ from the roster {sorted(BOSSES)}")
    on_map = MS.trash_names()
    theirs = {n for n, r in ROSTER.items() if not r[3]}
    if on_map ^ theirs:
        bad.append(f"trash on the map and the roster differ: {sorted(on_map ^ theirs)}")
    for p in MS.trash():
        if not 4 <= len(p) <= 5:
            bad.append(f"a pack of {len(p)}")
        for (_x, _y, m, lvl) in p:
            if not ROSTER[m][1] <= lvl <= ROSTER[m][2]:
                bad.append(f"{m} placed at {lvl}, outside {ROSTER[m][1]}-{ROSTER[m][2]}")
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "msi_")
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
    caves[NAME] = {"name": NAME, "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items()}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    GCC._write(LEVELS, lv, raw)
    raw = EPICS.read_text(encoding="utf-8")
    ep = json.loads(raw)
    ep["final_bosses"][FINAL] = {"dungeon": NAME, "chance": 0.02}
    GCC._write(EPICS, ep, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for the Marrow Shaft (26-30), the Rootdark's dungeon. ONE item per kill from the "
                      "boss's four; item_level = boss level + 3. Hand-authored in tools/build_marrow_shaft_content.py.")}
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
