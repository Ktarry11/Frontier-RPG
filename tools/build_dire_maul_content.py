#!/usr/bin/env python3
"""Dire Maul (58-60): creatures, fighting kits, the wings' encounter tables, zone levels, boss loot and the Atlas lore.
Idempotent.

    PYTHONPATH=. python3 tools/build_dire_maul_content.py [--dry]

The High Wilderness's great dungeon (docs/dire_maul_brief.md; Kyle, 21 Dec 2026): three wings off one mouth and the
evening under the city, each its own run. The maps are tools/handbuilt_dire_maul.py and the fights are
combat/encounters/dire_maul.py.

Six bosses a wing and four in the evening, and one more on heroic in each. Every boss has a kit of its own on top of
its script. Bosses at x2.5, each part's last at x2.8. Packs of four and five. LOOT: one item a kill from the boss's
four, item level = the boss's level + 3, no stat line more than twice in a wing, and every trinket and relic does
something (tools/build_item_effects.py). Each part's last boss has two epics of its own (tools/epic_table.py).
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
from tools import handbuilt_dire_maul as DM  # noqa: E402

LOOT = ROOT / "data/loot/dire_maul_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
PARENT = DM.REGION
EA, WE, NO, DE = DM.EAST, DM.WEST, DM.NORTH, DM.DEEP
FINALS = {EA: "Alzzin the Wildshaper", WE: "Prince Tortheldrin", NO: "King Gordok",
          DE: "Prince Tortheldrin, the Evening Before"}
HEROIC_ONLY = ("Isalien", "Revanchion", "Majordomo Saelhir", "The Unspent Hour")
ALL = (EA, WE, NO, DE)

C, W, G, B = "humanoid_caster", "humanoid_warrior", "humanoid_rogue", "elemental_bruiser"

#: name -> (template, lo, hi, boss multiplier or None, sprite, kit shape, school, [ability names], where it lives)
TRASH = {
    "Warpwood Crusher": (B, 58, 60, None, "dm_warpwood_crusher", "bruiser", "nature",
                         ["Crushing Bough", "Uproot", "Sap Burst"], (EA,)),
    "Warpwood Tangler": (B, 58, 60, None, "dm_warpwood_tangler", "bruiser", "nature",
                         ["Lashing Branch", "Tangle", "Caged in Roots"], (EA,)),
    "Wildspawn Betrayer": (G, 58, 60, None, "dm_wildspawn_betrayer", "beast", "physical",
                           ["Barkbound Blade", "Out of the Hedge", "Ragged Cut"], (EA,)),
    "Wildspawn Hellcaller": (C, 58, 60, None, "dm_wildspawn_hellcaller", "caster", "fire",
                             ["Fel Ember", "Rain of Embers", "Smouldering Mark"], (EA,)),
    "Whip Lasher": ("beast_large", 58, 60, None, "dm_whip_lasher", "beast", "nature",
                    ["Leaf Whip", "Snapping Bloom", "Thorn Barb"], (EA,)),
    "Shen'dralar Ancient": (C, 58, 60, None, "dm_shendralar_ancient", "caster", "arcane",
                            ["Borrowed Bolt", "Hungry Light", "Drained Dry"], (WE,)),
    "Shen'dralar Wraith": ("undead_caster", 58, 60, None, "dm_shendralar_wraith", "caster", "shadow",
                           ["Cold Hand", "Wail of the Avenue", "Forgotten Name"], (WE,)),
    "Arcane Aberration": ("elemental_caster", 58, 60, None, "dm_arcane_aberration", "caster", "arcane",
                          ["Arcane Shard", "Unravel", "Raw Magic"], (WE,)),
    "Mana Remnant": ("elemental_caster", 58, 60, None, "dm_mana_remnant", "caster", "arcane",
                     ["Spark of Mana", "Flicker Out", "Static Skin"], (WE,)),
    "Gordok Brute": (W, 58, 60, None, "dm_gordok_brute", "warrior", "physical",
                     ["Club", "Big Swing", "Thick Head"], (NO,)),
    "Gordok Reaver": (W, 58, 60, None, "dm_gordok_reaver", "warrior", "physical",
                      ["Cleaver", "Chop Through", "Serving-Tray Armour"], (NO,)),
    "Gordok Mage-Lord": (C, 58, 60, None, "dm_gordok_magelord", "caster", "frost",
                         ["Two-Headed Bolt", "Both Heads Shout", "Chilled Bones"], (NO,)),
    "Gordok Mastiff": ("beast_large", 58, 60, None, "dm_gordok_mastiff", "beast", "physical",
                       ["Kennel Bite", "Pounce and Drag", "Torn Leg"], (NO,)),
    "Eventide Guard": (W, 58, 60, None, "dm_eventide_guard", "warrior", "physical",
                       ["Crescent Glaive", "Turn Them Out", "Polished Plate"], (EA, WE, NO, DE)),
    "Evening Magister": (C, 58, 60, None, "dm_evening_magister", "caster", "arcane",
                         ["Evening Bolt", "Falling Stars", "Magister's Seal"], (EA, WE, NO, DE)),
    "Lamplighter": (G, 58, 60, None, "dm_lamplighter", "beast", "fire",
                    ["Lamp-Pole", "Hot Oil", "Singed Sleeves"], (EA, WE, NO, DE)),
}
ADDS = {
    "Pimgib": ("demon_caster", 59, 59, None, "dm_pimgib", "caster", "fire", ["Pimgib's Firebolt", "Sulphur Puff",
               "Scorched Fingers"], (EA,)),
    "Pusillin's Cousin": ("demon_caster", 58, 58, None, "imp_1", "caster", "fire", ["Cousin's Firebolt", "Pocket Smoke",
                          "Hot Fingers"], (EA,)),
    "Eye of Immol'thar": ("demon_caster", 60, 60, None, "dm_eye_of_immolthar", "caster", "shadow",
                          ["Staring Ray", "Wide Awake", "Unblinking"], (WE,)),
    "Ferra": ("beast_large", 59, 59, None, "dm_ferra", "beast", "physical",
              ["Ferra's Bite", "Rush the Colonnade", "Clawed Open"], (WE,)),
    "Cho'Rush the Observer": (C, 60, 60, None, "dm_chorush", "caster", "shadow",
                              ["Observer's Bolt", "Both Heads Know Best", "Bad Advice"], (NO,)),
    "The Lady at Supper": (C, 60, 60, None, "dm_noble_lady", "caster", "arcane",
                           ["Bladed Fan", "Cutting Remark", "Snubbed"], (DE,)),
    "The General at Supper": (W, 60, 60, None, "dm_noble_general", "warrior", "physical",
                              ["Dress Sword", "Old Campaign", "Parade Armour"], (DE,)),
}
BOSSES_ROSTER = {
    "Pusillin": ("demon_caster", 58, 58, 2.5, "dm_boss_pusillin", "boss", "fire", ["Pusillin's Fireball"], (EA,)),
    "Lethtendris": (C, 59, 59, 2.5, "dm_boss_lethtendris", "boss", "shadow", ["Shadow Skein"], (EA,)),
    "Hydrospawn": ("elemental_bruiser", 59, 59, 2.5, "dm_boss_hydrospawn", "boss", "frost", ["Drowning Fist"], (EA,)),
    "Glasskeeper Naevrin": (C, 59, 59, 2.5, "dm_boss_naevrin", "boss", "arcane", ["Shard of the Pane"], (EA,)),
    "Zevrim Thornhoof": (C, 60, 60, 2.5, "dm_boss_zevrim", "boss", "shadow", ["Thornhoof's Knife"], (EA,)),
    "Alzzin the Wildshaper": (W, 60, 60, 2.8, "dm_boss_alzzin", "boss", "nature", ["Wildshaper's Claw"], (EA,)),
    "Isalien": (C, 60, 60, 2.5, "dm_boss_isalien", "boss", "arcane", ["Moonlit Bolt"], (EA,)),
    "Tendris Warpwood": (B, 58, 58, 2.5, "dm_boss_tendris", "boss", "nature", ["Warden's Fist"], (WE,)),
    "Illyanna Ravenoak": ("humanoid_ranged", 59, 59, 2.5, "dm_boss_illyanna", "boss", "physical", ["Raven Arrow"],
                          (WE,)),
    "Magister Kalendris": (C, 59, 59, 2.5, "dm_boss_kalendris", "boss", "shadow", ["Shadow Lash"], (WE,)),
    "Chamberlain Ilveran": (C, 59, 59, 2.5, "dm_boss_ilveran", "boss", "arcane", ["Rap of the Staff"], (WE,)),
    "Immol'thar": ("demon_hound", 60, 60, 2.5, "dm_boss_immolthar", "boss", "shadow", ["Ravenous Bite"], (WE,)),
    "Prince Tortheldrin": (W, 60, 60, 2.8, "dm_boss_tortheldrin", "boss", "arcane", ["Prince's Blade"], (WE,)),
    "Revanchion": ("undead_warrior", 60, 60, 2.5, "dm_boss_revanchion", "boss", "shadow", ["Shade's Reach"], (WE,)),
    "Guard Mol'dar": (W, 58, 58, 2.5, "dm_boss_moldar", "boss", "physical", ["Door Smash"], (NO,)),
    "Stomper Kreeg": (W, 58, 58, 2.5, "dm_boss_kreeg", "boss", "physical", ["Tankard to the Face"], (NO,)),
    "Guard Fengus": (W, 59, 59, 2.5, "dm_boss_fengus", "boss", "physical", ["War Horn Bash"], (NO,)),
    "Guard Slip'kik": (W, 59, 59, 2.5, "dm_boss_slipkik", "boss", "physical", ["Icy Club"], (NO,)),
    "Captain Kromcrush": (W, 60, 60, 2.5, "dm_boss_kromcrush", "boss", "physical", ["Captain's Axes"], (NO,)),
    "King Gordok": (W, 60, 60, 2.8, "dm_boss_gordok", "boss", "physical", ["The King's Mace"], (NO,)),
    "Majordomo Saelhir": (G, 60, 60, 2.5, "dm_boss_saelhir", "boss", "physical", ["Butler's Rapier"], (NO,)),
    "Captain Thalendir": (W, 60, 60, 2.5, "dm_boss_thalendir", "boss", "physical", ["Winged Glaive"], (DE,)),
    "Starwright Ilthalas": (C, 60, 60, 2.5, "dm_boss_ilthalas", "boss", "arcane", ["Little Comet"], (DE,)),
    "The Host at Supper": (W, 60, 60, 2.5, "dm_noble_host", "boss", "physical", ["Carving Knife"], (DE,)),
    "Prince Tortheldrin, the Evening Before": (W, 60, 60, 2.8, "dm_boss_young_tortheldrin", "boss", "arcane",
                                               ["Untarnished Blade"], (DE,)),
    "The Unspent Hour": ("elemental_caster", 60, 60, 2.5, "dm_boss_unspent_hour", "boss", "arcane",
                         ["Second Hand"], (DE,)),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def lives_in(name):
    return ROSTER[name][8]


def sprite(name):
    return ROSTER[name][4]


RULES_START = "    # DIRE MAUL (generated by tools/build_dire_maul_content.py; do not edit by hand)\n"
RULES_END = "    # END DIRE MAUL\n"


def write_sprite_rules():
    import re
    from tools import build_maraudon_content as MAR
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a, b = s.index(RULES_START), s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        s = s.replace(MAR.RULES_START, block + MAR.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


def _summon(ability, creature, count=1, max_alive=2, casts=3):
    return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": count,
                        "level_offset": -1, "max_alive": max_alive, "max_casts": casts})


def boss_kit(name):
    """Each boss's own kit. The script's mechanics come on top; no kit name repeats a mechanic's."""
    lvl = ROSTER[name][2]
    b = GCC.B(lvl)
    basic, s = ROSTER[name][7][0], ROSTER[name][6]

    def hit(n, x, cd, sc=None, aoe=False):
        kw = {"school": sc} if sc else {}
        return dmg(n, int(b * x), cooldown=cd, is_aoe=True, **kw) if aoe else dmg(n, int(b * x), cooldown=cd, **kw)

    def last_stand(n, x, sc=None):
        return dict(hit(n, x, 99, sc, True), hp_below=0.25)

    K = {
        "Pusillin": [
            hit("Pocketful of Sparks", .6, 5, "fire", True), dot("Lit Coat-Tails", int(b * .3), 4, 3, school="fire",
                                                                 dispel_type="magic"),
            buff("Can't Catch Me", 7, 2, {"dodge": 12})],
        "Lethtendris": [
            hit("Curse-Threaded Bolt", 1.5, 4, "shadow"), debuff("Loose Thread", 6, 2, {"intellect": -2 * lvl},
                                                               school="shadow"),
            _summon("Pimgib, Get Them", "Pimgib", casts=4)],
        "Hydrospawn": [
            hit("Broken Fountain", 1.5, 4, "frost"), hit("Rotten Water", .6, 5, "nature", True),
            buff("Murky Depths", 7, 2, {"armor": 22 * lvl})],
        "Glasskeeper Naevrin": [
            hit("Pruning Shears", 1.5, 4), dot("Splinters", int(b * .3), 4, 3, dispel_type="bleed"),
            heal("Water the Beds", int(b * 1.2), cooldown=8, school="nature"),
            hit("Falling Pane", .6, 5, "arcane", True)],
        "Zevrim Thornhoof": [
            hit("Shadow of the Hedge", 1.5, 4, "shadow"), dot("Thorn in the Side", int(b * .3), 4, 3, school="nature",
                                                              dispel_type="poison"),
            heal("Blood for the Garden", int(b * 1.2), cooldown=8, school="shadow")],
        "Alzzin the Wildshaper": [
            hit("Antler Charge", 1.6, 4), hit("The Garden Bites Back", .65, 5, "nature", True),
            debuff("Withered Limb", 6, 2, {"haste": -15}, school="nature"),
            enrage("Alzzin Forgets His Shape", int(b * .25))],
        "Isalien": [
            hit("Crescent Staff", 1.5, 4, "arcane"), heal("Moonlight Remembers", int(b * 1.2), cooldown=8,
                                                          school="arcane"),
            hit("Cold Silver Light", .6, 5, "arcane", True)],
        "Tendris Warpwood": [
            hit("Fallen Gate", 1.5, 4), hit("Shake the Avenue", .6, 5, None, True),
            heal("Drink Deep of the Stones", int(b * 1.2), cooldown=8, school="nature"),
            enrage("The Warden Wakes", int(b * .25))],
        "Illyanna Ravenoak": [
            hit("Aimed at the Throat", 1.6, 4), dot("Barbed Raven Arrow", int(b * .3), 4, 3, dispel_type="bleed"),
            stun("Pinned Cloak", int(b * .6), cooldown=6), buff("Colonnade Shadows", 7, 2, {"dodge": 12})],
        "Magister Kalendris": [
            hit("Mind Snap", 1.5, 4, "shadow"), hit("Darkened Lamps", .6, 5, "shadow", True),
            debuff("Someone Else's Thoughts", 6, 2, {"intellect": -2 * lvl}, school="shadow"),
            heal("Feed From the Pylons", int(b * 1.2), cooldown=8, school="shadow")],
        "Chamberlain Ilveran": [
            hit("Struck From the List", 1.5, 4, "arcane"), stun("Wait to Be Announced", int(b * .6), cooldown=6),
            debuff("Wrong Fork", 6, 2, {"attack_power": -2 * lvl}, school="arcane"),
            buff("Perfect Posture", 7, 2, {"armor": 20 * lvl})],
        "Immol'thar": [
            hit("Ten Thousand Years Hungry", 1.6, 4), dot("Infected Bite", int(b * .3), 4, 3, school="nature",
                                                          dispel_type="disease"),
            _summon("Eyes of Immol'thar", "Eye of Immol'thar", casts=5),
            enrage("Slipped Chain", int(b * .25))],
        "Prince Tortheldrin": [
            hit("Tarnished Cut", 1.6, 4), hit("Prince's Whirlwind", .65, 5, None, True),
            stun("Kneel", int(b * .6), cooldown=6), last_stand("What's Left of My People", 1.5, "arcane")],
        "Revanchion": [
            hit("Burning Memory", 1.5, 4, "fire"), hit("Ash of the Gallery", .6, 5, "shadow", True),
            debuff("Hollowed Out", 6, 2, {"haste": -15}, school="shadow")],
        "Guard Mol'dar": [
            hit("Mace and Hinge", 1.5, 4), stun("Slammed Shut", int(b * .6), cooldown=6),
            buff("Behind the Door", 7, 2, {"armor": 24 * lvl})],
        "Stomper Kreeg": [
            hit("Stomper's Whirl", .65, 5, None, True), hit("Barrel Roll", 1.5, 4),
            buff("One for the Road", 7, 2, {"attack_power": 2 * lvl}), enrage("Out of Ale", int(b * .25))],
        "Guard Fengus": [
            hit("Leash Lash", 1.5, 4), dot("Kennel Fever", int(b * .3), 4, 3, school="nature", dispel_type="disease"),
            _summon("Loose the Dogs", "Gordok Mastiff", casts=5), enrage("Fengus Is Cross", int(b * .25))],
        "Guard Slip'kik": [
            hit("Skidding Charge", 1.6, 4), hit("Icicle Shower", .6, 5, "frost", True),
            debuff("Cold Feet", 6, 2, {"haste": -15}, school="frost")],
        "Captain Kromcrush": [
            hit("Disciplined Chop", 1.6, 4), hit("Sweep the Rampart", .65, 5, None, True),
            debuff("Captain's Contempt", 6, 2, {"attack_power": -2 * lvl}), enrage("No Retreat", int(b * .25))],
        "King Gordok": [
            hit("King's Verdict", 1.6, 4), hit("Royal Tantrum", .65, 5, None, True),
            stun("Sat On", int(b * .6), cooldown=6), enrage("Gordok Is King", int(b * .25))],
        "Majordomo Saelhir": [
            hit("Between the Ribs", 1.6, 4), dot("Clean Cut", int(b * .3), 4, 3, dispel_type="bleed"),
            hit("Silver Service", .6, 5, None, True), buff("Never Seen to Hurry", 7, 2, {"dodge": 14})],
        "Captain Thalendir": [
            hit("Glaive and Wing", 1.6, 4), hit("Clear the Gate", .65, 5, None, True),
            buff("The Watch Holds", 7, 2, {"armor": 24 * lvl}), enrage("Last Bell", int(b * .25))],
        "Starwright Ilthalas": [
            hit("Fixed Star", 1.5, 4, "arcane"), hit("Falling Orrery", .6, 5, "arcane", True),
            debuff("Out of Step", 6, 2, {"haste": -15}, school="arcane"),
            buff("Turning Rings", 7, 2, {"armor": 20 * lvl})],
        "The Host at Supper": [
            hit("Carve the Roast", 1.6, 4), stun("A Toast", int(b * .6), cooldown=6),
            heal("Another Glass", int(b * 1.2), cooldown=8)],
        "Prince Tortheldrin, the Evening Before": [
            hit("First Lesson", 1.6, 4), hit("Prince's Guard", .65, 5, "arcane", True),
            buff("Sworn to Protect Them", 7, 2, {"armor": 22 * lvl}),
            debuff("Doubt", 6, 2, {"attack_power": -2 * lvl}, school="arcane"),
            last_stand("I Won't Become Him", 1.5, "arcane")],
        "The Unspent Hour": [
            hit("Quarter Past", 1.5, 4, "arcane"), hit("Sand in the Air", .6, 5, "arcane", True),
            debuff("Late", 6, 2, {"haste": -15}, school="arcane"), last_stand("Midnight", 1.6, "arcane")],
    }[name]
    first = dmg(basic, int(b * 1.2)) if s == "physical" else dmg(basic, int(b * 1.2), school=s)
    return [first] + K


