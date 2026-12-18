#!/usr/bin/env python3
"""The Founders' Deep (21-25): creatures, fighting kits, the encounter table, boss loot and the Atlas lore. Idempotent.

    PYTHONPATH=. python3 tools/build_founders_deep_content.py [--dry]

The map is tools/handbuilt_founders_deep.py and the fights are combat/encounters/founders_deep.py (their docstrings
have the rooms and the mechanics). Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks",
and heroics add "an extra boss or two". Lean boss kits, as the Lapidary's (tools/build_lapidary_content.py): a basic,
one heavier hit and one danger, and the script makes the fight.

  Excavation-Master Dorran Teague 21   runs the Lord-Warden's dig, with his crypt hounds
  The Bound Herald 22                  proclaims the founders' charges
  The Pallbearers 23                   four bearers who never set the bier down
  Lady Ermina Vael 24                  keeps the vigil for the other founders
  Founder Casimir Ardenne 25           House Ardenne's founder, risen to keep the Charter
  heroic only: The Sexton 24

THE NUMBERS: bosses at x2.5, Casimir x2.8. Packs of 4 and 5. LOOT: one item per kill from the boss's four, item level =
the boss's level + 3, every armour type and the six templates. Under 40, so no epics.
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
from tools.build_tempest_openworld import enrage  # noqa: E402
from tools import handbuilt_founders_deep as LP  # noqa: E402

LORE = ROOT / "data/atlas/lore.json"
LOOT = ROOT / "data/loot/founders_deep_boss_loot.json"
PARENT = LP.REGION
FINAL = "Founder Casimir Ardenne"
HEROIC_ONLY = ("The Sexton",)

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
TRASH = {
    "Ascendancy Digger":     ("humanoid_warrior", 21, 25, None, "cs_asc_feller", "cs_asc_feller", "warrior",
                              "physical", ["Pick Swing", "Break Ground", "Battered"]),
    "Ascendancy Archivist":  ("humanoid_caster", 21, 25, None, "ae_scholar", "ae_scholar", "caster", "arcane",
                              ["Ledger Bolt", "Catalogue", "Filed"]),
    "Crypt Hound":           ("beast_fast", 21, 25, None, "ae_construct_hound", "ae_construct_hound", "beast",
                              "physical", ["Bite", "Run Down", "Mauled"]),
    "Founders' Guard":       ("undead_warrior", 22, 25, None, "cs_founders_warden", "cs_founders_warden", "warrior",
                              "physical", ["Guard's Halberd", "Hold the Line", "Bruised"]),
    "Restless Shade":        ("undead_caster", 22, 25, None, "cs_mourning_spectre", "cs_mourning_spectre", "caster",
                              "shadow", ["Cold Touch", "Mourn", "Chilled"]),
    "Marble Sentinel":       ("elemental_bruiser", 22, 25, None, "cs_vault_warden", "cs_vault_warden", "bruiser",
                              "physical", ["Marble Fist", "Stand Fast", "Cracked"]),
}
ADDS = {
    "Pallbearer":            ("undead_warrior", 23, 23, None, "cs_sealed_fellow", "cs_sealed_fellow", "warrior",
                              "physical", ["Bier Pole", "Carry On", "Bruised"]),
    "Shade of a Founder":    ("undead_caster", 25, 25, None, "cs_fellows_revenant", "cs_fellows_revenant", "caster",
                              "shadow", ["Founder's Rebuke", "Stand With Him", "Rebuked"]),
}
BOSSES_ROSTER = {
    "Excavation-Master Dorran Teague": ("humanoid_warrior", 21, 21, 2.5, "ae_engineer", "ae_engineer", "boss",
                                        "physical", ["Excavator's Mattock"]),
    "The Bound Herald":      ("undead_caster", 22, 22, 2.5, "pl_silver_hand_ghost", "pl_silver_hand_ghost", "boss",
                              "shadow", ["Herald's Rebuke"]),
    "The Pallbearers":       ("undead_warrior", 23, 23, 2.5, "cs_sealed_fellow", "cs_sealed_fellow", "boss",
                              "physical", ["Bier Pole"]),
    "Lady Ermina Vael":      ("undead_caster", 24, 24, 2.5, "scholo_boss_ghost_lady", "scholo_boss_ghost_lady",
                              "boss", "shadow", ["Mourner's Touch"]),
    "Founder Casimir Ardenne": ("undead_warrior", 25, 25, 2.8, "scholo_boss_noble_lord", "scholo_boss_noble_lord",
                                "boss", "holy", ["Founder's Blade"]),
    "The Sexton":            ("undead_warrior", 24, 24, 2.5, "ps_gaunt_ghoul", "ps_gaunt_ghoul", "boss", "physical",
                              ["Grave Spade"]),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE FOUNDERS' DEEP (generated by tools/build_founders_deep_content.py; do not edit by hand)\n"
RULES_END = "    # END THE FOUNDERS' DEEP\n"


def write_sprite_rules():
    import re
    from tools import build_lapidary_content as AY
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
HEAVY = {"Excavation-Master Dorran Teague": "Mattock to the Knee", "The Bound Herald": "Sentence Passed",
         "The Pallbearers": "Bier Swing", "Lady Ermina Vael": "Grieving Blow",
         "Founder Casimir Ardenne": "Founder's Reproach", "The Sexton": "Spade Across the Back"}


def kit(name):
    """Trash: the shared kit shapes. Bosses: built lean on 17 Dec 2026, then richer the same day (Kyle, on the audit:
    "Yes, richer kits"): a basic attack, a heavier hit, the boss's signature danger, and a few moves that are only
    theirs (an area hit, a lingering hurt, a desperation move late in the fight), never the generic boss kit's."""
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
        "Excavation-Master Dorran Teague": [dict(name="Set the Hounds", kind="summon", amount=0, cooldown=6,
                                                 mana_cost=0, summon={"name": "Crypt Hound",
                                                                      "template": ROSTER["Crypt Hound"][0],
                                                                      "kit": kit_slug("Crypt Hound"), "count": 2,
                                                                      "level_offset": -1, "max_alive": 4,
                                                                      "max_casts": 3}),
                                            hit_with("Pick to the Shin", int(b * 0.6), {"haste": -12}, 3,
                                                     school="physical", cooldown=5),
                                            dmg("Blasting Powder", int(b * 0.7), cooldown=5, school="fire", is_aoe=True),
                                            enrage("Behind Schedule", int(b * 0.2))],
        "The Bound Herald": [hit_with("Silence the Gallery", int(b * 0.6), {"hit_chance_spell": -20}, 2,
                                      school="shadow", cooldown=6),
                             dot("Writ of Attainder", int(b * 0.25), 5, 3, school="shadow"),
                             dmg("Read Aloud", int(b * 0.7), cooldown=5, school="shadow", is_aoe=True),
                             enrage("The Last Proclamation", int(b * 0.2), "shadow")],
        "The Pallbearers": [stun_hit("Set Down Hard", int(b * 0.6), cooldown=7, school="physical"),
                            dmg("The Bier Sweeps", int(b * 0.7), cooldown=5, school="physical", is_aoe=True),
                            hit_with("Dead Weight", int(b * 0.6), {"haste": -12}, 3, school="physical", cooldown=5)],
        "Lady Ermina Vael": [dot("Weeping", int(b * 0.45), 5, 4, school="shadow", dispel_type="magic"),
                             hit_with("Widow's Veil", int(b * 0.6), {"hit_chance": -15}, 2, school="shadow",
                                      cooldown=6),
                             heal("Kept Vigil", int(b * 0.8), cooldown=9, school="shadow")],
        "Founder Casimir Ardenne": [dmg("Light of the Founders", int(b * 0.9), cooldown=5, school="holy", is_aoe=True),
                                    stun_hit("Founder's Rebuke", int(b * 0.6), cooldown=7, school="holy"),
                                    dot("Charter-Burn", int(b * 0.25), 5, 3, school="holy", dispel_type="magic"),
                                    enrage("Four Hundred Years Ago", int(b * 0.2), "holy")],
        "The Sexton": [stun_hit("Shovelful of Earth", int(b * 0.6), cooldown=7, school="physical"),
                       dot("Grave Damp", int(b * 0.25), 5, 3, school="shadow", dispel_type="disease"),
                       enrage("Digging Faster", int(b * 0.2))],
    }[name]
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Excavation-Master Dorran Teague": [
        ("Teague's Excavating Mattock", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Dig-Site Survey Satchel", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Houndmaster's Leash Gloves", "hands", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Trench Coat of the Dig", "chest", "of the Owl", ("a", "leather"), "agi_int_hybrid")],
    "The Bound Herald": [
        ("The Herald's Proclamation", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Charge-Bearer's Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Gallery Herald's Greaves", "legs", "of the Champion", ("a", "plate"), "str_physical"),
        ("Bound Oath Signet", "ring", "of the Monkey", None, "agi_physical")],
    "The Pallbearers": [
        ("Bier-Pole Halberd", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Bearer's Shared Burden", "back", "of the Restorer", None, "spi_healer"),
        ("Procession Boots", "feet", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Pallbearer's Mail Girdle", "waist", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
    "Lady Ermina Vael": [
        ("Ermina's Vigil Candle", "off_hand", "of the Invoker", ("w", "tome"), "int_caster"),
        ("Mourning Veil", "head", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Vigil-Keeper's Wraps", "wrist", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Grief-Bound Pauldrons", "shoulder", "of the Defender", ("a", "plate"), "str_physical")],
    "Founder Casimir Ardenne": [
        ("Blade of the First Ardenne", "main_hand", "of the Champion", ("w", "sword_1h"), "str_physical"),
        ("Founder's Charter Rod", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Ardenne Founder's Signet", "ring", "of the Restorer", None, "spi_healer"),
        ("Apse-Warden's Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical")],
    "The Sexton": [
        ("Sexton's Grave Spade", "two_hand", "of the Tiger", ("w", "staff"), "agi_physical"),
        ("Ossuary Keeper's Gloves", "hands", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Grave-Dirt Breastplate", "chest", "of the Defender", ("a", "plate"), "str_physical"),
        ("Buried Alive Band", "ring", "of the Sorcerer", None, "int_caster")],
}

LORE_TEXT = {
    LP.NAME: "Aurelion's great houses laid their founders to rest under the Founders' Isles, each under the marble that "
             "bears their name, with the guards and the regalia they were buried with. In the apse at the crypt's "
             "head lies the Founders' Charter, the compact the houses' council still sits under. The Lord-Warden's "
             "archivists are digging down to it so they can rewrite what the houses are owed, and the digging has "
             "woken the founders' dead.",
    "Excavation-Master Dorran Teague": "Teague runs the Lord-Warden's dig, and his crypt hounds run for him. He sets "
                                       "them on whoever's keeping the party alive, and they won't let go until "
                                       "someone taunts them off. He'll break a knee with his mattock while you're "
                                       "busy.",
    "The Bound Herald": "The Herald proclaimed the founders' charges in life, and the charges still hold. He lays one "
                        "on a party member, and it's a curse that jumps to someone new every turn until it's lifted. "
                        "When he speaks, the gallery goes quiet, and spells go astray.",
    "The Pallbearers": "Four bearers carry a founder's bier through the crypt, and they won't set it down for anyone. "
                       "They share the weight between them, so whatever you do to one of them all four carry, and "
                       "the whole procession has to be worn down together. Every few steps it moves through whoever's "
                       "in the way.",
    "Lady Ermina Vael": "Ermina keeps a vigil for the founders who lie under the isles, and she's kept it for longer "
                        "than the houses have had names. The longer anyone stands in her chapel, the harder her grief "
                        "breaks, until every blow she lands is heavier than the last. Her weeping lingers on whoever "
                        "she touches.",
    "Founder Casimir Ardenne": "Casimir founded House Ardenne, and he lies in the apse beside the Charter he signed. "
                               "The dig has woken him, and he means to keep the Charter where it is. He passes "
                               "judgement on whoever stands in front of him, and when he's pressed he calls the other "
                               "founders up to stand with him, and they shield him while they stand.",
    "The Sexton": "The Sexton kept the crypt's dead in order, and on a heroic run he's waiting in the Ossuary. He "
                  "buries one of the party alive, and they stay under until the party hurts him enough to dig them "
                  "out. His spade comes down on whoever's holding him.",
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
        bad.append("the Founders' Deep has no rule")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and list(prior.get("level_range") or [])[:2] != [r[1], r[2]]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
    # every creature has to SPAWN (a bad template only shows when a fight starts: tools/build_lapidary_content.py)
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "fdp_")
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
    out = {"_notes": ("Boss loot for the Founders' Deep (21-25), the Crownlands' dungeon, including its heroic-only "
                      "boss. ONE item per kill from the boss's four; item_level = boss level + 3. Hand-authored in "
                      "tools/build_founders_deep_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
