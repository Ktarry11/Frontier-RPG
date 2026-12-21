#!/usr/bin/env python3
"""The Hollow Below (60, heroic only): creatures, fighting kits, the three layers' encounter tables, zone levels, boss
loot, the Atlas lore and the Unclaimed's dungeon rep. Idempotent.

    PYTHONPATH=. python3 tools/build_hollow_below_content.py [--dry]

Kyle's level 60 heroic dungeon under Desolace's Bone Fields (claude/hollow_below_brief.md, his spec of 20 Dec 2026).
Three layers of four bosses, one dungeon: the maps are tools/handbuilt_hollow_below.py and the fights are
combat/encounters/hollow_below.py (two mechanics and a heroic twist a boss, three phases for each layer's last, and no
answer repeated on a layer).

HEROIC ONLY (world/heroic.HEROIC_ONLY): everything inside is level 60 and the heroic run makes it elite, like the
sea's five dungeons. THE NUMBERS: bosses x2.6, each layer's last x3.0, packs of 4 and 5.

LOOT: four pieces a boss, item level 69 (the boss's 60 + 9), every piece its own suffix and no stat line on more than
two pieces of a layer (Kyle, 20 Dec 2026: "we have 91 specs. Have some originality bro"). Every pool covers three roles
or more. The Heart Below's four are epic, the way the sea dungeons' last bosses drop epics.

ART: each creature names its own "hb_" sprite (Kyle's HB1 sheet), with a stand-in from the game's own art until then.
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
from tools import handbuilt_hollow_below as HB  # noqa: E402

LOOT = ROOT / "data/loot/hollow_below_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
FACTIONS = ROOT / "data/factions/factions.json"
PARENT = HB.REGION
BU, DE, SA = HB.BURIAL, HB.DEPTHS, HB.SANCTUARY
FINALS = {BU: "Spiritcaller Yorga", DE: "Stonewarden Korgath", SA: "The Heart Below"}
EPIC_BOSSES = ("The Heart Below",)
LIFT = 9                              # 60 + 9 = item level 69, world/heroic.HEROIC_ONLY

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names], layer)
TRASH = {
    # the Ancient Burial Grounds
    "Bone-Kept Kodo":            ("undead_beast", 60, 60, None, "hb_bone_kept_kodo", "qg_boneknit_kodo", "beast",
                                  "physical", ["Grave Trample", "Bone Horn", "Marrow-Rot"], BU),
    "Burial Spirit-Light":       ("undead_caster", 60, 60, None, "hb_spirit_light", "cs_downward_wisp", "caster",
                                  "frost", ["Pale Flicker", "Cold Drift", "Light of the Dead"], BU),
    "Unburied Rider":            ("undead_warrior", 60, 60, None, "hb_unburied_rider", "skeleton_warrior_2", "warrior",
                                  "physical", ["Barrow Spear", "Riding Down", "Grave-Iron"], BU),
    "Grave-Singer":              ("undead_caster", 60, 60, None, "hb_grave_singer", "dc_magram_boneshaper", "caster",
                                  "shadow", ["Dirge", "Song of the Barrow", "Mourner's Hex"], BU),
    # the Hidden Depths
    "Deep Root Lasher":          ("elemental_bruiser", 60, 60, None, "hb_root_lasher", "cs_root_strangler", "bruiser",
                                  "nature", ["Root Lash", "Thrashing Roots", "Rootbound"], DE),
    "Spring-Fed Crawler":        ("beast_large", 60, 60, None, "hb_spring_crawler", "cs_underhang_crawler", "beast",
                                  "nature", ["Wet Pincer", "Spring-Slick Rush", "Mineral Sting"], DE),
    "Amberglass Stalker":        ("beast_fast", 60, 60, None, "hb_amberglass_stalker", "er_crystal_cutter", "beast",
                                  "arcane", ["Glass Claw", "Amber Pounce", "Splintered Glass"], DE),
    "Shrinekeeper Sentinel":     ("elemental_bruiser", 60, 60, None, "hb_shrinekeeper", "crystal_sentinel", "bruiser",
                                  "arcane", ["Shrine Fist", "Sentinel Sweep", "Crystal Dust"], DE),
    # the Forgotten Sanctuary
    "Sanctuary Lancer":          ("undead_warrior", 60, 60, None, "hb_sanctuary_lancer", "centaur_3", "warrior",
                                  "physical", ["Old City Lance", "Lancer's Charge", "Blackened Mail"], SA),
    "Blackened Acolyte":         ("humanoid_caster", 60, 60, None, "hb_blackened_acolyte", "dc_gelkis_mystic", "caster",
                                  "shadow", ["Black Flame", "Sickly Light", "Acolyte's Rot"], SA),
    "Blackstone Sentinel":       ("elemental_bruiser", 60, 60, None, "hb_blackstone_sentinel", "golem_stone_3",
                                  "bruiser", "physical", ["Blackstone Fist", "Toppling Swing", "Cracked Stone"], SA),
    "Throne Courtier":           ("undead_caster", 60, 60, None, "hb_throne_courtier", "centaur_2", "caster",
                                  "shadow", ["Courtly Curse", "The King's Favour", "Old Poison"], SA),
}
ADDS = {
    "Bone Kodo Calf":            ("undead_beast", 60, 60, None, "hb_bone_calf", "na_penitent_kodo", "beast",
                                  "physical", ["Calf's Butt", "Bone Rattle", "Splintered Bone"], BU),
    "Tangle Sprout":             ("elemental_caster", 60, 60, None, "hb_tangle_sprout", "cs_root_spawn", "caster",
                                  "nature", ["Sprout Lash", "Seed Spit", "Sap Rot"], DE),
    "Chain-Bound Horror":        ("demon_caster", 60, 60, None, "hb_chain_horror", "tentacle_horror_1", "caster",
                                  "shadow", ["Grasping Feeler", "Horror's Wail", "Black Ichor"], SA),
}
BOSSES_ROSTER = {
    "Gravemaw":                  ("undead_beast", 60, 60, 2.6, "hb_boss_gravemaw", "na_patchwork_kodo", "boss",
                                  "physical", ["Gravemaw's Bite"], BU),
    "The Bone Collector":        ("undead_warrior", 60, 60, 2.6, "hb_boss_bone_collector", "pl_boss_bone_colossus",
                                  "boss", "physical", ["Ossuary Slam"], BU),
    "Kharzul the Unburied":      ("undead_warrior", 60, 60, 2.6, "hb_boss_kharzul", "centaur_1", "boss", "physical",
                                  ["Warlord's Glaive"], BU),
    "Spiritcaller Yorga":        ("undead_caster", 60, 60, 3.0, "hb_boss_yorga", "dc_gelkis_earthcaller", "boss",
                                  "frost", ["Spirit Bolt"], BU),
    "The Deep Tangle":           ("elemental_bruiser", 60, 60, 2.6, "hb_boss_deep_tangle", "cs_boss_root_gnawer",
                                  "boss", "nature", ["Crushing Coil"], DE),
    "High Shaman Tharok":        ("humanoid_caster", 60, 60, 2.6, "hb_boss_tharok", "dc_maraudine_stoneshaper", "boss",
                                  "nature", ["Fouled Lightning"], DE),
    "The Crystal Devourer":      ("beast_large", 60, 60, 2.6, "hb_boss_crystal_devourer", "ms_crystal_hulk", "boss",
                                  "arcane", ["Crystal Maw"], DE),
    "Stonewarden Korgath":       ("elemental_bruiser", 60, 60, 3.0, "hb_boss_korgath", "kh_stonewarden", "boss",
                                  "physical", ["Warden's Fist"], DE),
    "King Tharaz":               ("undead_warrior", 60, 60, 2.6, "hb_boss_tharaz", "dc_magram_marauder", "boss",
                                  "shadow", ["Kingsblade"], SA),
    "The Blackened Oracle":      ("undead_caster", 60, 60, 2.6, "hb_boss_blackened_oracle", "vh_rime_oracle", "boss",
                                  "shadow", ["Black Vision"], SA),
    "The Chained Abomination":   ("demon_caster", 60, 60, 2.6, "hb_boss_chained_abomination", "dw_fused_abomination",
                                  "boss", "physical", ["Chain Lash"], SA),
    "The Heart Below":           ("elemental_caster", 60, 60, 3.0, "hb_boss_heart_below", "fz_boss_wound_heart", "boss",
                                  "shadow", ["Pulse of the Deep"], SA),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def layer_of(name):
    return ROSTER[name][9]


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE HOLLOW BELOW (generated by tools/build_hollow_below_content.py; do not edit by hand)\n"
RULES_END = "    # END THE HOLLOW BELOW\n"


def write_sprite_rules():
    import re
    from tools import build_maraudon_content as MAR
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        assert MAR.RULES_START in s
        s = s.replace(MAR.RULES_START, block + MAR.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


def B(level=60):
    """The sea dungeons' boss basic at 60 (tools/build_sea_dungeons.B)."""
    return 10 * level - 200