def kit(name):
    if ROSTER[name][3]:
        return boss_kit(name)
    saved = GCC.ALL
    # the shared builder wants (template, lo, hi, mult, art, stand-in, shape, school, names)
    GCC.ALL = {n: (r[0], r[1], r[2], r[3], r[4], r[4], r[5], r[6], r[7]) for n, r in ROSTER.items()}
    try:
        return GCC.kit(name)
    finally:
        GCC.ALL = saved


S, A, I, H, SI, AI = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def a(kind):
    return ("a", kind)


def w(kind):
    return ("w", kind)


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Pusillin": [
        ("Pusillin's Stolen Trousers", "legs", "of the Skirmisher", a("leather"), A),
        ("Pocket-Warm Ember", "off_hand", "of the Pyre", w("tome"), I),
        ("Imp-Chewed Belt", "waist", "of the Restorer", a("cloth"), H),
        ("Key-Ring of the Warpwood", "ring", "of the Vanquisher", None, S)],
    "Lethtendris": [
        ("Lethtendris's Web-Frame", "off_hand", "of the Grave", w("tome"), I),
        ("Hate-Spun Slippers", "feet", "of the Grove", a("cloth"), H),
        ("Pimgib's Collar", "neck", "of the Thunderhead", None, AI),
        ("Bower-Shadow Cinch", "waist", "of the Nightstalker", a("leather"), A)],
    "Hydrospawn": [
        ("Drowned Statue's Arm", "two_hand", "of the Breaker", w("mace_2h"), S),
        ("Waterlogged Spaulders", "shoulder", "of the Tidecaller", a("mail"), I),
        ("Bracers of the Dry Fountain", "wrist", "of the Physician", a("mail"), H),
        ("Lily-Pad Buckler", "off_hand", "of the Bulwark", w("shield"), S)],
    "Glasskeeper Naevrin": [
        ("Naevrin's Long Shears", "main_hand", "of the Quickblade", w("dagger"), A),
        ("Evening Gardener's Apron", "chest", "of the Prophet", a("cloth"), H),
        ("Pane of the Whole Glasshouse", "trinket", "of the Invoker", None, I),
        ("Greenhouse Keeper's Gauntlets", "hands", "of the Stalwart", a("plate"), S)],
    "Zevrim Thornhoof": [
        ("Zevrim's Offering Knife", "main_hand", "of the Hexblade", w("dagger"), AI),
        ("Thornhoof's Cloister Hood", "head", "of the Witchfire", a("cloth"), I),
        ("Briar-Laced Handguards", "hands", "of the Lifebloom", a("leather"), H),
        ("Hedge-Prowler's Cloak", "back", "of Rending", None, A)],
    "Alzzin the Wildshaper": [
        ("Alzzin's Shed Antler", "two_hand", "of the Beastmaster", w("polearm"), A),
        ("Barkhide Breastplate", "chest", "of the Juggernaut", a("plate"), S),
        ("Wildshaper's Knotted Totem", "ranged", "of the Stormcaller", w("totem"), I),
        ("Seed of the Warpwood", "trinket", "of the Spring Tide", None, H)],
    "Isalien": [
        ("Isalien's Crescent Stave", "two_hand", "of the Moon", w("staff"), I),
        ("Moonlit Mail Leggings", "legs", "of the Prophet", a("mail"), H),
        ("Starsworn Helm", "head", "of the Templar", a("plate"), SI),
        ("Quiver-Strap of the Last Watch", "waist", "of the Sharpshooter", a("mail"), A)],
    "Tendris Warpwood": [
        ("Tendris's Broken Bough", "two_hand", "of the Lifebloom", w("staff"), H),
        ("Warden's Gate-Stone Girdle", "waist", "of the Ramparts", a("plate"), S),
        ("Rootwalker Treads", "feet", "of the Falcon", a("mail"), AI),
        ("Grey Bark Mantle", "shoulder", "of the Breach", a("leather"), I)],
    "Illyanna Ravenoak": [
        ("Ravenoak Longbow", "ranged", "of the Longbow", w("bow"), A),
        ("Colonnade Stalker's Hood", "head", "of the Skirmisher", a("mail"), A),
        ("Ferra's Harness-Buckle", "trinket", "of the Bear", None, S),
        ("Raven-Feather Wraps", "wrist", "of the Swift Hand", a("cloth"), H)],
    "Magister Kalendris": [
        ("Kalendris's Cracked Mask", "head", "of the Void", a("cloth"), I),
        ("Cloister-Dark Grips", "hands", "of the Assassin", a("leather"), A),
        ("Magister's Pylon Rod", "ranged", "of the Breach", w("wand"), I),
        ("Shaded Cloister Greaves", "feet", "of the Zealot", a("plate"), SI)],
    "Chamberlain Ilveran": [
        ("Ilveran's Guest List", "off_hand", "of the Spring Tide", w("tome"), H),
        ("Chamberlain's Silver Buttons", "ring", "of the Maelstrom", None, I),
        ("Long-Table Carving Blade", "main_hand", "of the Gladiator", w("sword_1h"), S),
        ("Usher's Soft-Soled Boots", "feet", "of the Quickblade", a("leather"), A)],
    "Immol'thar": [
        ("Eyestalk of Immol'thar", "trinket", "of the Necromancer", None, I),
        ("Broken Prison Chain", "waist", "of the Warlord", a("plate"), S),
        ("Demon-Hide Vest", "chest", "of the Nightstalker", a("leather"), A),
        ("Pylon-Lit Pendant", "neck", "of the Oracle", None, H)],
    "Prince Tortheldrin": [
        ("Tortheldrin's Tarnished Blade", "two_hand", "of the Crusade", w("sword_2h"), SI),
        ("Shen'dralar Prince's Mantle", "shoulder", "of the Archmage", a("cloth"), I),
        ("Band of Ten Thousand Years", "ring", "of the Hierophant", None, H),
        ("Prince's Riding Leathers", "legs", "of the Tempest", a("leather"), A)],
    "Revanchion": [
        ("Revanchion's Empty Gauntlets", "hands", "of the Reaver", a("plate"), S),
        ("Ash-Shroud of the Gallery", "back", "of the Undertow", None, I),
        ("Smoke-Cured Jerkin", "chest", "of the Bandit", a("mail"), A),
        ("Burned Gallery Censer", "off_hand", "of the Grove", w("tome"), H)],
    "Guard Mol'dar": [
        ("Mol'dar's Door-Hinge", "main_hand", "of the Squire", w("mace_1h"), S),
        ("Gordok Bruiser's Hide Wraps", "wrist", "of the Marksman", a("leather"), A),
        ("Yard-Dog Boots", "feet", "of the Physician", a("mail"), H),
        ("Palace Doorknob", "trinket", "of the Defender", None, S)],
    "Stomper Kreeg": [
        ("Kreeg's Mug", "trinket", "of the Tiger", None, S),
        ("Taproom Bouncer's Belt", "waist", "of the Berserker", a("mail"), S),
        ("Ale-Soaked Cowl", "head", "of the Phoenix", a("cloth"), H),
        ("Tapping Hammer", "main_hand", "of the Tinkerer", w("mace_1h"), AI)],
    "Guard Fengus": [
        ("Fengus's Bent War Horn", "ranged", "of the Longbow", w("gun"), A),
        ("Kennelmaster's Gloves", "hands", "of the Hunt", a("leather"), AI),
        ("Mastiff-Fur Shawl", "shoulder", "of the Prophet", a("cloth"), H),
        ("Spiked Dog Collar", "neck", "of the Executioner", None, S)],
    "Guard Slip'kik": [
        ("Slip'kik's Frozen Club", "main_hand", "of the Vanquisher", w("axe_1h"), S),
        ("Cellar-Frost Robe", "chest", "of Shadowfrost", a("cloth"), I),
        ("Hobnailed Ice Treads", "feet", "of the Champion", a("plate"), S),
        ("Chilblain Ring", "ring", "of the Viper", None, AI)],
    "Captain Kromcrush": [
        ("Kromcrush's Second-Best Axe", "two_hand", "of the Berserker", w("axe_2h"), S),
        ("Rampart Lookout's Leggings", "legs", "of the Longbow", a("mail"), A),
        ("Captain's Lucky Shrunken Head", "trinket", "of the Nightstalker", None, A),
        ("Officer's Looted Robe", "chest", "of the Mind's Eye", a("cloth"), I)],
    "King Gordok": [
        ("Dented Crown of the Gordok", "head", "of the Soldier", a("plate"), S),
        ("King's Curtain", "back", "of the Hourglass", None, I),
        ("Barrel-Stave Bulwark", "off_hand", "of the Ramparts", w("shield"), S),
        ("Treaty of the Gordok", "neck", "of the Lifebloom", None, H)],
    "Majordomo Saelhir": [
        ("Saelhir's Rapier", "main_hand", "of the Duelist", w("sword_1h"), A),
        ("Spotless White Gloves", "hands", "of the Sage", a("cloth"), I),
        ("Silver Serving Dome", "off_hand", "of the Physician", w("shield"), H),
        ("Under-Butler's Waistcoat", "chest", "of the Falcon", a("leather"), AI)],
    "Captain Thalendir": [
        ("Thalendir's Crescent Glaive", "two_hand", "of the Gladiator", w("polearm"), S),
        ("Eventide Watch Pauldrons", "shoulder", "of the Sentinel", a("plate"), S),
        ("Gate-Lamp Lens", "trinket", "of the Prophet", None, H),
        ("Watchman's Quiet Boots", "feet", "of the Tempest", a("leather"), A)],
    "Starwright Ilthalas": [
        ("Ilthalas's Pocket Orrery", "trinket", "of the Hourglass", None, I),
        ("Star-Pale Vestments", "chest", "of the Timekeeper", a("cloth"), I),
        ("Ring of the Fixed Star", "ring", "of the Longbow", None, A),
        ("Astronomer's Spyglass Rod", "ranged", "of the Swift Hand", w("wand"), H)],
    "The Host at Supper": [
        ("The Host's Carving Knife", "main_hand", "of the Berserker", w("sword_1h"), S),
        ("The Lady's Bladed Fan", "main_hand", "of the Assassin", w("fist_weapon"), A),
        ("The General's Dress Bracers", "wrist", "of the Crusade", a("plate"), SI),
        ("Napkin of the Unfinished Supper", "waist", "of the Undertow", a("cloth"), I)],
    "Prince Tortheldrin, the Evening Before": [
        ("Tortheldrin's Untarnished Blade", "main_hand", "of the Reaver", w("sword_1h"), S),
        ("Mantle of the Last Good Evening", "shoulder", "of the Swift Hand", a("mail"), H),
        ("Prince's Answered Question", "neck", "of the Torrent", None, I),
        ("Evening Court Leggings", "legs", "of the Quickblade", a("mail"), A)],
    "The Unspent Hour": [
        ("Second Hand of the Stopped Clock", "main_hand", "of the Tempest", w("dagger"), A),
        ("Hourglass-Sand Slippers", "feet", "of the Hourglass", a("cloth"), I),
        ("Minute-Hand Mace", "main_hand", "of the Spring Tide", w("mace_1h"), H),
        ("Clockface Guard", "off_hand", "of the Stalwart", w("shield"), S)],
}

