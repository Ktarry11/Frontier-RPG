#!/usr/bin/env python3
"""The Admiralty Yards, both wings: creatures, fighting kits, encounter tables, boss loot and the Atlas lore (43-47).
Idempotent. The two final bosses' own epics live in tools/epic_table.py (built by tools/build_epic_drops.py).

    PYTHONPATH=. python3 tools/build_admiralty_yards_content.py [--dry]

The maps are tools/handbuilt_admiralty_slipways.py and tools/handbuilt_admiralty_flagship.py (their docstrings have the
rooms). Kyle, 15 Dec 2026: the Admiralty Yards in "Two wings": the yards (slipways, the foundry) and the flagship
itself, half built in its cradle.

  THE SLIPWAYS (43-45)
      Yard Bosun Harrow Quaile 43       drives the press-gangs. Cracks his whip on a player, calls a gang off the slip,
                                        lashes the line, and at the end sends every gang in the hall at once.
      The Riveting Engine 44            the Admiralty's construct riveter. Drives rivets into whoever's nearest, hammers
                                        a player down, braces itself to mend, and at the end runs a full shift at once.
      Master Loftsman Severin Ash 45    draws every hull the Admiralty builds. Takes a player's measure (slows and
                                        weakens them), throws his lines across the loft, draws a construct up off the
                                        floor, and at the end draws something that was never meant to be built.
      Commodore Ilona Sarth 45          the Mistress of the Yards. Orders a player down, pours the plate across the
                                        foundry, scalds, calls the spatter up, quenches to mend, and at the end opens
                                        every furnace at once.
  THE FLAGSHIP (45-47)
      Gantry-Captain Sefton Morrow 45   keeps the cradle. Kicks a player off the gantry, calls marines, swings the
                                        boom, and at the end drops the cradle.
      Battery-Master Ysolde Vantry 46   the port battery's master. Fires a broadside through the party, grapeshot that
                                        bleeds, runs out the guns, and at the end fires as she bears.
      Ensign Commander Vellan Shrike 46 the Academy's best and the flagship's first officer. Ripostes a player senseless,
                                        marks one for the lancers, clears the deck, gets his second wind, and at the
                                        end does what the fleet asks of him.
      The Anchor Heart 47               every anchor torn out of the Tilting Fields, fused in the engine and lit, and
                                        awake. Pulls a player down, drags on the whole party, throws off shards, feeds
                                        on the engine, and at the end every anchor pulls at once.
      Rear Admiral Corvina Sallow 47    who signed the Fields' clearance orders. Claps a player in irons, signals a
                                        broadside, serves a clearance order (slows and strips armour), sends marines
                                        aboard, steadies herself to mend, and at the end swears to sail by midsummer.

THE NUMBERS are the route's: bosses at x2.5, the two final bosses x2.8. Every boss throws something dangerous
(tools/qa_dungeon_boss_turns.py). Packs of 4 and 5.

LOOT. ONE item per kill from the boss's four, item level = the boss's level + 3, every armour type and the six
templates. Both final bosses are 40+: each rolls two epics of its own at 5% (tools/epic_table.py).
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
from tools import handbuilt_admiralty_slipways as SW  # noqa: E402
from tools import handbuilt_admiralty_flagship as FS  # noqa: E402

LORE = ROOT / "data/atlas/lore.json"
LOOT = ROOT / "data/loot/admiralty_yards_boss_loot.json"
PARENT = SW.REGION
FINALS = {SW.NAME: "Commodore Ilona Sarth", FS.NAME: "Rear Admiral Corvina Sallow"}

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
SLIPWAYS = {
    "Pressed Yardhand":        ("humanoid_warrior", 43, 45, None, "tf_yard_sapper", "tf_yard_sapper", "warrior",
                                "physical", ["Riveting Mallet", "Keep Your Head Down", "Dazed"]),
    "Admiralty Overseer":      ("humanoid_caster", 43, 45, None, "cs_asc_overseer", "cs_asc_overseer", "caster",
                                "arcane", ["Charged Rod", "Docked Pay", "Static Shock"]),
    "Yard Construct":          ("elemental_bruiser", 43, 45, None, "cs_worker_golem", "cs_worker_golem", "bruiser",
                                "physical", ["Plate Fist", "Lift the Frame", "Crushed"]),
    "Rivet Drone":             ("elemental_caster", 43, 45, None, "ae_repair_drone", "ae_repair_drone", "caster",
                                "fire", ["Hot Rivet", "Weld the Seam", "Seared"]),
    "Foundry Scald":           ("elemental_caster", 45, 45, None, "dg_scald_sprite", "dg_scald_sprite", "caster",
                                "fire", ["Scald", "Flare Up", "Seared"]),
    "Yard Bosun Harrow Quaile": ("humanoid_warrior", 43, 43, 2.5, "sb_yard_overseer", "sb_yard_overseer", "boss",
                                 "physical", ["Lash", "Whip Crack", "Lash the Line", "Every Gang Out"]),
    "The Riveting Engine":     ("elemental_bruiser", 44, 44, 2.5, "ae_construct_titan", "ae_construct_titan", "boss",
                                "physical", ["Rivet Gun", "Hammer Down", "Brace the Frame", "Full Shift"]),
    "Master Loftsman Severin Ash": ("humanoid_caster", 45, 45, 2.5, "ae_gravity_binder", "ae_gravity_binder", "boss",
                                    "arcane", ["Scribed Line", "Taking Your Measure", "Lofted Lines",
                                               "The Last Drawing"]),
    "Commodore Ilona Sarth":   ("humanoid_caster", 45, 45, 2.8, "ae_high_commander", "ae_high_commander", "boss",
                                "fire", ["Commodore's Order", "Pour the Plate", "Quench", "Every Furnace Open"]),
}
FLAGSHIP = {
    "Rootcutter Marine":       ("humanoid_warrior", 45, 47, None, "ae_legionary", "ae_legionary", "warrior",
                                "physical", ["Boarding Pike", "Shield Wall", "Pinned"]),
    "Rootcutter Gunner":       ("humanoid_ranged", 45, 46, None, "ae_bombardier", "ae_bombardier", "caster",
                                "fire", ["Hand Gun", "Load and Fire", "Burning"]),
    "Academy Lieutenant":      ("humanoid_rogue", 46, 47, None, "ae_officer", "ae_officer", "warrior",
                                "physical", ["Officer's Blade", "Riposte", "Bleeding"]),
    "Deck Construct":          ("elemental_bruiser", 45, 47, None, "ae_scout_construct", "ae_scout_construct",
                                "bruiser", "arcane", ["Crystal Fist", "Lock the Deck", "Crushed"]),
    "Anchor Shard":            ("elemental_caster", 47, 47, None, "cs_anchor_golem", "cs_anchor_golem", "caster",
                                "arcane", ["Gravity Pull", "Drag", "Weighed Down"]),
    "Gantry-Captain Sefton Morrow": ("humanoid_warrior", 45, 45, 2.5, "ae_warden", "ae_warden", "boss", "physical",
                                     ["Gantry Hook", "Kicked Off the Gantry", "Swing the Boom", "Drop the Cradle"]),
    "Battery-Master Ysolde Vantry": ("humanoid_ranged", 46, 46, 2.5, "ae_artillerist", "ae_artillerist", "boss",
                                     "fire", ["Grapeshot", "Broadside", "Run Out the Guns", "Fire as She Bears"]),
    "Ensign Commander Vellan Shrike": ("humanoid_rogue", 46, 46, 2.5, "ae_inquisitor", "ae_inquisitor", "boss",
                                       "physical", ["Academy Riposte", "Marked for the Lancers", "Second Wind",
                                                    "For the Fleet"]),
    "The Anchor Heart":        ("elemental_bruiser", 47, 47, 2.5, "ae_crystal_golem", "ae_crystal_golem", "boss",
                                "arcane", ["Gravity Well", "The Pull of Every Anchor", "Feed the Engine",
                                           "Every Anchor at Once"]),
    "Rear Admiral Corvina Sallow": ("humanoid_caster", 47, 47, 2.8, "cs_boss_gilded_commander",
                                    "cs_boss_gilded_commander", "boss", "arcane",
                                    ["Clapped in Irons", "Signal the Broadside", "Clearance Order",
                                     "Sail by Midsummer"]),
}
ROSTER = {**SLIPWAYS, **FLAGSHIP}
BOSSES = [n for n, r in ROSTER.items() if r[3]]
WINGS = ((SW, SLIPWAYS), (FS, FLAGSHIP))


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE ADMIRALTY YARDS (generated by tools/build_admiralty_yards_content.py; do not edit by hand)\n"
RULES_END = "    # END THE ADMIRALTY YARDS\n"


def write_sprite_rules():
    import re
    from tools import build_drydock_reach_content as DRC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = DRC.RULES_START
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
        "Yard Bosun Harrow Quaile": [
            stun_hit("Whip Crack", int(b * 0.6), cooldown=7, school="physical"),
            summon("Back to Work", "Pressed Yardhand", 6, 2, 3),
            dmg("Lash the Line", int(b * 1.0), cooldown=5, school="physical", is_aoe=True),
            last_turn("Every Gang Out", b, 1.6, "physical")],
        "The Riveting Engine": [
            dot("Rivet Gun", int(b * 0.5), 5, 4, school="physical", dispel_type="bleed"),
            stun_hit("Hammer Down", int(b * 0.7), cooldown=7, school="physical"),
            heal("Brace the Frame", int(b * 0.9), cooldown=8, school="physical"),
            last_turn("Full Shift", b, 1.7, "physical")],
        "Master Loftsman Severin Ash": [
            hit_with("Taking Your Measure", int(b * 0.7), {"haste": -12, "armor": -60}, 3, school="arcane",
                     cooldown=5),
            dmg("Lofted Lines", int(b * 1.1), cooldown=5, school="arcane", is_aoe=True),
            summon("Draw Up a Construct", "Yard Construct", 6, 2, 3),
            last_turn("The Last Drawing", b, 1.8, "arcane")],
        "Commodore Ilona Sarth": [
            stun_hit("Commodore's Order", int(b * 0.8), cooldown=7, school="fire"),
            dmg("Pour the Plate", int(b * 1.2), cooldown=5, school="fire", is_aoe=True),
            dot("Scalded", int(b * 0.5), 5, 4, school="fire", dispel_type="magic"),
            summon("Spatter, Up", "Foundry Scald", 6, 2, 3),
            heal("Quench", int(b * 1.0), cooldown=8, school="fire"),
            last_turn("Every Furnace Open", b, 1.9, "fire")],
        "Gantry-Captain Sefton Morrow": [
            stun_hit("Kicked Off the Gantry", int(b * 0.7), cooldown=7, school="physical"),
            summon("Marines, to the Cradle", "Rootcutter Marine", 6, 2, 3),
            dmg("Swing the Boom", int(b * 1.1), cooldown=5, school="physical", is_aoe=True),
            last_turn("Drop the Cradle", b, 1.7, "physical")],
        "Battery-Master Ysolde Vantry": [
            dmg("Broadside", int(b * 1.2), cooldown=5, school="fire", is_aoe=True),
            dot("Grapeshot", int(b * 0.5), 5, 4, school="physical", dispel_type="bleed"),
            summon("Run Out the Guns", "Rootcutter Gunner", 6, 2, 3),
            last_turn("Fire as She Bears", b, 1.8, "fire")],
        "Ensign Commander Vellan Shrike": [
            stun_hit("Academy Riposte", int(b * 0.7), cooldown=7, school="physical"),
            hit_with("Marked for the Lancers", int(b * 0.7), {"dodge": -10, "armor": -80}, 3, school="physical",
                     cooldown=5),
            dmg("Clear the Deck", int(b * 1.1), cooldown=5, school="physical", is_aoe=True),
            heal("Second Wind", int(b * 1.0), cooldown=8, school="physical"),
            last_turn("For the Fleet", b, 1.8, "physical")],
        "The Anchor Heart": [
            stun_hit("Gravity Well", int(b * 0.8), cooldown=7, school="arcane"),
            dmg("The Pull of Every Anchor", int(b * 1.2), cooldown=5, school="arcane", is_aoe=True),
            summon("Throw Off Shards", "Anchor Shard", 6, 2, 3),
            heal("Feed the Engine", int(b * 1.0), cooldown=8, school="arcane"),
            last_turn("Every Anchor at Once", b, 1.9, "arcane")],
        "Rear Admiral Corvina Sallow": [
            stun_hit("Clapped in Irons", int(b * 0.8), cooldown=7, school="physical"),
            dmg("Signal the Broadside", int(b * 1.2), cooldown=5, school="fire", is_aoe=True),
            hit_with("Clearance Order", int(b * 0.7), {"haste": -15, "armor": -100}, 3, school="arcane", cooldown=6),
            summon("Marines, Board", "Rootcutter Marine", 6, 2, 3),
            heal("Admiral's Resolve", int(b * 1.0), cooldown=8, school="arcane"),
            last_turn("Sail by Midsummer", b, 2.0, "arcane")],
    }[name]
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Yard Bosun Harrow Quaile": [
        ("Quaile's Gang-Whip", "main_hand", "of the Monkey", ("w", "sword_1h"), "agi_physical"),
        ("Bosun's Muster Ledger", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Bosun's Iron Pauldrons", "shoulder", "of the Champion", ("a", "plate"), "str_physical"),
        ("Gate Shed Leggings", "legs", "of the Owl", ("a", "leather"), "agi_int_hybrid")],
    "The Riveting Engine": [
        ("Riveting Arm", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Engine-Wire Cord", "waist", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Rivet-Studded Jerkin", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Frame-Brace Bracers", "wrist", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "Master Loftsman Severin Ash": [
        ("The Loftsman's Dividers", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("Mould Loft Slippers", "feet", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Drawing-Board Shield", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Scribed-Line Gloves", "hands", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
    "Commodore Ilona Sarth": [
        ("Foundry Commodore's Helm", "head", "of the Champion", ("a", "plate"), "str_physical"),
        ("Pour-Master's Staff", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Mistress of the Yards' Cloak", "back", "of the Restorer", None, "spi_healer"),
        ("Quench-Tempered Dirk", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical")],
    "Gantry-Captain Sefton Morrow": [
        ("Gantry Hook", "main_hand", "of the Champion", ("w", "axe_1h"), "str_physical"),
        ("Cradle-Keeper's Hood", "head", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Rigging-Rope Belt", "waist", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Gangway Prayer Beads", "neck", "of the Prophet", None, "spi_healer")],
    "Battery-Master Ysolde Vantry": [
        ("Vantry's Battery Pistol", "ranged", "of the Hunt", ("w", "gun"), "agi_physical"),
        ("Battery-Smoke Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Port Battery Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Gunner's Leather Boots", "feet", "of the Restorer", ("a", "leather"), "spi_healer")],
    "Ensign Commander Vellan Shrike": [
        ("Shrike's Academy Sabre", "main_hand", "of the Assassin", ("w", "sword_1h"), "agi_physical"),
        ("First Officer's Coat", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Ensign's Oath Ring", "ring", "of the Restorer", None, "spi_healer"),
        ("Forecastle Greaves", "legs", "of the Defender", ("a", "plate"), "str_physical")],
    "The Anchor Heart": [
        ("Fused Anchor Crystal", "off_hand", "of the Invoker", ("w", "tome"), "int_caster"),
        ("Engine-Cage Breastplate", "chest", "of the Defender", ("a", "plate"), "str_physical"),
        ("Gravity-Bound Wraps", "wrist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Tilting Fields Keepsake", "neck", "of the Physician", None, "spi_healer")],
    "Rear Admiral Corvina Sallow": [
        ("The Rear Admiral's Sword", "main_hand", "of the Champion", ("w", "sword_1h"), "str_physical"),
        ("Chart Room Spectacles", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Stern Castle Leggings", "legs", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Midsummer Sailing Orders", "off_hand", "of the Restorer", ("w", "tome"), "spi_healer")],
}

LORE_TEXT = {
    SW.NAME: "Under the Great Slip the Admiralty keeps slips of its own, three long covered halls where the hulls the "
             "Keel Guild never sees are framed. The Guild's crews aren't allowed through the gate shed. The work here "
             "is done by press-gangs, constructs and officers out of the Academy, and the hulls are drawn out "
             "full-size on the mould loft's floor before a single timber's cut. The plate foundry off the west slip "
             "pours the armour for all of them, and the Mistress of the Yards keeps the fires lit.",
    FS.NAME: "The Rootcutter is the biggest hull the Reach has ever laid, and she's meant to lead the fleet that takes "
             "the World Tree. Her keel is down and her frames are up, her batteries are mounted down both sides, and "
             "her engine is already lit, burning the anchor crystals that were torn out of the Tilting Fields. She "
             "isn't finished. She's already crewed, and the Rear Admiral means to sail her by midsummer.",
    "Yard Bosun Harrow Quaile": "Quaile drives the press-gangs on the Admiralty's slips, with a whip in one hand and a "
                                "ledger in the other. He cracks the whip across whoever reaches him, calls a gang "
                                "off the slip to fight for him, lashes the whole line, and when he's losing he sends "
                                "every gang in the hall at you at once.",
    "The Riveting Engine": "The Admiralty built the Riveting Engine so the middle slip could work all night without "
                           "a crew to feed. It drives hot rivets into whoever's closest and they bleed until they're "
                           "dealt with, hammers a player flat, braces itself against the frame to mend, and at the "
                           "end it runs a full shift's work in a single moment.",
    "Master Loftsman Severin Ash": "Every hull the Admiralty builds is drawn first by Ash, on his knees on the mould "
                                   "loft's floor. He takes the measure of whoever he's facing, which slows them and "
                                   "strips their guard, throws his lines across the loft, and draws a construct up "
                                   "off the floor. The last thing he draws, when he's losing, was never meant to be "
                                   "built.",
    "Commodore Ilona Sarth": "Sarth is the Mistress of the Yards, and she answers to the Rear Admiral and no one else. "
                             "She orders whoever reaches her down, pours the plate across the foundry floor, leaves "
                             "scalds that burn until they're cleansed, calls the spatter up out of the moulds, and "
                             "quenches herself to mend. When she's losing she opens every furnace in the foundry "
                             "at once.",
    "Gantry-Captain Sefton Morrow": "Nobody climbs into the Rootcutter without Morrow's say. He's Dace Morrow's elder "
                                    "brother, and where Dace put his lance down, Sefton did as he was told, the way "
                                    "he always has. He kicks whoever comes up the gangway off the gantry, calls the "
                                    "cradle's marines, swings the crane's boom through the party, and when he's losing "
                                    "he drops the whole cradle.",
    "Battery-Master Ysolde Vantry": "Vantry commands the port battery, the heaviest guns the Rootcutter carries, and "
                                    "she means to fire the first shot at the World Tree herself. She fires a "
                                    "broadside through everyone, peppers a player with grapeshot that bleeds, runs "
                                    "out more guns with their gunners, and at the end she fires as she bears.",
    "Ensign Commander Vellan Shrike": "Shrike was the Academy's best, and he's the flagship's first officer. The crews "
                                      "say he used to argue with the Rear Admiral, and that he stopped. He ripostes "
                                      "whoever reaches him senseless, marks one player for the lancers, clears the "
                                      "deck, gets his second wind, and at the end he does what the fleet asks of him.",
    "The Anchor Heart": "Every anchor crystal the sappers cut out of the Tilting Fields came here, to the Rootcutter's "
                        "engine, and they've been fused into one heart and lit, and the heart has woken up. It pulls whoever's nearest "
                        "down against the deck, drags on the whole party at once, throws off shards of itself, and "
                        "feeds on the engine to mend. At the end every anchor in it pulls at once.",
    "Rear Admiral Corvina Sallow": "Sallow signed the Tilting Fields' clearance orders, and she'll sign whatever else "
                                   "it takes to launch the fleet. She claps whoever reaches her in irons, signals a "
                                   "broadside, serves a clearance order on one player that slows them and strips "
                                   "their armour, sends her marines aboard, and steadies herself to mend. When she's "
                                   "losing she swears the Rootcutter will sail by midsummer, and everything aboard "
                                   "answers her.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    for mod, roster in WINGS:
        mod.build()
        if mod.SKIPPED:
            bad.append(f"{mod.NAME}: props with no floor: {mod.SKIPPED}")
        mine = {n for n, r in roster.items() if r[3]}
        if set(mod.BOSSES) != mine:
            bad.append(f"{mod.NAME}: bosses on the map {sorted(mod.BOSSES)} differ from the roster {sorted(mine)}")
        theirs = {n for n, r in roster.items() if not r[3]}
        if mod.trash_names() ^ theirs:
            bad.append(f"{mod.NAME}: trash on the map and the roster differ: {sorted(mod.trash_names() ^ theirs)}")
        for p in mod.trash():
            if not 4 <= len(p) <= 5:
                bad.append(f"{mod.NAME}: a pack of {len(p)}")
            for (_x, _y, c, lvl) in p:
                if not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                    bad.append(f"{c} placed at {lvl}, outside {ROSTER[c][1]}-{ROSTER[c][2]}")
        if mod.SPEC["final"] != FINALS[mod.NAME]:
            bad.append(f"{mod.NAME}: final boss {mod.SPEC['final']} isn't {FINALS[mod.NAME]}")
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "ady_")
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
    for mod, roster in WINGS:
        caves[mod.NAME] = {"name": mod.NAME, "creatures": {n: (0 if r[3] else 4) for n, r in roster.items()}}
    GCC._write(ENCOUNTERS, enc, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for the Admiralty Yards (43-47), the Drydock Reach's dungeon, both wings. ONE item per "
                      "kill from the boss's four; item_level = boss level + 3. The two final bosses' own epics are in "
                      "tools/epic_table.py. Hand-authored in tools/build_admiralty_yards_content.py.")}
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