def boss_kit(name):
    """Each boss's own kit, four to six abilities, on top of the script's mechanics. No kit name repeats a mechanic's
    (that silences the mechanic), except the summons a fixate locks on the healer, which the kit must own."""
    b = B()
    basic = ROSTER[name][8][0]
    K = {
        "Gravemaw": [
            dmg(basic, int(b * 1.2)), dmg("Tusk Through the Ribs", int(b * 1.5), cooldown=4),
            dot("Grave Dust", int(b * 0.3), 4, 3, school="nature", dispel_type="disease"),
            enrage("Last of the Old Herd", int(b * 0.25))],
        "The Bone Collector": [
            dmg(basic, int(b * 1.2)), dmg("Rattling Sweep", int(b * 0.6), cooldown=5, is_aoe=True),
            stun("Pinned Under Bone", int(b * 0.7), cooldown=6),
            debuff("Brittle", 6, 2, {"armor": -900}, school="physical")],
        "Kharzul the Unburied": [
            dmg(basic, int(b * 1.2)), dmg("Charge of the Old Kraal", int(b * 1.5), cooldown=4),
            _summon("Riders of the Barrow", "Unburied Rider"),
            buff("Will of the Unburied", 6, 3, {"armor": 1200}, school="physical")],
        "Spiritcaller Yorga": [
            dmg(basic, int(b * 1.2), school="frost"), dmg("Grave-Cold Wind", int(b * 0.6), cooldown=5,
                                                         school="frost", is_aoe=True),
            dot("Haunting", int(b * 0.3), 4, 3, school="shadow", dispel_type="magic"),
            heal("Drink from the Well", int(b * 1.1), cooldown=8, school="frost")],
        "The Deep Tangle": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Root Quake", int(b * 0.6), cooldown=5, school="nature",
                                                          is_aoe=True),
            stun("Snared", int(b * 0.7), cooldown=6, school="nature"),
            heal("Drink the Spring", int(b * 1.0), cooldown=8, school="nature")],
        "High Shaman Tharok": [
            dmg(basic, int(b * 1.2), school="nature"), dmg("Earthshock of the Old Ways", int(b * 1.4), cooldown=4,
                                                          school="nature"),
            dmg("Spring Surge", int(b * 0.6), cooldown=5, school="frost", is_aoe=True),
            heal("Corrupted Healing Wave", int(b * 1.2), cooldown=7, school="nature")],
        "The Crystal Devourer": [
            dmg(basic, int(b * 1.2), school="arcane"), dmg("Shard Spray", int(b * 0.6), cooldown=5, school="arcane",
                                                          is_aoe=True),
            dot("Crystal Splinters", int(b * 0.3), 4, 3, school="physical"),
            enrage("Glutted on Crystal", int(b * 0.25), "arcane")],
        "Stonewarden Korgath": [
            dmg(basic, int(b * 1.2)), dmg("Lintel Smash", int(b * 1.5), cooldown=4),
            stun("Gate-Bar", int(b * 0.7), cooldown=6),
            debuff("Grinding Stone", 6, 2, {"haste": -12}, school="physical")],
        "King Tharaz": [
            dmg(basic, int(b * 1.2), school="shadow"), dmg("Royal Charge", int(b * 1.5), cooldown=4),
            _summon("The Court Rises", "Throne Courtier"),
            debuff("Kneel", 6, 2, {"attack_power": -300}, school="shadow")],
        "The Blackened Oracle": [
            dmg(basic, int(b * 1.2), school="shadow"), dmg("What She Saw", int(b * 0.6), cooldown=5, school="shadow",
                                                          is_aoe=True),
            dot("Blackglass Sight", int(b * 0.3), 4, 3, school="shadow", dispel_type="curse"),
            heal("Dark Communion", int(b * 1.0), cooldown=8, school="shadow")],
        "The Chained Abomination": [
            dmg(basic, int(b * 1.2)), dmg("Hurled Links", int(b * 0.6), cooldown=5, is_aoe=True),
            stun("Wrapped in Chain", int(b * 0.7), cooldown=6),
            enrage("Pulling at the Chains", int(b * 0.25))],
        "The Heart Below": [
            dmg(basic, int(b * 1.2), school="shadow"), dmg("Sickly Green Flare", int(b * 0.6), cooldown=5,
                                                          school="fire", is_aoe=True),
            dot("Its Whisper", int(b * 0.3), 4, 3, school="shadow", dispel_type="magic"),
            debuff("Weight of the Herd", 6, 2, {"haste": -12}, school="shadow"),
            heal("Feed on the Fallen", int(b * 1.0), cooldown=8, school="shadow")],
    }
    return K[name]


