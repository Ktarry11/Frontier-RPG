#!/usr/bin/env python3
"""Maraudon (44-52): creatures, fighting kits, the three wings' encounter tables, zone levels, boss loot and the Atlas
lore. Idempotent.

    PYTHONPATH=. python3 tools/build_maraudon_content.py [--dry]

Desolace South's dungeon, three wings off one mouth, each its own run (claude/desolace_brief.md; Kyle, 20 Dec 2026). The
maps are tools/handbuilt_maraudon.py and the fights are combat/encounters/maraudon.py: two mechanics a boss on normal, a
third on heroic, and no answer repeats inside a wing.

Kyle, 20 Dec 2026: "Feel free to make the wings bigger bro" and "I mean more bosses too. Not just trash": six bosses a
wing and one more on heroic.

  THE WICKED GROTTO (44-47)    The Shrouded Khan 44, Kolk, the First Khan's Ghost 45, Meshlok the Harvester 45, Thessala
                               the Thorn-Wed 46, Lord Vyletongue 46, Celebras the Cursed 47;
                               heroic only: Maraudos, Last of the Four Khans 46
  FOULSPORE CAVERN (46-49)     Noxxion 46, Razorlash 47, The Sludge Tyrant 47, Veshka, the Blighted Daughter 48, Ashkesh
                               the Rot-Shaman 48, The Foulspore Heart 49; heroic only: Old Sporethroat 48
  EARTH SONG FALLS (49-52)     Tinkerer Gizlock 49, Glimmerback 50, Landslide 50, Meliora, Daughter of the Falls 51,
                               Rotgrip 51, Princess Theradras 52; heroic only: The Echo of Zaetar 51

KITS (Kyle, 17 Dec 2026: "dont make bosses boring. Each dungeon should be memorable!"): every boss has a full kit of
its own, on top of the script's mechanics. THE NUMBERS: bosses at x2.5, each wing's last x2.8. Packs of 4 and 5.
LOOT: one item per kill from the boss's four, item level = the boss's level + 3; Kyle, 20 Dec: "we have 91 specs",
so every piece names its own suffix from the bigger table (data/items/gear_suffixes.json) and no stat line repeats
more than twice in a wing. 40+, so each wing's last boss has two epics of its own at 5% (tools/epic_table.py).
ART: each creature names its own "mar_" sprite, with a stand-in from the game's own art until a sheet lands.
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
from tools import handbuilt_maraudon as MR  # noqa: E402

LOOT = ROOT / "data/loot/maraudon_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
PARENT = MR.REGION
OR, PU, IN = MR.ORANGE, MR.PURPLE, MR.INNER
FINALS = {OR: "Celebras the Cursed", PU: "The Foulspore Heart", IN: "Princess Theradras"}
HEROIC_ONLY = ("Maraudos, Last of the Four Khans", "Old Sporethroat", "The Echo of Zaetar")

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names], wing)
TRASH = {
    # the Wicked Grotto
    "Deep Maraudine Stonecaller": ("humanoid_caster", 44, 46, None, "mar_stonecaller", "dc_maraudine_stoneshaper",
                                   "caster", "nature", ["Hurled Stone", "Crystal Shards", "Grit in the Wound"], OR),
    "Deep Maraudine Raider":     ("humanoid_warrior", 44, 46, None, "mar_raider", "dc_maraudine_marauder", "warrior",
                                  "physical", ["Crystal Glaive", "Trample", "Stone-Plated"], OR),
    "Grotto Satyr":              ("humanoid_warrior", 45, 47, None, "mar_grotto_satyr", "satyr", "warrior", "shadow",
                                  ["Cloven Kick", "Horn Gore", "Fel-Thick Hide"], OR),
    "Grotto Trickster":          ("humanoid_rogue", 45, 47, None, "mar_grotto_trickster", "fw_satyr_trickster",
                                  "beast", "physical", ["Curved Blade", "Slip Behind", "Bleeding Cut"], OR),
    "Cursed Thornlasher":        ("elemental_bruiser", 45, 47, None, "mar_thornlasher", "vine_strangler_2", "bruiser",
                                  "nature", ["Thorn Lash", "Whipping Vines", "Snared"], OR),
    "Orange Crystal Shardling":  ("elemental_caster", 44, 46, None, "mar_orange_shardling", "crystal_shardling_1",
                                  "caster", "fire", ["Amber Bolt", "Crystal Flare", "Burning Splinter"], OR),
    # Foulspore Cavern
    "Foulspore Creeper":         ("elemental_bruiser", 47, 48, None, "mar_foulspore_creeper", "vine_strangler_3",
                                  "bruiser", "nature", ["Creeping Lash", "Strangle", "Rot Sap"], PU),
    "Spore Shambler":            ("elemental_bruiser", 46, 49, None, "mar_spore_shambler", "cs_sporecap_walker",
                                  "bruiser", "nature", ["Fungal Fist", "Spore Puff", "Mouldering"], PU),
    "Foulspore Ooze":            ("elemental_caster", 46, 49, None, "mar_foulspore_ooze", "fw_toxic_ooze", "caster",
                                  "nature", ["Acid Spit", "Splash", "Burning Slime"], PU),
    "Noxious Slime":             ("elemental_caster", 46, 49, None, "mar_noxious_slime", "pl_plague_slime", "caster",
                                  "nature", ["Noxious Glob", "Seep", "Sickened"], PU),
    "Rot Beetle":                ("beast_large", 46, 49, None, "mar_rot_beetle", "st_bark_beetle", "beast", "physical",
                                  ["Mandibles", "Burrowing Charge", "Rotting Bite"], PU),
    "Bloated Mire Toad":         ("beast_large", 47, 48, None, "mar_mire_toad", "cs_bloated_toad", "beast", "nature",
                                  ["Tongue Lash", "Belly Flop", "Toxic Skin"], PU),
    # Earth Song Falls
    "Gizlock's Digger":          ("humanoid_warrior", 49, 50, None, "mar_gizlock_digger", "goblin_sapper_1", "warrior",
                                  "physical", ["Pick", "Thrown Charge", "Hard Hat"], IN),
    "Theradrim Guardian":        ("elemental_bruiser", 49, 52, None, "mar_theradrim_guardian",
                                  "mountain_giant_granite", "bruiser", "physical",
                                  ["Granite Fist", "Ground Shake", "Pinned"], IN),
    "Theradrim Shardling":       ("elemental_caster", 49, 52, None, "mar_theradrim_shardling", "crystal_shardling_2",
                                  "caster", "nature", ["Shard Bolt", "Crystal Burst", "Splintered"], IN),
    "Deepstone Behemoth":       ("elemental_bruiser", 50, 52, None, "mar_deepstone_behemoth", "golem_stone_3",
                                  "bruiser", "physical", ["Boulder Fist", "Quake", "Crushed"], IN),
    "Falls Crocolisk":           ("beast_large", 51, 51, None, "mar_falls_crocolisk", "crocolisk_1", "beast",
                                  "physical", ["Snapping Jaws", "Tail Sweep", "Torn"], IN),
    "Constrictor Vine":          ("elemental_bruiser", 51, 51, None, "mar_constrictor_vine", "vine_strangler_1",
                                  "bruiser", "nature", ["Squeeze", "Wrapping Vines", "Choked"], IN),
}
ADDS = {
    "Noxxion's Spawn":           ("elemental_caster", 46, 46, None, "mar_noxxion_spawn", "slime_green_1", "caster",
                                  "nature", ["Spawn Spit", "Ooze Over", "Toxic Film"], PU),
    "Gizlock's Bot":             ("elemental_bruiser", 49, 49, None, "mar_gizlock_bot", "sc_runaway_golem", "bruiser",
                                  "fire", ["Clanking Fist", "Overheat", "Sparking"], IN),
    "Grotto Felhound":           ("demon_hound", 46, 46, None, "mar_grotto_felhound", "felhound_2", "beast", "shadow",
                                  ["Pen Bite", "Run Down", "Mana-Torn"], OR),
}
BOSSES_ROSTER = {
    "The Shrouded Khan":         ("humanoid_warrior", 44, 44, 2.5, "dc_boss_shrouded_khan", "dc_boss_shrouded_khan",
                                  "boss", "shadow", ["Shadowed Glaive"], OR),
    "Kolk, the First Khan's Ghost": ("undead_warrior", 45, 45, 2.5, "mar_boss_kolk", "az_ghost_guard", "boss",
                                     "frost", ["Ghostly Spear"], OR),
    "Thessala the Thorn-Wed":    ("humanoid_caster", 46, 46, 2.5, "mar_boss_thessala", "fw_satyr_hellcaller", "boss",
                                  "shadow", ["Thorn Hex"], OR),
    "The Sludge Tyrant":         ("elemental_bruiser", 47, 47, 2.5, "mar_boss_sludge_tyrant", "slime_green_2", "boss",
                                  "nature", ["Sludge Fist"], PU),
    "Ashkesh the Rot-Shaman":    ("humanoid_caster", 48, 48, 2.5, "mar_boss_ashkesh", "rd_boss_sporebound", "boss",
                                  "nature", ["Rot Bolt"], PU),
    "Glimmerback":               ("beast_large", 50, 50, 2.5, "mar_boss_glimmerback", "cs_crystal_tortoise", "boss",
                                  "arcane", ["Crystal Bite"], IN),
    "Meliora, Daughter of the Falls": ("humanoid_caster", 51, 51, 2.5, "mar_boss_meliora", "rl_lady_of_thorns", "boss",
                                       "nature", ["Falls Wrath"], IN),
    "Meshlok the Harvester":     ("elemental_bruiser", 45, 45, 2.5, "mar_boss_meshlok", "cs_vine_choked_guardian",
                                  "boss", "nature", ["Harvesting Vine"], OR),
    "Lord Vyletongue":           ("humanoid_caster", 46, 46, 2.5, "mar_boss_vyletongue", "fw_satyr_lord", "boss",
                                  "shadow", ["Vile Bolt"], OR),
    "Celebras the Cursed":       ("undead_caster", 47, 47, 2.8, "dc_boss_celebras", "dc_boss_celebras", "boss",
                                  "nature", ["Wrath of the Grove"], OR),
    "Maraudos, Last of the Four Khans": ("undead_warrior", 46, 46, 2.5, "mar_boss_maraudos", "kh_ancestral_spirit",
                                         "boss", "physical", ["Spectral Lance"], OR),
    "Noxxion":                   ("elemental_caster", 46, 46, 2.5, "mar_boss_noxxion", "ooze_acid_2", "boss",
                                  "nature", ["Toxic Bolt"], PU),
    "Razorlash":                 ("beast_large", 47, 47, 2.5, "mar_boss_razorlash", "cs_thorn_bramble", "boss",
                                  "physical", ["Razor Thorns"], PU),
    "Veshka, the Blighted Daughter": ("humanoid_caster", 48, 48, 2.5, "mar_boss_veshka", "fr_boss_thornblight",
                                      "boss", "nature", ["Blighted Wrath"], PU),
    "The Foulspore Heart":       ("elemental_bruiser", 49, 49, 2.8, "mar_boss_foulspore_heart", "fr_boss_sporeheart",
                                  "boss", "nature", ["Spore Slam"], PU),
    "Old Sporethroat":           ("beast_large", 48, 48, 2.5, "mar_boss_sporethroat", "toad_giant", "boss", "nature",
                                  ["Sporethroat's Tongue"], PU),
    "Tinkerer Gizlock":          ("humanoid_ranged", 49, 49, 2.5, "mar_boss_gizlock", "goblin_overseer", "boss",
                                  "fire", ["Blaster Shot"], IN),
    "Landslide":                 ("elemental_bruiser", 50, 50, 2.5, "mar_boss_landslide", "mountain_giant_sandstone",
                                  "boss", "physical", ["Avalanche Fist"], IN),
    "Rotgrip":                   ("beast_large", 51, 51, 2.5, "mar_boss_rotgrip", "crocolisk_2", "boss", "physical",
                                  ["Rotgrip's Jaws"], IN),
    "Princess Theradras":        ("elemental_caster", 52, 52, 2.8, "mar_boss_theradras", "golem_stone_4", "boss",
                                  "nature", ["Earthen Wrath"], IN),
    "The Echo of Zaetar":        ("undead_caster", 51, 51, 2.5, "mar_boss_zaetar", "uf_first_house_ghost", "boss",
                                  "nature", ["Moonfire of the Lost"], IN),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def wing_of(name):
    return ROSTER[name][9]


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # MARAUDON (generated by tools/build_maraudon_content.py; do not edit by hand)\n"
RULES_END = "    # END MARAUDON\n"


def write_sprite_rules():
    import re
    from tools import build_thunder_axe_fortress_content as TAF
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        assert TAF.RULES_START in s
        s = s.replace(TAF.RULES_START, block + TAF.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


def boss_kit(name):
    """Each boss's own kit: who it is, in four to six abilities. The script's mechanics come on top; no kit name
    repeats a mechanic's."""
    lvl = ROSTER[name][2]
    b = GCC.B(lvl)
    basic = ROSTER[name][8][0]
    s = ROSTER[name][7]
    K = {
        "The Shrouded Khan": [
            dmg(basic, int(b * 1.2), school="shadow"), dmg("Crystal Charge", int(b * 1.5), cooldown=4),
            dot("Black Crystal Splinter", int(b * 0.3), 4, 3, school="shadow", dispel_type="curse"),
            enrage("Last of the Maraudine Pride", int(b * 0.25))],
        "Kolk, the First Khan's Ghost": [
            dmg(basic, int(b * 1.2), school="frost"), dmg("Charge of the First Khan", int(b * 1.5), cooldown=4),
            stun("Spectral Hooves", int(b * 0.7), cooldown=6),
            debuff("Chill of the Barrow", 6, 2, {"haste": -12}, school="frost")],
        "Thessala the Thorn-Wed": [
            dmg(basic, int(b * 1.2), school="shadow"), dmg("Wedding Thorns", int(b * 1.5), cooldown=4,
                                                          school="nature"),
            dmg("Fel Bouquet", int(b * 0.6), cooldown=5, school="shadow", is_aoe=True),
            _summon("Open the Pens", "Grotto Felhound")],
        "The Sludge Tyrant": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Crushing Sludge", int(b * 1.5), cooldown=4),
            dot("Clinging Muck", int(b * 0.3), 4, 3, school="nature", dispel_type="poison"),
            buff("Thickening", 7, 2, {"armor": 20 * lvl})],
        "Ashkesh the Rot-Shaman": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Fungal Totem Strike", int(b * 1.5), cooldown=4),
            dmg("Rot Wave", int(b * 0.6), cooldown=5, school="nature", is_aoe=True),
            heal("Feed the Spores", int(b * 1.2), cooldown=8, school="nature"),
            _summon("Spore Kin", "Spore Shambler")],
        "Glimmerback": [
            dmg(basic, int(b * 1.2), school="arcane"), dmg("Shell Slam", int(b * 1.5), cooldown=4),
            dmg("Prism Flare", int(b * 0.6), cooldown=5, school="arcane", is_aoe=True),
            enrage("Glittering Rage", int(b * 0.25))],
        "Meliora, Daughter of the Falls": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Riverstone Lash", int(b * 1.5), cooldown=4,
                                                           school="nature"),
            heal("Waters of the Falls", int(b * 1.2), cooldown=8, school="nature"),
            _summon("Call the Vines", "Constrictor Vine")],
        "Meshlok the Harvester": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Reaping Lash", int(b * 1.5), cooldown=4, school="nature"),
            dmg("Thrashing Roots", int(b * 0.6), cooldown=5, school="nature", is_aoe=True),
            heal("Drink the Soil", int(b * 1.2), cooldown=8, school="nature"),
            dict(dmg("Meshlok Goes to Seed", int(b * 1.6), cooldown=99, school="nature", is_aoe=True), hp_below=0.25)],
        "Lord Vyletongue": [
            dmg(basic, int(b * 1.2), school="shadow"), dmg("Vyletongue's Lie", int(b * 1.5), cooldown=4,
                                                            school="shadow"),
            dmg("Fel Smoke", int(b * 0.6), cooldown=5, school="shadow", is_aoe=True),
            debuff("Forked Tongue", 6, 2, {"intellect": -2 * lvl}, school="shadow")],
        "Celebras the Cursed": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Entangling Roots", int(b * 1.5), cooldown=4,
                                                            school="nature"),
            dmg("Grove's Lament", int(b * 0.65), cooldown=5, school="nature", is_aoe=True),
            heal("Tranquility of the Bound", int(b * 1.2), cooldown=8, school="nature"),
            enrage("Celebras Remembers", int(b * 0.25))],
        "Maraudos, Last of the Four Khans": [
            dmg(basic, int(b * 1.2)), dmg("Ghost Charge", int(b * 1.5), cooldown=4),
            stun("Hooves of the Dead", int(b * 0.7), cooldown=6),
            debuff("Old Khan's Scorn", 6, 2, {"attack_power": -2 * lvl})],
        "Noxxion": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Acid Wave", int(b * 1.5), cooldown=4, school="nature"),
            dmg("Toxic Splash", int(b * 0.6), cooldown=5, school="nature", is_aoe=True),
            debuff("Corroded Armour", 5, 3, {"armor": -12 * lvl}, school="nature")],
        "Razorlash": [
            dmg(basic, int(b * 1.2)), dmg("Gore and Tear", int(b * 1.5), cooldown=4),
            dot("Bleeding Thorns", int(b * 0.3), 4, 3, dispel_type="bleed"),
            enrage("Bristle and Rage", int(b * 0.25))],
        "Veshka, the Blighted Daughter": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Thorned Wrath", int(b * 1.5), cooldown=4,
                                                            school="nature"),
            dot("Blighted Sap", int(b * 0.3), 4, 3, school="nature", dispel_type="poison"),
            heal("Daughter's Bloom", int(b * 1.2), cooldown=8, school="nature"),
            dict(dmg("The Garden Turns", int(b * 1.6), cooldown=99, school="nature", is_aoe=True), hp_below=0.25)],
        "The Foulspore Heart": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Fungal Crush", int(b * 1.6), cooldown=4,
                                                            school="nature"),
            dmg("Spore Cloud", int(b * 0.65), cooldown=5, school="nature", is_aoe=True),
            debuff("Clogged Lungs", 6, 2, {"haste": -15}, school="nature"),
            enrage("Rot Takes Root", int(b * 0.25))],
        "Old Sporethroat": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Belly Slam", int(b * 1.5), cooldown=4),
            dmg("Croak of Spores", int(b * 0.6), cooldown=5, school="nature", is_aoe=True),
            dot("Slimed", int(b * 0.3), 4, 3, school="nature", dispel_type="poison")],
        "Tinkerer Gizlock": [
            dmg(basic, int(b * 1.2), school="fire"), dmg("Goblin Dragon Gun", int(b * 1.5), cooldown=4,
                                                          school="fire"),
            dmg("Bomb Toss", int(b * 0.6), cooldown=5, school="fire", is_aoe=True),
            stun("Net Gun", int(b * 0.6), cooldown=6)],
        "Landslide": [
            dmg(basic, int(b * 1.2)), dmg("Boulder Throw", int(b * 1.5), cooldown=4),
            dmg("Trample the Shore", int(b * 0.65), cooldown=5, is_aoe=True),
            buff("Granite Hide", 7, 2, {"armor": 24 * lvl})],
        "Rotgrip": [
            dmg(basic, int(b * 1.2)), dmg("Tail Smash", int(b * 1.5), cooldown=4),
            dot("Gangrenous Wound", int(b * 0.3), 4, 3, school="nature", dispel_type="poison"),
            enrage("Hungry Again", int(b * 0.25))],
        "Princess Theradras": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Boulder", int(b * 1.6), cooldown=4),
            dmg("Dust Field", int(b * 0.65), cooldown=5, school="nature", is_aoe=True),
            debuff("Repulsive Gaze", 6, 2, {"haste": -15}, school="nature"),
            enrage("Mother of the Centaur", int(b * 0.25))],
        "The Echo of Zaetar": [
            dmg(basic, int(b * 1.2), school="arcane"), dmg("Grief of the Keeper", int(b * 1.5), cooldown=4,
                                                            school="nature"),
            dmg("Starfall of the Lost", int(b * 0.6), cooldown=5, school="arcane", is_aoe=True),
            heal("Cenarius's Son", int(b * 1.2), cooldown=8, school="nature")],
    }
    del s
    return K[name]


