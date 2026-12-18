#!/usr/bin/env python3
"""The Sundered Bastion (39-43): creatures, fighting kits, the encounter tables, boss loot and the Atlas lore. Idempotent.

    PYTHONPATH=. python3 tools/build_sundered_bastion_content.py [--dry]

The Veyrward March's dungeon, two wings that are separate runs (Kyle, 17 Dec 2026: "Gap first", "The fallen bastion",
"Two wings"). The map is tools/handbuilt_sundered_bastion.py and the fights are combat/encounters/sundered_bastion.py.
No dungeon-wide rule; two mechanics a boss on normal, and no answer repeats inside a wing.

  THE KEEP (39-41)       Sergeant-at-Arms Brunn Halloway 39, Quartermaster Wynne Harrow 40, Skyreaver Talvesh 40,
                         Castellan Odo Brevard 41; heroic only: Brother Anselm Croy, in the Chapel Tower
  THE FOOTINGS (41-43)   Chief Sapper Maudie Renn 41, The Cistern Keeper 42, The Cracked Keystone 42,
                         Engineer-Commander Lysander Quell 43; heroic only: The Wind in the Crack, on the Windward Ledge

KITS (Kyle, 17 Dec 2026: "dont make bosses boring. Each dungeon should be memorable!"): every boss has a full kit of
its own, written for who it is, on top of the script's mechanics. No two share a kit.
THE NUMBERS: bosses at x2.5, each wing's last x2.8. Packs of 4 and 5. LOOT: one item per kill from the boss's four, item
level = the boss's level + 3. 40+, so each wing's last boss has two epics of its own at 5% (tools/epic_table.py).
ART: each creature names its own "sdb_" sprite, with a stand-in until its sheet lands.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg, dot, debuff, buff)
from tools.build_tempest_openworld import enrage, stun  # noqa: E402
from tools.build_plaguelands_dungeons_content import heal  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402
from tools import handbuilt_sundered_bastion as LP  # noqa: E402

LOOT = ROOT / "data/loot/sundered_bastion_boss_loot.json"
PARENT = LP.REGION
FINALS = {LP.KEEP: "Castellan Odo Brevard", LP.FOOTINGS: "Engineer-Commander Lysander Quell"}
HEROIC_ONLY = ("Brother Anselm Croy", "The Wind in the Crack")

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
TRASH = {
    # the Keep
    "Bastion Holdout":       ("humanoid_warrior", 39, 41, None, "sdb_bastion_holdout", "cw_valcrest_guard", "warrior",
                              "physical", ["Holdout's Blade", "Not One Step", "Dug In"]),
    "Holdout Crossbowman":   ("humanoid_ranged", 39, 41, None, "sdb_holdout_crossbowman", "ae_guard_lysse", "warrior",
                              "physical", ["Quarrel", "From the Arrow-Slit", "Braced Stock"]),
    "Hungry War-Hound":      ("beast_fast", 39, 40, None, "sdb_war_hound", "sc_war_hound", "beast", "physical",
                              ["Snap", "Starved Lunge", "Torn"]),
    "Holdout Hedge-Priest":  ("humanoid_caster", 40, 41, None, "sdb_hedge_priest", "pf_chaplain", "caster", "holy",
                              ["Hard Prayer", "Judgement on the Wall", "Penance"]),
    "Trapped Veyr Raider":   ("humanoid_warrior", 40, 40, None, "sdb_trapped_veyr", "vy_warrior", "warrior",
                              "physical", ["Talon Axe", "Cornered", "Hackles Up"]),
    # the Footings
    "Ascendancy Sapper":     ("humanoid_warrior", 41, 43, None, "sdb_asc_sapper", "tf_yard_sapper", "warrior",
                              "physical", ["Sapper's Mattock", "Knock the Pins", "Hard Hat"]),
    "Ascendancy Demolitionist": ("humanoid_caster", 41, 43, None, "sdb_asc_demolitionist", "st_venture_demolitionist",
                                 "caster", "fire", ["Thrown Charge", "Clear the Gallery", "Scorched"]),
    "Cistern Seep":          ("elemental_caster", 42, 42, None, "sdb_cistern_seep", "cs_water_wisp", "caster",
                              "frost", ["Cold Seep", "Rising Water", "Soaked Through"]),
    "Footing Golem":         ("elemental_bruiser", 42, 43, None, "sdb_footing_golem", "golem_stone_2", "bruiser",
                              "physical", ["Pier Fist", "Shifting Weight", "Off Balance"]),
    "Wind Shrike":           ("beast_fast", 42, 42, None, "sdb_wind_shrike", "sk_gale_hawk", "beast", "physical",
                              ["Hooked Beak", "Stoop", "Raked"]),
}
ADDS = {
    "Bastion Levy":          ("humanoid_warrior", 39, 39, None, "sdb_bastion_levy", "ae_guard_corvo", "warrior",
                              "physical", ["Levy's Spear", "Fall In", "Shoulder to Shoulder"]),
    "Kennel Hound":          ("beast_fast", 40, 40, None, "sdb_kennel_hound", "ps_dire_wolf", "beast", "physical",
                              ["Kennel Bite", "Worry", "Mauled"]),
    "Demolition Crewman":    ("humanoid_warrior", 43, 43, None, "sdb_demolition_crewman", "sr_vault_sapper",
                              "warrior", "physical", ["Crowbar", "Set the Charge", "Hard at Work"]),
    "Gale Hound":            ("elemental_caster", 43, 43, None, "sdb_gale_hound", "cs_royal_skyhound", "beast",
                              "nature", ["Gust Bite", "Run on the Wind", "Windburn"]),
}
BOSSES_ROSTER = {
    "Sergeant-at-Arms Brunn Halloway": ("humanoid_warrior", 39, 39, 2.5, "sdb_boss_brunn", "sc_tp_drill_sergeant",
                                        "boss", "physical", ["Halberd Thrust"]),
    "Quartermaster Wynne Harrow":      ("humanoid_warrior", 40, 40, 2.5, "sdb_boss_harrow", "hg_boss_quartermaster",
                                        "boss", "physical", ["Meat Cleaver"]),
    "Skyreaver Talvesh":               ("humanoid_warrior", 40, 40, 2.5, "sdb_boss_talvesh", "vy_clan_chief", "boss",
                                        "physical", ["Raking Talons"]),
    "Castellan Odo Brevard":           ("humanoid_warrior", 41, 41, 2.8, "sdb_boss_brevard",
                                        "cs_boss_gilded_commander", "boss", "physical", ["Castellan's Blade"]),
    "Brother Anselm Croy":             ("humanoid_caster", 41, 41, 2.5, "sdb_boss_croy", "sc_chaplain", "boss", "holy",
                                        ["Smite the Sick"]),
    "Chief Sapper Maudie Renn":        ("humanoid_warrior", 41, 41, 2.5, "sdb_boss_renn", "ae_engineer", "boss",
                                        "physical", ["Sapper's Pick"]),
    "The Cistern Keeper":              ("elemental_caster", 42, 42, 2.5, "sdb_boss_cistern_keeper", "elemental_water",
                                        "boss", "frost", ["Cold Surge"]),
    "The Cracked Keystone":            ("elemental_bruiser", 42, 42, 2.5, "sdb_boss_keystone",
                                        "sc_fallen_anchor_stone", "boss", "physical", ["Grinding Edge"]),
    "Engineer-Commander Lysander Quell": ("humanoid_warrior", 43, 43, 2.8, "sdb_boss_quell", "ae_high_commander",
                                          "boss", "physical", ["Officer's Sabre"]),
    "The Wind in the Crack":           ("elemental_caster", 43, 43, 2.5, "sdb_boss_wind", "sk_gale_elemental", "boss",
                                        "nature", ["Gust"]),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)
FLOOR_TRASH = {f: {m for p in LP.trash(f) for (_x, _y, m, _l) in p} for f in LP.FLOORS}


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE SUNDERED BASTION (generated by tools/build_sundered_bastion_content.py; do not edit by hand)\n"
RULES_END = "    # END THE SUNDERED BASTION\n"


def write_sprite_rules():
    import re
    from tools import build_oubliette_content as OB
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        assert OB.RULES_START in s
        s = s.replace(OB.RULES_START, block + OB.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


def _summon(ability, creature, count=1, max_alive=2, casts=3):
    return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": count,
                        "level_offset": -1, "max_alive": max_alive, "max_casts": casts})


def boss_kit(name):
    """Each boss's own kit: who it is, in four to six abilities. The script's mechanics come on top; no kit name
    repeats a mechanic's, or the mechanic would go quiet."""
    lvl = ROSTER[name][2]
    b = GCC.B(lvl)
    basic = ROSTER[name][8][0]
    K = {
        "Sergeant-at-Arms Brunn Halloway": [
            dmg(basic, int(b * 1.2)), dmg("Sergeant's Haft", int(b * 1.5), cooldown=4),
            stun("Shield Bash", int(b * 0.7), cooldown=6),
            debuff("Sundered Armour", 5, 3, {"armor": -12 * lvl}),
            enrage("Hold the Line", int(b * 0.25))],
        "Quartermaster Wynne Harrow": [
            dmg(basic, int(b * 1.2)), dmg("Butcher's Chop", int(b * 1.5), cooldown=4),
            dot("Salted Wound", int(b * 0.3), 4, 3),
            heal("Hoarded Rations", int(b * 1.4), cooldown=8, school="nature"),
            _summon("Let the Dogs Loose", "Kennel Hound")],
        "Skyreaver Talvesh": [
            dmg(basic, int(b * 1.2)), dmg("Skyreaver's Dive", int(b * 1.6), cooldown=4),
            dmg("Buffeting Wings", int(b * 0.6), cooldown=5, is_aoe=True),
            debuff("Shrieking Cry", 6, 2, {"attack_power": -2 * lvl}, school="nature")],
        "Castellan Odo Brevard": [
            dmg(basic, int(b * 1.2)), dmg("Bastion's Weight", int(b * 1.6), cooldown=4),
            dmg("Sweeping Cut", int(b * 0.65), cooldown=5, is_aoe=True),
            buff("Commander's Resolve", 7, 2, {"armor": 20 * lvl}),
            enrage("Last Man on the Wall", int(b * 0.25))],
        "Brother Anselm Croy": [
            dmg(basic, int(b * 1.2), school="holy"), dmg("Last Rites", int(b * 1.5), cooldown=4, school="holy"),
            dot("Fever", int(b * 0.3), 4, 3, school="nature", dispel_type="disease"),
            heal("Mend the Garrison", int(b * 1.2), cooldown=7)],
        "Chief Sapper Maudie Renn": [
            dmg(basic, int(b * 1.2)), dmg("Pick to the Joint", int(b * 1.5), cooldown=4),
            dot("Smouldering Wick", int(b * 0.3), 4, 3, school="fire", dispel_type="magic"),
            stun("Concussion", int(b * 0.7), cooldown=6)],
        "The Cistern Keeper": [
            dmg(basic, int(b * 1.2), school="frost"), dmg("Undertow", int(b * 1.5), cooldown=4, school="frost"),
            dmg("Burst Pipe", int(b * 0.6), cooldown=5, school="frost", is_aoe=True),
            debuff("Chilled to the Bone", 5, 2, {"agility": -2 * lvl}, school="frost")],
        "The Cracked Keystone": [
            dmg(basic, int(b * 1.2)), dmg("Fault Line", int(b * 1.6), cooldown=4),
            dmg("Shed Splinters", int(b * 0.6), cooldown=5, school="arcane", is_aoe=True),
            buff("Settled Mass", 7, 2, {"armor": 24 * lvl})],
        "Engineer-Commander Lysander Quell": [
            dmg(basic, int(b * 1.2)), dmg("Blasting Cap", int(b * 1.5), cooldown=4, school="fire"),
            dmg("Shrapnel", int(b * 0.65), cooldown=5, school="fire", is_aoe=True),
            dot("Burning Fuse", int(b * 0.3), 5, 3, school="fire", dispel_type="magic"),
            enrage("Finish the Job", int(b * 0.25))],
        "The Wind in the Crack": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Shear", int(b * 1.5), cooldown=4, school="nature"),
            dmg("Downdraft", int(b * 0.6), cooldown=5, school="nature", is_aoe=True),
            _summon("Loose the Gale", "Gale Hound")],
    }
    return K[name]


