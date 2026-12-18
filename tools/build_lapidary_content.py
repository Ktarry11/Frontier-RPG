#!/usr/bin/env python3
"""The Lapidary (13-16): creatures, fighting kits, the encounter table, boss loot and the Atlas lore. Idempotent.

    PYTHONPATH=. python3 tools/build_lapidary_content.py [--dry]

The map is tools/handbuilt_lapidary.py and the fights are combat/encounters/lapidary.py (their docstrings have the
rooms and the mechanics). Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks", and
"heroics continue mechanisms of regular dungeon but an extra boss or two in Dungeons and old bosses have stronger + new
mechanics". Each boss's kit here is its own small rotation and one dangerous thing; the mechanic that makes the fight
is the script's, and no two bosses share a school of trouble.

  Shotfirer Ness Callow 13      the crews' blaster
  The Old Faceter 14            a cutting engine nine hundred years old
  The Slurry 15                 grit and cutting-water that got up and walked
  Glass-Singer Ilsa Moor 15     the crews' finder, who hears the seam
  Crew-Boss Maud Varrow 16      runs the Splitstone crews ("Crowbar" Dunn answers to her)
  heroic only: The Lens-Warden 16, Tunnel-Mother Krick 16

THE NUMBERS: bosses at x2.5, Maud x2.8. Packs of 4 and 5. Adds the scripts summon are in the roster too (ADDS).
LOOT: ONE item per kill from the boss's four, item level = the boss's level + 3, every armour type and the six
templates. Under 40, so no epics (Kyle: dungeons at 40+ give the final boss epics).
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
from tools.build_tempest_openworld import enrage  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402
from tools import handbuilt_lapidary as LP  # noqa: E402

LORE = ROOT / "data/atlas/lore.json"
LOOT = ROOT / "data/loot/lapidary_boss_loot.json"
PARENT = LP.REGION
FINAL = "Crew-Boss Maud Varrow"
HEROIC_ONLY = ("The Lens-Warden", "Tunnel-Mother Krick")

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
TRASH = {
    "Splitstone Breacher":   ("humanoid_warrior", 13, 16, None, "sc_splitstone_wrecker", "sc_splitstone_wrecker",
                              "warrior", "physical", ["Breaching Bar", "Shoulder Through", "Bruised"]),
    "Splitstone Blaster":    ("humanoid_ranged", 13, 16, None, "sc_splitstone_tunneler", "sc_splitstone_tunneler",
                              "caster", "fire", ["Thrown Charge", "Short Fuse", "Singed"]),
    "Splitstone Watchman":   ("humanoid_rogue", 13, 16, None, "sc_splitstone_sentry", "sc_splitstone_sentry",
                              "warrior", "physical", ["Lantern Hook", "Sound the Alarm", "Dazzled"]),
    "Facet Sentinel":        ("elemental_bruiser", 14, 16, None, "sc_geode_guardian", "sc_geode_guardian",
                              "bruiser", "arcane", ["Faceted Fist", "Hold the Hall", "Cut"]),
    "Polishing Drone":       ("elemental_caster", 14, 16, None, "cs_crystal_drone", "cs_crystal_drone",
                              "caster", "arcane", ["Polishing Beam", "Buff the Facet", "Glare"]),
    "Lapidary Shardling":    ("elemental_caster", 14, 16, None, "sc_loose_shardling", "sc_loose_shardling",
                              "caster", "arcane", ["Shard Flick", "Splinter", "Splintered"]),
    "Silt Crawler":          ("elemental_bruiser", 15, 15, None, "sc_spoil_elemental", "sc_spoil_elemental",
                              "bruiser", "nature", ["Silt Slap", "Muddy the Water", "Silted"]),
}
ADDS = {
    "Splitstone Powder Monkey": ("humanoid_ranged", 13, 13, None, "wt_powder_monkey", "wt_powder_monkey", "caster",
                                 "fire", ["Lit Charge", "Scamper", "Singed"]),
    "Settling Silt":            ("elemental_bruiser", 15, 15, None, "sc_flooded_shardling", "sc_flooded_shardling",
                                 "bruiser", "nature", ["Silt Slap", "Crawl Back", "Silted"]),
    "Echo of Ilsa Moor":        ("elemental_caster", 15, 15, None, "cs_arcane_echo", "cs_arcane_echo", "caster",
                                 "arcane", ["Thin Note", "Answer Her", "Ringing"]),
}
BOSSES_ROSTER = {
    "Shotfirer Ness Callow":  ("humanoid_ranged", 13, 13, 2.5, "st_venture_demolitionist", "st_venture_demolitionist",
                               "boss", "fire", ["Shotfirer's Pick", "Concussion Charge"]),
    "The Old Faceter":        ("elemental_bruiser", 14, 14, 2.5, "cs_sawblade_construct", "cs_sawblade_construct",
                               "boss", "physical", ["Grinding Arm", "Spray of Grit"]),
    "The Slurry":             ("elemental_bruiser", 15, 15, 2.5, "dw_mud_horror", "dw_mud_horror", "boss", "nature",
                               ["Silt Slam", "Undertow"]),
    "Glass-Singer Ilsa Moor": ("humanoid_caster", 15, 15, 2.5, "ae_crystal_weaver", "ae_crystal_weaver", "boss",
                               "arcane", ["Cutting Note", "Shrill"]),
    "Crew-Boss Maud Varrow":  ("humanoid_warrior", 16, 16, 2.8, "sc_splitstone_fence", "sc_splitstone_fence", "boss",
                               "physical", ["Crew-Boss's Hook", "Shove"]),
    "The Lens-Warden":        ("elemental_bruiser", 16, 16, 2.5, "uf_seal_warden", "uf_seal_warden", "boss",
                               "arcane", ["Warden's Lens-Staff", "Refraction"]),
    "Tunnel-Mother Krick":    ("beast_large", 16, 16, 2.5, "sc_brightvein_burrower", "sc_brightvein_burrower", "boss",
                               "physical", ["Burrowing Claws", "Chew Through"]),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE LAPIDARY (generated by tools/build_lapidary_content.py; do not edit by hand)\n"
RULES_END = "    # END THE LAPIDARY\n"


def write_sprite_rules():
    import re
    from tools import build_admiralty_yards_content as AY
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = AY.RULES_START
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


#: each boss's heavier hit, named for it (its basic attack is the first name in the roster)
HEAVY = {"Shotfirer Ness Callow": "Pick to the Ribs", "The Old Faceter": "Bench Clamp", "The Slurry": "Mudslide",
         "Glass-Singer Ilsa Moor": "High Note", "Crew-Boss Maud Varrow": "Hook and Pull",
         "The Lens-Warden": "Seal-Staff Blow", "Tunnel-Mother Krick": "Gnaw"}


def kit(name):
    """Trash: the shared kit shapes. Bosses: their own full kit (Kyle, 17 Dec 2026, on the audit: "dont make bosses
    boring. Each dungeon should be memorable!"): a basic attack, a heavier hit, the signature danger, a move that's
    theirs, and a desperation move late in the fight. Built lean first; no two bosses share a move."""
    if not ROSTER[name][3]:
        saved = GCC.ALL
        GCC.ALL = {n: r[:9] for n, r in ROSTER.items()}
        try:
            return GCC.kit(name)
        finally:
            GCC.ALL = saved
    b = GCC.B(ROSTER[name][2])
    s = ROSTER[name][7]
    # the two hits carry the weight the generic kit spreads over five (measured: tools/sim_lapidary.py)
    k = [dmg(ROSTER[name][8][0], int(b * 1.25), school=s), dmg(HEAVY[name], int(b * 1.6), cooldown=3, school=s)]
    # one dangerous thing each, and no two the same kind (the script carries the fight's mechanic)
    extra = {
        "Shotfirer Ness Callow": [stun_hit("Concussion Charge", int(b * 0.6), cooldown=7, school="fire"),
                                  dot("Burning Fuse", int(b * 0.25), 5, 3, school="fire", dispel_type="magic"),
                                  enrage("One Last Charge", int(b * 0.2), "fire")],
        "The Old Faceter": [dmg("Spray of Grit", int(b * 0.9), cooldown=5, school="physical", is_aoe=True),
                            hit_with("Grit in the Eyes", int(b * 0.6), {"hit_chance": -15}, 2, school="physical",
                                     cooldown=6),
                            enrage("Overdriven", int(b * 0.2))],
        "The Slurry": [hit_with("Undertow", int(b * 0.7), {"haste": -12}, 3, school="nature", cooldown=5),
                       dot("Clinging Silt", int(b * 0.25), 5, 3, school="nature", dispel_type="disease"),
                       enrage("Swollen with Silt", int(b * 0.2), "nature")],
        "Glass-Singer Ilsa Moor": [hit_with("Shrill", int(b * 0.6), {"hit_chance_spell": -20}, 2, school="arcane",
                                            cooldown=6),
                                   dmg("Shattering Chorus", int(b * 0.7), cooldown=6, school="arcane", is_aoe=True),
                                   dot("Lingering Note", int(b * 0.25), 5, 3, school="arcane", dispel_type="magic")],
        "Crew-Boss Maud Varrow": [stun_hit("Shove", int(b * 0.7), cooldown=7, school="physical"),
                                  heal("Crew-Boss's Grit", int(b * 0.8), cooldown=9, school="physical"),
                                  dmg("Crew Swing", int(b * 0.7), cooldown=5, school="physical", is_aoe=True),
                                  enrage("Varrow's Temper", int(b * 0.2))],
        "The Lens-Warden": [dmg("Refraction", int(b * 1.0), cooldown=5, school="arcane", is_aoe=True),
                            stun_hit("Blinding Flare", int(b * 0.6), cooldown=7, school="arcane"),
                            enrage("Nine Hundred Years", int(b * 0.2), "arcane")],
        "Tunnel-Mother Krick": [dot("Chew Through", int(b * 0.5), 5, 4, school="physical", dispel_type="bleed"),
                                dmg("Thrash", int(b * 0.7), cooldown=5, school="physical", is_aoe=True),
                                enrage("Brood Fury", int(b * 0.2))],
    }[name]
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Shotfirer Ness Callow": [
        ("Shotfirer's Fuse-Pick", "main_hand", "of the Monkey", ("w", "dagger"), "agi_physical"),
        ("Blast-Scorched Gloves", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Powder-Stained Robe", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Charge-Crimper's Belt", "waist", "of the Owl", ("a", "leather"), "agi_int_hybrid")],
    "The Old Faceter": [
        ("Faceting Arm", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Clutch-Wire Bracers", "wrist", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Polished Plate Sabatons", "feet", "of the Defender", ("a", "plate"), "str_physical"),
        ("Wheel-Housing Coif", "head", "of the Hunt", ("a", "mail"), "agi_physical")],
    "The Slurry": [
        ("Silt-Caked Cudgel", "main_hand", "of the Physician", ("w", "mace_1h"), "spi_healer"),
        ("Wash Pit Waders", "legs", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Settled Grit Pendant", "neck", "of the Invoker", None, "int_caster"),
        ("Runoff Leathers", "chest", "of the Tiger", ("a", "leather"), "agi_physical")],
    "Glass-Singer Ilsa Moor": [
        ("The Glass-Singer's Wand", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("Tuning-Fork Mantle", "shoulder", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Resonant Chain Leggings", "legs", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Gallery Echo Ring", "ring", "of the Owl", None, "agi_int_hybrid")],
    "Crew-Boss Maud Varrow": [
        ("Maud's Cutting Hook", "main_hand", "of the Champion", ("w", "axe_1h"), "str_physical"),
        ("Crew-Boss's Ledger", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Anchor-Stone Harness", "chest", "of the Defender", ("a", "plate"), "str_physical"),
        ("Splitstone Boss's Boots", "feet", "of the Tiger", ("a", "leather"), "agi_physical")],
    "The Lens-Warden": [
        ("Lens-Warden's Staff", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Sealed Hall Pauldrons", "shoulder", "of the Defender", ("a", "plate"), "str_physical"),
        ("Mirror-Facet Shield", "off_hand", "of the Restorer", ("w", "shield"), "spi_healer"),
        ("Refracting Wraps", "wrist", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Tunnel-Mother Krick": [
        ("Krick's Chewed Spur", "main_hand", "of the Assassin", ("w", "sword_1h"), "agi_physical"),
        ("Tunnel-Mother's Hide", "back", "of the Owl", None, "agi_int_hybrid"),
        ("Burrow-Dust Gloves", "hands", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Cave-In Girdle", "waist", "of the Champion", ("a", "plate"), "str_physical")],
}

LORE_TEXT = {
    LP.NAME: "Nine hundred years ago the Aetherians faceted the great anchor-stones here, in cutting halls under the "
             "gorge, and when the seam moved on they sealed the halls behind them. The Splitstone crews blasted their "
             "way back in from the South Shardcut's north wall to strip the old cut stone and sell it. The blasting "
             "woke the works. The saws turn again, the wash pits have filled, and the cut crystal rings whenever "
             "anything in the halls dies.",
    "Shotfirer Ness Callow": "Ness blasted the crews' way into the Lapidary, and she hasn't put the fuses down since. "
                             "She jams a charge into the rock beside whichever row of the party is fuller and lights "
                             "it, and the party has two breaths to get its guard up. She'll knock whoever reaches her "
                             "flat with a concussion charge for good measure.",
    "The Old Faceter": "The Old Faceter cut the anchor-stones nine hundred years ago, and nobody ever told it to "
                       "stop. Its polishing wheel spins up a little more every moment it's left alone, and every turn "
                       "of spin makes it hit harder, until somebody jams the clutch with a stun or a kick. It sprays "
                       "grit across the whole party while it works.",
    "The Slurry": "The cutting water and the grit it carried off ran down into the wash pits for nine hundred years, "
                  "and now it's got up and walked. It keeps shedding heaps of silt, and the silt crawls straight back "
                  "into it to mend it unless the party breaks it first. Its undertow drags at whoever it catches.",
    "Glass-Singer Ilsa Moor": "Ilsa finds the crews their seams by ear, and lately the seam has started answering. "
                              "She sings a note into one of the party that builds and builds until they shatter like "
                              "glass and the shards cut everyone beside them. A dispel clears the note before it "
                              "peaks, and she'll go looking for someone else to sing at.",
    "Crew-Boss Maud Varrow": "Maud runs the Splitstone crews, and \"Crowbar\" Dunn answered to her. She "
                             "came down for the last uncut anchor-stone under the great lens, and she means to carry "
                             "it out. She grabs whoever's keeping the party alive and holds them in front of her with "
                             "a knife at their throat, so every blow that lands on her lands on them too, until a "
                             "taunt or a stun makes her let go. When she's losing she lights the last fuses and "
                             "brings the seam down.",
    "The Lens-Warden": "The Lens-Warden kept the Lapidary sealed for nine hundred years, and on a heroic run it "
                       "stands in the passage to the great lens and won't let anyone by. Its mirror facets send "
                       "every spell straight back at its caster for a while, and when they open again it's bare. It "
                       "brings its staff down hard on whoever's holding it.",
    "Tunnel-Mother Krick": "Krick is a Gnawer who has chewed up into the wash pits from below, and on a heroic run "
                           "she's waiting there. She brings the roof down on the whole party, and the more of the "
                           "party is ready for it the less it hurts each of them. Her bite festers in whoever's "
                           "holding her until it's cured.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    LP.build()
    if LP.SKIPPED:
        bad.append(f"props with no floor: {LP.SKIPPED}")
    if set(LP.BOSSES) != set(BOSSES):
        bad.append(f"bosses on the map {sorted(LP.BOSSES)} differ from the roster {sorted(BOSSES)}")
    if {n for (_x, _y, n) in LP.SPEC["heroic_bosses"]} != set(HEROIC_ONLY):
        bad.append("the map's heroic-only bosses aren't HEROIC_ONLY")
    if LP.trash_names() ^ set(TRASH):
        bad.append(f"trash on the map and the roster differ: {sorted(LP.trash_names() ^ set(TRASH))}")
    for p in LP.trash():
        if not 4 <= len(p) <= 5:
            bad.append(f"a pack of {len(p)}")
        for (_x, _y, c, lvl) in p:
            if not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                bad.append(f"{c} placed at {lvl}, outside {ROSTER[c][1]}-{ROSTER[c][2]}")
    if LP.SPEC["final"] != FINAL:
        bad.append(f"final boss {LP.SPEC['final']} isn't {FINAL}")
    from combat.encounters import _load, BOSSES as SCRIPTED, RULES
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
    if LP.NAME not in RULES:
        bad.append("the Lapidary has no rule")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and list(prior.get("level_range") or [])[:2] != [r[1], r[2]]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
    # every creature has to SPAWN: a template that doesn't exist only shows up when a fight starts (Tunnel-Mother Krick
    # was "beast", which crashed her heroic spawn; the sim caught it, 17 Dec 2026)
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "lpd_")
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
    # bosses and the scripts' adds at weight 0 (never rolled as trash), the map's trash at 4
    caves[LP.NAME] = {"name": LP.NAME, "creatures": {n: (4 if n in TRASH else 0) for n in ROSTER}}
    GCC._write(ENCOUNTERS, enc, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for the Lapidary (13-16), the South Shardcut's dungeon, including its two heroic-only "
                      "bosses. ONE item per kill from the boss's four; item_level = boss level + 3. Hand-authored in "
                      "tools/build_lapidary_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