def _summon(ability, creature, count=1, max_alive=2, casts=3):
    return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": count,
                        "level_offset": -1, "max_alive": max_alive, "max_casts": casts})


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
    "The Shrouded Khan": [
        ("Shrouded Khan's Crystal Glaive", "two_hand", "of the Executioner", ("w", "polearm"), "str_physical"),
        ("Black Crystal Mantle", "shoulder", "of the Grave", ("a", "cloth"), "int_caster"),
        ("Maraudine Hide Leggings", "legs", "of the Beastmaster", ("a", "leather"), "agi_physical"),
        ("Coven-Touched Circlet", "head", "of the Swift Hand", ("a", "mail"), "spi_healer")],
    "Kolk, the First Khan's Ghost": [
        ("First Khan's Spirit Spear", "two_hand", "of the Warmonger", ("w", "polearm"), "str_physical"),
        ("Barrow-Cold Mantle", "shoulder", "of the Hierophant", ("a", "mail"), "spi_healer"),
        ("Ghost-Hide Bracers", "wrist", "of the Longbow", ("a", "leather"), "agi_physical"),
        ("Kraal-Bone Fetish", "neck", "of the Inquisitor", None, "int_caster")],
    "Thessala the Thorn-Wed": [
        ("Thorn-Wed Veil", "head", "of the Necromancer", ("a", "cloth"), "int_caster"),
        ("Pen-Keeper's Lash", "main_hand", "of the Tempest", ("w", "sword_1h"), "agi_physical"),
        ("Satyr Bride's Girdle", "waist", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Felhound-Leash Gauntlets", "hands", "of the Gladiator", ("a", "plate"), "str_physical")],
    "Meshlok the Harvester": [
        ("Harvester's Root Cord", "waist", "of the Lifebloom", ("a", "leather"), "spi_healer"),
        ("Harvest-Thorn Gloves", "hands", "of the Viper", ("a", "mail"), "agi_int_hybrid"),
        ("Meshlok's Heartwood Band", "ring", "of the Moon", None, "int_caster"),
        ("Bark-Plated Bracers", "wrist", "of the Thornhide", ("a", "leather"), "agi_physical")],
    "Lord Vyletongue": [
        ("Vyletongue's Forked Staff", "two_hand", "of the Witchfire", ("w", "staff"), "int_caster"),
        ("Grotto Satyr-Hide Boots", "feet", "of the Nightstalker", ("a", "leather"), "agi_physical"),
        ("Grotto Lord's Girdle", "waist", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Lying Silver Chain", "neck", "of the Oracle", None, "spi_healer")],
    "Celebras the Cursed": [
        ("Celebras's Broken Staff", "two_hand", "of the Lifebloom", ("w", "staff"), "spi_healer"),
        ("Grove Keeper's Hauberk", "chest", "of the Crusade", ("a", "mail"), "str_int_hybrid"),
        ("Stone-Chained Bracers", "wrist", "of the Unbroken", ("a", "plate"), "str_physical"),
        ("Cursed Centaur's Cloak", "back", "of the Quickblade", None, "agi_physical")],
    "Maraudos, Last of the Four Khans": [
        ("Fourth Khan's Lance", "two_hand", "of the Berserker", ("w", "polearm"), "str_physical"),
        ("Spectral Warpaint Hood", "head", "of the Torrent", ("a", "cloth"), "int_caster"),
        ("Ancestral Hoofguards", "feet", "of the Dawn", ("a", "mail"), "spi_healer"),
        ("Khan's Spirit Totem", "off_hand", "of the Stormcaller", ("w", "totem"), "int_caster")],
    "Noxxion": [
        ("Noxxion's Acid-Etched Band", "ring", "of the Viper", None, "agi_int_hybrid"),
        ("Slime-Coated Leggings", "legs", "of the Thornhide", ("a", "leather"), "agi_physical"),
        ("Toxic Core Wand", "ranged", "of the Pyre", ("w", "wand"), "int_caster"),
        ("Ooze-Proof Gauntlets", "hands", "of the Physician", ("a", "plate"), "spi_healer")],
    "Razorlash": [
        ("Razorlash's Thorn", "main_hand", "of the Nightstalker", ("w", "dagger"), "agi_physical"),
        ("Bramble-Guard Pauldrons", "shoulder", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Thorn-Scarred Robe", "chest", "of the Swift Hand", ("a", "cloth"), "spi_healer"),
        ("Barbed Cord", "waist", "of the Hourglass", ("a", "cloth"), "int_caster")],
    "The Sludge Tyrant": [
        ("Tyrant's Sludge Maul", "two_hand", "of the Breaker", ("w", "mace_2h"), "str_physical"),
        ("Muck-Caked Leggings", "legs", "of the Wellspring", ("a", "cloth"), "spi_healer"),
        ("Sunken Pool Ring", "ring", "of the Mind's Eye", None, "int_caster"),
        ("Slick Hide Boots", "feet", "of the Assassin", ("a", "mail"), "agi_physical")],
    "Ashkesh the Rot-Shaman": [
        ("Ashkesh's Fungal Totem", "off_hand", "of the Stormcaller", ("w", "totem"), "int_caster"),
        ("Rot-Shaman's Mantle", "shoulder", "of the Lifebloom", ("a", "mail"), "spi_healer"),
        ("Spore-Dusted Wraps", "wrist", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Rotting Feather Charm", "neck", "of the Falcon", None, "agi_int_hybrid")],
    "Veshka, the Blighted Daughter": [
        ("Veshka's Blighted Bough", "main_hand", "of the Dawn", ("w", "mace_1h"), "spi_healer"),
        ("Daughter's Bark Mantle", "shoulder", "of the Moon", ("a", "leather"), "int_caster"),
        ("Rotted Petal Gloves", "hands", "of the Tempest", ("a", "leather"), "agi_physical"),
        ("Bloomsworn Greaves", "legs", "of the Warmonger", ("a", "plate"), "str_physical")],
    "The Foulspore Heart": [
        ("Heart of Foulspore", "off_hand", "of the Grave", ("w", "tome"), "int_caster"),
        ("Sporecap Helm", "head", "of the Executioner", ("a", "plate"), "str_physical"),
        ("Rootthread Wraps", "wrist", "of the Oracle", ("a", "cloth"), "spi_healer"),
        ("Fungal Hide Jerkin", "chest", "of the Beastmaster", ("a", "leather"), "agi_physical")],
    "Old Sporethroat": [
        ("Sporethroat's Gullet Pouch", "waist", "of the Tinkerer", ("a", "mail"), "agi_int_hybrid"),
        ("Toadskin Boots", "feet", "of the Quickblade", ("a", "leather"), "agi_physical"),
        ("Mire-Soaked Cowl", "head", "of the Bloodpact", ("a", "cloth"), "int_caster"),
        ("Croaking Stone", "neck", "of the Unbroken", None, "str_physical")],
    "Tinkerer Gizlock": [
        ("Gizlock's Hypertech Buckler", "off_hand", "of the Ramparts", ("w", "shield"), "str_physical"),
        ("Overcharged Blaster", "ranged", "of the Longbow", ("w", "gun"), "agi_physical"),
        ("Tinkerer's Goggles", "head", "of the Tinkerer", ("a", "mail"), "agi_int_hybrid"),
        ("Spark-Singed Gloves", "hands", "of the Torrent", ("a", "cloth"), "int_caster")],
    "Glimmerback": [
        ("Glimmerback's Prism Shell", "off_hand", "of the Ramparts", ("w", "shield"), "str_physical"),
        ("Crystal-Studded Jerkin", "chest", "of the Marksman", ("a", "leather"), "agi_physical"),
        ("Prismatic Focus", "off_hand", "of the Pyre", ("w", "tome"), "int_caster"),
        ("Glimmering Sandals", "feet", "of the Wellspring", ("a", "cloth"), "spi_healer")],
    "Meliora, Daughter of the Falls": [
        ("Meliora's Riverstone Rod", "ranged", "of the Swift Hand", ("w", "wand"), "spi_healer"),
        ("Falls-Mist Hood", "head", "of the Tactician", ("a", "leather"), "int_caster"),
        ("Falls-Vine Legguards", "legs", "of the Executioner", ("a", "plate"), "str_physical"),
        ("Dryad's Woven Cloak", "back", "of the Nightstalker", None, "agi_physical")],
    "Landslide": [
        ("Landslide's Boulder Maul", "two_hand", "of the Warmonger", ("w", "mace_2h"), "str_physical"),
        ("Avalanche Shoulders", "shoulder", "of the Spellblade", ("a", "plate"), "str_int_hybrid"),
        ("Bedrock Band", "ring", "of the Hourglass", None, "int_caster"),
        ("Gravel-Packed Vest", "chest", "of the Lifebloom", ("a", "mail"), "spi_healer")],
    "Rotgrip": [
        ("Rotgrip's Tooth", "main_hand", "of the Tempest", ("w", "fist_weapon"), "agi_physical"),
        ("Scaled Death-Roll Belt", "waist", "of the Berserker", ("a", "plate"), "str_physical"),
        ("Lake-Soaked Leggings", "legs", "of the Stormcaller", ("a", "mail"), "int_caster"),
        ("Muddied Water Pendant", "neck", "of the Swift Hand", None, "spi_healer")],
    "Princess Theradras": [
        ("Theradras's Earthen Sceptre", "main_hand", "of the Moon", ("w", "mace_1h"), "int_caster"),
        ("Princess's Living Stone", "off_hand", "of the Sentinel", ("w", "shield"), "str_physical"),
        ("Mantle of Earth Song", "shoulder", "of the Oracle", ("a", "cloth"), "spi_healer"),
        ("Zaetar's Bloodstone Band", "ring", "of the Longbow", None, "agi_physical")],
    "The Echo of Zaetar": [
        ("Echo of the Keeper's Antlers", "head", "of the Lifebloom", ("a", "leather"), "spi_healer"),
        ("Son of Cenarius's Bow", "ranged", "of the Beastmaster", ("w", "bow"), "agi_physical"),
        ("Grieving Dryad Silk", "chest", "of the Moon", ("a", "cloth"), "int_caster"),
        ("Keeper's Oaken Girdle", "waist", "of the Crusade", ("a", "plate"), "str_int_hybrid")],
}

LORE_TEXT = {
    OR: "The Wicked Grotto is the orange side of Maraudon, and the Maraudine lived here before the satyrs came down "
        "from Mannoroc Coven and twisted it. Their old khans are laid in a barrow off the first cavern, the satyrs "
        "hold court in the middle, and at the far end is the grove where Celebras kept Zaetar's memory before the "
        "curse took him.",
    PU: "Foulspore Cavern is the purple side of Maraudon, where the water went bad. Something in the deep pools "
        "poisoned it, the spores followed the water, and now the whole wing breathes rot. One of Theradras's own "
        "daughters tends a garden in there that nobody should eat from.",
    IN: "Earth Song Falls is the heart of Maraudon: a cavern so big it has its own weather, round a lake fed by "
        "falls. Theradras, the earth princess, keeps Zaetar's body at the far end. She loved him, the centaur were "
        "their children, and the centaur killed him. She hasn't forgiven anyone since.",
    "The Shrouded Khan": "He was a Maraudine khan before the satyrs got to him. His crystals have gone black and "
                         "the horns are starting to come through. He calls on the Coven's shadow and wraps the back "
                         "of the party in it. Somebody has to stop him mid-chant.",
    "Kolk, the First Khan's Ghost": "Kolk was the first of the four khans, and he's never left the kraal where he "
                                    "held council. His ghost rides the old stampede through it again, and the cold "
                                    "of the barrow settles into whoever holds him until it's cured.",
    "Thessala the Thorn-Wed": "Thessala married herself to the thorns when the satyrs came down, and she keeps their "
                              "pens. She sets the felhounds on whoever's healing, and she hexes them to slow them "
                              "down.",
    "The Sludge Tyrant": "The Sludge Tyrant is what settled at the bottom of the sunken pool. It swallows whoever "
                         "it reaches until the party digs them out, and it washes over a whole row at a time.",
    "Ashkesh the Rot-Shaman": "Ashkesh was a Maraudine shaman who prayed to the spores when the water turned, and they "
                              "answered him. He calls his spore kin onto whoever's healing, and his rot is a "
                              "countdown nobody wants to reach the end of.",
    "Glimmerback": "Glimmerback is a crystal-shelled beast that grew fat on the shelf's crystal. While its prism "
                   "shell is up, spells cast at it come straight back, and its shards work into the back of the "
                   "party until someone cures them.",
    "Meliora, Daughter of the Falls": "Meliora is another of Theradras's daughters, and she hasn't left the falls "
                                      "since Zaetar died. She calls the vines down on whoever's healing, and her "
                                      "weeping spell slows them to a crawl.",
    "Meshlok the Harvester": "Meshlok is what grows in the Harvest Hollow when nobody stops it. It drags whoever it "
                             "catches into its roots, and its thorny bark answers every blow that lands on it.",
    "Lord Vyletongue": "Vyletongue led the satyrs down into Maraudon, and he talks the whole time he fights. He calls "
                       "the grotto's satyrs to him and wraps himself in a ward that sends spells straight back.",
    "Celebras the Cursed": "Celebras was Zaetar's son, a keeper of the grove, and the curse on this place bound him "
                           "into it in chains of stone. He holds someone in the stone until they're healed free, and "
                           "his grief weighs on whoever stands closest. Halfway through, the curse tightens.",
    "Maraudos, Last of the Four Khans": "There were four khans once, one for each clan, and Maraudos is the last of "
                                        "them still walking. On a heroic run he rides out of the barrow with the "
                                        "other three behind him, and he takes his toll from whoever's weakest.",
    "Noxxion": "Noxxion is the poison in the water, grown big enough to walk. Every so often its spawn crawl "
               "out of it, and its poison coats whoever's holding it until someone cures them.",
    "Razorlash": "Razorlash is a thorn beast the size of a cart. It drives its biggest thorns through the tank and "
                 "whoever's standing behind them, and when it bristles, every blow that lands costs blood.",
    "Veshka, the Blighted Daughter": "Veshka is one of Theradras's daughters, a dryad who tended the purple wing's "
                                     "garden before the water turned. She still tends it. She holds someone in the "
                                     "blight until they're healed free, and her rot blooms if nobody stops her.",
    "The Foulspore Heart": "The Foulspore Heart is the mass of spore at the root of it all. Its spores creep from one "
                           "fighter to the next, it bursts into shamblers as it weakens, and at the end it just "
                           "grows.",
    "Old Sporethroat": "Old Sporethroat has sat in the mire at the back of the purple wing for longer than the "
                       "spores have. On a heroic run its sticky tongue slows the healer down, and it swallows "
                       "whoever looks weakest.",
    "Tinkerer Gizlock": "Gizlock came down for the crystals and the gold and found a princess instead. He's dug in "
                        "behind his bots and his bombs, and if his big bomb goes off, the whole camp goes with it.",
    "Landslide": "Landslide is a living hillside, one of Theradras's own. It drops its whole weight on the front of "
                 "the party, and while its stone skin holds, blows that land on it come straight back.",
    "Rotgrip": "Rotgrip is the oldest thing in the lake, a crocolisk as long as a boat. It drags someone under in a "
               "death roll, and its bite rots on the tank until it's cured.",
    "Princess Theradras": "Theradras is the earth princess, mother of the centaur, and the reason Maraudon exists. "
                          "She grinds the tank under the weight of the earth, holds someone in the stone until "
                          "they're healed free, calls her shardlings up out of the floor, and at the end her grief "
                          "just keeps coming.",
    "The Echo of Zaetar": "Zaetar was Cenarius's son and Theradras's lover, and his own children, the centaur, killed "
                          "him. On a heroic run what's left of him walks out of his grave. His sorrow jumps from one fighter to the "
                          "next, and his ward sends spells straight back.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    MR.build_all()
    if MR.SKIPPED:
        bad.append(f"props with no floor: {MR.SKIPPED}")
    if set(MR.BOSSES) != set(BOSSES):
        bad.append(f"bosses on the map {sorted(MR.BOSSES)} differ from the roster {sorted(BOSSES)}")
    for n, (wing, _x, _y) in MR.BOSSES.items():
        if wing_of(n) != wing:
            bad.append(f"{n} stands in {wing} but is rostered to {wing_of(n)}")
    heroic = {n for f in MR.WINGS for (_x, _y, n) in MR.FLOOR[f]["heroic_bosses"]}
    if heroic != set(HEROIC_ONLY):
        bad.append("the maps' heroic-only bosses aren't HEROIC_ONLY")
    if MR.trash_names() ^ set(TRASH):
        bad.append(f"trash on the maps and the roster differ: {sorted(MR.trash_names() ^ set(TRASH))}")
    for f in MR.WINGS:
        if MR.FLOOR[f]["final"] != FINALS[f]:
            bad.append(f"{f}'s last boss isn't {FINALS[f]}")
        for p in MR.trash(f):
            if not 4 <= len(p) <= 5:
                bad.append(f"a pack of {len(p)} in {f}")
            for (_x, _y, c, lvl) in p:
                if wing_of(c) != f:
                    bad.append(f"{c} is in {f} but rostered to {wing_of(c)}")
                if not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                    bad.append(f"{c} placed at {lvl}, outside {ROSTER[c][1]}-{ROSTER[c][2]}")
        lo, hi = MR.LEVELS[f]
        for n, r in ROSTER.items():
            if r[9] == f and not (lo <= r[1] and r[2] <= hi):
                bad.append(f"{n} ({r[1]}-{r[2]}) sits outside {f} {lo}-{hi}")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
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
    import glob
    import re
    others = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("maraudon_boss_loot.json"):
            continue
        try:
            others.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8")))
        except Exception:                            # noqa: BLE001
            continue
    clash = sorted(set(names) & others)
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    # Kyle, 20 Dec 2026: "we have 91 specs. Have some originality": no stat line more than twice in a wing
    for f in MR.WINGS:
        lines = Counter(tuple(sorted({**(i.get("primary_stats") or {}), **(i.get("secondary_stats") or {})}))
                        for b, items in loot.items() if wing_of(b) == f for i in items
                        if not i.get("weapon_type") == "shield")
        over = [k for k, c in lines.items() if c > 2]
        if over:
            bad.append(f"{f}: a stat line on more than two pieces: {over}")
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "mar_")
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
            e["heroic_only"] = True
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    caves = enc["zones"].setdefault(PARENT, {"name": PARENT}).setdefault("caves", {})
    for f in MR.WINGS:
        wing_trash = sorted({m for p in MR.trash(f) for (_x, _y, m, _l) in p})
        order = [n for (_x, _y, n) in MR.FLOOR[f]["bosses"] + MR.FLOOR[f]["heroic_bosses"]] + \
            [n for n in ADDS if wing_of(n) == f]
        caves[f] = {"name": f, "creatures": {**{n: 4 for n in wing_trash}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update({f: list(v) for f, v in MR.LEVELS.items()})
    GCC._write(LEVELS, lv, raw)
    from tools.atlas_lore import write_lore
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for Maraudon (44-52), Desolace South's dungeon: its three wings and their heroic-only "
                      "bosses. ONE item per kill from the boss's four; item_level = boss level + 3. Each wing's last "
                      "boss has two epics in tools/epic_table.py. Hand-authored in tools/build_maraudon_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