def kit(name):
    if not ROSTER[name][3]:
        saved = GCC.ALL
        GCC.ALL = {n: r[:9] for n, r in ROSTER.items()}
        try:
            return GCC.kit(name)
        finally:
            GCC.ALL = saved
    return boss_kit(name)


#: boss -> four (name, slot, suffix, (a|w, type) or None, template); every pool covers three roles or more
POOLS = {
    "Sergeant-at-Arms Brunn Halloway": [
        ("Halloway's Gate Halberd", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Portcullis-Chain Bracers", "wrist", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Drill-Yard Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Gatehouse Prayer-Beads", "neck", "of the Physician", None, "spi_healer")],
    "Quartermaster Wynne Harrow": [
        ("Harrow's Ledger", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Butcher's Apron of the Bastion", "chest", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Ration-Hook", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Kennel-Master's Gauntlets", "hands", "of the Defender", ("a", "plate"), "str_physical")],
    "Skyreaver Talvesh": [
        ("Talvesh's Talon-Axe", "main_hand", "of the Champion", ("w", "axe_1h"), "str_physical"),
        ("Skyreaver's Feathered Mantle", "shoulder", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Stormcrest Plume", "head", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("War-Bird Tether", "waist", "of the Restorer", ("a", "leather"), "spi_healer")],
    "Castellan Odo Brevard": [
        ("Brevard's Bastion Shield", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Sealed Orders of the South Bastion", "trinket", "of the Sorcerer", None, "int_caster"),
        ("Castellan's Riding Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Solar-Hung Tabard Cloak", "back", "of the Physician", None, "spi_healer")],
    "Brother Anselm Croy": [
        ("Croy's Infirmary Censer", "off_hand", "of the Restorer", ("w", "tome"), "spi_healer"),
        ("Fever-Ward Wraps", "wrist", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Chapel-Tower Hauberk", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Bonesetter's Mallet", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical")],
    "Chief Sapper Maudie Renn": [
        ("Renn's Sapping Pick", "two_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Fuse-Burnt Gloves", "hands", "of the Hunt", ("a", "leather"), "agi_physical"),
        ("Blasting Ledger", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Shored-Gallery Girdle", "waist", "of the Prophet", ("a", "mail"), "spi_healer")],
    "The Cistern Keeper": [
        ("Cistern-Cold Staff", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Still-Water Band", "ring", "of the Physician", None, "spi_healer"),
        ("Overflow Treads", "feet", "of the Defender", ("a", "plate"), "str_physical"),
        ("Seep-Soaked Jerkin", "chest", "of the Tiger", ("a", "leather"), "agi_physical")],
    "The Cracked Keystone": [
        ("Shard of the Bastion's Keystone", "trinket", "of the Defender", None, "str_physical"),
        ("Fault-Line Pauldrons", "shoulder", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Settled Stone Sceptre", "main_hand", "of the Sorcerer", ("w", "mace_1h"), "int_caster"),
        ("Keystone Dust Mantle", "shoulder", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "Engineer-Commander Lysander Quell": [
        ("Quell's Demolition Rifle", "ranged", "of the Hunt", ("w", "gun"), "agi_physical"),
        ("Engineer-Commander's Greathelm", "head", "of the Champion", ("a", "plate"), "str_physical"),
        ("Order-Signet of the Ascendancy", "ring", "of the Sorcerer", None, "int_caster"),
        ("Blast-Shield Bracers", "wrist", "of the Prophet", ("a", "mail"), "spi_healer")],
    "The Wind in the Crack": [
        ("Gale-Torn Longbow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical"),
        ("Windward Cord", "waist", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Crack-Wind Greaves", "legs", "of the Defender", ("a", "plate"), "str_physical"),
        ("Updraft Pendant", "neck", "of the Restorer", None, "spi_healer")],
}

LORE_TEXT = {
    LP.KEEP: "The south bastion's keep has been sealed since the bastion broke off the wall. Its garrison was shut in "
             "with it, and for a whole season they've held it against the Veyr and against Wardenrise both. They're "
             "sure the wall left them to die, and nobody has been able to get close enough to tell them otherwise. A "
             "crack runs right through the keep, and the only way across the yard is the Span.",
    LP.FOOTINGS: "Under the bastion are the footings it stands on: great square piers, a cistern, and the vault where "
                 "its anchor stone sits. The stone is split, and the piers on the east side are cut clean through. "
                 "The Ascendancy's sappers are still down there, and they weren't sent by the wall.",
    "Sergeant-at-Arms Brunn Halloway": "Halloway kept the bastion's gate for twenty years, and he's keeping it now "
                                       "against the wall it belongs to. He calls the garrison's levies to the gate, "
                                       "and he drops the portcullis on whoever stands in front of him.",
    "Quartermaster Wynne Harrow": "Harrow has rationed a garrison for a whole season on stores meant for a month, "
                                  "and she's stopped being careful about what goes in the pot. Her rations poison "
                                  "whoever keeps the party standing, and she turns the kennel loose on them too.",
    "Skyreaver Talvesh": "Talvesh came over the wall the night the bastion fell, and he was in the tower when it broke "
                         "off. His warband left without him. He hexes one fighter after another, and when he folds "
                         "his wings, blows glance off him.",
    "Castellan Odo Brevard": "Brevard commands the south bastion, and he's never been told it fell. He thinks Wardenrise "
                             "left his garrison to die, and he'd rather the keep came down round him than open the "
                             "gate. He brands whoever hangs back as a deserter, and it builds until it's dispelled. "
                             "Near the end he won't stop.",
    "Brother Anselm Croy": "Croy keeps the infirmary in the Chapel Tower, and nobody who goes in comes out. On a heroic "
                           "run the fever in there settles on whoever's holding him, and the tower's sanctified "
                           "ground turns spells back on whoever casts them.",
    "Chief Sapper Maudie Renn": "Renn's crew cut the footings, and they're still at it. She brings down the gallery "
                                "on a whole row of the party, and she buries whoever she can reach under the rubble.",
    "The Cistern Keeper": "The cistern flooded when the bastion dropped, and something in the water woke. It soaks the "
                          "back of the party through until someone dispels it, and when it goes still, nothing "
                          "touches it.",
    "The Cracked Keystone": "The keystone held the bastion in the sky until the sappers split it. It's still trying "
                            "to, and it's angry. It drops its whole weight on whoever's holding it, and its facets "
                            "turn spells straight back.",
    "Engineer-Commander Lysander Quell": "Quell gave the order to drop the bastion, garrison and all, so the Veyr "
                                         "couldn't use it, and he never told the wall. He calls his demolition crews "
                                         "in, and his detonation order goes off on everyone if nobody stops him.",
    "The Wind in the Crack": "On a heroic run, the wind that comes up through the crack has found a shape. It sends "
                             "its hounds after whoever's healing, and while its updraft holds, striking it only "
                             "throws you back.",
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
        if LP.FLOOR[f]["bosses"][-1][2] != FINALS[f]:
            bad.append(f"the last boss in {f} isn't {FINALS[f]}")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
    if SCRIPTED:
        for n in BOSSES:
            cls = SCRIPTED.get(n)
            mech = {m.name for m in getattr(cls, "MECHS", []) if m.kind not in ("fixate", "adds")}
            clash = mech & {a["name"] for a in boss_kit(n)}
            if clash:
                bad.append(f"{n}'s kit shares a name with its mechanics, which silences them: {sorted(clash)}")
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "sdb_")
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
    # each wing: its own trash at 4; the bosses and the scripts' adds at 0 (never rolled as trash), in the map's
    # order, so the final boss comes after the wing's others and before its heroic-only boss
    adds = {LP.KEEP: ["Bastion Levy", "Kennel Hound"], LP.FOOTINGS: ["Demolition Crewman", "Gale Hound"]}
    for f in LP.FLOORS:
        order = [n for (_x, _y, n) in LP.FLOOR[f]["bosses"] + LP.FLOOR[f]["heroic_bosses"]] + adds[f]
        caves[f] = {"name": f, "creatures": {**{n: 4 for n in sorted(FLOOR_TRASH[f])}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for the Sundered Bastion (39-43), the Veyrward March's dungeon, both wings and their "
                      "heroic-only bosses. ONE item per kill from the boss's four; item_level = boss level + 3. Each "
                      "wing's last boss has two epics in tools/epic_table.py. Hand-authored in "
                      "tools/build_sundered_bastion_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
