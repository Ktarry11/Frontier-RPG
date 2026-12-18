#!/usr/bin/env python3
"""The Meridian Athenaeum: creatures, fighting kits, encounter tables, zone levels and boss loot (18-23). Idempotent.

    PYTHONPATH=. python3 tools/build_meridian_athenaeum_content.py [--dry]

The maps are tools/handbuilt_meridian_athenaeum.py (its docstring has the rooms). Kyle, 28 Nov 2026: "This place can
have a lvl 18-23 sprawling dungeon. Maybe 9 bosses, so large", "Two layers for it. 5 and 4".

    THE ACADEMY (18-21)
      The Proctor 18              the exam construct, still invigilating. Silences casters, locks the room, and calls
                                  latecomers (Lecture Hall Phantoms) to their seats.
      Astronomer Venn's Echo 19   reading a sky that fell. Star-fall on the whole party, and the falling stars stay
                                  in the room as adds.
      The Keeper of the Index 20  a golem of catalogue cards. Calls the books off the shelves (bookswarms) and files a
                                  player away: a long stun with a hard hit behind it.
      The Masterwork 20           the artificers' last great construct. Builds its own help (Spark-Arm Prototypes)
                                  and overloads at the end.
      Dean Aurelian Vey 21        the dean who ordered the doors shut and stayed behind them. Summons the fellows who
                                  stayed with him, curses the healer's hands, and dismisses the whole room at the end.
    THE SEALED WING (21-23)
      The Founding Specimen 21    the first thing the labs ever kept. Feeds on its own cases and splits at the end.
      The Breach-Queen 22         the Gnawer queen in the breach. Brood adds, acid that has to be cleansed, and the
                                  floor gives way.
      The Downward Lens 22        the instrument they built to look down. A focused beam on one player, and at the
                                  end something looks back up through it.
      Archmagister Solenne 23     the founder, who sealed the Athenaeum with herself inside to hold what it found.
                                  Holds the party still, calls her wardens, and at the end lets go of the seal.

THE NUMBERS are the start route's (tools/build_gilded_canopy_content.py): a creature's basic hit 14 + 4 x its level, a
boss's 30 + 7 x its level; bosses at x2.5 and each floor's last at x2.8. Every boss throws something dangerous
(tools/qa_dungeon_boss_turns.py).

LOOT. ONE item per kill from the boss's four, item level = the boss's level + 3, every armour type and the six
templates. Archmagister Solenne's heroic-only item lives in tools/build_heroic_rewards.py.

REPUTATION. Each boss pays the Aetherians (factions.aetherians.dungeon_rep): it's their academy.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg, dot, debuff)
from tools.build_plaguelands_dungeons_content import stun_hit, heal, hit_with  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402
from tools import handbuilt_meridian_athenaeum as MA  # noqa: E402

LOOT = ROOT / "data/loot/meridian_athenaeum_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
FACTIONS = ROOT / "data/factions/factions.json"
A, S = MA.ACADEMY, MA.SEALED
PARENT = MA.REGION
ZONE_LEVELS = {A: [18, 21], S: [21, 23]}

#: name -> (template, lo, hi, boss multiplier or None, meant art, stand-in, kit shape, school, [ability names], floor)
ROSTER = {
    # ---- the Academy: the halls keeping their hours
    "Athenaeum Doorwarden":   ("elemental_bruiser", 18, 21, None, "cs_athenaeum_doorwarden", "cs_archive_sentinel",
                               "warrior", "physical", ["Gavel Fist", "Bar the Door", "Polished Plating"], A),
    "Lecture Hall Phantom":   ("undead_caster", 18, 19, None, "cs_lecture_phantom", "cs_mourning_spectre", "caster",
                               "shadow", ["Chalk-Dust Bolt", "Murmur of the Hall", "Lesson Unlearned"], A),
    "Waking Page Golem":      ("elemental_bruiser", 19, 20, None, "cs_page_golem", "cs_page_golem", "bruiser",
                               "physical", ["Bound Fist", "Spine Crack", "Paper Cut"], A),
    "Fallen Starlight":       ("elemental_caster", 19, 20, None, "cs_fallen_starlight", "cs_star_wisp", "caster", "arcane",
                               ["Star-Prick", "Falling Light", "Starburnt"], A),
    "Loose Bookswarm":        ("vermin_swarm", 19, 20, None, "cs_bookswarm", "cs_bookswarm", "beast", "physical",
                               ["Flapping Pages", "Paper Storm", "Papercuts"], A),
    "Athenaeum Ink Thrall":   ("elemental_caster", 19, 21, None, "cs_ink_thrall", "cs_ink_thrall", "caster", "shadow",
                               ["Ink Lash", "Spilled Well", "Blotted Out"], A),
    "Spark-Arm Prototype":    ("elemental_bruiser", 19, 21, None, "cs_spark_arm_prototype", "cs_worker_golem",
                               "bruiser", "nature", ["Spark-Arm Jab", "Arc Discharge", "Shorted Joints"], A),
    "Artifice Apprentice":    ("humanoid_caster", 20, 21, None, "cs_artifice_apprentice", "cs_rogue_scholar",
                               "caster", "fire", ["Solder Bolt", "Faulty Charge", "Brazed"], A),
    "Fellow's Revenant":      ("undead_warrior", 20, 21, None, "cs_fellows_revenant", "cs_ruin_shade", "warrior",
                               "shadow", ["Gowned Strike", "Faculty Ruling", "Tenure"], A),
    "The Proctor":            ("elemental_bruiser", 18, 18, 2.5, "cs_boss_the_proctor", "cs_pylon_sentinel", "boss",
                               "arcane", ["Invigilate", "Red Pen", "Pens Down", "Time Is Up"], A),
    "Astronomer Venn's Echo": ("undead_caster", 19, 19, 2.5, "cs_boss_astronomer_venn", "cs_starchart_spectre", "boss",
                               "arcane", ["Star-Reading", "Plotted Course", "Eclipse", "The Sky Falls"], A),
    "The Keeper of the Index": ("elemental_bruiser", 20, 20, 2.5, "cs_boss_keeper_of_the_index", "cs_cracked_rune_golem",
                                "boss", "physical", ["Catalogue Fist", "Cross-Reference", "Filed Away",
                                                     "Every Book At Once"], A),
    "The Masterwork":         ("elemental_bruiser", 20, 20, 2.5, "cs_boss_the_masterwork", "ae_construct_titan",
                               "boss", "nature", ["Masterwork Fist", "Calibrated Blow", "Clamp", "Workshop Arc"], A),
    "Dean Aurelian Vey":      ("humanoid_caster", 21, 21, 2.8, "cs_boss_dean_vey", "ae_magister", "boss", "shadow",
                               ["Dean's Rebuke", "Expulsion", "Hold Your Tongue", "Dismissed"], A),
    # ---- the Sealed Wing: what the scholars shut away first
    "Sealed Specimen":        ("beast_large", 21, 22, None, "cs_sealed_specimen", "cs_failed_experiment", "beast",
                               "nature", ["Malformed Swipe", "Thrash in the Jar", "Leaking Fluid"], S),
    "Lab Homunculus":         ("humanoid_caster", 21, 22, None, "cs_escaped_homunculus", "cs_escaped_homunculus",
                               "caster", "nature", ["Spat Reagent", "Tipped Tray", "Reagent Burn"], S),
    "Founder's Warden":       ("elemental_bruiser", 22, 23, None, "cs_founders_warden", "cs_vault_warden", "warrior",
                               "arcane", ["Warden's Ward-Fist", "Hold the Seal", "Sealing Plates"], S),
    "Breach Gnawer":          ("beast_fast", 22, 23, None, "cs_gnawer_burrower", "cs_gnawer_burrower", "beast",
                               "physical", ["Gnaw", "Under and Up", "The Bite"], S),
    "Breach Spitter":         ("beast_fast", 22, 23, None, "cs_gnawer_spitter", "cs_gnawer_spitter", "caster",
                               "nature", ["Acid Spit", "Spray", "Eaten Through"], S),
    "Deep-Lens Shard":        ("elemental_caster", 22, 23, None, "cs_deep_lens_shard", "cs_splinter_shard", "caster",
                               "arcane", ["Refracted Beam", "Scattered Light", "Glass in the Eye"], S),
    "Sealed Fellow":          ("undead_caster", 22, 23, None, "cs_sealed_fellow", "cs_mirror_shade", "caster",
                               "shadow", ["Four Centuries of Spite", "Lecture to the Dark", "Sealed In"], S),
    "The Founding Specimen":  ("beast_large", 21, 21, 2.5, "cs_boss_founding_specimen", "ab_prototype_nine", "boss",
                               "nature", ["Specimen Maul", "Grafted Limb", "Pinned to the Bench", "Burst Cases"], S),
    "The Breach-Queen":       ("beast_large", 22, 22, 2.5, "cs_boss_breach_queen", "cs_boss_root_gnawer", "boss",
                               "physical", ["Queen's Mandible", "Brood-Bite", "Dragged Under", "The Floor Gives"], S),
    "The Downward Lens":      ("elemental_caster", 22, 22, 2.5, "cs_boss_downward_lens", "cs_lens_blind", "boss",
                               "arcane", ["Focused Beam", "Refraction", "Fixed in the Lens", "Wide Aperture"], S),
    "Archmagister Solenne":   ("undead_caster", 23, 23, 2.8, "cs_boss_archmagister_solenne", "cs_mourning_spectre",
                               "boss", "arcane", ["Founder's Hand", "Sealing Word", "Held in the Seal",
                                                  "The Athenaeum Answers"], S),
}
BOSSES = [n for n, r in ROSTER.items() if r[3]]
FINALS = {A: "Dean Aurelian Vey", S: "Archmagister Solenne"}


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE MERIDIAN ATHENAEUM (generated by tools/build_meridian_athenaeum_content.py; do not edit by hand)\n"
RULES_END = "    # END THE MERIDIAN ATHENAEUM\n"


def write_sprite_rules():
    import re
    from tools import build_lenswold_content as LZC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = LZC.RULES_START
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
    """The Canopy's kit shapes for the trash and the bones of every boss; each boss then gets what it's for."""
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
        "The Proctor": [
            hit_with("Silence in the Hall", int(b * 0.6), {"spell_power": -12, "haste": -15}, 3, school="arcane",
                     cooldown=5),
            summon("Take Your Seats", "Lecture Hall Phantom", 6, 2, 3)],
        "Astronomer Venn's Echo": [
            summon("A Star Comes Down", "Fallen Starlight", 5, 2, 4),
            dot("Starburn", int(b * 0.45), 5, 4, school="arcane", dispel_type="magic")],
        "The Keeper of the Index": [
            summon("Off the Shelves", "Loose Bookswarm", 5, 3, 4),
            dmg("Overdue", int(b * 1.8), cooldown=6)],
        "The Masterwork": [
            summon("Build an Assistant", "Spark-Arm Prototype", 6, 2, 3),
            last_turn("Overload", b, 1.6, "nature")],
        "Dean Aurelian Vey": [
            summon("The Fellows Stayed", "Fellow's Revenant", 5, 2, 4),
            hit_with("Censure", int(b * 0.7), {"healing_power": -14, "haste": -10}, 3, school="shadow", cooldown=5),
            last_turn("Dismissed, All of You", b, 1.7, "shadow")],
        "The Founding Specimen": [
            heal("Feed on the Cases", int(b * 1.0), cooldown=6, school="nature"),
            dot("Leaking Graft", int(b * 0.45), 5, 4, school="nature", dispel_type="poison"),
            last_turn("It Divides", b, 1.6, "nature")],
        "The Breach-Queen": [
            summon("Brood, Up", "Breach Gnawer", 5, 2, 4),
            dot("Queen's Acid", int(b * 0.45), 5, 4, school="nature", dispel_type="poison"),
            last_turn("The Floor Goes", b, 1.6, "physical")],
        "The Downward Lens": [
            dmg("Burning Point", int(b * 1.9), cooldown=6, school="fire"),
            stun_hit("Held in Focus", int(b * 0.5), cooldown=7, school="arcane"),
            last_turn("Something Looks Back Up", b, 1.7, "shadow")],
        "Archmagister Solenne": [
            summon("Wardens, Hold", "Founder's Warden", 5, 2, 4),
            hit_with("The Seal Weighs", int(b * 0.7), {"haste": -15, "spell_power": -14}, 3, school="arcane",
                     cooldown=5),
            dmg("Four Hundred Years", int(b * 2.0), cooldown=6, school="arcane"),
            last_turn("She Lets Go", b, 1.8, "shadow")],
    }[name]
    # each boss's own desperation move (the 17 Dec 2026 audit): the Canopy shape calls all of them Last Stand
    own = {"The Proctor": "No Extensions", "Astronomer Venn's Echo": "The Last Clear Night",
           "The Keeper of the Index": "Closing Time", "The Masterwork": "Out of Spec", "Dean Aurelian Vey": "Emeritus",
           "The Founding Specimen": "Specimen Rage", "The Breach-Queen": "Queen at Bay",
           "The Downward Lens": "Aperture Wide Open", "Archmagister Solenne": "Founder's Resolve"}[name]
    k = [dict(a, name=own) if a.get("name") == "Last Stand" else a for a in k]
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "The Proctor": [
        ("Invigilator's Mantle", "shoulder", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Red Pen", "main_hand", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Examination Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical"),
        ("Hall-Pass Bracers", "wrist", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Astronomer Venn's Echo": [
        ("Venn's Star Chart", "off_hand", "of the Prophet", ("w", "tome"), "spi_healer"),
        ("Observatory Cowl", "head", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Starfall Leggings", "legs", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Fallen-Star Pendant", "neck", "of the Eagle", None, "str_int_hybrid")],
    "The Keeper of the Index": [
        ("Index-Card Vest", "chest", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Cross-Reference Ring", "ring", "of Intellect", None, "int_caster"),
        ("Catalogue Greaves", "feet", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Bookbinder's Mallet", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical")],
    "The Masterwork": [
        ("Masterwork Spanner", "two_hand", "of Strength", ("w", "mace_2h"), "str_physical"),
        ("Artificer's Coil Belt", "waist", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Spark-Wound Gloves", "hands", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Calibrated Lens Charm", "trinket", "of the Physician", None, "spi_healer")],
    "Dean Aurelian Vey": [
        ("Dean's Gown", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Rod of the Sealed Doors", "two_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Faculty Pauldrons", "shoulder", "of the Bear", ("a", "plate"), "str_physical"),
        ("Vey's Signet", "ring", "of the Wolf", None, "agi_int_hybrid")],
    "The Founding Specimen": [
        ("Specimen-Tag Bracer", "wrist", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Graft-Stitched Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("First Jar's Stopper", "off_hand", "of the Owl", ("w", "tome"), "spi_healer"),
        ("Containment Cloak", "back", "of the Invoker", None, "int_caster")],
    "The Breach-Queen": [
        ("Queen's Mandible Blade", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Breach-Chitin Hauberk", "chest", "of the Prophet", ("a", "mail"), "spi_healer"),
        ("Underclimber's Leggings", "legs", "of the Bear", ("a", "plate"), "str_physical"),
        ("Acid-Etched Band", "ring", "of the Eagle", None, "str_int_hybrid")],
    "The Downward Lens": [
        ("Downward Lens Shard", "trinket", "of the Sorcerer", None, "int_caster"),
        ("Focus-Ground Spectacles", "head", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Plumb-Line Sabatons", "feet", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Aperture Ring Crossbow", "ranged", "of the Hunt", ("w", "crossbow"), "agi_physical")],
    "Archmagister Solenne": [
        ("Solenne's Founding Staff", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Robes of the Sealed Wing", "chest", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Seal-Keeper's Breastplate", "chest", "of the Champion", ("a", "plate"), "str_physical"),
        ("Archmagister's Hood", "head", "of the Monkey", ("a", "leather"), "agi_physical")],
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    for fl in MA.FLOORS:
        MA.build_floor(fl)
        placed = set(MA.BOSSES[fl])
        ours = {n for n in BOSSES if ROSTER[n][9] == fl}
        if placed != ours:
            bad.append(f"{fl}: bosses on the map {sorted(placed)} differ from the roster {sorted(ours)}")
        on_map = {m for p in MA._trash(fl) for (_x, _y, m, _l) in p}
        theirs = {n for n, r in ROSTER.items() if r[9] == fl and not r[3]}
        if on_map ^ theirs:
            bad.append(f"{fl}: trash on the map and the roster differ: {sorted(on_map ^ theirs)}")
        for p in MA._trash(fl):
            if not 3 <= len(p) <= 4:
                bad.append(f"{fl}: a pack of {len(p)}")
            for (_x, _y, m, lvl) in p:
                if not ROSTER[m][1] <= lvl <= ROSTER[m][2]:
                    bad.append(f"{m} placed at {lvl}, outside {ROSTER[m][1]}-{ROSTER[m][2]}")
        lo, hi = ZONE_LEVELS[fl]
        for n, r in ROSTER.items():
            if r[9] == fl and not (lo <= r[1] and r[2] <= hi):
                bad.append(f"{n} ({r[1]}-{r[2]}) sits outside {fl} {lo}-{hi}")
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "mai_")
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
    for fl in MA.FLOORS:
        caves[fl] = {"name": fl, "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items() if r[9] == fl}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    GCC._write(LEVELS, lv, raw)
    raw = FACTIONS.read_text(encoding="utf-8")
    fa = json.loads(raw)
    dl = fa["factions"]["aetherians"]["dungeon_rep"]["dungeons"]
    for fl in MA.FLOORS:
        if fl not in dl:
            dl.append(fl)
    GCC._write(FACTIONS, fa, raw)
    out = {"_notes": ("Boss loot for the Meridian Athenaeum (18-23), the Lenswold's dungeon. ONE item per kill from the "
                      "boss's four; item_level = boss level + 3. Hand-authored in "
                      "tools/build_meridian_athenaeum_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