def _summon(ability, creature, count=1, max_alive=2, casts=3):
    return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": count,
                        "level_offset": 0, "max_alive": max_alive, "max_casts": casts})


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
    # ---- the Ancient Burial Grounds
    "Gravemaw": [
        ("Gravemaw's Hoof-Splitter", "two_hand", "of the Breaker", ("w", "mace_2h"), "str_physical"),
        ("Gravemould Wrappings", "chest", "of the Bloodpact", ("a", "cloth"), "spi_healer"),
        ("Herd-Hide Spaulders", "shoulder", "of the Ironfur", ("a", "leather"), "agi_physical"),
        ("Kodo-Ivory Choker", "neck", "of the Sorcerer", None, "int_caster")],
    "The Bone Collector": [
        ("Collector's Ossuary Shield", "off_hand", "of the Bulwark", ("w", "shield"), "str_physical"),
        ("Bone-Picker's Gloves", "hands", "of the Nightstalker", ("a", "leather"), "agi_physical"),
        ("Calf-Bone Wand", "ranged", "of the Grave", ("w", "wand"), "int_caster"),
        ("Pile-Stitched Sabatons", "feet", "of the Hierophant", ("a", "mail"), "spi_healer")],
    "Kharzul the Unburied": [
        ("Kharzul's Barrow Lance", "two_hand", "of the Executioner", ("w", "polearm"), "str_physical"),
        ("Unburied Warlord's Girdle", "waist", "of the Dawn", ("a", "plate"), "spi_healer"),
        ("Old Kraal Hexbinder", "main_hand", "of the Witchfire", ("w", "dagger"), "int_caster"),
        ("Rider's Barrow Cloak", "back", "of the Hunt", None, "agi_int_hybrid")],
    "Spiritcaller Yorga": [
        ("Spiritcaller's Well-Staff", "two_hand", "of the Wellspring", ("w", "staff"), "spi_healer"),
        ("Mantle of the Drifting Lights", "shoulder", "of the Stormcaller", ("a", "mail"), "int_caster"),
        ("Yorga's Bone-Bead Bracers", "wrist", "of the Tempest", ("a", "leather"), "agi_physical"),
        ("Herd-Caller's Signet", "ring", "of the Champion", None, "str_physical")],
    # ---- the Hidden Depths
    "The Deep Tangle": [
        ("Tangleroot Maul", "two_hand", "of the Warmonger", ("w", "mace_2h"), "str_physical"),
        ("Deeproot Vestment", "chest", "of the Lifebloom", ("a", "leather"), "spi_healer"),
        ("Sprout-Wound Bracers", "wrist", "of the Viper", ("a", "mail"), "agi_int_hybrid"),
        ("Root-Knot Band", "ring", "of Volcanic Fury", None, "int_caster")],
    "High Shaman Tharok": [
        ("High Shaman's Spring Totem", "ranged", "of the Restorer", ("w", "totem"), "spi_healer"),
        ("Fouled Chant Headdress", "head", "of the Mind's Eye", ("a", "mail"), "int_caster"),
        ("Shrine-Guard Legplates", "legs", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Spring-Fed Cord", "waist", "of the Quickblade", ("a", "leather"), "agi_physical")],
    "The Crystal Devourer": [
        ("Devourer's Amber Fang", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Violet Crystal Carapace", "chest", "of the Juggernaut", ("a", "plate"), "str_physical"),
        ("Glow-Fed Circlet", "head", "of the Torrent", ("a", "cloth"), "int_caster"),
        ("Amber-Shell Mitts", "hands", "of the Prophet", ("a", "cloth"), "spi_healer")],
    "Stonewarden Korgath": [
        ("Stonewarden's Gate Hammer", "main_hand", "of the Spellblade", ("w", "mace_1h"), "str_int_hybrid"),
        ("Crystal-Fused Greaves", "feet", "of the Defender", ("a", "plate"), "str_physical"),
        ("Warden-Stone Longbow", "ranged", "of the Longbow", ("w", "bow"), "agi_physical"),
        ("Pendant of the Last Gate", "neck", "of the Oracle", None, "spi_healer")],
    # ---- the Forgotten Sanctuary
    "King Tharaz": [
        ("Tharaz's Sunken Crown", "head", "of the Gladiator", ("a", "plate"), "str_physical"),
        ("Court Silks of the First City", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Royal Lancer's Leggings", "legs", "of the Sharpshooter", ("a", "mail"), "agi_physical"),
        ("Sceptre of the Forgotten King", "main_hand", "of the Dawn", ("w", "mace_1h"), "spi_healer")],
    "The Blackened Oracle": [
        ("Blackened Oracle's Veil", "head", "of the Void", ("a", "cloth"), "int_caster"),
        ("Black Mirror Buckler", "off_hand", "of the Physician", ("w", "shield"), "spi_healer"),
        ("Seer-Slayer's Wristguards", "wrist", "of the Berserker", ("a", "plate"), "str_physical"),
        ("Oracle's Blackglass Talisman", "neck", "of the Falcon", None, "agi_int_hybrid")],
    "The Chained Abomination": [
        ("Chain-Snapped Shackle Axe", "two_hand", "of the Vanquisher", ("w", "axe_2h"), "str_physical"),
        ("Links of the Abomination", "waist", "of the Carapace", ("a", "leather"), "agi_physical"),
        ("Festering-Link Handwraps", "hands", "of the Necromancer", ("a", "cloth"), "int_caster"),
        ("Horror-Hide Bindings", "feet", "of the Swift Hand", ("a", "leather"), "spi_healer")],
    "The Heart Below": [
        ("The Heart's Black Edge", "main_hand", "of Rending", ("w", "sword_1h"), "agi_physical"),
        ("Robes of the Thing Below", "chest", "of the Tactician", ("a", "cloth"), "int_caster"),
        ("Mantle of the Waking Heart", "shoulder", "of the Hierophant", ("a", "mail"), "spi_healer"),
        ("Kodo-Caller's Legplates", "legs", "of the Bastion", ("a", "plate"), "str_physical")],
}

FLAVOR = {
    "The Heart's Black Edge": "Cut from the black crystal round the Heart. It's warm, and it stays warm.",
    "Robes of the Thing Below": "Sanctuary robes from before the city went dark. The green came into the cloth later.",
    "Mantle of the Waking Heart": "The mail rings move on their own when you stand still, like something breathing.",
    "Kodo-Caller's Legplates": "Plate the old city's guards wore. The kodo came to them, and none of them went home.",
}


def build_loot(pools):
    """build_white_expanse_content.build_loot with a rarity: the Heart Below's pool is epic."""
    from tools.build_deathknell_content import HIGH
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows = {}, []
    for who, items in pools.items():
        ilvl = ROSTER[who][2] + LIFT
        rarity = "epic" if who in EPIC_BOSSES else "rare"
        built = []
        for (name, slot, suffix, typ, template) in items:
            kw = {}
            if typ and typ[0] == "a":
                kw["armor_type"] = typ[1]
            elif typ:
                kw["weapon_type"] = typ[1]
            d = HIGH.make(name, slot, suffix, ilvl, FLAVOR.get(name, ""), rarity=rarity, **kw)
            if not d.get("flavor_text"):
                d.pop("flavor_text", None)
            d["stat_template"] = template
            d["item_id"] = "hb_" + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[who] = built
    return out, rows


LORE_TEXT = {
    "The Hollow Below": "Under the oldest graves in the Bone Fields there's a way down, and it goes a lot further than "
                        "anyone in Desolace likes to say. The kodo have walked to this place to die for longer than "
                        "the centaur can remember, and the deeper you go the older it gets: burial caverns first, then "
                        "a hidden world of springs and roots, and at the bottom a city nobody knew was there.",
    BU: "The top layer is a graveyard under the graveyard. The bones of kodo are set into the walls, the old centaur "
        "buried their warlords in barrows along one long gallery, and pale blue lights drift through all of it. "
        "Something down here keeps the dead from staying down.",
    DE: "Below the tombs the cave opens into a world of its own, with a lake fed by springs, roots as thick as towers "
        "and crystal growing in violet and amber. The old centaur built shrines into it. The shrines still have "
        "keepers, and none of them are well.",
    SA: "At the bottom is a centaur city older than any clan, built better than anything the clans build now. The "
        "stone's gone black and the crystals have gone dark, and a sick green light comes up from underneath. "
        "Whatever is down there has been calling the kodo for a very long time.",
    "Gravemaw": "Gravemaw was the biggest of the old herd, and it walked here to die like the rest. It didn't stay dead. "
                "Now it guards the way in, and it treats every living thing that comes through as an intruder.",
    "The Bone Collector": "Nobody built the Bone Collector. It built itself out of every kodo it could reach, and it's "
                          "still adding to the pile. If it gets a hand on you, you're next.",
    "Kharzul the Unburied": "Kharzul was a warlord of the old kraals, and he was buried here with his riders around "
                            "him. Something woke him. He thinks you've come to rob his tomb, and nothing you say will "
                            "change his mind.",
    "Spiritcaller Yorga": "Yorga was a shaman who learned to call the spirits of dead kodo. She bound them to the well "
                          "at the top of the burial grounds to keep them safe, and over the years she stopped letting "
                          "them go.",
    "The Deep Tangle": "The Deep Tangle grew into the roots under Desolace a long time ago, and now it's hard to say "
                       "where it ends and the roots begin. It drags anything that moves into the knot.",
    "High Shaman Tharok": "Tharok kept the sacred spring for the old centaur. Whatever's under the spring got into "
                          "the water, and then into him. He still chants the old rites, but the words have changed.",
    "The Crystal Devourer": "The Crystal Devourer eats the violet and amber crystal that grows in the depths, and the "
                            "crystal grows out through its hide. It's fed on the glow so long that it's started "
                            "feeding on the living too.",
    "Stonewarden Korgath": "Korgath was made to guard the passage down to the sanctuary. The crystal in his chest and "
                           "the stones of the gate have grown into each other, and he's never once let anything "
                           "through.",
    "King Tharaz": "Tharaz was the last king of the city under the graveyard. He's still on his throne, and his court "
                   "still stands around him waiting for orders. He doesn't know his kingdom is gone, or he doesn't "
                   "care.",
    "The Blackened Oracle": "The Oracle saw what was under the sanctuary and chose to let it in. She guards its "
                            "temple now, and she'll show you what she saw if you get close enough.",
    "The Chained Abomination": "The old city chained this thing in a pit under the sanctuary and hoped that was "
                               "enough. The chains have held so far. The crystal they used to bind it has gone black.",
    "The Heart Below": "This is what the kodo hear. For thousands of years it has drawn the herds across Desolace to "
                       "lie down above it, and it ruined the city that tried to keep it buried. It's very close to "
                       "waking up.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    HB.build_all()
    if HB.SKIPPED:
        bad.append(f"props with no floor: {HB.SKIPPED}")
    if set(HB.BOSSES) != set(BOSSES):
        bad.append(f"bosses on the map {sorted(HB.BOSSES)} differ from the roster {sorted(BOSSES)}")
    for n, (layer, _x, _y) in HB.BOSSES.items():
        if layer_of(n) != layer:
            bad.append(f"{n} stands in {layer} but is rostered to {layer_of(n)}")
    if HB.trash_names() ^ set(TRASH):
        bad.append(f"trash on the maps and the roster differ: {sorted(HB.trash_names() ^ set(TRASH))}")
    for f in HB.FLOORS:
        if HB.FLOOR[f]["final"] != FINALS[f]:
            bad.append(f"{f}'s last boss isn't {FINALS[f]}")
        for p in HB.trash(f):
            if not 4 <= len(p) <= 5:
                bad.append(f"a pack of {len(p)} in {f}")
            for (_x, _y, c, lvl) in p:
                if layer_of(c) != f:
                    bad.append(f"{c} is in {f} but rostered to {layer_of(c)}")
    from world.heroic import HEROIC_ONLY
    for f in HB.FLOORS:
        if HEROIC_ONLY.get(f) != 60 + LIFT:
            bad.append(f"{f} isn't heroic only at {60 + LIFT} in world/heroic.HEROIC_ONLY")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
    # no answer repeats on a layer: one mechanic of each kind (a dispel counted by its type)
    for f in HB.FLOORS:
        seen = Counter()
        for n in BOSSES:
            if layer_of(n) != f:
                continue
            for m in getattr(SCRIPTED.get(n), "MECHS", []):
                if m.kind in ("ramp", "timer"):
                    continue
                d = m.kw.get("dispel") or m.kw.get("cure")
                seen[(m.kind, d) if m.kind in ("stack", "spread", "slow", "doom") else m.kind] += 1
        # a dispel of one type is one answer, whichever kind carries it
        by_answer = Counter()
        for k, c in seen.items():
            by_answer[("dispel", k[1]) if isinstance(k, tuple) else k] += c
        twice = [k for k, c in by_answer.items() if c > 1]
        if twice:
            bad.append(f"{f}: an answer repeats on the layer: {twice}")
    for n in BOSSES:
        cls = SCRIPTED.get(n)
        mech = {m.name for m in getattr(cls, "MECHS", []) if m.kind not in ("fixate", "adds")}
        clash = mech & {a["name"] for a in boss_kit(n)}
        if clash:
            bad.append(f"{n}'s kit shares a name with its mechanics, which silences them: {sorted(clash)}")
        for m in getattr(cls, "MECHS", []):
            if m.kind == "fixate" and m.name not in {a["name"] for a in boss_kit(n)}:
                bad.append(f"{n}: the fixate {m.name} has no summon in the kit")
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
        if p.endswith("hollow_below_boss_loot.json"):
            continue
        try:
            others.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8")))
        except Exception:                            # noqa: BLE001
            continue
    clash = sorted(set(names) & others)
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    for f in HB.FLOORS:
        lines = Counter(tuple(sorted({**(i.get("primary_stats") or {}), **(i.get("secondary_stats") or {})}))
                        for b, items in loot.items() if layer_of(b) == f for i in items
                        if not i.get("weapon_type") == "shield")
        over = [k for k, c in lines.items() if c > 2]
        if over:
            bad.append(f"{f}: a stat line on more than two pieces: {over}")
    roles = {"str_physical": "melee", "agi_physical": "agile", "int_caster": "caster", "spi_healer": "healer",
             "agi_int_hybrid": "hybrid", "str_int_hybrid": "hybrid"}
    for b, items in POOLS.items():
        if len({roles[t] for *_x, t in items}) < 3:
            bad.append(f"{b}'s pool covers fewer than three roles")
    from tools.build_tempest_quests import voice_problems
    for k, t in LORE_TEXT.items():
        bad += [f"lore {k}: {p}" for p in voice_problems(t)]
    for t in FLAVOR.values():
        bad += [f"flavour: {p}" for p in voice_problems(t)]
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {sprite(name)}")
    return bad


def write_rep():
    """The Unclaimed pay for boss kills down here too: heroic dungeons are the road past Revered."""
    raw = FACTIONS.read_text(encoding="utf-8")
    data = json.loads(raw)
    fs = data.get("factions", data)
    dr = fs["the_unclaimed"]["dungeon_rep"]
    for f in HB.FLOORS:
        if f not in dr["dungeons"]:
            dr["dungeons"].append(f)
    dr["_comment"] = ("A boss kill in Maraudon pays 75: the Maraudine took prisoners from every clan down into their "
                      "mother's caves (tools/build_maraudon_content.py). The Hollow Below pays the same, heroic only, "
                      "so it carries the Unclaimed past Revered (tools/build_hollow_below_content.py).")
    GCC._write(FACTIONS, data, raw)


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    loot, rows = build_loot(POOLS)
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
    for f in HB.FLOORS:
        layer_trash = sorted({m for p in HB.trash(f) for (_x, _y, m, _l) in p})
        order = [n for (_x, _y, n) in HB.FLOOR[f]["bosses"]] + [n for n in ADDS if layer_of(n) == f]
        caves[f] = {"name": f, "creatures": {**{n: 4 for n in layer_trash}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update({f: list(v) for f, v in HB.LEVELS.items()})
    GCC._write(LEVELS, lv, raw)
    from tools.atlas_lore import write_lore
    write_lore(LORE_TEXT)
    write_rep()
    out = {"_notes": ("Boss loot for the Hollow Below (60, heroic only), under Desolace's Bone Fields: three layers, "
                      "four bosses each. ONE item per kill from the boss's four; item_level 69 (world/heroic."
                      "HEROIC_ONLY). The Heart Below's four are epic. Hand-authored in "
                      "tools/build_hollow_below_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
