#!/usr/bin/env python3
"""The Oubliette (52-56): creatures, fighting kits, the encounter tables, boss loot and the Atlas lore. Idempotent.

    PYTHONPATH=. python3 tools/build_oubliette_content.py [--dry]

Aurelion's second dungeon (Kyle's pick, 17 Dec 2026), two floors (Kyle: "make bigger dungeons multi-floor"). The map
is tools/handbuilt_oubliette.py and the fights are combat/encounters/oubliette.py. No dungeon-wide rule (Kyle, 11 Dec
2026); two mechanics a boss on normal, and no answer repeats anywhere in the run.

  THE GAOL           Head Turnkey Jory Crask 52, Breaker-Captain Isolf Marrak 53, Proctor Aldine Sere 54
                     heroic only: Lieutenant Kessa Marrak 56, in the Quiet Cell
  THE FORGETTING     The Hollow Warden 55, The Bone-Sow 55, Lord-Keeper Aubrec Thrane 56

THE NUMBERS: bosses at x2.5, the Lord-Keeper x2.8. Packs of 4 and 5. LOOT: one item per kill from the boss's four, item
level = the boss's level + 3. 40+, so the final boss has two epics of its own at 5% (tools/epic_table.py).
ART: each creature names its own "ob_" sprite, with a stand-in until the Aurelion dungeons' sheet lands.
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
from tools import handbuilt_oubliette as LP  # noqa: E402

LOOT = ROOT / "data/loot/oubliette_boss_loot.json"
PARENT = LP.REGION
FINAL = "Lord-Keeper Aubrec Thrane"
HEROIC_ONLY = ("Lieutenant Kessa Marrak",)

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
TRASH = {
    # the Gaol
    "Gaol Turnkey":          ("humanoid_warrior", 52, 54, None, "ob_gaol_turnkey", "ab_intake_warden", "warrior",
                              "physical", ["Cudgel", "Back in Your Cell", "Bruised"]),
    "Council Gaoler":        ("humanoid_warrior", 52, 54, None, "ob_council_gaoler", "ae_city_guard", "warrior",
                              "physical", ["Halberd Jab", "Hold the Gallery", "Pinned"]),
    "Loosed Convict":        ("humanoid_warrior", 52, 54, None, "ob_loosed_convict", "cs_rogue_scholar", "warrior",
                              "physical", ["Shiv", "Run for It", "Cut"]),
    "Ascendancy Breaker":    ("humanoid_warrior", 53, 54, None, "ob_asc_breaker", "cs_asc_camp_warden", "warrior",
                              "physical", ["Breaching Hammer", "Clear the Block", "Battered"]),
    "Ascendancy Lockbreaker": ("humanoid_caster", 53, 54, None, "ob_asc_lockbreaker", "sc_inquisitor", "caster",
                               "arcane", ["Lock-Splitter", "Open Every Door", "Unbolted"]),
    "Study Attendant":       ("humanoid_caster", 54, 54, None, "ob_study_attendant", "ae_scholar", "caster", "arcane",
                              ["Measured Bolt", "Take Notes", "Observed"]),
    "Specimen Warden":       ("elemental_caster", 54, 54, None, "ob_specimen_warden", "cs_measuring_construct",
                              "caster", "arcane", ["Containment Pulse", "Restrain the Subject", "Restrained"]),
    # the Forgetting
    "Hollow Turnkey":        ("elemental_bruiser", 54, 56, None, "ob_hollow_turnkey", "rd_ward_construct", "bruiser",
                              "physical", ["Iron Hand", "Lock Down", "Clamped"]),
    "Silence-Keeper":        ("humanoid_caster", 55, 56, None, "ob_silence_keeper", "ab_archivist_censor", "caster",
                              "shadow", ["Hush", "Strike the Name", "Silenced"]),
    "Forgotten Prisoner":    ("undead_basic", 54, 56, None, "ob_forgotten_prisoner", "cs_hollow_shade", "warrior",
                              "shadow", ["Clutch", "Remember Me", "Held"]),
    "Gnawer Bonegnasher":    ("beast_large", 55, 56, None, "ob_bonegnasher", "rd_wardenbane_gnawer", "beast",
                              "physical", ["Gnash", "Crack the Bone", "Gnawed"]),
    "Gnawer Brood-Runner":   ("beast_fast", 55, 56, None, "ob_brood_runner", "cs_gnawer_scout", "beast", "physical",
                              ["Nip", "Swarm", "Bitten"]),
}
ADDS = {
    "Ascendancy Cutthroat":  ("humanoid_warrior", 53, 53, None, "ob_asc_cutthroat", "ae_guard_corvo", "warrior",
                              "physical", ["Knife Work", "Cover the Captain", "Nicked"]),
    "Loosed Specimen":       ("elemental_caster", 54, 54, None, "ob_loosed_specimen", "sc_runaway_golem", "caster",
                              "arcane", ["Lash Out", "Break Containment", "Unsettled"]),
    "Bone-Sow Brood":        ("beast_fast", 55, 55, None, "ob_bone_sow_brood", "ms_broodling", "beast", "physical",
                              ["Brood Bite", "Feed", "Chewed"]),
}
BOSSES_ROSTER = {
    "Head Turnkey Jory Crask":      ("humanoid_warrior", 52, 52, 2.5, "ob_boss_crask", "ae_warden", "boss",
                                     "physical", ["Ring of Keys"]),
    "Breaker-Captain Isolf Marrak": ("humanoid_warrior", 53, 53, 2.5, "ob_boss_isolf", "ae_officer", "boss",
                                     "physical", ["Breaker's Blade"]),
    "Proctor Aldine Sere":          ("humanoid_caster", 54, 54, 2.5, "ob_boss_sere", "ae_magister", "boss", "arcane",
                                     ["Clinical Bolt"]),
    "The Hollow Warden":            ("elemental_bruiser", 55, 55, 2.5, "ob_boss_hollow_warden",
                                     "cs_rare_sundered_warden", "boss", "physical", ["Warden's Weight"]),
    "The Bone-Sow":                 ("beast_large", 55, 55, 2.5, "ob_boss_bone_sow", "cs_rare_underside_mother",
                                     "boss", "physical", ["Sow's Tusks"]),
    "Lord-Keeper Aubrec Thrane":    ("humanoid_caster", 56, 56, 2.8, "ob_boss_thrane", "ab_high_inquisitor", "boss",
                                     "shadow", ["Keeper's Rebuke"]),
    "Lieutenant Kessa Marrak":      ("humanoid_warrior", 56, 56, 2.5, "ob_boss_kessa", "cs_asc_overseer", "boss",
                                     "physical", ["Maul Swing"]),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)
FLOOR_TRASH = {f: {m for p in LP.trash(f) for (_x, _y, m, _l) in p} for f in LP.FLOORS}


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE OUBLIETTE (generated by tools/build_oubliette_content.py; do not edit by hand)\n"
RULES_END = "    # END THE OUBLIETTE\n"


def write_sprite_rules():
    import re
    from tools import build_eighth_ring_content as ER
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
HEAVY = {"Head Turnkey Jory Crask": "Turn the Key", "Breaker-Captain Isolf Marrak": "Captain's Cut",
         "Proctor Aldine Sere": "Clinical Trial", "The Hollow Warden": "Iron Sentence",
         "The Bone-Sow": "Root Out", "Lord-Keeper Aubrec Thrane": "Sentence of Silence",
         "Lieutenant Kessa Marrak": "Shoulder Through"}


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
    extra = {"The Bone-Sow": [_summon("The Brood Wakes", "Bone-Sow Brood")]}.get(name, [])
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template); every pool covers three roles or more
POOLS = {
    "Head Turnkey Jory Crask": [
        ("Crask's Key-Ring Cudgel", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Turnkey's Leather Apron", "chest", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Gaol-Lamp Censer", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Iron Cell-Door Hinge", "ring", "of the Sorcerer", None, "int_caster")],
    "Breaker-Captain Isolf Marrak": [
        ("Breaker-Captain's Maul", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Ascendancy Breaching Gauntlets", "hands", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Smoke-Charge Bandolier", "waist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Lockbreaker's Focus", "off_hand", "of the Invoker", ("w", "tome"), "int_caster")],
    "Proctor Aldine Sere": [
        ("Proctor's Observation Lens", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Sere's Laboratory Gloves", "hands", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Specimen-Case Girdle", "waist", "of the Defender", ("a", "plate"), "str_physical"),
        ("Scalpel of the Study", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical")],
    "The Hollow Warden": [
        ("Hollow Warden's Seal", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Writ-Bound Bracers", "wrist", "of the Prophet", ("a", "mail"), "spi_healer"),
        ("Silence-Stone Pendant", "neck", "of the Invoker", None, "int_caster"),
        ("Sorting-Hall Greaves", "legs", "of the Hunt", ("a", "leather"), "agi_physical")],
    "The Bone-Sow": [
        ("Bone-Sow's Gnawed Tusk", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Brood-Chewed Mantle", "shoulder", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Gnawer-Rot Ward", "ring", "of the Physician", None, "spi_healer"),
        ("Warren-Dug Sabatons", "feet", "of the Champion", ("a", "plate"), "str_physical")],
    "Lord-Keeper Aubrec Thrane": [
        ("Lord-Keeper's Staff of Silences", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Thrane's Council Robes", "chest", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Keeper's Iron Collar", "neck", "of the Defender", None, "str_physical"),
        ("Oubliette Key-Bow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical")],
    "Lieutenant Kessa Marrak": [
        ("Kessa's Breaching Hammer", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Sister's Signal Flare", "off_hand", "of the Invoker", ("w", "tome"), "int_caster"),
        ("West-Block Coif", "head", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Lieutenant's Field Wraps", "wrist", "of the Physician", ("a", "leather"), "spi_healer")],
}

LORE_TEXT = {
    LP.NAME: "The High Houses keep a gaol under the Council Ring that they don't talk about. It's built round the mouth "
             "of a shaft, and when the houses want someone forgotten, that's where they go. The scholar houses kept "
             "the Earthborn they found on the sky islands here too, in a study at the bottom of the gaol, and wrote "
             "down everything they did. The Ascendancy blew a hole in the outer wall to fetch its own people out, and "
             "it opened every cell on the way.",
    "Head Turnkey Jory Crask": "Crask has kept the Oubliette's keys for thirty years, and he means to keep its cells "
                               "full whatever the Ascendancy does to his walls. He shuts someone in a cell and they "
                               "stay there until the party breaks the door. He swings his ring of keys across a whole "
                               "row of the party.",
    "Breaker-Captain Isolf Marrak": "Marrak led the Ascendancy's breach, and he came for his own people. Everyone else "
                                    "was a distraction, so he opened their doors too. He keeps calling cutthroats in "
                                    "to cover him, and he signals the ships waiting outside, which costs the whole "
                                    "party if nobody stops him.",
    "Proctor Aldine Sere": "Sere studied the Earthborn the houses kept, and she was thorough about it. She slips a "
                           "sedative into whoever's keeping the party on its feet, and it builds until it's cured. "
                           "While her study is warded, spells cast at her come straight back.",
    "The Hollow Warden": "The houses built the Hollow Warden to keep the forgotten forgotten. It seals itself in and "
                         "most blows glance off until the seal opens. It writes a party member out of memory, and the "
                         "writ moves to someone new every turn until it's lifted.",
    "The Bone-Sow": "The Gnawers chewed in from below and found the forgotten, and the Bone-Sow grew fat on them. When "
                    "her brood wakes it goes straight for whoever's healing, and it won't leave off until someone "
                    "pulls it away. Her bite leaves a rot that builds in whoever's holding her.",
    "Lord-Keeper Aubrec Thrane": "Thrane decides who the houses forget, and he's never once been asked to explain "
                                 "himself. He strikes the names of whoever stands at the back from memory, and it "
                                 "builds until it's dispelled. When he's nearly finished, he falls silent, and "
                                 "everything he does gets worse by the moment.",
    "Lieutenant Kessa Marrak": "Kessa is the Breaker-Captain's sister, and on a heroic run she's holding the west block "
                               "for him from the Quiet Cell at its far end. Her maul comes down on whoever's in front "
                               "of her, and the longer she holds the block the harder she hits.",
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
    if LP.FLOOR[LP.FORGETTING]["bosses"][-1][2] != FINAL:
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "oub_")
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
    adds = {LP.GAOL: ["Ascendancy Cutthroat", "Loosed Specimen"], LP.FORGETTING: ["Bone-Sow Brood"]}
    for f in LP.FLOORS:
        order = [n for (_x, _y, n) in LP.FLOOR[f]["bosses"] + LP.FLOOR[f]["heroic_bosses"]] + adds[f]
        caves[f] = {"name": f, "creatures": {**{n: 4 for n in sorted(FLOOR_TRASH[f])}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for the Oubliette (52-56), Aurelion's second dungeon, both floors and its heroic-only "
                      "boss. ONE item per kill from the boss's four; item_level = boss level + 3. Lord-Keeper Aubrec "
                      "Thrane's two epics are in tools/epic_table.py. Hand-authored in tools/build_oubliette_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
