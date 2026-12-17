#!/usr/bin/env python3
"""The Eighth Ring (49-52): creatures, fighting kits, the encounter table, boss loot and the Atlas lore. Idempotent.

    PYTHONPATH=. python3 tools/build_eighth_ring_content.py [--dry]

Aurelion's first dungeon (Kyle's pick, 17 Dec 2026). The map is tools/handbuilt_eighth_ring.py and the fights are
combat/encounters/eighth_ring.py. High-end dungeons don't get a dungeon-wide rule (Kyle, 11 Dec 2026): the complexity
is the bosses', two mechanics each from 40 up, no answer repeated. Lean boss kits, as the route's.

  Salvage-Captain Ottilie Brand 49    the Ascendancy's salvage crews, and their winches
  The Old Bellwether 50               the lead ram of the herds that went down with the ring
  The Last Ringwarden 51              the ring's warden construct, still holding the district gate
  Magistrate Odile Ashlane 51         Elder Corrin's grandmother, still taking the census of her ring
  The Eighth Anchor 52                the crystal that held the ring up, awake and still cracking
  heroic only: Sorrowgill, the Cloud Eel 52

THE NUMBERS: bosses at x2.5, the Anchor x2.8. Packs of 4 and 5. LOOT: one item per kill from the boss's four, item
level = the boss's level + 3. 40+, so the final boss has two epics of its own at 5% (tools/epic_table.py).
ART: each creature names its own "er_" sprite, with a stand-in until the Aurelion sheet lands.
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
from tools import handbuilt_eighth_ring as LP  # noqa: E402

LOOT = ROOT / "data/loot/eighth_ring_boss_loot.json"
PARENT = LP.REGION
FINAL = "The Eighth Anchor"
HEROIC_ONLY = ("Sorrowgill, the Cloud Eel",)

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
TRASH = {
    "Wreck Salvager":        ("humanoid_warrior", 49, 52, None, "er_wreck_salvager", "cs_asc_feller", "warrior",
                              "physical", ["Pry Bar", "Strip It Bare", "Battered"]),
    "Salvage Rigger":        ("humanoid_ranged", 49, 52, None, "er_salvage_rigger", "tf_yard_sapper", "caster",
                              "physical", ["Grapple Shot", "Haul Line", "Snagged"]),
    "Crystal Cutter":        ("humanoid_caster", 49, 52, None, "er_crystal_cutter", "tw_artificer", "caster", "arcane",
                              ["Cutting Beam", "Score the Crystal", "Scored"]),
    "Wreck-Wild Ram":        ("beast_fast", 49, 52, None, "er_wreck_ram", "ram", "beast", "physical",
                              ["Horn Butt", "Charge Down", "Trampled"]),
    "Feral Ringgoat":        ("beast_basic", 49, 52, None, "er_ringgoat", "sk_sky_goat", "beast", "physical",
                              ["Kick", "Bleat", "Bruised"]),
    "Ringwarden Sentinel":   ("elemental_bruiser", 51, 52, None, "er_ringwarden_sentinel", "cs_vault_warden",
                              "bruiser", "physical", ["Warden's Fist", "Hold the Street", "Dented"]),
    "Ward-Lamp Drone":       ("elemental_caster", 51, 52, None, "er_ward_lamp", "cs_crystal_drone", "caster",
                              "arcane", ["Lamp Glare", "Light the Street", "Dazzled"]),
    "Eighthfallen Shade":    ("undead_caster", 51, 52, None, "er_eighthfallen_shade", "cs_mourning_spectre",
                              "caster", "shadow", ["Cold Hand", "Call Home", "Chilled"]),
    "Lost Ringfolk":         ("undead_basic", 51, 52, None, "er_lost_ringfolk", "cs_fellows_revenant", "warrior",
                              "shadow", ["Grasp", "Hold On", "Clutched"]),
}
ADDS = {
    "Salvage Rig":           ("elemental_bruiser", 49, 49, None, "er_salvage_rig", "cs_worker_golem", "bruiser",
                              "physical", ["Winch Arm", "Brace the Load", "Pinned"]),
    "Splinter of the Eighth": ("elemental_caster", 52, 52, None, "er_anchor_splinter", "sc_loose_shardling",
                               "caster", "arcane", ["Splinter Flick", "Ring Out", "Splintered"]),
}
BOSSES_ROSTER = {
    "Salvage-Captain Ottilie Brand": ("humanoid_warrior", 49, 49, 2.5, "er_boss_brand", "cs_asc_overseer", "boss",
                                      "physical", ["Winch Hook"]),
    "The Old Bellwether":    ("beast_large", 50, 50, 2.5, "er_boss_bellwether", "tf_cloudwool_ram", "boss", "physical",
                              ["Great Horns"]),
    "The Last Ringwarden":   ("elemental_bruiser", 51, 51, 2.5, "er_boss_ringwarden", "gz_lattice_warden", "boss",
                              "physical", ["Gate-Arm"]),
    "Magistrate Odile Ashlane": ("undead_caster", 51, 51, 2.5, "er_boss_odile", "az_ghost_noble", "boss", "shadow",
                                 ["Magistrate's Rebuke"]),
    "The Eighth Anchor":     ("elemental_bruiser", 52, 52, 2.8, "er_boss_anchor", "ae_crystal_golem", "boss",
                              "physical", ["Weight of the Ring"]),   # physical: a melee body's magic skips armour
    "Sorrowgill, the Cloud Eel": ("beast_fast", 52, 52, 2.5, "er_boss_sorrowgill", "sb_rare_brine_coil", "boss",
                                  "physical", ["Cloud-Eel Bite"]),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE EIGHTH RING (generated by tools/build_eighth_ring_content.py; do not edit by hand)\n"
RULES_END = "    # END THE EIGHTH RING\n"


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
        assert AY.RULES_START in s
        s = s.replace(AY.RULES_START, block + AY.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


#: each boss's heavier hit (its basic attack is the first name in the roster)
HEAVY = {"Salvage-Captain Ottilie Brand": "Hook and Haul", "The Old Bellwether": "Ram Through",
         "The Last Ringwarden": "District Seal", "Magistrate Odile Ashlane": "Struck From the Rolls",
         "The Eighth Anchor": "Fault Line", "Sorrowgill, the Cloud Eel": "Coil and Crush"}


def _summon(ability, creature, count=1, max_alive=2, casts=3):
    return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": count,
                        "level_offset": -1, "max_alive": max_alive, "max_casts": casts})


def kit(name):
    """Trash: the shared kit shapes. Bosses: lean (a basic and one heavier hit), plus the summon an adds or fixate
    mechanic in the script needs. The script makes the fight."""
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
    extra = {
        # guard adds that respawn punish the party that kills them, so two a fight (tools/lean_boss_kits.py)
        "Salvage-Captain Ottilie Brand": [_summon("Rig the Winches", "Salvage Rig", casts=2)],
        "The Old Bellwether": [_summon("The Herd Turns", "Wreck-Wild Ram")],
    }.get(name, [])
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Salvage-Captain Ottilie Brand": [
        ("Brand's Winch Hook", "main_hand", "of the Tiger", ("w", "axe_1h"), "agi_physical"),
        ("Salvage-Captain's Coat", "chest", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Cable-Burned Gauntlets", "hands", "of the Defender", ("a", "plate"), "str_physical"),
        ("Crystal Cutter's Loupe", "neck", "of the Sorcerer", None, "int_caster")],
    "The Old Bellwether": [
        ("The Bellwether's Bell", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Ringgoat Wool Mantle", "shoulder", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Horn-Hilted Dirk", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Pasture-Stone Girdle", "waist", "of the Champion", ("a", "plate"), "str_physical")],
    "The Last Ringwarden": [
        ("Ringwarden's Gate Halberd", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Ward-Lamp Lens", "off_hand", "of the Invoker", ("w", "tome"), "int_caster"),
        ("Gate-Tower Treads", "feet", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Warden's Bronze Cuffs", "wrist", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "Magistrate Odile Ashlane": [
        ("Magistrate's Census Rod", "two_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Ashlane Family Signet", "ring", "of the Tiger", None, "agi_physical"),
        ("Court-Robed Leggings", "legs", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Eighth Ring Chain Coif", "head", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
    "The Eighth Anchor": [
        ("Splinter of the Ring's Anchor", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Cracked Anchor Shield", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Anchor-Crystal Cloak", "back", "of the Monkey", None, "agi_physical"),
        ("Socket-Stone Vestments", "chest", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "Sorrowgill, the Cloud Eel": [
        ("Cloud-Eel Fang", "main_hand", "of the Hunt", ("w", "sword_1h"), "agi_physical"),
        ("Sorrowgill Skin Boots", "feet", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Cloudvenom Ring", "ring", "of the Physician", None, "spi_healer"),
        ("Stormcloud Spaulders", "shoulder", "of the Champion", ("a", "plate"), "str_physical")],
}

LORE_TEXT = {
    LP.NAME: "The Eighth Ring cracked for a hundred years before it fell, and the council measured the cracks and argued "
             "the whole time. It didn't fall all the way. Its last great arc came to rest on the anchor-roots under "
             "the city, inside the cloud where nobody on the Rest can see it, and the Ascendancy found it from their "
             "ships. They're stripping it for crystal now. The ring's wardens still keep their posts, its herds have "
             "gone wild on the old pasture, and the people who went down with it still walk its streets.",
    "Salvage-Captain Ottilie Brand": "Brand runs the Ascendancy's salvage crews on the wreck, and she has rigged the "
                                     "whole west end with winches. Her rigs brace round her while they stand, and "
                                     "every blow that reaches her through them lands softer. Now and then she swings "
                                     "her grapple across a whole row of the party.",
    "The Old Bellwether": "The Eighth's herds went down with the ring, and the old lead ram has kept them together ever "
                          "since. When he turns the herd, the rams go straight for whoever's keeping the party alive, and "
                          "they won't leave off until someone pulls them away. When the whole herd stampedes, the party "
                          "takes it together, and it's far kinder to a party that's ready for it.",
    "The Last Ringwarden": "The ring's warden constructs were built to hold the district gate, and the last of them is "
                           "still holding it. It locks the district round itself and most blows glance off until the "
                           "seal opens again. Then it rings the district bell, and the whole party hears it unless "
                           "someone stops it first.",
    "Magistrate Odile Ashlane": "Odile Ashlane kept the Eighth's rolls, and she used to tell her grandson Corrin that the "
                                "ring was older than the council. She went down with it, and she's still taking the "
                                "census. She writes a party member into her rolls of the dead, and the entry moves to "
                                "someone new every turn until it's dispelled. While she holds court, spells cast at "
                                "her come straight back.",
    "The Eighth Anchor": "Every ring of Aurelion is held up by an anchor crystal, and this is the Eighth's. It cracked "
                         "for a hundred years and it's still cracking, and the Ascendancy woke it trying to cut it out. "
                         "Its weight comes down on whoever stands in front of it. As it splits, pieces of it break off "
                         "and fight on their own, and at the end it cracks right through and everything it does gets "
                         "worse by the moment.",
    "Sorrowgill, the Cloud Eel": "Something has been feeding on the wreck from the cloud, and on a heroic run it's coiled "
                                 "in its nest off the magistracy's edge. It drags someone off into the cloud and holds "
                                 "them there until the party hurts it enough to make it let go. Its bite leaves a venom "
                                 "that builds in whoever's holding it.",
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "erg_")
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
    out = {"_notes": ("Boss loot for the Eighth Ring (49-52), Aurelion's first dungeon, including its heroic-only "
                      "boss. ONE item per kill from the boss's four; item_level = boss level + 3. The Eighth Anchor's "
                      "two epics are in tools/epic_table.py. Hand-authored in tools/build_eighth_ring_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