LORE_TEXT = {
    EA: "The Warpwood Quarter was the garden of Eldre'Thalas, back when the city had gardeners. The satyrs came for "
        "the shadow that leaked out of the prison next door and twisted everything that still had roots. In a few of "
        "the glasshouses it's still the last evening before the world broke, and the beds have just been watered.",
    WE: "The Highborne who stayed in Eldre'Thalas called themselves the Shen'dralar. They caged a demon in the middle "
        "of their finest avenue and lived off its strength for ten thousand years, and when there wasn't enough to go "
        "round, their prince made sure there were fewer of them to share it. The north side of the avenue is still lit "
        "for a supper that nobody told them was cancelled.",
    NO: "The Gordok clan walked into the palace halls through a hole in the wall and never left. Whoever beats the "
        "king is the king, which has worked well enough for them so far. One hall still has its servants, and they've "
        "decided the ogres must be very important guests.",
    DE: "Under the city there's no ruin at all. Time slipped here and stayed slipped, and it's the last evening of "
        "Eldre'Thalas, with the lamps lit and supper on the table. Everyone down here has one night left and hasn't "
        "been told.",
    "Pusillin": "Pusillin stole the key to the Warpwood Quarter off a satyr and has been running from everyone who "
                "wants it back. He's all pockets, and most of what's in them is on fire. He has a lot of cousins and "
                "none of them are any braver than he is.",
    "Lethtendris": "Lethtendris came a long way to spin a web out of other people's hatred, and Dire Maul turned out "
                   "to have plenty. She weaves it into whoever's standing at the back, and she sends her imp Pimgib "
                   "after the healer whenever she drops a stitch.",
    "Hydrospawn": "The garden's channels ran dry thousands of years ago and all the water ended up in one court with "
                  "something living in it. It pulls people under and it doesn't let go until somebody makes it.",
    "Glasskeeper Naevrin": "Naevrin has kept the great glasshouse for two hundred years and she's never lost a pane. "
                           "It's still that evening for her, and you've walked mud across her floor. The glass sends "
                           "spells straight back to whoever cast them.",
    "Zevrim Thornhoof": "Zevrim is the priest of the wildspawn, and he believes a garden needs feeding. He picks "
                        "someone out for it and starts counting. He was cleverer than this once, before he spent so "
                        "long standing next to the prison wall.",
    "Alzzin the Wildshaper": "Alzzin was a druid once, and he learned every shape the garden had to teach him. He's "
                             "worn so many since then that he isn't sure which one is his. He'll try them on you one "
                             "after the other, bark first and then teeth.",
    "Isalien": "Isalien was a priestess of the moon who came to Eldre'Thalas to beg her cousins to stop what they were "
               "doing. On a heroic run the walk where she waited for an answer is lit again, and she's still waiting. "
               "Her guards tend her as long as they're standing.",
    "Tendris Warpwood": "Tendris guarded this avenue when it was a forest road, and he's still guarding it now that "
                        "it's hardly either. The Highborne bound him to the first pylon. He calls up whatever's left "
                        "of his grove, and his weight comes down harder every time.",
    "Illyanna Ravenoak": "Illyanna was the prince's huntress, and she's been hungry for a very long time. She and her "
                         "bear Ferra have shared every meal since the city closed its doors. If one of them goes down "
                         "and you leave the other standing, you'll see what they meant to each other.",
    "Magister Kalendris": "Kalendris went looking in the dark for a way to need less of the demon's strength, and what "
                          "he found there likes him. He tears at the healer's mind until somebody stops him, and his "
                          "shadow passes from one person to the next until it's lifted.",
    "Chamberlain Ilveran": "Ilveran has a supper to seat, and you aren't on his list. It's still that evening on the "
                           "north side of the avenue, and he'll put you in a chair until somebody gets you out of it. "
                           "He takes it personally when people hit him during the first course.",
    "Immol'thar": "The Shen'dralar caught Immol'thar and lived off him for ten thousand years, a sip at a time. His "
                  "eyes come loose and go hunting on their own. He knows exactly how long he's been in there, and the "
                  "pylons are finally going out.",
    "Prince Tortheldrin": "Tortheldrin kept his people alive on stolen strength, and when there wasn't enough he "
                          "started choosing who went without. He's down to a handful of them now. He'd tell you he did "
                          "it for the city, and there was a time when that was true.",
    "Revanchion": "Something burned in the west gallery a long time ago, and the people who burned with it never quite "
                  "left. On a heroic run they stand up all at once and wear the same shadow. It learns from whatever "
                  "you throw at it and throws it back.",
    "Guard Mol'dar": "Mol'dar guards the lower yard with a palace door he took off its hinges because it was the "
                     "biggest one. He shouts for the barracks as soon as he sees you, and he runs straight through "
                     "whoever's in front of him.",
    "Stomper Kreeg": "Kreeg found the palace cellars before anyone else did and he's been in charge of drinking them "
                     "ever since. He isn't guarding anything. He just doesn't like being interrupted, and he spits.",
    "Guard Fengus": "Fengus keeps the king's mastiffs, or they keep him, depending on the day. He sets them on whoever "
                    "looks softest, and if nobody stops him he blows that horn until your teeth hurt.",
    "Guard Slip'kik": "The cellar froze in the slip and never thawed, and the king put Slip'kik down there because he "
                      "was the only one who didn't complain. He's fallen over so many times that he's got good at it. "
                      "Whoever he lands on stays stuck to the floor.",
    "Captain Kromcrush": "Kromcrush is the only ogre in the palace who drills. He holds the rampart in front of the "
                         "king's hall, he hits back at everyone who hits him, and he wears down whoever holds his eye. "
                         "He'd have made a better king, and Gordok knows it.",
    "King Gordok": "Every king of the Gordok is called Gordok, and this is the latest one. He got the job by beating "
                   "the last one, and his advisor Cho'Rush helped him keep it. On a heroic run, a challenger who walks "
                   "past his guards and beats him anyway wins more than his respect.",
    "Majordomo Saelhir": "Saelhir has run this palace for four hundred years and he's never once raised his voice. On "
                         "a heroic run you'll find him in the Hall of Guests, serving dinner to nobody. He's noticed "
                         "that you were rude to his ogres.",
    "Captain Thalendir": "Thalendir has the gate tonight, and nobody's told him it's the last night there'll be one. "
                         "He's very good at his work. He takes a moment from whoever isn't ready for him, and he "
                         "spends it hitting somebody else.",
    "Starwright Ilthalas": "Ilthalas watches the sky for the palace, and he's noticed that the stars have stopped "
                           "moving. He thinks it's a fault in his instruments. If something goes badly for him he "
                           "winds the evening back a little and tries it again.",
    "The Host at Supper": "The Host, the Lady and the General have sat down together every week for three hundred "
                          "years. They'll fight the way they eat, all at once. If one of them falls and the other two "
                          "have time to notice, they'll take it very badly.",
    "Prince Tortheldrin, the Evening Before": "This is the same man you fought on the avenue, on the last good night of "
                                              "his life. He hasn't sealed the city yet, or caged anything, or chosen "
                                              "who goes without. He's worked out that you've come from later, and he "
                                              "asks you how it ends.",
    "The Unspent Hour": "Something has to be holding the evening still. On a heroic run it comes to the Stopped Room "
                        "to see who's been winding the clock, and it takes back every moment it thinks you owe it.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    DM.build_all()
    if DM.SKIPPED:
        bad.append(f"props with no floor: {DM.SKIPPED}")
    if set(DM.BOSSES) != set(BOSSES):
        bad.append(f"bosses on the maps differ from the roster: {sorted(set(DM.BOSSES) ^ set(BOSSES))}")
    for n, (f, _x, _y) in DM.BOSSES.items():
        if f not in lives_in(n):
            bad.append(f"{n} stands in {f} but is rostered to {lives_in(n)}")
    if {n for f in ALL for (_x, _y, n) in DM.PLAN[f]["heroic_bosses"]} != set(HEROIC_ONLY):
        bad.append("the maps' heroic-only bosses aren't HEROIC_ONLY")
    if DM.trash_names() ^ set(TRASH):
        bad.append(f"trash on the maps and the roster differ: {sorted(DM.trash_names() ^ set(TRASH))}")
    for f in ALL:
        if DM.PLAN[f]["final"] != FINALS[f]:
            bad.append(f"{f}'s last boss isn't {FINALS[f]}")
        for p in DM.trash(f):
            if not 4 <= len(p) <= 5:
                bad.append(f"a pack of {len(p)} in {f}")
            for (_x, _y, c, lvl) in p:
                if f not in lives_in(c) or not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                    bad.append(f"{c} at {lvl} in {f} is outside its roster line")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
    for n in BOSSES:
        mech = {m.name for m in getattr(SCRIPTED.get(n), "MECHS", []) if m.kind not in ("fixate", "adds")}
        clash = mech & {x["name"] for x in boss_kit(n)}
        if clash:
            bad.append(f"{n}'s kit shares a name with its mechanics, which silences them: {sorted(clash)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    from entities.monster import Monster
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and prior.get("ability_kit") != kit_slug(name):
            bad.append(f"{name} already exists elsewhere; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
        try:
            Monster(name, r[0], r[2])
        except Exception as e:                       # noqa: BLE001
            bad.append(f"{name} doesn't spawn: {type(e).__name__}: {e}"[:200])
    names = [i["name"] for v in loot.values() for i in v]
    bad += [f"duplicate item name: {n}" for n, c in Counter(names).items() if c > 1]
    import glob
    import re
    others = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("dire_maul_boss_loot.json"):
            continue
        others.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8")))
    clash = sorted(set(names) & others)
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    for f in ALL:
        lines = Counter(tuple(sorted({**(i.get("primary_stats") or {}), **(i.get("secondary_stats") or {})}))
                        for b, items in loot.items() if f in lives_in(b) for i in items
                        if i.get("weapon_type") != "shield")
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
    loot, rows = build_loot(POOLS, ROSTER, 3, "dm_")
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
    for f in ALL:
        packs = sorted({m for p in DM.trash(f) for (_x, _y, m, _l) in p})
        order = [n for (_x, _y, n) in DM.PLAN[f]["bosses"] + DM.PLAN[f]["heroic_bosses"]] + \
            [n for n in ADDS if f in lives_in(n)]
        caves[f] = {"name": f, "creatures": {**{n: 4 for n in packs}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update({f: list(v) for f, v in DM.LEVELS.items() if f != DM.MOUTH})
    GCC._write(LEVELS, lv, raw)
    from tools.atlas_lore import write_lore
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for Dire Maul (58-60), the High Wilderness's dungeon: its three wings, the evening under "
                      "the city, and their heroic-only bosses. ONE item per kill from the boss's four; item_level = "
                      "boss level + 3. Hand-authored in tools/build_dire_maul_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    for t in ("whole_number_gear.py", "curve_pass.py"):
        subprocess.run([sys.executable, str(ROOT / "tools" / t)], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
