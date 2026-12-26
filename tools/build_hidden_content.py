#!/usr/bin/env python3
"""Creatures, kits, encounter tables, loot and the registry for the hidden zones. Idempotent.

    PYTHONPATH=. python3 tools/build_hidden_content.py

SPOILERS (Kyle, 14 Nov 2026: "I don't want to see as I want these to be secrets"). This file says
what lives in each hidden zone and what it drops. It does not say how to get in: the doors are
picked by tools/build_secrets.py.

Writes:
  data/world/hidden_zones.json            the registry world/hidden_zones.py reads
  data/creatures/ability_kits.json        the kits (merged)
  data/creatures/creatures.json           the creatures (merged)
  data/creatures/encounters.json          each zone's table (a layer under its region's caves,
                                          a skull zone at the top level)
  data/loot/hidden_boss_loot.json         every boss's pool: 4-5 item levels over the boss, two
                                          drops a kill, and from level 30 a one-of-a-kind epic

HOW HARD (data/balance/monster_difficulty.json): a layer's monsters are 4x health and 4.5x damage,
a skull zone's 2.5x and 2.5x, trash and bosses alike. Kits below are written at the ordinary
strength for the creature's level (KIT_CURVE, measured off the game's own kits) and the
multiplier does the rest, so the two stay separate and either can be tuned alone.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_durotar_content import make  # noqa: E402
from tools.build_return_voyage_content import merge_json  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

DATA = ROOT / "data"

#: Median first-ability damage of the game's existing kits by level band (trash, boss), measured
#: 14 Nov 2026 over creatures.json + ability_kits.json.
KIT_CURVE = {5: (32, 68), 10: (44, 97), 15: (51, 124), 20: (62, 165), 25: (87, 205),
             30: (134, 287), 35: (147, 314), 40: (162, 365), 45: (196, 385),
             # the Plaguelands (16 Nov 2026): the 52-58 dungeons' medians, held level with 45's boss
             55: (214, 390), 60: (234, 410)}


def base(level, boss=False):
    ks = sorted(KIT_CURVE)
    lo = max([k for k in ks if k <= level] or [ks[0]])
    hi = min([k for k in ks if k >= level] or [ks[-1]])
    a, b = KIT_CURVE[lo][1 if boss else 0], KIT_CURVE[hi][1 if boss else 0]
    t = 0 if hi == lo else (level - lo) / (hi - lo)
    return a + (b - a) * t


def whole(d):
    """Stats are whole numbers and bonus armour goes into the armour value (entities/item.whole_stats;
    Kyle, 10 Nov: "i asked you to remove these partial values from gear")."""
    from entities.item import whole_stats
    # Folding bonus armour into the armour value takes it out of the stat spend, so an epic is
    # checked again afterwards and lifted until what is left still clears the floor.
    for _ in range(4):
        before = json.dumps(d, sort_keys=True)
        _epic_floor(d)
        prim, sec, armor = whole_stats(d.get("primary_stats"), d.get("secondary_stats"), d.get("armor_value", 0))
        d["primary_stats"] = prim
        if sec:
            d["secondary_stats"] = sec
        else:
            d.pop("secondary_stats", None)
        if armor or "armor_value" in d:
            d["armor_value"] = armor
        if json.dumps(d, sort_keys=True) == before:
            break
    return d


def _epic_floor(d, share=0.88):
    """An epic out of a hidden zone never loses to a blue of its own level (tools/qa_epic_superiority:
    Kyle, 7 Nov, "We need to ensure that epics are better than rares"). The hand-written lines
    are lifted to at least `share` of the epic budget on every axis they have."""
    if d.get("rarity") != "epic":
        return
    import math
    sys.path.insert(0, str(ROOT / "tools"))
    from audit_item_budgets import spend, budget_for
    budget, armor, dmg = budget_for(d)
    have = spend(d)
    if budget and have and have < budget * share:
        f = budget * share / have
        for block in ("primary_stats", "secondary_stats"):
            if d.get(block):
                d[block] = {k: math.ceil(v * f) for k, v in d[block].items()}
    if armor and d.get("armor_value", 0) < armor * share:
        d["armor_value"] = math.ceil(armor * share)
    if dmg and d.get("weapon_damage_max"):
        avg = (d["weapon_damage_min"] + d["weapon_damage_max"]) / 2
        if avg < dmg * share:
            f = dmg * share / avg
            d["weapon_damage_min"] = math.ceil(d["weapon_damage_min"] * f)
            d["weapon_damage_max"] = math.ceil(d["weapon_damage_max"] * f)


def kit(level, boss, abilities):
    """abilities: (name, kind, mult, cd, school, extra). mult scales the level's basic hit;
    for a buff/debuff it is ignored. Mana is a token cost for casters."""
    b = base(level, boss)
    out = []
    for (name, kind, mult, cd, school, extra) in abilities:
        amt = 0 if kind in ("buff", "debuff") else int(round(b * mult))
        if kind == "dot":
            amt = int(round(b * mult))
        mana = 0 if (cd == 0 and not out) else (12 if school == "magic" else 0)
        e = {"name": name, "kind": kind, "amount": amt, "cooldown": cd, "mana_cost": mana, "school": school}
        e.update(extra or {})
        out.append(e)
    first = out[0]
    assert first["kind"] == "damage" and first["cooldown"] == 0, first
    first["mana_cost"] = 0
    for e in out:
        if e["kind"] in ("dot", "buff", "debuff"):
            assert "duration" in e, e
        if e["kind"] in ("buff", "debuff"):
            assert e.get("stat_mods"), e
    return out


def D(n):
    return {"duration": n}


def MODS(n, **mods):
    return {"duration": n, "stat_mods": mods}


def SELF(n, **mods):
    return {"duration": n, "stat_mods": mods, "self_only": True}


# ============================================================================== THE ZONES
# Each creature: name -> (template, level, boss, sprite, abilities)
ZONES = {}

ZONES["The Cinderwell"] = dict(
    kind="layer", parent="Ragefire Chasm", region="Orgrimmar", levels=(17, 19),
    creatures={
        "Cinderwell Zealot": ("humanoid_warrior", 17, False, "cultist_robed", [
            ("Brand", "damage", 1.0, 0, "physical", {}),
            ("Kindle the Faithful", "buff", 0, 4, "magic", SELF(3, attack_power=14)),
            ("Searing Cut", "dot", 0.35, 3, "physical", D(3))]),
        "Cinderwell Pyrecaller": ("humanoid_caster", 17, False, "fel_cultist", [
            ("Cinder Bolt", "damage", 1.0, 0, "magic", {}),
            ("Pyre Hymn", "dot", 0.4, 3, "magic", D(3)),
            ("Ash in the Eyes", "debuff", 0, 4, "magic", MODS(3, agility=-10))]),
        "Slagborn Elemental": ("elemental_bruiser", 18, False, "elemental_fire", [
            ("Slag Fist", "damage", 1.05, 0, "physical", {}),
            ("Molten Skin", "buff", 0, 5, "magic", SELF(3, armor=40)),
            ("Spatter", "damage", 1.4, 3, "magic", {})]),
        "Kiln Hound": ("demon_hound", 17, False, "felhound", [
            ("Scorch Bite", "damage", 0.95, 0, "physical", {}),
            ("Coal Breath", "dot", 0.3, 3, "magic", D(3))]),
        "Ashcaller Vorn": ("humanoid_caster", 18, True, "cult_overseer", [
            ("Word of Ash", "damage", 1.0, 0, "magic", {}),
            ("Call the Pyre", "dot", 0.45, 3, "magic", D(4)),
            ("Burn the Doubt Out", "debuff", 0, 4, "magic", MODS(3, magic_resistance=-25, intellect=-8)),
            ("Ash Ward", "buff", 0, 5, "magic", SELF(3, magic_resistance=30, armor=30)),
            ("Immolation Sermon", "damage", 1.8, 4, "magic", {})]),
        "The Furnace Heart": ("elemental_bruiser", 19, True, "elemental_fire", [
            ("Heartbeat", "damage", 1.0, 0, "magic", {}),
            ("Overflow", "damage", 1.9, 3, "magic", {}),
            ("Melt", "debuff", 0, 4, "magic", MODS(3, armor=-60)),
            ("Fed by the Faithful", "buff", 0, 6, "magic", SELF(3, attack_power=30)),
            ("Living Fire", "dot", 0.5, 3, "magic", D(4))]),
    },
    weights={"Cinderwell Zealot": 3, "Cinderwell Pyrecaller": 2, "Slagborn Elemental": 2, "Kiln Hound": 3},
    loot={
        "Ashcaller Vorn": [
            ("Vorn's Unburnt Hand", "main_hand", "of the Sorcerer", "A wand of fused bone. The cult said it never cooled.", None, "wand"),
            ("Cassock of the Inner Kiln", "chest", "of Fiery Wrath", "Stitched from robes that went into the well and came back.", "cloth", None),
            ("Tithe-Taker's Grips", "hands", "of the Tiger", "Every finger is scarred where the coins were hot.", "leather", None),
            ("Smoke-Stained Cord", "waist", "of the Eagle", "It smells of the deep vents no matter how long it's aired.", "mail", None),
        ],
        "The Furnace Heart": [
            ("Heartstone Maul", "main_hand", "of the Bear", "It's warm. It's always going to be warm.", None, "mace_2h"),
            ("Kilnplate Pauldrons", "shoulder", "of the Champion", "Hammered out over the well itself.", "plate", None),
            ("Cinder-Walker's Boots", "feet", "of the Monkey", "The soles are glass.", "leather", None),
            ("Ember of the Well", "neck", "of the Invoker", "A coal on a chain that has never gone out.", None, None),
            ("Furnace-Born Bulwark", "off_hand", None, "A shield poured, not forged.", None, "shield"),
        ],
    },
)

ZONES["The Dreaming Root"] = dict(
    kind="layer", parent="Wailing Caverns", region="Central Barrens", levels=(23, 25),
    creatures={
        "Dreamrot Lasher": ("beast_basic", 23, False, "vine_strangler", [
            ("Rotting Lash", "damage", 1.0, 0, "physical", {}),
            ("Sleep-Thorn", "debuff", 0, 4, "magic", MODS(3, agility=-12)),
            ("Strangle", "dot", 0.35, 3, "physical", D(3))]),
        "Nightmare Deviate": ("beast_fast", 23, False, "raptor", [
            ("Waking Claw", "damage", 1.0, 0, "physical", {}),
            ("Night Terror", "damage", 1.5, 3, "magic", {}),
            ("Fevered Bite", "dot", 0.3, 3, "physical", D(3))]),
        "Sleepwalking Druid": ("humanoid_caster", 24, False, "priest_hooded", [
            ("Murmured Wrath", "damage", 1.0, 0, "magic", {}),
            ("Dream-Mend", "heal", 1.6, 4, "magic", {}),
            ("Somnolence", "debuff", 0, 4, "magic", MODS(3, intellect=-10, attack_power=-12))]),
        "Vel'dran the Unwaking": ("humanoid_caster", 25, True, "treant", [
            ("Root-Wrath", "damage", 1.0, 0, "magic", {}),
            ("The Long Sleep", "debuff", 0, 4, "magic", MODS(3, agility=-20, intellect=-15)),
            ("Nightmare Bloom", "dot", 0.5, 3, "magic", D(4)),
            ("Bark of the Dreamer", "buff", 0, 5, "magic", SELF(3, armor=70)),
            ("Drink the Pool", "heal", 2.2, 5, "magic", {}),
            ("Wake Screaming", "damage", 1.9, 4, "magic", {})]),
    },
    weights={"Dreamrot Lasher": 3, "Nightmare Deviate": 3, "Sleepwalking Druid": 2},
    loot={
        "Vel'dran the Unwaking": [
            ("Staff of the Unwaking", "main_hand", "of the Prophet", "Root, knotted round a pearl that dreams.", None, "staff"),
            ("Dreamwalker Leggings", "legs", "of the Wolf", "Worn by someone who walked a long way without waking.", "leather", None),
            ("Thornbed Hauberk", "chest", "of the Hunt", "The thorns are on the inside. They don't hurt. That's worse.", "mail", None),
            ("Somnus Band", "ring", "of the Owl", "You feel rested wearing it, and you shouldn't.", None, None),
            ("Pool-Drinker's Bracers", "wrist", "of the Bear", "Stained a green that won't wash out.", "plate", None),
        ],
    },
)

ZONES["The Ossuary Below"] = dict(
    kind="layer", parent="Shadowfang Keep", region="Silverpine South", levels=(26, 28),
    creatures={
        "Ossuary Ghoul": ("undead_basic", 26, False, "ghoul", [
            ("Gnaw", "damage", 1.0, 0, "physical", {}),
            ("Grave Fever", "dot", 0.35, 3, "physical", D(3)),
            ("Frenzy of the Starved", "buff", 0, 5, "physical", SELF(3, attack_power=20))]),
        "Bonewrought Worgen": ("humanoid_warrior", 27, False, "worgen", [
            ("Rend", "damage", 1.0, 0, "physical", {}),
            ("Bone-Splitter", "damage", 1.5, 3, "physical", {}),
            ("Howl of the Kept", "debuff", 0, 4, "physical", MODS(3, armor=-30))]),
        "Whispering Shade": ("undead_caster", 26, False, "wraith_pale", [
            ("Cold Whisper", "damage", 1.0, 0, "magic", {}),
            ("What He Told Them", "debuff", 0, 4, "magic", MODS(3, intellect=-12, magic_resistance=-15)),
            ("Grief", "dot", 0.4, 3, "magic", D(3))]),
        "Gnasher, the Bone-Fed": ("beast_large", 27, True, "worg", [
            ("Crunch", "damage", 1.0, 0, "physical", {}),
            ("Marrow Hunger", "heal", 1.8, 5, "physical", {}),
            ("Hamstring Bite", "debuff", 0, 4, "physical", MODS(3, agility=-20)),
            ("Bone Shrapnel", "dot", 0.45, 3, "physical", D(3)),
            ("Gorge", "damage", 2.0, 4, "physical", {})]),
        "The Archmage's Shade": ("undead_caster", 28, True, "spectre", [
            ("Shadowbolt, Remembered", "damage", 1.0, 0, "magic", {}),
            ("The Curse He Gave the Wolves", "dot", 0.5, 3, "magic", D(4)),
            ("Unmake Ward", "debuff", 0, 4, "magic", MODS(3, magic_resistance=-35)),
            ("Not Quite Here", "buff", 0, 5, "magic", SELF(3, armor=60, magic_resistance=40)),
            ("Void Rupture", "damage", 2.0, 4, "magic", {})]),
    },
    weights={"Ossuary Ghoul": 3, "Bonewrought Worgen": 2, "Whispering Shade": 2},
    loot={
        "Gnasher, the Bone-Fed": [
            ("Marrowcrack Axe", "main_hand", "of the Tiger", "Notched where it caught on something it didn't cut.", None, "axe_1h"),
            ("Kennelmaster's Hide", "chest", "of the Monkey", "Whoever kept him here wore this. It didn't help.", "leather", None),
            ("Gnawed Greaves", "legs", "of the Champion", "Tooth-marks a finger deep.", "plate", None),
            ("Collar of the Bone-Fed", "neck", "of the Bear", "Too big for any dog.", None, None),
        ],
        "The Archmage's Shade": [
            ("Arugal's Last Lesson", "main_hand", "of the Necromancer", "A staff that still remembers the words.", None, "staff"),
            ("Mantle of the Unquiet Mage", "shoulder", "of Shadow Wrath", "Cold to the touch even in summer.", "cloth", None),
            ("Ossuary Warden's Coif", "head", "of the Eagle", "Taken off a guard who never left his post.", "mail", None),
            ("Signet of the Pale Study", "ring", "of the Sorcerer", "Engraved on the inside: 'for my children'.", None, None),
            ("Grave-Cold Cuffs", "wrist", "of the Physician", "They keep a wound from bleeding. They keep a lot of things.", "leather", None),
        ],
    },
)

ZONES["The Lightless Reach"] = dict(
    kind="layer", parent="Blackfathom Deeps", region="Ashenvale West", levels=(29, 31),
    creatures={
        "Reach Myrmidon": ("humanoid_warrior", 29, False, "naga_myrmidon", [
            ("Trident Thrust", "damage", 1.0, 0, "physical", {}),
            ("Coil and Strike", "damage", 1.5, 3, "physical", {}),
            ("Scaled Guard", "buff", 0, 5, "physical", SELF(3, armor=50))]),
        "Lightless Lurker": ("aquatic_basic", 30, False, "tide_lurker", [
            ("Grasp", "damage", 1.0, 0, "physical", {}),
            ("Drag Under", "debuff", 0, 4, "physical", MODS(3, agility=-15, armor=-25)),
            ("Brine Rot", "dot", 0.35, 3, "magic", D(3))]),
        "Twilight Drowner": ("humanoid_caster", 30, False, "twilight_cultist", [
            ("Drowning Word", "damage", 1.0, 0, "magic", {}),
            ("Lungs Full of Water", "dot", 0.45, 3, "magic", D(3)),
            ("Hymn to the Old Ones", "heal", 1.5, 4, "magic", {})]),
        "Ul'gotha, Mother of the Deep": ("aquatic_basic", 31, True, "tentacle_horror", [
            ("Crushing Coil", "damage", 1.0, 0, "physical", {}),
            ("Pull Into the Dark", "debuff", 0, 4, "magic", MODS(3, agility=-25, armor=-50)),
            ("Ink of the Abyss", "dot", 0.5, 3, "magic", D(4)),
            ("Hardened Mantle", "buff", 0, 5, "physical", SELF(3, armor=90)),
            ("Brood-Call", "damage", 1.7, 4, "magic", {}),
            ("Tidal Crush", "damage", 2.1, 5, "physical", {})]),
    },
    weights={"Reach Myrmidon": 3, "Lightless Lurker": 2, "Twilight Drowner": 2},
    loot={
        "Ul'gotha, Mother of the Deep": [
            ("Ul'gotha's Unblinking Eye", "neck", "of the Void", "It closes when you sleep. Only then.", None, None, "epic"),
            ("Tidecrush Trident", "main_hand", "of the Vanquisher", "Pulled from the mother's mantle, still wet.", None, "polearm"),
            ("Robes of the Lightless Choir", "chest", "of the Invoker", "The drowned sang in these.", "cloth", None),
            ("Deepcoil Spaulders", "shoulder", "of the Hunt", "Shell, ground smooth by water that never saw light.", "mail", None),
            ("Lurker-Skin Gloves", "hands", "of the Assassin", "Cold, slick, and they never slip.", "leather", None),
        ],
    },
)

ZONES["The Blood Pits"] = dict(
    kind="layer", parent="Gurbashi Arena", region="Eastern Kingdoms - Stranglethorn", levels=(38, 40),
    creatures={
        "Pit-Bound Gladiator": ("humanoid_warrior", 38, False, "troll_axe", [
            ("Pit Strike", "damage", 1.0, 0, "physical", {}),
            ("Crowd-Pleaser", "damage", 1.6, 3, "physical", {}),
            ("Blood Up", "buff", 0, 5, "physical", SELF(3, attack_power=40))]),
        "Blood Ravager": ("beast_fast", 38, False, "raptor", [
            ("Rake", "damage", 1.0, 0, "physical", {}),
            ("Disembowel", "dot", 0.4, 3, "physical", D(3)),
            ("Pack Leap", "damage", 1.4, 3, "physical", {})]),
        "Pit Bloodcaller": ("humanoid_caster", 39, False, "troll_witchdoctor", [
            ("Blood Hex", "damage", 1.0, 0, "magic", {}),
            ("Feed the Pit", "heal", 1.4, 4, "magic", {}),
            ("Bleeding Mark", "debuff", 0, 4, "magic", MODS(3, armor=-50, magic_resistance=-20))]),
        "Ja'kesh the Unchained": ("humanoid_warrior", 39, True, "troll_axe", [
            ("Chainbreaker", "damage", 1.0, 0, "physical", {}),
            ("Swing the Shackles", "damage", 1.8, 3, "physical", {}),
            ("Unbowed", "buff", 0, 5, "physical", SELF(3, armor=80, attack_power=30)),
            ("Bloodletting", "dot", 0.5, 3, "physical", D(4)),
            ("Last Man Standing", "heal", 2.0, 6, "physical", {})]),
        "Skrell, Mother of Ravagers": ("beast_large", 40, True, "raptor", [
            ("Mother's Jaws", "damage", 1.0, 0, "physical", {}),
            ("Shred", "dot", 0.5, 3, "physical", D(4)),
            ("Brood Shriek", "debuff", 0, 4, "physical", MODS(3, agility=-30, attack_power=-25)),
            ("Pounce From the Dark", "damage", 2.1, 4, "physical", {}),
            ("Thick Hide", "buff", 0, 5, "physical", SELF(3, armor=90))]),
    },
    weights={"Pit-Bound Gladiator": 3, "Blood Ravager": 3, "Pit Bloodcaller": 2},
    loot={
        "Ja'kesh the Unchained": [
            ("The Broken Chain", "main_hand", "of the Gladiator", "He wore it for forty years and then he didn't.", None, "fist_weapon", "epic"),
            ("Pitfighter's Harness", "chest", "of the Tiger", "Older than the arena above.", "leather", None),
            ("Shacklebreaker Gauntlets", "hands", "of the Juggernaut", "One link still dangles from each wrist.", "plate", None),
            ("Crowd-Roar Band", "ring", "of the Vanquisher", "You can almost hear them.", None, None),
            ("Bloodcaller's Loincloth", "legs", "of the Prophet", "Dyed the colour of the pit floor.", "cloth", None),
        ],
        "Skrell, Mother of Ravagers": [
            ("Skrell's Last Clutch", "neck", "of the Beast", "Three eggs on a cord. They never hatched.", None, None, "epic"),
            ("Ravager-Bone Glaive", "main_hand", "of the Vanquisher", "Her own spine, sharpened.", None, "polearm"),
            ("Mothershell Mantle", "shoulder", "of the Defender", "Plates from her back, and they turn steel.", "mail", None),
            ("Den-Stalker Treads", "feet", "of the Assassin", "You walk softer in them. So did she.", "leather", None),
            ("Pit-Priest's Wraps", "wrist", "of the Invoker", "Wound tight against the heat of the blood-fires.", "cloth", None),
        ],
    },
)

ZONES["The Unwritten Stacks"] = dict(
    kind="layer", parent="The Deep Bloom", region="The Crystalline Underdark", levels=(40, 42),
    creatures={
        "Unbound Folio": ("elemental_caster", 40, False, "elemental_arcane", [
            ("Papercut Gale", "damage", 1.0, 0, "magic", {}),
            ("Overwritten", "debuff", 0, 4, "magic", MODS(3, intellect=-20)),
            ("Ink Bleed", "dot", 0.35, 3, "magic", D(3))]),
        "Stack-Grown Reader": ("beast_large", 41, False, "lattice_grown", [
            ("Shelf-Slam", "damage", 1.0, 0, "physical", {}),
            ("Bound Spine", "buff", 0, 5, "physical", SELF(3, armor=60)),
            ("Spore Bookmark", "dot", 0.35, 3, "magic", D(3))]),
        "Spore Archivist": ("humanoid_caster", 41, False, "spore_cap", [
            ("Catalogue", "damage", 1.0, 0, "magic", {}),
            ("Reshelve", "heal", 1.5, 4, "magic", {}),
            ("Silence in the Stacks", "debuff", 0, 4, "magic", MODS(3, magic_resistance=-30))]),
        "The First Draft": ("elemental_caster", 42, True, "archmage_robed", [
            ("Rewrite", "damage", 1.0, 0, "magic", {}),
            ("Strike the Line", "damage", 2.0, 4, "magic", {}),
            ("Edit for Length", "debuff", 0, 4, "magic", MODS(3, intellect=-25, agility=-20)),
            ("Revised Edition", "heal", 2.0, 5, "magic", {}),
            ("Footnotes", "dot", 0.5, 3, "magic", D(4)),
            ("Hardback", "buff", 0, 6, "magic", SELF(3, armor=80, magic_resistance=60))]),
        "Marginalia": ("undead_caster", 41, True, "wisp", [
            ("Scribble", "damage", 1.0, 0, "magic", {}),
            ("Crossed Out", "debuff", 0, 4, "magic", MODS(3, attack_power=-30, intellect=-20)),
            ("Annotate", "dot", 0.5, 3, "magic", D(4)),
            ("Ibid.", "damage", 1.8, 4, "magic", {})]),
    },
    weights={"Unbound Folio": 3, "Stack-Grown Reader": 2, "Spore Archivist": 2},
    loot={
        "Marginalia": [
            ("Quill of Marginalia", "off_hand", "of the Sorcerer", "It writes on its own if you let it.", None, "tome", "epic"),
            ("Annotated Mantle", "shoulder", "of the Owl", "Notes in a hand nobody recognises cover every inch.", "cloth", None),
            ("Scribe's Fingerless Gloves", "hands", "of the Falcon", "Inkstains that move when you aren't looking.", "leather", None),
            ("Margin-Ruled Bracers", "wrist", "of the Defender", "Straight lines, ruled into steel.", "plate", None),
        ],
        "The First Draft": [
            ("The Unedited Word", "main_hand", "of the Invoker", "A staff of pressed fungus-paper, and whatever it says, it means.", None, "staff", "epic"),
            ("Bound Volume Breastplate", "chest", "of the Champion", "Pages hammered flat into plate. Some of them are still legible.", "plate", None),
            ("Archivist's Spore-Hood", "head", "of the Physician", "Grows back if you cut it.", "mail", None),
            ("Errata Loop", "ring", "of the Assassin", "Corrected. Then corrected again.", None, None),
            ("Stackwalker's Slippers", "feet", "of the Wellspring", "Made for long nights between the shelves.", "cloth", None),
        ],
    },
)


# ============================================================================ SKULL ZONES
def _skull_table(zone, open_w, subs):
    """An encounter table for an open map: the open ground and each named part of it."""
    def f(_table):
        return {"open_zone": {"name": zone, "creatures": open_w},
                "subzones": {k: {"name": k, "creatures": v} for k, v in subs.items()}}
    return f


ZONES["The Saltgrave"] = dict(
    kind="skull", parent="Arathi East", levels=(38, 41),
    creatures={
        "Brine-Wight": ("undead_warrior", 39, False, "revenant", [
            ("Barrow Blade", "damage", 1.0, 0, "physical", {}),
            ("Grave-Salt", "debuff", 0, 4, "magic", MODS(3, armor=-40)),
            ("Old Oath", "buff", 0, 5, "physical", SELF(3, armor=50))]),
        "Drowned Barrow-Thane": ("undead_warrior", 40, False, "drowned_sailor", [
            ("Thane's Axe", "damage", 1.05, 0, "physical", {}),
            ("Cleave the Line", "damage", 1.5, 3, "physical", {}),
            ("Waterlogged Grip", "dot", 0.35, 3, "physical", D(3))]),
        "Barrow Lantern": ("undead_caster", 39, False, "wisp", [
            ("Corpse-Light", "damage", 1.0, 0, "magic", {}),
            ("Lead Astray", "debuff", 0, 4, "magic", MODS(3, agility=-18, intellect=-12)),
            ("Cold Flame", "dot", 0.4, 3, "magic", D(3))]),
        "Saltgrave Crab": ("beast_large", 38, False, "crab_giant", [
            ("Crush", "damage", 1.0, 0, "physical", {}),
            ("Shell Up", "buff", 0, 5, "physical", SELF(3, armor=70))]),
        "Gravegull": ("beast_fast", 38, False, "vulture", [
            ("Peck", "damage", 0.9, 0, "physical", {}),
            ("Eye-Raker", "debuff", 0, 4, "physical", MODS(3, agility=-14)),
            ("Carrion Dive", "damage", 1.4, 3, "physical", {})]),
        "The Brine King": ("undead_warrior", 41, True, "revenant", [
            ("Crown of Salt", "damage", 1.0, 0, "physical", {}),
            ("Call the Barrow-Host", "buff", 0, 5, "magic", SELF(3, attack_power=50, armor=60)),
            ("Tide of the Dead", "damage", 1.8, 3, "magic", {}),
            ("King's Grief", "debuff", 0, 4, "magic", MODS(3, attack_power=-35, intellect=-25)),
            ("Brine-Rot", "dot", 0.5, 3, "magic", D(4))]),
    },
    encounters=_skull_table("The Saltgrave", {"Saltgrave Crab": 3, "Gravegull": 2}, {
        "The Landing Bar": {"Saltgrave Crab": 3, "Gravegull": 2},
        "The West Barrow": {"Brine-Wight": 3, "Barrow Lantern": 2, "Gravegull": 1},
        "The East Barrow": {"Brine-Wight": 2, "Drowned Barrow-Thane": 2, "Barrow Lantern": 1},
        "The Middle Bar": {"Saltgrave Crab": 2, "Gravegull": 2, "Brine-Wight": 1, "Gullmother Shrike": 0},
        "The King's Barrow": {"Drowned Barrow-Thane": 3, "Brine-Wight": 2, "Barrow Lantern": 2, "The Brine King": 0}}),
    weights={},
    loot={
        "The Brine King": [
            ("Crown of the Drowned Thane", "head", "of the Champion", "Salt-crusted gold. It still fits somebody.", "plate", None, "epic"),
            ("Barrow-King's Bane", "main_hand", "of the Vanquisher", "Buried with him so nobody else could have it.", None, "sword_2h"),
            ("Saltgrave Shroud", "back", "of the Eagle", "Grey wool, and never dry.", None, None),
            ("Lantern-Keeper's Wraps", "wrist", "of the Invoker", "Warm, which is the strangest thing about them.", "cloth", None),
            ("Tidewalker's Treads", "feet", "of the Monkey", "Sand runs out of them forever.", "leather", None),
        ],
    },
)

ZONES["The Glasswaste"] = dict(
    kind="skull", parent="Durotar", levels=(15, 18),
    creatures={
        "Glassback Basilisk": ("beast_large", 16, False, "basilisk", [
            ("Glass Bite", "damage", 1.0, 0, "physical", {}),
            ("Crystal Gaze", "debuff", 0, 4, "magic", MODS(3, agility=-10, armor=-20)),
            ("Shard-Hide", "buff", 0, 5, "physical", SELF(3, armor=40))]),
        "Kiln-Walker": ("elemental_bruiser", 17, False, "elemental_fire", [
            ("Furnace Fist", "damage", 1.05, 0, "magic", {}),
            ("Scald", "dot", 0.4, 3, "magic", D(3)),
            ("Heat Haze", "debuff", 0, 4, "magic", MODS(3, intellect=-8))]),
        "Glasswing Wasp": ("vermin_swarm", 15, False, "wasp", [
            ("Sting", "damage", 0.9, 0, "physical", {}),
            ("Burning Venom", "dot", 0.35, 3, "magic", D(3))]),
        "Ash Hyena": ("beast_fast", 15, False, "hyena", [
            ("Snap", "damage", 0.95, 0, "physical", {}),
            ("Cackle", "debuff", 0, 4, "physical", MODS(3, attack_power=-8)),
            ("Hamstring", "damage", 1.3, 3, "physical", {})]),
        "Old Blister": ("beast_large", 18, True, "basilisk", [
            ("Molten Jaws", "damage", 1.0, 0, "physical", {}),
            ("Glassing Stare", "debuff", 0, 4, "magic", MODS(3, agility=-20, armor=-40)),
            ("Blister Burst", "dot", 0.5, 3, "magic", D(4)),
            ("Fused Hide", "buff", 0, 5, "physical", SELF(3, armor=60)),
            ("Spit Glass", "damage", 1.8, 4, "physical", {})]),
    },
    encounters=_skull_table("The Glasswaste", {"Ash Hyena": 3, "Glasswing Wasp": 2}, {
        "The Scorched Mouth": {"Ash Hyena": 3, "Glasswing Wasp": 2, "Cindermaw": 0},
        "The Shard Fields": {"Glassback Basilisk": 3, "Glasswing Wasp": 2, "Ash Hyena": 1},
        "The Kiln Rise": {"Kiln-Walker": 3, "Glassback Basilisk": 1, "Glasswing Wasp": 1},
        "Blister's Hollow": {"Glassback Basilisk": 2, "Kiln-Walker": 2, "Old Blister": 0}}),
    weights={},
    loot={
        "Old Blister": [
            ("Blister's Fused Fang", "main_hand", "of the Tiger", "Half tooth, half glass. Sharper than either.", None, "dagger"),
            ("Glasswalker's Jerkin", "chest", "of the Monkey", "Basilisk hide that turns a blade.", "leather", None),
            ("Kiln-Fired Gauntlets", "hands", "of the Bear", "Hammered out on a hot stone in the canyon.", "plate", None),
            ("Shard of the Glasswaste", "neck", "of the Sorcerer", "It holds the heat of a fire nobody lit.", None, None),
            ("Ashfoot's Hauberk", "chest", "of the Hunt", "Durek's old mail, from before he stopped going out.", "mail", None),
        ],
    },
)

ZONES["The Weeping Pines"] = dict(
    kind="skull", parent="The Sepulcher", levels=(17, 20),
    creatures={
        "Weeping Worgen": ("humanoid_warrior", 18, False, "worgen", [
            ("Grieving Claw", "damage", 1.0, 0, "physical", {}),
            ("Howl at Nothing", "buff", 0, 5, "physical", SELF(3, attack_power=18)),
            ("Tear", "dot", 0.35, 3, "physical", D(3))]),
        "Mere Wraith": ("undead_caster", 19, False, "wraith_pale", [
            ("Drowned Touch", "damage", 1.0, 0, "magic", {}),
            ("What the Water Remembers", "debuff", 0, 4, "magic", MODS(3, intellect=-10, magic_resistance=-15)),
            ("Mere-Chill", "dot", 0.4, 3, "magic", D(3))]),
        "Gloom Spider": ("beast_fast", 17, False, "spider", [
            ("Bite", "damage", 0.95, 0, "physical", {}),
            ("Webbed", "debuff", 0, 4, "physical", MODS(3, agility=-12)),
            ("Gloom Venom", "dot", 0.35, 3, "magic", D(3))]),
        "Rotbark Treant": ("beast_large", 19, False, "treant", [
            ("Rotten Branch", "damage", 1.05, 0, "physical", {}),
            ("Barkskin", "buff", 0, 5, "physical", SELF(3, armor=50)),
            ("Spore Burst", "dot", 0.35, 3, "magic", D(3))]),
        "The Widow of the Mere": ("undead_caster", 20, True, "banshee", [
            ("Keening", "damage", 1.0, 0, "magic", {}),
            ("She Calls Your Name", "debuff", 0, 4, "magic", MODS(3, intellect=-20, agility=-15)),
            ("Black Water", "dot", 0.5, 3, "magic", D(4)),
            ("Veil of Fog", "buff", 0, 5, "magic", SELF(3, armor=50, magic_resistance=50)),
            ("Wail", "damage", 1.9, 4, "magic", {})]),
    },
    encounters=_skull_table("The Weeping Pines", {"Gloom Spider": 3, "Weeping Worgen": 2}, {
        "The Fogbound Track": {"Gloom Spider": 3, "Weeping Worgen": 2},
        "The Hanging Wood": {"Gloom Spider": 3, "Rotbark Treant": 2},
        "The Weeping Mere": {"Mere Wraith": 3, "Weeping Worgen": 2, "The Widow of the Mere": 0},
        "The Stillwater Shrine": {"Mere Wraith": 2, "Weeping Worgen": 2},
        "The Drowned Copse": {"Rotbark Treant": 3, "Mere Wraith": 1, "Old Hollowbark": 0}}),
    weights={},
    loot={
        "The Widow of the Mere": [
            ("Veil of the Weeping Widow", "head", "of the Owl", "Black lace, soaked through and never dripping.", "cloth", None),
            ("Mere-Drowned Longbow", "ranged", "of the Hunt", "Strung with something that isn't gut.", None, "bow"),
            ("Mourning Band", "ring", "of the Physician", "Inside it says 'until the water's still'.", None, None),
            ("Pinewalker's Leggings", "legs", "of the Wolf", "They make no noise at all.", "leather", None),
            ("Stillwater Girdle", "waist", "of the Champion", "Rusted, and stronger for it.", "plate", None),
        ],
    },
)


# ================================================================ THE TANGLEWOOD AND ITS ROOT
ZONES["The Tanglewood Shoals"] = dict(
    kind="skull", parent="Echo Isles", levels=(14, 17),
    creatures={
        "Mangrove Snapper": ("beast_large", 15, False, "crocolisk", [
            ("Snap", "damage", 1.0, 0, "physical", {}),
            ("Death Roll", "damage", 1.5, 3, "physical", {}),
            ("Thick Scales", "buff", 0, 5, "physical", SELF(3, armor=40))]),
        "Shoal Stalker": ("beast_fast", 15, False, "panther", [
            ("Rake", "damage", 1.0, 0, "physical", {}),
            ("Pounce", "damage", 1.4, 3, "physical", {}),
            ("Bleeding Claws", "dot", 0.3, 3, "physical", D(3))]),
        "Tangle Lurker": ("beast_basic", 16, False, "vine_strangler", [
            ("Lash", "damage", 1.0, 0, "physical", {}),
            ("Root Snare", "debuff", 0, 4, "physical", MODS(3, agility=-10)),
            ("Sap Burn", "dot", 0.35, 3, "magic", D(3))]),
        "Rootbound Guardian": ("beast_large", 16, False, "treant", [
            ("Branch Slam", "damage", 1.05, 0, "physical", {}),
            ("Bark Up", "buff", 0, 5, "physical", SELF(3, armor=45)),
            ("Spore Puff", "debuff", 0, 4, "magic", MODS(3, intellect=-8))]),
        "Glimmerwing Darter": ("vermin_swarm", 14, False, "sprite_darter", [
            ("Glimmer Bolt", "damage", 0.9, 0, "magic", {}),
            ("Dazzle", "debuff", 0, 4, "magic", MODS(3, agility=-8, intellect=-6))]),
        "Grandfather Mangrove": ("beast_large", 17, True, "treant", [
            ("Old Wood", "damage", 1.0, 0, "physical", {}),
            ("Drown the Roots", "dot", 0.5, 3, "magic", D(4)),
            ("Strangling Vines", "debuff", 0, 4, "physical", MODS(3, agility=-18, armor=-30)),
            ("Ironbark", "buff", 0, 5, "physical", SELF(3, armor=70)),
            ("Fall of a Great Bough", "damage", 1.9, 4, "physical", {})]),
        "Old Snag-Jaw": ("beast_large", 16, True, "crocolisk", [
            ("Snag", "damage", 1.0, 0, "physical", {}),
            ("Pull Under", "debuff", 0, 4, "physical", MODS(3, agility=-14)),
            ("Gnash", "dot", 0.45, 3, "physical", D(3)),
            ("Lunge", "damage", 1.7, 4, "physical", {})]),
    },
    encounters=_skull_table("The Tanglewood Shoals", {"Mangrove Snapper": 2, "Glimmerwing Darter": 2}, {
        "The Mangrove Landing": {"Mangrove Snapper": 3, "Glimmerwing Darter": 2, "Old Snag-Jaw": 0},
        "The Rootward Isle": {"Rootbound Guardian": 3, "Tangle Lurker": 2, "Shoal Stalker": 1, "Grandfather Mangrove": 0},
        "The West Tangle": {"Tangle Lurker": 3, "Shoal Stalker": 2},
        "The East Tangle": {"Shoal Stalker": 3, "Glimmerwing Darter": 2},
        "The Northern Shoals": {"Mangrove Snapper": 2, "Rootbound Guardian": 2, "Glimmerwing Darter": 1}}),
    weights={},
    loot={
        "Grandfather Mangrove": [
            ("Mangrove-Heart Staff", "main_hand", "of the Prophet", "A living branch. It still puts out leaves in spring.", None, "staff"),
            ("Barkweave Jerkin", "chest", "of the Monkey", "Grown, not stitched.", "leather", None),
            ("Shoalwalker Boots", "feet", "of the Bear", "They grip wet roots like they were made for it.", "mail", None),
            ("Seed of the Old Wood", "neck", "of the Owl", "It's warm, and it's growing. Slowly.", None, None),
        ],
        "Old Snag-Jaw": [
            ("Snag-Tooth Dagger", "main_hand", "of the Tiger", "One of his teeth. He has plenty more.", None, "dagger"),
            ("Crocscale Bracers", "wrist", "of the Champion", "Tough enough to turn a bite.", "mail", None),
            ("Swamp-Lurker's Cord", "waist", "of the Eagle", "Smells of the shallows forever.", "cloth", None),
        ],
    },
)

ZONES["The World-Root Hollow"] = dict(
    kind="frontier", frontier_type="deep", parent="The Tanglewood Shoals", region="The Tanglewood Shoals",
    levels=(18, 20),
    creatures={
        "Hollow Rootling": ("beast_basic", 18, False, "sapling_thorn", [
            ("Thorn Jab", "damage", 1.0, 0, "physical", {}),
            ("Sap Spit", "dot", 0.35, 3, "magic", D(3)),
            ("Root Down", "buff", 0, 5, "physical", SELF(3, armor=40))]),
        "Sapdrunk Bat": ("beast_fast", 18, False, "bat", [
            ("Bite", "damage", 0.95, 0, "physical", {}),
            ("Amber Shriek", "debuff", 0, 4, "magic", MODS(3, intellect=-10, agility=-8)),
            ("Drain", "heal", 1.2, 4, "physical", {})]),
        "Heartwood Spider": ("beast_fast", 19, False, "spider", [
            ("Fang", "damage", 1.0, 0, "physical", {}),
            ("Amber Web", "debuff", 0, 4, "physical", MODS(3, agility=-16)),
            ("Sapvenom", "dot", 0.4, 3, "magic", D(3))]),
        "Lost Rootspeaker": ("humanoid_caster", 19, False, "troll_witchdoctor", [
            ("Root-Hex", "damage", 1.0, 0, "magic", {}),
            ("The Tree Answers", "heal", 1.5, 4, "magic", {}),
            ("Thorn Ward", "buff", 0, 5, "magic", SELF(3, armor=40, magic_resistance=30)),
            ("Grasping Roots", "debuff", 0, 4, "magic", MODS(3, agility=-14))]),
        "Gnarl the Unburied": ("beast_large", 19, True, "treant", [
            ("Gnarled Fist", "damage", 1.0, 0, "physical", {}),
            ("Unburied", "heal", 1.8, 5, "physical", {}),
            ("Splinter Storm", "dot", 0.45, 3, "physical", D(3)),
            ("Bark Shell", "buff", 0, 5, "physical", SELF(3, armor=60))]),
        "Amberheart, the Sap-Mother": ("elemental_caster", 20, True, "elemental_earth", [
            ("Amber Lance", "damage", 1.0, 0, "magic", {}),
            ("Entomb in Amber", "debuff", 0, 4, "magic", MODS(3, agility=-25, armor=-40)),
            ("Sapflood", "dot", 0.5, 3, "magic", D(4)),
            ("Harden", "buff", 0, 5, "magic", SELF(3, armor=70, magic_resistance=50)),
            ("Mother's Tears", "heal", 2.0, 5, "magic", {}),
            ("Burst of Sap", "damage", 1.9, 4, "magic", {})]),
        "The Root-Father": ("beast_large", 21, True, "treant", [
            ("Root of the World", "damage", 1.0, 0, "physical", {}),
            ("The Tree Wakes", "buff", 0, 5, "physical", SELF(3, attack_power=40, armor=80)),
            ("Crushing Roots", "damage", 2.1, 4, "physical", {}),
            ("Strangle", "dot", 0.55, 3, "physical", D(4)),
            ("Old as the Isles", "debuff", 0, 4, "magic", MODS(3, attack_power=-30, intellect=-25, agility=-20)),
            ("Drink the Deep Water", "heal", 2.2, 6, "magic", {})]),
    },
    weights={"Hollow Rootling": 3, "Sapdrunk Bat": 2, "Heartwood Spider": 2, "Lost Rootspeaker": 2},
    loot={
        "Gnarl the Unburied": [
            ("Gnarlwood Bludgeon", "main_hand", "of the Bear", "Pulled out of him. He didn't miss it.", None, "mace_2h", "epic"),
            ("Unburied Mantle", "shoulder", "of the Wolf", "Moss grows on it even in a bag.", "leather", None),
            ("Rootknot Ring", "ring", "of the Physician", "A ring of living root. It tightens when you're hurt.", None, None),
        ],
        "Amberheart, the Sap-Mother": [
            ("Tear of the Sap-Mother", "neck", "of the Invoker", "A drop of amber with a flower in it that hasn't grown anywhere for ten thousand years.", None, None, "epic"),
            ("Amber-Sealed Aegis", "off_hand", None, "A shield with a beetle in it the size of your hand. It's still alive.", None, "shield", "epic"),
            ("Sapweave Robes", "chest", "of the Sorcerer", "Sticky. Worth it.", "cloth", None),
            ("Amberplate Greaves", "legs", "of the Champion", "Plate set in amber, and the amber doesn't crack.", "plate", None),
            ("Heartwood Grips", "hands", "of the Assassin", "Carved from the inside of the tree.", "leather", None),
        ],
        "The Root-Father": [
            ("World-Root", "main_hand", "of the Invoker", "A staff cut from the root of the oldest tree in the world. It cut back.", None, "staff", "epic"),
            ("Root-Father's Reach", "main_hand", "of the Vanquisher", "A spear of root as hard as iron and twice as patient.", None, "polearm", "epic"),
            ("Bark of the First Tree", "chest", "of the Defender", "Armour that grows back.", "plate", None, "epic"),
            ("Crown of Living Wood", "head", "of the Prophet", "Small white flowers open on it at dawn.", "cloth", None),
            ("Treewalker's Hauberk", "chest", "of the Hunt", "Rings of bark, linked like mail.", "mail", None),
            ("Hollow-Stalker Leggings", "legs", "of the Monkey", "You don't make a sound in them.", "leather", None),
        ],
    },
)

ZONES["The Drowned Idols"] = dict(
    kind="skull", parent="Northern Stranglethorn", levels=(33, 36),
    creatures={
        "Idol-Drowned Troll": ("undead_warrior", 34, False, "zombie", [
            ("Waterlogged Axe", "damage", 1.0, 0, "physical", {}),
            ("Dead God's Hymn", "buff", 0, 5, "magic", SELF(3, attack_power=30)),
            ("Silt in the Lungs", "dot", 0.35, 3, "physical", D(3))]),
        "Drowned Hexer": ("undead_caster", 35, False, "troll_witchdoctor", [
            ("Hex of the Deep", "damage", 1.0, 0, "magic", {}),
            ("Curse of the Old Gods", "debuff", 0, 4, "magic", MODS(3, magic_resistance=-25, intellect=-15)),
            ("Mend the Dead", "heal", 1.5, 4, "magic", {})]),
        "Lagoon Crocolisk": ("beast_large", 33, False, "crocolisk", [
            ("Jaws", "damage", 1.0, 0, "physical", {}),
            ("Death Roll", "damage", 1.5, 3, "physical", {}),
            ("Mud Hide", "buff", 0, 5, "physical", SELF(3, armor=50))]),
        "Jade Serpent": ("beast_fast", 34, False, "serpent", [
            ("Fang", "damage", 1.0, 0, "physical", {}),
            ("Jade Venom", "dot", 0.4, 3, "magic", D(3)),
            ("Hypnotic Sway", "debuff", 0, 4, "magic", MODS(3, agility=-16))]),
        "Mire Gorilla": ("beast_large", 35, False, "gorilla", [
            ("Pound", "damage", 1.05, 0, "physical", {}),
            ("Chest Beat", "buff", 0, 5, "physical", SELF(3, attack_power=35)),
            ("Hurl Mud", "debuff", 0, 4, "physical", MODS(3, agility=-14))]),
        "Idol-Keeper Zun'jal": ("undead_caster", 36, True, "troll_witchdoctor", [
            ("Word of the Drowned God", "damage", 1.0, 0, "magic", {}),
            ("The God Looks At You", "debuff", 0, 4, "magic", MODS(3, intellect=-25, armor=-50)),
            ("Tide of Hexes", "dot", 0.5, 3, "magic", D(4)),
            ("Idol's Ward", "buff", 0, 5, "magic", SELF(3, armor=60, magic_resistance=60)),
            ("Offering", "heal", 2.0, 5, "magic", {}),
            ("Wrath of the Forgotten", "damage", 1.9, 4, "magic", {})]),
        "Mother Mire": ("beast_large", 35, True, "gorilla", [
            ("Crushing Grip", "damage", 1.0, 0, "physical", {}),
            ("Protect the Young", "buff", 0, 5, "physical", SELF(3, armor=60, attack_power=30)),
            ("Ground Slam", "damage", 1.8, 4, "physical", {}),
            ("Roar", "debuff", 0, 4, "physical", MODS(3, attack_power=-25))]),
    },
    encounters=_skull_table("The Drowned Idols", {"Lagoon Crocolisk": 3, "Jade Serpent": 2}, {
        "The Idol Landing": {"Lagoon Crocolisk": 3, "Jade Serpent": 2},
        "The Western Idols": {"Idol-Drowned Troll": 3, "Drowned Hexer": 2, "Mire Gorilla": 1},
        "The Eastern Idols": {"Idol-Drowned Troll": 2, "Drowned Hexer": 2, "Jade Serpent": 1},
        "The Sunken Altar": {"Drowned Hexer": 2, "Idol-Drowned Troll": 2, "Lagoon Crocolisk": 1},
        "The Jade Isles": {"Mire Gorilla": 3, "Jade Serpent": 2, "Mother Mire": 0},
        "The Last God's Isle": {"Drowned Hexer": 3, "Idol-Drowned Troll": 2, "Idol-Keeper Zun'jal": 0}}),
    weights={},
    loot={
        "Idol-Keeper Zun'jal": [
            ("Eye of the Drowned God", "neck", "of the Void", "A jade eye on a cord of hair. It blinks.", None, None, "epic"),
            ("Zun'jal's Hexing Rod", "main_hand", "of the Necromancer", "Carved from an idol's finger.", None, "wand"),
            ("Waterlogged Ritual Robes", "chest", "of the Prophet", "They never dry, and they never rot.", "cloth", None),
            ("Idol-Breaker's Pauldrons", "shoulder", "of the Champion", "Hammered from the bronze of a drowned god.", "plate", None),
            ("Lagoon-Stalker's Boots", "feet", "of the Assassin", "Silent on wet stone.", "leather", None),
        ],
        "Mother Mire": [
            ("Mire-Mother's Knuckles", "main_hand", "of the Tiger", "Big enough for her. They'll do for you.", None, "fist_weapon"),
            ("Silverback Mantle", "shoulder", "of the Beast", "Grey fur over hard hide.", "mail", None),
            ("Mudslick Gloves", "hands", "of the Eagle", "You'll never drop anything again.", "cloth", None),
        ],
    },
)

ZONES["The Buried Caravan"] = dict(
    kind="skull", parent="Northern Tanaris", levels=(44, 47),
    creatures={
        "Dune Revenant": ("undead_warrior", 45, False, "revenant", [
            ("Sand-Scoured Blade", "damage", 1.0, 0, "physical", {}),
            ("Still Owed", "debuff", 0, 4, "magic", MODS(3, armor=-50)),
            ("Grit Storm", "dot", 0.35, 3, "physical", D(3))]),
        "Sandscour Scorpid": ("beast_large", 44, False, "scorpion", [
            ("Pincer", "damage", 1.0, 0, "physical", {}),
            ("Sting", "dot", 0.4, 3, "magic", D(3)),
            ("Carapace", "buff", 0, 5, "physical", SELF(3, armor=60))]),
        "Caravan Ghoul": ("undead_basic", 45, False, "ghoul", [
            ("Claw", "damage", 1.0, 0, "physical", {}),
            ("Hunger of the Lost", "buff", 0, 5, "physical", SELF(3, attack_power=35)),
            ("Rot", "dot", 0.35, 3, "physical", D(3))]),
        "Sandstone Colossus": ("elemental_bruiser", 46, False, "mountain_giant_sandstone", [
            ("Boulder Fist", "damage", 1.1, 0, "physical", {}),
            ("Quake", "damage", 1.5, 4, "physical", {}),
            ("Stone Skin", "buff", 0, 5, "physical", SELF(3, armor=90))]),
        "The Last Caravan Master": ("undead_warrior", 47, True, "revenant", [
            ("Ledger Blade", "damage", 1.0, 0, "physical", {}),
            ("Call the Teamsters", "buff", 0, 5, "magic", SELF(3, attack_power=60, armor=60)),
            ("Buried Alive", "debuff", 0, 4, "magic", MODS(3, agility=-30, armor=-60)),
            ("Sandstorm", "dot", 0.55, 3, "physical", D(4)),
            ("Collect the Debt", "damage", 2.0, 4, "physical", {})]),
        "Old Stinger": ("beast_large", 46, True, "scorpion", [
            ("Great Pincer", "damage", 1.0, 0, "physical", {}),
            ("Paralysing Sting", "debuff", 0, 4, "magic", MODS(3, agility=-30)),
            ("Venom Pool", "dot", 0.5, 3, "magic", D(4)),
            ("Old Shell", "buff", 0, 5, "physical", SELF(3, armor=80))]),
    },
    encounters=_skull_table("The Buried Caravan", {"Sandscour Scorpid": 3, "Dune Revenant": 1}, {
        "The Last Dune": {"Sandscour Scorpid": 3, "Caravan Ghoul": 1},
        "The Wagon Graves": {"Caravan Ghoul": 3, "Dune Revenant": 2, "Old Stinger": 0},
        "The Drowned Market": {"Dune Revenant": 3, "Caravan Ghoul": 2},
        "The Buried Gate": {"Sandstone Colossus": 2, "Dune Revenant": 2, "Sandscour Scorpid": 1},
        "The Caravan Master's Rest": {"Dune Revenant": 3, "Sandstone Colossus": 1, "The Last Caravan Master": 0}}),
    weights={},
    loot={
        "The Last Caravan Master": [
            ("The Master's Ledger", "off_hand", "of the Sorcerer", "Every debt ever owed this caravan, in a hand that never shook.", None, "tome", "epic"),
            ("Caravan-Breaker", "main_hand", "of the Gladiator", "A wagon axle, sharpened. He wasn't picky.", None, "axe_2h", "epic"),
            ("Dune-Buried Breastplate", "chest", "of the Defender", "Sand pours out of it for a week.", "plate", None),
            ("Teamster's Duster", "chest", "of the Hunt", "Sun-faded, sand-scoured, still waterproof.", "mail", None),
            ("Silk of the Lost Market", "legs", "of the Invoker", "The finest thing the caravan carried.", "cloth", None),
        ],
        "Old Stinger": [
            ("Stinger's Barb", "main_hand", "of the Assassin", "Still wet at the tip. Don't lick it.", None, "dagger"),
            ("Chitin Pauldrons", "shoulder", "of the Juggernaut", "Plates off the oldest scorpid in the desert.", "plate", None),
            ("Sand-Shed Wraps", "wrist", "of the Owl", "Light as a moult.", "cloth", None),
        ],
    },
)


# ======================================================================= THE FOURTH WAVE
def _creature(t, lvl, boss, sprite, *ab):
    return (t, lvl, boss, sprite, list(ab))


DMG = lambda n, m=1.0, cd=0, sch="physical": (n, "damage", m, cd, sch, {})  # noqa: E731
DOT = lambda n, m=0.4, cd=3, sch="magic", d=3: (n, "dot", m, cd, sch, D(d))  # noqa: E731
DEB = lambda n, cd=4, sch="magic", **mods: (n, "debuff", 0, cd, sch, MODS(3, **mods))  # noqa: E731
BUF = lambda n, cd=5, sch="physical", **mods: (n, "buff", 0, cd, sch, SELF(3, **mods))  # noqa: E731
HEAL = lambda n, m=1.5, cd=4, sch="magic": (n, "heal", m, cd, sch, {})  # noqa: E731

ZONES["The Sunken Kraal"] = dict(
    kind="skull", parent="Central Barrens", levels=(19, 22),
    creatures={
        "Kraal Bonewalker": _creature("undead_warrior", 20, False, "zombie", DMG("Bone Tusk"), DOT("Grave Rot", 0.35, sch="physical"), BUF("Thorn-Bound", armor=40)),
        "Sinkhole Quillboar": _creature("humanoid_warrior", 20, False, "quilboar", DMG("Spear Thrust"), DMG("Charge", 1.5, 3), DEB("Quill Spray", sch="physical", armor=-25)),
        "Kraal Thornspeaker": _creature("humanoid_caster", 21, False, "quilboar_geomancer", DMG("Thorn Bolt", sch="magic"), HEAL("Thorn Blessing"), DEB("Bramble Curse", agility=-12)),
        "Pit Hyena": _creature("beast_fast", 19, False, "hyena", DMG("Bite", 0.95), DOT("Infected Bite", 0.3, sch="physical")),
        "The Thorn-Mother's Echo": _creature("undead_caster", 22, True, "spectre",
            DMG("Thorn-Song", sch="magic"), DEB("Bind in Brambles", agility=-20, armor=-30), DOT("Bleeding Thorns", 0.5, d=4),
            BUF("Ghost of the Kraal", sch="magic", armor=50, magic_resistance=40), DMG("Call the Pit", 1.9, 4, "magic")),
        "Gutripper": _creature("beast_large", 21, True, "boar", DMG("Gore"), DOT("Ripping Tusks", 0.5, sch="physical"), BUF("Rage", attack_power=30), DMG("Trample", 1.7, 4)),
    },
    encounters=_skull_table("The Sunken Kraal", {"Pit Hyena": 3, "Sinkhole Quillboar": 1}, {
        "The Sinkhole Floor": {"Pit Hyena": 3, "Sinkhole Quillboar": 2},
        "The Thornwalls": {"Sinkhole Quillboar": 3, "Kraal Thornspeaker": 2, "Gutripper": 0},
        "The Bone Pens": {"Kraal Bonewalker": 3, "Pit Hyena": 2},
        "The Drowned Shrine-Pool": {"Kraal Thornspeaker": 2, "Kraal Bonewalker": 2, "Sinkhole Quillboar": 1},
        "The Thorn-Mother's Seat": {"Kraal Bonewalker": 3, "Kraal Thornspeaker": 2, "The Thorn-Mother's Echo": 0}}),
    weights={},
    loot={
        "The Thorn-Mother's Echo": [
            ("Thorn-Mother's Last Word", "main_hand", "of the Prophet", "A thorn staff that still flowers when it's angry.", None, "staff"),
            ("Kraal-Queen's Mantle", "shoulder", "of the Monkey", "Quills, every one of them sharp.", "leather", None),
            ("Sinkhole Greaves", "legs", "of the Champion", "Stained red by the pit.", "plate", None),
            ("Echo of the Kraal", "neck", "of the Sorcerer", "You can hear the drums in it.", None, None),
        ],
        "Gutripper": [
            ("Gutripper Tusk", "main_hand", "of the Tiger", "Still sharp. Still warm.", None, "dagger"),
            ("Boarhide Hauberk", "chest", "of the Hunt", "Bristles on the outside, for the look of it.", "mail", None),
            ("Pit-Fighter's Wraps", "wrist", "of the Eagle", "They've seen a lot of fights.", "cloth", None),
        ],
    },
)

ZONES["The Moonless Glade"] = dict(
    kind="skull", parent="Ashenvale West", levels=(26, 29),
    creatures={
        "Moonless Satyr": _creature("humanoid_rogue", 27, False, "satyr", DMG("Dark Claw"), DOT("Shadowstalk", 0.4), DEB("Cruel Laugh", attack_power=-18)),
        "Shade of the Sentinel": _creature("undead_warrior", 27, False, "nightelf_sentinel", DMG("Glaive", 1.0), DMG("Moonless Strike", 1.5, 3, "magic"), BUF("Old Vigil", armor=45)),
        "Gloomwisp": _creature("undead_caster", 26, False, "wisp", DMG("Cold Light", sch="magic"), DEB("Lost Way", agility=-14, intellect=-10), DOT("Fade", 0.35)),
        "Withered Furbolg": _creature("humanoid_warrior", 28, False, "furbolg", DMG("Maul"), BUF("Fury of the Lost", attack_power=25), DOT("Festering Claw", 0.35, sch="physical")),
        "The Unlit Priestess": _creature("undead_caster", 29, True, "banshee",
            DMG("Prayer Unanswered", sch="magic"), DEB("Eclipse", intellect=-25, magic_resistance=-40), DOT("Starless Night", 0.5, d=4),
            HEAL("Elune Does Not Hear", 2.0, 5), BUF("Veil of Night", sch="magic", armor=50, magic_resistance=60), DMG("Falling Dark", 1.9, 4, "magic")),
        "Old Gnarlhorn": _creature("humanoid_warrior", 28, True, "satyr", DMG("Horn Rake"), DEB("Hex of Thorns", agility=-20), DOT("Fel Wound", 0.5, d=4), DMG("Goring Charge", 1.8, 4)),
    },
    encounters=_skull_table("The Moonless Glade", {"Gloomwisp": 3, "Moonless Satyr": 1}, {
        "The Shadowed Path": {"Gloomwisp": 3, "Moonless Satyr": 2},
        "The Silent Grove": {"Shade of the Sentinel": 3, "Gloomwisp": 2},
        "The Twisted Hollow": {"Moonless Satyr": 3, "Withered Furbolg": 2, "Old Gnarlhorn": 0},
        "The Dark Pool": {"Shade of the Sentinel": 2, "Withered Furbolg": 2, "Gloomwisp": 1},
        "The Sealed Shrine": {"Shade of the Sentinel": 3, "Gloomwisp": 2, "The Unlit Priestess": 0}}),
    weights={},
    loot={
        "The Unlit Priestess": [
            ("Moonless Glaive", "main_hand", "of the Assassin", "A sentinel's glaive that has never caught the moonlight.", None, "polearm"),
            ("Robes of the Unlit Temple", "chest", "of the Prophet", "Silver thread gone black.", "cloth", None),
            ("Vigil-Keeper's Helm", "head", "of the Defender", "The eyes are blindfolded on the inside.", "plate", None),
            ("Shard of a Dead Moon", "neck", "of the Owl", "Cold enough to frost the skin.", None, None),
        ],
        "Old Gnarlhorn": [
            ("Gnarlhorn Cleaver", "main_hand", "of the Bear", "Hooked, cruel and heavy.", None, "axe_2h"),
            ("Satyr-Hide Boots", "feet", "of the Monkey", "Cloven, if you look closely.", "leather", None),
            ("Thornhex Band", "ring", "of the Necromancer", "It pricks when you lie.", None, None),
        ],
    },
)

ZONES["The Stormcrag"] = dict(
    kind="skull", parent="Arathi Central", levels=(36, 39),
    creatures={
        "Crag Stormling": _creature("elemental_caster", 37, False, "elemental_air", DMG("Spark", sch="magic"), DOT("Static", 0.4), DEB("Gust", agility=-16)),
        "Thunderhide Ram": _creature("beast_large", 36, False, "ram", DMG("Headbutt"), DMG("Charge", 1.5, 3), BUF("Storm Fleece", armor=50)),
        "Stone-Circle Warden": _creature("elemental_bruiser", 38, False, "golem_stone", DMG("Standing Stone Fist", 1.05), BUF("Rooted", armor=80), DMG("Lightning Rod", 1.4, 4, "magic")),
        "Stormcrag Harpy": _creature("humanoid_rogue", 37, False, "harpy", DMG("Talon"), DOT("Rending Talons", 0.35, sch="physical"), DEB("Screech", attack_power=-20)),
        "The Calling Stone": _creature("elemental_caster", 39, True, "crystal_sentinel",
            DMG("Thunderclap", sch="magic"), DMG("Chain Lightning", 2.0, 4, "magic"), DEB("Grounded", agility=-25, armor=-50),
            BUF("Storm Shell", sch="magic", armor=70, magic_resistance=70), DOT("Crackle", 0.5, d=4)),
        "Skyrender": _creature("humanoid_rogue", 38, True, "harpy_matriarch", DMG("Skyrend"), DOT("Bleeding Gale", 0.5, sch="physical"), DEB("Deafening Cry", attack_power=-30), DMG("Dive", 1.8, 4)),
    },
    encounters=_skull_table("The Stormcrag", {"Thunderhide Ram": 3, "Crag Stormling": 2}, {
        "The Crag Path": {"Thunderhide Ram": 3, "Stormcrag Harpy": 1},
        "The West Ring": {"Stone-Circle Warden": 3, "Crag Stormling": 2},
        "The East Ring": {"Stormcrag Harpy": 3, "Crag Stormling": 2, "Skyrender": 0},
        "The Thunder Table": {"Crag Stormling": 3, "Stone-Circle Warden": 2},
        "The Calling Stone": {"Stone-Circle Warden": 3, "Crag Stormling": 2, "The Calling Stone": 0}}),
    weights={},
    loot={
        "The Calling Stone": [
            ("Heart of the Calling Stone", "neck", "of the Invoker", "It hums before every storm.", None, None, "epic"),
            ("Stormcaller's Mace", "main_hand", "of the Sorcerer", "Lightning-scarred, and lighter than it should be.", None, "mace_1h"),
            ("Crag-Rider's Hauberk", "chest", "of the Hunt", "Rings of iron, every one fused by a strike.", "mail", None),
            ("Standing-Stone Pauldrons", "shoulder", "of the Juggernaut", "Cut from a stone that fell over.", "plate", None),
            ("Thunderwool Leggings", "legs", "of the Wolf", "They crackle when you walk.", "leather", None),
        ],
        "Skyrender": [
            ("Skyrender's Talon", "main_hand", "of the Assassin", "Hooked and wicked.", None, "fist_weapon"),
            ("Harpy-Feather Mantle", "shoulder", "of the Owl", "Light as wind.", "cloth", None),
            ("Gale-Walker Boots", "feet", "of the Monkey", "You never lose your footing in them.", "leather", None),
        ],
    },
)

ZONES["The Ashen Orchard"] = dict(
    kind="skull", parent="Western Tirisfal", levels=(9, 12),
    creatures={
        "Orchard Ghoul": _creature("undead_basic", 10, False, "ghoul", DMG("Claw"), DOT("Plague Bite", 0.3, sch="physical")),
        "Orchard Scarecrow": _creature("undead_warrior", 10, False, "scarecrow_golem", DMG("Scythe Arm"), DEB("Crow Swarm", sch="physical", agility=-8)),
        "Rotfruit Bat": _creature("beast_fast", 9, False, "bat", DMG("Bite", 0.9), DEB("Shriek", intellect=-6)),
        "Plague Picker": _creature("undead_caster", 11, False, "zombie", DMG("Rotten Fruit", sch="magic"), DOT("Blight", 0.35), HEAL("Gnaw", 1.2)),
        "Old Bramley": _creature("undead_warrior", 12, True, "scarecrow_golem",
            DMG("Harvest Scythe"), DOT("Plague Harvest", 0.5, d=4), DEB("Crows of the Orchard", agility=-15, armor=-20),
            BUF("Straw Stuffing", armor=40), DMG("Reap", 1.8, 4)),
        "The Cider-Wife": _creature("undead_caster", 11, True, "banshee", DMG("Sour Wail", sch="magic"), DEB("Bitter Brew", intellect=-10, agility=-10), DOT("Spoiled Cider", 0.45), HEAL("One More Cup", 1.6, 5)),
    },
    encounters=_skull_table("The Ashen Orchard", {"Rotfruit Bat": 3, "Orchard Ghoul": 2}, {
        "The Orchard Gate": {"Rotfruit Bat": 3, "Orchard Ghoul": 2},
        "The Grey Rows": {"Orchard Scarecrow": 3, "Orchard Ghoul": 2},
        "The Cider House": {"Plague Picker": 3, "Orchard Ghoul": 1, "The Cider-Wife": 0},
        "The Old Tree": {"Orchard Scarecrow": 2, "Plague Picker": 2, "Old Bramley": 0}}),
    weights={},
    loot={
        "Old Bramley": [
            ("Bramley's Harvest Scythe", "main_hand", "of the Bear", "Still keen. Still hungry for a harvest.", None, "polearm"),
            ("Orchard-Keeper's Smock", "chest", "of the Owl", "Patched a hundred times, and every patch an apple.", "cloth", None),
            ("Crowfeather Gloves", "hands", "of the Monkey", "The crows still follow them.", "leather", None),
            ("Grey Apple Charm", "neck", "of the Eagle", "Don't eat it.", None, None),
        ],
        "The Cider-Wife": [
            ("Cider-Press Mallet", "main_hand", "of the Tiger", "Stained a colour no apple should be.", None, "mace_1h"),
            ("Bitterbrew Belt", "waist", "of the Physician", "There's still a flask on it. Leave it.", "mail", None),
            ("Apron of the Cider House", "legs", "of the Sorcerer", "Sticky. Always sticky.", "cloth", None),
        ],
    },
)

ZONES["The Thornheart Warren"] = dict(
    kind="layer", parent="Razorfen Kraul", region="Southern Barrens", levels=(33, 35),
    creatures={
        "Thornheart Bristleback": _creature("humanoid_warrior", 33, False, "quilboar", DMG("Bristle Spear"), DMG("Thorn Charge", 1.5, 3), BUF("Bramble Armour", armor=50)),
        "Warren Thornseer": _creature("humanoid_caster", 34, False, "quilboar_geomancer", DMG("Thorn Volley", sch="magic"), HEAL("Root Mend"), DEB("Thornbind", agility=-18)),
        "Bramble Boar": _creature("beast_large", 33, False, "boar", DMG("Gore"), DOT("Thorned Tusks", 0.35, sch="physical")),
        "The Thorn-Mother": _creature("humanoid_caster", 35, True, "quilboar_geomancer",
            DMG("Mother's Thorns", sch="magic"), DEB("The Bramble Takes You", agility=-25, armor=-50), DOT("Thousand Thorns", 0.5, d=4),
            HEAL("Feed the Root", 2.0, 5), BUF("Crown of Thorns", sch="magic", armor=70, magic_resistance=50), DMG("Root Eruption", 2.0, 4, "magic")),
    },
    weights={"Thornheart Bristleback": 3, "Warren Thornseer": 2, "Bramble Boar": 2},
    loot={
        "The Thorn-Mother": [
            ("Crown of the Thorn-Mother", "head", "of the Prophet", "It draws a little blood, every day, to stay alive.", "cloth", None, "epic"),
            ("Heartroot Spear", "main_hand", "of the Vanquisher", "Cut from the root the warren grew round.", None, "polearm"),
            ("Bristleback Hauberk", "chest", "of the Hunt", "Quills on the shoulders, iron underneath.", "mail", None),
            ("Thornweave Leggings", "legs", "of the Assassin", "Bramble fibres, woven tight.", "leather", None),
            ("Warren-Warden Gauntlets", "hands", "of the Champion", "Spiked at the knuckles.", "plate", None),
        ],
    },
)

ZONES["The Palimpsest Vault"] = dict(
    kind="frontier", frontier_type="deep", parent="The Unwritten Stacks", region="The Crystalline Underdark",
    levels=(44, 46),
    creatures={
        "Palimpsest Wraith": _creature("undead_caster", 44, False, "wraith_pale", DMG("Overwrite", sch="magic"), DEB("Unwritten", intellect=-25), DOT("Fading Ink", 0.4)),
        "Vault Golem": _creature("elemental_bruiser", 45, False, "crystal_sentinel", DMG("Bookend", 1.05), BUF("Bound in Stone", armor=90), DMG("Slam the Cover", 1.5, 4)),
        "Ink-Drowned Scholar": _creature("humanoid_caster", 45, False, "necromancer", DMG("Black Ink", sch="magic"), HEAL("Footnote", 1.4), DEB("Redact", magic_resistance=-35, attack_power=-25)),
        "Erasure": _creature("undead_caster", 45, False, "spectre", DMG("Blank Page", sch="magic"), DOT("Rubbed Out", 0.45), DEB("Forget", agility=-20)),
        "The Erased": _creature("undead_caster", 45, True, "spectre",
            DMG("Nothing Left", sch="magic"), DEB("Unremembered", intellect=-30, agility=-25), DOT("Gone", 0.5, d=4), DMG("Blank", 1.9, 4, "magic")),
        "The Last Editor": _creature("humanoid_caster", 46, True, "archmage_robed",
            DMG("Red Ink", sch="magic"), DMG("Strike Through", 2.0, 4, "magic"), DEB("Edit Out", intellect=-35, armor=-60),
            HEAL("Second Draft", 2.0, 5), DOT("Marginal Notes", 0.5, d=4), BUF("Final Cut", sch="magic", armor=80, magic_resistance=70)),
        "The Keeper of the First Page": _creature("elemental_caster", 47, True, "archmage_robed",
            DMG("The First Word", sch="magic"), DMG("Read Aloud", 2.2, 4, "magic"), DEB("Illegible", intellect=-40, agility=-30, armor=-60),
            DOT("Older Than Language", 0.6, d=4), HEAL("Rewrite Yourself", 2.2, 6), BUF("Bound in Vellum", sch="magic", armor=100, magic_resistance=80)),
    },
    weights={"Palimpsest Wraith": 3, "Vault Golem": 2, "Ink-Drowned Scholar": 2, "Erasure": 2},
    loot={
        "The Erased": [
            ("Nameless Signet", "ring", "of the Void", "Whoever wore it is gone. So is their name.", None, None, "epic"),
            ("Blank-Page Wraps", "wrist", "of the Invoker", "Nothing written on them. Yet.", "cloth", None),
            ("Forgotten Greaves", "legs", "of the Defender", "You'll forget you're wearing them.", "plate", None),
        ],
        "The Last Editor": [
            ("The Red Quill", "off_hand", "of the Sorcerer", "Every mark it makes is final.", None, "tome", "epic"),
            ("Editor's Cutting Blade", "main_hand", "of the Assassin", "For cutting what doesn't belong.", None, "dagger", "epic"),
            ("Vellum Robes", "chest", "of the Prophet", "Scraped clean and written over, more than once.", "cloth", None),
            ("Margin-Guard Pauldrons", "shoulder", "of the Champion", "Ruled lines, hammered into steel.", "plate", None),
            ("Scribe-Stalker's Jerkin", "chest", "of the Monkey", "Soft as old paper.", "leather", None),
        ],
        "The Keeper of the First Page": [
            ("The First Page", "neck", "of the Archmage", "The oldest thing anyone has ever written, on a chain.", None, None, "epic"),
            ("Keeper's Lexicon Staff", "main_hand", "of the Invoker", "Every word it knows is a spell.", None, "staff", "epic"),
            ("Bindings of the Vault", "chest", "of the Juggernaut", "Iron bands that held the oldest books shut.", "plate", None, "epic"),
            ("Ink-Black Hauberk", "chest", "of the Hunt", "Dyed in the vault's own ink.", "mail", None),
            ("Archivist's Hood", "head", "of the Physician", "It whispers the catalogue.", "leather", None),
            ("First-Edition Leggings", "legs", "of the Owl", "Rare. Very rare.", "cloth", None),
        ],
    },
)


# a rare of its own for each of the other open hidden maps (Kyle: "even rares >;)")
ZONES["The Saltgrave"]["creatures"]["Gullmother Shrike"] = ("beast_fast", 39, True, "vulture", [
    ("Rending Beak", "damage", 1.0, 0, "physical", {}),
    ("Flock", "dot", 0.45, 3, "physical", D(3)),
    ("Shriek", "debuff", 0, 4, "physical", MODS(3, agility=-20)),
    ("Stoop", "damage", 1.8, 4, "physical", {})])
ZONES["The Saltgrave"]["loot"]["Gullmother Shrike"] = [
    ("Shrike-Feather Cloak", "back", "of the Falcon", "Grey and white, and it moves in a wind you can't feel.", None, None),
    ("Talon-Hook Knife", "main_hand", "of the Assassin", "One of her claws, fitted with a grip.", None, "dagger"),
    ("Gull-Bone Wristguards", "wrist", "of the Bear", "Light as anything and harder than they look.", "plate", None),
]
ZONES["The Glasswaste"]["creatures"]["Cindermaw"] = ("beast_fast", 17, True, "hyena", [
    ("Burning Bite", "damage", 1.0, 0, "physical", {}),
    ("Laugh of the Pack", "buff", 0, 5, "physical", SELF(3, attack_power=25)),
    ("Ember Mange", "dot", 0.45, 3, "magic", D(3)),
    ("Tear Out", "damage", 1.7, 4, "physical", {})])
ZONES["The Glasswaste"]["loot"]["Cindermaw"] = [
    ("Cindermaw Fang Necklace", "neck", "of the Tiger", "Still smells of smoke.", None, None),
    ("Scorchhide Leggings", "legs", "of the Monkey", "Singed, but they hold.", "leather", None),
    ("Ember-Sworn Wraps", "wrist", "of the Sorcerer", "Warm whatever the weather.", "cloth", None),
]
ZONES["The Weeping Pines"]["creatures"]["Old Hollowbark"] = ("beast_large", 19, True, "treant", [
    ("Rotten Swing", "damage", 1.0, 0, "physical", {}),
    ("Hollow Moan", "debuff", 0, 4, "magic", MODS(3, intellect=-15, attack_power=-15)),
    ("Spore Cloud", "dot", 0.45, 3, "magic", D(3)),
    ("Petrify Bark", "buff", 0, 5, "physical", SELF(3, armor=60))])
ZONES["The Weeping Pines"]["loot"]["Old Hollowbark"] = [
    ("Hollowbark Shield", "off_hand", None, "Cut from his chest. He's hollow there anyway.", None, "shield"),
    ("Pinesap Gloves", "hands", "of the Owl", "Sticky with something that smells like rain.", "cloth", None),
    ("Mosswalker Boots", "feet", "of the Hunt", "Soft soled, made for dead ground.", "mail", None),
]


# =============================================================================== THE PEOPLE
# One person in each open hidden map, and three or four things they need doing; the last is an
# elite job. Kyle: "max of like 3 or 4....they're not quest hubs but they CAN have elite quests."

# ============================================================================ STONETALON (15 Nov 2026)
# A skull zone off Stonetalon West and a frontier inside it. Kyle asked for both ("skull zone and
# frontier zone / secrets"), said "dont forget ilvl changes for skull and frontier zones" (the
# usual lift: level + 5 for a skull zone's bosses, + 8 for a frontier's, every frontier boss with
# an epic), and is not to be told where either of them is.

ZONES["The Painted Springs"] = dict(
    kind="skull", parent="Stonetalon West", levels=(30, 33),
    creatures={
        "Caldera Bison": _creature("beast_large", 31, False, "kodo_2", DMG("Gore"), DMG("Stampede", 1.5, 3),
                                   BUF("Shaggy Winter Coat", armor=55)),
        "Firehole Elk": _creature("beast_basic", 30, False, "st_bull_elk", DMG("Antler Rake"),
                                  DEB("Bugle", attack_power=-16), DMG("Trample", 1.4, 3)),
        "Basin Wolf": _creature("beast_fast", 31, False, "worg_2", DMG("Bite"), DEB("Hamstring", agility=-16),
                                BUF("Pack Howl", attack_power=22)),
        "Scaldling": _creature("elemental_caster", 31, False, "st_steam_elemental", DMG("Scald", sch="magic"),
                               DOT("Steam Burn", 0.4), DEB("Fogged", intellect=-12, agility=-8)),
        "Mudpot Shambler": _creature("elemental_bruiser", 32, False, "elemental_earth_1", DMG("Mud Fist"),
                                     DOT("Boiling Mud", 0.4, sch="magic"), DEB("Caked in Mud", agility=-18)),
        "Basin Grizzly": _creature("beast_large", 32, False, "st_black_bear", DMG("Maul", 1.05),
                                   DMG("Swipe", 1.5, 3), BUF("Thick Hide", armor=60)),
        "Old Thunder, the Herd Bull": _creature("beast_large", 33, True, "kodo_3",
            DMG("Horns Down"), DMG("The Whole Herd Behind Him", 1.9, 4), DEB("Ground Shakes", agility=-22, armor=-40),
            BUF("Sulphur-Matted Hide", armor=80), DOT("Gored", 0.5, sch="physical", d=4)),
        "The Clockwork": _creature("elemental_bruiser", 33, True, "elemental_water",
            DMG("Boiling Spray", sch="magic"), DOT("Scalded to the Bone", 0.5, d=4),
            BUF("Building Pressure", sch="magic", attack_power=40, magic_resistance=40),
            DMG("Eruption", 2.1, 4, "magic"), DEB("Steam Blind", intellect=-22, agility=-16)),
    },
    encounters=_skull_table("The Painted Springs", {"Firehole Elk": 3, "Basin Wolf": 1}, {
        "The Steaming Mouth": {"Scaldling": 3, "Firehole Elk": 2},
        "The Painted Pools": {"Scaldling": 3, "Mudpot Shambler": 1, "Firehole Elk": 1},
        "The Grazing Flats": {"Caldera Bison": 3, "Firehole Elk": 2, "Basin Wolf": 2, "Old Thunder, the Herd Bull": 0},
        "The Mud Pots": {"Mudpot Shambler": 3, "Scaldling": 1},
        "The Clockwork Geyser": {"Scaldling": 2, "Mudpot Shambler": 2, "The Clockwork": 0},
        "The Burnt Lodgepoles": {"Basin Grizzly": 3, "Basin Wolf": 2}}),
    weights={},
    loot={
        "Old Thunder, the Herd Bull": [
            ("Crown of the Old Herd", "head", "of the Hunt", "Bison wool and horn, braided by someone who loved him.", "mail", None, "epic"),
            ("Hide of the Herd Bull", "chest", "of the Defender", "Scorched at the edges. It still smells of sulphur.", "leather", None),
            ("Thunderhoof Greaves", "legs", "of the Champion", "The ground used to shake when he walked. Now it's you.", "plate", None),
            ("Stampede Splitter", "main_hand", "of the Tiger", "Heavy enough to turn a herd.", None, "axe_2h"),
            ("Herd-Bell on a Thong", "neck", "of the Physician", "A cowbell, and somebody tied it round his neck once.", None, None),
        ],
        "The Clockwork": [
            ("Geyserheart Staff", "main_hand", "of the Invoker", "Hot at one end, always. Nobody knows which end it'll be.", None, "staff", "epic"),
            ("Scalding Mantle", "shoulder", "of the Sorcerer", "The steam never quite leaves the cloth.", "cloth", None),
            ("Sinter-Crusted Bulwark", "off_hand", "of the Defender", "It came up out of the ground boiling and set like that.", None, "shield"),
            ("Steam-Tight Gauntlets", "hands", "of the Owl", "Sealed at the cuff. You can put your hands in a spring.", "mail", None),
            ("Boilwalker Boots", "feet", "of the Monkey", "Soled for walking on the crust where it's thinnest.", "leather", None),
            ("Every-Hour Band", "ring", "of the Wolf", "It warms on the hour and cools on the half.", None, None),
        ],
    },
)

ZONES["The Coal Forest"] = dict(
    kind="frontier", frontier_type="open", parent="The Painted Springs", region="Stonetalon West",
    levels=(32, 34),
    creatures={
        "Griffinfly": _creature("beast_fast", 32, False, "wasp", DMG("Snatch"), DMG("Stoop From the Canopy", 1.5, 3),
                                DEB("Wingbeat", agility=-16)),
        "Black-Water Gulper": _creature("beast_large", 33, False, "crocolisk_2", DMG("Gulp", 1.05),
                                        DOT("Drag Under", 0.4, sch="physical"), BUF("Mud-Slick Skin", armor=60)),
        "Scale-Tree Toad": _creature("beast_basic", 32, False, "toad_giant", DMG("Tongue Lash"),
                                     DEB("Spawn Slime", agility=-14, armor=-30), DMG("Belly Flop", 1.4, 3)),
        "Hunched Stalker": _creature("beast_fast", 33, False, "spider_3", DMG("Fang"),
                                     DOT("Bristle Venom", 0.4, sch="magic"), DMG("Leap From the Ferns", 1.5, 3)),
        "Coal-Mire Crawler": _creature("vermin_swarm", 32, False, "st_bark_beetle", DMG("Mandible", 0.95),
                                       DOT("Chewing", 0.35, sch="physical")),
        "Half-Coal Shambler": _creature("elemental_bruiser", 33, False, "elemental_earth_2", DMG("Peat Fist"),
                                   DEB("Smother", intellect=-14, agility=-14), BUF("Pressed Down", armor=70)),
        "The Thousand-Leg": _creature("beast_large", 34, True, "st_beetle_mother",
            DMG("Coil and Crush"), DOT("Ten Thousand Feet", 0.55, sch="physical", d=4),
            DEB("Wrapped Up", agility=-28, armor=-50), BUF("Plated Segments", armor=90), DMG("Rear Up", 2.1, 4)),
        "Gulpmaw": _creature("beast_large", 34, True, "crocolisk_1",
            DMG("Jaws Like a Door"), DMG("Tail Through the Water", 1.8, 3), DOT("Held Under", 0.5, sch="physical", d=5),
            BUF("Sinks Out of Sight", armor=70, magic_resistance=30), DEB("Bog Slime", agility=-24, intellect=-16)),
        "The Green Before": _creature("elemental_caster", 34, True, "treant_2",
            DMG("Spore Lash", sch="magic"), DOT("Thick Air", 0.55, d=6), HEAL("Everything Grows", 2.2, 5),
            DEB("Choked on Green", intellect=-25, attack_power=-30), BUF("The Forest Closes In", sch="magic", armor=60,
                                                                        magic_resistance=60),
            DMG("Three Hundred Million Years", 2.2, 4, "magic")),
    },
    encounters=_skull_table("The Coal Forest", {"Scale-Tree Toad": 2, "Griffinfly": 2, "Coal-Mire Crawler": 1}, {
        "The Drowned Hummocks": {"Scale-Tree Toad": 3, "Coal-Mire Crawler": 2, "Griffinfly": 1},
        "The Scale-Tree Stand": {"Hunched Stalker": 3, "Scale-Tree Toad": 2},
        "The Black Water": {"Black-Water Gulper": 3, "Griffinfly": 2, "Gulpmaw": 0},
        "The Griffinfly Reach": {"Griffinfly": 3, "Hunched Stalker": 2},
        "The Coal Seam": {"Coal-Mire Crawler": 3, "Half-Coal Shambler": 2, "The Thousand-Leg": 0},
        "The First Grove": {"Half-Coal Shambler": 3, "Hunched Stalker": 1, "The Green Before": 0}}),
    weights={},
    loot={
        "The Thousand-Leg": [
            ("Thousand-Leg Carapace", "chest", "of the Defender", "Every plate of it still wants to curl up.", "plate", None, "epic"),
            ("Segment-Plated Leggings", "legs", "of the Monkey", "It flexes in a way leather shouldn't.", "leather", None),
            ("Mandible Glaive", "main_hand", "of the Assassin", "One jaw, set on a haft. The other one's still out there.", None, "polearm"),
            ("Chitin Ward", "off_hand", "of the Sorcerer", "Light enough to carry while you cast, and it's turned a sword.", None, "shield"),
            ("Coal-Black Band", "ring", "of the Physician", "Pressed out of the seam it was guarding.", None, None),
        ],
        "Gulpmaw": [
            ("Gulpmaw's Hide", "chest", "of the Monkey", "Thick as a door and never quite dry.", "leather", None, "epic"),
            ("Black-Water Scale Coif", "head", "of the Owl", "Every scale is the size of a palm.", "mail", None),
            ("Tooth of the First Jaw", "main_hand", "of the Tiger", "A tooth as long as your forearm, set in a grip.", None, "dagger"),
            ("Bog-Iron Girdle", "waist", "of the Defender", "Fished out of its stomach, with a buckle still on.", "plate", None),
            ("The Drowned Hymnal", "off_hand", "of the Prophet", "The pages fused together under the water. It still glows a little.", None, "tome"),
        ],
        "The Green Before": [
            ("The First Leaf", "main_hand", "of the Prophet", "A staff grown, not cut. It puts out a new frond in the spring.", None, "staff", "epic"),
            ("Fern-Crown of the First Forest", "head", "of the Wolf", "Older than every tree you've ever seen.", "leather", None, "epic"),
            ("Spore-Cloud Robes", "chest", "of the Invoker", "Shake them and the air goes green.", "cloth", None),
            ("Before-Bark Hauberk", "chest", "of the Hunt", "Scales of bark from a tree that was never a tree.", "mail", None),
            ("Scale-Tree Longbow", "ranged", "of the Sharpshooter", "The grain runs in diamonds.", None, "bow"),
            ("Greaves of Deep Time", "legs", "of the Champion", "Heavy. Heavier than plate should be. Older.", "plate", None),
        ],
    },
)

NPCS = {
    "hz_saltgrave_maud": dict(name="Maud Saltpenny", zone="The Saltgrave", race="human", gender="female",
                              greeting="You came out past the last island on purpose? Then you're either a "
                                       "fool or a beachcomber, and I'm both. Sit down before the gulls see you."),
    "hz_glasswaste_durek": dict(name="Durek Ashfoot", zone="The Glasswaste", race="orc", gender="male",
                                greeting="Nobody walks in here by accident. I didn't. I came for the glass and "
                                         "the glass kept me. Don't touch anything that's still glowing."),
    "hz_tangle_kojira": dict(name="Koji'ra", zone="The Tanglewood Shoals", race="troll", gender="female",
                             greeting="You found the way out here. Then the isles let you. They don't let many."),
    "hz_idols_fizzle": dict(name="Fizzle Brassgut", zone="The Drowned Idols", race="goblin", gender="male",
                            greeting="Shh! Keep your voice down, the gods are napping. Probably. Want to get rich?"),
    "hz_caravan_rizzo": dict(name="Rizzo Dustwhistle", zone="The Buried Caravan", race="goblin", gender="female",
                             greeting="My great-great-grandmother's caravan is under this sand somewhere. So's her money."),
    "hz_kraal_brannoc": dict(name="Brannoc Dustmane", zone="The Sunken Kraal", race="tauren", gender="male",
                             greeting="I climbed down to see where the ground went. Now I'm the only one who knows."),
    "hz_glade_ithrael": dict(name="Ithrael Nightwell", zone="The Moonless Glade", race="night_elf", gender="female",
                             greeting="My grandmother sealed this place. I came to find out why. Speak quietly."),
    "hz_storm_halvard": dict(name="Halvard Grey", zone="The Stormcrag", race="human", gender="male",
                             greeting="Lightning hits the same place twice up here. Four times, sometimes. Don't stand near the stones."),
    "hz_orchard_marta": dict(name="Marta Hollis", zone="The Ashen Orchard", race="forsaken", gender="female",
                             greeting="This was my family's orchard. It still is, I suppose. Mind the apples."),
    # the frontier zones: somebody who has been down there a very long time
    "hz_root_ashka": dict(name="Grandmother Ash'ka", zone="The World-Root Hollow", race="troll", gender="female",
                          greeting="You found my granddaughter's tree. Good. She was always going to send someone. Sit, child. Listen to the roots."),
    "hz_vault_librarian": dict(name="The Librarian", zone="The Palimpsest Vault", race="forsaken", gender="male",
                               greeting="Shh. Not because of the books. Because of what's reading them."),
    "hz_springs_dempsey": dict(name="Walt Dempsey", zone="The Painted Springs", race="human", gender="male",
                               greeting="Stay on the white ground, off the colours. The colours mean the crust's thin, "
                                        "and under the crust it's boiling."),
    "hz_coal_vesna": dict(name="Vesna Orlova", zone="The Coal Forest", race="human", gender="female",
                          greeting="Breathe slowly. There's more air down here than you're built for, and it goes "
                                   "to your head before you notice."),
    "hz_pines_ilsabet": dict(name="Ilsabet Graves", zone="The Weeping Pines", race="forsaken", gender="female",
                             greeting="Keep your voice down. The water listens, and when it hears a living "
                                      "voice it starts to cry."),
}

#: quest item drops: creature -> (item id, name, description, chance). 0.75 is the game's floor for
#: an item a quest wants several of (tools/set_quest_drop_rates.FLOOR).
DROPS = {
    "Brine-Wight": ("barrow_coin", "Barrow Coin", "Old gold, green with salt, stamped with a king nobody remembers.", 0.75),
    "Drowned Barrow-Thane": ("barrow_coin", "Barrow Coin", "Old gold, green with salt, stamped with a king nobody remembers.", 0.75),
    "Glassback Basilisk": ("fused_glass_shard", "Fused Glass Shard", "A splinter of the canyon's glass, pulled from a basilisk's back. Still warm.", 0.75),
    "Rootbound Guardian": ("glowing_sap", "Glowing Sap", "Amber sap that gives off its own light. It's warm, like something's alive in it.", 0.75),
    "Idol-Drowned Troll": ("jade_idol_shard", "Jade Idol Shard", "A chip of green stone off a drowned god. It's cold, and it hums.", 0.75),
    "Drowned Hexer": ("jade_idol_shard", "Jade Idol Shard", "A chip of green stone off a drowned god. It's cold, and it hums.", 0.75),
    "Dune Revenant": ("caravan_manifest_page", "Caravan Manifest Page", "A page from a ledger, sand-scoured, every line a debt.", 0.75),
    "Kraal Thornspeaker": ("kraal_prayer_bone", "Kraal Prayer-Bone", "A carved bone covered in thorn-marks. It's a prayer, and it's still being said.", 0.75),
    "Crag Stormling": ("storm_shard", "Storm Shard", "A chip of crystal with lightning still moving inside it.", 0.75),
    "Ink-Drowned Scholar": ("unwritten_page", "Unwritten Page", "A page that was written once and scraped clean. If you hold it to the light, the old words are still there.", 0.75),
    "Scaldling": ("spring_heart_bead", "Spring-Heart Bead", "A bead of glassy sinter set hard from the springs' water. It's too hot to hold for long.", 0.75),
    "Mudpot Shambler": ("spring_heart_bead", "Spring-Heart Bead", "A bead of glassy sinter set hard from the springs' water. It's too hot to hold for long.", 0.75),
    "Half-Coal Shambler": ("living_coal", "Living Coal", "Black, light and still a little soft. Coal before it finished becoming coal.", 0.75),
    "Mere Wraith": ("vial_of_mere_water", "Vial of Mere-Water", "Black water that doesn't settle. It moves a little when you aren't holding it still.", 0.75),
}


def Q(qid, title, giver, zone, lvl, objectives, desc, accept, turn_in, rewards, nxt=None, elite=False):
    exp = int(95 * lvl * (2.0 if elite else 1.15))
    gold = int(380 * lvl * (2.0 if elite else 1.1))
    return {"quest_id": qid, "title": title + (" (Elite)" if elite else ""), "giver_npc_id": giver,
            "zone": zone, "level_min": lvl, "level_max": lvl + 2, "elite": elite, "description": desc,
            "objectives": objectives, "reward_exp": exp, "reward_gold": gold, "accept_text": accept,
            "turn_in_text": turn_in, "unique_item_defs": rewards, "next_quest_id": nxt}


def R(lvl, *items, rarity="rare"):
    out = []
    for (name, slot, suffix, armor, weapon, label) in items:
        kw = {}
        if armor:
            kw["armor_type"] = armor
        if weapon:
            kw["weapon_type"] = weapon
        d = make(name, slot, suffix, lvl + 4, "", rarity=rarity, req=lvl, **kw)
        d.pop("flavor_text", None)
        whole(d)
        d["label"] = label
        out.append(d)
    return out


def quests():
    sz, gw, wp, tw = "the_saltgrave", "the_glasswaste", "the_weeping_pines", "the_tanglewood_shoals"
    di, bc = "the_drowned_idols", "the_buried_caravan"
    kr, mg, sc, ao = "the_sunken_kraal", "the_moonless_glade", "the_stormcrag", "the_ashen_orchard"
    wr, pv = "the_world-root_hollow", "the_palimpsest_vault"
    ps, cf = "the_painted_springs", "the_coal_forest"
    return [
        # ------------------------------------------------------------------ The Saltgrave
        Q("hz_saltgrave_coins", "Grave-Gold", "hz_saltgrave_maud", sz, 38,
          [{"type": "fetch", "target": "barrow_coin", "count": 8}],
          "I'm Maud. I comb this sand for a living, and the living's been thin since the barrows "
          "opened.\n\nThe dead out here were buried with their gold, and now they walk about with it "
          "in their pockets. Coins with a king on them that nobody remembers. I've a buyer in the "
          "highlands who'll pay for every one, and I'm too old to argue with a wight over it.\n\n"
          "They come up out of the west barrow and the east one. Bring me eight coins and I'll make "
          "it worth the trip.",
          "The west barrow and the east one. Mind your feet on the way over, the shallows shift.",
          "Eight. Look at that king. Nobody's spent one of these in a thousand years, and now I'm "
          "going to.\n\nYou've earned your cut.",
          R(38, ("Beachcomber's Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Wight-Gold Signet", "ring", "of the Sorcerer", None, None, "Ring (Int/Sta/SP)"),
            ("Saltpenny's Cudgel", "main_hand", "of the Bear", None, "mace_1h", "Mace (Str/Sta)")),
          nxt="hz_saltgrave_lanterns"),
        Q("hz_saltgrave_lanterns", "Lights on the Barrows", "hz_saltgrave_maud", sz, 39,
          [{"type": "kill", "target": "Barrow Lantern", "count": 6},
           {"type": "kill", "target": "Brine-Wight", "count": 6}],
          "You've seen the lights out on the barrows at night. Corpse-lights, my mother called them. "
          "They're not lights. They're the dead that couldn't find their bodies, and they lead the "
          "living ones out into the water.\n\nI lost a boat to them last winter. I'd like to stop "
          "losing things.\n\nPut out six of the lights, and six of the wights they keep lit for.",
          "The barrows, west and east. Don't follow a light anywhere it wants you to go.",
          "It's darker out there tonight. Good dark. The kind you can sleep in.",
          R(39, ("Corpse-Light Mantle", "shoulder", "of the Invoker", "cloth", None, "Cloth Shoulders (Int/SP/Crit)"),
            ("Barrow-Warden's Belt", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)"),
            ("Tide-Slick Leggings", "legs", "of the Assassin", "leather", None, "Leather Legs (Agi/Hit/Crit)")),
          nxt="hz_saltgrave_king"),
        Q("hz_saltgrave_king", "The Brine King", "hz_saltgrave_maud", sz, 40,
          [{"type": "kill", "target": "The Brine King", "count": 1},
           {"type": "kill", "target": "Drowned Barrow-Thane", "count": 5}],
          "There's a fourth barrow, out on its own to the north. The King's. The others are his "
          "thanes, and they don't rest because he doesn't.\n\nHe walks the top of his barrow at low "
          "tide with his crown on, and he doesn't like visitors. I won't lie to you: I wouldn't go "
          "alone. I wouldn't go at all. But if anyone's going to put him back in the ground, it'll "
          "be somebody who brought friends.\n\nHis thanes stand round him. Cut through five and "
          "you'll find him.",
          "North, out past the middle bar. Bring friends. I mean it.",
          "You did it. The water's gone still out there, first time since I came.\n\nThat's the "
          "best thing I own. Take it.",
          R(40, ("Kingsbane Greataxe", "main_hand", "of the Gladiator", None, "axe_2h", "Two-Hand Axe (Str/Hit/Crit)"),
            ("Thane-Breaker's Helm", "head", "of the Defender", "plate", None, "Plate Helm (Sta/Def/Dodge)"),
            ("Robes of the Low Tide", "chest", "of the Prophet", "cloth", None, "Cloth Robe (Int/Spi/Healing)"),
            ("Barrowstalker Hood", "head", "of the Monkey", "leather", None, "Leather Helm (Agi/Sta)")),
          elite=True),
        # ------------------------------------------------------------------ The Glasswaste
        Q("hz_glass_shards", "Glass Teeth", "hz_glasswaste_durek", gw, 15,
          [{"type": "fetch", "target": "fused_glass_shard", "count": 8}],
          "The basilisks here grow glass on their backs. They lie in the hot sand and it fuses to "
          "them, a little more every year, till they're walking about wearing a fortune.\n\nI make "
          "blades from it. Best edge you'll ever see, and it never rusts. But I've got one good leg "
          "left and I'm keeping it.\n\nThe shard fields, west of the mouth. Eight shards.",
          "West of the mouth, where the sand shines. They'll see you coming. Let them.",
          "Feel the edge on that one. Careful. See?\n\nI'll have one of these sharpened for you by "
          "the time you're back.",
          R(15, ("Glass-Edge Shiv", "main_hand", "of the Tiger", None, "dagger", "Dagger (Str/Agi)"),
            ("Shardscale Vest", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Fused Sand Cord", "waist", "of the Eagle", "cloth", None, "Cloth Belt (Int/Sta)")),
          nxt="hz_glass_kilns"),
        Q("hz_glass_kilns", "Walking Kilns", "hz_glasswaste_durek", gw, 16,
          [{"type": "kill", "target": "Kiln-Walker", "count": 8}],
          "Whatever burned this canyon didn't stop. It's still up on the rise to the north, walking "
          "about on its own, and every time one of them comes down the sand goes to glass under it "
          "and my camp gets smaller.\n\nKiln-walkers, I call them. Put out eight and I'll get a "
          "season's peace.",
          "Up the rise to the north. Water won't help. Hitting them will.",
          "I could hear them stop. You don't notice a noise till it stops.\n\nHere, for your "
          "trouble.",
          R(16, ("Ashfoot's Spare Axe", "main_hand", "of the Bear", None, "axe_2h", "Two-Hand Axe (Str/Sta)"),
            ("Kilnwalker Gloves", "hands", "of the Sorcerer", "cloth", None, "Cloth Gloves (Int/Sta/SP)"),
            ("Heat-Tempered Bracers", "wrist", "of the Champion", "mail", None, "Mail Bracers (Str/Sta/Def)")),
          nxt="hz_glass_blister"),
        Q("hz_glass_blister", "Old Blister", "hz_glasswaste_durek", gw, 17,
          [{"type": "kill", "target": "Old Blister", "count": 1},
           {"type": "kill", "target": "Glassback Basilisk", "count": 6}],
          "There's one basilisk up in the hollow at the north end that's more glass than beast. Old "
          "Blister. She's the reason I've got one good leg.\n\nShe's been growing that hide since "
          "before I was born, and nothing I own cuts it. Don't go alone. Take people you trust and "
          "go up through the basilisks round her, and when she opens her mouth, don't be in front "
          "of it.",
          "North, into the hollow. Bring people. She'll take your leg too.",
          "You've no idea. You've no idea what that means.\n\nI made this from the first shard I "
          "ever took off her. It's yours.",
          R(17, ("Blister-Glass Glaive", "main_hand", "of the Vanquisher", None, "polearm", "Polearm (Str/AP/Hit)"),
            ("Glassbreaker Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
            ("Kiln-Fired Focus", "off_hand", "of the Invoker", None, "tome", "Tome (Int/SP/Crit)"),
            ("Canyon-Runner's Boots", "feet", "of the Assassin", "leather", None, "Leather Boots (Agi/Hit/Crit)")),
          elite=True),
        # ------------------------------------------------------------------ The Tanglewood Shoals
        Q("hz_tangle_shallows", "Teeth in the Green Water", "hz_tangle_kojira", tw, 14,
          [{"type": "kill", "target": "Mangrove Snapper", "count": 6},
           {"type": "kill", "target": "Shoal Stalker", "count": 6}],
          "I'm Koji'ra. My grandmother told me about these shoals, and everybody laughed at her, and "
          "I came anyway. Now I'm the one nobody would believe.\n\nThe snappers own the water and "
          "the stalkers own the trees, and between them I can't get off this beach. Thin them out "
          "for me. Six of each.",
          "The snappers are in the water round the landing. The stalkers are in the tangles east and "
          "west. Watch the branches.",
          "I walked to the big island this morning and nothing tried to eat me. First time.",
          R(14, ("Snapper-Hide Vest", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Shoal-Runner's Sandals", "feet", "of the Eagle", "cloth", None, "Cloth Boots (Int/Sta)"),
            ("Stalker's Claw", "main_hand", "of the Tiger", None, "fist_weapon", "Fist (Str/Agi)")),
          nxt="hz_tangle_sap"),
        Q("hz_tangle_sap", "Sap That Glows", "hz_tangle_kojira", tw, 15,
          [{"type": "fetch", "target": "glowing_sap", "count": 6}],
          "The trees out here bleed light. The guardians on the big island carry it in them, and "
          "my grandmother said it came up from the roots of one tree, older than the isles.\n\nI "
          "want to know if she was right. Bring me six of it and I'll read what's in it.",
          "The big island. The guardians are slow, but they don't forget you.",
          "Look at it move. It's not sap at all. It's coming up from something, a long way down.\n\n"
          "She was right. I knew she was right.",
          R(15, ("Sapglow Wand", "main_hand", "of the Sorcerer", None, "wand", "Wand (Int/Sta/SP)"),
            ("Rootward Bracers", "wrist", "of the Champion", "plate", None, "Plate Bracers (Str/Sta/Def)"),
            ("Glimmerwing Mantle", "shoulder", "of the Hunt", "mail", None, "Mail Shoulders (Agi/Int/AP)")),
          nxt="hz_tangle_grandfather"),
        Q("hz_tangle_grandfather", "Grandfather Mangrove", "hz_tangle_kojira", tw, 16,
          [{"type": "kill", "target": "Grandfather Mangrove", "count": 1},
           {"type": "kill", "target": "Rootbound Guardian", "count": 5}],
          "There's one guardian on the big island bigger than the rest. Grandfather Mangrove, my "
          "grandmother called him, and she said he walks round the old tree the way a dog walks "
          "round a door it's guarding.\n\nI'd like to see that door. I'm not getting past him, and "
          "you won't either, not alone. Bring friends. Cut through his guardians and put him down.",
          "The big island, where the trees get older. Bring friends. He's been growing a long time.",
          "He's down. Now let's see what he was standing in front of.\n\nTake this, you've earned it "
          "twice over.",
          R(16, ("Grandfather's Cudgel", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"),
            ("Mangrove-Bark Helm", "head", "of the Defender", "plate", None, "Plate Helm (Sta/Def/Dodge)"),
            ("Leafwoven Robe", "chest", "of the Prophet", "cloth", None, "Cloth Robe (Int/Spi/Healing)"),
            ("Tanglewalker's Hood", "head", "of the Assassin", "leather", None, "Leather Helm (Agi/Hit/Crit)")),
          elite=True),
        # ------------------------------------------------------------------ The Drowned Idols
        Q("hz_idols_teeth", "Nothing Bites Like a Lagoon", "hz_idols_fizzle", di, 33,
          [{"type": "kill", "target": "Lagoon Crocolisk", "count": 6},
           {"type": "kill", "target": "Jade Serpent", "count": 6}],
          "Fizzle Brassgut, treasure hunter, at your service. I've got a boat, a map and a lagoon "
          "full of drowned gods made of solid jade, and I can't get off this beach because every "
          "single thing in the water wants to eat me.\n\nCrocs and serpents. Six of each and I'll "
          "cut you in.",
          "They're all round the landing. You'll hear the crocs before you see them.",
          "Look at that! I can see the water! I can see the TREASURE in the water!",
          R(33, ("Croc-Leather Jerkin", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Treasure Hunter's Goggles", "head", "of the Eagle", "cloth", None, "Cloth Helm (Int/Sta)"),
            ("Serpent-Scale Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
          nxt="hz_idols_jade"),
        Q("hz_idols_jade", "Small Pieces of God", "hz_idols_fizzle", di, 34,
          [{"type": "fetch", "target": "jade_idol_shard", "count": 8}],
          "The trolls that drowned with the idols carry bits of them. Shards. Chipped off for luck, "
          "I reckon, and it didn't work, did it?\n\nThe drowned ones on the west and east isles have "
          "them. Eight shards and I've got enough to buy a bigger boat.",
          "The western and eastern isles. The hexers will try to put a curse on you. Don't let them.",
          "Eight! These are going to make me so rich. Us. Us rich. Here, your share up front.",
          R(34, ("Jade-Edge Scimitar", "main_hand", "of the Tiger", None, "sword_1h", "Sword (Str/Agi)"),
            ("Hexward Mantle", "shoulder", "of the Invoker", "cloth", None, "Cloth Shoulders (Int/SP/Crit)"),
            ("Drowned-Idol Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)")),
          nxt="hz_idols_zunjal"),
        Q("hz_idols_zunjal", "The Idol-Keeper", "hz_idols_fizzle", di, 35,
          [{"type": "kill", "target": "Idol-Keeper Zun'jal", "count": 1},
           {"type": "kill", "target": "Drowned Hexer", "count": 5}],
          "Bad news. The biggest idol, on the last isle up north, has a keeper. Zun'jal. Drowned "
          "with the rest of them and didn't let it slow him down one bit. He's got his hexers round "
          "him and he's not sharing.\n\nI'm not asking you to go alone. I'm asking you to bring "
          "every friend you've got.",
          "The last isle, north past the jade isles. Bring friends. Lots of friends.",
          "He's gone? He's GONE! Fizzle Brassgut, richest goblin in the jungle!\n\nTake your pick, "
          "partner. You earned it.",
          R(35, ("Keeper's Hexblade", "main_hand", "of the Necromancer", None, "dagger", "Dagger (Int/Sta/Hit)"),
            ("Jadeplate Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)"),
            ("Drowned God's Vestments", "chest", "of the Prophet", "cloth", None, "Cloth Robe (Int/Spi/Healing)"),
            ("Lagoon-Runner's Leggings", "legs", "of the Assassin", "leather", None, "Leather Legs (Agi/Hit/Crit)")),
          elite=True),
        # ------------------------------------------------------------------ The Buried Caravan
        Q("hz_caravan_dunes", "Things in the Sand", "hz_caravan_rizzo", bc, 44,
          [{"type": "kill", "target": "Sandscour Scorpid", "count": 6},
           {"type": "kill", "target": "Caravan Ghoul", "count": 6}],
          "Rizzo Dustwhistle. My family's been looking for this caravan for four generations and "
          "I'm the one who found it. Of course I am.\n\nProblem is it's full of scorpids and the "
          "people who were on it, who aren't people any more. Clear me a way in. Six of each.",
          "The dunes by the landing, and the wagon graves west. Watch the sand, it moves.",
          "I can see a wagon wheel sticking up out of the sand. Grandma's wagon wheel, maybe!",
          R(44, ("Scorpid-Shell Gauntlets", "hands", "of the Juggernaut", "plate", None, "Plate Gloves (Sta/Armor/Parry)"),
            ("Sandwalker's Sash", "waist", "of the Owl", "cloth", None, "Cloth Belt (Int/Spi)"),
            ("Dune-Dancer's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)")),
          nxt="hz_caravan_manifest"),
        Q("hz_caravan_manifest", "The Manifest", "hz_caravan_rizzo", bc, 45,
          [{"type": "fetch", "target": "caravan_manifest_page", "count": 8}],
          "The caravan's ledger got torn up when they went under. Every guard on that caravan was "
          "carrying a piece of it, because the Master didn't trust anybody.\n\nThe revenants in "
          "the market still have them. Eight pages and I'll know what's buried here, and where.",
          "The drowned market, north of the dunes. The revenants carry them. They won't give them up.",
          "Silk, spice, a dragon's egg... a DRAGON'S EGG? Oh, Grandma.",
          R(45, ("Ledger-Keeper's Wand", "main_hand", "of the Sorcerer", None, "wand", "Wand (Int/Sta/SP)"),
            ("Caravan Guard's Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Trader's Ring of Sand", "ring", "of the Assassin", None, None, "Ring (Agi/Hit/Crit)")),
          nxt="hz_caravan_master"),
        Q("hz_caravan_master", "The Last Caravan Master", "hz_caravan_rizzo", bc, 46,
          [{"type": "kill", "target": "The Last Caravan Master", "count": 1},
           {"type": "kill", "target": "Sandstone Colossus", "count": 3}],
          "The ledger says the Master kept the good stuff in his own wagon, at the very back. And "
          "he's still in it. He still thinks he's delivering it.\n\nThe colossi at the gate keep "
          "people away from him, and he'll be harder than all of them. Bring a crew. Then I'll "
          "finally know what four generations of my family died looking for.",
          "North, through the buried gate to the back of the caravan. Bring a crew.",
          "It's real. All of it. Four generations, and it's real.\n\nPick something. Pick two, I "
          "won't tell.",
          R(46, ("Caravan Master's Halberd", "main_hand", "of the Vanquisher", None, "polearm", "Polearm (Str/AP/Hit)"),
            ("Sunscoured Cowl", "head", "of the Invoker", "cloth", None, "Cloth Helm (Int/SP/Crit)"),
            ("Dunewarden Helm", "head", "of the Defender", "plate", None, "Plate Helm (Sta/Def/Dodge)"),
            ("Sandstalker's Hood", "head", "of the Assassin", "leather", None, "Leather Helm (Agi/Hit/Crit)")),
          elite=True),
        # ------------------------------------------------------------------ The Sunken Kraal
        Q("hz_kraal_hyenas", "What Fell In", "hz_kraal_brannoc", kr, 19,
          [{"type": "kill", "target": "Pit Hyena", "count": 6}, {"type": "kill", "target": "Sinkhole Quillboar", "count": 6}],
          "I'm Brannoc. The ground opened under the Barrens and I came down on a rope to see why. The "
          "rope's gone now, and so is the way I came.\n\nThe hyenas came down the same way, and the "
          "quillboar were already here. Clear the floor for me. Six of each.",
          "The sinkhole floor, and the thornwalls west of it.",
          "The floor's quiet. I can hear the drums further in now. That isn't better.",
          R(19, ("Dustmane Hide Vest", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Rope-Burnt Gloves", "hands", "of the Bear", "mail", None, "Mail Gloves (Str/Sta)"),
            ("Sinkhole Sash", "waist", "of the Owl", "cloth", None, "Cloth Belt (Int/Spi)")),
          nxt="hz_kraal_bones"),
        Q("hz_kraal_bones", "Prayer-Bones", "hz_kraal_brannoc", kr, 20,
          [{"type": "fetch", "target": "kraal_prayer_bone", "count": 8}],
          "The thornspeakers carry bones carved with prayers. I want to know who they're praying to "
          "down here, because something's answering.\n\nEight bones. The thornspeakers keep to the "
          "walls and the shrine-pool north.",
          "The thornwalls west, and the shrine-pool north. They'll pray at you. Ignore it.",
          "These are all one name, over and over. The Thorn-Mother. She's not alive. She doesn't need to be.",
          R(20, ("Thornspeaker's Rod", "main_hand", "of the Sorcerer", None, "wand", "Wand (Int/Sta/SP)"),
            ("Bone-Carver's Bracers", "wrist", "of the Champion", "plate", None, "Plate Bracers (Str/Sta/Def)"),
            ("Kraal-Runner Boots", "feet", "of the Hunt", "mail", None, "Mail Boots (Agi/Int/AP)")),
          nxt="hz_kraal_mother"),
        Q("hz_kraal_mother", "The Thorn-Mother's Echo", "hz_kraal_brannoc", kr, 21,
          [{"type": "kill", "target": "The Thorn-Mother's Echo", "count": 1}, {"type": "kill", "target": "Kraal Bonewalker", "count": 5}],
          "Her seat is at the north end, above everything. Her dead walk round it. And she walks "
          "among them, what's left of her.\n\nShe's why the ground opened. I'm sure of it. Put her "
          "down and maybe it closes again. Don't go alone.",
          "North, to her seat. Bring friends. She'll sing and the thorns will listen.",
          "The drums stopped. Thank you. I think I can find a way up now.",
          R(21, ("Thornbreaker Maul", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"),
            ("Echo-Ward Helm", "head", "of the Defender", "plate", None, "Plate Helm (Sta/Def/Dodge)"),
            ("Kraal Witch's Robe", "chest", "of the Prophet", "cloth", None, "Cloth Robe (Int/Spi/Healing)"),
            ("Pitstalker Hood", "head", "of the Assassin", "leather", None, "Leather Helm (Agi/Hit/Crit)")),
          elite=True),
        # ------------------------------------------------------------------ The Moonless Glade
        Q("hz_glade_wisps", "Lights That Lie", "hz_glade_ithrael", mg, 26,
          [{"type": "kill", "target": "Gloomwisp", "count": 8}],
          "I'm Ithrael. My grandmother put the seal on this glade and never spoke of it. I'm here "
          "to read what she wouldn't say.\n\nThe wisps lead people off the path and leave them. "
          "Put out eight of them before they put me out.",
          "Along the shadowed path, near where you came in.",
          "Darker. Honest dark, though. I'll take it.",
          R(26, ("Glade-Walker's Cloak", "back", "of the Wolf", None, None, "Cloak (Agi/Spi)"),
            ("Nightwell Slippers", "feet", "of the Sorcerer", "cloth", None, "Cloth Boots (Int/Sta/SP)"),
            ("Shade-Touched Bracers", "wrist", "of the Champion", "mail", None, "Mail Bracers (Str/Sta/Def)")),
          nxt="hz_glade_sentinels"),
        Q("hz_glade_sentinels", "The Sentinels Who Stayed", "hz_glade_ithrael", mg, 27,
          [{"type": "kill", "target": "Shade of the Sentinel", "count": 6}, {"type": "kill", "target": "Moonless Satyr", "count": 6}],
          "The sentinels my grandmother left here are still on watch. They died on watch. They "
          "don't know they can stop.\n\nAnd the satyrs came because the sentinels can't see them "
          "any more. Free six of the sentinels, and end six of the satyrs.",
          "The silent grove west for the sentinels, the twisted hollow east for the satyrs.",
          "They went quietly. I think they were glad. The satyrs weren't.",
          R(27, ("Sentinel's Moonless Glaive", "main_hand", "of the Assassin", None, "polearm", "Polearm (Agi/Hit/Crit)"),
            ("Vigil Plate Girdle", "waist", "of the Defender", "plate", None, "Plate Belt (Sta/Def/Dodge)"),
            ("Moonlace Gloves", "hands", "of the Invoker", "cloth", None, "Cloth Gloves (Int/SP/Crit)")),
          nxt="hz_glade_priestess"),
        Q("hz_glade_priestess", "The Unlit Priestess", "hz_glade_ithrael", mg, 28,
          [{"type": "kill", "target": "The Unlit Priestess", "count": 1}, {"type": "kill", "target": "Shade of the Sentinel", "count": 4}],
          "I've read it now. A priestess here prayed to Elune for something she shouldn't have, and "
          "Elune turned away, and the moon has not shone on this glade since.\n\nShe's still in "
          "the shrine at the north end, still praying. Go with friends and give her an answer.",
          "North, to the sealed shrine. Bring friends. She won't stop praying long enough to talk.",
          "The clouds are thinning. Is that... look. Look up.\n\nThank you. Take whatever you like.",
          R(28, ("Moonrise Bow", "ranged", "of the Sharpshooter", None, "bow", "Bow (Agi/AP/Hit)"),
            ("Priestess-Bane Breastplate", "chest", "of the Champion", "plate", None, "Plate Chest (Str/Sta/Def)"),
            ("Mantle of the First Moonrise", "shoulder", "of the Prophet", "cloth", None, "Cloth Shoulders (Int/Spi/Healing)"),
            ("Nightstalker Leggings", "legs", "of the Monkey", "leather", None, "Leather Legs (Agi/Sta)")),
          elite=True),
        # ------------------------------------------------------------------ The Stormcrag
        Q("hz_storm_rams", "Rams and Wings", "hz_storm_halvard", sc, 36,
          [{"type": "kill", "target": "Thunderhide Ram", "count": 6}, {"type": "kill", "target": "Stormcrag Harpy", "count": 6}],
          "Halvard Grey. I chase storms. This one never moves, which makes it either the easiest "
          "storm in the world to study or the most dangerous.\n\nThe rams charge anything that "
          "moves, and the harpies nest in the east ring. Six of each, so I can set up my rods.",
          "The rams are on the crag path. The harpies nest east, in the ring.",
          "My rods are up. Now we wait for the lightning. We won't wait long.",
          R(36, ("Stormchaser's Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Ram-Horn Helm", "head", "of the Bear", "plate", None, "Plate Helm (Str/Sta)"),
            ("Windproof Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)")),
          nxt="hz_storm_shards"),
        Q("hz_storm_shards", "Bottled Lightning", "hz_storm_halvard", sc, 37,
          [{"type": "fetch", "target": "storm_shard", "count": 8}],
          "The stormlings carry shards with lightning still inside. If I can read eight of them I "
          "can tell you what's calling the storm.\n\nThey're thickest up on the thunder table.",
          "North, on the thunder table. They'll shock you. That's how you know it's working.",
          "It's the stone. The big one, at the very top. The storm isn't sitting here. It's being called.",
          R(37, ("Lightning-Rod Staff", "main_hand", "of the Invoker", None, "staff", "Staff (Int/SP/Crit)"),
            ("Thunderwool Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Insulated Bracers", "wrist", "of the Defender", "plate", None, "Plate Bracers (Sta/Def/Dodge)")),
          nxt="hz_storm_stone"),
        Q("hz_storm_stone", "The Calling Stone", "hz_storm_halvard", sc, 38,
          [{"type": "kill", "target": "The Calling Stone", "count": 1}, {"type": "kill", "target": "Stone-Circle Warden", "count": 5}],
          "The stone at the top calls the storm, and the wardens in the rings keep anyone from "
          "getting to it. Somebody made them for that. Somebody wanted this storm.\n\nBreak the "
          "stone. Bring people who don't mind being struck by lightning.",
          "North, to the very top of the crag. Bring friends. Don't wear anything metal. Joking. Mostly.",
          "Look at that. Blue sky. First time in a hundred years, the old books say.\n\nYou earned this.",
          R(38, ("Stormbreaker", "main_hand", "of the Gladiator", None, "sword_2h", "Two-Hand Sword (Str/Hit/Crit)"),
            ("Crag-Warden's Shield", "off_hand", None, None, "shield", "Shield (Sta/Block)"),
            ("Robes of the Clearing Sky", "chest", "of the Sorcerer", "cloth", None, "Cloth Robe (Int/Sta/SP)"),
            ("Stormstrider Leggings", "legs", "of the Assassin", "leather", None, "Leather Legs (Agi/Hit/Crit)")),
          elite=True),
        # ------------------------------------------------------------------ The Ashen Orchard
        Q("hz_orchard_rows", "The Grey Rows", "hz_orchard_marta", ao, 9,
          [{"type": "kill", "target": "Orchard Scarecrow", "count": 6}, {"type": "kill", "target": "Orchard Ghoul", "count": 6}],
          "I'm Marta. My family grew apples here before the plague. I died in that house over "
          "there, and when I woke up I walked straight back. Funny, that.\n\nThe scarecrows don't "
          "know me any more and the ghouls never did. Six of each, if you would.",
          "The grey rows west of the gate. The scarecrows only look like they're not moving.",
          "Thank you. I walked the rows just now. My father planted those.",
          R(9, ("Orchard-Hand Gloves", "hands", "of the Monkey", "leather", None, "Leather Gloves (Agi/Sta)"),
            ("Pruning Knife", "main_hand", "of the Tiger", None, "dagger", "Dagger (Str/Agi)"),
            ("Grey Apron", "chest", "of the Owl", "cloth", None, "Cloth Robe (Int/Spi)")),
          nxt="hz_orchard_cider"),
        Q("hz_orchard_cider", "The Cider House", "hz_orchard_marta", ao, 10,
          [{"type": "kill", "target": "Plague Picker", "count": 6}, {"type": "kill", "target": "Rotfruit Bat", "count": 6}],
          "The pickers in the cider house are still pressing apples. Plagued apples. Somebody is "
          "going to drink that one day.\n\nStop the pickers, and the bats that eat the fallen "
          "fruit and carry it off. Six of each.",
          "The cider house, east. The bats are everywhere. Look up.",
          "No more cider. I never thought I'd be glad to say that.",
          R(10, ("Cider-Press Bracers", "wrist", "of the Bear", "mail", None, "Mail Bracers (Str/Sta)"),
            ("Bat-Wing Mantle", "shoulder", "of the Eagle", "cloth", None, "Cloth Shoulders (Int/Sta)"),
            ("Orchard Walker's Boots", "feet", "of the Wolf", "leather", None, "Leather Boots (Agi/Spi)")),
          nxt="hz_orchard_bramley"),
        Q("hz_orchard_bramley", "Old Bramley", "hz_orchard_marta", ao, 11,
          [{"type": "kill", "target": "Old Bramley", "count": 1}, {"type": "kill", "target": "Orchard Scarecrow", "count": 4}],
          "My father made the first scarecrow and named it Bramley after the apple. It stands under "
          "the old tree now with a scythe, and the plague's in it, and it doesn't stop.\n\nPlease "
          "put it down. Take friends. It was built to keep things away, and it's good at it.",
          "North, under the old tree. Bring friends. It's bigger than it was.",
          "He's down. Father would have hated what it became. Thank you.\n\nTake something. I've "
          "no use for any of it now.",
          R(11, ("Bramley's Scythe", "main_hand", "of the Bear", None, "polearm", "Polearm (Str/Sta)"),
            ("Old Tree Helm", "head", "of the Defender", "plate", None, "Plate Helm (Sta/Def/Dodge)"),
            ("Orchard Keeper's Robe", "chest", "of the Prophet", "cloth", None, "Cloth Robe (Int/Spi/Healing)"),
            ("Crowstalker Hood", "head", "of the Monkey", "leather", None, "Leather Helm (Agi/Sta)")),
          elite=True),
        # ------------------------------------------------------------------ The World-Root Hollow
        Q("hz_root_listen", "What the Roots Remember", "hz_root_ashka", wr, 18,
          [{"type": "kill", "target": "Lost Rootspeaker", "count": 5}, {"type": "kill", "target": "Heartwood Spider", "count": 6}],
          "I'm Ash'ka. Koji'ra's grandmother. I told her about this tree when she was small, and then "
          "I came to find it myself, and it kept me. I don't mind. It's beautiful down here.\n\nThe "
          "Darkspear who followed me down stopped listening to the roots and started speaking for them. "
          "They're wrong about what the tree wants. Quiet five of them, and the spiders that nest in "
          "the galleries.",
          "Through the amber hollows and out along the roots. The spiders like the dark places between.",
          "Listen. Hear that? That's the tree, not them. It's been a long time.",
          R(18, ("Rootspeaker's Mantle", "shoulder", "of the Prophet", "cloth", None, "Cloth Shoulders (Int/Spi/Healing)"),
            ("Amber-Hollow Leggings", "legs", "of the Monkey", "leather", None, "Leather Legs (Agi/Sta)"),
            ("Heartwood Bracers", "wrist", "of the Champion", "plate", None, "Plate Bracers (Str/Sta/Def)")),
          nxt="hz_root_amber"),
        Q("hz_root_amber", "The Sap-Mother", "hz_root_ashka", wr, 19,
          [{"type": "kill", "target": "Amberheart, the Sap-Mother", "count": 1}],
          "In the heartwood there's a pool of sap that woke up. Amberheart. She was meant to feed the "
          "tree and she's started keeping it all for herself, and the tree is getting hungry.\n\nShe'll "
          "seal you in amber if she can. Bring friends who can cut you out.",
          "The heartwood, in the middle of everything. You'll know it by the light.",
          "The sap's running again. Can you feel it? Warm, all the way down.",
          R(19, ("Sap-Mother's Lantern", "off_hand", "of the Invoker", None, "tome", "Tome (Int/SP/Crit)"),
            ("Ambershell Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
            ("Glowroot Jerkin", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)")),
          nxt="hz_root_father", elite=True),
        Q("hz_root_father", "The Root-Father", "hz_root_ashka", wr, 19,
          [{"type": "kill", "target": "The Root-Father", "count": 1}, {"type": "kill", "target": "Gnarl the Unburied", "count": 1}],
          "At the very bottom of the tree, which is the top of everything down here, the oldest root "
          "of all has woken up. The Root-Father. He was here before the isles were. He's angry that "
          "anyone found him.\n\nAnd old Gnarl, out in the knotted dark, has been feeding him. Put "
          "them both back to sleep. Not alone. Never alone, not down here.",
          "Up through the knotted deep to the root-father's bed. Gnarl lurks off to the west.",
          "He's sleeping. The whole tree just sighed. Did you hear it?\n\nTake this. Then go and "
          "tell my granddaughter I'm happy here. She'll want to know.",
          R(20, ("Root-Father's Splinter", "main_hand", "of the Vanquisher", None, "polearm", "Polearm (Str/AP/Hit)"),
            ("Crown of the World-Root", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
            ("Heartwood Aegis", "off_hand", None, None, "shield", "Shield (Sta/Block)"),
            ("Treewalker Hood", "head", "of the Assassin", "leather", None, "Leather Helm (Agi/Hit/Crit)"), rarity="epic"),
          elite=True),
        # ------------------------------------------------------------------ The Palimpsest Vault
        Q("hz_vault_quiet", "Nothing Left to Read", "hz_vault_librarian", pv, 44,
          [{"type": "kill", "target": "Palimpsest Wraith", "count": 6}, {"type": "kill", "target": "Erasure", "count": 6}],
          "I was the librarian here. Before the Bloom. Before the Scourge. Before most things. I "
          "stayed because someone has to know where everything is.\n\nThe wraiths are what's left "
          "of the books the Bloom wrote over. The erasures are what's left of the readers. Give them "
          "rest. Six of each.",
          "The outer stacks. Go round. Everything down here goes round.",
          "Quieter. You can almost hear the pages turning. That's a good sound, down here.",
          R(44, ("Librarian's Reading Spectacles", "head", "of the Sorcerer", "cloth", None, "Cloth Helm (Int/Sta/SP)"),
            ("Vault-Walker's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Bookbinder's Gauntlets", "hands", "of the Juggernaut", "plate", None, "Plate Gloves (Sta/Armor/Parry)")),
          nxt="hz_vault_pages"),
        Q("hz_vault_pages", "The Pages Underneath", "hz_vault_librarian", pv, 45,
          [{"type": "fetch", "target": "unwritten_page", "count": 8}],
          "The scholars drowned in the ink carry pages scraped clean. But a scraped page remembers. "
          "Bring me eight and I'll read what was on them first.\n\nThey walk the inner shelves. "
          "You'll have to find the way in. The gates are never where you'd want them.",
          "The inner shelves. The gate into each ring is on a different side. Walk round.",
          "Here. Under the Bloom's writing, under the one before that. A name. The Keeper's. He's "
          "still here, at the top, still trying to finish the first page.",
          R(45, ("Ink-Stained Quill Blade", "main_hand", "of the Assassin", None, "dagger", "Dagger (Agi/Hit/Crit)"),
            ("Vellum Wraps", "wrist", "of the Invoker", "cloth", None, "Cloth Bracers (Int/SP/Crit)"),
            ("Shelf-Warden's Girdle", "waist", "of the Defender", "plate", None, "Plate Belt (Sta/Def/Dodge)")),
          nxt="hz_vault_keeper"),
        Q("hz_vault_keeper", "The First Page", "hz_vault_librarian", pv, 46,
          [{"type": "kill", "target": "The Keeper of the First Page", "count": 1}, {"type": "kill", "target": "The Last Editor", "count": 1}],
          "The Keeper has been trying to finish the first page for longer than there have been "
          "people to read it. The Editor at the heart of the vault strikes out every word he writes. "
          "They will never finish. And while they try, nothing down here can rest.\n\nEnd it. Both "
          "of them. Take everyone you trust.",
          "The Editor sits at the heart of the rings. The Keeper reads alone, beyond the top of the vault.",
          "It's finished. Not the page. The trying.\n\nTake one of these. I've been keeping them for "
          "whoever finally did it.",
          R(46, ("The Closing Line", "main_hand", "of the Invoker", None, "staff", "Staff (Int/SP/Crit)"),
            ("Folio-Plate Breastplate", "chest", "of the Champion", "plate", None, "Plate Chest (Str/Sta/Def)"),
            ("Margin-Runner's Jerkin", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
            ("First-Edition Robes", "chest", "of the Prophet", "cloth", None, "Cloth Robe (Int/Spi/Healing)"), rarity="epic"),
          elite=True),
        # ------------------------------------------------------------------ The Weeping Pines
        Q("hz_pines_webs", "The Hanging Wood", "hz_pines_ilsabet", wp, 17,
          [{"type": "kill", "target": "Gloom Spider", "count": 8}],
          "I'm Ilsabet. I came here to study the mere and I've stayed because I can't leave it "
          "unfinished.\n\nThe spiders in the west wood hang their kills in the pines, and then the "
          "kills come down again on their own. I'd like fewer of both.\n\nEight spiders. The wood "
          "west of the track.",
          "West of the track, where the pines are thickest. Look up before you look down.",
          "Quieter. I can hear the water again, which isn't better, but at least I know where it is.",
          R(17, ("Gloomsilk Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Pine-Needle Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)"),
            ("Webcutter", "main_hand", "of the Tiger", None, "sword_1h", "Sword (Str/Agi)")),
          nxt="hz_pines_water"),
        Q("hz_pines_water", "Mere-Water", "hz_pines_ilsabet", wp, 18,
          [{"type": "fetch", "target": "vial_of_mere_water", "count": 6}],
          "The wraiths at the mere are made of it. The water, I mean. If you break one apart there's "
          "a little left that won't drain away, and that's what I need. It remembers things, and I "
          "want to know what.\n\nSix vials. The wraiths keep to the mere and the shrine above it.",
          "The mere, and the shrine north of it. Don't drink any. I know you weren't going to.",
          "Six. Hold one up to the light. See the shapes? Those are the pines, from before.\n\nThank "
          "you. Truly.",
          R(18, ("Mere-Dipped Wand", "main_hand", "of the Necromancer", None, "wand", "Wand (Int/Sta/Hit)"),
            ("Stillwater Coif", "head", "of the Eagle", "mail", None, "Mail Helm (Int/Sta)"),
            ("Drowned Copse Girdle", "waist", "of the Bear", "plate", None, "Plate Belt (Str/Sta)")),
          nxt="hz_pines_weeping"),
        Q("hz_pines_weeping", "What Weeps", "hz_pines_ilsabet", wp, 18,
          [{"type": "kill", "target": "Weeping Worgen", "count": 8},
           {"type": "kill", "target": "Rotbark Treant", "count": 4}],
          "The worgen here don't hunt. They walk the track and weep, and if you get between one and "
          "the water it'll tear you apart to get past. The trees in the drowned copse have started "
          "doing the same.\n\nI've read enough to know they're not the cause. But they're in the way "
          "of the cause. Eight worgen and four of the rotbarks.",
          "The track, and the copse east of the mere. They won't stop crying. Don't let it get to you.",
          "It's not the worgen. It never was. It's her.",
          R(18, ("Weeping Hide Jerkin", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Rotbark Buckler", "off_hand", None, None, "shield", "Shield (Sta/Block)"),
            ("Mourner's Sash", "waist", "of the Physician", "cloth", None, "Cloth Belt (Sta/Int/Healing)")),
          nxt="hz_pines_widow"),
        Q("hz_pines_widow", "The Widow of the Mere", "hz_pines_ilsabet", wp, 19,
          [{"type": "kill", "target": "The Widow of the Mere", "count": 1},
           {"type": "kill", "target": "Mere Wraith", "count": 5}],
          "She drowned herself in the mere after the pines died, and she took the wood with her. "
          "That's what the vials showed me. Everything here weeps because she does.\n\nShe rises "
          "out of the water when the fog's thickest, with her wraiths round her. I can't fight her. "
          "You can't either, not alone. Bring people who aren't afraid of crying things.",
          "The mere. Wait for the fog. Bring friends, and don't listen when she says your name.",
          "The fog's thinning. I can see the far shore.\n\nI think I can go home now. Take this. "
          "I won't need it where I'm going.",
          R(19, ("Widow's Lament", "main_hand", "of the Invoker", None, "staff", "Staff (Int/SP/Crit)"),
            ("Fogpiercer Bow", "ranged", "of the Sharpshooter", None, "bow", "Bow (Agi/AP/Hit)"),
            ("Mere-Guard Breastplate", "chest", "of the Champion", "plate", None, "Plate Chest (Str/Sta/Def)"),
            ("Stillwater Cowl", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)")),
          elite=True),
        # ------------------------------------------------------------------ The Painted Springs
        Q("hz_springs_herd", "The Herd Comes First", "hz_springs_dempsey", ps, 31,
          [{"type": "kill", "target": "Basin Wolf", "count": 8}, {"type": "kill", "target": "Basin Grizzly", "count": 4}],
          "Walt Dempsey. I was a ranger at Yellowstone for thirty-one years, and three years ago a piece "
          "of it came through with me. Not the whole park. This basin, the herd, the pools, and me.\n\n"
          "The wolves and the bears came too, and that's fine, that's how it's meant to work. But "
          "they've got nowhere to roam in here, so they're taking calves faster than the herd can "
          "drop them. Thin out the wolves and the grizzlies in the burnt timber before there's no "
          "herd left to protect.",
          "The wolves run the grazing flats. The bears are up in the burnt lodgepoles, north-east.",
          "I never thought I'd ask anybody to do that. Back home it would've cost me my badge. In "
          "here it's the only way the herd makes it to spring.",
          R(31, ("Ranger's Waxed Duster", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Bison-Hair Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Back-Country Belt", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
          nxt="hz_springs_beads"),
        Q("hz_springs_beads", "What the Water Carries", "hz_springs_dempsey", ps, 32,
          [{"type": "fetch", "target": "spring_heart_bead", "count": 8}],
          "The pools are wrong. They were always hot, but since the Integration they're hotter than "
          "any spring I ever logged, and the colours have started moving outward a little every week.\n\nThe steam "
          "things and the mud things carry beads of sinter in them, set from the same water. Bring "
          "me a handful and I'll work out how hot it is down there and how fast it's rising.",
          "The scaldlings are round the painted pools and the steaming mouth. The mud shamblers keep to the mud pots in the north-west.",
          "Over four hundred degrees, and rising. That's not a spring any more, that's a vent. And "
          "it's all feeding the big geyser at the north end.",
          R(32, ("Sinter-Bead Necklace", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
            ("Mudwalker Treads", "feet", "of the Defender", "mail", None, "Mail Boots (Sta/Def/Dodge)"),
            ("Thermometer Rod", "main_hand", "of the Physician", None, "mace_1h", "Mace (Int/Healing)")),
          nxt="hz_springs_clockwork"),
        Q("hz_springs_clockwork", "Eruption Schedule", "hz_springs_dempsey", ps, 33,
          [{"type": "kill", "target": "The Clockwork", "count": 1}, {"type": "kill", "target": "Scaldling", "count": 5}],
          "Back home there was a geyser you could set your watch by. This one used to be the same, "
          "and now it's woken up and it's thinking. It goes off whenever someone comes near it, and "
          "every time it does, the pools get hotter.\n\nIt has to be put out. I don't know how you "
          "put out a geyser, but I've seen what you can do. Take people with you. It doesn't go off "
          "once, it keeps going off.",
          "The cone at the north end of the basin. You'll hear it before you see it. Bring friends.",
          "It's quiet. First time in three years it's quiet.\n\nThe pools will cool now, slowly. "
          "The colours will come back in from the edges, the way they used to.",
          R(33, ("Old Faithless", "main_hand", "of the Vanquisher", None, "mace_2h", "Two-Handed Mace (Str/Crit)"),
            ("Geyserwatch Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Steamproof Spaulders", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
            ("Cowl of the Quiet Basin", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
            ("Ranger's Backcountry Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
          elite=True),
        Q("hz_springs_bull", "Old Thunder", "hz_springs_dempsey", ps, 33,
          [{"type": "kill", "target": "Old Thunder, the Herd Bull", "count": 1}],
          "There's one more thing, and I've been putting it off.\n\nThe herd bull. He was old when he "
          "came through, and the heat in this place has got into him. He doesn't lead the herd any "
          "more, he goes through it, calves and all. I've watched it for a month hoping he'd settle. "
          "He won't.\n\nI can't do it myself. I tried, and I couldn't make my hands work. Make it quick.",
          "He grazes the flats east of the river. You'll know him. He's the size of a wagon.",
          "That's it, then.\n\nOne of the young bulls is already standing where he used to stand. "
          "That's how it goes. I'll be alright. Thank you for doing it so I didn't have to.",
          R(33, ("Horn-Hafted Glaive", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
            ("Herd-Keeper's Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
            ("Wool-Lined Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
        # ------------------------------------------------------------------ The Coal Forest
        Q("hz_coal_air", "Thick Air", "hz_coal_vesna", cf, 32,
          [{"type": "kill", "target": "Griffinfly", "count": 8}, {"type": "kill", "target": "Hunched Stalker", "count": 5}],
          "Vesna Orlova. I taught palaeobotany in Perm, before. I've been down here since the ground "
          "opened under Walt's basin, a year after the Integration, and I still don't know how this place can exist.\n\nThis is the "
          "Carboniferous. Three hundred million years ago, before there were flowers, when the air "
          "had so much oxygen in it that insects grew to the size of dogs. Those are griffinflies "
          "over the water, and those things in the ferns are worse. They've found my camp. Kill "
          "enough of the flies and the stalkers that I can get back to work.",
          "The flies hunt over the open water to the east. The stalkers hide in the scale-tree stand in the west.",
          "Thank you. Did you see the wings on those flies? I've only ever seen them pressed flat in "
          "shale. Watching them move is a gift, even when they're trying to eat me.",
          R(32, ("Fernwader's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Pressed-Leaf Bracers", "wrist", "of the Invoker", "cloth", None, "Cloth Bracers (Int/SP/Crit)"),
            ("Swamp-Iron Gauntlets", "hands", "of the Defender", "plate", None, "Plate Gloves (Sta/Def/Dodge)")),
          nxt="hz_coal_seam"),
        Q("hz_coal_seam", "Coal Before Coal", "hz_coal_vesna", cf, 33,
          [{"type": "fetch", "target": "living_coal", "count": 6}],
          "Every lump of coal on the other world started as a forest like this one, dead and pressed down "
          "for longer than anyone can imagine. The half-coal shamblers are that halfway. They're forest "
          "that started becoming coal and got up again.\n\nThey carry living coal in them. Bring me "
          "what you can find. If I can date them, I'll know whether this forest is a memory or whether it's "
          "actually still happening down here.",
          "The shamblers are thickest round the coal seam in the north-west, and on the way up to the first grove.",
          "It's still happening. This isn't a fossil come back to life. It's the real thing, still "
          "growing, still dying, still pressing down into coal under our feet.\n\nAnd it has a heart. "
          "Everything here grows toward the grove at the north end.",
          R(33, ("Living Coal Pendant", "neck", "of the Physician", None, None, "Necklace (Int/Healing)"),
            ("Peat-Black Cloak", "back", "of the Tiger", None, None, "Cloak (Str/Agi)"),
            ("Scale-Bark Girdle", "waist", "of the Hunt", "mail", None, "Mail Belt (Agi/Int/AP)")),
          nxt="hz_coal_green"),
        Q("hz_coal_green", "The Green Before", "hz_coal_vesna", cf, 34,
          [{"type": "kill", "target": "The Green Before", "count": 1}, {"type": "kill", "target": "The Thousand-Leg", "count": 1}],
          "There's something at the heart of the grove. The forest grows toward it and it pulls the "
          "forest back down into the coal. It's the whole age in one place. And there's a millipede "
          "as long as a wagon train coiled round the seam it feeds from.\n\nI need you to end both "
          "of them. Not because they're evil. Because the forest is pushing upward, into Walt's "
          "basin, and if it keeps going it'll come up through Stonetalon like it was never gone. "
          "Take people with you. A lot of them.",
          "The thousand-leg is in the coal seam, north-west. The grove is at the very north. Go together.",
          "The air's thinner already. Can you feel it?\n\nThe forest won't die. It'll just stop "
          "pushing. It'll go back to being what it should be, a place that's hard to find and "
          "harder to leave. I think I'll stay a while longer. Take something. You earned it.",
          R(34, ("Carboniferous Cleaver", "main_hand", "of the Bear", None, "axe_2h", "Two-Handed Axe (Str/Sta)"),
            ("Mantle of the Coal Age", "shoulder", "of the Sorcerer", "cloth", None, "Cloth Shoulders (Int/SP)"),
            ("Swamp-Strider's Jerkin", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
            ("Deep-Time Hauberk", "chest", "of the Owl", "mail", None, "Mail Chest (Int/Spi)"),
            ("Mireward Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)")),
          elite=True),
    ]


# ============================================================================== BUILD
def build():
    kits, creatures, loot = {}, {}, {"_notes": (
        "Hidden zones' bosses (tools/build_hidden_content.py). Item level is the boss's level + 5; "
        "every boss drops two of these (world/hidden_zones multi_drop); from level 30 one of them is "
        "a one-of-a-kind epic. Kyle, 14 Nov 2026: 'they drop at 4 to 5 ilvl and can have unique "
        "epics above level 30.'")}
    registry = {}
    enc = json.loads((DATA / "creatures/encounters.json").read_text(encoding="utf-8"))
    for zname, z in ZONES.items():
        names = []
        for cname, (tmpl, lvl, boss, sprite, abilities) in z["creatures"].items():
            kid = "hidden_" + "".join(ch for ch in cname.lower().replace(" ", "_") if ch.isalnum() or ch == "_")
            kits[kid] = kit(lvl, boss, abilities)
            d = {"template": tmpl, "level_range": [lvl, lvl], "ability_kit": kid}
            if boss:
                d.update({"is_boss": True, "boss_multiplier": 2.5})
            creatures[cname] = d
            names.append(cname)
        table = {n: (0 if z["creatures"][n][2] else z["weights"].get(n, 1)) for n in names}
        if z["kind"] == "layer" or (z["kind"] == "frontier" and z.get("frontier_type") == "deep"):
            region = enc["zones"].setdefault(z["region"], {})
            region.setdefault("caves", {})[zname] = {"name": zname, "creatures": table}
        else:
            enc["zones"][zname] = z["encounters"](table) if callable(z.get("encounters")) else z["encounters"]
        for boss, items in z["loot"].items():
            lvl = z["creatures"][boss][1]
            pool = []
            for it in items:
                iname, slot, suffix, flavor, armor, weapon = it[:6]
                rarity = it[6] if len(it) > 6 else "rare"
                ilvl = lvl + (8 if z["kind"] == "frontier" else 5)
                kw = {}
                if armor:
                    kw["armor_type"] = armor
                if weapon:
                    kw["weapon_type"] = weapon
                if rarity == "epic" and z["kind"] != "frontier":
                    assert lvl >= 30, f"{iname}: unique epics only from level 30 (Kyle)"
                pool.append(whole(make(iname, slot, suffix or "of the Bear", ilvl, flavor, rarity=rarity,
                                       req=max(1, lvl - 2), **kw)))
            loot[boss] = pool
        registry[zname] = {"kind": z["kind"], "parent": z["parent"], "levels": list(z["levels"]),
                           "region": z.get("region"),
                           **({"frontier_type": z["frontier_type"]} if z.get("frontier_type") else {}),
                           "bosses": [n for n in names if z["creatures"][n][2]],
                           "multi_drop": 2,
                           # Kyle: "Boss can have epic drop anywhere between 5% to 8% for now."
                           "epic_chance": 0.08 if z["kind"] == "frontier" else 0.05}
        for ex in z.get("extra_registry", {}).items():
            registry[zname][ex[0]] = ex[1]
    return kits, creatures, loot, registry, enc


def write_people():
    """The givers (ambient_npcs.json), their quests (data/quests/hidden_zones.json) and the quest
    items' sources (data/creatures/quest_drops.json)."""
    from tools.handbuilt_skull_zones import GIVERS as _G
    from tools.handbuilt_hidden_layers import GIVERS as _G2
    GIVERS = dict(_G, **_G2)
    p = DATA / "npcs/ambient_npcs.json"
    doc = json.loads(p.read_text(encoding="utf-8"))
    lst = doc if isinstance(doc, list) else doc["npcs"]
    lst[:] = [n for n in lst if not str(n.get("npc_id", "")).startswith("hz_")]
    for nid, n in NPCS.items():
        zone, x, y = GIVERS[nid]
        lst.append({"npc_id": nid, "name": n["name"], "zone": zone.lower().replace(" ", "_").replace("'", ""),
                    "x": x, "y": y, "greeting": n["greeting"], "facing": "down", "race": n["race"],
                    "gender": n["gender"], "appearance_variant": n.get("variant", 3)})
    p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    fresh = (quests() + plaguelands_quests() + worldtree_quests() + caelora_quests() + lowfold_quests() + sky124_quests()
             + winterspring_quests() + wetlands_hidden_quests() + badlands_hidden_quests() + gorge_hidden_quests()
             + steppes_hidden_quests() + sea_hidden_quests() + desolace_hidden_quests() + ungoro_hidden_quests()
             + silithus_hidden_quests() + homebrew_hidden_quests() + homebrew_hidden_quests_2() + homebrew_hidden_quests_3() + homebrew_hidden_quests_4() + homebrew_hidden_quests_5())
    try:
        prev = json.loads((DATA / "quests/hidden_zones.json").read_text(encoding="utf-8"))["quests"]
    except (OSError, ValueError, KeyError):
        prev = []
    if prev and not REBUILD:
        have = {q["quest_id"] for q in prev}
        fresh = prev + [q for q in fresh if q["quest_id"] not in have]
    (DATA / "quests/hidden_zones.json").write_text(json.dumps({"quests": fresh}, indent=2, ensure_ascii=False) + "\n",
                                                  encoding="utf-8")
    p = DATA / "creatures/quest_drops.json"
    doc = json.loads(p.read_text(encoding="utf-8"))
    for cname, (iid, iname, desc, chance) in DROPS.items():
        lst = [d for d in doc["drops"].get(cname, []) if d.get("item_id") != iid]
        lst.append({"item_id": iid, "name": iname, "category": "quest", "description": desc, "chance": chance})
        doc["drops"][cname] = lst
    p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


#: the ground a skull zone's herbs, ore and fish come from (data/gathering/node_pools.json key)
NODE_PARENT = {"The Saltgrave": "arathi_east", "The Glasswaste": "durotar", "The Weeping Pines": "silverpine_north",
               "The Tanglewood Shoals": "echo_isles", "The Drowned Idols": "northern_stranglethorn",
               "The Buried Caravan": "northern_tanaris", "The Sunken Kraal": "central_barrens",
               "The Moonless Glade": "ashenvale_west", "The Stormcrag": "arathi_central",
               "The Ashen Orchard": "western_tirisfal",
               "The Painted Springs": "stonetalon_west", "The Coal Forest": "stonetalon_west"}



# ============================================================================ THE PLAGUELANDS (16 Nov 2026)
# Kyle: "make TWO skull zones somewhere in the open world for plaguelands, I don't know which one or where", and
# "add a frontier open world on one of these skull zones... Skull zones should be fun, frontier zones should
# represent the essence of our game". Not to be told where any of them is.

ZONES["The Lanternmere"] = dict(
    kind="skull", parent="Western Plaguelands North", levels=(55, 58),
    creatures={
        "Mere Wisp": _creature("elemental_caster", 56, False, "ps_mere_wisp", DMG("Cold Light", sch="magic"),
                               DEB("Follow Me", intellect=-14, agility=-14), DMG("Gutter Out", 1.4, 3, "magic")),
        "Fen Drowned": _creature("undead_basic", 56, False, "ps_fen_drowned", DMG("Waterlogged Fist"),
                                 DOT("Fen Rot", 0.35, sch="nature"), DMG("Drag Under", 1.4, 3)),
        "Fenwatch Owl": _creature("beast_fast", 56, False, "ps_fen_owl", DMG("Talon"),
                                  DMG("Silent Stoop", 1.5, 3), DEB("Hoot in the Dark", agility=-16)),
        "Bogmaw Lurker": _creature("beast_large", 57, False, "ps_bog_lurker", DMG("Snap", 1.05),
                                   DOT("Held Under", 0.4, sch="physical"), BUF("Peat-Slick Hide", armor=60)),
        "Amani Barrow-Shade": _creature("undead_caster", 57, False, "ps_barrow_shade", DMG("Old Hex", sch="magic"),
                                        DOT("Barrow Curse", 0.4, sch="magic"), DEB("Bound to the Mound", agility=-18)),
        "Bog Hulk": _creature("elemental_bruiser", 57, False, "ps_bog_hulk", DMG("Peat Fist"),
                              DEB("Mire", agility=-18, armor=-30), BUF("Sodden", armor=70)),
        "The Lamplighter": _creature("undead_caster", 58, True, "ps_boss_lamplighter",
            DMG("Lantern Swing", sch="magic"), DMG("Every Light on the Mere", 1.0, 5, "magic"),
            DEB("Come Into the Water", intellect=-24, agility=-24), DOT("Cold Flame", 0.55, d=5),
            DMG("The Lamp Goes Out", 2.1, 4, "magic")),
        "Old Mother Sedge": _creature("elemental_bruiser", 58, True, "ps_boss_bog_hag",
            DMG("Root and Reed"), DMG("The Whole Bank Gives Way", 1.9, 4), DOT("Peat in the Lungs", 0.5, sch="nature", d=5),
            HEAL("Drinks the Mere", 2.0, 5), BUF("Moss Over Everything", armor=90)),
    },
    encounters=_skull_table("The Lanternmere", {"Fen Drowned": 2, "Mere Wisp": 2, "Fenwatch Owl": 1}, {
        "The Wisp-Lit Shallows": {"Mere Wisp": 3, "Fen Drowned": 2},
        "The Sunken Causeway": {"Fen Drowned": 3, "Bogmaw Lurker": 2},
        "Sedge Hollow": {"Bog Hulk": 3, "Bogmaw Lurker": 1, "Old Mother Sedge": 0},
        "The Barrow Isles": {"Amani Barrow-Shade": 3, "Fen Drowned": 1},
        "The Lamplighter's Rest": {"Mere Wisp": 3, "Amani Barrow-Shade": 1, "The Lamplighter": 0}}),
    weights={},
    loot={
        "The Lamplighter": [
            ("The Last Lantern", "off_hand", "of the Sorcerer", "It's never been lit, and it's never gone out.", None, "tome", "epic"),
            ("Lamplighter's Long Coat", "chest", "of the Hunt", "Still smells of lamp oil and the bottom of the mere.", "mail", None),
            ("Wick-Trimmer", "main_hand", "of the Assassin", "A little hooked blade for trimming wicks. It trims other things.", None, "dagger"),
            ("Cold-Flame Cowl", "head", "of the Invoker", "The hood glows faintly blue in the dark.", "cloth", None),
            ("Causeway Greaves", "legs", "of the Champion", "Amani bronze under the peat stain.", "plate", None),
        ],
        "Old Mother Sedge": [
            ("Sedgeheart Staff", "main_hand", "of the Prophet", "A staff of bog oak that put out reeds the winter you cut it.", None, "staff"),
            ("Peat-Pressed Leggings", "legs", "of the Monkey", "Supple as wet leather and twice as tough.", "leather", None),
            ("Mossback Pauldrons", "shoulder", "of the Defender", "There's still moss growing on them. It won't come off.", "plate", None),
            ("Reed-Woven Bracers", "wrist", "of the Owl", "Woven by someone with very old fingers.", "cloth", None),
            ("Bog-Iron Band", "ring", "of the Tiger", "Fished out of the mere with the finger still in it.", None, None),
        ],
    },
)

ZONES["The Long Winter"] = dict(
    kind="frontier", frontier_type="open", parent="The Lanternmere", region="Western Plaguelands North",
    levels=(57, 59),
    creatures={
        "Woolly Mammoth": _creature("beast_large", 58, False, "ps_woolly_mammoth", DMG("Tusk Sweep", 1.05),
                                    DMG("Trample", 1.5, 3), BUF("Winter Coat", armor=80)),
        "Woolly Rhinoceros": _creature("beast_large", 58, False, "ps_woolly_rhino", DMG("Horn"), DMG("Charge", 1.6, 3),
                                       DEB("Bowled Over", agility=-20)),
        "Dire Wolf": _creature("beast_fast", 57, False, "ps_dire_wolf", DMG("Bone-Cracking Bite"),
                               DEB("Hamstring", agility=-18), BUF("Hunting Howl", attack_power=26)),
        "Giant Elk": _creature("beast_basic", 57, False, "ps_giant_elk", DMG("Antler Rake"),
                               DMG("Trample", 1.4, 3), DEB("Rut Bellow", attack_power=-18)),
        "Cave Bear": _creature("beast_large", 58, False, "ps_cave_bear", DMG("Maul", 1.05), DMG("Swipe", 1.5, 3),
                               BUF("Den Rage", attack_power=30)),
        "Steppe Bison": _creature("beast_large", 57, False, "ps_steppe_bison", DMG("Gore"), DMG("Stampede", 1.5, 3),
                                  BUF("Shaggy Hide", armor=60)),
        "Mother of the Herd": _creature("beast_large", 59, True, "ps_boss_mammoth_matriarch",
            DMG("Tusks"), DMG("The Herd Turns", 1.0, 5), DMG("Trample the Snow", 1.3, 3),
            BUF("Twenty Winters of Fat", armor=100), DMG("Stands Over Her Calf", 2.0, 4)),
        "The Lion of the Painted Cave": _creature("beast_fast", 59, True, "ps_boss_cave_lion",
            DMG("Rake"), DMG("Out of the Dark", 1.9, 3), DOT("Opened Up", 0.6, sch="physical", d=4),
            DEB("Eyes in the Cave", agility=-26), DMG("Pounce", 1.3, 3)),
        "The Advancing Ice": _creature("elemental_bruiser", 59, True, "ps_boss_walking_glacier",
            DMG("Grinding Weight"), DMG("Calving", 1.0, 5, "magic"), DOT("Frostbite", 0.55, d=5),
            DMG("Crevasse", 1.3, 3), BUF("A Mile Thick", armor=110, magic_resistance=50),
            DMG("The Ice Moves", 2.2, 4)),
    },
    encounters=_skull_table("The Long Winter", {"Steppe Bison": 2, "Dire Wolf": 2, "Giant Elk": 1}, {
        "The Mammoth Road": {"Woolly Mammoth": 3, "Steppe Bison": 2, "Dire Wolf": 1},
        "The Frozen River": {"Dire Wolf": 3, "Giant Elk": 2},
        "The Bone-Hut Camp": {"Cave Bear": 2, "Dire Wolf": 2},
        "The Painted Cave": {"Cave Bear": 3, "The Lion of the Painted Cave": 0},
        "The Aurora Field": {"Woolly Mammoth": 3, "Woolly Rhinoceros": 2, "Mother of the Herd": 0},
        "The Ice Front": {"Woolly Rhinoceros": 3, "Giant Elk": 1, "The Advancing Ice": 0}}),
    weights={},
    loot={
        "Mother of the Herd": [
            ("Tusk of the Matriarch", "main_hand", "of the Bear", "Twelve feet of ivory, worn smooth where she swept the snow.", None, "polearm", "epic"),
            ("Mammoth-Wool Mantle", "shoulder", "of the Prophet", "Warmer than anything a loom ever made.", "cloth", None),
            ("Herd-Mother's Hide", "chest", "of the Defender", "Thick as a door and still warm.", "leather", None),
            ("Steppe-Strider Sabatons", "feet", "of the Champion", "Made for walking on snow that never melts.", "plate", None),
            ("Ivory Hunting Charm", "neck", "of the Hunt", "Carved by someone twenty thousand years ago, for luck.", None, None),
        ],
        "The Lion of the Painted Cave": [
            ("Cave Lion's Mane", "head", "of the Assassin", "The mane they painted on the wall, red and black.", "leather", None, "epic"),
            ("Ochre-Handprint Gauntlets", "hands", "of the Champion", "Somebody pressed a red hand to the steel, and it won't wash off.", "plate", None),
            ("Painted-Wall Robes", "chest", "of the Invoker", "Lion, horse and bison, chasing round the hem.", "cloth", None),
            ("Flint-Knapped Spear", "main_hand", "of the Monkey", "Flint on ash, bound with sinew. It's sharper than steel.", None, "polearm"),
            ("Fang of the First Hunt", "ring", "of the Wolf", "A lion's tooth, drilled and strung.", None, None),
        ],
        "The Advancing Ice": [
            ("Heart of the Glacier", "main_hand", "of the Sorcerer", "A staff of blue ice that's older than anyone's gods.", None, "staff", "epic"),
            ("Ice-Age Bulwark", "off_hand", "of the Defender", "Glacier ice that's been under so much weight it's harder than stone.", None, "shield", "epic"),
            ("Meltwater Hauberk", "chest", "of the Owl", "Cold to the touch on the hottest day.", "mail", None),
            ("Moraine Legplates", "legs", "of the Juggernaut", "Every stone the ice ever pushed is pressed into them.", "plate", None),
            ("Whiteout Wraps", "wrist", "of the Physician", "You can see through a blizzard in them.", "cloth", None),
            ("Frost-Rimed Longbow", "ranged", "of the Sharpshooter", "The string sings in the cold.", None, "bow"),
        ],
    },
)

ZONES["The Sunward Waystation"] = dict(
    kind="skull", parent="Eastern Plaguelands East", levels=(58, 60),
    creatures={
        "Sunward Lynx": _creature("beast_fast", 58, False, "ps_eversong_lynx", DMG("Claw"), DMG("Pounce", 1.5, 3),
                                  DEB("Rend", armor=-30)),
        "Sunward Mana Wyrm": _creature("beast_fast", 58, False, "ps_mana_wyrm", DMG("Arcane Nip", sch="magic"),
                                       DOT("Mana Burn", 0.4, sch="magic"), DEB("Drain", intellect=-16)),
        "Arcane Remnant": _creature("elemental_caster", 59, False, "ps_arcane_remnant", DMG("Arcane Bolt", sch="magic"),
                                    DMG("Arcane Burst", 1.4, 3, "magic"), BUF("Spell Shell", sch="magic", magic_resistance=40)),
        "Waystation Sentinel Shade": _creature("undead_warrior", 59, False, "ps_sentinel_shade", DMG("Ghostly Blade"),
                                               DMG("Sentinel's Strike", 1.4, 3), DEB("Halt", agility=-18)),
        "Breach Ghoul": _creature("undead_basic", 58, False, "ps_gaunt_ghoul", DMG("Claw"),
                                  DOT("Ghoul Rot", 0.4, sch="nature"), DMG("Frenzy", 1.4, 3)),
        "Breach Necromancer": _creature("humanoid_caster", 59, False, "ps_scourge_necromancer", DMG("Shadow Bolt", sch="magic"),
                                        DOT("Corruption", 0.45, sch="magic"), DEB("Weakness", attack_power=-24)),
        "Magister Aerith Dawnsong": _creature("undead_caster", 60, True, "ps_boss_magister",
            DMG("Arcane Lance", sch="magic"), DMG("Ward Pulse", 1.0, 5, "magic"), DOT("Sunfire", 0.55, d=5),
            DMG("Lance of Noon", 1.3, 3, "magic"), BUF("The Ward Holds", sch="magic", armor=60, magic_resistance=70),
            DMG("Afternoon Ends", 2.2, 4, "magic")),
        "The Breach-Gnawer": _creature("undead_warrior", 60, True, "ps_boss_breach_gnawer",
            DMG("Hook and Chain"), DMG("Gnaw", 1.9, 3), DOT("Bile", 0.55, sch="nature", d=5),
            DMG("Belly Burst", 1.0, 5, "nature"), BUF("Stitched Tight", armor=90)),
    },
    encounters=_skull_table("The Sunward Waystation", {"Sunward Lynx": 2, "Sunward Mana Wyrm": 2}, {
        "The Sunward Road": {"Sunward Lynx": 3, "Sunward Mana Wyrm": 2},
        "The Waystation": {"Arcane Remnant": 3, "Waystation Sentinel Shade": 2, "Magister Aerith Dawnsong": 0},
        "The Ranger's Rest": {"Waystation Sentinel Shade": 3, "Sunward Lynx": 1},
        "The Glimmering Wood": {"Sunward Mana Wyrm": 3, "Arcane Remnant": 2},
        "The Breach": {"Breach Ghoul": 3, "Breach Necromancer": 2, "The Breach-Gnawer": 0}}),
    weights={},
    loot={
        "Magister Aerith Dawnsong": [
            ("Wardkeeper's Rod", "main_hand", "of the Prophet", "The last thing holding the afternoon in place.", None, "mace_1h", "epic"),
            ("Robes of the Long Afternoon", "chest", "of the Invoker", "Gold thread that never fades in the sun.", "cloth", None),
            ("Sunward Sentinel's Cuirass", "chest", "of the Champion", "Elven plate, light as mail.", "plate", None),
            ("Wardstone Pendant", "neck", "of the Sorcerer", "A chip of wardstone, still warm with the spell.", None, None),
            ("Ranger-Captain's Boots", "feet", "of the Monkey", "Soft-soled, for walking a road for a thousand years.", "leather", None),
        ],
        "The Breach-Gnawer": [
            ("Gnawer's Hook", "main_hand", "of the Vanquisher", "It's been chewing on the ward for a year. Now it chews on other things.", None, "axe_2h"),
            ("Stitched Hide Spaulders", "shoulder", "of the Hunt", "Don't ask whose hide.", "mail", None),
            ("Breach-Warden Girdle", "waist", "of the Defender", "Taken off the last ranger who held the breach.", "plate", None),
            ("Plague-Proof Wraps", "hands", "of the Physician", "Waxed linen that nothing gets through.", "cloth", None),
            ("Sealing Band", "ring", "of the Eagle", "It closes the breach in you, a little.", None, None),
        ],
    },
)

NPCS["hz_lanternmere_sami"] = dict(name="Sami Halonen", zone="The Lanternmere", race="human", gender="male",
                                   greeting="Walk where the moss is grey, not where it's green. Green moss floats. I "
                                            "spent twenty years in the bogs outside Oulu and this one still scares me.")
NPCS["hz_winter_ana"] = dict(name="Dr. Ana Vukovic", zone="The Long Winter", race="human", gender="female",
                             greeting="Keep your voice down and your hands where the mammoths can see them. They're "
                                      "not used to people. Nobody's been here for twenty thousand years.")
NPCS["hz_sunward_lirael"] = dict(name="Lirael Brightwater", zone="The Sunward Waystation", race="blood_elf",
                                 gender="female",
                                 greeting="You came through the ward? Then it's weaker than I thought. Stay on the "
                                          "road, keep out of the light at the north end, and don't go near the "
                                          "Magister.")

DROPS["Mere Wisp"] = ("wisp_light", "Captured Wisp-Light", "A cold blue light shut in a jar. It keeps trying to "
                                                           "lead you somewhere.", 0.75)
DROPS["Cave Bear"] = ("red_ochre", "Lump of Red Ochre", "A lump of red earth from a cave bear's den. It stains "
                                                        "everything it touches, and it always has.", 0.75)
DROPS["Arcane Remnant"] = ("wardstone_shard", "Wardstone Shard", "A sliver of a wardstone, humming with a spell "
                                                                 "that's very tired.", 0.75)
NODE_PARENT.update({"The Lanternmere": "western_plaguelands_north", "The Long Winter": "western_plaguelands_north",
                    "The Sunward Waystation": "eastern_plaguelands_east"})


def plaguelands_quests():
    lm, lw, sw = "the_lanternmere", "the_long_winter", "the_sunward_waystation"
    return [
        # ------------------------------------------------------------------ The Lanternmere
        Q("hz_lanternmere_lights", "Lights Over the Water", "hz_lanternmere_sami", lm, 56,
          [{"type": "kill", "target": "Mere Wisp", "count": 8}, {"type": "kill", "target": "Fen Drowned", "count": 6}],
          "Sami Halonen. I studied peat bogs in Finland for twenty years, back home, and I've never seen one like this. "
          "The plague went all the way round it and never came in.\n\nBut the lights did. Every Mere Wisp out there "
          "drifts over the water at dusk, and whoever follows one walks into the mere and comes back up a Fen "
          "Drowned. I've lost two travellers that way this month. Put the lights out, and the drowned with them.",
          "The wisps drift over the shallows south of the causeway. The drowned walk out of the meres after them.",
          "That's quieter. Back home we called them will-o'-the-wisps and said they were marsh gas. These aren't "
          "marsh gas.\n\nI'd like to know what they are, if you'll help me catch some.",
          R(56, ("Bogwalker's Waders", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Peat-Cutter's Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Causeway Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
          nxt="hz_lanternmere_jars"),
        Q("hz_lanternmere_jars", "What the Lights Are", "hz_lanternmere_sami", lm, 57,
          [{"type": "fetch", "target": "wisp_light", "count": 6}],
          "When a wisp goes out, it leaves a little cold light behind, and the light keeps trying to go somewhere. "
          "Every one of them tries to go the same way, north up the causeway.\n\nCatch some for me. Put them in "
          "jars and bring them here, and we'll see where they want to go.",
          "Kill the wisps over the shallows and scoop up what's left. Put the lid on fast, because they're quick.",
          "Look at that. Every jar leaning north, toward the top of the causeway.\n\nThere's something up there "
          "calling them home, and I've a feeling it used to be a person.",
          R(57, ("Wisp-Jar Charm", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
            ("Mere-Wader's Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
            ("Fen-Lantern Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
          nxt="hz_lanternmere_lamplighter"),
        Q("hz_lanternmere_lamplighter", "The Lamplighter", "hz_lanternmere_sami", lm, 58,
          [{"type": "kill", "target": "The Lamplighter", "count": 1},
           {"type": "kill", "target": "Amani Barrow-Shade", "count": 5}],
          "There used to be a man who kept the lanterns on the causeway, so travellers wouldn't wander into the "
          "water. When he died, he kept doing it, except now he lights them to lead people in. Every wisp on the "
          "mere is one of his lamps.\n\nThe Amani Barrow-Shades guard the top of the causeway for him. Take them "
          "down, and then him. Take friends. He's had a long time to get good at it.",
          "He keeps the lanterns at the top of the causeway, north of the meres. You'll see his light first.",
          "The lanterns went dark all at once. I watched from here.\n\nIt's just a fen now, cold and wet and very "
          "old. I think I can work with that. Kiitos, my friend. That's thank you, back home.",
          R(58, ("Lamp-Black Greatsword", "main_hand", "of the Vanquisher", None, "sword_2h", "Two-Handed Sword (Str/Crit)"),
            ("Wickwatch Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Barrow-Guard Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
            ("Hood of the Dark Causeway", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
            ("Mire-Runner's Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
          elite=True),
        Q("hz_lanternmere_sedge", "Old Mother Sedge", "hz_lanternmere_sami", lm, 58,
          [{"type": "kill", "target": "Old Mother Sedge", "count": 1}],
          "There's one more thing, and it's in Sedge Hollow, west of the meres. Something old lives in the reeds "
          "there, older than the Amani and their barrows. Old Mother Sedge, I've been calling her.\n\nShe's been "
          "drinking the mere. The water's lower every week, and if it goes, everything that's buried in the peat "
          "comes up. I'd rather it didn't.",
          "Sedge Hollow is west of the meres, in the reeds. She looks like the bank until she stands up.",
          "The water's coming back already. I can see it at the edges.\n\nI'll stay a while. There's a whole "
          "world of moss down here nobody's ever written down, and somebody ought to.",
          R(58, ("Reedcutter's Glaive", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
            ("Sedge-Woven Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
            ("Bog-Oak Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
        # ------------------------------------------------------------------ The Long Winter
        Q("hz_winter_wolves", "Wolves on the Ice", "hz_winter_ana", lw, 57,
          [{"type": "kill", "target": "Dire Wolf", "count": 8}, {"type": "kill", "target": "Cave Bear", "count": 4}],
          "Dr. Ana Vukovic. I was a palaeontologist in Zagreb, back home, and I spent my life digging up the bones "
          "of everything you can see out there. Woolly mammoths. Cave bears. Lions. They died out on Earth before "
          "anyone learned to write, and here they are, breathing.\n\nThis is the last ice age, a piece of it, and it "
          "came through the Integration whole. But it's a small piece, and the dire wolves and the cave bears are "
          "eating it faster than it can feed them. Thin them out, please, before there's nothing left to study.",
          "The wolves hunt along the frozen river. The bears den near the bone huts and the painted cave.",
          "Thank you. I know how that sounds from someone who loves them.\n\nI've only ever seen a dire wolf as a "
          "skull in a museum drawer. Watching one run is something I'll never get used to.",
          R(57, ("Mammoth-Hide Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Fur-Lined Bracers", "wrist", "of the Invoker", "cloth", None, "Cloth Bracers (Int/SP/Crit)"),
            ("Ice-Crust Gauntlets", "hands", "of the Defender", "plate", None, "Plate Gloves (Sta/Def/Dodge)")),
          nxt="hz_winter_ochre"),
        Q("hz_winter_ochre", "Red Ochre", "hz_winter_ana", lw, 58,
          [{"type": "fetch", "target": "red_ochre", "count": 6}],
          "There's a cave on the west side with paintings on the walls. Lions, horses, bison, hands. Someone was "
          "here, before it all came through, and they painted what they saw.\n\nThe paint's red ochre, and the cave "
          "bears roll in it in their dens. Bring me some, so I can match it to the paintings. If it's the same "
          "earth, the people who painted that wall walked this exact snow.",
          "The bears den round the bone huts and the mouth of the painted cave. Their fur's red with it.",
          "It's the same. It's exactly the same.\n\nSomeone stood here twenty thousand years ago and painted a "
          "lion. The lion's still in there, by the way. I'd stay out of the cave if I were you. Or not.",
          R(58, ("Ochre-Stained Pendant", "neck", "of the Physician", None, None, "Necklace (Int/Healing)"),
            ("Steppe Wanderer's Cloak", "back", "of the Tiger", None, None, "Cloak (Str/Agi)"),
            ("Bone-Hut Girdle", "waist", "of the Hunt", "mail", None, "Mail Belt (Agi/Int/AP)")),
          nxt="hz_winter_ice"),
        Q("hz_winter_ice", "The Advancing Ice", "hz_winter_ana", lw, 59,
          [{"type": "kill", "target": "The Advancing Ice", "count": 1},
           {"type": "kill", "target": "Woolly Rhinoceros", "count": 4}],
          "The glacier is moving. Glaciers do, but this one moves like it's deciding to, and it's coming south a "
          "few yards every night. It's already buried half the camp.\n\nIf it reaches the Lanternmere, it'll push "
          "through into the Plaguelands, and an ice age will start in Lordaeron. The woolly rhinos at the ice front "
          "will charge anything that comes near it. Get past them and break the thing at the heart of the ice. "
          "Bring every friend you have.",
          "The ice front is in the north east, past the frozen lake. The rhinos graze right up against it.",
          "It's stopped. I put a stake in the snow at its edge this morning and it hasn't moved since.\n\nThe "
          "winter will go on in here, the way it should. It just won't come any further. Thank you, truly.",
          R(59, ("Glacier-Split Maul", "main_hand", "of the Bear", None, "mace_2h", "Two-Handed Mace (Str/Sta)"),
            ("Mantle of the Last Ice", "shoulder", "of the Sorcerer", "cloth", None, "Cloth Shoulders (Int/SP)"),
            ("Steppe-Stalker's Jerkin", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
            ("Permafrost Hauberk", "chest", "of the Owl", "mail", None, "Mail Chest (Int/Spi)"),
            ("Ice-Front Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)")),
          elite=True),
        Q("hz_winter_lion", "The Lion of the Painted Cave", "hz_winter_ana", lw, 59,
          [{"type": "kill", "target": "The Lion of the Painted Cave", "count": 1}],
          "I've been putting this off. The lion in the painted cave is the one on the wall, I'm almost sure of "
          "it, the same mane and the same scar. It's killed everything that's gone into that cave since I got "
          "here, and it's started coming out at night.\n\nI'd give anything to just watch it. But it's going to "
          "find the camp soon. Please make it quick. And please don't touch the herd mother, whatever she does. "
          "She's the last thing holding this herd together.",
          "The painted cave is the ring of rock on the west side. It's in the dark at the back. You won't see it "
          "until it's on you.",
          "It's done, then.\n\nI'll draw it tonight, the way they did. Somebody should remember it the way it "
          "really was. Take something with you. You've earned it twice over.",
          R(59, ("Flint-and-Ash Spear", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
            ("Painted-Cave Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
            ("Lion-Hunter's Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
        # ------------------------------------------------------------------ The Sunward Waystation
        Q("hz_sunward_road", "The Road North", "hz_sunward_lirael", sw, 58,
          [{"type": "kill", "target": "Sunward Lynx", "count": 8},
           {"type": "kill", "target": "Sunward Mana Wyrm", "count": 6}],
          "Lirael Brightwater, ranger of the waystation, the last one still breathing. When the Scourge came down "
          "the road, the Magister sealed us all inside the wardstones, and the afternoon's never ended since.\n\n"
          "The lynxes and the mana wyrms have gone strange in the endless light, and they hunt anything that walks "
          "the road. Thin them out, so the road's safe to walk again.",
          "The lynxes keep to the long grass beside the road. The wyrms drift where the light's brightest.",
          "That's the first time in years I've walked the whole road without drawing my bow.\n\nYou came from "
          "outside. How long has it been out there? No, don't tell me. I'm not ready.",
          R(58, ("Sunward Ranger's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Goldthread Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Waystation Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
          nxt="hz_sunward_shards"),
        Q("hz_sunward_shards", "Wardstone Shards", "hz_sunward_lirael", sw, 59,
          [{"type": "fetch", "target": "wardstone_shard", "count": 6}],
          "The ward's failing at the north end, and I don't know how to mend it. The Arcane Remnants carry shards "
          "of the wardstones in them, bits of the spell that broke loose.\n\nBring me some. If I can read what's "
          "left in them, I can tell how long the ward's got.",
          "The remnants drift through the waystation and the glimmering wood. They'll throw the spell at you.",
          "Weeks. Maybe less. The Magister's pouring everything he has into it, and it's eating him alive.\n\n"
          "And something on the other side is chewing at the breach. I can hear it at night.",
          R(59, ("Wardstone Locket", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
            ("Sunward Scout's Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
            ("Rod of the Waystation", "main_hand", "of the Physician", None, "mace_1h", "Mace (Int/Healing)")),
          nxt="hz_sunward_breach"),
        Q("hz_sunward_breach", "The Breach-Gnawer", "hz_sunward_lirael", sw, 60,
          [{"type": "kill", "target": "The Breach-Gnawer", "count": 1},
           {"type": "kill", "target": "Breach Ghoul", "count": 6}],
          "The Scourge found the gap in the ward. There's an abomination at the north end that's been gnawing at "
          "the breach for a year, and the ghouls come through behind it whenever it opens a crack.\n\nKill it, and "
          "the ghouls with it, before it gets through. I'll be on the wall with my bow. Take every friend you've "
          "got, because I've seen what it does to a ranger.",
          "The breach is at the north end, where the gold grass goes grey. You'll smell it before you see it.",
          "It's dead? The breach is quiet. I can hear birds at the north end, for the first time in years.\n\nThe "
          "ward can heal now, if the Magister lets it. That's the next problem, and it's the one I've been dreading.",
          R(60, ("Breachbreaker", "main_hand", "of the Vanquisher", None, "axe_2h", "Two-Handed Axe (Str/Crit)"),
            ("Ward-Mender's Mantle", "shoulder", "of the Sorcerer", "cloth", None, "Cloth Shoulders (Int/SP)"),
            ("Sunward Stalker's Tunic", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
            ("Gold-Scale Hauberk", "chest", "of the Owl", "mail", None, "Mail Chest (Int/Spi)"),
            ("Breach-Holder's Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)")),
          elite=True),
        Q("hz_sunward_magister", "The Long Afternoon", "hz_sunward_lirael", sw, 60,
          [{"type": "kill", "target": "Magister Aerith Dawnsong", "count": 1}],
          "Magister Aerith Dawnsong raised me after my parents died on the road. He sealed the ward to save us, "
          "and then he couldn't stop. He died holding it, and he's still holding it, and now he won't let anyone "
          "leave, not even the dead.\n\nI need you to let him go. I can't do it. I've tried, and every time he "
          "smiles at me the way he used to.",
          "He stands at the heart of the waystation, by the wardstones. The light gets brighter the closer you go.",
          "The sun's moving. Look at the shadows. It's actually moving.\n\nIt'll be evening soon, for the first "
          "time in years. I think I'll sit and watch it. Thank you. Go well, and walk in the light.",
          R(60, ("Dawnsong's Last Spell", "main_hand", "of the Prophet", None, "staff", "Staff (Int/Spi/Healing)"),
            ("Bracers of the Setting Sun", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
            ("Waystation Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
    ]



# ============================================================================ THE WORLD TREE (20 Nov 2026)
# Kyle: "Yeah please do" (a skull zone and a frontier for the tree). Not to be told where either is.
_RC = (46, 47)         # The Raincatch
_KC = (48, 49)         # The Kapok Crowns

ZONES["The Raincatch"] = dict(
    kind="skull", parent="The Lower Boughs", levels=_RC,
    creatures={
        "Mossback Snapper": _creature("beast_large", _RC[0] + 1, False, "turtle_snapping", DMG("Snap", 1.05),
                                      DMG("Jaws Like a Trap", 1.5, 3), BUF("Into the Shell", armor=80)),
        "Stilt-Leg Heron": _creature("beast_fast", _RC[0] + 1, False, "ps_reed_heron", DMG("Spearing Beak"),
                                     DMG("Strike From Still Water", 1.5, 3), DEB("Pinned Wing", agility=-16)),
        "Raincatch Eel": _creature("beast_fast", _RC[0] + 1, False, "ps_bog_eel", DMG("Bite"),
                                   DOT("Slime", 0.35, sch="nature"), DMG("Wrapped and Pulled", 1.4, 3)),
        "Rain Darter": _creature("elemental_caster", _RC[1], False, "sprite_darter", DMG("Spark of Rain", sch="magic"),
                                 DEB("Drenched", agility=-14, intellect=-14), DMG("Downpour", 1.4, 3, "magic")),
        "Lily Strangler": _creature("elemental_bruiser", _RC[1], False, "vine_strangler_2", DMG("Lily Lash"),
                                    DOT("Thorned Stem", 0.4, sch="nature"), DEB("Pulled Under", agility=-18)),
        "Grandmother Croak": _creature("beast_large", _RC[1], True, "toad_giant",
            DMG("Tongue Like a Rope"), DMG("Belly Flop", 1.0, 5), DMG("Swallowed", 1.9, 4),
            DOT("Toad Venom", 0.5, sch="nature", d=5), BUF("Puffed Up", armor=90)),
        "The Drowned Rain-Priest": _creature("elemental_caster", _RC[1], True, "bog_lord_1",
            DMG("Rain on Command", sch="magic"), DMG("The Pool Rises", 1.0, 5, "magic"),
            DEB("Water in the Lungs", agility=-24, intellect=-24), DOT("Moss Takes Root", 0.55, sch="nature", d=5),
            DMG("Prayer Answered", 2.1, 4, "magic")),
    },
    encounters=_skull_table("The Raincatch", {"Mossback Snapper": 2, "Stilt-Leg Heron": 2}, {
        "The Mossrim": {"Mossback Snapper": 3, "Stilt-Leg Heron": 2, "Raincatch Eel": 1},
        "The Drowned Shrine": {"Rain Darter": 3, "Raincatch Eel": 1, "The Drowned Rain-Priest": 0},
        "The Lily Shallows": {"Lily Strangler": 3, "Stilt-Leg Heron": 2, "Grandmother Croak": 0},
        "The Overflow": {"Raincatch Eel": 3, "Mossback Snapper": 1},
        "The Low Crown": {"Rain Darter": 3, "Lily Strangler": 1}}),
    weights={},
    loot={
        "Grandmother Croak": [
            ("Croak's Lucky Stone", "neck", "of the Tiger", "Every toad in the Raincatch wants it, and none of them can say why.", None, None),
            ("Lilypad Slippers", "feet", "of the Monkey", "You can stand on a lily in them, if it's a big lily.", "leather", None),
            ("Toadskin Hauberk", "chest", "of the Hunt", "Warty, waterproof, and it smells of the pool.", "mail", None),
            ("Pondweed Wraps", "wrist", "of the Owl", "Green and soft and always a little damp.", "cloth", None),
            ("Belly-Flop Greaves", "legs", "of the Champion", "Dented in a shape you'd rather not think about.", "plate", None),
        ],
        "The Drowned Rain-Priest": [
            ("Rod of the Answered Prayer", "main_hand", "of the Prophet", "They asked for rain. It never stopped.", None, "mace_1h", "epic"),
            ("Drowned Shrine Vestments", "chest", "of the Invoker", "The first climbers' blue, faded to the colour of the water.", "cloth", None),
            ("Moss-Grown Pauldrons", "shoulder", "of the Defender", "The moss is still alive, and it likes you.", "plate", None),
            ("Rainspeaker's Hood", "head", "of the Physician", "You can hear the rain coming an hour before it does.", "leather", None),
            ("Raincatch Ring", "ring", "of the Sorcerer", "A drop of the pool, held in a band of bark.", None, None),
        ],
    },
)

ZONES["The Kapok Crowns"] = dict(
    kind="frontier", frontier_type="open", parent="The Raincatch", region="The Lower Boughs", levels=_KC,
    creatures={
        "Canopy Jaguar": _creature("beast_fast", _KC[0] + 1, False, "panther_4", DMG("Rake"),
                                   DMG("Drop From the Branch", 1.5, 3), DEB("Hamstring", agility=-18)),
        "Black Jaguar": _creature("beast_fast", _KC[1], False, "panther_2", DMG("Skull Bite", 1.05),
                                  DMG("Out of the Shade", 1.6, 3), DOT("Torn Open", 0.4, sch="physical")),
        "Green Anaconda": _creature("beast_large", _KC[1], False, "serpent_1", DMG("Constrict"),
                                    DOT("Squeezed", 0.45, sch="physical"), BUF("Coiled", armor=70)),
        "Howler Monkey": _creature("beast_fast", _KC[0], False, "wt_canopy_ape", DMG("Bite"),
                                   DEB("The Howl", agility=-14, intellect=-14), DMG("Thrown Fruit", 1.3, 3)),
        "Goliath Birdeater": _creature("beast_fast", _KC[0] + 1, False, "spider_2", DMG("Fangs"),
                                       DOT("Urticating Hairs", 0.4, sch="nature"), DEB("Itching", agility=-16)),
        "Strangler Fig": _creature("elemental_bruiser", _KC[1], False, "treant_1", DMG("Root Squeeze"),
                                   DEB("Wound Round", agility=-20, armor=-30), BUF("Hard as the Host", armor=80)),
        "Boiuna": _creature("beast_large", _KC[1], True, "serpent_2",
            DMG("Mother's Coils"), DMG("The River Rises", 1.0, 5), DOT("Held Under", 0.55, sch="physical", d=5),
            DMG("Swallow the Light", 1.3, 3), BUF("Scales Like Old Gold", armor=100),
            DMG("The Whole Flood Moves", 2.2, 4)),
        "The Old Jaguar": _creature("beast_fast", _KC[1], True, "panther_1",
            DMG("Rake"), DMG("From Above", 1.9, 3), DOT("Opened Up", 0.6, sch="physical", d=4),
            DEB("Eyes in the Leaves", agility=-26), DMG("Pounce", 1.3, 3)),
    },
    encounters=_skull_table("The Kapok Crowns", {"Howler Monkey": 2, "Goliath Birdeater": 2}, {
        "The First Crown": {"Howler Monkey": 3, "Goliath Birdeater": 2},
        "The Howler Crown": {"Howler Monkey": 3, "Canopy Jaguar": 2},
        "The Strangler Crown": {"Strangler Fig": 3, "Goliath Birdeater": 1},
        "The Flooded Crown": {"Green Anaconda": 3, "Strangler Fig": 1, "Boiuna": 0},
        "The Spotted Crown": {"Canopy Jaguar": 3, "Black Jaguar": 1},
        "The Emergent": {"Black Jaguar": 3, "Canopy Jaguar": 1, "The Old Jaguar": 0}}),
    weights={},
    loot={
        "Boiuna": [
            ("Scale of the River's Mother", "off_hand", "of the Defender", "Gold-black, as big as a shield, and warm from the sun on the water.", None, "shield", "epic"),
            ("Flood-Season Robes", "chest", "of the Prophet", "The river rises every year. These have never been dry.", "cloth", None),
            ("Igapo Wader's Leggings", "legs", "of the Monkey", "Made for the flooded forest, where the river walks through the trees.", "leather", None),
            ("Coil-Crushed Girdle", "waist", "of the Champion", "Bent in a shape nothing should have survived.", "plate", None),
            ("River-Mother's Eye", "neck", "of the Sorcerer", "It still watches the water.", None, None),
        ],
        "The Old Jaguar": [
            ("Rosette-Spotted Mantle", "shoulder", "of the Assassin", "Gold with black rosettes, every one a little different.", "leather", None, "epic"),
            ("Emergent Hunter's Hauberk", "chest", "of the Hunt", "Made for the top of the tallest tree, where nothing hunts you.", "mail", None),
            ("Claw of the Old Jaguar", "main_hand", "of the Tiger", "It's killed a caiman with one blow. It'll kill whatever you point it at.", None, "fist_weapon"),
            ("Kapok-Silk Wraps", "wrist", "of the Physician", "Spun from the fluff in the kapok's pods, soft as a cloud.", "cloth", None),
            ("Ring of the Long Afternoon Rain", "ring", "of the Bear", "It's always raining a little inside it.", None, None),
        ],
    },
)

NPCS["hz_raincatch_maluu"] = dict(name="Old Ma'luu", zone="The Raincatch", race="troll", gender="female",
                                  greeting="Mind the moss at the edge, it's softer than it looks and the water's "
                                           "deeper than you'd think. I came up here to pray for rain when I was "
                                           "young. Look how that turned out.")
NPCS["hz_kapok_luana"] = dict(name="Dr. Luana Ferreira", zone="The Kapok Crowns", race="human", gender="female",
                              greeting="Keep your voice down, the howlers are deciding whether they like you. I "
                                       "studied this canopy for twelve years from a tower outside Manaus, and one "
                                       "morning the whole thing was somewhere else, and so was I.")

DROPS["Rain Darter"] = ("rain_spark", "Spark of Caught Rain", "A drop of rain that won't stop falling, held in a "
                                                            "darter's light. It's falling upward at the moment.", 0.75)
DROPS["Howler Monkey"] = ("kapok_pod", "Kapok Seed-Pod", "A seed-pod from a kapok tree, split and spilling the "
                                                          "soft white fluff the monkeys line their beds with.", 0.75)
NODE_PARENT.update({"The Raincatch": "lower_boughs", "The Kapok Crowns": "lower_boughs"})


def worldtree_quests():
    """The giver speaks the story and the log gets the one plain line of where (Kyle, 14 Nov 2026, on the hidden
    zones' first quests: the story sat in the log and the giver's line was a clipped direction)."""
    def Qw(qid, title, giver, zone, lvl, objectives, speech, where, turn_in, rewards, **kw):
        return Q(qid, title, giver, zone, lvl, objectives, where, speech, turn_in, rewards, **kw)

    rc, kc = "the_raincatch", "the_kapok_crowns"
    return [
        # ------------------------------------------------------------------ The Raincatch
        Qw("hz_raincatch_snappers", "Snappers in the Moss", "hz_raincatch_maluu", rc, _RC[0],
          [{"type": "kill", "target": "Mossback Snapper", "count": 8}, {"type": "kill", "target": "Stilt-Leg Heron", "count": 6}],
          "I'm Old Ma'luu, and I climbed up here to pray for rain when I was a girl, at the shrine the first climbers built. "
          "The rain came, and it never stopped, and the pools filled every step of the old terraces.\n\nI've "
          "lived on the lips between them ever since. The Mossback Snappers lie in the moss at the water's edge, and the Stilt-Leg Herons spear "
          "anything that sits still too long. Thin them out, so an old woman can walk her own terraces.",
          "The snappers lie in the moss along every lip. The herons stand in the shallows, very still.",
          "I walked from the bottom pool to the top this morning and nothing bit me. That hasn't happened since the merge.\n\nYou came "
          "a long way to find a pond. I'd like to show you why it's worth finding.",
          R(_RC[0], ("Mossrim Walker's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Rain-Soaked Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Snapper-Shell Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
          nxt="hz_raincatch_sparks"),
        Qw("hz_raincatch_sparks", "Caught Rain", "hz_raincatch_maluu", rc, _RC[0] + 1,
          [{"type": "fetch", "target": "rain_spark", "count": 6}],
          "The Rain Darters over the drowned shrine are made of the rain, I'm sure of it. When one goes out, it "
          "leaves a drop behind that won't stop falling.\n\nBring me some. If I can hold the rain in my hands, "
          "maybe I can finally ask it to stop.",
          "The darters flit over the drowned shrine on the middle terrace, halfway up the pools.",
          "Look at them, every one still falling, toward the shrine.\n\nThe rain isn't just falling here. It's "
          "being called, and the one doing the calling is still down there.",
          R(_RC[0] + 1, ("Raindrop Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
            ("Shallows-Wader's Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
            ("Lily-Root Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
          nxt="hz_raincatch_priest"),
        Qw("hz_raincatch_priest", "The Answered Prayer", "hz_raincatch_maluu", rc, _RC[1],
          [{"type": "kill", "target": "The Drowned Rain-Priest", "count": 1},
           {"type": "kill", "target": "Rain Darter", "count": 5}],
          "The priest who taught me prayed for rain at that shrine for forty years. When the rain came, he stayed "
          "to give thanks, and the water rose over him, and he went on praying. He's still down there, all moss "
          "and water, and he still thinks we want it to rain.\n\nThe Rain Darters circle him like moths. Go out "
          "to the shrine and let him stop. Take friends, because he won't want to.",
          "The drowned shrine stands on the middle terrace. Climb the switchbacks, or wade the fords if you're in a hurry.",
          "It stopped raining. For the first time since I was a girl, it stopped.\n\nI cried a little, and then I "
          "laughed, because I'd forgotten what a dry afternoon was. Thank you, and thank him for me, if you can.",
          R(_RC[1], ("Shrine-Breaker Greatsword", "main_hand", "of the Vanquisher", None, "sword_2h", "Two-Handed Sword (Str/Crit)"),
            ("Drowned Acolyte's Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Rim-Guard Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
            ("Hood of the Long Rain", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
            ("Mosswalker's Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
          elite=True),
        Qw("hz_raincatch_croak", "Grandmother Croak", "hz_raincatch_maluu", rc, _RC[1],
          [{"type": "kill", "target": "Grandmother Croak", "count": 1}],
          "There's a toad in the lily shallows of the top pool as big as my lean-to. I call her Grandmother Croak, "
          "and for years I didn't mind her, because she ate the eels.\n\nNow she's eating the herons, and the "
          "snappers, and last week she had a go at me. I'm too old to be eaten by a toad. Please see to it.",
          "The lily shallows fill the top pool, under the low crown. She looks like a mossy rock until she opens her mouth.",
          "She's gone, and the lilies are already opening where she used to sit.\n\nShe was singing here long before the merge. I'll miss her singing at night, "
          "a little. Don't tell anyone I said that.",
          R(_RC[1], ("Lily-Shallows Glaive", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
            ("Pondskin Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
            ("Bark-Shod Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
        # ------------------------------------------------------------------ The Kapok Crowns
        Qw("hz_kapok_howlers", "Morning Chorus", "hz_kapok_luana", kc, _KC[0],
          [{"type": "kill", "target": "Goliath Birdeater", "count": 7}, {"type": "kill", "target": "Howler Monkey", "count": 6}],
          "Dr. Luana Ferreira. I'm a canopy ecologist from Manaus, back home, and this is my canopy, the crowns of "
          "the kapok trees over the flooded forest. I climbed a tower one morning to count birds, and when I came "
          "down the tower was gone and the forest was here, in this tree, on this world.\n\nIt's a small piece of "
          "forest and it's getting crowded. The Goliath Birdeaters have run out of birds and started on everything "
          "else, and the Howler Monkeys have gone mad with it. Thin both out, please, gently if you can.",
          "The birdeaters hide in the bromeliads on the first crown. The howlers are everywhere you can hear them.",
          "The howlers are quieter. Not quiet, they're never quiet, but quieter.\n\nBack home I'd have written a "
          "paper about all this. Here I write it in the margins of the only notebook I brought.",
          R(_KC[0], ("Canopy-Climber's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Kapok-Fluff Bracers", "wrist", "of the Invoker", "cloth", None, "Cloth Bracers (Int/SP/Crit)"),
            ("Branch-Grip Gauntlets", "hands", "of the Defender", "plate", None, "Plate Gloves (Sta/Def/Dodge)")),
          nxt="hz_kapok_pods"),
        Qw("hz_kapok_pods", "Seeds From Home", "hz_kapok_luana", kc, _KC[0] + 1,
          [{"type": "fetch", "target": "kapok_pod", "count": 6}],
          "The kapoks are seeding, and the seeds are the only proof I've got that this forest came from Earth. The "
          "Howler Monkeys steal the pods to line their beds.\n\nBring me some, and I'll plant them on the "
          "terraces below. If a kapok grows in this world's soil, then some part of home can live here too.",
          "The howlers carry the pods round the howler crown and the first crown. Look for the white fluff.",
          "Six pods, and every one full of seed. I'll plant them on the terraces tonight.\n\nIf they grow, in a "
          "hundred years there'll be a kapok standing in the World Tree. I like that thought more than I can say.",
          R(_KC[0] + 1, ("Seed-Pod Locket", "neck", "of the Physician", None, None, "Necklace (Int/Healing)"),
            ("Canopy Wanderer's Cloak", "back", "of the Tiger", None, None, "Cloak (Str/Agi)"),
            ("Liana-Woven Girdle", "waist", "of the Hunt", "mail", None, "Mail Belt (Agi/Int/AP)")),
          nxt="hz_kapok_boiuna"),
        Qw("hz_kapok_boiuna", "Mother of the River", "hz_kapok_luana", kc, _KC[1],
          [{"type": "kill", "target": "Boiuna", "count": 1}, {"type": "kill", "target": "Green Anaconda", "count": 4}],
          "The west fork came through drowned in the flood, and something came with it. The people "
          "on the river back home tell stories about the Boiuna, a snake so big it's mistaken for an island, the "
          "mother of the river. I always thought it was a story.\n\nShe's not a story, and she's eating the "
          "crown. The Green Anacondas round the flood are her children. Please, go carefully, and take every "
          "friend you have.",
          "The flooded crown is the west fork of the great limb, round the water. She looks like a log in the flood until she moves.",
          "My grandmother told me the Boiuna could never be killed, only sent back to sleep under the river.\n\nI "
          "think we sent her back to sleep. I'm going to choose to believe that. Thank you.",
          R(_KC[1], ("Floodwater Greataxe", "main_hand", "of the Vanquisher", None, "axe_2h", "Two-Handed Axe (Str/Crit)"),
            ("Mantle of the River's Children", "shoulder", "of the Sorcerer", "cloth", None, "Cloth Shoulders (Int/SP)"),
            ("Anaconda-Scale Tunic", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
            ("Igapo Hauberk", "chest", "of the Owl", "mail", None, "Mail Chest (Int/Spi)"),
            ("Flooded-Crown Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)")),
          elite=True),
        Qw("hz_kapok_jaguar", "The Old Jaguar", "hz_kapok_luana", kc, _KC[1],
          [{"type": "kill", "target": "The Old Jaguar", "count": 1}],
          "There's a jaguar on the emergent crown, the tallest one, who's older than any jaguar I've ever seen. "
          "Grey round the muzzle, scarred all over, and clever. I've been watching her for a year.\n\nShe's "
          "started hunting the camp. I'd give anything not to ask you this, but I'd like to go on living. Please "
          "make it quick.",
          "The emergent is the tallest crown, north east of the flood. She lies up in the branches in the heat.",
          "It's done, then.\n\nI'll draw her tonight, the way she was in the mornings, before she noticed me. "
          "Somebody from Earth should remember her. Take something with you, you've earned it.",
          R(_KC[1], ("Emergent-Stalker's Spear", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
            ("Rosette Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
            ("Kapok-Bark Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
    ]


# ============================================================================ CAELORA (21 Nov 2026)
# Kyle: "I want at least 3 skull zones and 1 frontier in the 48-60 region of Caelora", then "Ok hidden zones". Three skull
# zones, one for each of the Expanse, the Anchorfields and the Ascendant Bastions, and a frontier behind the third. The
# Firmament's rule holds for the frontier too: 58-59 isn't pure 60, so it carries the Bastions' ground and nothing from
# after the cap. Not to be told where any of them is.
_SR = (50, 52)         # The Stormroost
_OR = (53, 55)         # The Orrery
_CW = (56, 58)         # The Cloudwreck
_LT = (58, 59)         # The Lost Tepui

ZONES["The Stormroost"] = dict(
    # the Expanse's islands are all drop round their edges, with no rock to cut a hidden way into, so the way in is
    # cut into the rock of a cave under it
    kind="skull", parent="The Storm-Well", levels=_SR,
    creatures={
        "Roost Thunderbird": _creature("beast_fast", _SR[0] + 1, False, "sk_thunderbird", DMG("Talon Rake"),
                                       DMG("Thunderclap Wings", 1.4, 3, "magic"), DEB("Deafened", agility=-16)),
        "Roost Raptor": _creature("beast_fast", _SR[0] + 1, False, "vy_raptor_bird", DMG("Hooked Beak"),
                                  DMG("Stoop", 1.6, 3), DOT("Torn Open", 0.4, sch="physical")),
        "Quill Wyrm": _creature("beast_large", _SR[1], False, "sk_wind_wyrm", DMG("Coil Snap", 1.05),
                                DMG("Gale Breath", 1.4, 3, "magic"), BUF("Wind Under the Scales", armor=70)),
        "Lightning Mote": _creature("elemental_caster", _SR[0], False, "sk_lightning_elemental",
                                    DMG("Spark", sch="magic"), DMG("Forked Bolt", 1.5, 3, "magic"),
                                    DEB("Static", agility=-14, intellect=-14)),
        "Thunderhead Squall": _creature("elemental_bruiser", _SR[1], False, "sk_storm_elemental", DMG("Downdraft"),
                                        DMG("Hailstrike", 1.5, 3), DEB("Soaked Through", armor=-30)),
        "Eyrie Echo": _creature("elemental_caster", _SR[1], False, "vy_bound_elemental", DMG("Wind-Song", sch="magic"),
                                DOT("A Song Stuck in the Head", 0.4), DEB("Out of Tune", intellect=-18)),
        "The Thunder-Mother": _creature("beast_fast", _SR[1], True, "vy_war_bird",
            DMG("Talons"), DMG("Wings Like a Storm Front", 1.0, 5, "magic"), DMG("Stoop From the Cloud", 1.9, 4),
            DOT("Lightning in the Wound", 0.5, d=5), BUF("Guarding the Clutch", armor=90)),
        "The Last Stormcaller": _creature("undead_caster", _SR[1], True, "vy_storm_shaman",
            DMG("Called Lightning", sch="magic"), DMG("The Storm Answers", 1.0, 5, "magic"),
            DEB("Thunder in the Bones", agility=-24, intellect=-24), DOT("Rain That Burns", 0.55, d=5),
            DMG("The Last Verse", 2.1, 4, "magic")),
    },
    encounters=_skull_table("The Stormroost", {"Roost Raptor": 2, "Roost Thunderbird": 2}, {
        "The Quill": {"Roost Raptor": 3, "Quill Wyrm": 1, "Lightning Mote": 1},
        "The West Vane": {"Roost Thunderbird": 3, "Eyrie Echo": 2},
        "The East Vane": {"Quill Wyrm": 2, "Lightning Mote": 2, "Eyrie Echo": 1},
        "The Old Nests": {"Roost Thunderbird": 3, "Roost Raptor": 1, "The Thunder-Mother": 0},
        "The Thunderhead": {"Thunderhead Squall": 3, "Lightning Mote": 2, "The Last Stormcaller": 0}}),
    weights={},
    loot={
        "The Thunder-Mother": [
            ("Thunder-Mother's Primary", "back", "of the Monkey", "One flight feather as long as your arm. It crackles in dry weather.", None, None),
            ("Clutch-Guard Hauberk", "chest", "of the Champion", "Riveted over where the eggs sat, and it's still warm.", "plate", None),
            ("Stormwing Leggings", "legs", "of the Hunt", "Grey and blue, the colours of the cloud she dived out of.", "mail", None),
            ("Static-Charged Talon", "main_hand", "of the Tiger", "Your hair stands up when you hold it.", None, "dagger", "epic"),
            ("Eggshell Bracelets", "wrist", "of the Owl", "Thin as paper and stronger than they look.", "cloth", None),
        ],
        "The Last Stormcaller": [
            ("Staff of the Last Verse", "main_hand", "of the Invoker", "Carved with a song in a notation nobody up here can read.", None, "staff", "epic"),
            ("Stormcaller's Mantle", "shoulder", "of the Sorcerer", "Feathers sewn over feathers, every one a different storm.", "cloth", None),
            ("Thunderhead Helm", "head", "of the Defender", "The rain runs off it and the lightning goes round.", "plate", None),
            ("Song-Worn Jerkin", "chest", "of the Assassin", "It hums under your breath when you're nervous.", "leather", None),
            ("Ring of the Unmoving Storm", "ring", "of the Prophet", "There's a tiny cloud inside the stone, and it hasn't moved either.", None, None),
        ],
    },
)

ZONES["The Orrery"] = dict(
    kind="skull", parent="The Anchorfields", levels=_OR,
    creatures={
        "Orbit Warden": _creature("elemental_bruiser", _OR[0] + 1, False, "ae_crystal_golem", DMG("Crystal Fist", 1.05),
                                  DMG("Ring Sweep", 1.5, 3), BUF("Set in Its Orbit", armor=80)),
        "Measuring Drone": _creature("elemental_caster", _OR[0] + 1, False, "ae_repair_drone",
                                     DMG("Calibrating Beam", sch="magic"), DEB("Measured", agility=-16, armor=-24),
                                     DMG("Correction", 1.4, 3, "magic")),
        "Star Moth": _creature("beast_fast", _OR[0], False, "sk_sky_moth", DMG("Wing Buffet"),
                               DOT("Starlight Dust", 0.35, sch="magic"), DEB("Dazzled", agility=-14)),
        "Falling Star": _creature("elemental_caster", _OR[1], False, "sk_falling_star", DMG("Burning Trail", sch="magic"),
                                  DMG("Impact", 1.6, 3, "magic"), DEB("Scorched Sight", intellect=-16)),
        "Ring Crawler": _creature("beast_large", _OR[1], False, "sk_sky_crab", DMG("Pincer"),
                                  DMG("Scuttle Charge", 1.4, 3), BUF("Shell Like Inlay", armor=70)),
        "The Orrery-Keeper": _creature("elemental_bruiser", _OR[1], True, "ae_siege_walker",
            DMG("Gear-Driven Fist"), DMG("The Rings Turn", 1.0, 5), DEB("Out of Alignment", agility=-24, armor=-40),
            DMG("Counterweight", 1.9, 4), BUF("Brass Under Crystal", armor=100)),
        "The Pale Moon": _creature("elemental_caster", _OR[1], True, "sk_crystal_elemental",
            DMG("Moonlight", sch="magic"), DMG("The Tide Pulls", 1.0, 5, "magic"), DOT("Cold Light", 0.55, d=5),
            DEB("Eclipse", agility=-22, intellect=-26), DMG("Full Moon", 2.1, 4, "magic")),
    },
    encounters=_skull_table("The Orrery", {"Star Moth": 2, "Ring Crawler": 2}, {
        "The Outer Orbit": {"Ring Crawler": 3, "Star Moth": 2, "Orbit Warden": 1},
        "The Inner Orbit": {"Orbit Warden": 3, "Measuring Drone": 2},
        "The Sun Dais": {"Measuring Drone": 3, "Orbit Warden": 1, "The Orrery-Keeper": 0},
        "The Red Moon": {"Falling Star": 3, "Star Moth": 1},
        "The North Moon": {"Falling Star": 3, "Measuring Drone": 1, "The Pale Moon": 0}}),
    weights={},
    loot={
        "The Orrery-Keeper": [
            ("Keeper's Counterweight", "main_hand", "of the Vanquisher", "A brass weight on a haft. It always swings back the way it came.", None, "mace_2h", "epic"),
            ("Orbit-Turned Gauntlets", "hands", "of the Champion", "Geared at the knuckles, and the gears still turn.", "plate", None),
            ("Calibrator's Coif", "head", "of the Hunt", "Lenses on hinges, for measuring things before you shoot them.", "mail", None),
            ("Robe of the Sun Dais", "chest", "of the Physician", "Gold thread in the pattern of the rings.", "cloth", None),
            ("Inlaid Stone Band", "ring", "of the Monkey", "A sliver of the rings' stone. It's very slowly turning on your finger.", None, None),
        ],
        "The Pale Moon": [
            ("Shard of the Pale Moon", "off_hand", "of the Sorcerer", "Cold to the touch, and it gives off its own light at night.", None, "tome", "epic"),
            ("Moonlit Wraps", "wrist", "of the Prophet", "They glow faintly when you're asleep.", "cloth", None),
            ("Tidepull Leggings", "legs", "of the Assassin", "You feel lighter in them when the moon's up.", "leather", None),
            ("Eclipse Pauldrons", "shoulder", "of the Defender", "Dark on one side and bright on the other.", "plate", None),
            ("Crescent Pendant", "neck", "of the Owl", "A thin curl of the moon's crystal on a chain.", None, None),
        ],
    },
)

ZONES["The Cloudwreck"] = dict(
    kind="skull", parent="The Ascendant Bastions", levels=_CW,
    creatures={
        "Hull Crab": _creature("beast_large", _CW[0] + 1, False, "sk_sky_crab", DMG("Crushing Claw", 1.05),
                               DMG("Rivet-Snapper", 1.5, 3), BUF("Plated in Brass", armor=80)),
        "Cloud Ray": _creature("beast_fast", _CW[0] + 1, False, "sk_sky_ray", DMG("Barbed Tail"),
                               DOT("Ray Venom", 0.4, sch="nature"), DMG("Glide Past", 1.4, 3)),
        "Rigging Stalker": _creature("beast_fast", _CW[0], False, "sk_cloud_stalker", DMG("Claws"),
                                     DMG("Out of the Cloud", 1.6, 3), DEB("Tangled in Rope", agility=-18)),
        "Hull Jelly": _creature("elemental_caster", _CW[0], False, "sk_cloud_jelly", DMG("Stinging Veil", sch="magic"),
                                DOT("Jelly Burn", 0.4, sch="nature"), DEB("Numbed", agility=-16, intellect=-16)),
        "Lost Sky-Sailor": _creature("undead_warrior", _CW[1], False, "wraith_2", DMG("Boarding Cutlass"),
                                     DMG("All Hands", 1.4, 3), DEB("Cold Grip", agility=-18)),
        "Fallen Gunner": _creature("undead_warrior", _CW[1], False, "revenant_1", DMG("Ramrod"),
                                   DMG("Point-Blank Shot", 1.6, 3), DOT("Powder Burn", 0.4, sch="fire")),
        "The Unsunk Admiral": _creature("undead_caster", _CW[1], True, "wraith_pale",
            DMG("Captain's Order", sch="magic"), DMG("Broadside", 1.0, 5), DEB("Keelhauled", agility=-24, armor=-40),
            DOT("Cold of the Deep Cloud", 0.55, d=5), DMG("Going Down With the Ship", 2.1, 4, "magic")),
        "The Hull-Eater": _creature("beast_large", _CW[1], True, "sk_cloud_serpent",
            DMG("Planks in Its Teeth"), DMG("Coils Through the Wreck", 1.0, 5), DOT("Swallowed Whole", 0.55, sch="physical", d=5),
            BUF("Hide Like Tar", armor=100), DMG("A Hull in One Bite", 2.2, 4)),
    },
    encounters=_skull_table("The Cloudwreck", {"Hull Crab": 2, "Cloud Ray": 2}, {
        "The Salvage Raft": {"Hull Crab": 3, "Cloud Ray": 1},
        "The Hull Field": {"Rigging Stalker": 3, "Hull Crab": 2, "Hull Jelly": 1},
        "The Gun Graveyard": {"Fallen Gunner": 3, "Lost Sky-Sailor": 2},
        "The Long Shelf": {"Hull Jelly": 3, "Cloud Ray": 2, "The Hull-Eater": 0},
        "The Old Flagship": {"Lost Sky-Sailor": 3, "Fallen Gunner": 1, "The Unsunk Admiral": 0}}),
    weights={},
    loot={
        "The Unsunk Admiral": [
            ("Admiral's Boarding Sword", "main_hand", "of the Tiger", "Its last owner never surrendered it, even after he'd stopped breathing.", None, "sword_1h", "epic"),
            ("Greatcoat of the Lost Fleet", "chest", "of the Sorcerer", "Royal blue gone grey, buttons of tarnished bronze.", "cloth", None),
            ("Quarterdeck Greaves", "legs", "of the Defender", "Made to stand on a deck in a storm and not move.", "plate", None),
            ("Signal-Officer's Gloves", "hands", "of the Hunt", "Stiff with old salt from a sea that was never here.", "mail", None),
            ("Ring of the Last Order", "ring", "of the Physician", "Engraved inside with an order nobody followed.", None, None),
        ],
        "The Hull-Eater": [
            ("Hull-Eater's Fang", "main_hand", "of the Monkey", "As long as a cutlass and twice as sharp, with a splinter of deck still in it.", None, "polearm", "epic"),
            ("Tarhide Jerkin", "chest", "of the Wolf", "Black, slick, and nothing sticks to it except you.", "leather", None),
            ("Wreck-Diver's Helm", "head", "of the Champion", "Brass and glass. Somebody went looking for treasure in this.", "plate", None),
            ("Coil-Scale Bracers", "wrist", "of the Invoker", "They tighten a little when you're scared.", "mail", None),
            ("Splintered Figurehead Charm", "neck", "of the Assassin", "A carved face from a ship's prow, worn smooth by the cloud.", None, None),
        ],
    },
)

ZONES["The Lost Tepui"] = dict(
    kind="frontier", frontier_type="open", parent="The Cloudwreck", region="The Ascendant Bastions", levels=_LT,
    creatures={
        "Summit Tarantula": _creature("beast_fast", _LT[0], False, "spider_3", DMG("Fangs"),
                                      DOT("Urticating Hairs", 0.4, sch="nature"), DEB("Itching", agility=-16)),
        "Labyrinth Scorpion": _creature("vermin_sneaky", _LT[0], False, "scorpion", DMG("Pincers"),
                                        DOT("Black-Rock Venom", 0.45, sch="nature"), DMG("Sting From the Crack", 1.5, 3)),
        "King Vulture": _creature("beast_fast", _LT[0] + 1, False, "vulture_2", DMG("Tearing Beak"),
                                  DMG("Drop on the Weak", 1.5, 3), DEB("Circling", agility=-14)),
        "Sun-Pitcher": _creature("elemental_bruiser", _LT[1], False, "vine_strangler_1", DMG("Slick Lip"),
                                 DOT("Digestive Nectar", 0.45, sch="nature"), DEB("Slid Inside", agility=-20)),
        "Quartz Shardling": _creature("elemental_bruiser", _LT[1], False, "crystal_shardling_1", DMG("Shard Fist", 1.05),
                                      DMG("Quartz Burst", 1.4, 3, "magic"), BUF("Facets", armor=80)),
        "Cloud Wolf": _creature("beast_fast", _LT[1], False, "sk_cloud_wolf", DMG("Mist Bite"),
                                DMG("Out of the Fog", 1.6, 3), BUF("Hunting in the Cloud", attack_power=26)),
        "The Mother Pitcher": _creature("elemental_bruiser", _LT[1], True, "vine_strangler_3",
            DMG("Bell of the Pitcher"), DMG("The Rain Fills Her", 1.0, 5, "nature"), DOT("Dissolving", 0.6, sch="nature", d=5),
            DEB("Sweet Smell", agility=-24, intellect=-24), DMG("Swallowed to the Waist", 2.1, 4)),
        "Old Harpia": _creature("beast_fast", _LT[1], True, "st_bald_eagle",
            DMG("Talons Like a Bear's"), DMG("Off the Prow", 1.9, 3), DOT("Held Down and Opened", 0.6, sch="physical", d=4),
            DEB("Crest Raised", agility=-26), DMG("Snatch", 1.3, 3)),
    },
    encounters=_skull_table("The Lost Tepui", {"Summit Tarantula": 2, "King Vulture": 2}, {
        "The Black Labyrinth": {"Labyrinth Scorpion": 3, "Summit Tarantula": 2},
        "The Valley of Crystals": {"Quartz Shardling": 3, "Labyrinth Scorpion": 1},
        "The Jacuzzis": {"Sun-Pitcher": 3, "Summit Tarantula": 1, "The Mother Pitcher": 0},
        "The Outliers": {"Cloud Wolf": 3, "King Vulture": 1},
        "The Prow": {"King Vulture": 3, "Cloud Wolf": 1, "Old Harpia": 0}}),
    weights={},
    loot={
        "The Mother Pitcher": [
            ("Pitcher-Lip Bracers", "wrist", "of the Physician", "Slick on the inside, and nothing climbs out of them.", "cloth", None, "epic"),
            ("Heliamphora Mantle", "shoulder", "of the Prophet", "Red-veined leaves that turn toward the sun.", "cloth", None),
            ("Bog-Summit Leggings", "legs", "of the Wolf", "Made for the wet black ground on top of the world.", "leather", None),
            ("Nectar-Glazed Breastplate", "chest", "of the Defender", "It smells sweet, and the insects can't leave it alone.", "plate", None),
            ("Seed of the Mother Pitcher", "neck", "of the Sorcerer", "If you planted it, nothing would ever grow anywhere near it again.", None, None),
        ],
        "Old Harpia": [
            ("Harpia's Crest", "head", "of the Assassin", "Grey feathers that stand up when you're angry.", "leather", None, "epic"),
            ("Talon of the Prow", "main_hand", "of the Tiger", "A claw as big as a bear's, set on a grip of black wood.", None, "fist_weapon"),
            ("Canopy-Hunter's Hauberk", "chest", "of the Hunt", "She hunted monkeys out of the trees before the trees were gone.", "mail", None),
            ("Prow-Rock Sabatons", "feet", "of the Champion", "Made of the summit's black stone, and they grip like it does.", "plate", None),
            ("Ring of the Lost World", "ring", "of the Owl", "A pink quartz the size of a thumbnail, set in plain silver.", None, None),
        ],
    },
)

NPCS["hz_stormroost_kelsey"] = dict(name="Kelsey Draper", zone="The Stormroost", race="human", gender="female",
                                    greeting="Keep low when you cross the quill, the birds take anything that stands "
                                             "up tall. I chased storms out of Norman, Oklahoma for nine years, and "
                                             "I've never seen one sit still.")
NPCS["hz_orrery_tessaly"] = dict(name="Tessaly Ombrine", zone="The Orrery", race="aetherian", gender="female",
                                 greeting="You found it too? Then don't tell the House, please. I've measured every "
                                          "ring in this place twice, and I'm not ready to share it with anyone.")
NPCS["hz_cloudwreck_ressa"] = dict(name="Ressa Vane", zone="The Cloudwreck", race="aetherian", gender="female",
                                   greeting="If the Bastions sent you, you can tell them I'm dead. It's nearly true. "
                                            "If they didn't, mind the soft cloud and don't touch anything with a "
                                            "crest on it.")
NPCS["hz_tepui_mireya"] = dict(name="Mireya Lanz", zone="The Lost Tepui", race="human", gender="female",
                               greeting="Welcome to the top of the world. I led groups up here from Santa Elena for "
                                        "twenty years, and it was always the top of the world. It's just that now "
                                        "there's nothing underneath it.")

DROPS["Eyrie Echo"] = ("song_struck_feather", "Song-Struck Feather", "A grey feather that hums when the wind gets up. "
                                                                     "Whoever lived here once wove them into a song.", 0.75)
DROPS["Falling Star"] = ("orrery_star_chip", "Chip of a Falling Star", "A splinter of hot crystal from a star that "
                                                                         "fell into the rings and kept on burning.", 0.75)
DROPS["Lost Sky-Sailor"] = ("sky_sailors_tag", "Sky-Sailor's Tag", "A bronze tag on a chain, stamped with a ship, a "
                                                                     "berth and a name worn almost smooth.", 0.75)
DROPS["Sun-Pitcher"] = ("pitcher_nectar", "Pitcher-Plant Nectar", "Clear, sweet and faintly sour, from the bottom of "
                                                                    "a pitcher plant's bell. Don't drink it.", 0.75)
NODE_PARENT.update({"The Stormroost": "celestial_expanse", "The Orrery": "anchorfields",
                    "The Cloudwreck": "ascendant_bastions", "The Lost Tepui": "ascendant_bastions"})


# ============================================================================ THE LOWFOLD (28 Nov 2026), REVIVED
# Drawn for the White Expanse, then held back (Kyle, 28 Nov 2026: "Try not to have skull zone in 1-6 area bro. Keep the
# shape and name and move it though", then "Keep lowfold for next zone"). It waits for the Shattered Reaches: when that
# map is built, set _LF to the Reaches' skull levels and the parent to whatever the door is cut into, move the three
# PARKED_* entries into ZONES, NPCS and NODE_PARENT, and move its spec in tools/handbuilt_skull_zones.py back into SPECS.
# Not to be told where it goes.
PARKED_ZONES, PARKED_NPCS, PARKED_NODE_PARENT = {}, {}, {}
_LF = (11, 12)         # the Shattered Reaches' skull levels (28 Nov 2026)

PARKED_ZONES["The Lowfold"] = dict(
    kind="skull", parent="The Shattered Reaches", levels=_LF,
    creatures={
        "Lowfold Harpy": _creature("beast_fast", _LF[1], False, "cs_cloud_harpy", DMG("Ragged Talons"),
                                   DMG("Dive From the Mist", 1.5, 3), DEB("Shrieked At", agility=-18)),
        "Fold Storm Imp": _creature("elemental_caster", _LF[0], False, "cs_storm_imp", DMG("Spark", sch="magic"),
                                    DMG("Little Thunderclap", 1.4, 3, "magic"), DOT("Static Burn", 0.4)),
        "Grieving Foldwife": _creature("undead_caster", _LF[1], False, "cs_ring_matron", DMG("Cold Lament", sch="magic"),
                                       DOT("A Grief That Lingers", 0.4), DEB("Heavy Heart", intellect=-18)),
        "Cloudfold Jackal": _creature("beast_fast", _LF[1], False, "cs_rift_jackal", DMG("Bite"),
                                      DMG("Pack Lunge", 1.5, 3), DOT("Torn", 0.4, sch="physical")),
        "Sunken Fieldwork Golem": _creature("elemental_bruiser", _LF[1], False, "cs_worker_golem", DMG("Rusted Fist", 1.05),
                                            DMG("Furrow Slam", 1.4, 3), BUF("Packed Earth", armor=80)),
        "Reeve Ancel, Who Stayed": _creature("undead_caster", _LF[1], True, "cs_ring_spectre",
            DMG("The Reeve's Word", sch="magic"), DMG("Calling the Fold Home", 1.0, 5, "magic"),
            DOT("Cold of the Long Fall", 0.55, d=5), DEB("Bound to the Lane", agility=-24, intellect=-24),
            DMG("The Last Bell", 2.0, 4, "magic")),
        "The Orchard-Eater": _creature("beast_large", _LF[1], True, "cs_storm_roc",
            DMG("Hooked Beak"), DMG("Wings Over the Orchard", 1.0, 5), DOT("Torn Open", 0.5, sch="physical", d=4),
            BUF("Feathers Like Bark", armor=100), DMG("Stoop From the Cloud", 1.9, 4)),
    },
    encounters=_skull_table("The Lowfold", {"Cloudfold Jackal": 2, "Lowfold Harpy": 2}, {
        "The Slipped Rows": {"Sunken Fieldwork Golem": 3, "Cloudfold Jackal": 2},
        "The Old Lane": {"Lowfold Harpy": 3, "Fold Storm Imp": 2},
        "The Tilted Houses": {"Grieving Foldwife": 3, "Fold Storm Imp": 1, "Reeve Ancel, Who Stayed": 0},
        "The West Lane": {"Cloudfold Jackal": 3, "Lowfold Harpy": 1},
        "The Dark Orchard": {"Lowfold Harpy": 3, "Grieving Foldwife": 1, "The Orchard-Eater": 0}}),
    weights={},
    loot={
        "Reeve Ancel, Who Stayed": [
            ("Reeve's Chain of Office", "neck", "of the Prophet", "The fold's chain of office. The links are cold, and they never warm.", None, None),
            ("Lantern-Keeper's Robe", "chest", "of the Sorcerer", "", "cloth", None),
            ("Fold-Warden's Greaves", "legs", "of the Defender", "", "plate", None),
            ("Long-Fall Wristguards", "wrist", "of the Hunt", "", "mail", None),
            ("Bell-Rope Girdle", "waist", "of the Assassin", "", "leather", None),
        ],
        "The Orchard-Eater": [
            ("Orchard-Eater's Talon", "main_hand", "of the Tiger", "Hooked like a pruning knife, and it's taken more than apples.", None, "fist_weapon"),
            ("Barkfeather Mantle", "shoulder", "of the Wolf", "", "leather", None),
            ("Windfall Buckler", "off_hand", "of the Champion", "", None, "shield"),
            ("Seed-Heavy Staff", "two_hand", "of the Physician", "", None, "staff"),
            ("Stormcrest Coif", "head", "of the Invoker", "", "mail", None),
        ],
    },
)

PARKED_NPCS["hz_lowfold_maud"] = dict(name="Maud Ellery", zone="The Lowfold", race="human", gender="female",
                               greeting="Everyone else I've met woke up on solid ground, and I woke up down here, with "
                                        "the dead. They mostly say hello. I kept bees in Shropshire, and their "
                                        "orchard's the only thing up here that still makes any sense to me.")
PARKED_NODE_PARENT["The Lowfold"] = "shattered_reaches"
#: REVIVED (28 Nov 2026): the Shattered Reaches is built, so the Lowfold comes back in with its levels and its parent
ZONES.update(PARKED_ZONES)
NPCS.update(PARKED_NPCS)
NODE_PARENT.update(PARKED_NODE_PARENT)


def lowfold_quests():
    """Maud Ellery's four, the third one elite (the same shape as the other hidden maps'). The giver speaks the story
    and the log gets the one plain line of where in the place itself (never where the place is)."""
    lf = "the_lowfold"
    g = "hz_lowfold_maud"

    def Qw(qid, title, lvl, objectives, speech, where, turn_in, rewards, **kw):
        # the journal prints the description, so it's Maud talking; the accept beat is the plain line of where
        return Q(qid, title, g, lf, lvl, objectives, speech, where, turn_in, rewards, **kw)
    return [
        Qw("hz_lowfold_rows", "Harpies in the Rows", _LF[0],
           [{"type": "kill", "target": "Lowfold Harpy", "count": 8}, {"type": "kill", "target": "Cloudfold Jackal", "count": 6}],
           "My name's Maud Ellery. I kept bees in Shropshire, and I woke up three years ago in a field that's been "
           "sitting on a cloud for longer than anyone remembers. The fold slid off its island centuries ago, and it's "
           "been down here on the cloud ever since.\n\nThe fold's people are dead, and they keep to themselves, but "
           "the Lowfold Harpies and the Cloudfold Jackals aren't. They've taken the slipped rows for their own, and I "
           "can't get to the hives at the bottom of the fold. Clear them out of the rows for me.",
           "Mind the hedge by the hives when you're down there. The bees don't know you yet, and they won't thank you for trampling it.",
           "I walked the whole row this morning and nobody bit me.\n\nThe hives are still there, under the hedge, "
           "and they're still humming. I don't know what the bees live on down here, and I've decided not to ask.",
           R(_LF[0], ("Hive-Keeper's Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
             ("Row-Walker Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Hedge-Cutter's Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
           nxt="hz_lowfold_fields"),
        Qw("hz_lowfold_fields", "The Fields Still Worked", _LF[0] + 1,
           [{"type": "kill", "target": "Sunken Fieldwork Golem", "count": 6}, {"type": "kill", "target": "Fold Storm Imp", "count": 5}],
           "The fold had golems to work its fields, the same as every farm up here. Nobody told them the farm fell. The "
           "Sunken Fieldwork Golems are still ploughing, and they plough straight through anything in the way, me "
           "included.\n\nThe Fold Storm Imps ride the weather down off the cloud and set the golems off whenever they "
           "go quiet. Put the golems to rest, and the imps with them, and the fold might get some peace.",
           "The golems work the old lane up the east end, and the imps are never far from wherever they're working.",
           "It's quiet down here now. I'd forgotten what quiet sounds like.\n\nThe dead say the golems were older than the reeve "
           "himself. The reeve's still here, you know. He's the one who keeps the rest of them from leaving.",
           R(_LF[0] + 1, ("Furrow-Turned Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
             ("Ploughshare Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
             ("Fold-Oak Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
           nxt="hz_lowfold_reeve"),
        Qw("hz_lowfold_reeve", "The Reeve Who Stayed", _LF[1],
           [{"type": "kill", "target": "Reeve Ancel, Who Stayed", "count": 1},
            {"type": "kill", "target": "Grieving Foldwife", "count": 5}],
           "I've heard the story from every one of the dead, and they all tell it the same way. When the fold slid off its "
           "island, the reeve told everyone to stay, because help would come. It didn't, and "
           "they stayed anyway. Reeve Ancel, Who Stayed, is still in the tilted houses, still telling them to wait.\n\n"
           "The Grieving Foldwives keep his house for him, and they'll keep you from him if they can. Go up there and "
           "let him stop waiting. Take friends, because none of them want to be told it's over.",
           "Don't let him talk you round. He's had centuries of practice at telling people to wait, and he's very good at it.",
           "He's gone, and the fold's emptier than it's been in centuries.\n\nSome of them went with him, quietly. "
           "Some of them are still here, and I think they're staying for me now, which is very kind and very sad.",
           R(_LF[1], ("Reeve's Lantern Mace", "main_hand", "of the Vanquisher", None, "mace_1h", "One-Handed Mace (Str/Crit)"),
             ("Long-Wait Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
             ("Tilted-House Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
             ("Hood of the Ones Who Stayed", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
             ("Fold-Path Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
           elite=True, nxt="hz_lowfold_orchard"),
        Qw("hz_lowfold_orchard", "The Orchard-Eater", _LF[1],
           [{"type": "kill", "target": "The Orchard-Eater", "count": 1}],
           "At the top of the fold there's an orchard round a wellstone that's gone black, and something lives in it "
           "that eats the fruit and the trees and anything else that falls there. The Orchard-Eater, the dead call "
           "it, and they won't go up the west lane any more.\n\nIt's the only thing down here that frightens them. I "
           "want my bees to have that orchard back, and I want the dead to stop being frightened. Please go up there "
           "and finish it.",
           "Watch the branches over your head as well as the ground. It nests up there, and it drops on whatever's underneath.",
           "The orchard's quiet, and the dead walked up to it this evening for the first time in years.\n\nI'll take "
           "the hives up there in the spring. The fold sits on a cloud and the sky is falling apart, but there'll be "
           "honey, and that's worth something.",
           R(_LF[1], ("Orchard-Keeper's Cloak", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
             ("Windfall Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)"),
             ("Black-Wellstone Ring", "ring", "of the Sorcerer", None, None, "Ring (Int/SP)"))),
    ]


# ============================================================================ CAELORA 1-24 (29 Nov 2026)
# Kyle: "Build the skull and frontier zones first." Four skull zones and a frontier for the road from the Reaches to
# Aurelion, one on each road out of the Reaches, one off the Lenswold with the frontier behind it, and one off the
# Crownlands. Under level 30 there are no unique epics from a skull zone (Kyle's rule); the frontier's bosses carry one
# each, as every frontier's do. Not to be told where any of them is.
_AR = (14, 15)         # The Amber Run
_SPL = (15, 16)        # The Splitlight
_CO = (19, 20)         # The Coil
_SA = (21, 22)         # The Salar (frontier)
_HW = (22, 23)         # The Hedgewild

ZONES["The Amber Run"] = dict(
    kind="skull", parent="The Gilded Canopy", levels=_AR,
    creatures={
        "Resin Gecko": _creature("beast_fast", _AR[0], False, "cs_canopy_gecko", DMG("Sticky Bite"),
                                 DMG("Drop From the Wall", 1.5, 3), DEB("Glued Down", agility=-16)),
        "Amber-Wing Mantis": _creature("beast_fast", _AR[1], False, "cs_amber_mantis", DMG("Raptorial Strike"),
                                       DMG("Twin Scythes", 1.5, 3), DOT("Deep Cut", 0.4, sch="physical")),
        "Run Leech": _creature("beast_large", _AR[0], False, "cs_sap_leech", DMG("Latch"),
                               DOT("Drinking Deep", 0.45, sch="physical"), BUF("Swollen", armor=60)),
        "Amber-Caught Wraith": _creature("undead_caster", _AR[1], False, "cs_sap_wraith", DMG("Slow Cold", sch="magic"),
                                         DOT("Setting Sap", 0.4, sch="nature"), DEB("Caught in Time", agility=-18)),
        "Resin Borer": _creature("beast_large", _AR[1], False, "cs_heartwood_beetle", DMG("Mandibles", 1.05),
                                 DMG("Bore Through", 1.4, 3), BUF("Heartwood Shell", armor=80)),
        "Thawed Crawler": _creature("vermin_sneaky", _AR[1], False, "cs_root_crawler", DMG("Old Hunger"),
                                    DOT("Thousand-Year Venom", 0.45, sch="nature"), DMG("Out of the Amber", 1.5, 3)),
        "The Golden Spinner": _creature("beast_fast", _AR[1], True, "cs_rare_golden_weaver",
            DMG("Fangs"), DMG("Webs of Hardened Sap", 1.0, 5, "nature"), DOT("Venom That Sets", 0.55, sch="nature", d=5),
            DEB("Spun Tight", agility=-24), DMG("The Spinner Drops", 1.9, 4)),
        "The First Thing Caught": _creature("beast_large", _AR[1], True, "cs_boss_lanternjaw",
            DMG("Jaws Set in Amber"), DMG("A Thousand Years Hungry", 1.0, 5), DOT("Sap in the Wound", 0.55, sch="nature", d=5),
            BUF("Amber Crust", armor=100), DMG("Swallow", 2.0, 4)),
    },
    encounters=_skull_table("The Amber Run", {"Resin Gecko": 2, "Run Leech": 2}, {
        "The Seep": {"Resin Gecko": 3, "Run Leech": 2},
        "The Pooling": {"Run Leech": 3, "Amber-Caught Wraith": 2},
        "The Glass Gallery": {"Amber-Caught Wraith": 3, "Thawed Crawler": 2},
        "The Gecko Ledges": {"Resin Gecko": 3, "Amber-Wing Mantis": 2},
        "The Drip Hall": {"Amber-Wing Mantis": 3, "Resin Borer": 1, "The Golden Spinner": 0},
        "The Wound": {"Thawed Crawler": 3, "Resin Borer": 2, "The First Thing Caught": 0},
        "The Resin Cells": {"Resin Borer": 3, "Thawed Crawler": 1}}),
    weights={},
    loot={
        "The Golden Spinner": [
            ("Spinner's Silk Cord", "waist", "of the Owl", "Gold silk gone hard as wire. It doesn't fray.", "cloth", None),
            ("Sap-Webbed Jerkin", "chest", "of the Monkey", "", "leather", None),
            ("Amberglass Coif", "head", "of the Hunt", "", "mail", None),
            ("Web-Cutter's Gauntlets", "hands", "of the Champion", "", "plate", None),
            ("Fang of the Golden Spinner", "main_hand", "of the Tiger", "Still sticky at the tip.", None, "dagger"),
        ],
        "The First Thing Caught": [
            ("Amber-Locked Talisman", "neck", "of the Sorcerer", "There's a seed inside it older than the Aetherians.", None, None),
            ("Heartwood Maul", "two_hand", "of the Champion", "", None, "mace_2h"),
            ("Thaw-Worn Leggings", "legs", "of the Wolf", "", "leather", None),
            ("Robe of the Thousand Years", "chest", "of the Physician", "", "cloth", None),
            ("Crust-Plated Spaulders", "shoulder", "of the Defender", "", "plate", None),
        ],
    },
)

ZONES["The Splitlight"] = dict(
    kind="skull", parent="The South Shardcut", levels=_SPL,
    creatures={
        "Redlight Skitter": _creature("beast_fast", _SPL[0], False, "cs_chasm_skitter", DMG("Red-Hot Legs"),
                                      DMG("Skitter In", 1.4, 3), DOT("Burning Bite", 0.4, sch="fire")),
        "Goldlight Shardling": _creature("elemental_bruiser", _SPL[0], False, "sc_loose_shardling", DMG("Shard Fist", 1.05),
                                         DMG("Gold Flash", 1.4, 3, "magic"), BUF("Facets", armor=70)),
        "Greenlight Thornwing": _creature("beast_fast", _SPL[1], False, "cs_thornwing", DMG("Thorn Wings"),
                                          DOT("Green Sting", 0.4, sch="nature"), DEB("Dazzled Green", agility=-14)),
        "Bluelight Wisp": _creature("elemental_caster", _SPL[1], False, "cs_star_wisp", DMG("Cold Blue Light", sch="magic"),
                                    DMG("Flicker", 1.4, 3, "magic"), DEB("Blue-Struck", intellect=-16)),
        "Violet Glare-Drone": _creature("elemental_caster", _SPL[1], False, "cs_crystal_drone", DMG("Glare Beam", sch="magic"),
                                        DOT("Ultraviolet Burn", 0.4, sch="fire"), DEB("Snow-Blind", agility=-16)),
        "Spectrum Shard": _creature("elemental_bruiser", _SPL[0], False, "cs_splinter_shard", DMG("Splinter"),
                                    DMG("All the Colours at Once", 1.5, 3, "magic"), BUF("Refracting", armor=60)),
        "Prism-Grown Guardian": _creature("elemental_bruiser", _SPL[1], False, "sc_geode_guardian", DMG("Crystal Fist", 1.05),
                                          DMG("Ground Slam", 1.5, 3), BUF("Grown Thick", armor=80)),
        "The Whole Light": _creature("elemental_caster", _SPL[1], True, "sc_rare_old_glint",
            DMG("White Light", sch="magic"), DMG("Split Six Ways", 1.0, 5, "magic"), DEB("Blinded", agility=-24, intellect=-24),
            DOT("Sunburn Inside", 0.55, sch="fire", d=5), DMG("Noon", 2.1, 4, "magic")),
        "The Dark Between": _creature("undead_caster", _SPL[1], True, "sc_shard_wraith",
            DMG("Absence", sch="magic"), DMG("The Light Goes Out", 1.0, 5, "magic"), DOT("Cold Without Colour", 0.55, d=5),
            DEB("Grey Sight", agility=-22, intellect=-22), DMG("Nothing Left to See", 2.0, 4, "magic")),
    },
    encounters=_skull_table("The Splitlight", {"Spectrum Shard": 2, "Redlight Skitter": 2}, {
        "The Red Ray": {"Redlight Skitter": 3, "Spectrum Shard": 1},
        "The Orange Ray": {"Goldlight Shardling": 3, "Redlight Skitter": 1},
        "The Gold Ray": {"Goldlight Shardling": 3, "Spectrum Shard": 1},
        "The Green Ray": {"Greenlight Thornwing": 3, "Spectrum Shard": 1, "The Dark Between": 0},
        "The Blue Ray": {"Bluelight Wisp": 3, "Violet Glare-Drone": 1},
        "The Violet Ray": {"Violet Glare-Drone": 3, "Bluelight Wisp": 1},
        "The Prism": {"Prism-Grown Guardian": 3, "Spectrum Shard": 2, "The Whole Light": 0}}),
    weights={},
    loot={
        "The Whole Light": [
            ("Lens of the Whole Light", "off_hand", "of the Sorcerer", "Everything through it looks a little brighter than it is.", None, "tome"),
            ("Sunsplit Mantle", "shoulder", "of the Prophet", "", "cloth", None),
            ("Prismweave Vest", "chest", "of the Assassin", "", "leather", None),
            ("Noonday Breastplate", "chest", "of the Champion", "", "plate", None),
            ("Six-Colour Band", "ring", "of the Owl", "The stone's a different colour every time you look.", None, None),
        ],
        "The Dark Between": [
            ("Greyed Crystal Staff", "two_hand", "of the Invoker", "A crystal with the colour drained out of it.", None, "staff"),
            ("Colourless Wraps", "wrist", "of the Physician", "", "cloth", None),
            ("Shadowline Leggings", "legs", "of the Hunt", "", "mail", None),
            ("Lightless Greaves", "legs", "of the Defender", "", "plate", None),
            ("Eclipse-Cut Blade", "main_hand", "of the Tiger", "", None, "sword_1h"),
        ],
    },
)

ZONES["The Coil"] = dict(
    kind="skull", parent="The Lenswold", levels=_CO,
    creatures={
        "Coil Crawler": _creature("beast_large", _CO[0], False, "cs_cloud_crawler", DMG("Hooked Legs"),
                                  DMG("Curl and Roll", 1.4, 3), BUF("Shell-Plated", armor=70)),
        "Septum Crab": _creature("beast_large", _CO[0], False, "cs_glasswater_crab", DMG("Pincer", 1.05),
                                 DMG("Wall-Crack Snap", 1.5, 3), BUF("Fossil Shell", armor=80)),
        "Old Ink": _creature("elemental_caster", _CO[1], False, "cs_inkwyrm", DMG("Ink Lash", sch="magic"),
                             DOT("Ink in the Lungs", 0.4), DEB("Blacked Out", intellect=-18)),
        "Shell-Grown Tortoise": _creature("beast_large", _CO[1], False, "cs_crystal_tortoise", DMG("Beak", 1.05),
                                          DMG("Shell Slam", 1.4, 3), BUF("Grown Into the Shell", armor=90)),
        "Chamber Echo": _creature("elemental_caster", _CO[1], False, "cs_arcane_echo", DMG("Echo", sch="magic"),
                                  DMG("Said Again", 1.4, 3, "magic"), DEB("Ringing Ears", agility=-16)),
        "Founder's Shade": _creature("undead_caster", _CO[1], False, "cs_drop_shade", DMG("Cold Hand", sch="magic"),
                                     DOT("A Secret Kept", 0.4), DEB("Sworn to Silence", intellect=-18)),
        "The Coil-Maker": _creature("undead_caster", _CO[1], True, "cs_gilded_serpent",
            DMG("Tentacle", sch="magic"), DMG("The Shell Remembers", 1.0, 5, "magic"), DOT("Drawn Inward", 0.55, d=5),
            DEB("Coiled", agility=-24, armor=-40), DMG("Back Into the Chamber", 2.1, 4, "magic")),
        "Fellow Aldric Penmore, Who Walled It": _creature("humanoid_caster", _CO[1], True, "cs_rogue_scholar",
            DMG("Founding Charter", sch="magic"), DMG("Nothing Written Down", 1.0, 5, "magic"),
            DEB("Struck From the Record", intellect=-26, agility=-20), DOT("Ink Under the Skin", 0.55, d=5),
            DMG("The Wall Goes Up", 2.0, 4, "magic")),
    },
    encounters=_skull_table("The Coil", {"Coil Crawler": 2, "Septum Crab": 2}, {
        "The Outer Whorl": {"Septum Crab": 3, "Coil Crawler": 2},
        "The Middle Whorl": {"Shell-Grown Tortoise": 3, "Chamber Echo": 2, "Fellow Aldric Penmore, Who Walled It": 0},
        "The Inner Whorl": {"Old Ink": 3, "Founder's Shade": 2},
        "The Mouth": {"Coil Crawler": 3, "Septum Crab": 2},
        "The Living Chamber": {"Chamber Echo": 3, "Old Ink": 1, "The Coil-Maker": 0}}),
    weights={},
    loot={
        "The Coil-Maker": [
            ("Nacre-Lined Cloak", "back", "of the Owl", "Pearl on the inside, plain on the outside, like the shell.", None, None),
            ("Siphuncle Rod", "main_hand", "of the Invoker", "", None, "wand"),
            ("Whorl-Plated Hauberk", "chest", "of the Hunt", "", "mail", None),
            ("Tentacle-Grip Gloves", "hands", "of the Assassin", "", "leather", None),
            ("Chamberstone Helm", "head", "of the Defender", "", "plate", None),
        ],
        "Fellow Aldric Penmore, Who Walled It": [
            ("Penmore's Unwritten Ledger", "off_hand", "of the Prophet", "Every page is blank. He made sure of it.", None, "tome"),
            ("Founding Fellow's Robe", "chest", "of the Sorcerer", "", "cloth", None),
            ("Wall-Builder's Girdle", "waist", "of the Champion", "", "plate", None),
            ("Silencer's Boots", "feet", "of the Monkey", "", "leather", None),
            ("Charter-Seal Ring", "ring", "of the Physician", "The seal's been ground off.", None, None),
        ],
    },
)

ZONES["The Salar"] = dict(
    kind="frontier", frontier_type="open", parent="The Coil", region="The Lenswold", levels=_SA,
    creatures={
        # SPRITES: the flamingo, the salt walker and both bosses on their own art (CS25 + CS26, 29 Nov 2026)
        "Salt Flamingo": _creature("beast_fast", _SA[0], False, "sa_flamingo", DMG("Hooked Bill"),
                                   DMG("Wing Beat", 1.4, 3), DEB("Stood On", agility=-14)),
        "Altiplano Puma": _creature("beast_fast", _SA[1], False, "st_cougar", DMG("Claws"),
                                    DMG("From Behind the Rock", 1.7, 3), DOT("Held by the Neck", 0.45, sch="physical")),
        "Salt Crust Walker": _creature("elemental_bruiser", _SA[0], False, "sa_salt_walker", DMG("Salt Fist", 1.05),
                                       DMG("The Plates Shift", 1.5, 3), BUF("Hexagon Plating", armor=90)),
        "Mirror-Walker": _creature("elemental_caster", _SA[1], False, "cs_mirror_shade", DMG("Your Own Fist"),
                                   DMG("Upside Down", 1.5, 3, "magic"), DEB("Which One's You", agility=-18, intellect=-18)),
        "Steam Spirit": _creature("elemental_caster", _SA[1], False, "st_steam_elemental", DMG("Scald", sch="fire"),
                                  DOT("Steam Burn", 0.45, sch="fire"), DEB("Fogged", agility=-16)),
        "Altiplano Condor": _creature("beast_fast", _SA[0], False, "vulture_3", DMG("Hooked Beak"),
                                      DMG("Stoop From the Thin Air", 1.6, 3), DEB("Circling", agility=-14)),
        "Mallku": _creature("beast_fast", _SA[1], True, "sa_boss_mallku",
            DMG("Talons"), DMG("Wings Ten Feet Across", 1.0, 5), DOT("Torn on the Salt", 0.6, sch="physical", d=4),
            DEB("Thin Air", agility=-26), DMG("Out of the Sun", 1.9, 3)),
        "The Salt That Remembers": _creature("elemental_bruiser", _SA[1], True, "sa_boss_salt_memory",
            DMG("Fist of the Old Lake"), DMG("The Lake Comes Back", 1.0, 5, "nature"), DOT("Salt in the Wounds", 0.6, sch="nature", d=5),
            DEB("Drying Out", agility=-24, intellect=-24), DMG("A Mountain's Tears", 2.1, 4)),
    },
    encounters=_skull_table("The Salar", {"Salt Crust Walker": 2, "Altiplano Condor": 2}, {
        "The White": {"Salt Crust Walker": 3, "Altiplano Condor": 2},
        "The Crack": {"Altiplano Puma": 2, "Mirror-Walker": 2},
        "The Mirror": {"Mirror-Walker": 3, "Salt Crust Walker": 1},
        "Incahuasi": {"Altiplano Puma": 3, "Altiplano Condor": 1, "Mallku": 0},
        "The Red Lagoon": {"Salt Flamingo": 3, "Altiplano Puma": 1},
        "The Morning Geysers": {"Steam Spirit": 3, "Salt Crust Walker": 1, "The Salt That Remembers": 0}}),
    weights={},
    loot={
        "Mallku": [
            ("Mallku's Primary", "back", "of the Monkey", "One flight feather from a condor the size of a skiff.", None, None, "epic"),
            ("Thin-Air Hauberk", "chest", "of the Hunt", "", "mail", None),
            ("Cactus-Island Wraps", "wrist", "of the Owl", "", "cloth", None),
            ("Altiplano Stompers", "feet", "of the Champion", "", "plate", None),
            ("Condor-Hook Knife", "main_hand", "of the Tiger", "", None, "dagger"),
        ],
        "The Salt That Remembers": [
            ("Tear of the Mountain", "neck", "of the Physician", "A drop of salt water that never dries. It's warm.", None, None, "epic"),
            ("Crust-Plate Greaves", "legs", "of the Defender", "", "plate", None),
            ("Mirror-Salt Robe", "chest", "of the Sorcerer", "", "cloth", None),
            ("Geyser-Steamed Leggings", "legs", "of the Assassin", "", "leather", None),
            ("Old-Lake Staff", "two_hand", "of the Invoker", "", None, "staff"),
        ],
    },
)

ZONES["The Hedgewild"] = dict(
    kind="skull", parent="The Crownlands", levels=_HW,
    creatures={
        "Maze Bramble": _creature("elemental_bruiser", _HW[0], False, "cs_thorn_bramble", DMG("Thorns", 1.05),
                                  DOT("Bramble Scratches", 0.4, sch="physical"), DEB("Snagged", agility=-18)),
        "Hedge Strangler": _creature("elemental_bruiser", _HW[1], False, "cs_vine_strangler", DMG("Vine Lash"),
                                     DMG("Choke", 1.5, 3), DEB("Wrapped Up", agility=-20)),
        "Maze Hedgehog": _creature("beast_fast", _HW[0], False, "cs_thornback_hedgehog", DMG("Spines"),
                                   DMG("Rolled Charge", 1.4, 3), BUF("Spines Up", armor=70)),
        "Gardenseed Swarm": _creature("beast_fast", _HW[0], False, "cs_seedpod_swarm", DMG("Seed Pelting"),
                                      DOT("Seeds in the Skin", 0.4, sch="nature"), DEB("Itching Pollen", agility=-14)),
        "Rose Horror": _creature("elemental_caster", _HW[1], False, "cs_bloom_horror", DMG("Petal Lash", sch="nature"),
                                 DOT("Sweet Rot", 0.45, sch="nature"), DEB("Heady Scent", intellect=-18)),
        "Lost Guest": _creature("undead_caster", _HW[1], False, "cs_hollow_shade", DMG("A Dance Too Long", sch="magic"),
                                DOT("Lost for Good", 0.4), DEB("Which Way Out", agility=-18)),
        "Delacorte Footman": _creature("undead_warrior", _HW[1], False, "cs_warden_thrall", DMG("Silver Tray"),
                                       DMG("Shown Out", 1.4, 3), DEB("Dismissed", agility=-16)),
        "The Hedge-King": _creature("elemental_bruiser", _HW[1], True, "cs_rare_strangler_queen",
            DMG("Branch Fist"), DMG("The Maze Closes", 1.0, 5), DEB("Hedged In", agility=-26),
            DOT("Thorns Grown Through", 0.55, sch="physical", d=5), BUF("Three Centuries Thick", armor=100)),
        "Lady Imelda Delacorte, Who Planted It": _creature("undead_caster", _HW[1], True, "cs_vapour_wraith",
            DMG("The Last Waltz", sch="magic"), DMG("Guests Never Leave", 1.0, 5, "magic"), DOT("Cold Hand on Your Arm", 0.55, d=5),
            DEB("Charmed", intellect=-24, agility=-22), DMG("The Last Dance", 2.1, 4, "magic")),
    },
    encounters=_skull_table("The Hedgewild", {"Maze Bramble": 2, "Maze Hedgehog": 2}, {
        "The Outer Walks": {"Maze Bramble": 3, "Maze Hedgehog": 2, "Gardenseed Swarm": 1},
        "The Inner Walks": {"Rose Horror": 3, "Hedge Strangler": 2, "Lost Guest": 1},
        "The Folly": {"Hedge Strangler": 3, "Rose Horror": 1, "The Hedge-King": 0},
        "The Long Walk": {"Delacorte Footman": 3, "Lost Guest": 2, "Lady Imelda Delacorte, Who Planted It": 0},
        "The Carriage Sweep": {"Maze Hedgehog": 3, "Gardenseed Swarm": 1}}),
    weights={},
    loot={
        "The Hedge-King": [
            ("Crown of Clipped Thorns", "head", "of the Champion", "Someone clipped it into shape once.", "plate", None),
            ("Topiarist's Shears", "main_hand", "of the Tiger", "Two blades on a pivot, sharp enough for anything.", None, "sword_1h"),
            ("Hedgerow Leggings", "legs", "of the Wolf", "", "leather", None),
            ("Boxwood Bracers", "wrist", "of the Hunt", "", "mail", None),
            ("Green-Heart Wand", "main_hand", "of the Physician", "", None, "wand"),
        ],
        "Lady Imelda Delacorte, Who Planted It": [
            ("Dance Card of the Last Party", "off_hand", "of the Prophet", "Every name on it is crossed out but one.", None, "tome"),
            ("Ballroom Gloves", "hands", "of the Sorcerer", "", "cloth", None),
            ("Delacorte Signet", "ring", "of the Monkey", "The house's rose, worn almost smooth.", None, None),
            ("Mourning-Silk Shawl", "back", "of the Owl", "", None, None),
            ("Waltz-Step Boots", "feet", "of the Assassin", "", "leather", None),
        ],
    },
)

NPCS["hz_amber_ramon"] = dict(name="Ramon Alcantara", zone="The Amber Run", race="human", gender="male",
                              greeting="Mind your feet, it's softer than it looks over by the pools. I dug amber in "
                                       "the hills above Santiago for thirty years, and I've never seen this much of "
                                       "it in one place.")
NPCS["hz_splitlight_ingrid"] = dict(name="Ingrid Solberg", zone="The Splitlight", race="human", gender="female",
                                    greeting="Don't stare straight at the prism, it'll leave spots in your eyes for an "
                                             "hour. I ground lenses for the observatory in Tromso, and I'd have given "
                                             "my right arm to bring my students here.")
NPCS["hz_coil_gwen"] = dict(name="Gwen Pritchard", zone="The Coil", race="human", gender="female",
                            greeting="You've walked into the biggest ammonite anyone's ever seen, and nobody's written "
                                     "a word about it. I hunted fossils on the beach at Lyme Regis since I was eight, "
                                     "and this is the best day of my life.")
NPCS["hz_salar_wilmer"] = dict(name="Wilmer Choque", zone="The Salar", race="human", gender="male",
                               greeting="Welcome to the salt. I drove tourists across it from Uyuni for fifteen "
                                        "years, and I always told them the edge of the world was out there somewhere. "
                                        "I didn't think I'd find it.")
NPCS["hz_hedgewild_arthur"] = dict(name="Arthur Kemble", zone="The Hedgewild", race="human", gender="male",
                                   greeting="Keep your left hand on the hedge and you'll always get out, that's what "
                                            "we told the visitors at Hampton Court. It doesn't work here. I've tried "
                                            "it for a year.")

DROPS["Amber-Caught Wraith"] = ("bead_of_old_amber", "Bead of Old Amber", "A drop of amber that set round something "
                                                                           "too small to see. It's warm.", 0.75)
DROPS["Spectrum Shard"] = ("splinter_of_coloured_light", "Splinter of Coloured Light", "A sliver of crystal that "
                                                                                        "throws a rainbow on anything "
                                                                                        "you hold it over.", 0.75)
DROPS["Founder's Shade"] = ("founders_torn_page", "Founder's Torn Page", "A page in a fine old hand, torn out of a "
                                                                          "book. Half the words are crossed out.", 0.75)
DROPS["Salt Crust Walker"] = ("plate_of_salt_crust", "Plate of Salt Crust", "A six-sided plate of salt as thick as "
                                                                             "your thumb, cracked off a walker's back.",
                              0.75)
DROPS["Lost Guest"] = ("guests_dance_card", "Guest's Dance Card", "A little card on a ribbon with names written in it. "
                                                                  "The ink's faded to brown.", 0.75)
NODE_PARENT.update({"The Amber Run": "gilded_canopy", "The Splitlight": "south_shardcut", "The Coil": "lenswold",
                    "The Salar": "lenswold", "The Hedgewild": "crownlands"})
#: their levels go in data/zones/zone_levels.json with them (main)
CAELORA_124_LEVELS = {"The Amber Run": list(_AR), "The Splitlight": list(_SPL), "The Coil": list(_CO),
                      "The Salar": list(_SA), "The Hedgewild": list(_HW)}


def sky124_quests():
    """Each keeper's four, the third one elite. The keeper speaks the story in the journal and the accept beat is the
    plain line of where in the place itself (never where the place is)."""
    def Qw(qid, title, giver, zone, lvl, objectives, speech, where, turn_in, rewards, **kw):
        return Q(qid, title, giver, zone, lvl, objectives, speech, where, turn_in, rewards, **kw)
    ar, sl, co, sa, hw = "the_amber_run", "the_splitlight", "the_coil", "the_salar", "the_hedgewild"
    k = lambda t, n: {"type": "kill", "target": t, "count": n}      # noqa: E731
    f = lambda t, n: {"type": "fetch", "target": t, "count": n}     # noqa: E731
    return [
        # ------------------------------------------------------------------ The Amber Run
        Qw("hz_amber_seep", "Soft Amber", "hz_amber_ramon", ar, _AR[0],
           [k("Resin Gecko", 8), k("Run Leech", 6)],
           "I'm Ramon Alcantara. Back home I dug amber out of the hills above Santiago de los Caballeros, a bead at a "
           "time, and I woke up three years ago lying in the biggest piece of it in the world.\n\nIt's going soft. "
           "The Resin Geckos are licking it off the walls and the Run Leeches are drinking the pools from underneath. "
           "Clear enough of them out of the seep and the pooling that I can work in peace.",
           "You'll find the geckos thick round the seep where you came in, and the leeches in the pooling just north of it.",
           "That's the first quiet morning I've had down here.\n\nNow I can show you what's really wrong. The amber "
           "isn't only going soft, it's letting go of what's inside it.",
           R(_AR[0], ("Amber-Digger's Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
             ("Seep-Walker Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Resin-Caked Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
           nxt="hz_amber_beads"),
        Qw("hz_amber_beads", "What the Amber Kept", "hz_amber_ramon", ar, _AR[0] + 1,
           [f("bead_of_old_amber", 6), k("Thawed Crawler", 5)],
           "There's a long hall west of the pooling where the sap set round everything that was standing in it. The "
           "people who walked in there a thousand years ago are still in there, and now they're walking out. The "
           "Amber-Caught Wraiths carry beads of the old amber with them, and the Thawed Crawlers came out of it "
           "hungry.\n\nBring me the beads. I've held amber my whole life, and I want to know what's in it before I "
           "let anything else out.",
           "You'll find the wraiths in the glass gallery west of the pooling. The crawlers have spread from there to the wound.",
           "There are seeds in these, and a beetle, and one has a feather in it from no bird I've ever seen.\n\nThey're "
           "older than the Aetherians' oldest book. Something up at the top of the run is older still, and it's "
           "awake.",
           R(_AR[0] + 1, ("Bead-Strung Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
             ("Gallery-Walker's Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
             ("Set-Sap Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
           nxt="hz_amber_first"),
        Qw("hz_amber_first", "The First Thing Caught", "hz_amber_ramon", ar, _AR[1],
           [k("The First Thing Caught", 1), k("Resin Borer", 5)],
           "At the top of the run there's a split in the wood where the tree broke, and that's where the sap came "
           "from. The first of it caught something as it ran, and it held it for a thousand years. It isn't holding "
           "it any more. The First Thing Caught is loose in the wound, and the Resin Borers are chewing the way open "
           "for it. I've seen it from the end of the drip hall, and that was close enough for me.\n\nIt's been hungry for a thousand years. Take friends, and don't let it get you in its mouth.",
           "The wound's the split at the far north end of the run. The borers are working the walls on the way there.",
           "It's dead, and the wound's stopped bleeding sap for the first time since I got here.\n\nYou'd think I'd "
           "be sad about that, as an amber man, but I'm not. Pick something, you've earned it.",
           R(_AR[1], ("Wound-Split Axe", "main_hand", "of the Vanquisher", None, "axe_2h", "Two-Handed Axe (Str/Crit)"),
             ("Borer-Hide Jerkin", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
             ("Heartwood Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
             ("Hood of the Long Sleep", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
             ("Amberline Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
           elite=True, nxt="hz_amber_spinner"),
        Qw("hz_amber_spinner", "The Golden Spinner", "hz_amber_ramon", ar, _AR[1],
           [k("The Golden Spinner", 1)],
           "There's a spider in the drip hall that spins its webs out of the sap before it sets. They go hard as "
           "glass, and anything that walks into one stays there. The Golden Spinner, I call her, and she's been "
           "catching the things the amber lets go.\n\nShe caught my hat last week, with nearly my head in it. Please "
           "go up there and put an end to her.",
           "The drip hall's north of the pooling, where the sap still drips from the roof. She hangs over the middle of it.",
           "She's down, and I got my hat back.\n\nIt's got a web on it as hard as glass. I'm going to wear it anyway, "
           "and I'll tell everyone in the Canopy how I got it.",
           R(_AR[1], ("Spinner-Silk Cloak", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
             ("Web-Breaker Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)"),
             ("Ring of Hardened Sap", "ring", "of the Sorcerer", None, None, "Ring (Int/SP)"))),
        # ------------------------------------------------------------------ The Splitlight
        Qw("hz_splitlight_red", "Down the Red Ray", "hz_splitlight_ingrid", sl, _SPL[0],
           [k("Redlight Skitter", 8), k("Spectrum Shard", 6)],
           "My name's Ingrid Solberg. I ground lenses for the observatory in Tromso, and I woke up on this ray "
           "staring into the most perfect prism anyone's ever seen. I've been measuring it ever since.\n\nThe "
           "Redlight Skitters run this ray and the Spectrum Shards wander every one of them, and between them I can't "
           "set up a single instrument. Clear me some room.",
           "The skitters run the red ray where you came in, and you'll find the shards drifting on all six.",
           "There, I've set the big lens up at last.\n\nEverything on each ray has gone the colour of its light. I "
           "want to know if the light's changing them, or if they came here because of it.",
           R(_SPL[0], ("Lens-Grinder's Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
             ("Red-Ray Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Prism-Belt of the Ray", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
           nxt="hz_splitlight_splinters"),
        Qw("hz_splitlight_splinters", "Splinters of Light", "hz_splitlight_ingrid", sl, _SPL[0] + 1,
           [f("splinter_of_coloured_light", 6), k("Violet Glare-Drone", 5)],
           "Every Spectrum Shard carries splinters of the prism in it, and every splinter throws its own little "
           "rainbow. If I can measure enough of them, I'll know how the prism splits the light.\n\nThe Violet "
           "Glare-Drones out on the violet ray burn anything that comes close, and they've already cracked two of my "
           "lenses. I've measured the few I could reach, and it isn't nearly enough. Bring me the splinters, and thin the drones out while you're there.",
           "The shards drift on every ray. You'll find the drones hanging over the violet ray, south-east of the prism.",
           "These are perfect. Look at this one, it throws the whole spectrum across my hand.\n\nThe prism's "
           "splitting more than light. There's something living right in the middle of it.",
           R(_SPL[0] + 1, ("Rainbow-Cut Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
             ("Glare-Shield Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
             ("Spectrum Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
           nxt="hz_splitlight_whole"),
        Qw("hz_splitlight_whole", "The Whole Light", "hz_splitlight_ingrid", sl, _SPL[1],
           [k("The Whole Light", 1), k("Prism-Grown Guardian", 5)],
           "The light that goes into the prism comes out as six colours, and some of it doesn't come out at all. "
           "It's stayed in there for so long it's woken up. The Whole Light, I call it, all six colours at once, and "
           "the Prism-Grown Guardians stand round it.\n\nIt blinded a man who came here before me. Take friends, and "
           "don't look straight at it.",
           "It's at the prism, in the middle where every ray meets, and the guardians keep it there.",
           "It's gone, and the prism's light is cleaner than it's ever been.\n\nI watched it come apart into six "
           "colours on the way out. That's going in a paper, if anyone up here prints papers.",
           R(_SPL[1], ("Prismblade Greatsword", "main_hand", "of the Vanquisher", None, "sword_2h", "Two-Handed Sword (Str/Crit)"),
             ("Sun-Splitter's Vest", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
             ("Facet Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
             ("Hood of the Six Colours", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
             ("Ray-Walker's Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
           elite=True, nxt="hz_splitlight_dark"),
        Qw("hz_splitlight_dark", "Where the Light Runs Out", "hz_splitlight_ingrid", sl, _SPL[1],
           [k("The Dark Between", 1)],
           "At the far end of the green ray the light gives out, and the crystal's gone grey. Something lives there "
           "in what's left between the colours. The Dark Between, I call it, because I can't measure it at all.\n\n"
           "Everything that goes near it comes back without its colour. I'd like the green ray to stay green. Please "
           "go out there and finish it.",
           "The green ray runs north from the prism. The Dark Between waits at its far end, where the crystal's grey.",
           "The grey's already lifting off the crystal out there.\n\nI've no idea what it was, and I'm a scientist, so "
           "that's very annoying. Here, take something for your trouble.",
           R(_SPL[1], ("Greylight Cloak", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
             ("Colour-Kept Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)"),
             ("Ring of the Green Ray", "ring", "of the Sorcerer", None, None, "Ring (Int/SP)"))),
        # ------------------------------------------------------------------ The Coil
        Qw("hz_coil_mouth", "The Mouth of the Shell", "hz_coil_gwen", co, _CO[0],
           [k("Septum Crab", 8), k("Coil Crawler", 6)],
           "I'm Gwen Pritchard. I hunted ammonites on the beach at Lyme Regis from the age of eight, and the biggest "
           "one I ever found would fit in a wheelbarrow. This one's an island.\n\nThe Septum Crabs have moved into "
           "the outer chambers and the Coil Crawlers roll round the whorls like they own them. Clear the mouth and "
           "the outer whorl so I can start drawing.",
           "Watch the septa as you go round. Every wall's got one gap, and it's never on the side you'd guess.",
           "I've drawn the first three chambers now, and every wall between them has one gap, always on the other "
           "side from the last.\n\nSomebody walled this place off before me. The Lenswold's founders found it, and "
           "they didn't write it down.",
           R(_CO[0], ("Fossil-Hunter's Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
             ("Whorl-Walker Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Shell-Plate Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
           nxt="hz_coil_pages"),
        Qw("hz_coil_pages", "Nothing Written Down", "hz_coil_gwen", co, _CO[0] + 1,
           [f("founders_torn_page", 6), k("Old Ink", 5)],
           "The founders didn't write it down, but they did write. The Founder's Shades walk the inner whorl with "
           "pages torn out of their own books, the ones they decided nobody should read.\n\nThe Old Ink drifting "
           "through the whorl is what's left of the rest of those books. Some of the shades still tear pages out while you watch them. Bring me the pages, and get rid of "
           "the ink before it gets on everything.",
           "You'll find the shades and the ink in the inner whorl, near the middle of the shell.",
           "They didn't find this shell, you know. One of them built a wall across its door so nobody else would.\n\n"
           "He's still here, Fellow Aldric Penmore, out in the middle whorl. He's been keeping the secret for four "
           "hundred years.",
           R(_CO[0] + 1, ("Torn-Page Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
             ("Inkstained Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
             ("Septum-Wood Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
           nxt="hz_coil_penmore"),
        Qw("hz_coil_penmore", "The Fellow Who Walled It", "hz_coil_gwen", co, _CO[1],
           [k("Fellow Aldric Penmore, Who Walled It", 1), k("Shell-Grown Tortoise", 5)],
           "Fellow Aldric Penmore found this shell, and he decided the world didn't need to know about it. He walled "
           "it off and swore the others to silence, and when he died he stayed to make sure. He's out in the middle "
           "whorl, and the Shell-Grown Tortoises have grown right into the walls round him.\n\nI don't think anyone "
           "should be allowed to keep a thing like this to himself. Take friends, because he's very sure he's right.",
           "He'll tell you it's for the best. He's had four hundred years to get good at saying it, so don't stop to listen.",
           "He's gone, and so is his wall.\n\nI'm going to write all of it down, every chamber. When I'm done the "
           "Lenswold's going to have a very awkward meeting.",
           R(_CO[1], ("Penmore's Rule", "main_hand", "of the Vanquisher", None, "mace_2h", "Two-Handed Mace (Str/Crit)"),
             ("Whorl-Shell Jerkin", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
             ("Septum Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
             ("Hood of the Unwritten", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
             ("Coil-Walker's Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
           elite=True, nxt="hz_coil_tenant"),
        Qw("hz_coil_tenant", "The Coil-Maker", "hz_coil_gwen", co, _CO[1],
           [k("The Coil-Maker", 1)],
           "The animal that grew this shell lived in the chamber at the very middle, and it's never left. The Last "
           "Tenant, I've been calling it. It's been dead longer than the sky's been falling, and it still pulls "
           "everything inward toward it.\n\nI'd like to draw the living chamber, and I can't while it's there. Please "
           "go in and let it rest.",
           "The living chamber's at the very middle of the coil, at the end of the inner whorl.",
           "It's quiet in the middle now, and there's a door at the back of the chamber I've never seen before.\n\n"
           "It's made of shell, and there's light coming through it from somewhere that isn't here. I'm not brave "
           "enough to open it. You might be.",
           R(_CO[1], ("Living-Chamber Cloak", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
             ("Inward-Pull Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)"),
             ("Ring of the Last Whorl", "ring", "of the Sorcerer", None, None, "Ring (Int/SP)"))),
        # ------------------------------------------------------------------ The Salar
        Qw("hz_salar_white", "The White", "hz_salar_wilmer", sa, _SA[0],
           [k("Salt Crust Walker", 8), k("Altiplano Condor", 6)],
           "My name's Wilmer Choque. I drove tourists across this salt from Uyuni in a Land Cruiser with a cracked "
           "windscreen, and one morning I woke up in the middle of it with the sky underneath as well as on top.\n\n"
           "The Salt Crust Walkers are the plates of the salt themselves, standing up and walking, and the condors "
           "follow them for whatever they kill. Out here there's nowhere to hide from either. Thin them out round the "
           "camp for me.",
           "The walkers and the condors are all over the open white. You'll see them coming, and they'll see you.",
           "That's much better. I can walk to the cactus island again without looking over my shoulder the whole way.\n\n"
           "There's more out there than walkers. The salt's doing something it never did at home.",
           R(_SA[0], ("Salt-Flat Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
             ("Altiplano Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Crust-Plated Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
           nxt="hz_salar_mirror"),
        Qw("hz_salar_mirror", "The Mirror", "hz_salar_wilmer", sa, _SA[0] + 1,
           [k("Mirror-Walker", 6), f("plate_of_salt_crust", 6)],
           "In the rainy season at home, the water lies on the salt so flat it shows the sky back, and the tourists "
           "take photographs where you can't tell which way is up. There's a stretch like that out here, and "
           "something's started stepping out of it. The Mirror-Walkers look like whoever's looking at them.\n\nThey "
           "frighten me more than the condors. Put them down, and bring me plates of salt crust off the walkers so I "
           "can see what the salt's made of up here.",
           "The mirror's in the middle of the salt, north of the camp. The walkers are everywhere on the white.",
           "These plates have the sky inside them, like the mirror does.\n\nThe salt remembers being a lake. I think "
           "it's starting to remember too much.",
           R(_SA[0] + 1, ("Sky-in-Salt Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
             ("Mirror-Glass Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
             ("Cardon-Wood Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
           nxt="hz_salar_remembers"),
        Qw("hz_salar_remembers", "The Salt That Remembers", "hz_salar_wilmer", sa, _SA[1],
           [k("The Salt That Remembers", 1), k("Steam Spirit", 5)],
           "There's a story the old people told in the villages round the salar, about a mountain who cried, and how "
           "her tears and her milk made the salt. I told it to every group I drove. Down at the geysers in the "
           "south, the salt's stood up into something enormous, and it's crying salt water.\n\nThe Steam Spirits rise "
           "out of the geysers round it. Take friends, because it's the size of a house and it's very sad.",
           "The geysers steam at the south end of the salt, east of the camp, and it's standing among them.",
           "It's gone back down into the salt.\n\nI stood there after and listened, and the geysers sounded like "
           "someone breathing out for the last time. I'll tell that story differently now.",
           R(_SA[1], ("Geyser-Forged Greataxe", "main_hand", "of the Vanquisher", None, "axe_2h", "Two-Handed Axe (Str/Crit)"),
             ("Salt-Wind Jerkin", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
             ("Old-Lake Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
             ("Hood of the Weeping Mountain", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
             ("Salar Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
           elite=True, nxt="hz_salar_mallku"),
        Qw("hz_salar_mallku", "Mallku", "hz_salar_wilmer", sa, _SA[1],
           [k("Mallku", 1)],
           "Mallku means the condor king in Aymara, the one who rules the mountains. There's one out here on the "
           "cactus island bigger than any condor that ever lived, and it's started taking the pumas off the rocks "
           "like they were rabbits.\n\nIt flies out of the sun, so you never see it coming. I'd like to walk out to "
           "the island without wondering if today's the day. Please go and deal with it.",
           "The cactus island's in the north-west of the salt, inside its ring of black rock. Mallku nests at the top.",
           "It's down, and the sky's gone very quiet.\n\nMy grandmother would have scolded me for this. I'll light a "
           "candle for it, and I'll keep the feather.",
           R(_SA[1], ("Feather-Fletched Cloak", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
             ("Condor-Claw Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)"),
             ("Ring of the Thin Air", "ring", "of the Sorcerer", None, None, "Ring (Int/SP)"))),
        # ------------------------------------------------------------------ The Hedgewild
        Qw("hz_hedgewild_walks", "Keeping the Walks", "hz_hedgewild_arthur", hw, _HW[0],
           [k("Maze Bramble", 8), k("Maze Hedgehog", 6)],
           "I'm Arthur Kemble. I kept the maze at Hampton Court for twenty years, and I've been lost in this one for "
           "one. House Delacorte planted it for their parties, and nobody's cut it for three hundred years.\n\nThe "
           "Maze Brambles have closed half the walks and the Maze Hedgehogs nest in what's left. Cut me back the outer "
           "walks so I can see where I'm going.",
           "You'll find the brambles and the hedgehogs all through the outer walks, between the gate and the middle ring.",
           "I've got the outer walks drawn now, and the gate in the middle ring isn't where any sensible maze would "
           "put it.\n\nThere are people in here too, or there were. Their dance cards are everywhere.",
           R(_HW[0], ("Gardener's Gloves of the Walks", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
             ("Gravel-Walk Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Hedge-Cutter's Belt", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
           nxt="hz_hedgewild_guests"),
        Qw("hz_hedgewild_guests", "The Guests Who Never Left", "hz_hedgewild_arthur", hw, _HW[0] + 1,
           [f("guests_dance_card", 6), k("Rose Horror", 5)],
           "On the house's last night, the guests went into the maze at midnight for a game, and none of them came "
           "out. They're still in here looking for the way. The Lost Guests carry their dance cards, with every "
           "partner's name written in.\n\nThe Rose Horrors grew out of the beds round them and keep them company. "
           "Bring me the cards, and I'll find out who they were.",
           "You'll find the guests wandering the inner walks inside the middle ring. The rose horrors grow in the same beds.",
           "Every card's got the same name on it at the bottom, Imelda Delacorte. She danced with all of them.\n\n"
           "She planted this maze. Arthur, I said to myself, I don't think that game was an accident.",
           R(_HW[0] + 1, ("Dance-Card Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
             ("Rose-Thorn Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
             ("Boxwood Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
           nxt="hz_hedgewild_king"),
        Qw("hz_hedgewild_king", "The Hedge-King", "hz_hedgewild_arthur", hw, _HW[1],
           [k("The Hedge-King", 1), k("Hedge Strangler", 5)],
           "There's something in the folly at the middle that the hedges grow out of. It's a hedge itself, three "
           "hundred years thick, and it moves the walks when it wants to. The Hedge-King, I've named it, and the "
           "Hedge Stranglers are its hands.\n\nAs long as it's there, nobody gets out of this maze. Take friends, "
           "and take something sharp.",
           "The folly's at the very middle, inside the inner ring. Its gate's on the west side.",
           "It's down, and the walks have stopped moving.\n\nI could get out of here tomorrow, if I wanted to. I "
           "might stay a while and cut the place back into shape. It deserves that much.",
           R(_HW[1], ("Topiarist's Great Shears", "main_hand", "of the Vanquisher", None, "polearm", "Polearm (Str/Crit)"),
             ("Hedgerow Jerkin", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
             ("Clipped-Yew Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
             ("Hood of the Lost Party", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
             ("Maze-Runner's Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
           elite=True, nxt="hz_hedgewild_lady"),
        Qw("hz_hedgewild_lady", "The Lady Who Planted It", "hz_hedgewild_arthur", hw, _HW[1],
           [k("Lady Imelda Delacorte, Who Planted It", 1)],
           "Lady Imelda Delacorte planted this maze and threw the last party the house ever gave. When the guests "
           "went in, she went to the family's tomb on the long walk and waited, and she's still waiting for them to "
           "find their way to her. I've seen her at the tomb door in a ball gown, holding a candle that never burns "
           "down.\n\nI'd like the guests to be allowed to leave. Go along the long walk to the tomb "
           "and end her party.",
           "The long walk runs along the north edge of the island, outside the hedges, and the tomb's at its east end.",
           "The guests are leaving. I watched them walk out through the gate one at a time, all bowing to me.\n\n"
           "I bowed back. It seemed the only polite thing to do, and Hampton Court would have expected it.",
           R(_HW[1], ("Mourning-Lace Cloak", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
             ("Tomb-Step Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)"),
             ("Ring of the Last Party", "ring", "of the Sorcerer", None, None, "Ring (Int/SP)"))),
    ]


def caelora_quests():
    """Four givers, four quests each, the third one elite. The giver speaks the story and the log gets the one plain
    line of where in the place itself (never where the place is)."""
    def Qw(qid, title, giver, zone, lvl, objectives, speech, where, turn_in, rewards, **kw):
        return Q(qid, title, giver, zone, lvl, objectives, where, speech, turn_in, rewards, **kw)

    sr, orr, cw, lt = "the_stormroost", "the_orrery", "the_cloudwreck", "the_lost_tepui"
    return [
        # ------------------------------------------------------------------ The Stormroost
        Qw("hz_stormroost_nests", "Nests Full of Lightning", "hz_stormroost_kelsey", sr, _SR[0],
           [{"type": "kill", "target": "Roost Thunderbird", "count": 8}, {"type": "kill", "target": "Roost Raptor", "count": 6}],
           "I'm Kelsey Draper. I chased tornadoes across Oklahoma for nine years, out of Norman, and I woke up here "
           "three years ago under the only storm I've ever seen that doesn't move.\n\nWhoever built these nests left "
           "a long time ago, and the birds moved in. The Roost Thunderbirds throw lightning off their wings, and "
           "the Roost Raptors dive on anything the lightning knocks down. Thin them out so I can get to my "
           "instruments without being struck twice a day.",
           "The thunderbirds nest along both vanes. The raptors hunt up and down the quill.",
           "I walked the whole quill this morning and nothing hit me. My readings are better already.\n\nYou came a "
           "long way to find a storm. I'd like to show you what I think it's doing.",
           R(_SR[0], ("Storm Chaser's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Rain-Slick Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
             ("Lightning-Rod Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
           nxt="hz_stormroost_feathers"),
        Qw("hz_stormroost_feathers", "Song-Struck Feathers", "hz_stormroost_kelsey", sr, _SR[0] + 1,
           [{"type": "fetch", "target": "song_struck_feather", "count": 6}],
           "There are things drifting round the old nests that look like people made of wind. When one comes apart, "
           "it leaves a feather behind, and the feather hums.\n\nI recorded one on my phone before the battery died, "
           "and the hum matched the thunder to the second. Bring me six of them. If the feathers and the storm are "
           "singing the same note, I want to know who taught them.",
           "The echoes drift along both vanes, mostly round the old nests on the ledges.",
           "Listen to them, all six humming together.\n\nThey get louder when I hold them toward the tip. Something "
           "up there under the thunderhead is singing, and the storm's the song.",
           R(_SR[0] + 1, ("Humming Feather Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
             ("Windward Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
             ("Quill-Shaft Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
           nxt="hz_stormroost_stormcaller"),
        Qw("hz_stormroost_stormcaller", "The Last Stormcaller", "hz_stormroost_kelsey", sr, _SR[1],
           [{"type": "kill", "target": "The Last Stormcaller", "count": 1},
            {"type": "kill", "target": "Thunderhead Squall", "count": 5}],
           "I went up to the tip last night with my binoculars. There's someone standing at the altar under the "
           "thunderhead, feathered like the old carvings and grey as the cloud, and they're singing. They've been "
           "singing since long before I got here.\n\nThey're holding the storm in place, and the storm's tearing "
           "the island apart a little more every week. Go up and let them finish the song. Take friends, because "
           "the Thunderhead Squalls won't let you near quietly.",
           "The altar stands on the tip of the quill, under the thunderhead.",
           "It's moving at last. The storm's finally moving, out over the open sky where it belongs.\n\nI've waited three "
           "years to watch a storm leave. I didn't think I'd cry about it, and I did, a little.",
           R(_SR[1], ("Thunderstruck Greatsword", "main_hand", "of the Vanquisher", None, "sword_2h", "Two-Handed Sword (Str/Crit)"),
             ("Squall-Rider's Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
             ("Altar-Guard Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
             ("Hood of the Moving Storm", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
             ("Featherstep Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
           elite=True),
        Qw("hz_stormroost_mother", "The Thunder-Mother", "hz_stormroost_kelsey", sr, _SR[1],
           [{"type": "kill", "target": "The Thunder-Mother", "count": 1}],
           "There's one thunderbird in the old nests at the top of the west vane that's bigger than the rest put "
           "together. I call her the Thunder-Mother, and every bird on this island came out of her clutch.\n\nShe's "
           "taken to diving on my camp. I've been in a lot of storms and I've never been scared like that. Please "
           "go up and deal with her.",
           "The old nests are on the ledge at the top of the west vane. She's never far from them.",
           "She's gone, and the sky's quieter for it.\n\nThe young ones will scatter now, and some of them will "
           "find other islands. I hope they do. Take something for your trouble, you've earned it.",
           R(_SR[1], ("Nest-Raider's Glaive", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
             ("Thunderbird-Down Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
             ("Ledge-Gripper Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
        # ------------------------------------------------------------------ The Orrery
        Qw("hz_orrery_machinery", "The Machinery of Heaven", "hz_orrery_tessaly", orr, _OR[0],
           [{"type": "kill", "target": "Orbit Warden", "count": 7}, {"type": "kill", "target": "Star Moth", "count": 6}],
           "I'm Tessaly Ombrine, of the House of Measures. My house has spent four hundred years measuring the sky, "
           "and nobody in it has ever written down that this place exists. I found it chasing a number that "
           "wouldn't add up.\n\nIt's a model of the heavens you can walk on, and it's still running. The Orbit "
           "Wardens keep the rings turning, and they don't like being measured. The Star Moths are drawn to the "
           "light. Clear some of both so I can work.",
           "The wardens walk the inner orbit. The moths drift over every ring.",
           "That's much better than it was. I've had two whole hours with a measuring rod and nobody hit me with a crystal fist.\n\n"
           "The rings are counting toward something. I'd like to know what before they get there.",
           R(_OR[0], ("Ring-Walker's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Measurer's Cuffs", "wrist", "of the Invoker", "cloth", None, "Cloth Bracers (Int/SP/Crit)"),
             ("Orbit-Plated Gauntlets", "hands", "of the Defender", "plate", None, "Plate Gloves (Sta/Def/Dodge)")),
           nxt="hz_orrery_stars"),
        Qw("hz_orrery_stars", "Pieces of Falling Stars", "hz_orrery_tessaly", orr, _OR[0] + 1,
           [{"type": "fetch", "target": "orrery_star_chip", "count": 6}],
           "Every so often a star falls into the rings and keeps on burning. They're not stars, of course, but "
           "they're made of the same crystal as the moons, and they burn exactly as long as the model says a real "
           "one would.\n\nBring me chips from six of them. If I can date the crystal, I can work out when the "
           "orrery was set running.",
           "The falling stars come down on the moons. The red moon on the outer orbit catches the most.",
           "Six, and every one the same age to the year. That's not possible, and I've checked it twice.\n\nWhoever "
           "made this set every star in it at once. The thing that keeps it running is in the middle, on the dais.",
           R(_OR[0] + 1, ("Starfall Locket", "neck", "of the Physician", None, None, "Necklace (Int/Healing)"),
             ("Cloak of the Outer Orbit", "back", "of the Tiger", None, None, "Cloak (Str/Agi)"),
             ("Inlay-Woven Girdle", "waist", "of the Hunt", "mail", None, "Mail Belt (Agi/Int/AP)")),
           nxt="hz_orrery_keeper"),
        Qw("hz_orrery_keeper", "The Orrery-Keeper", "hz_orrery_tessaly", orr, _OR[1],
           [{"type": "kill", "target": "The Orrery-Keeper", "count": 1},
            {"type": "kill", "target": "Measuring Drone", "count": 4}],
           "There's a construct on the sun dais that winds the whole orrery, and it's started winding it faster. "
           "The rings are a quarter turn ahead of where they were when I arrived, and the stars are falling twice as "
           "often.\n\nI don't know what happens when it reaches the end of the count, and I'd rather not find out by "
           "standing here. Go and stop it for me. The Measuring Drones work for it, so expect company, and take friends.",
           "The sun dais is the middle of the orrery. You'll have to go round the rings to reach it.",
           "The rings have stopped. For the first time in who knows how long, everything in here is standing "
           "still.\n\nI'll write it up for the House eventually. I think I'll take my time.",
           R(_OR[1], ("Gearbreaker Maul", "main_hand", "of the Vanquisher", None, "mace_2h", "Two-Handed Mace (Str/Crit)"),
             ("Mantle of the Sun Dais", "shoulder", "of the Sorcerer", "cloth", None, "Cloth Shoulders (Int/SP)"),
             ("Drone-Hunter's Tunic", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
             ("Orbit-Linked Hauberk", "chest", "of the Owl", "mail", None, "Mail Chest (Int/Spi)"),
             ("Keeper's Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)")),
           elite=True),
        Qw("hz_orrery_moon", "The Pale Moon", "hz_orrery_tessaly", orr, _OR[1],
           [{"type": "kill", "target": "The Pale Moon", "count": 1}],
           "One of the moons on the outer orbit has woken up. It's the pale one at the north end, and it isn't "
           "staying on its moon any more. It drifts round the rings at night and anything it shines on goes "
           "cold.\n\nI'd like to measure it, honestly, but I'd like to keep my fingers more. Please put it out.",
           "The pale moon is the one at the north end of the outer orbit. It's brightest after dark.",
           "It's dark up there now, and the rings are warmer for it.\n\nI saved a chip of it for my notes. Don't "
           "tell the House I did that, either.",
           R(_OR[1], ("Moonbreaker's Spear", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
             ("Cold-Light Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
             ("Ringstone Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
        # ------------------------------------------------------------------ The Cloudwreck
        Qw("hz_cloudwreck_salvage", "Salvage Rights", "hz_cloudwreck_ressa", cw, _CW[0],
           [{"type": "kill", "target": "Hull Crab", "count": 8}, {"type": "kill", "target": "Rigging Stalker", "count": 6}],
           "I'm Ressa Vane. I was a quartermaster in the Bastions until I worked out where the ships went when they "
           "didn't come back, and then I stopped being one. Nobody comes looking for a deserter down here.\n\nI "
           "live off what I pull out of the wrecks, and so does everything else. The Hull Crabs strip the brass "
           "and the Rigging Stalkers hunt in the ropes. Clear enough of both that I can work the near wrecks again.",
           "The crabs are all over the salvage raft and the hull field. The stalkers wait in the rigging of the wrecks.",
           "That's the first full day's salvage I've had in a month.\n\nI didn't come down here only for the brass. "
           "There's something I want to do for the crews, if you'll help.",
           R(_CW[0], ("Deckhand's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Salvager's Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
             ("Brass-Bound Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
           nxt="hz_cloudwreck_tags"),
        Qw("hz_cloudwreck_tags", "Names for the Ledger", "hz_cloudwreck_ressa", cw, _CW[0] + 1,
           [{"type": "fetch", "target": "sky_sailors_tag", "count": 6}],
           "The crews never left their ships. The Lost Sky-Sailors still walk the decks as if the ships were "
           "flying, and every one of them still wears the tag the Ascendancy stamps for its sailors.\n\nThe "
           "Bastions write lost crews off as deserters, so their families don't get paid. Bring me their tags. "
           "I kept the ledgers once, and I know how to make the right people read them.",
           "The sailors walk the decks in the gun graveyard and on the old flagship at the far end of the shelf.",
           "There are six names here. Two of them I knew, and one I signed on myself.\n\nThey'll be in the ledger by the end of the "
           "week, where they should have been all along. The rest of them answer to someone on the old flagship.",
           R(_CW[0] + 1, ("Ledger-Keeper's Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
             ("Boarding Party Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
             ("Mast-Timber Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
           nxt="hz_cloudwreck_admiral"),
        Qw("hz_cloudwreck_admiral", "The Unsunk Admiral", "hz_cloudwreck_ressa", cw, _CW[1],
           [{"type": "kill", "target": "The Unsunk Admiral", "count": 1},
            {"type": "kill", "target": "Fallen Gunner", "count": 5}],
           "The old flagship at the far end of the shelf is older than any ledger in the Bastions. Its admiral "
           "never gave the order to abandon ship, and so nobody aboard ever did. He's still on the quarterdeck, and "
           "every crew that's fallen since answers to him.\n\nIf he's gone, they can stop. The Fallen Gunners still "
           "man his cannon, so go carefully, and take friends.",
           "The old flagship lies at the far north end of the shelf, past the long shelf. The admiral keeps his quarterdeck.",
           "They've stopped walking. All of them, all at once, as if somebody finally said they could go.\n\nI "
           "don't believe in much any more, but I believe in that. Choose whatever you like from what I've salvaged.",
           R(_CW[1], ("Flagship Boarding Axe", "main_hand", "of the Vanquisher", None, "axe_2h", "Two-Handed Axe (Str/Crit)"),
             ("Gunner's Leather Coat", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
             ("Quarterdeck Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
             ("Hood of the Lost Fleet", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"),
             ("Cloud-Walker's Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)")),
           elite=True),
        Qw("hz_cloudwreck_eater", "The Hull-Eater", "hz_cloudwreck_ressa", cw, _CW[1],
           [{"type": "kill", "target": "The Hull-Eater", "count": 1}],
           "Something lives under the long shelf that eats wrecks. I've watched it come up through the cloud and "
           "take half a hull in one bite, crew and all. It ate my winch last week.\n\nI'd very much like my winch "
           "back, but I'll settle for it not eating anything else. Please go and see to it.",
           "It surfaces along the long shelf, between the hull field and the old flagship.",
           "It's dead, and it had three anchors and my winch inside it.\n\nI'm keeping the winch. You can have "
           "something better.",
           R(_CW[1], ("Harpoon of the Long Shelf", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
             ("Serpent-Scale Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
             ("Hull-Stomper Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
        # ------------------------------------------------------------------ The Lost Tepui
        Qw("hz_tepui_summit", "Top of the World", "hz_tepui_mireya", lt, _LT[0],
           [{"type": "kill", "target": "Summit Tarantula", "count": 7}, {"type": "kill", "target": "Labyrinth Scorpion", "count": 6}],
           "I'm Mireya Lanz, a mountain guide from Santa Elena de Uairén, in Venezuela, and this is Roraima, or "
           "the top of it. I've led more than three hundred groups up the ramp. I was up here with eleven "
           "trekkers the night it happened, and in the morning the clouds were below us and the mountain wasn't "
           "under us any more.\n\nThe trekkers have all found their way to somewhere better, thank God, and I decided to stay. "
           "The Summit Tarantulas and the Labyrinth Scorpions have got far too big up here. Thin them out so I "
           "can walk my mountain again.",
           "The tarantulas are everywhere on the open rock. The scorpions hide in the black labyrinth to the south.",
           "That's a lot better. I walked to the jacuzzis this morning and back without a single bite.\n\nThe plants "
           "up here are older than anything in the sky, and some of them have started eating more than flies.",
           R(_LT[0], ("Summit Guide's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
             ("Mist-Damp Bracers", "wrist", "of the Invoker", "cloth", None, "Cloth Bracers (Int/SP/Crit)"),
             ("Black-Rock Gauntlets", "hands", "of the Defender", "plate", None, "Plate Gloves (Sta/Def/Dodge)")),
           nxt="hz_tepui_nectar"),
        Qw("hz_tepui_nectar", "Nectar From the Pitchers", "hz_tepui_mireya", lt, _LT[0] + 1,
           [{"type": "fetch", "target": "pitcher_nectar", "count": 6}],
           "The pitcher plants on the summit are called Heliamphora, sun pitchers, and they only grow on tepuis. "
           "Back home they were the size of a coffee cup. Up here, since the change, the Sun-Pitchers walk.\n\n"
           "Bring me nectar from six of them. If I know what's in it, I'll know what's making them grow, and "
           "whether it's going to stop.",
           "The sun-pitchers stand round the jacuzzis, the pools in the rock in the middle of the summit.",
           "It's rainwater, mostly, and sugar, and something that glows when I hold it to the sun.\n\nThey're all "
           "drinking from the same place. There's one in the jacuzzis bigger than the rest, and they're its seeds.",
           R(_LT[0] + 1, ("Pitcher-Bell Locket", "neck", "of the Physician", None, None, "Necklace (Int/Healing)"),
             ("Gran Sabana Cloak", "back", "of the Tiger", None, None, "Cloak (Str/Agi)"),
             ("Bromeliad-Woven Girdle", "waist", "of the Hunt", "mail", None, "Mail Belt (Agi/Int/AP)")),
           nxt="hz_tepui_mother"),
        Qw("hz_tepui_mother", "The Mother Pitcher", "hz_tepui_mireya", lt, _LT[1],
           [{"type": "kill", "target": "The Mother Pitcher", "count": 1},
            {"type": "kill", "target": "Sun-Pitcher", "count": 5}],
           "The big one in the jacuzzis is taller than a house. She fills with rain every afternoon and pours it out "
           "over the rock, and wherever it runs another Sun-Pitcher comes up. In a year there won't be a bare stone "
           "on the summit.\n\nI love these plants. I've shown them to three hundred groups. But this isn't how they "
           "grow, and she has to go. Take friends, because she knows you're coming.",
           "The jacuzzis are the pools in the rock in the middle of the summit. She stands in the biggest.",
           "The rock's bare again, the way it's meant to be.\n\nI kept one seed from her, a small one. I'll plant "
           "it somewhere it can't hurt anyone, and see what a normal one does up here.",
           R(_LT[1], ("Pitcher-Cutter's Greatsword", "main_hand", "of the Vanquisher", None, "sword_2h", "Two-Handed Sword (Str/Crit)"),
             ("Mantle of the Wet Summit", "shoulder", "of the Sorcerer", "cloth", None, "Cloth Shoulders (Int/SP)"),
             ("Labyrinth-Runner's Tunic", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
             ("Quartz-Studded Hauberk", "chest", "of the Owl", "mail", None, "Mail Chest (Int/Spi)"),
             ("Tepui-Stone Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)")),
           elite=True),
        Qw("hz_tepui_harpia", "Old Harpia", "hz_tepui_mireya", lt, _LT[1],
           [{"type": "kill", "target": "Old Harpia", "count": 1}],
           "A harpy eagle came up with the mountain. They live in the forest round the foot of it back home, and "
           "she must have been hunting near the top when it happened. She's grown since, like everything has.\n\n"
           "She sits on the prow at the north end and takes whatever walks out onto the rock. Last week she took "
           "a cloud wolf as big as a pony. I'd rather it wasn't me next. Please make it quick.",
           "The prow is the summit's north end, the highest rock on the mountain. She perches on it.",
           "She's gone now. The vultures will be on the prow by evening, and that's the way it's meant to go.\n\nShe "
           "was the most beautiful thing on the mountain. I'm glad it was you and not something worse.",
           R(_LT[1], ("Prow-Hunter's Spear", "main_hand", "of the Monkey", None, "polearm", "Polearm (Agi/Sta)"),
             ("Harpy-Feather Bracers", "wrist", "of the Owl", "mail", None, "Mail Bracers (Int/Spi)"),
             ("Summit-Stone Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta/Def)"))),
    ]


def write_node_pools():
    """Kyle: "I WANT to be rewarded for exploring." A skull zone's ground carries what its parent's
    does, half again as much of it, and more of it showing at once."""
    p = DATA / "gathering/node_pools.json"
    doc = json.loads(p.read_text(encoding="utf-8"))
    z = doc["zones"]
    new = False
    for zone, parent in NODE_PARENT.items():
        src = z.get(parent)
        key = zone_key(zone)
        if not src or key in z:                 # one that's there already has had its table tuned since: leave it be
            continue
        new = True
        z.pop(zone.lower().replace(" ", "_").replace("'", ""), None)     # the old spelling
        pool = json.loads(json.dumps(src))
        pool["slots"] = int(round(pool.get("slots", 12) * 1.5))
        pool["active_percent"] = min(0.8, pool.get("active_percent", 0.45) + 0.25)
        if "fishing" in pool:
            pool["fishing"]["slots"] = int(round(pool["fishing"].get("slots", 4) * 1.5))
        z[key] = pool
        _fit_fish(pool, zone)
    p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if not new:
        return
    # A skull zone sits a level or two off its parent, so a copied table can hold a herb or ore
    # that is too low to be worth picking there. The same retable every other zone goes through.
    import subprocess
    before = json.loads(p.read_text(encoding="utf-8"))["zones"]
    subprocess.run([sys.executable, str(ROOT / "tools/retable_gathering_nodes.py"), "--apply"], check=True)
    after = json.loads(p.read_text(encoding="utf-8"))        # and it only gets to change the hidden places: it took the Unwound Hours' own herbs off them on 25 Dec
    ours = {zone_key(q) for q in NODE_PARENT}
    after["zones"] = {k: (v if k in ours else before.get(k, v)) for k, v in after["zones"].items()}
    p.write_text(json.dumps(after, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _fit_fish(pool, zone):
    """Fish a skull zone's levels can catch: (lo-15)*5 <= skill <= hi*5, nearest fish swapped in."""
    fishing = pool.get("fishing")
    if not fishing or pool.get("sea"):      # the sea's fish are its own, at its 300-325 (tools/build_sea_materials.py)
        return
    lo, hi = registry_levels(zone)
    s_lo, s_hi = max(0, (lo - 15) * 5), hi * 5
    mats = json.loads((DATA / "gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    fish = {k: v["skill_range"][0] for k, v in mats.items() if v.get("material_type") == "fish"}
    fits = [f for f, sk in fish.items() if s_lo <= sk <= s_hi]
    table = {}
    for f, w in fishing["table"].items():
        if f in fish and not (s_lo <= fish[f] <= s_hi) and fits:
            f = min(fits, key=lambda g: abs(fish[g] - fish[f]))
        table[f] = table.get(f, 0) + w
    fishing["table"] = table


def registry_levels(zone):
    lv = json.loads((DATA / "zones/zone_levels.json").read_text(encoding="utf-8"))["zones"]
    return tuple(lv[zone])


def sprite_rules():
    """name -> sprite id, for creature_sprites.py (tools/build_hidden_content.SPRITES)."""
    return {c: v[3] for z in ZONES.values() for c, v in z["creatures"].items()}


def _check_names(creatures):
    """A hidden creature may not share a name with an ordinary one. creatures.json is keyed by name, so a shared
    name overwrites the ordinary creature's level and kit (19 Nov 2026: an open-world quest mob was turned into
    its hidden namesake, ten to fifteen levels up). Ordinary creatures are the ones whose kit isn't hidden_*."""
    have = json.loads((DATA / "creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    clash = sorted(n for n in creatures if n in have and not str(have[n].get("ability_kit", "")).startswith("hidden_"))
    if clash:
        raise SystemExit(f"hidden creatures share a name with ordinary ones, rename them: {clash}")


#: KEEP WHAT'S THERE (20 Nov 2026). Later passes tune this builder's output in place: tools/fix_dungeon_boss_turns.py
#: reworks boss kits ("boss_rework": "turns_pass"), loot and quest passes adjust items and text. Re-running this builder
#: for a new zone used to put 32 boss kits, 11 bosses' loot and 17 quests back the way they were first written. So by
#: default a kit, a boss's loot or a quest that already exists is left as it is and only new ones are added;
#: --rebuild writes everything fresh, and then fix_dungeon_boss_turns.py has to run again.
REBUILD = "--rebuild" in sys.argv


def _keep_existing(new, old):
    if REBUILD:
        return new
    out = dict(old)
    for k, v in new.items():
        out.setdefault(k, v)
    return out



# ============================================================================ WINTERSPRING (4 Dec 2026)
# Kyle: "maybe have 2 skull zones and 1 frontier zone in all of WS". Not to be told where any of them is.
_HF = (56, 58)         # The Hollow Fangs
_TS = (58, 60)         # The Ten Thousand Smokes (behind the Fangs)
_SI = (59, 60)         # The Singing Ice

ZONES["The Hollow Fangs"] = dict(
    kind="skull", parent="Winterspring West", levels=_HF,
    creatures={
        "Spectral Frostsaber": _creature("beast_fast", 57, False, "saber_cat", DMG("Ghost Claw"),
                                         DMG("Pounce From Nowhere", 1.5, 3), DEB("Cold Breath", sch="magic", agility=-16)),
        "Barrow Rider Shade": _creature("undead_warrior", 57, False, "az_ghost_guard", DMG("Rider's Glaive"),
                                        DMG("Charge Down the Fang", 1.5, 3), BUF("Old Discipline", armor=70)),
        "Barrow Wisp": _creature("elemental_caster", 56, False, "wisp_2", DMG("Grave Light", sch="magic"),
                                 DOT("Barrow Chill", 0.4, sch="magic"), DEB("Lead Astray", intellect=-14, agility=-14)),
        "Snowbound Revenant": _creature("elemental_bruiser", 57, False, "sk_crystal_elemental", DMG("Ice Fist"),
                                        DEB("Snowed Under", agility=-18, armor=-30), BUF("Packed Hard", armor=80)),
        "Shirra, First of the Sabers": _creature("beast_fast", 58, True, "saber_cat",
            DMG("First Claws"), DMG("Out of the Snow", 1.9, 3), DOT("Opened to the Cold", 0.55, sch="physical", d=4),
            DEB("Eyes Like Frost", agility=-26), DMG("The Pride Answers", 1.0, 5)),
        "Rider-Captain Aelthir": _creature("undead_warrior", 58, True, "az_ghost_arcanist",
            DMG("Captain's Glaive"), DMG("Ride Them Down", 1.3, 3), DMG("Every Rider at Once", 1.0, 5),
            BUF("The Line Holds", armor=100), DMG("Last Charge", 2.1, 4)),
    },
    encounters=_skull_table("The Hollow Fangs", {"Spectral Frostsaber": 2, "Barrow Wisp": 2}, {
        "The Spine": {"Barrow Rider Shade": 3, "Spectral Frostsaber": 2},
        "The Westmost Fang": {"Spectral Frostsaber": 3, "Snowbound Revenant": 1, "Shirra, First of the Sabers": 0},
        "The Long Fang": {"Barrow Wisp": 3, "Barrow Rider Shade": 2},
        "The Middle Fang": {"Barrow Wisp": 2, "Spectral Frostsaber": 2},
        "The Broken Fang": {"Snowbound Revenant": 3, "Barrow Wisp": 1},
        "The Eastmost Fang": {"Snowbound Revenant": 2, "Barrow Rider Shade": 2},
        "The Rider's Barrow": {"Barrow Rider Shade": 3, "Rider-Captain Aelthir": 0}}),
    weights={},
    loot={
        "Shirra, First of the Sabers": [
            ("Shirra's Pale Pelt", "back", "of the Assassin", "The first frostsaber anyone ever rode, and she let them.", None, None, "epic"),
            ("Sabre-Fang Claws", "main_hand", "of the Tiger", "Two fangs set in a riding glove's knuckles.", None, "fist_weapon"),
            ("Pride-Mother's Leggings", "legs", "of the Monkey", "Soft as snow, tough as hide.", "leather", None),
            ("Frost-Whisker Circlet", "head", "of the Invoker", "It tickles when danger's near.", "cloth", None),
            ("Pawprint Signet", "ring", "of the Wolf", "Pressed into silver while it was still warm.", None, None),
        ],
        "Rider-Captain Aelthir": [
            ("Glaive of the First Riders", "main_hand", "of the Champion", "It's been sharp for ten thousand years, and it's still in no hurry.", None, "polearm", "epic"),
            ("Barrow-Captain's Mantle", "shoulder", "of the Defender", "Night elf steel under a skin of frost.", "plate", None),
            ("Rider's Saddle-Mail", "chest", "of the Hunt", "Cut for a seat on a saber's back.", "mail", None),
            ("Moonlit Barrow Wraps", "wrist", "of the Prophet", "Woven for the dead, and kind to the living.", "cloth", None),
            ("Riding Spurs of Old Winterspring", "feet", "of the Monkey", "The cats never minded them.", "leather", None),
        ],
    },
)

ZONES["The Ten Thousand Smokes"] = dict(
    kind="frontier", frontier_type="open", parent="The Hollow Fangs", region="Winterspring West", levels=_TS,
    creatures={
        "Katmai Brown Bear": _creature("beast_large", 59, False, "bear_2", DMG("Maul", 1.05), DMG("Swipe", 1.5, 3),
                                       BUF("Autumn Fat", armor=80)),
        "Smoke Wraith": _creature("elemental_caster", 59, False, "st_ash_elemental", DMG("Choking Ash", sch="magic"),
                                  DOT("Ash in the Lungs", 0.45, sch="magic"), DEB("Smoke-Blind", agility=-18)),
        "Fumarole Spirit": _creature("elemental_caster", 58, False, "st_steam_elemental", DMG("Scald", sch="magic"),
                                     DMG("Vent", 1.4, 3, "magic"), DOT("Sulphur Burn", 0.4, sch="magic")),
        "Pumice Golem": _creature("elemental_bruiser", 59, False, "st_pumice_golem", DMG("Light Fist"),
                                  DMG("Crumble", 1.4, 3), BUF("Glass-Hard Skin", armor=90)),
        "Smoke-Grey Wolf": _creature("beast_fast", 58, False, "az_timber_wolf", DMG("Bite"),
                                     DEB("Hamstring", agility=-18), BUF("Pack Howl", attack_power=26)),
        "Old Four-Eighty": _creature("beast_large", 60, True, "bear_1",
            DMG("Paw the Size of a Shield"), DMG("Sits on You", 1.9, 3), DMG("The Whole Falls", 1.0, 5),
            BUF("A Whole Summer of Salmon", armor=120), HEAL("Another Fish", 2.0, 5)),
        "The Novarupta Dome": _creature("elemental_bruiser", 60, True, "st_basalt_elemental",
            DMG("Lava Fist"), DMG("The Ground Opens", 1.0, 5, "magic"), DOT("Pumice Rain", 0.55, d=5),
            DMG("Eruption", 1.3, 3, "magic"), BUF("Cooling Crust", armor=110, magic_resistance=50),
            DMG("Nineteen-Twelve", 2.2, 4, "magic")),
        "The Ash-Flow": _creature("elemental_caster", 60, True, "elemental_fire_3",
            DMG("Glowing Avalanche", sch="magic"), DMG("Burying Heat", 1.9, 3, "magic"),
            DOT("Buried Alive", 0.6, sch="magic", d=4), DEB("Can't Breathe", agility=-24, intellect=-24),
            DMG("The Valley Fills", 1.0, 5, "magic")),
    },
    encounters=_skull_table("The Ten Thousand Smokes", {"Smoke Wraith": 2, "Smoke-Grey Wolf": 2, "Pumice Golem": 1}, {
        "The Lethe Gorges": {"Fumarole Spirit": 2, "Smoke-Grey Wolf": 3},
        "Novarupta": {"Pumice Golem": 3, "Fumarole Spirit": 2, "The Novarupta Dome": 0},
        "The Fumarole Fields": {"Fumarole Spirit": 3, "Smoke Wraith": 2, "The Ash-Flow": 0},
        "Baked Mountain": {"Pumice Golem": 2, "Smoke-Grey Wolf": 2},
        "The Falls": {"Katmai Brown Bear": 4, "Old Four-Eighty": 0}}),
    weights={},
    loot={
        "Old Four-Eighty": [
            ("Paw of the Champion of the Falls", "main_hand", "of the Bear", "Every autumn he was the biggest bear on the river, and every autumn he won.", None, "fist_weapon", "epic"),
            ("Salmon-Season Hide", "chest", "of the Defender", "Thick enough to sleep through a winter in.", "leather", None),
            ("Brooks-Falls Waders", "legs", "of the Monkey", "Made for standing in the river all day, waiting.", "mail", None),
            ("Fisher's Patience Wraps", "wrist", "of the Physician", "You'd have to be patient to catch a fish this way.", "cloth", None),
            ("Bear's-Tooth Charm", "neck", "of the Champion", "He had plenty to spare.", None, None),
        ],
        "The Novarupta Dome": [
            ("Heart of the Dome", "main_hand", "of the Sorcerer", "Still hot after a century, and it'll be hot for a thousand more.", None, "staff", "epic"),
            ("Black Lava Bulwark", "off_hand", "of the Defender", "Lava that cooled in the shape of a shield, more or less.", None, "shield", "epic"),
            ("Pumice-Light Pauldrons", "shoulder", "of the Juggernaut", "Stone that floats.", "plate", None),
            ("Vent-Woven Robe", "chest", "of the Invoker", "It smells of sulphur forever.", "cloth", None),
            ("Lava-Dome Girdle", "waist", "of the Hunt", "Plates of obsidian linked with wire.", "mail", None),
        ],
        "The Ash-Flow": [
            ("Glowing Avalanche", "main_hand", "of the Vanquisher", "It came down the valley at a hundred miles an hour and it hasn't stopped.", None, "sword_2h", "epic"),
            ("Ash-Buried Hood", "head", "of the Prophet", "Dug out of three hundred feet of ash, none the worse.", "cloth", None),
            ("Pyroclast Gauntlets", "hands", "of the Champion", "Warm on the coldest day.", "plate", None),
            ("Smoke-Grey Boots", "feet", "of the Assassin", "They leave no tracks in ash.", "leather", None),
            ("Ten Thousand Smokes", "ring", "of the Sorcerer", "A grey ring that smokes very faintly.", None, None),
        ],
    },
)

ZONES["The Singing Ice"] = dict(
    kind="skull", parent="Winterspring North", levels=_SI,
    creatures={
        "Choir Wraith": _creature("undead_caster", 59, False, "wraith_pale", DMG("Cold Note", sch="magic"),
                                  DMG("Harmony", 1.4, 3, "magic"), DEB("Hold the Note", agility=-18)),
        "Ice-Blade Sentinel": _creature("elemental_bruiser", 60, False, "sk_crystal_elemental", DMG("Blade-Edge"),
                                        DMG("Shatter", 1.4, 3), BUF("Ringing Ice", armor=90)),
        "Rime Owl": _creature("beast_fast", 59, False, "ps_fen_owl", DMG("Talon"), DMG("Silent Stoop", 1.5, 3),
                              DEB("Hoot in the Still", agility=-16)),
        "Hoarfrost Wolf": _creature("beast_fast", 59, False, "az_timber_wolf", DMG("Frost Bite"),
                                    DEB("Hamstring", agility=-18), BUF("Winter Howl", attack_power=26)),
        "The Conductor": _creature("undead_caster", 60, True, "az_ghost_noble",
            DMG("Baton", sch="magic"), DMG("Fortissimo", 1.0, 5, "magic"), DEB("Out of Tune", intellect=-24, agility=-24),
            DOT("The Long Note", 0.55, d=5), DMG("Finale", 2.1, 4, "magic")),
        "The Glacier's Hymn": _creature("elemental_bruiser", 60, True, "elemental_water",
            DMG("Grinding Chord"), DMG("Every Voice at Once", 1.0, 5, "magic"), DOT("Frostbite", 0.55, d=5),
            BUF("A Mile of Ice", armor=110, magic_resistance=50), DMG("The Hymn Ends", 2.2, 4)),
    },
    encounters=_skull_table("The Singing Ice", {"Hoarfrost Wolf": 2, "Rime Owl": 2}, {
        "The Choir": {"Choir Wraith": 3, "Ice-Blade Sentinel": 2},
        "The Neck": {"Hoarfrost Wolf": 3},
        "The Still Wood": {"Rime Owl": 3, "Hoarfrost Wolf": 2},
        "The Unthawed Lake": {"Ice-Blade Sentinel": 2, "Choir Wraith": 1, "The Glacier's Hymn": 0},
        "The Conductor's Stand": {"Choir Wraith": 3, "The Conductor": 0}}),
    weights={},
    loot={
        "The Conductor": [
            ("The Conductor's Baton", "main_hand", "of the Sorcerer", "Ice, not wood. It hums when you wave it.", None, "wand", "epic"),
            ("Choirmaster's Robes", "chest", "of the Prophet", "Cut for standing very still in very cold places.", "cloth", None),
            ("Concert Hall Greaves", "legs", "of the Champion", "Plate polished so bright it hurts.", "plate", None),
            ("Tuning-Fork Pendant", "neck", "of the Invoker", "Strike it and the whole room goes quiet.", None, None),
            ("Encore Gloves", "hands", "of the Monkey", "Soft leather, for clapping.", "leather", None),
        ],
        "The Glacier's Hymn": [
            ("Chord of the Glacier", "main_hand", "of the Vanquisher", "A blade of ringing ice that never stops singing.", None, "sword_2h", "epic"),
            ("Ice-Blade Bulwark", "off_hand", "of the Defender", "One of the choir's blades, cut down to a shield.", None, "shield"),
            ("Still Wood Hauberk", "chest", "of the Hunt", "Frost in every link.", "mail", None),
            ("Unthawed Wraps", "wrist", "of the Physician", "They've never been warm.", "cloth", None),
            ("Hymnal Band", "ring", "of the Tiger", "There's a note carved inside it.", None, None),
        ],
    },
)

NPCS["hz_fangs_ysolde"] = dict(name="Ysolde Moonvale", zone="The Hollow Fangs", race="night_elf", gender="female",
                               greeting="Walk softly. The riders were laid down here with their cats, a very long time "
                                        "ago, and some of them don't know they're dead yet.")
NPCS["hz_smokes_hal"] = dict(name="Dr. Hal Olsen", zone="The Ten Thousand Smokes", race="human", gender="male",
                             greeting="Mind the gorges, they're deeper than they look. I watched this valley from the "
                                      "observatory in Anchorage for thirty years, and I never thought I'd get to walk "
                                      "across it.")
NPCS["hz_singing_pete"] = dict(name="Pete Larsen", zone="The Singing Ice", race="human", gender="male",
                               greeting="Hear that? It's in D, mostly. I played fiddle in the dance halls in Dawson City "
                                        "for forty years, and I've never heard anything sing like this place.")

DROPS["Barrow Rider Shade"] = ("riders_token", "Rider's Barrow-Token", "A silver token with a frostsaber stamped on "
                                                                       "it, cold enough to burn.", 0.75)
DROPS["Fumarole Spirit"] = ("vent_sulphur", "Vent Sulphur", "A yellow crust scraped off a fumarole's lip. It smells "
                                                            "exactly like you'd expect.", 0.75)
DROPS["Choir Wraith"] = ("frozen_note", "Frozen Note", "A splinter of ice that hums one note, very quietly, forever.",
                         0.75)
NODE_PARENT.update({"The Hollow Fangs": "winterspring_west", "The Ten Thousand Smokes": "winterspring_west",
                    "The Singing Ice": "winterspring_north"})
WINTERSPRING_LEVELS = {"The Hollow Fangs": list(_HF), "The Ten Thousand Smokes": list(_TS),
                       "The Singing Ice": list(_SI)}


# ============================================================================ THE WETLANDS (8 Dec 2026)
# One skull map off Wetlands South, placed blind (Kyle is never told where). The families' rougarou story, come true.
_RR = (36, 38)         # The Rougarou's Run

ZONES["The Rougarou's Run"] = dict(
    kind="skull", parent="Wetlands South", levels=_RR,
    creatures={
        "Feu Follet": _creature("elemental_caster", 36, False, "ps_mere_wisp", DMG("Marsh Light", sch="magic"),
                                DEB("Led Astray", intellect=-12, agility=-12), DOT("Will-o'-Burn", 0.4, sch="magic")),
        "Bayou Haint": _creature("undead_caster", 37, False, "ps_fen_drowned", DMG("Cold Hand", sch="magic"),
                                 DOT("Swamp Chill", 0.4, sch="magic"), DEB("Haunted", agility=-14)),
        "Rougarou-Bitten Trapper": _creature("humanoid_warrior", 37, False, "worgen_1", DMG("Torn Claw"),
                                             DMG("Half-Turned Lunge", 1.5, 3), BUF("Moonfever", attack_power=24)),
        "Braid Gator": _creature("beast_large", 37, False, "bayou_alligator", DMG("Jaws", 1.05),
                                 DMG("Death Roll", 1.5, 3), BUF("Thick Hide", armor=60)),
        "The Rougarou": _creature("humanoid_warrior", 38, True, "worgen_2",
            DMG("Rougarou's Claws"), DMG("Out of the Cypress", 1.9, 3), DOT("Bitten", 0.55, sch="physical", d=4),
            DEB("The Howl", agility=-22, intellect=-22), DMG("Every Story Was True", 1.0, 5)),
        "Le Grand Feu Follet": _creature("elemental_caster", 38, True, "sk_gold_wisp",
            DMG("The Great Light", sch="magic"), DMG("All the Fords at Once", 1.0, 5, "magic"),
            DOT("Burning Swamp Gas", 0.55, d=5), DEB("Follow Me", intellect=-24, agility=-24),
            HEAL("Feeds on the Lost", 2.0, 5)),
    },
    encounters=_skull_table("The Rougarou's Run", {"Braid Gator": 2, "Feu Follet": 2}, {
        "The Braid": {"Braid Gator": 3, "Feu Follet": 2, "Bayou Haint": 2},
        "The Near Hummock": {"Feu Follet": 3, "Braid Gator": 2},
        "The Crossing of Three": {"Bayou Haint": 3, "Feu Follet": 3},
        "The Feux Follets": {"Feu Follet": 4, "Bayou Haint": 2, "Le Grand Feu Follet": 0},
        "The Rougarou's Hummock": {"Rougarou-Bitten Trapper": 4, "Braid Gator": 1, "The Rougarou": 0},
        "The Drowned Cabin": {"Rougarou-Bitten Trapper": 3, "Bayou Haint": 2}}),
    weights={},
    loot={
        "The Rougarou": [
            ("Rougarou-Hide Mantle", "shoulder", "of the Monkey", "The families say you shouldn't wear it on a full moon.", "leather", None, "epic"),
            ("Cypress-Knot Cudgel", "main_hand", "of the Bear", "Carved from the root the rougarou slept under.", None, "mace_2h"),
            ("Moonfever Wraps", "wrist", "of the Physician", "They're warm, and they shouldn't be.", "cloth", None),
            ("Bayou Hunter's Hauberk", "chest", "of the Hunt", "Gator scale over chain, and three claw marks across it.", "mail", None),
            ("Traiteuse's Knot", "neck", "of the Sorcerer", "A string with nine knots in it, and a prayer in each.", None, None),
        ],
        "Le Grand Feu Follet": [
            ("Lantern of the Lost", "off_hand", "of the Invoker", "It always knows the way. It doesn't always tell you.", None, "tome", "epic"),
            ("Marsh-Light Robe", "chest", "of the Prophet", "It glows a little in the dark, and that's all it does.", "cloth", None),
            ("Ford-Walker's Treads", "feet", "of the Wolf", "They've never stepped off a ford.", "leather", None),
            ("Swamp-Gas Gauntlets", "hands", "of the Champion", "Blackened from the inside out.", "plate", None),
            ("Will-o'-Ring", "ring", "of the Tiger", "It's never where you left it.", None, None),
        ],
    },
)

NPCS["hz_run_eulalie"] = dict(name="Mamere Eulalie Doucet", zone="The Rougarou's Run", race="human", gender="female",
                              greeting="Come sit by the fire, cher, and keep your back to it. I'm a traiteuse, and I "
                                       "treated folks in Vermilion Parish for sixty years. Out here I treat the bitten.")
DROPS["Bayou Haint"] = ("haint_button", "Haint's Button", "A brass coat button, green with age, cold as the water it "
                                                          "came out of.", 0.75)
NODE_PARENT.update({"The Rougarou's Run": "wetlands_south"})
WETLANDS_LEVELS = {"The Rougarou's Run": list(_RR)}



# ============================================================================ THE BADLANDS (8 Dec 2026)
# One skull map off Badlands North, placed blind (Kyle is never told where). A piece of the Grand Staircase, whole.
_GS = (41, 43)         # The Grand Stair

ZONES["The Grand Stair"] = dict(
    kind="skull", parent="Badlands North", levels=_GS,
    creatures={
        "Vermilion Coyote": _creature("beast_fast", 41, False, "cs_rift_jackal", DMG("Bite"),
                                      DMG("Yip and Lunge", 1.5, 3), DOT("Torn Hock", 0.4, sch="physical")),
        "Stair Scorpid": _creature("beast_large", 41, False, "scorpion", DMG("Pincer", 1.05),
                                   DOT("Stair Venom", 0.45, sch="nature"), BUF("Chitin Plate", armor=60)),
        "Pink Cliff Condor": _creature("beast_fast", 42, False, "vulture_2", DMG("Talons"),
                                       DMG("Stoop From the Cliff", 1.6, 3), DEB("Buffeted", agility=-14)),
        "Banded Stone Walker": _creature("elemental_bruiser", 42, False, "golem_stone_1", DMG("Banded Fist", 1.05),
                                         DMG("Rockfall", 1.5, 3), BUF("Layered Hide", armor=70)),
        "Old Monsoon": _creature("elemental_caster", 43, True, "sk_storm_elemental",
            DMG("Monsoon Bolt", sch="nature"), DMG("Flash Flood", 1.0, 5, "nature"),
            DOT("Soaked Through", 0.55, sch="nature", d=4), DEB("Hail", agility=-22, intellect=-22),
            DMG("Every Wash at Once", 1.9, 3, "nature")),
        "Kaibab, the Last Lion": _creature("beast_large", 43, True, "ps_boss_cave_lion",
            DMG("Kaibab's Claws"), DMG("Off the Pink Cliff", 1.9, 3), DOT("Raked", 0.55, sch="physical", d=4),
            DEB("Mountain Lion's Stare", agility=-24, intellect=-24), DMG("The Last One Left", 1.0, 5)),
    },
    encounters=_skull_table("The Grand Stair", {"Vermilion Coyote": 2, "Stair Scorpid": 2}, {
        "The Grand Stair": {"Vermilion Coyote": 2, "Stair Scorpid": 2},
        "The Chocolate Step": {"Vermilion Coyote": 3, "Stair Scorpid": 3},
        "The Vermilion Step": {"Vermilion Coyote": 3, "Stair Scorpid": 2, "Pink Cliff Condor": 1},
        "The White Step": {"Banded Stone Walker": 3, "Pink Cliff Condor": 2},
        "The Grey Step": {"Banded Stone Walker": 3, "Pink Cliff Condor": 2, "Old Monsoon": 0},
        "The Pink Step": {"Pink Cliff Condor": 3, "Banded Stone Walker": 2, "Kaibab, the Last Lion": 0}}),
    weights={},
    loot={
        "Old Monsoon": [
            ("Monsoon-Front Mantle", "shoulder", "of the Sorcerer", "It smells like rain on hot rock, and it always will.", "cloth", None, "epic"),
            ("Flash-Flood Greaves", "legs", "of the Champion", "Mud dried into every joint, and they still bend.", "plate", None),
            ("Wash-Runner's Boots", "feet", "of the Monkey", "Made for getting out of a wash before the water does.", "leather", None),
            ("Hailstone Signet", "ring", "of the Prophet", "A stone of hail that hasn't melted.", None, None),
            ("Thunderhead Hauberk", "chest", "of the Hunt", "The links are cold to the touch on the hottest day.", "mail", None),
        ],
        "Kaibab, the Last Lion": [
            ("Last Lion's Pelt", "back", "of the Tiger", "The colour of the pink cliffs at sundown.", None, None, "epic"),
            ("Kaibab's Fang", "main_hand", "of the Tiger", "Long as a knife, and sharper.", None, "dagger"),
            ("Pink Cliff Spaulders", "shoulder", "of the Wolf", "Banded red and cream, like the step it came from.", "mail", None),
            ("Plateau-Walker's Wraps", "wrist", "of the Physician", "Worn soft by a long walk up.", "cloth", None),
            ("Ridgeline Girdle", "waist", "of the Bear", "Heavy, and it doesn't care.", "plate", None),
        ],
    },
)

NPCS["hz_stair_ezra"] = dict(name="Ezra Holcombe", zone="The Grand Stair", race="human", gender="male",
                             greeting="Thirty years I surveyed the Grand Staircase for the government, and I never "
                                      "got the whole thing in one look. Now it's all right here. Mind the edges.")
DROPS["Banded Stone Walker"] = ("stair_benchmark", "Brass Benchmark", "A brass survey disc stamped with an elevation "
                                                                    "and a warning not to disturb it. Something did.",
                                0.75)
NODE_PARENT.update({"The Grand Stair": "badlands_north"})
BADLANDS_LEVELS = {"The Grand Stair": list(_GS)}


def badlands_hidden_quests():
    gs = "the_grand_stair"
    return [
        Q("hz_stair_coyotes", "Coyotes on the Steps", "hz_stair_ezra", gs, _GS[0],
          [{"type": "kill", "target": "Vermilion Coyote", "count": 8}, {"type": "kill", "target": "Stair Scorpid", "count": 6}],
          "Name's Ezra Holcombe, and I surveyed this country for thirty years before it moved. The coyotes came with "
          "it, and they've figured out that a man alone on a shelf of rock is easy pickings. My knees won't take "
          "the ramps anymore, so I'm stuck on the bottom step with them. The scorpids have moved into my water "
          "barrels, too, which is a new kind of insult. Clear the Vermilion Coyotes and the Stair Scorpids off the "
          "lower steps, and I'll show you the way up.",
          "Every step has one ramp, and it's never where you'd think. Look for the cairns.",
          "Quiet on the bottom step for the first time in a month. I slept with my boots off.\n\nNow let's talk "
          "about the rest of the climb.",
          R(_GS[0], ("Surveyor's Hat-Cloth", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
            ("Step-Climber's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Ramp-Warden Gauntlets", "hands", "of the Champion", "plate", None, "Plate Gloves (Str/Sta)")),
          nxt="hz_stair_benchmarks"),
        Q("hz_stair_benchmarks", "Benchmarks", "hz_stair_ezra", gs, _GS[0] + 1,
          [{"type": "fetch", "target": "stair_benchmark", "count": 6}],
          "Every survey I ever ran on the Staircase ended with a brass benchmark set in the rock, stamped with the "
          "elevation. The stone walkers up on the white and grey steps have been prying them out and swallowing "
          "them, the way a chicken swallows grit. My whole life's work is sitting in their bellies. It sounds "
          "foolish, but I'd like them back. Bring me the benchmarks out of the Banded Stone Walkers.",
          "They're on the middle steps. Hit them hard and they come apart, benchmarks and all.",
          "That one's mine, and that one, and this one I set the year my daughter was born.\n\nThey're still "
          "accurate, too, give or take a world.",
          R(_GS[0] + 1, ("Benchmark-Strung Pendant", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)"),
            ("Contour-Line Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)"),
            ("Transit-Sight Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)")),
          nxt="hz_stair_thunderhead"),
        Q("hz_stair_thunderhead", "Old Monsoon", "hz_stair_ezra", gs, _GS[1],
          [{"type": "kill", "target": "Old Monsoon", "count": 1},
           {"type": "kill", "target": "Banded Stone Walker", "count": 5}],
          "Back home the monsoon came every summer, and every summer it killed somebody in a wash who thought the "
          "sky looked fine. Up on the grey step the monsoon's got a body. The walkers call it up, and it hangs over "
          "the step and pours flash floods down every ramp. I lost a mule to it last week, and nearly lost myself. "
          "Go up to the grey step and bring down Old Monsoon, and the walkers that call it.",
          "When you hear the water coming, get to high ground. Then turn round and fight.",
          "Blue sky over every step, and not a cloud on it. I'd forgotten what that looked like out here.\n\nThere's "
          "still the lion, though.",
          R(_GS[1], ("Rainmaker's Staff", "main_hand", "of the Invoker", None, "staff", "Staff (Int/SP)"),
            ("Floodwall Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)"),
            ("Monsoon Vestments", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)")),
          nxt="hz_stair_kaibab", elite=True),
        Q("hz_stair_kaibab", "Kaibab, the Last Lion", "hz_stair_ezra", gs, _GS[1],
          [{"type": "kill", "target": "Kaibab, the Last Lion", "count": 1}],
          "There used to be mountain lions all over the Kaibab Plateau. By the time I retired, folks said there was "
          "one left, an old male nobody had ever got close to, and they named him for the plateau. He came through "
          "with the rest of it, and he's up on the pink step now, the top of the whole stair. He's old and he's "
          "hungry, and he's taken every goat I've tried to keep. Climb to the pink step and give Kaibab, the Last "
          "Lion, a better end than starving.",
          "He waits at the edge of the pink cliffs, where the stair runs out of steps.",
          "He was the last one, and now he's gone too. I'll go up there tomorrow and sit where he sat.\n\nIt's "
          "a long way down from the top.",
          R(_GS[1], ("Plateau Hunter's Blade", "main_hand", "of the Tiger", None, "sword_1h", "Sword (Agi/Crit)"),
            ("Pink Cliff Jerkin", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Top-Step Spaulders", "shoulder", "of the Hunt", "mail", None, "Mail Shoulders (Agi/Int/AP)")),
          elite=True),
    ]

# ============================================================================ THE SEARING GORGE (8 Dec 2026)
# One skull map off the Gorge Rim, placed blind (Kyle is never told where). Iceland's lava field, and the people in it.
_HFF = (47, 49)         # The Hidden Folk's Field

ZONES["The Hidden Folk's Field"] = dict(
    kind="skull", parent="The Gorge Rim", levels=_HFF,
    creatures={
        "Field Marsh-Light": _creature("elemental_caster", 47, False, "wisp_2", DMG("Cold Glimmer", sch="frost"),
                                       DEB("Led Astray", agility=-14, intellect=-14), DOT("Chill of the Bog", 0.4, sch="frost")),
        "Lava Field Raven": _creature("beast_fast", 47, False, "dw_many_eyed_crow", DMG("Peck"),
                                      DMG("Go for the Eyes", 1.5, 3), DEB("Pecked Raw", armor=-30)),
        "Moss-Hide Ram": _creature("beast_fast", 48, False, "ram", DMG("Headbutt", 1.05),
                                   DMG("Charge Down the Lane", 1.6, 3), BUF("Thick Fleece", armor=60)),
        "Night-Walking Troll": _creature("humanoid_warrior", 48, False, "mountain_giant_granite", DMG("Boulder Fist", 1.05),
                                         DMG("Throw a Rock", 1.5, 3), BUF("Stone Skin", armor=80)),
        "Gryla": _creature("humanoid_caster", 49, True, "ps_boss_bog_hag",
            DMG("Gryla's Ladle", sch="physical"), DMG("Into the Sack", 1.9, 3), DOT("Cauldron Steam", 0.55, sch="fire", d=4),
            DEB("Thirteen Sons Come Home", agility=-22, intellect=-22), DMG("The Pot Boils Over", 1.0, 5, "fire")),
        "The Yule Cat": _creature("beast_large", 49, True, "panther_2",
            DMG("Yule Cat's Claws"), DMG("Out of the Steam", 1.9, 3), DOT("Raked to the Bone", 0.55, sch="physical", d=4),
            DEB("No New Clothes", armor=-60, agility=-20), DMG("Hungry All Winter", 1.0, 5)),
    },
    encounters=_skull_table("The Hidden Folk's Field", {"Field Marsh-Light": 2, "Lava Field Raven": 2}, {
        "The Hidden Folk's Field": {"Field Marsh-Light": 2, "Lava Field Raven": 2, "Moss-Hide Ram": 1},
        "The Milk Stones": {"Field Marsh-Light": 3, "Lava Field Raven": 2},
        "The Elf Church": {"Field Marsh-Light": 3, "Moss-Hide Ram": 2},
        "The Stoned Trolls": {"Night-Walking Troll": 3, "Moss-Hide Ram": 2},
        "Gryla's Cave": {"Night-Walking Troll": 3, "Lava Field Raven": 2, "Gryla": 0},
        "The Cat's Spring": {"Moss-Hide Ram": 2, "Field Marsh-Light": 2, "The Yule Cat": 0}}),
    weights={},
    loot={
        "Gryla": [
            ("Gryla's Sack-Cloth Mantle", "shoulder", "of the Sorcerer", "It still smells of turnips and boiled wool.", "cloth", None, "epic"),
            ("Ladle-Iron Gauntlets", "hands", "of the Champion", "Heavy enough to stir a pot the size of a house.", "plate", None),
            ("Thirteenth Son's Boots", "feet", "of the Monkey", "One of the boys left them behind. He won't be back for them.", "leather", None),
            ("Turf-Roof Signet", "ring", "of the Prophet", "Green moss grows on it overnight, every night.", None, None),
            ("Cave-Mouth Hauberk", "chest", "of the Hunt", "Hung with little bones that click when you walk.", "mail", None),
        ],
        "The Yule Cat": [
            ("The Yule Cat's Collar", "neck", "of the Tiger", "Red, worn soft, and far too big for anything you'd call a cat.", None, None, "epic"),
            ("Black Pelt Cloak", "back", "of the Wolf", "Warm as a stove, and it never quite stops purring.", None, None),
            ("Steam-Spring Leggings", "legs", "of the Physician", "Damp at the hem whatever the weather.", "cloth", None),
            ("Midwinter Girdle", "waist", "of the Bear", "Buckled with a bell that doesn't ring.", "plate", None),
            ("Cat's-Eye Bracers", "wrist", "of the Hunt", "Two green stones that catch any light going.", "mail", None),
        ],
    },
)

NPCS["hz_field_gudrun"] = dict(name="Gudrun Thorvaldsdottir", zone="The Hidden Folk's Field", race="human",
                               gender="female",
                               greeting="Mind the rocks, dear, and don't sit on any of them. There's milk on the flat one "
                                        "by the cairn, and it isn't for you.")
DROPS["Night-Walking Troll"] = ("field_iceland_spar", "Iceland Spar", "A clear crystal that splits the light in two. "
                                                                      "Turn it and it finds the sun through cloud.",
                                0.75)
NODE_PARENT.update({"The Hidden Folk's Field": "gorge_rim"})
GORGE_LEVELS = {"The Hidden Folk's Field": list(_HFF)}


def gorge_hidden_quests():
    hf = "the_hidden_folks_field"
    return [
        Q("hz_field_lights", "Lights in the Lava Field", "hz_field_gudrun", hf, _HFF[0],
          [{"type": "kill", "target": "Field Marsh-Light", "count": 8},
           {"type": "kill", "target": "Lava Field Raven", "count": 6}],
          "I'm Gudrun, and I farmed sheep under the lava fields at home for fifty years. My grandmother taught me to "
          "leave milk on the rocks for the hidden folk, and to never follow a light you didn't light yourself. The "
          "lights out here are the second kind, and the ravens follow them to see who falls. Two of the drilling "
          "crew went in after a light last week, and only one came back. Put out the Field Marsh-Lights in the "
          "lanes, and the Lava Field Ravens with them.",
          "Stay in the moss lanes, and if a light calls your name, don't answer it.",
          "No lights tonight, and the ravens have gone quiet. The hidden folk will be glad of the peace as well, I "
          "think.\n\nThere's still the trolls to talk about.",
          R(_HFF[0], ("Sheep-Fold Shawl", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
            ("Moss-Lane Treads", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Lava-Field Gauntlets", "hands", "of the Champion", "plate", None, "Plate Gloves (Str/Sta)")),
          nxt="hz_field_spar"),
        Q("hz_field_spar", "Iceland Spar", "hz_field_gudrun", hf, _HFF[0] + 1,
          [{"type": "fetch", "target": "field_iceland_spar", "count": 6}],
          "Back home we tell the children that trolls turn to stone in the sunlight. Out here it's true, and every "
          "morning the ones on the north side stop wherever the sun finds them. At night they walk again. They carry "
          "Iceland spar in their bellies, the crystal the old sailors used to find the sun through cloud. If I hang "
          "enough of it round the Milk Stones, the light will find them before they find me. Bring me the spar out "
          "of the Night-Walking Trolls.",
          "Go at dusk, when they're stiff and slow. By midnight they're quick enough to catch you.",
          "Look how it splits the light. I'll hang these on the cairn tonight, and we'll see who's standing still "
          "in the morning.",
          R(_HFF[0] + 1, ("Sunstone Pendant", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)"),
            ("Troll-Hide Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)"),
            ("Spar-Lens Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)")),
          nxt="hz_field_gryla"),
        Q("hz_field_gryla", "Gryla", "hz_field_gudrun", hf, _HFF[1],
          [{"type": "kill", "target": "Gryla", "count": 1},
           {"type": "kill", "target": "Night-Walking Troll", "count": 5}],
          "Every Icelandic child knows about Gryla, the troll-woman who comes down from the mountains at Christmas "
          "with a sack for the naughty ones. She's real here, and she keeps her cave in the north-west corner of the "
          "field with a pot on the fire that's big enough to bathe in. The trolls fetch for her, and lately they've "
          "been fetching from our camp. I'm too old to be afraid of her, but I'm not too old to want her gone. Go "
          "into Gryla's cave and finish her, and the trolls who carry her sack.",
          "She throws her pot when she's cornered. Don't be where it lands.",
          "So she's gone, and her sack with her. My grandmother would have laughed to hear it.\n\nThere's one "
          "more thing out there, though, and it's hers.",
          R(_HFF[1], ("Pot-Stirrer's Staff", "main_hand", "of the Invoker", None, "staff", "Staff (Int/SP)"),
            ("Cave-Door Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)"),
            ("Christmas-Eve Vestments", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)")),
          nxt="hz_field_yule_cat", elite=True),
        Q("hz_field_yule_cat", "The Yule Cat", "hz_field_gudrun", hf, _HFF[1],
          [{"type": "kill", "target": "The Yule Cat", "count": 1}],
          "Gryla kept a cat, and the story says it eats anyone who hasn't got new clothes by Christmas. We used to "
          "knit all autumn so nobody would be caught. It's out by the hot spring in the south-west of the field, a "
          "black cat the size of a barn, and it's been hungry since the day it came through. With Gryla gone, it's "
          "got nobody to feed it. Go down to the spring and give the Yule Cat an end before it comes looking for "
          "supper.",
          "It hides in the steam. Wait for it to show itself, then don't let it go back in.",
          "It's gone, then. I'll knit you something anyway, because the old habits don't care what's true.\n\n"
          "Come back before winter and it'll be ready.",
          R(_HFF[1], ("Yule Cat's Fang", "main_hand", "of the Tiger", None, "dagger", "Dagger (Agi/Crit)"),
            ("Knitted Jerkin", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Hot-Spring Spaulders", "shoulder", "of the Hunt", "mail", None, "Mail Shoulders (Agi/Int/AP)")),
          elite=True),
    ]


# ============================================================================ THE BURNING STEPPES (8 Dec 2026)
# One skull map off the West Steppes, placed blind (Kyle is never told where). The Gobi's red cliffs and its worm.
_FCL = (56, 58)        # The Flaming Cliffs

ZONES["The Flaming Cliffs"] = dict(
    kind="skull", parent="The West Steppes", levels=_FCL,
    creatures={
        "Gobi Scorpion": _creature("beast_fast", 56, False, "scorpion", DMG("Pincer"),
                                   DMG("Tail Strike", 1.5, 3), DOT("Desert Venom", 0.4, sch="nature")),
        "Singing Dune Whirl": _creature("elemental_caster", 56, False, "sc_heap_dust_devil", DMG("Sand Lash", sch="nature"),
                                        DEB("Sand in the Eyes", agility=-16, intellect=-16), DMG("The Dune Sings", 1.4, 3, "nature")),
        "Cliff Lammergeier": _creature("beast_fast", 57, False, "vulture_2", DMG("Talon Rake"),
                                       DMG("Drop the Bone", 1.6, 3), DEB("Torn Open", armor=-40)),
        "Olgoi Wormling": _creature("beast_large", 57, False, "cs_blight_grub", DMG("Gnash", 1.05),
                                    DOT("Acid Spit", 0.45, sch="nature"), BUF("Thick Hide", armor=70)),
        "The Almas": _creature("humanoid_warrior", 58, True, "sb4_almas",
            DMG("Wild Man's Fists"), DMG("Thrown From the Ledge", 1.9, 3), DEB("Half-Man's Howl", agility=-22, strength=-22),
            BUF("Hair Like Felt", armor=120), DMG("Out of the Cave", 1.0, 5)),
        "The Olgoi-Khorkhoi": _creature("beast_large", 58, True, "sb4_olgoi_khorkhoi",
            DMG("Swallow Whole"), DMG("Burst From the Sand", 1.9, 3), DOT("Yellow Venom", 0.55, sch="nature", d=4),
            DMG("Death at a Distance", 1.3, 4, "nature"), DEB("Sand-Blind", agility=-20, intellect=-20)),
    },
    encounters=_skull_table("The Flaming Cliffs", {"Gobi Scorpion": 2, "Singing Dune Whirl": 2}, {
        "The Flaming Cliffs": {"Gobi Scorpion": 2, "Olgoi Wormling": 2, "Cliff Lammergeier": 1},
        "The Herders' Well": {"Gobi Scorpion": 3, "Cliff Lammergeier": 2},
        "The Egg Ledges": {"Olgoi Wormling": 3, "Cliff Lammergeier": 2},
        "The Saxaul Grove": {"Gobi Scorpion": 3, "Singing Dune Whirl": 2},
        "The Singing Dunes": {"Singing Dune Whirl": 3, "Olgoi Wormling": 2},
        "The Bone Pit": {"Cliff Lammergeier": 3, "Olgoi Wormling": 2},
        "The Almas Cave": {"Cliff Lammergeier": 2, "Gobi Scorpion": 2, "The Almas": 0},
        "The Worm's Nest": {"Olgoi Wormling": 3, "Singing Dune Whirl": 2, "The Olgoi-Khorkhoi": 0}}),
    weights={},
    loot={
        "The Almas": [
            ("Almas-Hair Mantle", "shoulder", "of the Bear", "Rust-red hair felted thick. It's warmer than it has any right to be.", "leather", None, "epic"),
            ("Cave-Ledge Greaves", "legs", "of the Champion", "Scratched all over, as if something tried to climb out of them.", "plate", None),
            ("Wild Man's Wraps", "wrist", "of the Prophet", "They smell of smoke and juniper.", "cloth", None),
            ("Felted Hunter's Girdle", "waist", "of the Hunt", "Stitched with a herder's knot nobody uses any more.", "mail", None),
            ("Ledge-Finder Ring", "ring", "of the Tiger", "It's always cold on the side that faces the cliffs.", None, None),
        ],
        "The Olgoi-Khorkhoi": [
            ("Worm-Gut Hauberk", "chest", "of the Hunt", "Red, smooth and seamless. It doesn't feel like it was made.", "mail", None, "epic"),
            ("Spark-Struck Mitts", "hands", "of the Sorcerer", "The hair on your arms stands up when you put them on.", "cloth", None),
            ("Trench-Runner Boots", "feet", "of the Monkey", "Worn smooth on the soles, like the trenches.", "leather", None),
            ("Nest-Wall Pauldrons", "shoulder", "of the Defender", "Grit's still working its way out of the joints.", "plate", None),
            ("Yellow Venom Choker", "neck", "of the Invoker", "A drop of something yellow, sealed in a bead of red glass.", None, None),
        ],
    },
)

# THE EIGHT LAKES (9 Dec 2026): the frontier behind the Flaming Cliffs. Kyle: "One frontier zone". Placed blind.
_EL = (58, 59)         # The Eight Lakes (frontier): 58-59, the Steppes aren't pure 60

ZONES["The Eight Lakes"] = dict(
    kind="frontier", frontier_type="open", parent="The Flaming Cliffs", region="The West Steppes", levels=_EL,
    creatures={
        "Khangai Grey Wolf": _creature("beast_fast", 58, False, "worg_1", DMG("Bite"), DEB("Hamstring", agility=-18),
                                       BUF("Pack Howl", attack_power=26)),
        "Argali Ram": _creature("beast_large", 59, False, "ram", DMG("Horn Butt", 1.05), DMG("Headlong Charge", 1.5, 3),
                                BUF("Thick Fleece", armor=80)),
        "Lus Wisp": _creature("elemental_caster", 58, False, "ps_mere_wisp", DMG("Cold Water", sch="frost"),
                              DOT("Pulled Under", 0.45, sch="frost"), DEB("Lake-Chill", agility=-16, intellect=-16)),
        "Larch-Root Savdag": _creature("elemental_bruiser", 59, False, "golem_stone_2", DMG("Stone Fist"),
                                       DMG("The Hill Shrugs", 1.4, 3), BUF("Rooted", armor=90)),
        "The Taimen King": _creature("beast_large", 59, True, "sb4_taimen_king",
            DMG("River-Wolf's Jaws"), DMG("Drags You Under", 1.9, 3), DOT("Torn on the Teeth", 0.55, d=4),
            BUF("Cold-Water Muscle", armor=110), DMG("Thrashing in the Shallows", 1.0, 5)),
        "The Savdag of the Cone": _creature("elemental_bruiser", 59, True, "sb4_savdag",
            DMG("The Mountain's Fist"), DMG("Rockslide", 1.0, 5), DOT("Cinders", 0.55, sch="fire", d=5),
            BUF("Older Than the Lava", armor=110, magic_resistance=50), DMG("The Cone Wakes", 2.2, 4, "fire")),
        "The Lus of the Eighth Lake": _creature("elemental_caster", 59, True, "sb4_lus",
            DMG("Black Water", sch="frost"), DMG("Under the Ice", 1.9, 3, "frost"), DOT("Drowning", 0.6, sch="frost", d=4),
            DEB("Nobody Asked", agility=-24, intellect=-24), DMG("The Whole Lake Rises", 1.0, 5, "frost")),
    },
    encounters=_skull_table("The Eight Lakes", {"Khangai Grey Wolf": 2, "Argali Ram": 2}, {
        "Tseveen's Shore": {"Khangai Grey Wolf": 3, "Argali Ram": 1},
        "The Larch Woods": {"Khangai Grey Wolf": 3, "Larch-Root Savdag": 2},
        "The Lava Fields": {"Larch-Root Savdag": 3, "Argali Ram": 2},
        "The Cone": {"Larch-Root Savdag": 3, "The Savdag of the Cone": 0},
        "The Cold Lake": {"Lus Wisp": 3, "Argali Ram": 1, "The Taimen King": 0},
        "The Eighth Lake": {"Lus Wisp": 4, "The Lus of the Eighth Lake": 0}}),
    weights={},
    loot={
        "The Taimen King": [
            ("Jaw of the River-Wolf", "main_hand", "of the Tiger", "The teeth point backwards, so nothing it bites gets away.", None, "dagger", "epic"),
            ("Taimen-Scale Hauberk", "chest", "of the Hunt", "Red at the tail end, like the fish.", "mail", None),
            ("Cold Lake Waders", "legs", "of the Monkey", "Waterproof, and they'll stay that way.", "leather", None),
            ("Fly-Tier's Gloves", "hands", "of the Physician", "Nimble enough to tie a mouse-hair fly.", "cloth", None),
            ("Riverbed Stone", "ring", "of the Champion", "Smooth as an egg, and cold however long you wear it.", None, None),
        ],
        "The Savdag of the Cone": [
            ("Heart of the Cone", "main_hand", "of the Vanquisher", "The last of the lava, cooled round a stone that was already old.", None, "mace_2h", "epic"),
            ("Black Scoria Bulwark", "off_hand", "of the Defender", "Light as cork and hard as iron.", None, "shield", "epic"),
            ("Crater-Rim Pauldrons", "shoulder", "of the Juggernaut", "They sit on your shoulders like a mountain does.", "plate", None),
            ("Mountain-Master's Vestments", "chest", "of the Prophet", "Embroidered with the hills of a country you've never seen.", "cloth", None),
            ("Larch-Gold Girdle", "waist", "of the Wolf", "Leather the colour of the larches in autumn.", "leather", None),
        ],
        "The Lus of the Eighth Lake": [
            ("Mirror of the Eighth Lake", "main_hand", "of the Sorcerer", "A staff of black larch with a lake in the top of it, and it ripples.", None, "staff", "epic"),
            ("Undertow Leggings", "legs", "of the Invoker", "Woven from something that was water a moment ago.", "cloth", None),
            ("Spirit-Asked Greaves", "legs", "of the Champion", "Somebody asked first, before they made these.", "plate", None),
            ("Khadag-Bound Bracers", "wrist", "of the Hunt", "Wrapped in blue silk, the way you'd wrap an offering.", "mail", None),
            ("Pendant of the Still Water", "neck", "of the Owl", "Look into it long enough and you'll see the bottom of the lake.", None, None),
        ],
    },
)

NPCS["hz_lakes_tseveen"] = dict(name="Grandfather Tseveen", zone="The Eight Lakes", race="human", gender="male",
                                greeting="Sit, sit. I've been up here since the sky changed, keeping the ovoos, and "
                                         "nobody's come to sit by my fire in all that time.")
DROPS["Lus Wisp"] = ("lakes_torn_khadag", "Torn Khadag", "A long scarf of blue silk, torn off an ovoo and soaked "
                                                         "through. It's still the colour of the sky.", 0.75)
NODE_PARENT.update({"The Eight Lakes": "west_steppes"})

NPCS["hz_cliffs_bolormaa"] = dict(name="Bolormaa Tserendorj", zone="The Flaming Cliffs", race="human", gender="female",
                                  greeting="Sit down and have some tea, it's salty and you'll hate it. And don't walk on "
                                           "the sand where it's smooth.")
DROPS["Olgoi Wormling"] = ("cliffs_swallowed_egg", "Swallowed Fossil Egg", "A stone egg, smooth from the inside of "
                                                                         "a worm. It's older than anything alive.",
                           0.75)
NODE_PARENT.update({"The Flaming Cliffs": "west_steppes"})
STEPPES_LEVELS = {"The Flaming Cliffs": list(_FCL), "The Eight Lakes": list(_EL)}


def steppes_hidden_quests():
    fc = "the_flaming_cliffs"
    el = "the_eight_lakes"
    return [
        Q("hz_cliffs_well", "The Herders' Well", "hz_cliffs_bolormaa", fc, _FCL[0],
          [{"type": "kill", "target": "Gobi Scorpion", "count": 8},
           {"type": "kill", "target": "Singing Dune Whirl", "count": 6}],
          "I'm Bolormaa, and I drove camels round Bayanzag for thirty years before the sky changed. The tourists "
          "came to see the cliffs where the eggs were found, and I sold them tea and told them about the worm, and "
          "we all laughed. Nobody's laughing now. The scorpions have found my well, and the dunes in the middle "
          "have started singing the way they did when I was a girl, which is never a good sign. Put down the Gobi "
          "Scorpions round the well, and the Singing Dune Whirls that come down out of the dunes.",
          "Shake your boots out every morning. You'll thank me the first time you do it.",
          "The well's quiet and the dunes have stopped singing. I'll make you tea, and you'll drink it, even the "
          "salt.\n\nThen we'll talk about the eggs.",
          R(_FCL[0], ("Camel-Driver's Shawl", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
            ("Gravel-Road Treads", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Well-Warden Gauntlets", "hands", "of the Champion", "plate", None, "Plate Gloves (Str/Sta)")),
          nxt="hz_cliffs_eggs"),
        Q("hz_cliffs_eggs", "Eggs in the Red", "hz_cliffs_bolormaa", fc, _FCL[0] + 1,
          [{"type": "fetch", "target": "cliffs_swallowed_egg", "count": 6}],
          "The cliffs are full of dinosaur eggs, turned to stone a hundred million years ago. The old museums took "
          "the best ones, and the rest stayed in the rock where they belonged. Now the worm's young are digging "
          "them out and swallowing them, and I don't know why, and I don't like not knowing. My father found an egg "
          "here when he was a boy and put it back, because you don't keep what the Gobi buries. Bring me the eggs "
          "out of the Olgoi Wormlings, and I'll put every one back where it came from.",
          "The wormlings like the red ground on the egg ledges. Watch for the sand moving when nothing's blowing it.",
          "Six eggs, and every one of them warm. A stone egg shouldn't be warm.\n\nI'll put them back tonight, "
          "and I'll sleep badly.",
          R(_FCL[0] + 1, ("Egg-Ledge Pendant", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)"),
            ("Red-Dust Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)"),
            ("Fossil-Hunter's Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)")),
          nxt="hz_cliffs_almas"),
        Q("hz_cliffs_almas", "The Almas", "hz_cliffs_bolormaa", fc, _FCL[1],
          [{"type": "kill", "target": "The Almas", "count": 1},
           {"type": "kill", "target": "Cliff Lammergeier", "count": 5}],
          "My grandmother saw an almas once, a wild man covered in red hair, walking along a ridge in the Altai. "
          "She said he looked at her like he was deciding something, and then he left. This one doesn't leave. He "
          "lives in a cave in the far corner of the cliffs, and the lammergeiers follow him for whatever he throws off "
          "the ledge. Last week he threw one of my camels. Go to the almas cave and finish the Almas, and the "
          "Cliff Lammergeiers that eat after him.",
          "He fights from the ledge if he can. Make him come down to you.",
          "So he's gone. My grandmother would want me to be sorry, and I'm trying.\n\nThere's only the worm now, "
          "and the worm is the reason all of them came.",
          R(_FCL[1], ("Wild Man's Cudgel", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"),
            ("Cave-Mouth Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)"),
            ("Altai Vestments", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)")),
          nxt="hz_cliffs_worm", elite=True),
        Q("hz_cliffs_worm", "The Olgoi-Khorkhoi", "hz_cliffs_bolormaa", fc, _FCL[1],
          [{"type": "kill", "target": "The Olgoi-Khorkhoi", "count": 1}],
          "Every herder in the south Gobi knows about the Olgoi-Khorkhoi. It's red like a gut, as long as a man, and "
          "it spits a poison that kills a camel where it stands. The scientists never found one, and they told us "
          "it was a story for keeping children out of the dunes. Every trench in this place is one it dug, and it's "
          "in the nest at the end of the longest one, turning round and round. Go to the worm's nest and finish the "
          "Olgoi-Khorkhoi before it digs its way out to the steppe.",
          "Don't stand on the smooth sand in the nest, and don't stand still. It knows where your feet are.",
          "The scientists were wrong, and my grandmother was right. That's how it usually goes.\n\nI'll tell the "
          "herders on the steppe, and they'll laugh at me, and that's fine.",
          R(_FCL[1], ("Worm-Tooth Dagger", "main_hand", "of the Tiger", None, "dagger", "Dagger (Agi/Crit)"),
            ("Trench-Crawler's Jerkin", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Red Gobi Spaulders", "shoulder", "of the Hunt", "mail", None, "Mail Shoulders (Agi/Int/AP)")),
          elite=True),
        # ------------------------------------------------------------------ The Eight Lakes (frontier)
        Q("hz_lakes_ask", "Ask Before You Take", "hz_lakes_tseveen", el, _EL[0],
          [{"type": "kill", "target": "Khangai Grey Wolf", "count": 8},
           {"type": "kill", "target": "Larch-Root Savdag", "count": 5}],
          "I'm Tseveen, and I grazed sheep in the Khangai for sixty years. These are the Eight Lakes, every one of "
          "them, lava and larch and all. Back home you ask the lake before you fish it and the mountain before you "
          "cut its trees, and the spirits leave you alone. Up here nobody asked, because nobody was here to ask, and "
          "the spirits have gone sour. The wolves have gone sour with them, and the little savdags in the larch "
          "throw stones at anything that moves. Put down the Khangai Grey Wolves and the Larch-Root Savdags round "
          "the outer lakes, so I can get round my ovoos again.",
          "The wolves hunt the shores in threes, and the savdags look like boulders until they stand up.",
          "I walked to the third lake this morning, and nothing threw a stone at me the whole way.\n\nNow the ovoos, and "
          "then we'll talk about the ones who are angriest.",
          R(_EL[0], ("Herder's Felt Boots", "feet", "of the Bear", "leather", None, "Leather Boots (Str/Sta)"),
            ("Larch-Smoke Shawl", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
            ("Ovoo-Keeper's Gauntlets", "hands", "of the Champion", "plate", None, "Plate Gloves (Str/Sta)")),
          nxt="hz_lakes_khadag"),
        Q("hz_lakes_khadag", "Blue Silk", "hz_lakes_tseveen", el, _EL[0] + 1,
          [{"type": "fetch", "target": "lakes_torn_khadag", "count": 6}],
          "There's an ovoo on every neck of land between the lakes, a pile of stones with blue silk tied round the "
          "pole, and I've kept every one of them since I came. The khadags are offerings, the colour of the sky, so "
          "the spirits know we're asking and not just taking. The wisps out of the lakes have been tearing them off "
          "and dragging them under. I've no more silk to tie. Bring me the khadags back from the Lus Wisps, and "
          "I'll wash them and tie them on again.",
          "The wisps come up out of the cold lake and the eighth lake, mostly. They don't like being looked at.",
          "Six of them, soaked through and still blue. I'll have them dry by tonight.\n\nThe spirits will know "
          "someone's asking again. That's half of it. The other half is the ones who won't listen.",
          R(_EL[0] + 1, ("Sky-Blue Sash", "waist", "of the Prophet", "cloth", None, "Cloth Belt (Int/Spi)"),
            ("Lakeshore Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
            ("Offering-Tier's Bracers", "wrist", "of the Monkey", "leather", None, "Leather Wrists (Agi/Sta)")),
          nxt="hz_lakes_cone"),
        Q("hz_lakes_cone", "The Cone and the Cold Lake", "hz_lakes_tseveen", el, _EL[1],
          [{"type": "kill", "target": "The Savdag of the Cone", "count": 1},
           {"type": "kill", "target": "The Taimen King", "count": 1}],
          "Two of them won't listen to silk. The savdag of the cone is the master of the mountain, and he's been "
          "throwing cinders down on the larch since the day the lakes came through. In the cold lake there's a "
          "taimen as long as a boat, the river-wolf, and he's eaten every fish in it and started on the argali that "
          "come down to drink. Back home I'd go up the mountain and ask them both, but they're past asking. Go to the "
          "cone and the cold lake, and finish the Savdag of the Cone and the Taimen King.",
          "The cone's crater has one way in, from the south-west. The taimen keeps to the cold lake on the east side.",
          "The cone's gone quiet, and the cold lake's still. I'll leave milk at both of them tomorrow, the way you "
          "should.\n\nThere's only the eighth lake now, inside the lava.",
          R(_EL[1], ("River-Wolf Harpoon", "main_hand", "of the Hunt", None, "polearm", "Polearm (Agi/Sta)"),
            ("Cone-Walker's Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)"),
            ("Ash-Gold Robe", "chest", "of the Sorcerer", "cloth", None, "Cloth Chest (Int/SP/Crit)")),
          nxt="hz_lakes_eighth", elite=True),
        Q("hz_lakes_eighth", "The Eighth Lake", "hz_lakes_tseveen", el, _EL[1],
          [{"type": "kill", "target": "The Lus of the Eighth Lake", "count": 1}],
          "The eighth lake is the biggest and the deepest, and the lava closed round it when the cone last woke, so "
          "you can only reach its shore through three gaps in the flow. Its lus is the oldest spirit up here, and it's "
          "the one that sent the wisps after my silk. It isn't angry about one thing. It's angry that it came through "
          "to a place where nobody knew to ask it anything, and I can't fix that with silk. Go through the lava to the "
          "eighth lake, and finish the Lus of the Eighth Lake.",
          "Take your best. The water's cold enough to stop your heart, and it'll try.",
          "All eight of them are quiet, for the first time since I got here.\n\nI'll keep the ovoos "
          "anyway. Somebody has to ask, even when nobody's answering.",
          R(_EL[1], ("Khangai Larch Longbow", "ranged", "of the Tiger", None, "bow", "Bow (Agi/Crit)"),
            ("Still-Water Spaulders", "shoulder", "of the Prophet", "mail", None, "Mail Shoulders (Int/Spi/Healing)"),
            ("Lus-Asked Leggings", "legs", "of the Bear", "plate", None, "Plate Legs (Str/Sta)")),
          elite=True),
    ]


def wetlands_hidden_quests():
    rr = "the_rougarous_run"
    return [
        Q("hz_run_lights", "Don't Follow the Lights", "hz_run_eulalie", rr, _RR[0],
          [{"type": "kill", "target": "Feu Follet", "count": 8}, {"type": "kill", "target": "Bayou Haint", "count": 6}],
          "I'm Eulalie Doucet, and I've been a traiteuse since before your mama was born. Back home we told the "
          "children not to follow the feux follets, the lights over the water, because they'd lead you off the path "
          "and drown you. Out here the lights are real, and so are the haints they leave behind. Every soul the lights "
          "drown stands up and walks the fords. Put out the Feu Follets and lay the Bayou Haints down, and I'll pray "
          "over them proper.",
          "Whatever you do out there, don't follow a light that moves when you look at it.",
          "The fords are dark tonight, the way they're supposed to be. I said a prayer for every one of them.\n\n"
          "There's still the big one, though, and there's still him.",
          R(_RR[0], ("Traiteuse's Shawl", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
            ("Ford-Runner's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Haint-Warder Gauntlets", "hands", "of the Champion", "plate", None, "Plate Gloves (Str/Sta)")),
          nxt="hz_run_buttons"),
        Q("hz_run_buttons", "Brass Buttons", "hz_run_eulalie", rr, _RR[0] + 1,
          [{"type": "fetch", "target": "haint_button", "count": 6}],
          "Every haint out there still has a button off the coat they drowned in. If I've got the button, I can "
          "say a prayer with the name sewn under it, and a prayer with a name in it carries a long way. My husband "
          "drowned in the Atchafalaya when I was thirty, and I never got to say one for him. I've been saying "
          "everybody else's ever since, to make up for it. Bring me the buttons off the Bayou Haints, and I'll say "
          "them all.",
          "The haints keep to the fords and the middle crossing. They come up out of the water slow.",
          "Six names, and I've said them all. One of them was a Doucet, and I don't know which branch.\n\nThat'll "
          "keep me up tonight.",
          R(_RR[0] + 1, ("Button-Strung Necklace", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)"),
            ("Bayou-Woven Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)"),
            ("Drowned Man's Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)")),
          nxt="hz_run_rougarou"),
        Q("hz_run_rougarou", "The Rougarou", "hz_run_eulalie", rr, _RR[1],
          [{"type": "kill", "target": "The Rougarou", "count": 1},
           {"type": "kill", "target": "Rougarou-Bitten Trapper", "count": 5}],
          "Every family in south Louisiana has a rougarou story, and I've told mine a thousand times to keep the "
          "children home after dark. I never believed it. Then we came through, and the story came with us, and "
          "now he hunts the far hummock with the trappers he's bitten running at his heels. I treated two of them "
          "before they turned, and I couldn't save either one. Go to the far hummock and end the Rougarou, and his "
          "bitten with him.",
          "He's on the north-east hummock, where the cypress grows thickest. You'll smell him first.",
          "It's done, then. I always told the children the rougarou couldn't cross running water.\n\nTurns out he "
          "could. Turns out you could too.",
          R(_RR[1], ("Rougarou Slayer's Blade", "main_hand", "of the Tiger", None, "sword_1h", "Sword (Agi/Crit)"),
            ("Moon-Ward Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def/Dodge)"),
            ("Vermilion Vestments", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)"),
            ("Bitten Hunter's Jerkin", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)")),
          elite=True),
        Q("hz_run_grand", "Le Grand Feu Follet", "hz_run_eulalie", rr, _RR[1],
          [{"type": "kill", "target": "Le Grand Feu Follet", "count": 1}],
          "The little lights all come from one big one, out over the water in the south-east, and it's been leading "
          "folks off the fords for three years. I watched it take a boy from the landing last summer. He walked into "
          "the black water smiling, like he was going home. I've never wanted anything dead as bad as I want that "
          "light put out. Go and put out Le Grand Feu Follet, and don't you look straight at it.",
          "Fight it with your eyes half shut if you have to. It only needs you to want to follow.",
          "The water's dark from one end of the braid to the other. I'm going to sit here a while and look at it.\n\n"
          "You go on home now, and don't follow any lights on the way.",
          R(_RR[1], ("Lightless Staff", "main_hand", "of the Invoker", None, "staff", "Staff (Int/SP)"),
            ("Swamp-Gas Spaulders", "shoulder", "of the Hunt", "mail", None, "Mail Shoulders (Agi/Int/AP)"),
            ("Fordwatch Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta)")),
          elite=True),
    ]


def winterspring_quests():
    hf, ts, si = "the_hollow_fangs", "the_ten_thousand_smokes", "the_singing_ice"
    return [
        # ------------------------------------------------------------------ The Hollow Fangs
        Q("hz_fangs_cats", "The Cats Who Stayed", "hz_fangs_ysolde", hf, _HF[0],
          [{"type": "kill", "target": "Spectral Frostsaber", "count": 8}, {"type": "kill", "target": "Barrow Wisp", "count": 6}],
          "I'm Ysolde Moonvale. My order keeps the old graves of Winterspring, and I've come to keep this one, because "
          "nobody has for a very long time. The riders were buried here with their frostsabers, and the cats never "
          "settled. Their ghosts walk the fangs, and the barrow wisps lead travellers in among them. I'd like them to "
          "rest, and I can't do it alone.",
          "The cats prowl every fang, and the wisps drift where the barrows are thickest.",
          "That's quieter already. I can hear the wind again, instead of the cats.\n\nThe riders are another matter. "
          "They still think they're on duty.",
          R(_HF[0], ("Barrow-Keeper's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Grave-Tender's Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Rider's Belt", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
          nxt="hz_fangs_tokens"),
        Q("hz_fangs_tokens", "Names in Silver", "hz_fangs_ysolde", hf, _HF[0] + 1,
          [{"type": "fetch", "target": "riders_token", "count": 6}],
          "Every rider carried a silver token with their cat stamped on it, so that the living would know who they "
          "were. The shades still carry theirs. If I've got the tokens, I can say the riders' names at the barrows, "
          "and a name said aloud is a strong thing. Bring me six, and I'll start with those. Be gentle with them if "
          "you can, though I know you probably can't.",
          "The rider shades patrol the spine along the top, and some of them wander down into the fangs.",
          "That's six names. I knew two of them from the old songs.\n\nThere's one name that isn't here, and it's the one "
          "that matters. Their captain still holds the barrow on the spine.",
          R(_HF[0] + 1, ("Silver Token Pendant", "neck", "of the Invoker", None, None, "Necklace (Int/SP/Crit)"),
            ("Saber-Rider's Coif", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"),
            ("Moonvale Staff", "main_hand", "of the Physician", None, "staff", "Staff (Int/Healing)")),
          nxt="hz_fangs_captain"),
        Q("hz_fangs_captain", "Rider-Captain Aelthir", "hz_fangs_ysolde", hf, _HF[1],
          [{"type": "kill", "target": "Rider-Captain Aelthir", "count": 1},
           {"type": "kill", "target": "Barrow Rider Shade", "count": 5}],
          "Aelthir led the first riders, and he was buried at the top of the spine so he could watch over all of "
          "them. He's still watching. Every shade in these valleys answers to him, and none of them will rest while "
          "he stands. His riders guard the barrow, so take friends. When he falls, I'll say his name at the barrow "
          "myself.",
          "The captain's barrow is on the spine, at the top of the middle fang.",
          "I said his name. The whole spine went still, all at once, as if somebody had finally said 'stand down'.\n\n"
          "Take whatever you like from what the riders left. They won't need it now.",
          R(_HF[1], ("Lance of the Spine", "main_hand", "of the Vanquisher", None, "polearm", "Polearm (Str/Crit)"),
            ("Captain's Riding Leathers", "chest", "of the Assassin", "leather", None, "Leather Chest (Agi/Hit/Crit)"),
            ("Barrow-Guard Spaulders", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
            ("Hood of the Laid to Rest", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)")),
          elite=True),
        Q("hz_fangs_shirra", "First of the Sabers", "hz_fangs_ysolde", hf, _HF[1],
          [{"type": "kill", "target": "Shirra, First of the Sabers", "count": 1}],
          "There's one more, and I've left her for last on purpose. Shirra was the first frostsaber who ever let someone ride "
          "her, and the riders buried her at the end of the westmost fang, alone, because no cat would share a "
          "barrow with her. She's still out there, and she's still the queen. Every cat in these valleys comes when "
          "she calls. Let her go, and they'll go with her.",
          "Walk in quietly, because she'll hear you long before you ever see her.",
          "I heard her go. It sounded like every cat in Winterspring purring at once.\n\nThank you. I'll stay a while "
          "and keep the graves, now that they can be kept.",
          R(_HF[1], ("Queen's-Fang Dagger", "main_hand", "of the Tiger", None, "dagger", "Dagger (Agi/Crit)"),
            ("Pride Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Westmost Wraps", "wrist", "of the Physician", "cloth", None, "Cloth Wrists (Int/Healing)")),
          elite=True),
        # ------------------------------------------------------------------ The Ten Thousand Smokes
        Q("hz_smokes_vents", "Reading the Vents", "hz_smokes_hal", ts, _TS[0],
          [{"type": "fetch", "target": "vent_sulphur", "count": 6}],
          "I'm Hal Olsen. I studied this valley for thirty years from an office in Anchorage, and now I'm standing in it. "
          "It's smoking again, the way it did in 1912, and that shouldn't be possible. The fumarole spirits are what "
          "the vents have turned into here, and the sulphur they shed tells me how hot the ground is underneath. "
          "Bring me six samples, and I'll know how worried to be.",
          "The spirits rise out of the fumarole fields, south of the dome and west of the gorges.",
          "Hotter than it's been in a century. That's the dome waking up, I'd bet my pension on it.\n\nI'd like to "
          "see it, and I'd like you with me when I do.",
          R(_TS[0], ("Field Geologist's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Ash-Proof Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Survey Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
          nxt="hz_smokes_dome"),
        Q("hz_smokes_dome", "Novarupta", "hz_smokes_hal", ts, _TS[1],
          [{"type": "kill", "target": "The Novarupta Dome", "count": 1},
           {"type": "kill", "target": "Pumice Golem", "count": 6}],
          "I've watched Novarupta from the ridge, and it frightened me. It's the dome where the ground opened, and here it's opened again, except this time it got up and "
          "walked. The pumice golems are what it throws off as it cools. If it erupts properly, this valley fills "
          "with ash all over again, and anyone in it goes under. Put it back to sleep. Take friends, and don't stand "
          "downwind.",
          "The dome stands inside its ring of black lava in the fork between the gorges.",
          "It's cooling, and fast. The readings are dropping by the hour, and I've never been so glad to watch a number go "
          "down.\n\nThere's still the flow, though, and the flow's worse.",
          R(_TS[1], ("Novarupta Maul", "main_hand", "of the Vanquisher", None, "mace_2h", "Two-Handed Mace (Str/Crit)"),
            ("Volcanologist's Coat", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Dome-Walker Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
            ("Hood of the Cooling Crust", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)")),
          nxt="hz_smokes_flow", elite=True),
        Q("hz_smokes_flow", "The Ash-Flow", "hz_smokes_hal", ts, _TS[1],
          [{"type": "kill", "target": "The Ash-Flow", "count": 1}],
          "In 1912 a glowing avalanche of ash came down this valley at a hundred miles an hour and buried it, and "
          "here that avalanche never stopped moving. It's out in the fumarole fields, circling, and it's getting "
          "bigger every time it passes the dome. I named it the Ash-Flow, because I'm a scientist and not a poet. I've measured it twice, and both times I ran. "
          "Break it up before it decides to come this way.",
          "It circles through the fumarole fields, west of the dome.",
          "That's the whole valley settled, for the first time since it came through.\n\nYou know, I always said I'd "
          "walk down to the falls one day and watch the bears. I think I've earned it, and so have you.",
          R(_TS[1], ("Pyroclast Edge", "main_hand", "of the Tiger", None, "sword_1h", "One-Handed Sword (Agi/Crit)"),
            ("Ashfall Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)"),
            ("Glowing Cinder Ring", "ring", "of the Sorcerer", None, None, "Ring (Int/SP/Crit)")),
          nxt="hz_smokes_falls", elite=True),
        Q("hz_smokes_falls", "The Biggest Bear on the River", "hz_smokes_hal", ts, _TS[1],
          [{"type": "kill", "target": "Katmai Brown Bear", "count": 6}],
          "At the falls on the far side of the valley, the brown bears fish for salmon the way they do back home, "
          "and they're grumpier than any bears I've ever met. The biggest of them all is an old male who's held the "
          "best spot on the falls for longer than I've been here. The others keep trying to take it, and the fights "
          "spill onto the path. Thin out the challengers a little, so I can go and watch in peace. Leave the old "
          "one be, unless he starts it.",
          "Mind the old one. He doesn't like being looked at while he eats.",
          "That's much better. He's still there, sitting in his spot, looking very pleased with himself.\n\nI could watch "
          "him all day, and I probably will.",
          R(_TS[1], ("Salmon-Runner's Boots", "feet", "of the Hunt", "mail", None, "Mail Boots (Agi/Int/AP)"),
            ("Riverbank Cloak", "back", "of the Monkey", None, None, "Cloak (Agi/Sta)"),
            ("Bear-Watcher's Wraps", "wrist", "of the Prophet", "cloth", None, "Cloth Wrists (Int/Spi)"))),
        # ------------------------------------------------------------------ The Singing Ice
        Q("hz_singing_notes", "Notes Out of Tune", "hz_singing_pete", si, _SI[0],
          [{"type": "fetch", "target": "frozen_note", "count": 6}],
          "I'm Pete Larsen. I played fiddle in the dance halls in Dawson City for forty years, so I know a sour note when "
          "I hear one. The ice blades in the north basin all sing together, and somewhere in the choir there are "
          "voices singing flat. It's the wraiths. Every one of them carries a note that doesn't belong, and I'd like "
          "them back, so I can find out whose they are.",
          "Bring a scarf. The wind up there goes right through you.",
          "Listen to that. Six notes, and every one of them flat by the same amount.\n\nSomebody's tuning this choir "
          "on purpose, and it isn't the wind.",
          R(_SI[0], ("Dance-Hall Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Fiddler's Gloves", "hands", "of the Owl", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Ringing Ice Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta/Def)")),
          nxt="hz_singing_conductor"),
        Q("hz_singing_conductor", "The Conductor", "hz_singing_pete", si, _SI[1],
          [{"type": "kill", "target": "The Conductor", "count": 1},
           {"type": "kill", "target": "Choir Wraith", "count": 5}],
          "There's a figure on a stand at the top of the north basin, waving its arms at the ice, and the choir "
          "follows every move it makes. I've watched it for three nights. When it brings its hands down, the whole "
          "basin sings loud enough to crack stone, and the wraiths come out of the ice to sing with it. I'd like the "
          "concert to end. Take friends, and cover your ears.",
          "If you hear it start to sing, go toward it, not away.",
          "That's silence, real silence, for the first time since I got here.\n\nIt was a lovely piece, I'll give it that. "
          "I just didn't want to hear it forever.",
          R(_SI[1], ("Encore Greatsword", "main_hand", "of the Vanquisher", None, "sword_2h", "Two-Handed Sword (Str/Crit)"),
            ("Concert Coat", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"),
            ("Front-Row Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def/Dodge)"),
            ("Hood of the Last Note", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)")),
          nxt="hz_singing_hymn", elite=True),
        Q("hz_singing_hymn", "The Glacier's Hymn", "hz_singing_pete", si, _SI[1],
          [{"type": "kill", "target": "The Glacier's Hymn", "count": 1}],
          "The north basin's quiet, but the south one isn't. There's a low note coming up out of the unthawed lake, "
          "too low to hear, and you can feel it in your teeth. The pines around the lake froze in one night, mid-sway, "
          "and I think that note is what froze them. Whatever's singing it lives under the ice. End the hymn, and "
          "maybe the wood can thaw.",
          "The lake lies in the middle of the still wood, in the south basin.",
          "I felt it stop. My teeth stopped aching, and there's water running somewhere for the first time in a long "
          "while.\n\nI'm going to stay and play for the wood a while. Somebody ought to.",
          R(_SI[1], ("Thawing Edge", "main_hand", "of the Tiger", None, "dagger", "Dagger (Agi/Crit)"),
            ("Still Wood Leggings", "legs", "of the Wolf", "leather", None, "Leather Legs (Agi/Spi)"),
            ("Low Note Ring", "ring", "of the Sorcerer", None, None, "Ring (Int/SP/Crit)")),
          elite=True),
    ]


# ============================================================================ THE SEA (10 Dec 2026, step 7)
# One skull map per depth and the frontier behind the Abyss's, placed blind (tools/build_sea_secrets.py cuts the doors:
# Kyle is never told where). Built as sea maps (tools/handbuilt_sea_<key>.py), all pure 60. Each one carries a sea
# legend the way the Steppes carried the Almas: the Moha-Moha and the Abaia, the Bakunawa and the Siyokoy, the Umibozu
# and the Isonade, the Taniwha and the Ponaturi, and at the bottom of everything the Bloop. The bosses are on their
# own art, Kyle's SS1 and SS2 (claude/underwater_hidden_boss_prompts.md, tools/slice_sea_sheets.py).
_SEA = (60, 60)

ZONES["The White Reef"] = dict(
    kind="skull", parent="The Outer Reef", levels=_SEA,
    creatures={
        "Bleached Reef Shark": _creature("beast_fast", 60, False, "coral_reef_shark", DMG("Bite"),
                                         DMG("Circle and Strike", 1.5, 3), DEB("Blood in the Water", armor=-50)),
        "Bone-White Polyp": _creature("elemental_caster", 60, False, "coral_pallid_polyp", DMG("Bleach", sch="nature"),
                                      DOT("Stinging Dust", 0.45, sch="nature"), DEB("Whiteout", agility=-18, intellect=-18)),
        "Shell-Picker Crab": _creature("beast_large", 60, False, "sea_spur_crab", DMG("Pincer", 1.05),
                                       BUF("Bleached Shell", armor=90), DMG("Crush", 1.5, 3)),
        "Pale Stingray": _creature("beast_fast", 60, False, "kelp_frond_ray", DMG("Barb"),
                                   DOT("Barb Venom", 0.45, sch="nature"), DEB("Numbing Sting", agility=-18)),
        "The Moha-Moha": _creature("beast_large", 60, True, "ss_moha_moha",
            DMG("Turtle's Beak"), DMG("Shell Slam", 1.9, 3), BUF("Plated Back", armor=140),
            DEB("Stirs the Sand", agility=-24, intellect=-24), DMG("Rolls Over the Reef", 1.0, 5)),
        "The Abaia": _creature("beast_fast", 60, True, "ss_abaia",
            DMG("Eel's Jaw"), DMG("The Flood Comes", 1.0, 5, "frost"), DOT("Drowning Coils", 0.6, sch="frost", d=4),
            DEB("Guards the Pool", armor=-80), DMG("Pulls You Under", 1.9, 3)),
    },
    encounters=_skull_table("The White Reef", {"Bleached Reef Shark": 2, "Shell-Picker Crab": 2}, {
        "The White Flats": {"Shell-Picker Crab": 3, "Pale Stingray": 2},
        "The Bone Garden": {"Bone-White Polyp": 3, "Shell-Picker Crab": 2},
        "The Moha-Moha's Shallows": {"Pale Stingray": 3, "Bleached Reef Shark": 2, "The Moha-Moha": 0},
        "The Abaia's Pool": {"Bleached Reef Shark": 3, "Bone-White Polyp": 2, "The Abaia": 0},
        "The Last Living Bommie": {"Pale Stingray": 2, "Bleached Reef Shark": 2}}),
    weights={},
    loot={
        "The Moha-Moha": [
            ("Moha-Moha's Shell Guard", "off_hand", "of the Defender", "Somebody saw this off Fraser Island in 1890 and nobody believed them.", None, "shield", "epic"),
            ("Reef-Grazer's Girdle", "waist", "of the Bear", "Worn smooth by a long, slow life of grazing.", "plate", None),
            ("Bone Garden Wraps", "wrist", "of the Prophet", "White as the coral they were found in.", "cloth", None),
            ("Sand-Stirrer Boots", "feet", "of the Monkey", "They leave no tracks on the flats.", "leather", None),
            ("Shellback Pauldrons", "shoulder", "of the Hunt", "Plates like a turtle's, and nearly as old.", "mail", None),
        ],
        "The Abaia": [
            ("Fang of the Abaia", "main_hand", "of the Tiger", "The pool's guardian kept the water clean. Whoever's holding this should do the same.", None, "dagger", "epic"),
            ("Floodwater Leggings", "legs", "of the Invoker", "They're always slightly damp, whatever you do.", "cloth", None),
            ("Eel-Skin Jerkin", "chest", "of the Monkey", "Slick and dark, and it slides off a blade.", "leather", None),
            ("Pool-Keeper's Hauberk", "chest", "of the Physician", "The scales overlap like still water.", "mail", None),
            ("Ring of the Clean Pool", "ring", "of the Sorcerer", "Look into the stone and the water's always clear.", None, None),
        ],
    },
)

ZONES["The Bakunawa's Cradle"] = dict(
    kind="skull", parent="The Sunlit Canopy", levels=_SEA,
    creatures={
        "Moon-Hungry Eel": _creature("beast_fast", 60, False, "kelp_silt_eel", DMG("Bite"),
                                     DMG("Lunge at the Light", 1.5, 3), DEB("Swallowed Glow", intellect=-20)),
        "Siyokoy Raider": _creature("humanoid_warrior", 60, False, "kelp_kelpstrider_murloc", DMG("Scale-Edged Spear"),
                                    DMG("Gills Flare", 1.5, 3), BUF("Finned Hide", armor=80)),
        "Siyokoy Shellcaller": _creature("humanoid_caster", 60, False, "kelp_murloc_bladdercaller",
                                         DMG("Conch Blast", sch="frost"), HEAL("Tide Song"),
                                         DEB("Dragged by the Current", agility=-20)),
        "Cradle Lurker": _creature("beast_large", 60, False, "kelp_kelp_lurker", DMG("Grab", 1.05),
                                   DMG("Wrapped in Kelp", 1.4, 3), BUF("Hidden in the Fronds", armor=90)),
        "The Bakunawa": _creature("beast_large", 60, True, "ss_bakunawa",
            DMG("Serpent's Jaws"), DMG("Swallows the Moon", 2.2, 4, "shadow"), DOT("Moonless Dark", 0.55, sch="shadow", d=5),
            BUF("Seven Moons Eaten", armor=120, magic_resistance=40), DMG("Coils Tighten", 1.0, 5)),
        "Siyokoy Chief Dalisay": _creature("humanoid_warrior", 60, True, "ss_dalisay",
            DMG("Chief's Trident"), DMG("Rally the Village", 1.0, 5), HEAL("Tide Song", 2.0, 5),
            DEB("Net of Kelp", agility=-26, strength=-26), DMG("Strike From Below", 1.9, 3)),
    },
    encounters=_skull_table("The Bakunawa's Cradle", {"Moon-Hungry Eel": 2, "Cradle Lurker": 2}, {
        "The Moon-Pool": {"Moon-Hungry Eel": 3, "Cradle Lurker": 1, "The Bakunawa": 0},
        "The Siyokoy Village": {"Siyokoy Raider": 3, "Siyokoy Shellcaller": 2, "Siyokoy Chief Dalisay": 0},
        "The Coiled Halls": {"Cradle Lurker": 3, "Moon-Hungry Eel": 2},
        "The Drowned Shrine": {"Siyokoy Shellcaller": 3, "Moon-Hungry Eel": 2},
        "The Kelp Gate": {"Siyokoy Raider": 2, "Cradle Lurker": 2}}),
    weights={},
    loot={
        "The Bakunawa": [
            ("Moon-Eater's Fang", "main_hand", "of the Vanquisher", "The old stories say it swallowed six moons, and they were right.", None, "sword_2h", "epic"),
            ("Moonless Cowl", "head", "of the Sorcerer", "It's always the dark of the moon under this hood.", "cloth", None),
            ("Seven-Coil Belt", "waist", "of the Champion", "Seven scales, one for each moon it ate.", "plate", None),
            ("Eclipse-Watcher's Wraps", "wrist", "of the Owl", "The village banged pots to make it give the moon back.", "leather", None),
            ("Serpent-Scale Greaves", "legs", "of the Hunt", "They catch the light like a scale catches the moon.", "mail", None),
        ],
        "Siyokoy Chief Dalisay": [
            ("Dalisay's Trident", "main_hand", "of the Champion", "Three prongs, one for each tide the village has kept.", None, "polearm", "epic"),
            ("Finned Tunic", "chest", "of the Monkey", "Cut for swimming, and it's better for it.", "leather", None),
            ("Shellcaller's Robe", "chest", "of the Prophet", "Every seam's sewn with a tiny shell.", "cloth", None),
            ("Village-Guard Gauntlets", "hands", "of the Defender", "Scarred on the knuckles from a hundred raids.", "plate", None),
            ("Conch of the Tides", "neck", "of the Invoker", "Hold it to your ear and you'll hear the village singing.", None, None),
        ],
    },
)

ZONES["Ryugu's Ruin"] = dict(
    kind="skull", parent="The Reef Wall", levels=_SEA,
    creatures={
        "Isonade Pup": _creature("beast_fast", 60, False, "coral_reef_shark", DMG("Bite"),
                                 DMG("Barbed Tail", 1.5, 3), DOT("Hooked", 0.45, d=3)),
        "Palace Octopus": _creature("beast_fast", 60, False, "coral_garden_octopus", DMG("Grasp"),
                                    DEB("Ink Cloud", agility=-20, intellect=-20), DMG("Eight Arms", 1.4, 3)),
        "Drowned Courtier": _creature("undead_warrior", 60, False, "abyss_drowned_deepcaller", DMG("Court Blade"),
                                      DEB("A Courtier's Bow", armor=-50), DMG("Long-Kept Grudge", 1.5, 3)),
        "Red Coral Warden": _creature("elemental_bruiser", 60, False, "coral_throne_sentinel", DMG("Coral Fist"),
                                      BUF("Palace Stone", armor=110), DMG("The Gate Closes", 1.4, 3)),
        "The Umibozu": _creature("elemental_bruiser", 60, True, "ss_umibozu",
            DMG("The Monk's Bow"), DMG("Asks for a Barrel", 1.0, 5, "frost"), DOT("Fills Your Lungs", 0.55, sch="frost", d=4),
            BUF("Black as the Sea", armor=110, magic_resistance=40), DMG("Capsizes the Boat", 2.2, 4, "frost")),
        "The Isonade": _creature("beast_large", 60, True, "ss_isonade",
            DMG("Barbed Tail"), DMG("Hooks You Off the Deck", 1.9, 3), DOT("Flayed", 0.55, d=4),
            DEB("Unseen in the Swell", agility=-24), DMG("Thrashing in the Moat", 1.0, 5)),
    },
    encounters=_skull_table("Ryugu's Ruin", {"Palace Octopus": 2, "Isonade Pup": 2}, {
        "The Outer Gate": {"Red Coral Warden": 2, "Palace Octopus": 2},
        "The Court of Red Coral": {"Drowned Courtier": 3, "Red Coral Warden": 2},
        "The Turtle Halls": {"Palace Octopus": 3, "Drowned Courtier": 2},
        "The Isonade's Moat": {"Isonade Pup": 3, "Palace Octopus": 1, "The Isonade": 0},
        "The Dragon's Seat": {"Drowned Courtier": 3, "Red Coral Warden": 2, "The Umibozu": 0}}),
    weights={},
    loot={
        "The Umibozu": [
            ("Umibozu's Bottomless Ladle", "main_hand", "of the Sorcerer", "Give it a ladle and it fills your boat. Give it one with a hole and it can't.", None, "mace_1h", "epic"),
            ("Black Sea Vestments", "chest", "of the Invoker", "Calm one moment and heaving the next.", "cloth", None),
            ("Shaven Monk's Hood", "head", "of the Owl", "Smooth as the head that rose out of the sea.", "leather", None),
            ("Capsized Hull Breastplate", "chest", "of the Juggernaut", "Planks of a boat, beaten into plate.", "plate", None),
            ("Barrel-Hoop Bracers", "wrist", "of the Hunt", "Iron hoops off the barrels the fishermen threw it.", "mail", None),
        ],
        "The Isonade": [
            ("Isonade's Barbed Tail", "ranged", "of the Hunt", "It hooked men off the deck and nobody ever saw what took them.", None, "bow", "epic"),
            ("Moat-Stalker Treads", "feet", "of the Tiger", "You don't hear them coming.", "leather", None),
            ("Sharkskin Pauldrons of Ryugu", "shoulder", "of the Champion", "Hard as the palace walls.", "plate", None),
            ("Swell-Watcher's Gloves", "hands", "of the Physician", "Woven by someone who watched the sea every day.", "cloth", None),
            ("Dragon Palace Signet", "ring", "of the Defender", "The seal of a palace that fell before anyone remembers.", None, None),
        ],
    },
)

ZONES["The Taniwha's Deep"] = dict(
    kind="skull", parent="The Lantern Trench", levels=_SEA,
    creatures={
        "Ponaturi Raider": _creature("humanoid_warrior", 60, False, "abyss_drowned_thrall", DMG("Bone Patu"),
                                     DMG("Night Raid", 1.5, 3), DEB("Hates the Light", intellect=-20)),
        "Ponaturi Night-Caller": _creature("humanoid_caster", 60, False, "abyss_drowned_deepcaller",
                                           DMG("Dark Chant", sch="shadow"), DOT("Night Without Dawn", 0.45, sch="shadow"),
                                           HEAL("Call the House")),
        "Guardian-Spawn": _creature("beast_large", 60, False, "abyss_gulper_eel", DMG("Jaws", 1.05),
                                    DMG("Coil the Shelf", 1.5, 3), BUF("Old Scales", armor=90)),
        "Glowless Hagfish": _creature("beast_fast", 60, False, "abyss_trench_hagfish", DMG("Rasp"),
                                      DOT("Slime", 0.45, sch="nature"), DEB("Blinding Slime", agility=-18, intellect=-18)),
        "The Taniwha": _creature("beast_large", 60, True, "ss_taniwha",
            DMG("Guardian's Jaws"), DMG("Rises From the Deep", 2.2, 4), DOT("Pulled Down", 0.55, sch="frost", d=5),
            BUF("Kaitiaki", armor=130, magic_resistance=40), DMG("The Whole Shelf Shakes", 1.0, 5)),
        "The Ponaturi Matriarch": _creature("humanoid_caster", 60, True, "ss_ponaturi_matriarch",
            DMG("Mother's Curse", sch="shadow"), DMG("Shut Out the Dawn", 1.0, 5, "shadow"), HEAL("The House Sleeps", 2.0, 5),
            DOT("Dark Houses", 0.6, sch="shadow", d=4), DEB("Fear of the Light", intellect=-26, spirit=-26)),
    },
    encounters=_skull_table("The Taniwha's Deep", {"Glowless Hagfish": 2, "Guardian-Spawn": 2}, {
        "The Guardian's Shelf": {"Guardian-Spawn": 3, "Glowless Hagfish": 2, "The Taniwha": 0},
        "The Ponaturi Houses": {"Ponaturi Raider": 3, "Ponaturi Night-Caller": 2, "The Ponaturi Matriarch": 0},
        "The Dark Gardens": {"Glowless Hagfish": 3, "Ponaturi Night-Caller": 2},
        "The Long Fall": {"Guardian-Spawn": 3, "Ponaturi Raider": 2},
        "The Kaitiaki's Stone": {"Glowless Hagfish": 2, "Guardian-Spawn": 1}}),
    weights={},
    loot={
        "The Taniwha": [
            ("Tooth of the Guardian", "main_hand", "of the Champion", "It guarded this water before anyone was here to name it. It still does.", None, "axe_2h", "epic"),
            ("Kaitiaki's Cloak", "back", "of the Defender", "Whoever wears it is keeping watch over something.", None, None),
            ("Deep-Shelf Greaves", "legs", "of the Juggernaut", "Heavy enough to stand on the shelf when it shakes.", "plate", None),
            ("Guardian-Scale Vest", "chest", "of the Hunt", "Each scale's the size of a hand.", "mail", None),
            ("Pounamu of the Deep", "neck", "of the Physician", "Greenstone, warm, and older than it looks.", None, None),
        ],
        "The Ponaturi Matriarch": [
            ("Matriarch's Dark House Staff", "main_hand", "of the Invoker", "It goes cold at dawn, and so does whoever holds it.", None, "staff", "epic"),
            ("Night-Raid Leggings", "legs", "of the Monkey", "Dark, quiet and quick.", "leather", None),
            ("Shut-Window Mantle", "shoulder", "of the Prophet", "Woven to keep out every bit of light.", "cloth", None),
            ("House-Door Gauntlets", "hands", "of the Champion", "Strong enough to hold a door shut until morning.", "plate", None),
            ("Ring of the Long Night", "ring", "of the Sorcerer", "The stone is black until it's held up to a light.", None, None),
        ],
    },
)

ZONES["The Challenger Deep"] = dict(
    kind="frontier", frontier_type="open", parent="The Taniwha's Deep", region="The Lantern Trench", levels=_SEA,
    creatures={
        "Hadal Snailfish": _creature("beast_fast", 60, False, "abyss_abyssal_lanternfish", DMG("Soft Bite"),
                                     DEB("Pressure", armor=-60), DMG("Too Deep to Kill", 1.4, 3)),
        "Amphipod Swarm": _creature("beast_large", 60, False, "abyss_vent_crawler", DMG("Thousand Mouths", 1.05),
                                    DOT("Stripped to the Bone", 0.5, d=3), BUF("Endless", armor=80)),
        "Pressure Wraith": _creature("elemental_caster", 60, False, "ss_pressure_wraith", DMG("Crush", sch="frost"),
                                     DOT("Eleven Thousand Metres", 0.5, sch="frost"), DEB("Lungs Like Lead", agility=-22, intellect=-22)),
        "Xenophyophore": _creature("elemental_bruiser", 60, False, "abyss_smoker_elemental", DMG("Engulf"),
                                   BUF("One Cell, Very Large", armor=110), DMG("Settle", 1.4, 3)),
        "The Bloop": _creature("beast_large", 60, True, "ss_bloop",
            DMG("Heard Across the Ocean"), DMG("Ultra-Low Frequency", 1.0, 5, "frost"), DOT("The Sound Goes Through You", 0.6, sch="frost", d=5),
            BUF("Bigger Than a Whale", armor=140, magic_resistance=50), DMG("It Answers", 2.4, 4, "frost")),
        "The Hadal King": _creature("beast_fast", 60, True, "ss_hadal_king",
            DMG("King's Jaw"), DMG("Lives Where Nothing Lives", 1.9, 3), DOT("Pressure Wound", 0.55, d=4),
            BUF("Soft as Glass", armor=110), DEB("Crush Depth", armor=-90)),
        "The Deepest Light": _creature("elemental_caster", 60, True, "ss_deepest_light",
            DMG("A Light Not Ours", sch="arcane"), DMG("Counted", 1.0, 5, "arcane"), DOT("Lured Down", 0.6, sch="arcane", d=5),
            HEAL("Burns Without Fuel", 2.0, 5), DEB("You Can't Look Away", intellect=-28, spirit=-28)),
    },
    encounters=_skull_table("The Challenger Deep", {"Hadal Snailfish": 2, "Amphipod Swarm": 2}, {
        "The Listening Ledge": {"Hadal Snailfish": 2, "Pressure Wraith": 1},
        "The Hadal Plain": {"Amphipod Swarm": 3, "Xenophyophore": 2},
        "The Snailfish Shoals": {"Hadal Snailfish": 4, "Pressure Wraith": 1, "The Hadal King": 0},
        "The Sound's Hollow": {"Pressure Wraith": 3, "Xenophyophore": 2, "The Bloop": 0},
        "The Last Light": {"Pressure Wraith": 3, "Amphipod Swarm": 2, "The Deepest Light": 0}}),
    weights={},
    loot={
        "The Bloop": [
            ("Hydrophone of the Bloop", "main_hand", "of the Sorcerer", "In 1997 the whole Pacific heard this. Now you're holding it.", None, "staff", "epic"),
            ("Ultra-Low Mantle", "shoulder", "of the Juggernaut", "You feel it in your chest before you hear it.", "plate", None),
            ("Four-Thousand-Mile Leggings", "legs", "of the Hunt", "Whatever wore these was heard from very far away.", "mail", None),
            ("Sound-Proofed Gloves", "hands", "of the Monkey", "They make no sound at all, which down here is a comfort.", "leather", None),
            ("Signet of the Unknown Source", "ring", "of the Invoker", "Nobody ever found out what made the sound.", None, None),
        ],
        "The Hadal King": [
            ("Hadal Glass Edge", "main_hand", "of the Tiger", "Soft as jelly in the deep and hard as glass when it's brought up.", None, "sword_1h", "epic"),
            ("Crush-Depth Breastplate", "chest", "of the Champion", "Eleven thousand metres of sea pressed into one plate.", "plate", None),
            ("Snailfish-Silk Robe", "chest", "of the Physician", "Pale and nearly see-through, like the fish.", "cloth", None),
            ("Trench-Floor Treads", "feet", "of the Monkey", "Nothing has ever walked where these walked.", "leather", None),
            ("King's Pale Choker", "neck", "of the Defender", "It glows faintly, and only when it's very dark.", None, None),
        ],
        "The Deepest Light": [
            ("The Light Not Ours", "off_hand", "of the Owl", "The Lastglow scout counted it every night for nine years.", None, "tome", "epic"),
            ("Lure-Lit Cowl", "head", "of the Invoker", "Something in it wants you to go deeper.", "cloth", None),
            ("Counted-Light Hauberk", "chest", "of the Physician", "Each scale's marked with a number.", "mail", None),
            ("Lightless Girdle", "waist", "of the Juggernaut", "Black, and it stays black whatever light you hold to it.", "plate", None),
            ("Pendant of the Last Light", "neck", "of the Sorcerer", "Hold it up and you'll see the trench below you, lit from the bottom.", None, None),
        ],
    },
)

NPCS["hz_whitereef_calloway"] = dict(name="Dr. Ruth Calloway", zone="The White Reef", race="human", gender="female",
                                     greeting="Careful where you put your hands, the dead coral cuts. I've spent twenty "
                                              "years watching reefs go white, and I never thought I'd get to live on one.")
NPCS["hz_cradle_teodoro"] = dict(name="Lolo Teodoro", zone="The Bakunawa's Cradle", race="human", gender="male",
                                 greeting="When I was a boy on Samar, we banged pots when the moon went dark so the "
                                          "serpent would spit it back. I've brought a pot. I'm not ashamed.")
NPCS["hz_ryugu_taro"] = dict(name="Old Taro", zone="Ryugu's Ruin", race="human", gender="male",
                             greeting="Come in out of the current, and mind the box on the shelf. My grandfather's "
                                      "grandfather was told never to open it, and I'm not going to be the one who does.")
NPCS["hz_taniwha_moana"] = dict(name="Whaea Moana", zone="The Taniwha's Deep", race="human", gender="female",
                                greeting="Kia ora, and keep your voice down. I came down here to speak with the "
                                         "guardian, not to fight it, and it hasn't decided what it thinks of me yet.")
NPCS["hz_challenger_listener"] = dict(name="The Last Listener", zone="The Challenger Deep", race="oaren",
                                      gender="male", variant=24,
                                      greeting="My light's almost out so the sound can't find me, and I've been "
                                               "listening to it for a very long time. You can hear it too, can't you? "
                                               "Low, under everything.")
DROPS["Bone-White Polyp"] = ("whitereef_living_coral", "Last Living Polyp", "A thumb of coral still holding its "
                                                                          "colour, pried out from under the bleach.", 0.75)
DROPS["Siyokoy Shellcaller"] = ("cradle_moon_shell", "Moon-Shell", "A pale shell the Siyokoy sing the moon down "
                                                                  "with. It's cold, the way moonlight is.", 0.75)
DROPS["Drowned Courtier"] = ("ryugu_palace_seal", "Palace Seal", "A seal of red coral, carved with a dragon. The "
                                                                 "courtiers carry them like they still mean something.",
                             0.75)
DROPS["Ponaturi Night-Caller"] = ("taniwha_stolen_pounamu", "Stolen Pounamu", "A greenstone pendant, taken from "
                                                                             "somebody who came down here before you.",
                                  0.75)
DROPS["Pressure Wraith"] = ("challenger_held_breath", "A Held Breath", "A bubble of air from somewhere far above, "
                                                                     "caught in the wraith and still round.", 0.75)
NODE_PARENT.update({"The White Reef": "outer_reef", "The Bakunawa's Cradle": "kelp_halls",
                    "Ryugu's Ruin": "coral_gardens", "The Taniwha's Deep": "lantern_trench",
                    "The Challenger Deep": "lantern_trench"})
SEA_LEVELS = {z: list(_SEA) for z in ("The White Reef", "The Bakunawa's Cradle", "Ryugu's Ruin", "The Taniwha's Deep",
                                       "The Challenger Deep")}


def sea_hidden_quests():
    L = _SEA[0]
    return [
        Q("hz_whitereef_living", "The Last Living Coral", "hz_whitereef_calloway", "the_white_reef", L,
          [{"type": "fetch", "target": "whitereef_living_coral", "count": 6}],
          "I studied the Great Barrier Reef out of Townsville for twenty years, and I watched it bleach three summers "
          "running. When the sky changed, this whole reef came through dead, every branch of it white. The polyps that "
          "grow over it now aren't coral at all, but under their bleach there are still a few bits of the real thing "
          "holding on. If I can get enough of them together, I can start a nursery on this bommie. Bring me the Last "
          "Living Polyps out of the Bone-White Polyps in the Bone Garden.",
          "Pry them out gently if you can. They've been through enough.",
          "Six of them, and every one's still got colour. I've grown reefs from less.\n\nIt'll take years, and I've "
          "got years. Thank you.",
          R(L, ("Reef-Nursery Gloves", "hands", "of the Physician", "cloth", None, "Cloth Gloves (Int/Spi)"),
            ("Bommie-Walker Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Coral-Cut Gauntlets", "hands", "of the Champion", "plate", None, "Plate Gloves (Str/Sta)")),
          nxt="hz_whitereef_guardians"),
        Q("hz_whitereef_guardians", "What the Reef Remembers", "hz_whitereef_calloway", "the_white_reef", L,
          [{"type": "kill", "target": "The Moha-Moha", "count": 1}, {"type": "kill", "target": "The Abaia", "count": 1}],
          "Two things came through with this reef that I can't explain, and I'm a scientist, so that bothers me more "
          "than it should. There's a turtle out on the shallows the size of a boat, with a head like nothing alive, "
          "and an eel in the pool that floods the flats whenever anyone goes near. They're tearing up the only "
          "ground where my nursery could grow. I don't want them dead for the sake of it, but I can't share a reef "
          "with them. Put down the Moha-Moha and the Abaia, and take friends, because you'll need them.",
          "The turtle grazes the shallows to the north-east. The eel never leaves its pool.",
          "The flats are still, and the nursery's got room to grow. Somebody saw that turtle off Fraser Island in "
          "1890 and wrote it down, and everyone laughed at him.\n\nI'll write it down too.",
          R(L, ("Calloway's Field Coat", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi)"),
            ("Reef-Survey Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int)"),
            ("White Flats Breastplate", "chest", "of the Champion", "plate", None, "Plate Chest (Str/Sta)"),
            rarity="epic"), elite=True),
        Q("hz_whitereef_sharks", "Sharks at the Nursery", "hz_whitereef_calloway", "the_white_reef", L,
          [{"type": "kill", "target": "Bleached Reef Shark", "count": 8}],
          "The reef sharks out here came through bleached like everything else, and they've learned that anything "
          "still colourful is food. They're circling the Last Living Bommie, where the nursery's going, and they've "
          "already torn up the first pieces I set out. Back in Townsville we'd net a reef off and wait for the sharks "
          "to lose interest. I haven't got a net, and these ones don't lose interest. Thin out the Bleached Reef "
          "Sharks around the bommie, so the new coral has a chance.",
          "They come in on the pale side of the bommie, where the light's brightest. Watch the water behind you.",
          "The water round the bommie's quiet, and the first pieces I set out were still there this morning.\n\n"
          "That's the first good morning I've had down here.",
          R(L, ("Bommie-Keeper's Mantle", "shoulder", "of the Prophet", "cloth", None, "Cloth Shoulders (Int/Spi)"),
            ("Sharkskin Spaulders", "shoulder", "of the Tiger", "leather", None, "Leather Shoulders (Str/Agi)"),
            ("Reefguard Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def)"))),
        Q("hz_cradle_shells", "Sing the Moon Down", "hz_cradle_teodoro", "the_bakunawas_cradle", L,
          [{"type": "fetch", "target": "cradle_moon_shell", "count": 6}],
          "Back on Samar, when the moon went dark, my lola said the Bakunawa had swallowed it, and we'd bang pots "
          "until it spat it back out. I thought that was a story for children. Now I'm living under the serpent's "
          "own moon-pool, and the Siyokoy are singing the moon down into it every night with their shells. If they "
          "sing it all the way down, I don't think it'll come back up. Take the Moon-Shells off the Siyokoy "
          "Shellcallers, and I'll smash every one of them.",
          "The shellcallers keep to the shrine and the village. They'll heal each other, so take them quickly.",
          "Six shells, and listen to that, no singing tonight. The moon's staying where it is.\n\nI'll still bang my "
          "pot, though. It can't hurt.",
          R(L, ("Moonwatcher's Sandals", "feet", "of the Owl", "cloth", None, "Cloth Boots (Int/Spi)"),
            ("Pot-Banger's Grips", "hands", "of the Monkey", "leather", None, "Leather Gloves (Agi/Sta)"),
            ("Kelp Gate Girdle", "waist", "of the Hunt", "mail", None, "Mail Belt (Agi/Int)")),
          nxt="hz_cradle_serpent"),
        Q("hz_cradle_serpent", "The Seventh Moon", "hz_cradle_teodoro", "the_bakunawas_cradle", L,
          [{"type": "kill", "target": "The Bakunawa", "count": 1},
           {"type": "kill", "target": "Siyokoy Chief Dalisay", "count": 1}],
          "The stories say the Bakunawa swallowed six of the seven moons, and the gods let us keep the last one. The "
          "Siyokoy's chief has been feeding it, and the serpent's been rising out of the pool a little further every "
          "night. If it gets the seventh moon, it won't matter how many pots we bang. I'm an old fisherman and I "
          "can't fight it, but you can, if you bring help. Kill the Bakunawa in the Moon-Pool and Chief Dalisay in "
          "the village.",
          "The serpent comes up when the moonlight's brightest in the pool. Don't stand in the light.",
          "It's quiet down there, and the moon's still in the sky where it belongs. My lola would've liked you.\n\n"
          "She'd have made you eat something first, mind.",
          R(L, ("Seventh Moon Robe", "chest", "of the Invoker", "cloth", None, "Cloth Chest (Int/SP)"),
            ("Serpent-Slayer's Jerkin", "chest", "of the Tiger", "leather", None, "Leather Chest (Agi/Crit)"),
            ("Moon-Keeper's Breastplate", "chest", "of the Defender", "plate", None, "Plate Chest (Sta/Def)"),
            rarity="epic"), elite=True),
        Q("hz_cradle_raiders", "Hold the Kelp Gate", "hz_cradle_teodoro", "the_bakunawas_cradle", L,
          [{"type": "kill", "target": "Siyokoy Raider", "count": 8}],
          "The Siyokoy raiders come through the Kelp Gate every night now, and they take anything that shines. Last "
          "night it was my pot. I know how that sounds, but on Samar a fisherman's pot is his whole kitchen, and mine "
          "came all this way with me. They hit the gate in groups and fall back into the kelp before anyone can catch "
          "them. Go and stand at the Kelp Gate and see how many of the Siyokoy Raiders still want to come through it.",
          "They come out of the kelp on both sides at once. Keep your back to the gate.",
          "They've stopped coming, and look, somebody left my pot on the step. It's dented, but it still rings.\n\n"
          "I'll bang it a little softer from now on.",
          R(L, ("Moonlit Circlet", "head", "of the Sorcerer", "cloth", None, "Cloth Head (Int/SP)"),
            ("Raider-Cut Helm", "head", "of the Hunt", "mail", None, "Mail Head (Agi/Int)"),
            ("Kelp Gate Greathelm", "head", "of the Champion", "plate", None, "Plate Head (Str/Sta)"))),
        Q("hz_ryugu_seals", "The Palace Seals", "hz_ryugu_taro", "ryugus_ruin", L,
          [{"type": "fetch", "target": "ryugu_palace_seal", "count": 6}],
          "My family fished out of Tango for three hundred years, and every one of us was told the story of the man "
          "who rode a turtle to the dragon's palace under the sea. He came home with a box he mustn't open, and he "
          "opened it, and he was old in a breath. Now the palace is here, and it's a ruin, and the drowned courtiers "
          "still carry its seals as if the court were sitting. I'd like those seals out of dead hands. Bring me the "
          "Palace Seals off the Drowned Courtiers.",
          "The courtiers hold the court and the turtle halls. They bow before they strike, so watch for it.",
          "Six seals, and I'll keep them on the shelf beside the box. Neither of them gets opened.\n\nMy grandfather's "
          "grandfather would be very pleased with me.",
          R(L, ("Courtier's Silk Sash", "waist", "of the Prophet", "cloth", None, "Cloth Belt (Int/Spi)"),
            ("Turtle-Hall Bracers", "wrist", "of the Monkey", "leather", None, "Leather Bracers (Agi/Sta)"),
            ("Red Coral Vambraces", "wrist", "of the Champion", "plate", None, "Plate Bracers (Str/Sta)")),
          nxt="hz_ryugu_monsters"),
        Q("hz_ryugu_monsters", "The Monk and the Shark", "hz_ryugu_taro", "ryugus_ruin", L,
          [{"type": "kill", "target": "The Umibozu", "count": 1}, {"type": "kill", "target": "The Isonade", "count": 1}],
          "My mother told me two of the old stories when I was small, and they both came through with the palace, and "
          "neither of them is a kind one. The Umibozu rises "
          "out of black water like a shaven monk and asks for a barrel, and if you give it one it fills your boat and "
          "sinks you. The Isonade hooks men off the deck with its tail, and nobody ever sees what took them. Between "
          "them they've made the ruin a grave. Kill the Umibozu on the Dragon's Seat and the Isonade in its moat, and "
          "don't give the monk anything it asks for.",
          "If the monk asks you for a ladle, give it nothing. That's the whole of the trick.",
          "The water's calm in the moat, and nothing's sitting on the dragon's seat. I'll light my lantern and keep "
          "the gate a while longer.\n\nYou'd better not open the box on your way out.",
          R(L, ("Dragon's Seat Vestments", "chest", "of the Sorcerer", "cloth", None, "Cloth Chest (Int/SP)"),
            ("Moat-Diver's Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int)"),
            ("Palace Guard Breastplate", "chest", "of the Juggernaut", "plate", None, "Plate Chest (Str/Crit)"),
            rarity="epic"), elite=True),
        Q("hz_ryugu_octopus", "Ink in the Halls", "hz_ryugu_taro", "ryugus_ruin", L,
          [{"type": "kill", "target": "Palace Octopus", "count": 8}],
          "The palace octopuses were the court's keepers once, and they still think everything in the Turtle Halls is "
          "theirs to guard. They pull whatever I bring in back out to the Outer Gate, and they've inked the halls so "
          "black I can't find my own lantern. My mother used to say an octopus has more hearts than manners. These ones have neither, as far as I can tell. Drive "
          "the Palace Octopuses out of the halls and the gate, and I'll be able to see what I'm keeping.",
          "They hide in the gaps in the wall and grab from the dark. Look up as often as you look ahead.",
          "I can see the far wall of the hall for the first time, and the lantern's where I left it.\n\nThere's a lot "
          "in here that nobody's going to open, either.",
          R(L, ("Turtle-Hall Slippers", "feet", "of the Invoker", "cloth", None, "Cloth Boots (Int/SP)"),
            ("Inkstained Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Outer Gate Sabatons", "feet", "of the Juggernaut", "plate", None, "Plate Boots (Sta/Parry)"))),
        Q("hz_taniwha_pounamu", "What the Ponaturi Took", "hz_taniwha_moana", "the_taniwhas_deep", L,
          [{"type": "fetch", "target": "taniwha_stolen_pounamu", "count": 6}],
          "My people say a taniwha guards deep water, and you show it respect, or you don't come home. The Ponaturi "
          "are another story, sea-folk who come out of their dark houses at night and hate the dawn. Divers came down "
          "here before me, and the Ponaturi took their pounamu off them, greenstone their families gave them for "
          "protection. I want to give it back to those families. Take the Stolen Pounamu off the Ponaturi "
          "Night-Callers in the houses.",
          "The night-callers keep to the dark houses and the gardens. A light makes them flinch.",
          "Six of them, and I know whose family that one belongs to, and that one too. They'll go home.\n\nRangi "
          "Tawhiri's mother will cry when she gets hers.",
          R(L, ("Kaitiaki's Wraps", "wrist", "of the Physician", "cloth", None, "Cloth Bracers (Int/Spi)"),
            ("Dark House Leggings", "legs", "of the Monkey", "leather", None, "Leather Legs (Agi/Sta)"),
            ("Shelf-Warden Greaves", "legs", "of the Defender", "plate", None, "Plate Legs (Sta/Def)")),
          nxt="hz_taniwha_guardian"),
        Q("hz_taniwha_guardian", "Respect for the Guardian", "hz_taniwha_moana", "the_taniwhas_deep", L,
          [{"type": "kill", "target": "The Ponaturi Matriarch", "count": 1},
           {"type": "kill", "target": "The Taniwha", "count": 1}],
          "I came down to speak to the guardian, and it listened, and then the Ponaturi's matriarch got into it. She "
          "sings to it in the dark, and it's forgotten what it guards and started guarding her. A taniwha that's lost "
          "its purpose is the most dangerous thing in any water. It breaks my heart to ask, but it can't come back "
          "from that. Kill the Ponaturi Matriarch in her house first, and then lay the Taniwha to rest on its shelf.",
          "Go to the matriarch first. Once her song stops, the guardian's only grief.",
          "It's done, and I sang it home the way my grandmother taught me. It'll guard better water now.\n\nThank "
          "you for doing it properly.",
          R(L, ("Guardian's Rest Robe", "chest", "of the Physician", "cloth", None, "Cloth Chest (Int/Heal)"),
            ("Pounamu-Bound Jerkin", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Shelf-Breaker Breastplate", "chest", "of the Champion", "plate", None, "Plate Chest (Str/Sta)"),
            rarity="epic"), elite=True),
        Q("hz_taniwha_raiders", "The Long Fall", "hz_taniwha_moana", "the_taniwhas_deep", L,
          [{"type": "kill", "target": "Ponaturi Raider", "count": 8}],
          "Anyone who comes down to this water comes down the Long Fall, and the Ponaturi raiders wait halfway, in the "
          "dark, where a diver's light starts to fade. That's how they got the pounamu, and that's how they'll get "
          "the next diver too. My people don't let a dangerous path stay dangerous. We clear it, and then we name it, so nobody forgets why. Clear the Ponaturi Raiders off "
          "the Long Fall, so whoever comes after you reaches the bottom.",
          "They wait where the light gives out. Carry yours lower and they won't see you coming.",
          "The Long Fall's clear, and I'll put a light at the top so the next diver knows someone's looking after "
          "it.\n\nThat's how you look after a path.",
          R(L, ("Long Fall Handwraps", "hands", "of the Physician", "cloth", None, "Cloth Gloves (Int/Heal)"),
            ("Raider-Breaker Grips", "hands", "of the Hunt", "mail", None, "Mail Gloves (Agi/Int)"),
            ("Dawnbringer Gauntlets", "hands", "of the Defender", "plate", None, "Plate Gloves (Sta/Def)"))),
        Q("hz_challenger_breath", "A Breath From Above", "hz_challenger_listener", "the_challenger_deep", L,
          [{"type": "fetch", "target": "challenger_held_breath", "count": 6}],
          "I came down here because the sound was calling, and I've stayed to listen to it, because somebody should. "
          "The pressure wraiths are what's left of things that were crushed on the way down, and they've each kept "
          "the last breath they took. The breaths are from the surface, from a sky I haven't seen in longer than you've "
          "been alive. I'd like to hold one before my light goes out. Bring me the Held Breaths out of the Pressure "
          "Wraiths.",
          "The wraiths drift round the ledge and the hollow. Don't let them close on you, they're heavy.",
          "Air, from up there. It smells of rain.\n\nThank you. Now listen with me a moment, and you'll hear it, "
          "the sound, low under everything.",
          R(L, ("Listener's Hood", "head", "of the Owl", "cloth", None, "Cloth Head (Int/Spi)"),
            ("Pressure-Proof Helm", "head", "of the Juggernaut", "plate", None, "Plate Head (Str/Crit)"),
            ("Hadal Diver's Coif", "head", "of the Hunt", "mail", None, "Mail Head (Agi/Int)")),
          nxt="hz_challenger_sound"),
        Q("hz_challenger_sound", "The Sound at the Bottom", "hz_challenger_listener", "the_challenger_deep", L,
          [{"type": "kill", "target": "The Bloop", "count": 1}, {"type": "kill", "target": "The Hadal King", "count": 1},
           {"type": "kill", "target": "The Deepest Light", "count": 1}],
          "Your people heard the sound once, the surface folk tell me, on a machine that listened to the whole sea, and "
          "they never found what made it. It's here, in the hollow, and it's bigger than anything has a right to be. "
          "The snailfish king guards the shoals, and there's a light at the very bottom that the Lastglow scout's been "
          "counting, and it's no Oaren light. I don't think they're what's really down here, but they're what's "
          "between us and it. Silence the Bloop, the Hadal King and the Deepest Light.",
          "Go together, and go carefully. Nobody's ever come back from this deep to tell anyone what it was like.",
          "It's gone quiet now, for the first time since I came down, and I can hear the water again.\n\nBut listen "
          "under the quiet, because something else is still down there, and I think it heard us.",
          R(L, ("Crown of the Bottom", "head", "of the Sorcerer", "cloth", None, "Cloth Head (Int/SP)"),
            ("Deepest-Diver's Helm", "head", "of the Tiger", "leather", None, "Leather Head (Agi/Crit)"),
            ("Helm of the Unanswered", "head", "of the Defender", "plate", None, "Plate Head (Sta/Def)"),
            rarity="epic"), elite=True),
    ]


# ============================================================================ DESOLACE (20 Dec 2026)
# Maraudon's hidden level and the frontier under it (Kyle, 20 Dec 2026: "I will want a frontier dungeon in Mara. So
# it'll need a skull zone + frontier"). Placed blind. In a dungeon the skull's hidden map is a layer, so: a layer under
# Earth Song Falls, and a deep frontier under that. The Unclaimed's Exalted lore is the thread: the Maraudine took
# prisoners from every clan down into their mother's caves, and whatever's waking under Maraudon is being fed.
_CD = (51, 53)          # The Captives' Deep (layer under Earth Song Falls, 49-52)
_FK = (54, 56)          # The First Kraal (frontier, deep)

ZONES["The Captives' Deep"] = dict(
    kind="layer", parent="Maraudon: Earth Song Falls", region="Desolace South", levels=_CD,
    creatures={
        "Deep Maraudine Gaoler": _creature("humanoid_warrior", 51, False, "hz_mar_gaoler", DMG("Crystal Goad"),
                                           DEB("Hobble", sch="physical", agility=-20), BUF("Gaoler's Stance", armor=70)),
        "Captive-Fed Stoneling": _creature("elemental_bruiser", 52, False, "hz_mar_stoneling", DMG("Stone Fist", 1.05),
                                           DMG("Grown Too Heavy", 1.5, 3), BUF("Fed Crust", armor=90)),
        "Pen Crawler": _creature("beast_large", 51, False, "cs_underhang_crawler", DMG("Mandibles"),
                                 DOT("Crawler Venom", 0.4, sch="nature"), DEB("Pinned", sch="physical", agility=-18)),
        "Gaolmaster Ruhk": _creature("humanoid_warrior", 52, True, "hz_mar_boss_gaolmaster",
            DMG("The Key Ring"), DMG("Drag to the Pen", 1.9, 3), DEB("Shackled", sch="physical", agility=-28, attack_power=-30),
            DOT("Lash of the Gaol", 0.5, sch="physical", d=4), BUF("Every Clan's Hate", armor=110)),
        "The Stonefed": _creature("elemental_bruiser", 53, True, "hz_mar_boss_stonefed",
            DMG("Swallowing Stone"), DMG("Feeding Time", 2.0, 4), DEB("Turned to Crystal", agility=-26, armor=-60),
            DOT("Grinding", 0.55, sch="physical", d=4), BUF("Fattened", armor=120, magic_resistance=50),
            DMG("The Vein Shudders", 1.0, 5)),
    },
    weights={"Deep Maraudine Gaoler": 3, "Captive-Fed Stoneling": 2, "Pen Crawler": 2},
    loot={
        "Gaolmaster Ruhk": [
            ("Gaolmaster's Ring of Keys", "ring", "of the Sentinel", "Every key to every pen in the Deep, on one iron hoop. "
             "Some of them don't fit anything any more.", None, None, "epic"),
            ("Pen-Warden's Hauberk", "chest", "of the Longbow", "Scratched by a hundred hands reaching through the bars.",
             "mail", None),
            ("Gaoler's Knapped Blade", "main_hand", "of the Executioner", "Orange crystal on a bone grip, struck once.",
             None, "sword_1h"),
            ("Shackle-Worn Bracers", "wrist", "of the Lifebloom", "Taken off a Gelkis healer who'd worn them a year.",
             "leather", None),
        ],
        "The Stonefed": [
            ("Vein-Crystal Greatstaff", "main_hand", "of the Oracle", "Cut from the vein the Stonefed grew along. It's warm, "
             "and it hums very quietly.", None, "staff", "epic"),
            ("Fed-Stone Greaves", "legs", "of the Ramparts", "Stone has grown over the plate where it touched the hall.",
             "plate", None),
            ("Captive's Cord", "waist", "of the Moon", "Plaited by four people from four clans, through the bars, in the dark.",
             "cloth", None),
            ("Feeding-Hall Mantle", "shoulder", "of the Viper", "It smells of the hall, and it won't wash out.",
             "leather", None),
        ],
    },
)

ZONES["The First Kraal"] = dict(
    kind="frontier", frontier_type="deep", parent="The Captives' Deep", region="Desolace South", levels=_FK,
    creatures={
        "First Kraal Shade": _creature("undead_caster", 54, False, "cs_ruin_shade", DMG("Foal's Cry", sch="magic"),
                                       DOT("Older Than Grief", 0.45), DEB("Unborn", intellect=-24, agility=-18)),
        "Kraal Ancestor": _creature("undead_warrior", 55, False, "hz_mar_ancestor", DMG("First Hoof", 1.05),
                                    DMG("The Old Charge", 1.5, 3), BUF("Before the Clans", armor=100)),
        "Earthblood Elemental": _creature("elemental_bruiser", 55, False, "kh_mineral_elemental", DMG("Bleeding Rock"),
                                          DOT("Earthblood", 0.45, sch="nature"), BUF("Warm Stone", armor=90,
                                                                                        magic_resistance=40)),
        "Khoraz, the First Spear": _creature("undead_warrior", 55, True, "hz_mar_boss_first_spear",
            DMG("The Spear That Killed Zaetar"), DMG("Patricide", 2.1, 4), DEB("Father's Blood", sch="physical",
                                                                               agility=-30, armor=-70),
            DOT("The Wound That Never Closed", 0.6, sch="physical", d=5), BUF("First of the Clans", armor=120)),
        "The Weeping Stone": _creature("elemental_caster", 55, True, "hz_mar_boss_weeping_stone",
            DMG("A Mother's Tears", sch="nature"), DMG("Grief Like a Landslide", 2.0, 4, "nature"),
            DEB("Unforgiven", intellect=-34, agility=-28), DOT("Weeping", 0.55, sch="nature", d=4),
            DMG("Stone Remembers", 1.4, 5, "nature")),      # a heal here sat idle a third of her turns (qa_dungeon_boss_turns)
        "The Stone Womb": _creature("elemental_bruiser", 56, True, "hz_mar_boss_stone_womb",
            DMG("The Earth Closes"), DMG("Born Again in Stone", 2.2, 4), DEB("Swallowed", sch="physical",
                                                                              agility=-32, armor=-80),
            DOT("Pressed Under", 0.6, sch="physical", d=4), BUF("Older Than Anyone", armor=130, magic_resistance=70),
            DMG("Every Foal at Once", 1.0, 5)),
    },
    weights={"First Kraal Shade": 3, "Kraal Ancestor": 2, "Earthblood Elemental": 2},
    loot={
        "Khoraz, the First Spear": [
            ("The First Spear", "main_hand", "of the Berserker", "The spear that killed Zaetar. Nobody has ever cleaned it.",
             None, "polearm", "epic"),
            ("Spearhall Sabatons", "feet", "of the Unbroken", "Made for standing in one place for ten thousand years.",
             "plate", None),
            ("Foalhide Grips", "hands", "of the Nightstalker", "From the first kraal's own herd, older than any clan.",
             "leather", None),
            ("First Rider's Coif", "head", "of the Stormcaller", "The first centaur wore nothing on their heads. This is "
             "what the second did.", "mail", None),
        ],
        "The Weeping Stone": [
            ("Tear of Theradras", "neck", "of the Dawn", "A drop of stone, wept, and still wet to the touch.",
             None, None, "epic"),
            ("Grief-Woven Robe", "chest", "of the Witchfire", "Spun from moss that only grows where the stone weeps.",
             "cloth", None),
            ("Weeping Hall Legguards", "legs", "of the Torrent", "Wet all the way through, and they never get cold.",
             "mail", None),
            ("Stonetear Cap", "head", "of the Thornhide", "Grown over with a crust of stone at the brim.", "leather", None),
        ],
        "The Stone Womb": [
            ("Womb-Stone Aegis", "off_hand", "of the Ramparts", "A shield of the warm rock the first centaur were foaled "
             "on. It still feels alive.", None, "shield", "epic"),
            ("Hammer of the First Kraal", "main_hand", "of the Crusade", "Stone bound to bone with sinew, older than iron.",
             None, "mace_1h", "epic"),
            ("Foaling-Ground Vestments", "chest", "of the Lifebloom", "Soft and warm, like something just born.",
             "cloth", None),
            ("Kraal-Ring Band", "ring", "of the Swift Hand", "A ring of stone cut from the kraal's oldest post.", None, None),
            ("Earthblood Girdle", "waist", "of the Hourglass", "The rock in the buckle bleeds a little in the heat.",
             "plate", None),
        ],
    },
)

NPCS["hz_kraal_tahsin"] = dict(name="Old Tahsin", zone="The First Kraal", race="tauren", gender="male", variant=7,
                               greeting="I was Maraudine once. They took me down to meet our mother, and I kept going "
                                        "down, and I've been sitting with the first of us ever since.")
DROPS["First Kraal Shade"] = ("kraal_foal_token", "Foal's Hoof-Token", "A little disc of stone with a foal's hoof "
                                                                        "pressed into it, the way the first kraal "
                                                                        "named its young.", 0.75)
DESOLACE_LEVELS = {"The Captives' Deep": list(_CD), "The First Kraal": list(_FK)}


def desolace_hidden_quests():
    fk = "the_first_kraal"
    return [
        Q("hz_firstkraal_quiet", "Quiet the Kraal", "hz_kraal_tahsin", fk, _FK[0],
          [{"type": "kill", "target": "Kraal Ancestor", "count": 6},
           {"type": "kill", "target": "Earthblood Elemental", "count": 5}],
          "I'm Tahsin, and I was Maraudine until the day they took me down to meet our mother and I kept walking "
          "past her. This is where the first of us were foaled, before there were clans, and before anybody had a "
          "reason to hate anybody. The ancestors still stand guard over the kraal, and they don't know the world "
          "above them has gone to war. The rock bleeds down here too, and what comes out of it walks. Lay the Kraal "
          "Ancestors to rest and break the Earthblood Elementals, so the old ones can sleep.",
          "They're on the clover's rim, between the lobes. Go round, because everything down here goes round.",
          "The rim's quiet, and I heard the ancestors sigh when they went down.\n\nThey were good, you know, the "
          "first of us. The worst thing any of them ever did is waiting for you at the top of the clover.",
          R(_FK[0], ("Ancestor-Ward Gauntlets", "hands", "of the Sentinel", "plate", None, "Plate Gloves (Sta/Def)"),
            ("Rimwalker's Boots", "feet", "of the Viper", "leather", None, "Leather Boots (Agi/Crit)"),
            ("Kraal-Keeper's Mantle", "shoulder", "of the Oracle", "cloth", None, "Cloth Shoulders (Int/Spi)")),
          nxt="hz_firstkraal_tokens"),
        Q("hz_firstkraal_tokens", "The Foals' Names", "hz_kraal_tahsin", fk, _FK[0] + 1,
          [{"type": "fetch", "target": "kraal_foal_token", "count": 6}],
          "When a foal was born in the first kraal, its mother pressed its hoof into a disc of warm stone, and that "
          "stone was its name until it was old enough to choose one. The shades out on the foaling ground carry "
          "the tokens, and they can't remember whose they are. I'd like to lay them on the mother-stone where they "
          "belong, every one I can find. It won't mend anything, but somebody ought to remember the foals. Bring me "
          "the hoof-tokens the First Kraal Shades are carrying.",
          "The shades wander everywhere, but most of them stay close to the foaling ground, where they were born.",
          "Six names, and none of them a clan's name.\n\nNot one of these foals was Gelkis or Magram or Kolkar or "
          "Maraudine. They were just foals. I'll lay them on the stone tonight, and I'll tell the elder at Freewater "
          "if I ever climb back up.",
          R(_FK[0] + 1, ("Foalstone Pendant", "neck", "of the Lifebloom", None, None, "Neck (Int/Spi/Healing)"),
            ("Hoofprint Legguards", "legs", "of the Longbow", "mail", None, "Mail Legs (Agi/Int/AP)"),
            ("Warm-Stone Bracers", "wrist", "of the Crusade", "plate", None, "Plate Bracers (Str/Int)")),
          nxt="hz_firstkraal_first_spear"),
        Q("hz_firstkraal_first_spear", "The First Spear", "hz_kraal_tahsin", fk, _FK[1],
          [{"type": "kill", "target": "Khoraz, the First Spear", "count": 1},
           {"type": "kill", "target": "The Weeping Stone", "count": 1},
           {"type": "kill", "target": "The Stone Womb", "count": 1}],
          "Khoraz was the first centaur to raise a spear, and he raised it against his own father. He's in the spear "
          "hall on the west of the clover, still holding it. Theradras wept when Zaetar died, and her grief set into "
          "stone at the top of the clover, where it's still weeping. In the middle the mother-stone the first of us "
          "were foaled on has been fed for three years by the Maraudine upstairs, and it's waking up hungry. Put down "
          "Khoraz, the Weeping Stone and the Stone Womb, and maybe the clans can stop paying for that first spear.",
          "The middle opens only from the top of the clover. Take your best, because none of them will make it easy.",
          "It's done, all three of them, and the whole kraal went still around me.\n\nThe ancestors are lying "
          "down, the stone's stopped weeping, and the spear's just a spear. I think I'll climb back up now. I'd "
          "like to see what the sky looks like when nobody's fighting under it.",
          R(_FK[1], ("Clover-Walker's Hauberk", "chest", "of the Tempest", "mail", None, "Mail Chest (Int/Haste)"),
            ("Mother-Stone Breastplate", "chest", "of the Unbroken", "plate", None, "Plate Chest (Sta/Def/Dodge)"),
            ("Kraal-Born Jerkin", "chest", "of the Berserker", "leather", None, "Leather Chest (Agi/Crit)")),
          elite=True),
    ]


# ============================================================================ UN'GORO (22 Dec 2026)
# Where the crater's machines put what they can't sort. Placed blind (Kyle is never told where).
_LP = (54, 56)

ZONES["Lost Property"] = dict(
    kind="skull", parent="The Understory", levels=_LP,
    creatures={
        "Aisle Drone": _creature("elemental_caster", 54, False, "ug_sorting_drone", DMG("Numbering Beam", sch="arcane"),
                                 DEB("Mislabelled", agility=-16, intellect=-16), DMG("Put That Back", 1.4, 3, "arcane")),
        "Hungry Trunk": _creature("beast_large", 54, False, "um_hollow_chest", DMG("Lid", 1.05),
                                  DOT("Splinters", 0.42), BUF("Double Locked", armor=70)),
        "Library Book, Overdue": _creature("beast_fast", 55, False, "dw_book_flock", DMG("Paper Cut", sch="shadow"),
                                           DMG("Whole Shelf", 1.5, 3, "shadow"), DEB("Lost Your Place", intellect=-18, spirit=-18)),
        "Empty Armour": _creature("humanoid_warrior", 55, False, "noble_armoured", DMG("Somebody Else's Sword"),
                                  DMG("Nobody Inside", 1.6, 3), BUF("Still Standing Guard", armor=80)),
        "The Forwarding Clerk": _creature("elemental_caster", 56, True, "cs_archive_sentinel",
            DMG("Stamp", sch="arcane"), DMG("Return to Sender", 1.8, 3, "arcane"),
            DEB("No Such Address", agility=-22, intellect=-22), BUF("Closed for Lunch", sch="arcane", armor=100, magic_resistance=60),
            DMG("Final Notice", 1.0, 5, "arcane")),
        "What Nobody Came Back For": _creature("elemental_bruiser", 56, True, "cs_page_golem",
            DMG("All of It at Once"), DMG("Avalanche of Coats", 1.8, 3), DOT("Somebody's Name on the Collar", 0.5, sch="shadow", d=4),
            DEB("Heavier Than It Looks", agility=-20, strength=-20), DMG("Remember Me", 1.3, 4, "shadow")),
    },
    encounters=_skull_table("Lost Property", {"Aisle Drone": 3, "Hungry Trunk": 2}, {
        "Lost Property": {"Aisle Drone": 3, "Hungry Trunk": 2},
        "The Counter": {"Aisle Drone": 3},
        "Lights": {"Aisle Drone": 2, "Library Book, Overdue": 3},
        "Small Things": {"Hungry Trunk": 4, "Library Book, Overdue": 2},
        "Things That Went": {"Hungry Trunk": 3, "Aisle Drone": 2},
        "Likenesses": {"Empty Armour": 4, "Library Book, Overdue": 2},
        "The Long Wait": {"Empty Armour": 3, "Hungry Trunk": 2, "What Nobody Came Back For": 0},
        "The Last Bay": {"Aisle Drone": 3, "Empty Armour": 2, "The Forwarding Clerk": 0}}),
    weights={},
    loot={
        "The Forwarding Clerk": [
            ("Mantle of the Returned", "shoulder", "of the Sorcerer", "It's been sent to nine addresses, and it isn't creased.", "cloth", None, "epic"),
            ("Clerk's Bronze Greaves", "legs", "of the Defender", "There's a number stamped inside the left knee.", "plate", None),
            ("Sorting-Hall Grips", "hands", "of the Monkey", "The fingertips are worn smooth from turning labels.", "leather", None),
            ("Forwarded Hauberk", "chest", "of the Hunt", "Somebody's mended it twice, in two different colours.", "mail", None),
            ("Ring of No Fixed Address", "ring", "of the Prophet", "There are initials inside it, and they aren't yours.", None, None),
        ],
        "What Nobody Came Back For": [
            ("Everybody's Coat", "back", "of the Champion", "Forty different coats, sewn into one. It's still got things in the pockets.", None, None, "epic"),
            ("Someone's Good Boots", "feet", "of the Tiger", "They'd only been worn the once.", "leather", None),
            ("Helm From the High Shelf", "head", "of the Bear", "The dust on it was thicker than the steel.", "plate", None),
            ("Unmatched Gauntlets", "hands", "of the Hunt", "Two hands, two makers, and a perfect fit.", "mail", None),
            ("Locket With Two Portraits", "neck", "of the Prophet", "Both of them are smiling at whoever held it last.", None, None),
        ],
    },
)
NPCS["hz_lost_winnie"] = dict(name="Winnie Oduya", zone="Lost Property", race="human", gender="female", variant=6,
                              greeting="Hello, love, are you collecting? No, nobody ever is. Sit down for a minute anyway, and "
                                       "mind the trunk on your left, because it bites.")
DROPS["Hungry Trunk"] = ("lost_name_tape", "Sewn-In Name Tape", "A strip of cloth out of somebody's collar, with a name on it "
                                                                "in red thread. The stitches are very small and very neat.",
                         0.75)
NODE_PARENT.update({"Lost Property": "understory"})
UNGORO_LEVELS = {"Lost Property": list(_LP)}


def ungoro_hidden_quests():
    lp = "lost_property"
    return [
        Q("hz_lost_minding", "Minding the Counter", "hz_lost_winnie", lp, _LP[0],
          [{"type": "kill", "target": "Aisle Drone", "count": 6},
           {"type": "kill", "target": "Hungry Trunk", "count": 6}],
          "I'm Winnie, and I ran the lost property office at a big railway station for twenty six years. Then there was a very "
          "bright light, and I was still sitting on my stool, only my stool was here. I thought that I'd died, to be honest "
          "with you, and I thought it was a bit on the nose. The machines bring down whatever they can't find a place for, "
          "and they put a number on it, and nobody ever comes. It's no way to run an office. The Aisle Drones keep moving "
          "my shelves about, and half of the trunks have started biting. Clear me some room, and I'll get this place "
          "straight.",
          "If a trunk's got its lid open and it's smiling at you, then it isn't a trunk any more.",
          "That's better, I can see the floor.\n\nDo you know, in twenty six years I gave back eleven thousand umbrellas. "
          "People always looked so pleased. It was never about the umbrella.",
          R(_LP[0], ("Counter-Minder's Shawl", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
            ("Swept-Aisle Slippers", "feet", "of the Prophet", "cloth", None, "Cloth Boots (Int/Spi/Healing)"),
            ("Trunk-Hide Vambraces", "wrist", "of the Champion", "plate", None, "Plate Bracers (Str/Sta)")),
          nxt="hz_lost_names"),
        Q("hz_lost_names", "In Red Thread", "hz_lost_winnie", lp, _LP[0] + 1,
          [{"type": "fetch", "target": "lost_name_tape", "count": 6}],
          "My mum sewed my name into everything I owned, down to my socks. I was so embarrassed. She said to me, one day "
          "you'll lose this, Winifred, and somebody kind will want to know who to give it to. Everything down here's got a "
          "number on it, and the machines think that's the same thing, and it isn't. I've been going through the coats, and there "
          "were names in some of them, but the Hungry Trunks have been eating the collars. Bring me whatever name tapes you "
          "can get back out of them, because I'm going to write a proper list.",
          "They'll be at the bottom, under the teeth. I'm ever so sorry about the teeth.",
          "Look at that one, there's a little boat sewn next to the name. Somebody sat up late over that.\n\nI've put them all "
          "in the book. It's only a list, but now if anybody does come, I can say yes, we've been expecting you.",
          R(_LP[0] + 1, ("Listkeeper's Pendant", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)"),
            ("Red-Thread Jerkin", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"),
            ("Name-Taped Leggings", "legs", "of the Hunt", "mail", None, "Mail Legs (Agi/Int/AP)")),
          nxt="hz_lost_clerk"),
        Q("hz_lost_clerk", "Item Forty Thousand and Six", "hz_lost_winnie", lp, _LP[1],
          [{"type": "kill", "target": "The Forwarding Clerk", "count": 1},
           {"type": "kill", "target": "Library Book, Overdue", "count": 5}],
          "I've had a visit from the head office, love. There's a tall one in white that works in the Last Bay, up at the top of "
          "the aisle, and he's called the Forwarding Clerk. He's been down with his stamp. He looked at my stool, and he "
          "looked at me, and he wrote something on a label, and he tied it on my wrist. It says that I'm item forty thousand "
          "and six. I've worn it all morning, and I don't mind telling you that it upset me. I'm not lost. I know exactly "
          "where I am. Go and see the Clerk for me, and mind the overdue books on your way, because they've got very sharp.",
          "If he starts to write you a label, then don't stand there and let him finish it.",
          "I've cut it off, and I've put it in the bin, and then I took it out of the bin and I wrote my name on the back.\n\n"
          "I'm keeping it. You should always keep one thing to remind you.",
          R(_LP[1], ("Item Forty Thousand and Six", "ring", "of the Bear", None, None, "Ring (Str/Sta)"),
            ("Clerk-Stamped Robe", "chest", "of the Sorcerer", "cloth", None, "Cloth Chest (Int/Sta)"),
            ("Last Bay Spaulders", "shoulder", "of the Hunt", "mail", None, "Mail Shoulders (Agi/Int/AP)")),
          nxt="hz_lost_coats", elite=True),
        Q("hz_lost_coats", "What Nobody Came Back For", "hz_lost_winnie", lp, _LP[1],
          [{"type": "kill", "target": "What Nobody Came Back For", "count": 1}],
          "There was always one shelf at the back. Every office has got one. It's where you put the things that are never "
          "going to be collected, and you can tell which ones they are, and you put them there anyway, just in case. Well, "
          "the machines have got a whole bay like that, at the end of the long one with the statues in. Everything in it "
          "has been waiting so long that it's got up. I can hear it at night, walking about, and I think it's looking for "
          "someone. I went and stood at the end of the bay last week, and I couldn't make myself go in. Will you go and "
          "see to What Nobody Came Back For, please? Do it kindly, if there's a kind way.",
          "It'll say names while you're fighting it. I don't think it means you any harm by them.",
          "I heard it stop. It's so quiet, isn't it?\n\nI walked down there after, and I hung them all up, every coat, with the "
          "names facing out. It took me most of the night. I'm going to stay on a while. Somebody ought to be on the counter, "
          "just in case.",
          R(_LP[1], ("Kindly Meant", "main_hand", "of the Tiger", None, "dagger", "Dagger (Agi/Crit)"),
            ("Coat-Hook Cudgel", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"),
            ("Vestments of the Long Wait", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)")),
          elite=True),
    ]


# ============================================================================ SILITHUS (22 Dec 2026)
# A hollow with Earth's night still over it. Placed blind (Kyle is never told where).
_OS = (58, 60)

ZONES["The Old Sky"] = dict(
    kind="skull", parent="The Drowned Dunes", levels=_OS,
    creatures={
        "Night-Blue Jackal": _creature("beast_fast", 58, False, "cs_rift_jackal", DMG("Snap in the Dark"),
                                       DMG("Two From the Left", 1.4, 3), DOT("Cold Bite", 0.42, sch="frost")),
        "Star-Licking Addax": _creature("beast_large", 58, False, "si_addax", DMG("Bright Horn", 1.05),
                                        DMG("Run at the Reflection", 1.5, 3), BUF("Starlit Hide", armor=80)),
        "Fallen Spark": _creature("elemental_caster", 59, False, "cs_star_wisp", DMG("Pinprick of Light", sch="arcane"),
                                  DMG("Burns Going Down", 1.5, 3, "fire"), DEB("Dazzled", agility=-18, intellect=-18)),
        "Tally-Keeper": _creature("beast_large", 59, False, "si_longleg", DMG("Scratches a Mark"),
                                  DMG("Crosses One Off", 1.6, 3, "shadow"), DEB("Lost Count", intellect=-18, spirit=-18)),
        "The One Who Counts Them": _creature("beast_large", 60, True, "si_boss_teacher",
            DMG("Four Thousand and Nine", sch="shadow"), DMG("Four Thousand and Ten", 1.8, 3, "shadow"),
            DEB("Start Again", agility=-22, intellect=-22), BUF("Do Not Interrupt", sch="arcane", armor=100, magic_resistance=60),
            DMG("Puts One Out", 1.0, 5, "shadow")),
        "The Star That Wouldn't Set": _creature("elemental_bruiser", 60, True, "sk_falling_star",
            DMG("Very Old Light", sch="arcane"), DMG("Falls, and Keeps Falling", 1.8, 3, "arcane"), DOT("Homesick", 0.5, sch="arcane", d=4),
            DEB("Too Bright to Look At", agility=-20, strength=-20), DMG("One Last Time Round", 1.3, 4, "fire")),
    },
    encounters=_skull_table("The Old Sky", {"Night-Blue Jackal": 3, "Star-Licking Addax": 2}, {
        "The Old Sky": {"Night-Blue Jackal": 3, "Star-Licking Addax": 2},
        "The Blanket": {"Night-Blue Jackal": 2},
        "The First Crescent": {"Night-Blue Jackal": 4, "Star-Licking Addax": 3},
        "The Second Crescent": {"Fallen Spark": 4, "Star-Licking Addax": 2},
        "The Quiet Tip": {"Fallen Spark": 3, "Night-Blue Jackal": 2},
        "The Counting Place": {"Tally-Keeper": 4, "The One Who Counts Them": 0},
        "The Lake of Stars": {"Fallen Spark": 4, "Star-Licking Addax": 2, "The Star That Wouldn't Set": 0}}),
    weights={},
    loot={
        "The One Who Counts Them": [
            ("Tally of the Whole Sky", "off_hand", "of the Sorcerer", "Every star that was up that night, scratched on black shell. It's got one too many.", None, "tome", "epic"),
            ("Night-Counter's Sabatons", "feet", "of the Defender", "They don't make any noise at all until you want them to.", "plate", None),
            ("Mitts of the Long Sum", "hands", "of the Prophet", "The fingers are chalky, and it doesn't come off.", "cloth", None),
            ("Crossed-Out Leggings", "legs", "of the Monkey", "There's a neat line through each of the seams.", "leather", None),
            ("Spyglass-Lens Pendant", "neck", "of the Hunt", "Hold it up, and there's one more star than there was.", None, None),
        ],
        "The Star That Wouldn't Set": [
            ("Homesick Light", "main_hand", "of the Prophet", "It always leans the same way, and it isn't north.", None, "mace_1h", "epic"),
            ("Skyfall Hauberk", "chest", "of the Hunt", "It's warm in the middle, about the size of a hand.", "mail", None),
            ("Cloak of the Right Stars", "back", "of the Tiger", "Bilal would know every one of them.", None, None),
            ("Lakeshine Helm", "head", "of the Bear", "You can see the sky in it, and it isn't this one.", "plate", None),
            ("Ring of the Pole Star", "ring", "of the Sorcerer", "It doesn't turn on your finger, whichever way you do.", None, None),
        ],
    },
)
NPCS["hz_oldsky_storyteller"] = dict(name="Grandmother Fatoumata", zone="The Old Sky", race="human", gender="female", variant=22,
                                     greeting="Lie down, there's room. No, on your back, or you'll miss it. Don't say anything for a "
                                              "minute. There. That one's the camel, and those are her feet.")
DROPS["Fallen Spark"] = ("oldsky_spark", "Spark in a Jar", "A speck of light that's still trying to go up. The jar's quite light, too.", 0.75)
NODE_PARENT.update({"The Old Sky": "drowned_dunes"})
SILITHUS_LEVELS = {"The Old Sky": list(_OS)}


def silithus_hidden_quests():
    z = "the_old_sky"
    return [
        Q("hz_oldsky_who_goes_there", "Keep Your Voice Down", "hz_oldsky_storyteller", z, _OS[0],
          [{"type": "kill", "target": "Night-Blue Jackal", "count": 7},
           {"type": "kill", "target": "Star-Licking Addax", "count": 5}],
          "I tell the stories for the Caravan, and I couldn't sleep, so I walked. I'm old, and nobody stops me. I came over a dune, "
          "and I looked up, and I sat straight down in the sand like a child. That's our sky. It isn't this place's, it's ours. The "
          "hunter's there, and the seven sisters, and they're in the right order. I think that it was caught on us when we came through, "
          "the way a thorn catches your sleeve. I haven't told anyone. I'm afraid that if ninety people came to look, there wouldn't "
          "be enough of it. But the animals have found it, and they're drinking the lake. Would you chase some of them off for me?",
          "Go softly, and walk along the inside of the dune, where the sand's firm. Look up now and then.",
          "They'd only got to the edge of it, so there's no harm done.\n\nMy husband showed me the camel the night that we were "
          "married. He had her back legs wrong. I never told him, and I'm sorry now, because I'd like to have had the argument.",
          R(_OS[0], ("Storyteller's Shawl", "back", "of the Owl", None, None, "Cloak (Int/Spi)"),
            ("Crescent-Walker's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"),
            ("Low-Fire Bracers", "wrist", "of the Champion", "plate", None, "Plate Bracers (Str/Sta)")),
          nxt="hz_oldsky_put_them_back"),
        Q("hz_oldsky_put_them_back", "Put Them Back", "hz_oldsky_storyteller", z, _OS[0] + 1,
          [{"type": "fetch", "target": "oldsky_spark", "count": 6}],
          "Some of them have come loose. You'll have seen them, along the second dune, going round and round in the dark and burning "
          "whoever comes close. They don't mean it. You'd be the same if you'd fallen that far and nobody had come. My "
          "mother used to say that when a star falls somebody ought to pick it up, and I've never known what you're meant to do with it "
          "after that. I've got some jars. The Fallen Spark'll go into a jar if you're quick, and once it's in there it settles. Bring "
          "them here to me, and we'll see if we can't get them home.",
          "Put your hand over the top straight away. They're fast, and they're very hopeful.",
          "Stand back, and let me take the lids off. Go on, up you go, all of you.\n\nDid you see that one? It went straight to its "
          "place, as if it had never been away. All that time on the ground, and it still knew.",
          R(_OS[0] + 1, ("Jar-Carrier's Belt", "waist", "of the Hunt", "mail", None, "Mail Belt (Agi/Int/AP)"),
            ("Lid of the Night", "head", "of the Prophet", "cloth", None, "Cloth Hood (Int/Spi/Healing)"),
            ("Upward Ring", "ring", "of the Tiger", None, None, "Ring (Agi/Crit)")),
          nxt="hz_oldsky_one_who_counts"),
        Q("hz_oldsky_one_who_counts", "The One Who Counts Them", "hz_oldsky_storyteller", z, _OS[1],
          [{"type": "kill", "target": "The One Who Counts Them", "count": 1},
           {"type": "kill", "target": "Tally-Keeper", "count": 4}],
          "I'm not the only one who comes here to look. There's one of the black ones, up at the east end, with a wall that it's "
          "scratched all over. I thought at first that it might be like me. I went and stood near it, and I listened. It counts them. It "
          "gets as far as four thousand and something, and then it picks one, and it crosses it off the wall. And I looked up, and that "
          "one was gone. It isn't angry. I think it's only tidying up. But that was the star over my mother's house. It's called the "
          "One Who Counts Them, and it's got its helpers with it. Please don't let it get to the end.",
          "It'll tell you what number you are. Don't stay to hear the next one.",
          "It's stopped counting. I sat and I waited all night to see if they'd come back.\n\nOne of them did. It's very faint, and you've got "
          "to look a little to the side of it. That's all right. I've got nothing else to do but look.",
          R(_OS[1], ("Star Over Her House", "neck", "of the Sorcerer", None, None, "Necklace (Int/Sta)"),
            ("Tally-Broken Spaulders", "shoulder", "of the Bear", "plate", None, "Plate Shoulders (Str/Sta)"),
            ("Vest of the Four Thousand", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)")),
          nxt="hz_oldsky_wouldnt_set", elite=True),
        Q("hz_oldsky_wouldnt_set", "The Star That Wouldn't Set", "hz_oldsky_storyteller", z, _OS[1],
          [{"type": "kill", "target": "The Star That Wouldn't Set", "count": 1}],
          "I've left this one until last, because I don't want to ask it. A sky's meant to turn. That's how you know it's alive. This one's "
          "been stuck on the same hour since the night we came, and I thought that was a gift, and I've lain here under it like a "
          "greedy old woman. It's the big one that's holding it, the one down on the lake. It's the last star that was up over the desert "
          "when we left, and it won't go down. It thinks that if it sets, then we're really gone. I know just how it feels. Go down to "
          "the lake, to the Star That Wouldn't Set, and help it to let go.",
          "It'll burn, and it'll cry. Do it before I change my mind.",
          "There it goes. Do you see? The hunter's moving. He's got one foot over the dune already.\n\nIt'll be morning here, in a "
          "bit. I haven't seen a morning in this place. Then I suppose it'll be night again, and they'll all come back round. That's what "
          "they do. I'd forgotten that's what they do.",
          R(_OS[1], ("Let It Go Down", "main_hand", "of the Prophet", None, "staff", "Staff (Int/Spi/Healing)"),
            ("Hunter's Foot", "main_hand", "of the Tiger", None, "sword_1h", "Sword (Agi/Crit)"),
            ("Morning-After Mail", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)")),
          elite=True),
    ]


# ============================================================================ THE LONG SHADOW AND THE WANDERING WOOD (25 Dec 2026)
# What came of the calf, and where the daffodils went. Placed blind (Kyle is never told where).
_FB, _AP = (31, 33), (16, 18)

ZONES["The Far Bank"] = dict(
    kind="skull", parent="The Old Herd", levels=_FB,
    creatures={
        "Pike in the Shallows": _creature("beast_fast", 31, False, "eel_electric_1", DMG("Snap", 1.05), DOT("Long Teeth", 0.4, sch="physical"), DMG("Out of Nowhere", 1.5, 3)),
        "Bank That's Giving Way": _creature("elemental_bruiser", 31, False, "elemental_earth_2", DMG("Slump"), DEB("Up to Your Ankles", agility=-14), BUF("Settles", armor=60)),
        "What Got the Other Calves": _creature("beast_large", 32, False, "bayou_bull_gator", DMG("Roll", 1.05), DMG("Drags You In", 1.6, 3), DOT("Hangs On", 0.42, sch="physical")),
        "Fly the Size of a Dog": _creature("beast_fast", 32, False, "si_wasp", DMG("Bite", 0.95), DOT("Itches", 0.35, sch="magic"), DEB("In Your Ear", intellect=-14, spirit=-14)),
        "The River, That Night": _creature("elemental_bruiser", 33, True, "md_moonwater",
            DMG("Comes Down All at Once", sch="frost"), DMG("A Whole Tree", 1.8, 3), DEB("Out of Your Depth", agility=-20, strength=-20), DOT("Cold", 0.5, sch="frost", d=4), DMG("Under", 1.3, 4, "frost")),
        "The Calf, All Grown Up": _creature("beast_large", 33, True, "ps_woolly_rhino",
            DMG("Leans on You"), DMG("Puts His Head Down", 1.8, 3), BUF("Not One Step Further", armor=100, magic_resistance=60), DEB("Stamps", agility=-20, intellect=-20), DMG("Bellows", 1.3, 4)),
    },
    encounters=_skull_table("The Far Bank", {"Bank That's Giving Way": 3, "Fly the Size of a Dog": 2}, {
        "The Far Bank": {"Bank That's Giving Way": 3, "Fly the Size of a Dog": 2},
        "The First Step": {"Fly the Size of a Dog": 3},
        "The One With No Boot": {"Bank That's Giving Way": 3, "Fly the Size of a Dog": 3},
        "The Longest Step": {"Bank That's Giving Way": 4, "What Got the Other Calves": 1},
        "The Last Step on This Side": {"What Got the Other Calves": 3, "Fly the Size of a Dog": 2},
        "The River He Went Into": {"Pike in the Shallows": 4, "What Got the Other Calves": 3, "The River, That Night": 0},
        "Where He Got It Out": {"Pike in the Shallows": 2, "The Calf, All Grown Up": 0}}),
    weights={},
    loot={
        "The River, That Night": [
            ("Mantle of the High Water", "shoulder", "of the Prophet", "There's a line on it, and there's a date, and somebody's written 'never again'.", "cloth", None, "epic"),
            ("Flood-Worn Greaves", "legs", "of the Champion", "It's rounded off all of the corners.", "plate", None),
            ("Reed-Cutter", "main_hand", "of the Tiger", "It's been a long way, and it's still got an edge.", None, "dagger"),
            ("Gauntlets Full of Silt", "hands", "of the Hunt", "You tip them out, and there's always some more.", "mail", None),
            ("Smooth Round Pebble", "ring", "of the Sorcerer", "It took nine thousand years to get it like that.", None, None),
        ],
        "The Calf, All Grown Up": [
            ("Halter He's Grown Out Of", "neck", "of the Bear", "It's got a tag on it. The tag's got a hat on.", None, None, "epic"),
            ("Bull-Hide Jerkin", "chest", "of the Monkey", "He shed it one spring, and he went and got another.", "leather", None),
            ("Boots of the Last Ford", "feet", "of the Prophet", "They're dry on the inside.", "cloth", None),
            ("Horn-Tipped Maul", "main_hand", "of the Bear", "He'd broken it off on the gate.", None, "mace_2h"),
            ("Girdle of Standing Still", "waist", "of the Defender", "He was told to wait there. It runs in the family.", "plate", None),
        ],
    },
)
ZONES["April"] = dict(
    kind="skull", parent="The Winter Ground", levels=_AP,
    creatures={
        "Bee With a Great Deal On": _creature("beast_fast", 16, False, "cw_honeyguard_wasp", DMG("Bumps Into You", 0.95), DOT("Sting", 0.35, sch="magic"), DEB("Pollen", agility=-10)),
        "Lamb, Sprung": _creature("beast_large", 16, False, "tf_fair_goat", DMG("All Four Feet"), DMG("Boing", 1.5, 3), BUF("Can't Be Told", armor=30)),
        "Sudden Shower": _creature("elemental_caster", 17, False, "elemental_water", DMG("Down Your Neck", sch="frost"), DEB("Soaks You", intellect=-10, spirit=-10), DMG("With the Sun Still Out", 1.4, 3, "frost")),
        "Bulb Thief": _creature("beast_fast", 17, False, "cs_thornback_hedgehog", DMG("Nips"), DOT("Digs", 0.35, sch="physical"), DMG("Rolls Up at You", 1.5, 3)),
        "The Hare Who's Madder Than March": _creature("beast_fast", 18, True, "sk_sky_hare",
            DMG("Boxes Your Ears"), DMG("Left, Right, Left", 1.7, 3), BUF("Runs Rings Round You", agility=14), DEB("What Day Is It", intellect=-14, spirit=-14), DMG("Kicks Off Your Hat", 1.2, 4)),
        "The Last Bit of Snow": _creature("elemental_bruiser", 18, True, "sf_glacier_hulk",
            DMG("Slides Off the Roof", sch="frost"), DMG("Everything That's Left", 1.7, 3, "frost"), BUF("In the Shade of the Wall", armor=70, magic_resistance=40), DEB("Drips on You", agility=-14, strength=-14), DMG("Won't Go", 1.2, 4, "frost")),
    },
    encounters=_skull_table("April", {"Bee With a Great Deal On": 3, "Lamb, Sprung": 2}, {
        "April": {"Bee With a Great Deal On": 3, "Lamb, Sprung": 2},
        "The Stalk of It": {"Lamb, Sprung": 3, "Bulb Thief": 2},
        "The Long Leaf": {"Bulb Thief": 4, "Sudden Shower": 2, "The Hare Who's Madder Than March": 0},
        "The Short Leaf": {"Lamb, Sprung": 3, "Sudden Shower": 2},
        "The Six Petals": {"Bee With a Great Deal On": 4, "Sudden Shower": 2},
        "The Trumpet": {"Bee With a Great Deal On": 3, "The Last Bit of Snow": 0}}),
    weights={},
    loot={
        "The Hare Who's Madder Than March": [
            ("Boxing Wraps", "hands", "of the Monkey", "They've got a carrot in each of them.", "leather", None),
            ("Hop-Skip Boots", "feet", "of the Tiger", "It's very hard to walk in a straight line in them.", "leather", None),
            ("Long-Eared Hood", "head", "of the Sorcerer", "You can hear the grass growing.", "cloth", None),
            ("Form-Lined Vest", "chest", "of the Hunt", "It's what you call a hare's bed.", "mail", None),
            ("Lucky Foot, Still Attached Once", "neck", "of the Champion", "He says that he wasn't using it.", None, None),
        ],
        "The Last Bit of Snow": [
            ("Snowdrop Pendant", "neck", "of the Prophet", "It came up through the middle of it, and it didn't ask.", None, None),
            ("Thaw-Bright Breastplate", "chest", "of the Defender", "It's been dripping since March.", "plate", None),
            ("Meltwater Wand", "ranged", "of the Sorcerer", "It's down to about half of what it was.", None, "wand"),
            ("Gutter-Ice Blade", "main_hand", "of the Champion", "It hung over the back door all winter.", None, "sword_1h"),
            ("Muddy Leggings", "legs", "of the Bear", "They were white this morning.", "plate", None),
        ],
    },
)
NPCS["hz_farbank_vet"] = dict(name="Kendra Wojcik, Large Animals", zone="The Far Bank", race="human", gender="female", variant=31,
                              greeting="I'm a vet. I did cattle, out past Red Deer, and I thought that I'd seen a big one. Watch where you're "
                                       "standing, that's a heel.")
NPCS["hz_april_wilf"] = dict(name="Wilf Appleyard, Retired", zone="April", race="human", gender="male", variant=52,
                             greeting="Now then, mind the edges. I've just done those. I had an allotment in Barnsley for forty years, and I never had a "
                                      "spring like this one. It's been going since I got here.")
DROPS["What Got the Other Calves"] = ("farbank_tag", "Ear Tag With a Hat on It", "It's as big as a dinner plate, and it's been chewed. The mark on it's a hat.", 0.75)
DROPS["Bulb Thief"] = ("april_bulb", "Daffodil Bulb", "It's got a very small label tied to it, and it says 'N. Marrow', and a year.", 0.75)
NODE_PARENT.update({"The Far Bank": "old_herd", "April": "winter_ground"})
HOMEBREW_LEVELS = {"The Far Bank": list(_FB), "April": list(_AP)}


def homebrew_hidden_quests():
    f, a = "the_far_bank", "april"
    return [
        Q("hz_farbank_tracks", "Follow the Feet", "hz_farbank_vet", f, _FB[0],
          [{"type": "kill", "target": "Fly the Size of a Dog", "count": 6}, {"type": "kill", "target": "Bank That's Giving Way", "count": 5}],
          "I followed a set of tracks in here. I do that, it's a habit, you see a hoof and you want to know who's on the end of it. I'd gone about a mile before I looked "
          "behind me, and I saw that I'd been walking in a footprint. He was running, and he was heavy, and he'd only got the one boot on. Look, there's his toes. And there's "
          "a calf that's gone through ahead of him, and she was in trouble. I've had a hundred calls like that, and it's always at night, and it's always raining. I want to get "
          "down to the water, but the bank won't hold still, and the flies in here would carry off a dog. Clear me a way down, will you?",
          "If the ground sits up, then you want to be standing on a different bit of it.",
          "That's better, I can hear it now. That's a big river.\n\nHe didn't slow down, did you notice? They're further apart the closer you get. He'd have been able to hear it bawling.",
          R(_FB[0], ("Tracker's Long Coat", "back", "of the Tiger", None, None, "Cloak (Agi/Crit)"), ("Calving Gloves", "hands", "of the Prophet", "cloth", None, "Cloth Gloves (Int/Spi/Healing)"),
            ("Mud-Caked Sabatons", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta)")), nxt="hz_farbank_tags"),
        Q("hz_farbank_tags", "Who They Belonged To", "hz_farbank_vet", f, _FB[0] + 1,
          [{"type": "fetch", "target": "farbank_tag", "count": 6}],
          "There were others. I found an ear tag down by the last step, and it's as big as a plate, and it's got a hat stamped on it. That's somebody's mark. He knew every one of them, "
          "I'd bet you anything, people like that do. There's a thing that lies in the shallows, and it's been taking calves out of this river for about as long as there's been a river, "
          "and it's still got the tags in it. I know that it won't bring them back. When I lost one, I'd always take the tag off, and I'd give it to the farmer. I'd say that I was sorry. "
          "They never knew what to do with it, and they always put it in their pocket.",
          "You'll want to keep out of the water, as far as you can. They look just like a log until they don't.",
          "That's six of them. I've washed them.\n\nI'm going to put them up on that far side, in a row, under the big tree. I'd like him to be able to see that somebody wrote it down.",
          R(_FB[0] + 1, ("Tag on a Cord", "neck", "of the Monkey", None, None, "Necklace (Agi/Sta)"), ("Waders of the Far Side", "legs", "of the Hunt", "mail", None, "Mail Legs (Agi/Int/AP)"),
            ("Herd-Keeper's Ring", "ring", "of the Prophet", None, None, "Ring (Int/Spi)")), nxt="hz_farbank_river"),
        Q("hz_farbank_river", "The River, That Night", "hz_farbank_vet", f, _FB[1],
          [{"type": "kill", "target": "The River, That Night", "count": 1}, {"type": "kill", "target": "Pike in the Shallows", "count": 5}],
          "I've worked it out, from the bank. It wasn't this river. This one's quite a nice river. It'd rained in the hills for a week, and it came down all in the one night, like a wall, with "
          "whole trees in it. It's happened to me. You stand there with a rope, and you know that if you go in then you won't be coming out, and the calf's looking at you. And you tell "
          "yourself that you'll only go up to your waist. That night never went away. It's still in there, round the ford, going up and down. I can't get across while it's there, and I've "
          "got to see the other side. I've got to know if he did it.",
          "Don't let it get behind you. A river's only brave from the front, and that's the one thing that I know about them.",
          "It's gone down. Look at it! You can see the stones.\n\nThere's one more on the other side. You can see it from here. It's just the one foot, right on the edge, and it's deep, as if he'd "
          "had something very heavy on his shoulders. And then there isn't another one. There's only little ones, going off up the bank. There's four little feet.",
          R(_FB[1], ("Rope That Held", "waist", "of the Bear", "plate", None, "Plate Belt (Str/Sta)"), ("Robe of the Quiet Ford", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)"),
            ("Ford-Walker's Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)")), nxt="hz_farbank_calf", elite=True),
        Q("hz_farbank_calf", "Good Lad", "hz_farbank_vet", f, _FB[1],
          [{"type": "kill", "target": "The Calf, All Grown Up", "count": 1}],
          "So he got it out. I'm not going to cry, I'm at work. He put it on the bank, and it took him. And it's still here! It's on the other side, and it's as big as a church, and it won't let "
          "anybody near. I did try. I had a bucket. It put its head down, and it pawed a hole that you could've parked in. It's standing in the exact spot where he set it down. He'll have said, 'You stop there,' "
          "and he'd have said that he wouldn't be a minute. I think that's just how he talked. I can't get close enough to look at its feet, and it's got a stone in one of them, and it's limping, and it "
          "won't sit down. You'll have to wear it out for me. You go easy, and you call it a good lad.",
          "It isn't wicked. It's a good animal that was told to stay.",
          "Hold the lamp. There, that's it out. It wasn't a big one. It never is.\n\nI've told it. I said, 'He's not coming back, but he got you across, and you waited, and you've done ever so well.' It put its nose in my "
          "neck, and it knocked me flat.\n\nYou can hear a bell, up over the top. There's a whole lot of them, somewhere. It's got its ears up. I've opened the gate.",
          R(_FB[1], ("Good Lad", "main_hand", "of the Bear", None, "axe_2h", "Two-Hand Axe (Str/Sta)"), ("Gate-Opener's Staff", "two_hand", "of the Prophet", None, "staff", "Staff (Int/Spi)"),
            ("Bell-Hearer's Shoulderguards", "shoulder", "of the Tiger", "leather", None, "Leather Shoulders (Agi/Crit)")), elite=True),
        Q("hz_april_bulbs", "Somebody Planted These", "hz_april_wilf", a, _AP[0],
          [{"type": "fetch", "target": "april_bulb", "count": 6}, {"type": "kill", "target": "Lamb, Sprung", "count": 5}],
          "I thought that they were wild. You do, with daffs, they get everywhere. Then I dug one up, and there was a label on it, done in pencil. It says 'N. Marrow', and there's a year, and they've "
          "all got them. There's one lot for every year, and there's seventy-one years. That's somebody who's put in a hundred or so bulbs every back-end, and she's never missed. That's what I call a gardener. And there's hedgehogs in "
          "here digging them up! They stack them in the hedge. I'd have a go at them myself, but it's my back, and I keep on getting knocked over by lambs. Would you see about the lambs, and get me "
          "those bulbs back, and I'll have them in again by tea?",
          "Bring them back with the pointed end up. I'm only telling you because you'd be amazed.",
          "That's all of them. I've put them in, and I've watered them, and I turned round, and they were up.\n\nI don't know where she's got to, this Marrow. I keep on looking for her. You'd think that she'd want to come and see.",
          R(_AP[0], ("Allotment Cap", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"), ("Dibber", "main_hand", "of the Tiger", None, "dagger", "Dagger (Agi/Crit)"),
            ("Kneeling Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)")), nxt="hz_april_hare"),
        Q("hz_april_hare", "Madder Than March", "hz_april_wilf", a, _AP[1],
          [{"type": "kill", "target": "The Hare Who's Madder Than March", "count": 1}, {"type": "kill", "target": "Bee With a Great Deal On", "count": 5}],
          "It's been the first fine day of the year since I got here. It's lovely, and I'd not change it. But it's never got to be the second one. I'd got my beans on the windowsill, and I "
          "thought to myself, 'I'll put those out when it's warmed up a bit,' and it's never warmed up a bit. There's a hare down on the Long Leaf, and I blame him. He's supposed to go mad in March, "
          "and then he's supposed to stop. He's not stopped. He's boxed my ears, and he's boxed the wheelbarrow. As long as he's at it, we can't get on. And mind out for the bees. They're not "
          "nasty, they've just got a great deal on.",
          "He leads with his left. I've had a look at it, close up.",
          "He's having a lie-down. Bless him, he's worn out.\n\nI felt that. Did you feel it? The shadows have moved. They've gone about an inch. I've put my beans out.",
          R(_AP[1], ("Second Fine Day", "ring", "of the Sorcerer", None, None, "Ring (Int/Sta)"), ("Bee-Proof Gauntlets", "hands", "of the Hunt", "mail", None, "Mail Gloves (Agi/Int/AP)"),
            ("Ear-Boxer's Belt", "waist", "of the Monkey", "leather", None, "Leather Belt (Agi/Sta)")), nxt="hz_april_snow", elite=True),
        Q("hz_april_snow", "The Last Bit of Snow", "hz_april_wilf", a, _AP[1],
          [{"type": "kill", "target": "The Last Bit of Snow", "count": 1}, {"type": "kill", "target": "Sudden Shower", "count": 4}],
          "You know that heap that you get? It's behind the shed, or it's at the bottom of a wall. It's been spring for a month, and there's crocuses, and it's still sat there, and it's gone grey. Well, there's one of those in here. "
          "It's right in the middle, in the trumpet, and it won't go. It's all that's left of seventy-one winters. I went and I shouted at it. It's got nowhere else to be, I do see that. But there's a corner "
          "under it that hasn't had any sun yet. There'll be a label in there with this year on it. I'd like to see that one come up before I put my tools away. Would you give it a shove?",
          "It'll come down on you all in the one go. They do that. It's never when you're looking.",
          "There it is! Would you look at that! That's this year's. It's only a little one, and it's got its head down, it's shy.\n\nI'll tell you what, you take one. You take that one there. If you ever run into this N. Marrow, then you give "
          "it to her, and you tell her that they all came up. You tell her that there's nine thousand, and I counted, and they all came up.",
          R(_AP[1], ("One of the Nine Thousand", "off_hand", "of the Prophet", None, "tome", "Off-Hand (Int/Spi)"), ("Snow-Shovel", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"),
            ("Shed-Door Shield", "off_hand", "of the Defender", None, "shield", "Shield (Sta/Def)")), elite=True),
    ]


def main():
    kits, creatures, loot, registry, enc = build()
    _check_names(creatures)
    if not REBUILD:
        have = json.loads((DATA / "creatures/ability_kits.json").read_text(encoding="utf-8"))["kits"]
        kits = {k: v for k, v in kits.items() if k not in have}
        try:
            loot = _keep_existing(loot, json.loads((DATA / "loot/hidden_boss_loot.json").read_text(encoding="utf-8")))
        except (OSError, ValueError):
            pass
    merge_json(DATA / "creatures/ability_kits.json", "kits", kits, "kits")
    merge_json(DATA / "creatures/creatures.json", "creatures", creatures, "creatures")
    (DATA / "creatures/encounters.json").write_text(json.dumps(enc, indent=2, ensure_ascii=False) + "\n",
                                                    encoding="utf-8")
    (DATA / "loot/hidden_boss_loot.json").write_text(json.dumps(loot, indent=2, ensure_ascii=False) + "\n",
                                                     encoding="utf-8")
    try:
        old = json.loads((DATA / "world/hidden_zones.json").read_text(encoding="utf-8"))["zones"]
    except (OSError, ValueError, KeyError):
        old = {}
    for zname, info in registry.items():
        for k, v in (old.get(zname) or {}).items():
            info.setdefault(k, v)
    doc = {"_about": ("Hidden zones (world/hidden_zones.py). Written by tools/build_hidden_content.py. "
                      "Kyle, 14 Nov 2026: 'I don't want to see as I want these to be secrets.'"),
           "zones": registry}
    (DATA / "world/hidden_zones.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n",
                                                  encoding="utf-8")
    (DATA / "creatures/hidden_sprites.json").write_text(json.dumps(sprite_rules(), indent=2, ensure_ascii=False) + "\n",
                                                        encoding="utf-8")
    # the 1-24 sky's hidden maps carry their levels themselves (the parents' builders list the older ones)
    lp = DATA / "zones/zone_levels.json"
    lv = json.loads(lp.read_text(encoding="utf-8"))
    lv["zones"].update(CAELORA_124_LEVELS)
    lv["zones"].update(WINTERSPRING_LEVELS)
    lv["zones"].update(WETLANDS_LEVELS)
    lv["zones"].update(BADLANDS_LEVELS)
    lv["zones"].update(GORGE_LEVELS)
    lv["zones"].update(STEPPES_LEVELS)
    lv["zones"].update(SEA_LEVELS)
    lv["zones"].update(DESOLACE_LEVELS)
    lv["zones"].update(UNGORO_LEVELS)
    lv["zones"].update(SILITHUS_LEVELS)
    lv["zones"].update(HOMEBREW_LEVELS)
    lp.write_text(json.dumps(lv, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_people()
    write_node_pools()
    # onto the game's one item curve, like every other item (the QA gate's rule; tools/curve_pass.py skips the
    # protected files on its own). Winterspring's hidden bosses went in under it on 4 Dec 2026 and QA refused.
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(registry)} hidden zones, {len(creatures)} creatures, {sum(len(v) for k, v in loot.items() if not k.startswith('_'))} boss items")



# ============================================================================ DARKSHORE, DUSTWALLOW, THE HEADWATERS AND THE STANDING SEA (25 Dec 2026)
# Four skull zones and two frontiers behind two of them. Placed blind (Kyle is never told where).
_NO, _TK, _SR, _OB, _LW, _BT = (19, 21), (22, 24), (40, 42), (24, 26), (39, 41), (42, 44)

ZONES["Noon"] = dict(
    kind="skull", parent="Darkshore South", levels=_NO,
    creatures={
        "Crab With a Tan": _creature("beast_large", _NO[0], False, "crab_giant_1", DMG("Pinch"), DMG("Flicks Hot Sand", 1.4, 3), BUF("Digs a Hole", armor=45)),
        "Heat Off the Stones": _creature("elemental_caster", _NO[0], False, "elemental_fire_3", DMG("Shimmer", sch="fire"), DOT("Sunburn", 0.4, sch="fire"), DEB("Too Hot to Think", intellect=-10, spirit=-10)),
        "Shadow That Shrank": _creature("beast_fast", _NO[1], False, "ls_shadow_dog", DMG("Nips Your Heels", sch="shadow"), DMG("Gets Under You", 1.5, 3, "shadow"), DEB("Trips You Up", agility=-12)),
        "Gull That Wants Your Lunch": _creature("beast_fast", _NO[1], False, "cs_stormcrest_gull", DMG("Peck", 0.95), DEB("Has Your Sandwich", strength=-12), DMG("Straight Down", 1.5, 3)),
        "The Long Lunch": _creature("beast_large", _NO[1], True, "turtle_snapping",
            DMG("Rolls Over on You"), DMG("Belly Flop", 1.7, 3), BUF("Five More Minutes", armor=80, magic_resistance=50), DEB("Yawns, and So Do You", agility=-16, intellect=-16), DMG("Snaps at a Fly", 1.2, 4)),
        "Eleven Hundred Noons": _creature("elemental_caster", _NO[1], True, "um_sun_that_came_through",
            DMG("Straight Overhead", sch="fire"), DMG("All of Them at Once", 1.8, 4, "fire"), DOT("No Shade Anywhere", 0.5, sch="fire", d=4), DEB("Squint", agility=-18), DMG("Off the Water", 1.3, 3, "fire")),
    },
    encounters=_skull_table("Noon", {"Crab With a Tan": 3, "Heat Off the Stones": 2}, {
        "Noon": {"Crab With a Tan": 3, "Heat Off the Stones": 2},
        "The Way Out of the Fog": {"Crab With a Tan": 3},
        "The Warm Shallows": {"Gull That Wants Your Lunch": 3, "Crab With a Tan": 3},
        "The Driftwood": {"Shadow That Shrank": 4, "Heat Off the Stones": 2},
        "The Hammock": {"Gull That Wants Your Lunch": 3, "The Long Lunch": 0},
        "The Last Bar": {"Heat Off the Stones": 4, "Shadow That Shrank": 2, "Eleven Hundred Noons": 0}}),
    weights={},
    loot={
        "The Long Lunch": [
            ("Sun-Warmed Buckle", "waist", "of the Defender", "You could fry an egg on it, and somebody has.", "plate", None),
            ("Boots You Haven't Got On", "feet", "of the Monkey", "They're tied together by the laces, and they're round your neck.", "leather", None),
            ("Hammock-Cord Belt", "waist", "of the Prophet", "It wants you to lie down.", "cloth", None),
            ("Napper's Greaves", "legs", "of the Bear", "They're the right shape for lying on your side.", "plate", None),
            ("Lid for Your Eyes", "head", "of the Hunt", "It's a very good hat, and it's meant to go over your face.", "mail", None),
        ],
        "Eleven Hundred Noons": [
            ("Three Years of Sun", "neck", "of the Sorcerer", "It's got every one of them in it, and it's hardly any weight.", None, None),
            ("Bright Spot on the Water", "ranged", "of the Invoker", "You can only look at it sideways.", None, "wand"),
            ("Mantle With No Shadow", "shoulder", "of the Owl", "You keep on turning round to check.", "cloth", None),
            ("Midday Edge", "main_hand", "of the Champion", "It throws a light on the ceiling when you turn it.", None, "sword_1h"),
            ("Bleached Bracers", "wrist", "of the Tiger", "They were blue once.", "leather", None),
        ],
    },
)
ZONES["The Tickle"] = dict(
    kind="frontier", frontier_type="open", parent="Noon", region="Darkshore North", levels=_TK,
    creatures={
        "Harbor Ice": _creature("elemental_bruiser", _TK[0], False, "sf_glacier_hulk", DMG("Grinds Up Against You", sch="frost"), DMG("Two Pans Come Together", 1.5, 3, "frost"), BUF("Freezes Solid", armor=60)),
        "White Bear Off the Pack": _creature("beast_large", _TK[1], False, "bear_5", DMG("Paw", 1.05), DMG("Comes Up Through the Hole", 1.6, 3), DEB("Has Your Sleeve", agility=-14)),
        "Newfoundland Wolf": _creature("beast_fast", _TK[0], False, "ps_dire_wolf", DMG("Bite"), DOT("Hangs On", 0.4, sch="physical"), BUF("One Long Howl", attack_power=16)),
        "Turr by the Thousand": _creature("beast_fast", _TK[0], False, "cv_clock_gull", DMG("Beaks", 0.95), DEB("You Can't Hear Yourself", intellect=-12, spirit=-12), DMG("Off the Cliff All Together", 1.5, 3)),
        "Woodland Caribou": _creature("beast_large", _TK[1], False, "cs_mosshorn_elk", DMG("Antlers", 1.05), DMG("Down Off the Barrens", 1.5, 3), BUF("Winter Coat", armor=55)),
        "The Berg That Grounded": _creature("elemental_bruiser", _TK[1], True, "sf_rare_kneeling_king",
            DMG("Growlers", sch="frost"), DMG("Rolls Over", 1.0, 5, "frost"), DEB("The Cold Comes Off It", agility=-20, strength=-20), DOT("Ten Thousand Years of Melt", 0.55, sch="frost", d=4), DMG("Calves", 1.9, 4, "frost")),
        "The Old Hag": _creature("undead_caster", _TK[1], True, "seacave_what_ate_the_whale",
            DMG("Sits on Your Chest", sch="shadow"), DMG("You Can't Call Out", 1.8, 4, "shadow"), DEB("Can't Move Your Arms", agility=-22, strength=-22), DOT("Three in the Morning", 0.55, sch="shadow", d=4), DMG("Leans Down Close", 1.3, 3, "shadow")),
    },
    encounters=_skull_table("The Tickle", {"Newfoundland Wolf": 3, "Woodland Caribou": 2}, {
        "The Tickle": {"Newfoundland Wolf": 3, "Woodland Caribou": 2},
        "The Landwash": {"Harbor Ice": 3, "Newfoundland Wolf": 2},
        "The Pack": {"Harbor Ice": 4, "White Bear Off the Pack": 2, "The Berg That Grounded": 0},
        "The Bird Cliffs": {"Turr by the Thousand": 5},
        "The High Barrens": {"Woodland Caribou": 4, "Newfoundland Wolf": 3},
        "Resettled": {"Newfoundland Wolf": 2, "The Old Hag": 0}}),
    weights={},
    loot={
        "The Berg That Grounded": [
            ("Bergy Bit", "ring", "of the Invoker", "It fizzes if you put it in a drink. That's air from before there were people.", None, None, "epic"),
            ("Ice-Pan Shield", "off_hand", "of the Defender", "You can see right through it, and it's blue.", None, "shield"),
            ("Sealer's Gaff", "two_hand", "of the Hunt", "It's for getting from one pan to the next one, and you want to be quick.", None, "polearm"),
            ("Frozen-Stiff Oilskins", "chest", "of the Champion", "They stand up by themselves.", "mail", None),
            ("Trigger Mitts", "hands", "of the Tiger", "There's a thumb, and there's a finger, and the rest of them can keep each other warm.", "leather", None),
        ],
        "The Old Hag": [
            ("Board With the Nails Pointing Up", "off_hand", "of the Owl", "You put it on your chest when you go to bed, and then she won't sit down.", None, "tome", "epic"),
            ("Nightgown of the Last House", "chest", "of the Prophet", "It's been ironed.", "cloth", None),
            ("Bed-Iron Cudgel", "main_hand", "of the Bear", "It was the first thing that came to hand.", None, "mace_2h"),
            ("Stockinged Feet", "feet", "of the Assassin", "They don't make a sound on the stairs.", "leather", None),
            ("Quilted Leggings", "legs", "of the Sorcerer", "There's a bit of everybody's old coat in them.", "cloth", None),
        ],
    },
)
ZONES["The Shady Rest"] = dict(
    kind="skull", parent="The Drowned Road", levels=_SR,
    creatures={
        "Guest Who Never Checked Out": _creature("undead_caster", _SR[0], False, "pl_darrowshire_ghost", DMG("Rings the Bell", sch="shadow"), DOT("Smoke in the Lungs", 0.42, sch="shadow"), DEB("Asks for Another Pillow", intellect=-18, spirit=-18)),
        "Cinder That Got Away": _creature("elemental_caster", _SR[0], False, "elemental_fire_1", DMG("Spits", sch="fire"), DOT("Catches Your Sleeve", 0.42, sch="fire"), DMG("Up the Curtains", 1.5, 3, "fire")),
        "Croc in the Cellar": _creature("beast_large", _SR[1], False, "crocolisk_2", DMG("Jaws", 1.05), DMG("Up Through the Boards", 1.6, 3), DOT("Death Roll", 0.42, sch="physical")),
        "Rafter Spider": _creature("beast_fast", _SR[1], False, "spider_4", DMG("Fangs"), DEB("Web in Your Face", agility=-18), DOT("Marsh Venom", 0.42, sch="nature")),
        "The Man in the Corner": _creature("humanoid_rogue", _SR[1], True, "pirate_captain",
            DMG("Knife Under the Table"), DMG("Puts Out the Candle", 1.8, 3), DEB("You Didn't See Me", intellect=-24, spirit=-24), DOT("Something in Your Drink", 0.5, sch="nature", d=4), DMG("Pays in Full", 1.3, 4)),
        "The Night It Burned": _creature("elemental_bruiser", _SR[1], True, "elemental_fire_4",
            DMG("Through the Kitchen", sch="fire"), DMG("The Roof Comes In", 1.9, 4, "fire"), DOT("Every Room at Once", 0.55, sch="fire", d=4), DEB("Can't See the Door", agility=-24), DMG("Up the Stairs", 1.3, 3, "fire")),
    },
    encounters=_skull_table("The Shady Rest", {"Cinder That Got Away": 2, "Croc in the Cellar": 2}, {
        "The Shady Rest": {"Cinder That Got Away": 2, "Croc in the Cellar": 2},
        "The Road In": {"Croc in the Cellar": 3},
        "The Yard": {"Cinder That Got Away": 4, "Guest Who Never Checked Out": 2, "The Night It Burned": 0},
        "The Stable Side": {"Guest Who Never Checked Out": 4, "Rafter Spider": 2},
        "The Back Path": {"Rafter Spider": 4, "Croc in the Cellar": 2},
        "The Boathouse": {"Croc in the Cellar": 2, "The Man in the Corner": 0}}),
    weights={},
    loot={
        "The Man in the Corner": [
            ("Room Key, Number Four", "neck", "of the Assassin", "It was never handed back. That's how they knew.", None, None, "epic"),
            ("Cloak-and-Collar", "back", "of the Tiger", "You can only see the eyes.", None, None),
            ("Card-Player's Cuffs", "wrist", "of the Monkey", "There's room in there for a fifth ace.", "leather", None),
            ("Table Knife", "main_hand", "of the Assassin", "It's not from this table.", None, "dagger"),
            ("Silent-Partner Spaulders", "shoulder", "of the Hunt", "", "mail", None),
        ],
        "The Night It Burned": [
            ("Last Page of the Guest Book", "off_hand", "of the Invoker", "It's scorched all round the edge, and there are nine names on it, and they've all been ticked.", None, "tome", "epic"),
            ("Bucket-Line Gauntlets", "hands", "of the Bear", "Everybody took a turn.", "plate", None),
            ("Singed Apron", "chest", "of the Prophet", "She went back in for it. She'd have been told off.", "cloth", None),
            ("Beam From the Front Room", "main_hand", "of the Champion", "It's still a bit warm.", None, "mace_2h"),
            ("Soot-Black Leggings", "legs", "of the Defender", "", "plate", None),
        ],
    },
)
ZONES["The Old Bed"] = dict(
    kind="skull", parent="The Headwaters", levels=_OB,
    creatures={
        "Stranded Trout": _creature("beast_fast", _OB[0], False, "md_blind_eel", DMG("Slap"), DMG("One Good Jump", 1.5, 3), DEB("Slippery", agility=-14)),
        "Stone That Misses It": _creature("elemental_bruiser", _OB[0], False, "golem_stone_2", DMG("Rolls at You", 1.05), BUF("Smooth All Over", armor=65), DMG("Downhill", 1.5, 3)),
        "Heron Who's Still Waiting": _creature("beast_fast", _OB[1], False, "ps_reed_heron", DMG("Stabs"), DMG("Very, Very Fast", 1.6, 3), BUF("Stands on One Leg", agility=14)),
        "Bridge Troll, Out of Work": _creature("humanoid_warrior", _OB[1], False, "ogre_1", DMG("Toll"), DMG("No Change Given", 1.5, 3), DEB("Who's That Trip-Trapping", spirit=-14, intellect=-14)),
        "The Mill That Won't Stop": _creature("elemental_bruiser", _OB[1], True, "cs_sluice_construct",
            DMG("Paddle"), DMG("Round It Comes", 1.7, 3), DOT("Under the Stone", 0.5, sch="physical", d=4), BUF("Nothing in the Hopper", armor=90), DMG("Throws a Cog", 1.3, 4)),
        "The Last Deep Pool": _creature("elemental_caster", _OB[1], True, "elemental_water",
            DMG("Cold at the Bottom", sch="frost"), DMG("It's Deeper Than It Looks", 1.8, 4, "frost"), DEB("Clings to You", agility=-18, strength=-18), DOT("Won't Let You Go Too", 0.5, sch="frost", d=4), DMG("Splash", 1.2, 3, "frost")),
    },
    encounters=_skull_table("The Old Bed", {"Stone That Misses It": 3, "Heron Who's Still Waiting": 2}, {
        "The Old Bed": {"Stone That Misses It": 3, "Heron Who's Still Waiting": 2},
        "The Stepping Stones": {"Stone That Misses It": 4},
        "Under the Bridge": {"Bridge Troll, Out of Work": 4, "Stranded Trout": 2},
        "The Oxbow Pools": {"Stranded Trout": 4, "Heron Who's Still Waiting": 3},
        "The Mill Race": {"Stone That Misses It": 3, "Bridge Troll, Out of Work": 2, "The Mill That Won't Stop": 0},
        "The Deep Bend": {"Stranded Trout": 3, "Heron Who's Still Waiting": 2, "The Last Deep Pool": 0}}),
    weights={},
    loot={
        "The Mill That Won't Stop": [
            ("Miller's Dusty Hood", "head", "of the Prophet", "You pat it, and there's a loaf's worth in there.", "cloth", None),
            ("Sluice-Gate", "off_hand", "of the Defender", "It goes up, and it goes down.", None, "shield"),
            ("Millstone on a Stick", "main_hand", "of the Bear", "It's the small one.", None, "mace_2h"),
            ("Cog-Toothed Belt", "waist", "of the Champion", "It only does up one way.", "plate", None),
            ("Race-Runner's Boots", "feet", "of the Hunt", "", "mail", None),
        ],
        "The Last Deep Pool": [
            ("Cupful of the Old River", "neck", "of the Prophet", "It tastes of when you were little.", None, None),
            ("Drowned Moonlight", "ranged", "of the Sorcerer", "It got in one night, and it couldn't find the way out.", None, "wand"),
            ("Trout-Tickler's Gloves", "hands", "of the Tiger", "You've got to be ever so patient.", "leather", None),
            ("Bend-in-the-River Bow", "ranged", "of the Hunt", "It was a willow, on the outside of the bank.", None, "bow"),
            ("Waterline Leggings", "legs", "of the Owl", "There's a mark on them, just above the knee.", "cloth", None),
        ],
    },
)
ZONES["Low Water"] = dict(
    kind="skull", parent="The Standing Sea", levels=_LW,
    creatures={
        "Crab, Carrying a Church": _creature("beast_large", _LW[0], False, "sun_wreck_crab", DMG("Pincer", 1.05), DMG("Rings the Bell at You", 1.5, 3), BUF("Goes Inside", armor=100)),
        "Something Buried, Breathing": _creature("beast_large", _LW[0], False, "fe_clam_giant" if False else "dg_eelmaster_ssorvek", DMG("Grabs an Ankle"), DEB("Up to Your Knees", agility=-18), DOT("Pulls", 0.42, sch="physical")),
        "Gull, Sixty Years Fat": _creature("beast_fast", _LW[1], False, "sk_sky_goat" if False else "cv_fever_bird", DMG("Beak"), DMG("Too Heavy to Fly", 1.6, 3), DEB("Shrieks", intellect=-18, spirit=-18)),
        "Salt That Stood Up": _creature("elemental_bruiser", _LW[1], False, "sun_spume_elemental", DMG("Rasp", sch="nature"), DOT("In the Cut", 0.42, sch="nature"), BUF("Crusts Over", armor=90)),
        "The Eel in the Bell Tower": _creature("beast_large", _LW[1], True, "eel_electric_2",
            DMG("Down the Rope", sch="nature"), DMG("Every Bell at Once", 1.8, 4, "nature"), DEB("Your Teeth Hum", agility=-24, intellect=-24), DOT("Wraps Round the Spire", 0.5, sch="physical", d=4), DMG("Out of the Louvers", 1.3, 3)),
        "What the Sea Left to Mind the Place": _creature("elemental_bruiser", _LW[1], True, "mar_deepstone_behemoth",
            DMG("Tidies You Up"), DMG("Puts You Back Where You Were", 1.9, 4), BUF("It Said It Wouldn't Be Long", armor=120, magic_resistance=70), DEB("You're Letting the Draft In", strength=-24, agility=-24), DMG("Shuts the Door", 1.3, 3)),
    },
    encounters=_skull_table("Low Water", {"Crab, Carrying a Church": 2, "Salt That Stood Up": 3}, {
        "Low Water": {"Crab, Carrying a Church": 2, "Salt That Stood Up": 3},
        "The Shelf": {"Crab, Carrying a Church": 3},
        "The Weed Beds": {"Something Buried, Breathing": 4, "Gull, Sixty Years Fat": 2},
        "Church Street": {"Crab, Carrying a Church": 3, "Gull, Sixty Years Fat": 2, "The Eel in the Bell Tower": 0},
        "The Salt Pans": {"Salt That Stood Up": 5},
        "The Trench": {"Something Buried, Breathing": 3, "Salt That Stood Up": 2, "What the Sea Left to Mind the Place": 0}}),
    weights={},
    loot={
        "The Eel in the Bell Tower": [
            ("Bell-Clapper", "main_hand", "of the Champion", "It's got a note, and everybody within a mile's got a filling that knows it.", None, "mace_1h", "epic"),
            ("Bellringer's Muffs", "head", "of the Owl", "Pardon?", "cloth", None),
            ("Eel-Leather Leggings", "legs", "of the Tiger", "They tingle.", "leather", None),
            ("Rope-Burned Gauntlets", "hands", "of the Hunt", "", "mail", None),
            ("Belfry Lead", "waist", "of the Defender", "Somebody had it off the roof.", "plate", None),
        ],
        "What the Sea Left to Mind the Place": [
            ("Front Door of the Sea", "off_hand", "of the Defender", "There's a mat in front of it, and it's soaked.", None, "shield", "epic"),
            ("Caretaker's Ring of Keys", "ring", "of the Physician", "There's one for every rock pool.", None, None),
            ("Barnacle-Studded Hauberk", "chest", "of the Hunt", "", "mail", None),
            ("Sixty-Year Broom", "two_hand", "of the Invoker", "It's had four new heads.", None, "staff"),
            ("Tidemark Boots", "feet", "of the Bear", "The line's never moved.", "plate", None),
        ],
    },
)
ZONES["The Batad Terraces"] = dict(
    kind="frontier", frontier_type="open", parent="Low Water", region="Under the Wave", levels=_BT,
    creatures={
        "Terrace Carabao": _creature("beast_large", _BT[0], False, "bayou_bull_gator" if False else "dc_gelkis_stamper" if False else "ps_woolly_rhino", DMG("Horns", 1.05), DMG("Up Out of the Mud", 1.6, 3), BUF("Caked", armor=95)),
        "Golden Apple Snail": _creature("beast_large", _BT[0], False, "cs_blight_grub", DMG("Rasps"), DOT("Eats Everything", 0.42, sch="nature"), BUF("Shuts the Lid", armor=100)),
        "Paddy Cobra": _creature("beast_fast", _BT[1], False, "serpent_1", DMG("Strike"), DOT("Spits in Your Eye", 0.45, sch="nature"), DEB("Can't See", agility=-20)),
        "Cloud Rat": _creature("beast_fast", _BT[0], False, "rat_plague_2", DMG("Teeth", 0.95), DMG("Down Out of the Mist", 1.5, 3), DEB("Has the Seed Rice", spirit=-20)),
        "Mud That Slid": _creature("elemental_bruiser", _BT[1], False, "dw_mud_horror", DMG("Slumps"), DMG("Takes the Wall With It", 1.6, 3), DEB("Buried to the Waist", agility=-22)),
        "The Amihan": _creature("elemental_caster", _BT[1], True, "sk_lightning_elemental",
            DMG("Wind Off the Ridge", sch="nature"), DMG("Flattens the Whole Crop", 1.0, 5, "nature"), DEB("Cold Rain", agility=-26, strength=-26), DOT("Nine Days of It", 0.55, sch="nature", d=4), DMG("Finds the Weak Wall", 1.9, 4, "nature")),
        "The Idaw": _creature("undead_caster", _BT[1], True, "dw_many_eyed_crow",
            DMG("Counts Your Rice", sch="shadow"), DMG("A Bad Year", 1.9, 4, "shadow"), DOT("In the Granary", 0.55, sch="shadow", d=4), DEB("Bad Omen", intellect=-26, spirit=-26), DMG("Crosses Your Path", 1.0, 5, "shadow")),
    },
    encounters=_skull_table("The Batad Terraces", {"Terrace Carabao": 2, "Golden Apple Snail": 3}, {
        "The Batad Terraces": {"Terrace Carabao": 2, "Golden Apple Snail": 3},
        "The Low Paddies": {"Golden Apple Snail": 4, "Paddy Cobra": 2},
        "The Middle Steps": {"Terrace Carabao": 3, "Paddy Cobra": 3},
        "The Broken Wall": {"Mud That Slid": 5, "The Amihan": 0},
        "The Village": {"Cloud Rat": 4},
        "The Cloud Forest": {"Cloud Rat": 4, "Paddy Cobra": 2, "The Idaw": 0}}),
    weights={},
    loot={
        "The Amihan": [
            ("Wind That Brings the Planting", "two_hand", "of the Invoker", "It comes in October, and everybody goes outside to meet it.", None, "staff", "epic"),
            ("Wall-Mender's Gauntlets", "hands", "of the Bear", "There's two thousand years of the one job in them.", "plate", None),
            ("Rain Cape of Palm Leaf", "back", "of the Prophet", "It weighs nothing, and it keeps off everything.", None, None),
            ("Barefoot Climber's Anklets", "feet", "of the Monkey", "", "leather", None),
            ("Ridge-Wind Bow", "ranged", "of the Hunt", "", None, "bow"),
        ],
        "The Idaw": [
            ("Bulul", "off_hand", "of the Physician", "He's carved out of narra. He sits in the granary, and he sees to it that there's always a bit more than there was.", None, "tome", "epic"),
            ("Harvest Knife", "main_hand", "of the Assassin", "It fits in the palm of your hand, so that the rice won't see it coming.", None, "dagger"),
            ("Red-and-White Woven Sash", "waist", "of the Owl", "There's a lizard on it, for luck.", "cloth", None),
            ("Hagabi-Wood Breastplate", "chest", "of the Defender", "It took the whole village to carry it down.", "plate", None),
            ("Omen-Feather Mantle", "shoulder", "of the Tiger", "", "leather", None),
        ],
    },
)
NPCS["hz_noon_stennis"] = dict(name="Stennis Cole", zone="Noon", race="human", gender="male", variant=36,
                               greeting="Mind where you're standing, you're in my light. No, go on, there's plenty. There's more than I know what to do with. I haven't had a cold since I got here.")
NPCS["hz_tickle_clarabel"] = dict(name="Clarabel Rideout", zone="The Tickle", race="human", gender="female", variant=58,
                                  greeting="A tickle's a bit of water with land too close on both sides. You'd laugh too, if you'd ever tried to row it. Come in by the stove, my love. There's nobody else going to.")
NPCS["hz_shady_agnetha"] = dict(name="Agnetha Lindqvist, Claims", zone="The Shady Rest", race="human", gender="female", variant=44,
                                greeting="I did fire claims for twenty-six years, in Malmo. Everybody will tell you that they know who did it. I'd rather start with where it was hottest.")
NPCS["hz_oldbed_barnaby"] = dict(name="Osbert Fenn, Bridge-Keeper", zone="The Old Bed", race="human", gender="male", variant=57,
                                 greeting="This is a very good bridge. There's nothing wrong with it at all. It used to go over something, that's all, and I've not liked to leave it by itself.")
NPCS["hz_lowwater_mairead"] = dict(name="Mairead MacInnes", zone="Low Water", race="human", gender="female", variant=49,
                                   greeting="Watch your feet on the weed. My granny used to say that there was a town out past the point, and that you could hear the bells of it at a low spring tide. We all told her that it was the drink.")
NPCS["hz_batad_lola"] = dict(name="Lola Inan Buyuccan", zone="The Batad Terraces", race="human", gender="female", variant=60,
                             greeting="Kumusta. You've come up all those steps? You'll want water. You'll want to sit. Then you'll want to help me, because I've seen your arms, and there's a wall down.")
DROPS["Shadow That Shrank"] = ("noon_shadow", "Very Small Shadow", "It's yours, or it's somebody's, at twelve o'clock. It folds.", 0.75)
DROPS["Turr by the Thousand"] = ("tickle_letter", "Page of a Letter", "It's been lining a nest. It starts, 'Dear Mother, the new house has got a tap.'", 0.75)
DROPS["Guest Who Never Checked Out"] = ("shady_token", "Luggage Tag, Scorched", "There's a room number on it, and there's a name, and somebody's drawn a small line through it.", 0.75)
DROPS["Bridge Troll, Out of Work"] = ("oldbed_toll", "Toll, Paid in Full", "It's a button, or it's a nice stone, or it's half of a biscuit.", 0.75)
DROPS["Something Buried, Breathing"] = ("lowwater_slate", "House Slate", "There's a number painted on it, and it's got a limpet on it as well.", 0.75)
DROPS["Cloud Rat"] = ("batad_seed", "Handful of Tinawon", "It's red rice, and it only comes once in a year, and it's been saved from the year before for two thousand years.", 0.75)
NODE_PARENT.update({"Noon": "darkshore_south", "The Tickle": "darkshore_north", "The Shady Rest": "drowned_road", "The Old Bed": "headwaters", "Low Water": "standing_sea", "The Batad Terraces": "under_the_wave"})
HOMEBREW_LEVELS.update({"Noon": list(_NO), "The Tickle": list(_TK), "The Shady Rest": list(_SR), "The Old Bed": list(_OB), "Low Water": list(_LW), "The Batad Terraces": list(_BT)})


def _K(t, n):
    return {"type": "kill", "target": t, "count": n}


def _F(i, n):
    return {"type": "fetch", "target": i, "count": n}


def homebrew_hidden_quests_2():
    n, t, s, o, w, b = "noon", "the_tickle", "the_shady_rest", "the_old_bed", "low_water", "the_batad_terraces"
    return [
        Q("hz_noon_shade", "A Bit of Shade", "hz_noon_stennis", n, _NO[0], [_F("noon_shadow", 5), _K("Heat Off the Stones", 5)],
          "I was in the third dory. We went out for cod, the morning that it all happened, and I lost the other two in the fog, and I rowed for the bit that was brightest. So here I am. It's twelve o'clock. It's been twelve o'clock for three years. "
          "I'd a grand time for the first of them. I've not got a watch, but my stomach says that it's time for my lunch, and I eat my lunch, and it still says it. What I'd like is a sit-down in the shade, and there isn't any. It's straight overhead, "
          "and the shadows have all shrunk up to nothing, and they've gone wild. If you could catch me a few, I could sew them together. And see to those hot things on the rocks, or I'll never get near the driftwood.",
          "They go for your heels. You've got to stamp, and then grab it while it's flat.",
          "Hold that corner. Now that's what I call an awning!\n\nOh, that's lovely. That's the first time I've been able to open both eyes at once.\n\nYou've come from Auberdine? How are they all? Is it still foggy? It was only foggy for a bit, when I left.",
          R(_NO[0], ("Patchwork Shade", "back", "of the Prophet", None, None, "Cloak (Int/Spi)"), ("Sand-Shoes", "feet", "of the Tiger", "leather", None, "Leather Boots (Agi/Crit)"), ("Cod-Splitter's Bracers", "wrist", "of the Champion", "plate", None, "Plate Bracers (Str/Sta)")), nxt="hz_noon_lunch"),
        Q("hz_noon_lunch", "The Long Lunch", "hz_noon_stennis", n, _NO[1], [_K("The Long Lunch", 1), _K("Gull That Wants Your Lunch", 5)],
          "You're not having me on, it's really been three years? I'd have said it was a fortnight. I've got to get back, Mother'll have my dinner on, she'll have had it on for three years. I'd a boat. It's over on the big bar, under those trees, with the hammock. Well, I say it's a boat. "
          "There's a turtle on it. He came up for a doze on the first day, and there's never been an afternoon, so he's never got up. I've asked him. I've pushed him with an oar. He's about as big as a chapel, and he's not a bit pleased to be woken. "
          "And I can't put a sandwich down to have a think about it, because of those gulls.",
          "He always rolls to the left, so you'll want to be on the right.",
          "He's in the water, and he's swimming! Look at the face on him, he's having the time of his life!\n\nAnd she's sound. She's as dry as a bone, but she'll take up. There's my jacket. I'd wondered where that was.\n\nNow all I need's a tide, and you don't get one of those until it's a quarter past.",
          R(_NO[1], ("Dory-Oar", "two_hand", "of the Hunt", None, "polearm", "Polearm (Agi/Int/AP)"), ("Jacket Off the Thwart", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"), ("Ring Off the Tiller", "ring", "of the Owl", None, None, "Ring (Int/Spi)")), nxt="hz_noon_quarter_past", elite=True),
        Q("hz_noon_quarter_past", "A Quarter Past", "hz_noon_stennis", n, _NO[1], [_K("Eleven Hundred Noons", 1), _K("Crab With a Tan", 4)],
          "I've been working it out, under my awning. It's the fog, isn't it? You've got three years of it out there, and nobody's had a noon in all that time. But you can't stop a noon coming. It's got to go somewhere. So they've all come here, one on top of the other, "
          "and there's no room for them to get by. That's eleven hundred noons, in a heap, and the one at the bottom wants to be one o'clock, and it can't. They're all out on the last bar. You can't look at it. "
          "I'll bet that there's an old fellow back home who's been asking after them, too. If you could break that up for me, then I'd have an afternoon. I'd nearly forgotten that you got those.",
          "You'll want to go with your hat down, and look at its feet. It'll come at you all together, so let the first one go by.",
          "Did you feel that? There's a breeze!\n\nLook at your shadow, look, it's over there! It's as long as your arm! What's that make it? That's a quarter past! It's a quarter past twelve!\n\nI'll take one of these home for Uncle Ambrose, in a jar. He'll say that he told us so. I'll be home for tea. I'm going to have *tea*.",
          R(_NO[1], ("Noon in a Jar", "off_hand", "of the Prophet", None, "tome", "Off-Hand (Int/Spi)"), ("Afternoon Blade", "main_hand", "of the Champion", None, "sword_1h", "Sword (Str/Sta)"), ("Hat for the Row Home", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)")), elite=True),
        Q("hz_tickle_wolves", "Nobody Left to Mind", "hz_tickle_clarabel", t, _TK[0], [_K("Newfoundland Wolf", 5), _K("Harbor Ice", 5)],
          "They moved us, you know. The government did it. There were ninety-one of us in this cove, and they gave every man six hundred dollars, and we put the houses on rafts, and we floated them down the bay. I was nineteen. Then I'm eighty, and I'm sitting in a chair in a home with a window that looks at a car park, and there's a bang, "
          "and I'm here. It's all come back, the cliffs and the ice and the whole of it, and there's not a soul in it but me! And there's wolves. There's been no wolves on the island since my grandfather's day, and they've come back as well. I don't mind the company, but they've had the door off the hen house. "
          "And the harbor's full of ice, and it's grinding away at the stage.",
          "If the ice opens up, then jump. Don't stand there thinking about it. That's how you tell a Come-From-Away.",
          "You'd have done well on the ice, you've got good knees.\n\nThere's a plate of toutons there. That's fried bread, with molasses. You'll eat it, and then you'll eat another one.\n\nThat was our house, there, on the end. It's a funny thing. It's got the same wallpaper.",
          R(_TK[0], ("Hen-House Hinge", "main_hand", "of the Bear", None, "mace_1h", "Mace (Str/Sta)"), ("Ice-Jumper's Boots", "feet", "of the Hunt", "mail", None, "Mail Boots (Agi/Int/AP)"), ("Molasses-Sticky Mitts", "hands", "of the Prophet", "cloth", None, "Cloth Gloves (Int/Spi/Healing)")), nxt="hz_tickle_letters"),
        Q("hz_tickle_letters", "Dear Mother", "hz_tickle_clarabel", t, _TK[0] + 1, [_F("tickle_letter", 6), _K("Woodland Caribou", 4)],
          "I wrote to my mother every week, from the new place. She wouldn't go. There were four of them who wouldn't, old ones, and they stopped on, and there was no mail boat anymore. I'd give the letters to anybody who was going up the shore. I never heard back. I thought that she was cross with me. I've thought it for sixty years. "
          "And I was up at the bird cliffs yesterday, looking for eggs, and there's a turr sitting on her nest, and it's *paper*. It's my handwriting! They got here! They got as far as the cliff, and there was nobody to carry them down. Would you get me what you can of them? You'll have to go up by the barrens, and the caribou have got young, so they're not in a mood.",
          "They'll all go up together when you get close. You put your arms over your head, and you say sorry to them.",
          "'Dear Mother, the new house has got a tap.' Listen to me. I was so pleased with that tap.\n\nShe never got one of them. Then she wasn't cross.\n\nI'm going to go up to the house, and I'm going to sit on the end of her bed, and I'm going to read them out. It's all right, I know that she's not there. I'll do it anyway.",
          R(_TK[0] + 1, ("Letter-Carrier's Satchel Strap", "waist", "of the Monkey", "leather", None, "Leather Belt (Agi/Sta)"), ("Reading Glasses on a String", "neck", "of the Owl", None, None, "Necklace (Int/Spi)"), ("Barrens-Walker's Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)")), nxt="hz_tickle_hag"),
        Q("hz_tickle_hag", "The Old Hag", "hz_tickle_clarabel", t, _TK[1], [_K("The Old Hag", 1)],
          "I read her the first two, and I dropped off in the chair, and I woke up, and I couldn't move. There was somebody on my chest. We all knew about her, when I was small. She's called the Old Hag. You'd be lying on your back, and you'd be wide awake, and she'd be sitting there, and you couldn't call out. "
          "My father used to put a board on his front with the nails sticking up. She's in Mother's room. I don't know if she's been there the whole time, or if she came in when the house was empty, but it's *my* mother's room, and I've got nineteen more letters. I'm eighty, and I've been frightened of her since I was four. I've had enough of it.",
          "If you find that you can't move, then try it with the one finger. If you can get the one finger to go, then the rest of you'll follow.",
          "She's gone right out of the house?\n\nThen I'm going to open all of the windows.\n\nDo you know what was under the bed? It's a box, and it's full of letters. They're all to me, there's one for every week. She'd nobody to give them to either.\n\nYou'll have to excuse me, my love. I've got sixty years of post.",
          R(_TK[1], ("Box From Under the Bed", "off_hand", "of the Physician", None, "tome", "Off-Hand (Int/Spi/Healing)"), ("One Finger, Then the Rest", "main_hand", "of the Tiger", None, "fist_weapon", "Fist (Str/Agi)"), ("Father's Nailed Cuffs", "wrist", "of the Defender", "plate", None, "Plate Bracers (Sta/Def)")), nxt="hz_tickle_berg", elite=True),
        Q("hz_tickle_berg", "Growler", "hz_tickle_clarabel", t, _TK[1], [_K("The Berg That Grounded", 1), _K("White Bear Off the Pack", 4)],
          "There's one more thing, and then I'll let you alone. There's a berg in the mouth of the tickle. They come down every spring from the north, they're as big as a cathedral, and they go by, and you wave. This one's grounded. It's stuck fast on the bottom, and it's got the whole harbor stopped up behind it, and there's bears coming ashore off the ice. "
          "I've been thinking. If I'm here, then I can't be the only one. There were ninety-one of us. There'll be somebody else in a chair somewhere, looking at a car park. If they came home, they'd come by the water, wouldn't they? They'd come around that point. I'd like it to be open. I'd like to have the lamp lit.",
          "When it creaks, it's thinking about rolling. You don't want to be underneath it when it's made up its mind.",
          "There she goes, she's away! Look at her, she's turning round, and she's as blue as anything!\n\nYou can see right out. I'd forgotten how far you could see.\n\nI've put the kettle on, and I've put out ninety-one cups. Well, I've put out eleven, that's all that there is. They can take it in turns.\n\n...Is that an engine? Hush a minute. Is that a boat?",
          R(_TK[1], ("Lamp in the Window", "neck", "of the Physician", None, None, "Necklace (Int/Spi/Healing)"), ("Growler-Splitter", "main_hand", "of the Bear", None, "axe_2h", "Two-Hand Axe (Str/Sta)"), ("Wharf-Watcher's Coat", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)")), elite=True),
        Q("hz_shady_tags", "Where It Was Hottest", "hz_shady_agnetha", s, _SR[0], [_F("shady_token", 6), _K("Cinder That Got Away", 5)],
          "You know the ruin, on the marsh road? It's an inn. It's called the Shady Rest, and it burned down years ago, and nobody's ever found out who did it. I must have heard ten people tell me about it in the first month. It was deserters, or it was orcs, or it was the innkeeper, for the money. Nobody had been to look at the floor. So I went to look at the floor, "
          "and I put my hand on the hearth, and I was standing here, and it was still burning! It's that night. It's always that night. I'm not a brave woman, but I'm a very thorough one. I'd like to know who was staying. There's guests out there in the yard, and they've still got their luggage tags. And there are bits of the fire running about loose, and I can't take a measurement with my skirt alight.",
          "Don't tell them that it's on fire. They know, and they'd only like somebody to do something about it.",
          "One, two, four, five, six, seven, eight, nine, and twelve. There are nine tags, and there are nine rooms. Now, that's interesting. Nobody's got number three.\n\nAnd every one of these has a line through it. That isn't soot, it's pencil. Somebody stood in the yard, and they counted them out.",
          R(_SR[0], ("Assessor's Long Coat", "back", "of the Owl", None, None, "Cloak (Int/Spi)"), ("Porter's Gauntlets", "hands", "of the Bear", "plate", None, "Plate Gloves (Str/Sta)"), ("Night-Bell Leggings", "legs", "of the Assassin", "leather", None, "Leather Legs (Agi/Hit/Crit)")), nxt="hz_shady_corner"),
        Q("hz_shady_corner", "The Man in the Corner", "hz_shady_agnetha", s, _SR[1], [_K("The Man in the Corner", 1), _K("Rafter Spider", 5)],
          "There's always a man in the corner. I've done four hundred inns, and there's always somebody who paid in cash, and had his hood up, and wouldn't give a name. And everybody says that it was him! He's down at the boathouse, and he's trying to get a boat untied, and he's been trying for years, because it's still that night for him as well. That's my number three. "
          "I'll tell you what bothers me. If I'd set fire to a building, then I'd be a long way off by now. I'd not be stood there with wet boots and a burned hand. I'd like to ask him about the hand. He won't talk to me, he's pulled a knife. You'll have to sit on him until he's calmed down. Mind the back path, there's things in the trees.",
          "He'll put the light out first. They always do, they think that it's clever.",
          "He's told me. He'd not told anybody, he thought that they'd hang him for being a spy, and he *was* a spy.\n\nHe smelled it before anybody else did. He was sitting up, you see. He was the only one who was still awake. He went up those stairs nine times. That's how he got the hand.\n\nHe'd got a pencil on him. He'd been writing a report.",
          R(_SR[1], ("Spy's Pencil", "main_hand", "of the Assassin", None, "dagger", "Dagger (Agi/Hit/Crit)"), ("Nine Trips Up the Stairs", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta)"), ("Hood, Pushed Back", "head", "of the Sorcerer", "cloth", None, "Cloth Helm (Int/SP/Crit)")), nxt="hz_shady_night", elite=True),
        Q("hz_shady_night", "The Shady Rest", "hz_shady_agnetha", s, _SR[1], [_K("The Night It Burned", 1), _K("Croc in the Cellar", 4)],
          "It was hottest in the kitchen, low down, on the left-hand side of the stove. I'd have bet my pension on it. There's a flue there, and there's a bird's nest in it. That's all that it was. It was swallows. The cook had seen them in the spring, and she'd said, 'Leave them be, they're no trouble,' and she'd used the other stove. Then it was a cold night, and it was a full house, and somebody lit it to be helpful. "
          "Nobody did it. I get one of those about every other year, and it's the hardest letter to write, because people would so much rather have a villain. I can't close the file while it's still burning. Would you put it out? It's been a very long night for them, and there's a croc coming up through the cellar as well, and that's not even a part of it.",
          "It'll go up before it comes at you. When you hear it draw, get away from the walls.",
          "Listen to that. It's just frogs.\n\nThey're all standing in the yard, in their blankets. They're looking at the sky. It's getting light. I don't think that they've seen that before.\n\nI've written it up. 'The cause was swallows, there were nine guests, and none of them were lost.' I've put his name on it too, at the bottom, where it says who raised the alarm. He's asked me if he could have a copy.",
          R(_SR[1], ("File, Closed", "off_hand", "of the Invoker", None, "tome", "Off-Hand (Int/SP)"), ("Swallow's-Nest Pendant", "neck", "of the Monkey", None, None, "Necklace (Agi/Sta)"), ("Bucket-Carrier's Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)")), elite=True),
        Q("hz_oldbed_toll", "Toll, Paid in Full", "hz_oldbed_barnaby", o, _OB[0], [_F("oldbed_toll", 6), _K("Stone That Misses It", 5)],
          "I've kept this bridge for thirty-one years. It went over the river, and the river ran down the hill, as they used to. Then there was a morning when I got up, and I put the kettle under the pump, and I looked out, and it'd gone. It'd turned around and gone up the hill, and it had left all of this. I'd never seen the bottom of it. It's got the nicest stones. "
          "I'd a fellow who lived underneath. There's a few of them now, they've come down from the other bridges, and they've got nothing to do. They've started taking the toll off *me*. They won't give it back, and they're upset, and they can't tell you why. And the stones are rolling about at night, looking for it. I know how they feel. Would you see about it? I'd not want them hurt more than you've got to.",
          "If one asks you who's going over his bridge, then you tell him that it's a very small goat. He'll like that. He's not been asked in a long time.",
          "That's my button. That's my good stone. I gave him that one on his birthday.\n\nI've had a talk with them. I've said that we'll go halves. He'll sit under it, and I'll sit on it, and if anybody ever comes along, then we'll both have a go at them.\n\nYou'll take half a biscuit? It's only been the once round.",
          R(_OB[0], ("Bridge-Keeper's Hat", "head", "of the Bear", "plate", None, "Plate Helm (Str/Sta)"), ("Good Stone", "ring", "of the Prophet", None, None, "Ring (Int/Spi)"), ("Very Small Goat's Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)")), nxt="hz_oldbed_mill"),
        Q("hz_oldbed_mill", "Nothing in the Hopper", "hz_oldbed_barnaby", o, _OB[1], [_K("The Mill That Won't Stop", 1), _K("Heron Who's Still Waiting", 4)],
          "You can hear it, can't you? It's that knocking. It's the mill, down on the race. It hasn't had any water for a year, and it hasn't got any corn, and it won't stop. It's going round and round on nothing at all, and it's shaking itself to bits. The miller went up the hill after the river, and he said that he'd be back when he'd had a word with it. "
          "I went and I stood in front of the wheel, and I told it that it could have a rest. It very nearly had my arm. Somebody's got to stop it who can hit a bit harder than I can. I'd do it kindly. There's a lot of us who've been going round on nothing. There's herons on the race as well, and they've not eaten in a year, and they'll take you for a fish.",
          "It throws things when it's going well. When it's going badly, it throws bigger things.",
          "Listen to how quiet that is. I'd forgotten that you could hear the lane from here.\n\nI've put the brake on, and I've swept it out. There was a mouse in the hopper, and she'd got six little ones, and they'd been going round with it the whole time. They can't walk straight.\n\nIf it ever comes back, she'll grind. There's nothing broken in there that I can't see to.",
          R(_OB[1], ("Miller's Brake", "main_hand", "of the Champion", None, "mace_1h", "Mace (Str/Sta)"), ("Flour-Sack Robe", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)"), ("Mouse-Nest Pauldrons", "shoulder", "of the Hunt", "mail", None, "Mail Shoulders (Agi/Int/AP)")), nxt="hz_oldbed_pool", elite=True),
        Q("hz_oldbed_pool", "The Bit That Stayed", "hz_oldbed_barnaby", o, _OB[1], [_K("The Last Deep Pool", 1), _K("Stranded Trout", 5)],
          "There's a bit of it left. I haven't told anybody. It's on the deep bend, under the willows, it's where the boys used to swim. It never went with the rest. I think that it liked it here. I go down there of an evening, and I tell it who's been over the bridge, and I've been making them up. "
          "Only it's gone bad. It's been on its own for too long, and it's got cold, and it's frightened that everybody's going to leave. It had hold of my foot on Tuesday, and it didn't want to let go. It'll drown somebody, and it'd be so sorry. If you could knock the cold out of it, and get those trout out of there, they're fighting over a puddle. I'd like it to be a nice place again. I don't need it to be a river.",
          "Don't dive in. It looks as though you could touch the bottom, and everybody who's said so was wrong.",
          "There, you can see right down. There's my other boot.\n\nIt's warm at the edges. Put your hand in. I've dug it a bit of a channel, look, only a spade wide, and it's having a look at it. It's come out about a yard. It's gone under the bridge.\n\nI'm going to go and stand on it. I'd like to be there. It's a very good bridge, you know. It goes over something.",
          R(_OB[1], ("Spade a River Followed", "two_hand", "of the Bear", None, "polearm", "Polearm (Str/Sta)"), ("Willow-Shade Mantle", "shoulder", "of the Owl", "cloth", None, "Cloth Shoulders (Int/Spi)"), ("Other Boot", "feet", "of the Tiger", "leather", None, "Leather Boots (Agi/Crit)")), elite=True),
        Q("hz_lowwater_slates", "What's the Address?", "hz_lowwater_mairead", w, _LW[0], [_F("lowwater_slate", 6), _K("Crab, Carrying a Church", 4)],
          "When the wave stood up, it had to get the water from somewhere. I'm the only one who thought of that, they were all looking at the wave. So I walked out the other way, past the point, and I kept on going, and my feet stayed dry. It's the bottom of the sea. It's been sat here with nothing on it for sixty years! And there's a street in it. "
          "She was right, my granny. There's a church, and there's a row of houses, and there's a wee shop. I want to put it all down on paper, but there's no telling which house is which. The slates have come off the doors. They've been dragged down into the sand by something that breathes, I don't care to think what. And there's crabs that have moved into the masonry.",
          "If the sand's going up and down, then go around it. If it stops, then run.",
          "That's number one, that's number two, and that's the manse. Number five's got a name on it, and it's 'MacInnes'.\n\nThat's us, we're from here. That's how she knew. She wasn't telling a story, she was telling us where the house was.\n\nI said that it was the drink. I said it at her *funeral*.",
          R(_LW[0], ("Slate Off Number Five", "off_hand", "of the Defender", None, "shield", "Shield (Sta/Def)"), ("Dry-Shod Boots", "feet", "of the Owl", "cloth", None, "Cloth Boots (Int/Spi)"), ("Sand-Walker's Girdle", "waist", "of the Champion", "plate", None, "Plate Belt (Str/Sta)")), nxt="hz_lowwater_bells"),
        Q("hz_lowwater_bells", "Granny's Bells", "hz_lowwater_mairead", w, _LW[1], [_K("The Eel in the Bell Tower", 1), _K("Gull, Sixty Years Fat", 5)],
          "She used to stand on the step on a still night, with her head on one side, and she'd say, 'There, that's them now.' None of us could hear a thing. I've been in the church, and it's got a bell. It's got six of them, and they're as green as grass. I'd like to ring them. I'd like to ring them just the once, and I'd like it to be loud. "
          "There's an eel in the tower. It's as long as the street, and it's wound around and around the inside, and when it's in a temper it sets the whole lot humming, and my hair stands on end. It must have been that. It's been that, all the time. But I'm still not giving her bells to a fish. There's gulls all over the roof, too. They've never had to go and look for their dinner, and you'd not believe the size of them.",
          "Don't touch the rope while it's cross. I did, and I could taste pennies until Sunday.",
          "Will you take the other rope? You pull, and you let it go up, and then you pull. You've got to trust it.\n\nThat was for her. They'll have heard that in Friday. They'll have heard it in *Booty Bay*.\n\nThere, that's them now, Granny.",
          R(_LW[1], ("Bell-Rope", "waist", "of the Tiger", "leather", None, "Leather Belt (Agi/Crit)"), ("Verger's Staff", "two_hand", "of the Physician", None, "staff", "Staff (Int/Spi/Healing)"), ("Ringer's Pauldrons", "shoulder", "of the Bear", "plate", None, "Plate Shoulders (Str/Sta)")), nxt="hz_lowwater_minder", elite=True),
        Q("hz_lowwater_minder", "Back in a Minute", "hz_lowwater_mairead", w, _LW[1], [_K("What the Sea Left to Mind the Place", 1), _K("Salt That Stood Up", 5)],
          "There's somebody looking after it. I'd wondered why it's so tidy. There's no wrecks, and there's no rubbish, and somebody's been sweeping the street. It's a big stone thing, in the trench at the end, and I think that the sea left it here. It'll have said, 'I'm away up to listen to a tune, and I'll be back in a minute. Don't let anybody in.' "
          "And it's been sixty years. I've tried to tell it that I live here. I showed it the slate. It picked me up, and it put me back on the beach, and it wasn't rough about it, but it's got no idea of its own strength. I want to put flowers in number five. I'd like to sit in the front room for five minutes. You'll need to get past it for me. And there's salt walking about out there as well, and it's not on anybody's side.",
          "It doesn't want to hurt you. It wants you to be somewhere else, and it's very sure about it.",
          "It's let me by. It looked at the slate for a long time, and then it went and got its broom, and it did the step.\n\nI've put them on the windowsill. They're only thrift, it's what there was. There's a chair in there, and it's made of stone now, and there's a dip in it, and I sat down, and I *fitted*.\n\nThe sea'll be back some day. I've not minded it. We've always known where the house was.",
          R(_LW[1], ("Thrift for the Windowsill", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)"), ("Doorstep of Number Five", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"), ("Sea-Minder's Leggings", "legs", "of the Hunt", "mail", None, "Mail Legs (Agi/Int/AP)")), elite=True),
        Q("hz_batad_snails", "Two Thousand Years of Walls", "hz_batad_lola", b, _BT[0], [_K("Golden Apple Snail", 6), _K("Terrace Carabao", 4)],
          "My grandmother built that piece, there. Her grandmother built the piece under it. It goes all the way down like that. People come, and they take a photograph, and they say, 'Who made it?' as though it was one man. It was everybody. You put back the stone that fell down in your own year, and that's all, and then it's two thousand years. "
          "We came here with the whole mountain. I was planting. I looked up, and there wasn't a road. The rice didn't mind. But there's snails now, the gold ones, they're as big as a pig, and they'll eat a paddy in one night. And the carabao have gone wild, and they walk through the walls. You've got two hands. I've got a bad hip. So you see how it's going to be.",
          "Walk on the wall, and never in the rice. If you step in the rice, I'll know, and I'll be so disappointed.",
          "I saw that you only stepped in it the once. It's all right, everybody does it once.\n\nYou see how the water comes down? It does the top one, and it lets go, and it does the next one. Nobody's got a pump. It goes past eleven families before it gets to me, and nobody's ever taken too much.\n\nThat's the whole secret. I've told it to a lot of people. They write it down.",
          R(_BT[0], ("Mud-to-the-Knee Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)"), ("Planting Hat", "head", "of the Prophet", "cloth", None, "Cloth Helm (Int/Spi/Healing)"), ("Snail-Pail", "off_hand", "of the Owl", None, "tome", "Off-Hand (Int/Spi)")), nxt="hz_batad_seed"),
        Q("hz_batad_seed", "Tinawon", "hz_batad_lola", b, _BT[0] + 1, [_F("batad_seed", 6), _K("Paddy Cobra", 4)],
          "It means 'once a year'. That's the rice. You've got other rice that'll give you two crops, or three, and a man came once from the government with a sack of it. It fell over in the wind. This one's ours. My mother picked the best heads out of the field with her own hand, and she hung them in the granary, and that was next year. And I did it, and I've got a granddaughter who does it. She's in Manila. She's studying to be an engineer. "
          "She was coming up for the harvest. I've kept hers back. And now the cloud rats have been in, and they've had all of it. If there's no seed, then it stops. It'd be me who let it stop. They're up in the village, under the houses. There's cobras on the steps, and you'll want to clap your hands as you go.",
          "Six handfuls is enough. You could plant a mountain with six handfuls, if you'd got the time.",
          "Have a smell of that. That's what it's meant to smell like.\n\nI'll put this one by for Lea. I know that there's no road. But I didn't know that there'd be a mountain here either, and there is.\n\nYou take a bit. Go on, put it in your pocket. That way it's in two places. That's what my mother would've done.",
          R(_BT[0] + 1, ("Granary Ladder", "two_hand", "of the Hunt", None, "polearm", "Polearm (Agi/Int/AP)"), ("Pocketful of Next Year", "ring", "of the Physician", None, None, "Ring (Int/Spi/Healing)"), ("Rat-Catcher's Gloves", "hands", "of the Assassin", "leather", None, "Leather Gloves (Agi/Hit/Crit)")), nxt="hz_batad_wall"),
        Q("hz_batad_wall", "The Wall That Fell", "hz_batad_lola", b, _BT[1], [_K("The Amihan", 1), _K("Mud That Slid", 5)],
          "The amihan's the wind from the northeast. It brings the cool, and it's the time for planting, and we're glad of it. But it's come down here into the wrong place, the same as us, and it can't find the sea, and it can't find Luzon. So it goes around and around on the ridge. It's brought down the big wall, on the east side. That's nineteen terraces, and it's all gone in one go, and it's mud now. The mud gets up and walks about. "
          "I can put a wall back. I've put back forty walls. I can't do it in that. Somebody'll have to go up there and make it be quiet for a minute. Don't kill it, you can't kill a wind. You only have to make it listen.",
          "It'll go for whatever's weakest. So stand close together, and don't leave a gap.",
          "It's dropped right down. That's the right wind now, that's just how it ought to feel. It's got the wet in it, and a bit of the pines.\n\nI've told it which way is out. It'll be back in October. They're always back.\n\nCome on, you take that end. We'll only do the bottom row today, and tomorrow we'll do another one. You'll be surprised.",
          R(_BT[1], ("Stone in Your Own Year", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"), ("Wall-Walker's Sandals", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)"), ("Pine-Ridge Robe", "chest", "of the Sorcerer", "cloth", None, "Cloth Chest (Int/SP/Crit)")), nxt="hz_batad_omen", elite=True),
        Q("hz_batad_omen", "The Bird on the Roof", "hz_batad_lola", b, _BT[1], [_K("The Idaw", 1)],
          "There's one more. I didn't want to say it, because you don't, it's bad luck. There's a bird in the cloud forest, and it's called the idaw. If it calls on your left, then you go home, and you don't do anything that day. It's only a bird. It's a small one. It's never been wrong. This one isn't small. It got in with the rest of us, and it's been sitting up there and it's been calling on *everybody's* left, for three years. "
          "So nobody's planted. There were eleven families on this mountain when it came down here, and they're all in their houses with the door shut, waiting for a good day. I'm too old to wait. I've been planting anyway, and I've been telling them that I'm deaf. You go and see to it. I'll beat the gong when it's done.",
          "It's going to tell you something bad about yourself. You just say, 'Yes, I know,' and you keep on walking.",
          "Did you hear that? That's my gong. Did you hear that one? That's Apo Dulnuan's! That's across the valley, that's his gong! And that's another one!\n\nThey're coming out. Look at them, they've all got their hats on.\n\nThat's eleven families. We'll have that wall up by Friday. You'll stay and eat. It's chicken, it's pinikpikan, and don't ask how it's made. And there's rice. There's always a bit more than there was.",
          R(_BT[1], ("Gong of Eleven Houses", "off_hand", "of the Defender", None, "shield", "Shield (Str/Sta)"), ("Yes, I Know", "neck", "of the Assassin", None, None, "Necklace (Agi/Hit/Crit)"), ("Good-Day Spaulders", "shoulder", "of the Hunt", "mail", None, "Mail Shoulders (Agi/Int/AP)")), elite=True),
    ]


# ============================================================================ THE UNDELIVERED, THE LOW SKY AND THE SLACK TIDE (26 Dec 2026)
# Three skull zones, and all three are real places that came down with the Integration: the Burren, Son Doong and the Lencois Maranhenses.
_TL, _GR, _WS = (28, 30), (47, 49), (44, 46)

ZONES["The Turlough"] = dict(
    kind="skull", parent="The Undelivered", levels=_TL,
    creatures={
        "Pavement Goat": _creature("beast_large", _TL[0], False, "er_ringgoat", DMG("Butts"), DMG("Down Off the Ledge", 1.5, 3), BUF("Plants Its Feet", armor=50)),
        "Loose Clint": _creature("elemental_bruiser", _TL[0], False, "golem_stone_2", DMG("Rocks Underfoot"), DMG("Tips Over on You", 1.5, 3), BUF("Limestone", armor=65)),
        "Hooded Crow of the Burren": _creature("beast_fast", _TL[0], False, "dw_many_eyed_crow", DMG("Goes for the Eyes", 0.95), DOT("Picks at It", 0.4, sch="physical"), DEB("Mobs You", agility=-12)),
        "Winter Water": _creature("elemental_caster", _TL[1], False, "elemental_water", DMG("Comes Up Through the Grass", sch="frost"), DEB("Cold to the Bone", strength=-14, agility=-14), DMG("Fills the Hollow", 1.5, 3, "frost")),
        "The Glas Gaibhnenn": _creature("beast_large", _TL[1], True, "ps_steppe_bison",
            DMG("Horns"), DMG("Runs You Down", 1.8, 3), BUF("Seven Sons' Watch", armor=80, magic_resistance=50), DEB("Bellow", attack_power=-30, strength=-16), DMG("Hooves in the Rock", 1.3, 4)),
        "The Lake, Coming Back": _creature("elemental_caster", _TL[1], True, "um_mother_undertow",
            DMG("Up From the Swallow Hole", sch="frost"), DMG("Forty Fields Under", 1.8, 4, "frost"), DOT("In Over Your Boots", 0.5, sch="frost", d=4), DEB("The Pull of It", agility=-18, strength=-18), DMG("Rises Another Foot", 1.3, 3, "frost")),
    },
    encounters=_skull_table("The Turlough", {"Pavement Goat": 3, "Loose Clint": 3}, {
        "The Turlough": {"Pavement Goat": 3, "Loose Clint": 3},
        "The Green Road": {"Pavement Goat": 4, "Hooded Crow of the Burren": 2},
        "The Dry Lake": {"Winter Water": 4, "The Lake, Coming Back": 0},
        "The Hazel Wood": {"Hooded Crow of the Burren": 4},
        "The Winter Road": {"Pavement Goat": 3, "Hooded Crow of the Burren": 2},
        "The Portal Tomb": {"Loose Clint": 4, "The Glas Gaibhnenn": 0}}),
    weights={},
    loot={
        "The Glas Gaibhnenn": [
            ("Sieve That Never Filled", "off_hand", "of the Defender", "They told her that she'd fill any vessel she was milked into, and then a woman brought this one.", None, "shield"),
            ("Grey Cow's Halter", "neck", "of the Bear", "It's plaited out of rushes, and it hasn't worn anywhere.", None, None, "epic"),
            ("Drover's Winter Coat", "chest", "of the Hunt", "The rest of Ireland brings the cattle down in the autumn. In Clare they walk them up the hill.", "mail", None),
            ("Seven Sons' Treads", "feet", "of the Champion", "They wore out seven sets of iron shoes in walking after her, one son to each day.", "plate", None),
            ("Horn of the Glas", "main_hand", "of the Tiger", "She shed it on the pavement, and there's still a hollow there that's the shape of it.", None, "dagger"),
        ],
        "The Lake, Coming Back": [
            ("Gentian-Blue Mantle", "shoulder", "of the Prophet", "The flower's that same blue, and it's no bigger than your fingernail.", "cloth", None),
            ("Boat Rope, Tied High", "waist", "of the Monkey", "The knot's eleven feet up the post, and in January that's just about right.", "leather", None),
            ("Swallow-Hole Stave", "two_hand", "of the Invoker", "If you put your ear against the end of it, you can hear the water going away.", None, "staff"),
            ("Ring of the Black Tidemark", "ring", "of the Owl", "There's a moss that only grows as high as the lake does.", None, None),
            ("Turlough-Fisher's Gauntlets", "hands", "of the Defender", "You can fish the field in the winter, and you can mow it in the summer.", "plate", None),
        ],
    },
)
ZONES["The Garden Under the Roof"] = dict(
    kind="skull", parent="The Dark Quarter", levels=_GR,
    creatures={
        "Roof Swiftlet": _creature("beast_fast", _GR[0], False, "dw_fused_bat", DMG("Wing", 0.95), DEB("Clicks in the Dark", intellect=-14, spirit=-14), DMG("All of the Colony", 1.5, 3)),
        "Cave Centipede": _creature("vermin_sneaky", _GR[0], False, "cs_gnawer_root_borer", DMG("Bites"), DOT("Venom in the Wrist", 0.45, sch="magic"), DMG("Drops Off the Wall", 1.5, 3)),
        "Macaque From the Doline": _creature("beast_fast", _GR[0], False, "cs_goldback_ape", DMG("Scratches"), DEB("Has Your Pack Open", strength=-14), DMG("Throws a Rock", 1.4, 3)),
        "Pale River Eel": _creature("beast_fast", _GR[1], False, "md_blind_eel", DMG("Bites"), DMG("Shock", 1.5, 3, "nature"), DEB("Slick With It", agility=-16)),
        "Rockfall That's Settling": _creature("elemental_bruiser", _GR[1], False, "golem_stone_3", DMG("Slides"), DMG("Another Piece Comes Down", 1.6, 3), BUF("Finds Its Level", armor=70)),
        "The Cloud in the Cave": _creature("elemental_caster", _GR[1], True, "sk_hollow_storm",
            DMG("Rolls Down the Passage", sch="nature"), DMG("Breaks Against the Roof", 1.8, 4, "nature"), DEB("You Can't See Your Feet", agility=-20, intellect=-20), DOT("Wet Through", 0.5, sch="nature", d=4), DMG("The Mountain Breathes Out", 1.3, 3, "nature")),
        "The Wall at the End": _creature("elemental_bruiser", _GR[1], True, "hz_mar_boss_weeping_stone",
            DMG("Flowstone"), DMG("Three Hundred Feet of It", 1.9, 4), BUF("Another Skin of Lime", armor=95, magic_resistance=60), DEB("Mud to the Waist", agility=-22), DMG("Leans Out Over You", 1.3, 3)),
    },
    encounters=_skull_table("The Garden Under the Roof", {"Roof Swiftlet": 3, "Cave Centipede": 3}, {
        "The Garden Under the Roof": {"Roof Swiftlet": 3, "Cave Centipede": 3},
        "The Way Down": {"Rockfall That's Settling": 3, "Roof Swiftlet": 3},
        "The River Bend": {"Pale River Eel": 4, "Cave Centipede": 2},
        "The First Garden": {"Macaque From the Doline": 5, "The Cloud in the Cave": 0},
        "The Long Dark": {"Cave Centipede": 4, "Pale River Eel": 2},
        "The White Wall": {"Rockfall That's Settling": 4, "The Wall at the End": 0}}),
    weights={},
    loot={
        "The Cloud in the Cave": [
            ("Hood of the Second Weather", "head", "of the Prophet", "It was a dry day outside, and it was raining in here.", "cloth", None),
            ("Swiftlet's-Nest Clasp", "neck", "of the Physician", "People climb a hundred feet of bamboo for one of these, and then they make soup out of it.", None, None, "epic"),
            ("Cloud-Wet Leggings", "legs", "of the Tiger", "They haven't been dry since the day that they were made.", "leather", None),
            ("Shaft of Noon Light", "main_hand", "of the Sorcerer", "The sun gets in for about an hour, and it moves across the floor like somebody looking for something.", None, "sword_1h"),
            ("Mistwalker's Shoulders", "shoulder", "of the Hunt", "You hear the river well before you see it.", "mail", None),
        ],
        "The Wall at the End": [
            ("Flowstone Bulwark", "off_hand", "of the Defender", "It grew at about the thickness of a coin in every hundred years.", None, "shield"),
            ("Climber's Last Bolt", "main_hand", "of the Champion", "It's got a scrap of tape on it, with a date. Everything below it had been climbed, and nothing above it had.", None, "mace_1h"),
            ("Cave-Pearl Ring", "ring", "of the Owl", "Water dripped on a grain of sand for a very long time, and it kept on turning over.", None, None),
            ("Breastplate of the Hand of Dog", "chest", "of the Bear", "It's named after a rock down there that somebody thought looked like a paw, and it does.", "plate", None),
            ("Head-Torch Wrappings", "wrist", "of the Invoker", "There was a spare set of batteries sewn into the lining, and somebody had needed them.", "cloth", None),
        ],
    },
)
ZONES["The Wet Season"] = dict(
    kind="skull", parent="The Slack Tide", levels=_WS,
    creatures={
        "Trap-Jaw of the Lagoon": _creature("beast_fast", _WS[0], False, "abyss_gulper_eel", DMG("Bites", 1.05), DMG("Out of the Shallows", 1.6, 3), DOT("Holds On and Rolls", 0.4, sch="physical")),
        "Slider From the Mud": _creature("beast_large", _WS[0], False, "swamp_snapping_turtle", DMG("Snaps"), BUF("Pulls Its Head In", armor=70), DMG("Walks Over You", 1.4, 3)),
        "Caracara on the Ridge": _creature("beast_fast", _WS[0], False, "vulture_2", DMG("Talons", 0.95), DEB("Kicks Sand Up", agility=-14, intellect=-10), DMG("Down the Lee Side", 1.5, 3)),
        "Walking Dune": _creature("elemental_bruiser", _WS[1], False, "um_sand_held_knight", DMG("Leans on You"), DMG("The Crest Lets Go", 1.6, 3), BUF("Half a Mile of Sand", armor=65)),
        "Dry Wind": _creature("elemental_caster", _WS[1], False, "elemental_air_2", DMG("Grit", sch="nature"), DOT("Takes the Water Out of You", 0.45, sch="nature"), DEB("Squinting", agility=-14)),
        "The Bull With the Star": _creature("beast_large", _WS[1], True, "ls_shadow_kodo",
            DMG("Horns"), DMG("Out of the Foam at a Run", 1.9, 3), BUF("Friday, and a Full Moon", attack_power=34, armor=60), DEB("It Looks at You", strength=-20, agility=-20), DMG("Turns, and Comes Again", 1.3, 4)),
        "The Dry Half of the Year": _creature("elemental_caster", _WS[1], True, "elemental_fire_4",
            DMG("Straight Down", sch="fire"), DMG("The Whole Lagoon Gone", 1.8, 4, "fire"), DOT("Cracked Mud", 0.5, sch="fire", d=4), DEB("Your Mouth's Full of Sand", intellect=-20, spirit=-20), DMG("July to December", 1.3, 3, "fire")),
    },
    encounters=_skull_table("The Wet Season", {"Caracara on the Ridge": 3, "Walking Dune": 3}, {
        "The Wet Season": {"Caracara on the Ridge": 3, "Walking Dune": 3},
        "The First Sheets": {"Slider From the Mud": 3, "Caracara on the Ridge": 3},
        "The Blue Lagoon": {"Trap-Jaw of the Lagoon": 5, "Slider From the Mud": 2},
        "The Leaning Dunes": {"Walking Dune": 4, "Trap-Jaw of the Lagoon": 2},
        "The Buried Cashews": {"Caracara on the Ridge": 4, "The Bull With the Star": 0},
        "The Windward End": {"Dry Wind": 4, "Walking Dune": 2, "The Dry Half of the Year": 0}}),
    weights={},
    loot={
        "The Bull With the Star": [
            ("Star From Its Forehead", "ring", "of the Champion", "It came off in your hand, and the sand shook, and then it seemed to think better of it.", None, None, "epic"),
            ("Black-Hide Jerkin", "chest", "of the Tiger", "There's sea salt all through the hair.", "leather", None),
            ("Horns of the Enchanted Isle", "head", "of the Bear", "On the right sort of night you can see a palace in the dunes behind him.", "plate", None),
            ("Moonlit Girdle", "waist", "of the Prophet", "It's only silver for the three nights.", "cloth", None),
            ("King Sebastian's Longsword", "two_hand", "of the Bear", "He rode into a battle in Morocco four hundred years ago, and nobody found him, and plenty of people have kept looking.", None, "sword_2h"),
        ],
        "The Dry Half of the Year": [
            ("Cracked-Mud Visage", "head", "of the Sorcerer", "The fish go down into it before it sets, and they wait.", "cloth", None),
            ("Sun-Split Paddle", "two_hand", "of the Hunt", "It's no good for a boat until February.", None, "polearm"),
            ("Dune-Line Greaves", "legs", "of the Hunt", "The wind's combed them all the one way.", "mail", None),
            ("Cashew-Wood Rod", "ranged", "of the Invoker", "The tree was buried to its top branches, and it had flowers on them.", None, "wand"),
            ("Last of the Lagoon", "neck", "of the Owl", "There's about a spoonful left, and it's still that blue.", None, None),
        ],
    },
)
NPCS["hz_turlough_nora"] = dict(name="Nuala Considine", zone="The Turlough", race="human", gender="female", variant=63,
                                greeting="Mind where you put your feet, there's an orchid by your left one. That's it. Now, you've come from the post, have you? You've got the look of somebody who's been reading other people's letters.")
NPCS["hz_garden_khanh"] = dict(name="Tran Van Duc", zone="The Garden Under the Roof", race="human", gender="male", variant=33,
                               greeting="Stay on the rope, please. It's a long way down on that side. I dropped a cooking pot there in our first year, and I counted to six.")
NPCS["hz_wetseason_raimundo"] = dict(name="Raimundo Garces", zone="The Wet Season", race="human", gender="male", variant=41,
                                     greeting="Oi, friend. Take your shoes off, you won't want them. The sand doesn't get hot here, it's too white for it.")
DROPS["Hooded Crow of the Burren"] = ("turlough_seed", "Twist of Gentian Seed", "It's in a bit of folded paper, and there's a grid number on it, and a date.", 0.75)
DROPS["Macaque From the Doline"] = ("garden_kit", "Piece of the Expedition's Kit", "It's a carabiner, or it's a spoon, or it's half of a very good map.", 0.75)
DROPS["Slider From the Mud"] = ("wetseason_float", "Net Float", "It's cork, and it's got an 'R' burned into it.", 0.75)
NODE_PARENT.update({"The Turlough": "undelivered", "The Garden Under the Roof": "dark_quarter", "The Wet Season": "slack_tide"})
HOMEBREW_LEVELS.update({"The Turlough": list(_TL), "The Garden Under the Roof": list(_GR), "The Wet Season": list(_WS)})


def homebrew_hidden_quests_3():
    t, g, w = "the_turlough", "the_garden_under_the_roof", "the_wet_season"
    return [
        Q("hz_turlough_seed", "Forty Years of Squares", "hz_turlough_nora", t, _TL[0], [_F("turlough_seed", 6), _K("Pavement Goat", 5)],
          "I'm a botanist, or I was. I had a grant for three summers, and I stopped for forty. You mark out a square of this pavement with string, and you get down on your knees, and you count what's in it. There are flowers here from the Arctic, and there are flowers from Spain, and they're growing in the same crack. "
          "Nobody's ever fully explained it. We all came down together, the stone and the string and myself, and the first thing I did was count my squares, and they were all there. But I'd put my seed by, in papers, and the crows have had the lot. They've got a taste for the string as well. And the goats have found that the best grass is inside the squares, so I've lost six of those since Sunday.",
          "The crows are up in the hazel, on the west side. They'll come at your face, so I'd wear a hat.",
          "That's my writing. 'Square nineteen, the spring gentian, May.' I was thirty-one when I folded that.\n\nIf we'd lost these, then I'd have had to trust that they'd come up by themselves. I expect that they would. They've been doing it for ten thousand years, and nobody was counting.\n\nI'd still sooner have the seed.",
          R(_TL[0], ("String-Marker's Gloves", "hands", "of the Prophet", "cloth", None, "Cloth Gloves (Int/Spi/Healing)"), ("Botanist's Hand Lens", "neck", "of the Owl", None, None, "Necklace (Int/Spi)"), ("Goat-Track Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)")), nxt="hz_turlough_cow"),
        Q("hz_turlough_cow", "The Seventh Son", "hz_turlough_nora", t, _TL[1], [_K("The Glas Gaibhnenn", 1), _K("Loose Clint", 5)],
          "There's a story in this parish about a grey cow. She belonged to a smith who lived up on the hill, and she'd fill any bucket that you put under her. He had seven sons, and it took one of them to mind her on each day of the week, because she'd walk so far. You'll see hollows in the rock, and people used to tell you that they were her footprints. I told them that it was rainwater. I've published on it. "
          "Well, she's up at the old tomb. She's as tall as my cottage, and she's walking in circles around it, and she's making hollows. There's nobody left to mind her, and she's got very wild. She's shaken the pavement loose, and some of it's following her about. I can't have her in the squares. I'd ask one of the sons, but I believe that they're all dead.",
          "She turns to the left. It's a thing that you notice when you've watched her for a week.",
          "She went down on the grass, and she had a drink, and then she lay down? She'll be tired. She's been walking since before there was a parish.\n\nI went and I measured one of the hollows. It isn't rainwater. I'll have to write to the journal, if there's still a journal.\n\nI've told her that I'll do the Sundays.",
          R(_TL[1], ("Smith's Seventh Hammer", "main_hand", "of the Champion", None, "mace_1h", "Mace (Str/Sta)"), ("Tomb-Slab Pauldrons", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def)"), ("Cow-Minder's Cloak", "back", "of the Hunt", None, None, "Cloak (Agi/Int/AP)")), nxt="hz_turlough_lake", elite=True),
        Q("hz_turlough_lake", "Where the Lake Goes", "hz_turlough_nora", t, _TL[1], [_K("The Lake, Coming Back", 1), _K("Winter Water", 5)],
          "You'll have seen a boat tied up in a field. That's a turlough. It means a dry lake. All the summer it's grass, and you could play hurling on it. Then there's a wet week in October, and the water comes up out of a hole in the middle, and by the morning you've got swans. In the spring it goes back down again, and it doesn't leave by any stream, because there isn't one. There's only the hole. "
          "It's been dry since we landed. I'd thought that the water had been left behind at home. But I was down there last night, and I could hear it underneath, and it's angry, and it isn't going to stop at the tidemark. It's been shut down there for years, and it'll come up all at once and it'll have my cottage. If you met it at the hole and took the temper out of it, I think that it'd rise as it ought to.",
          "The grass goes dark first, and then it's round your ankles. Keep moving, and don't let it get behind you.",
          "Come here to the door. Do you see that line of moss on the wall? It's black, and it's dead level. It grows as high as the lake comes in a good year, and no higher.\n\nIt's stopped right on it. That's to the inch.\n\nAnd would you look at that. There are two swans on it already. I'd love to know where they were waiting.",
          R(_TL[1], ("Oar for a Hayfield", "two_hand", "of the Tiger", None, "staff", "Staff (Str/Agi)"), ("Black-Moss Robe", "chest", "of the Sorcerer", "cloth", None, "Cloth Chest (Int/SP/Crit)"), ("Swan-Down Bracers", "wrist", "of the Hunt", "mail", None, "Mail Bracers (Agi/Int/AP)")), elite=True),
        Q("hz_garden_kit", "Everything We Carried", "hz_garden_khanh", g, _GR[0], [_F("garden_kit", 6), _K("Cave Centipede", 5)],
          "I was a porter. There were thirty of us, and we carried for the people with the cameras. It's two days through the forest, and then you go down on a rope, and then you walk for as long as you like. You could put a street in here, with the buildings on it. The roof's come down in two places, and the sun gets in, and there's a forest on each heap. "
          "On the last night we'd camped on the sand, and there was a noise, and in the morning the way out went somewhere else. The others have gone up to your side. I stopped, because somebody's got to keep the rope. The monkeys used to stay in the trees, and now they come down and they take our things. I'd signed for all of it. There's centipedes in the sleeping bags, too, and I'm not a man who screams, but I did.",
          "Shake out your boots. I'll say that to you every morning, and one morning you'll be glad.",
          "That's the stove. That's the lid of the pot, but it isn't the pot. That's Mr. Huy's spoon, he's had that since he was in the army.\n\nI'll write it all down in the book, and I'll put 'returned'. The company won't be asking. But I signed for it.\n\nSit down, there's coffee. We carried the coffee as well, and the monkeys didn't want it.",
          R(_GR[0], ("Porter's Head-Strap", "head", "of the Bear", "plate", None, "Plate Helm (Str/Sta)"), ("Rope-Keeper's Gloves", "hands", "of the Tiger", "leather", None, "Leather Gloves (Agi/Crit)"), ("Mr. Huy's Spoon", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)")), nxt="hz_garden_river"),
        Q("hz_garden_river", "When the Water's Up", "hz_garden_khanh", g, _GR[0] + 1, [_K("Pale River Eel", 6), _K("Rockfall That's Settling", 4)],
          "There's two seasons in here. In the dry one you can wade it, and you hold on to the person in front. In the wet one it comes up ninety meters, and it fills the passage, and there's a lake where we're sitting. You can see the mud on the walls, up there, higher than a church. We always left in August. "
          "I can't tell you what month we're in. It's been rising by about a hand each day. I want to put a line across at the bend, so that somebody could get over in the dark if they had to. But there's eels in it that haven't got any eyes, and they'll give you a kick like a horse. And the rockfall by the entrance hasn't finished falling. You put a peg into it, and it gets up.",
          "They can't see you, but they can feel you put your foot in. So put it in slowly.",
          "The line's across, and it's tight. I went over and I came back, and I had a full pot on my back, and I didn't spill it.\n\nMy wife used to ask me what it was like, and I'd say that it was dark, and that it was heavy. She'd say, 'Duc, they came from the other side of the world to look at it.' So one year I took her in.\n\nShe didn't say anything for an hour. Then she said that I ought to have told her.",
          R(_GR[0] + 1, ("Line Across the Bend", "waist", "of the Hunt", "mail", None, "Mail Belt (Agi/Int/AP)"), ("Eel-Proof Waders", "legs", "of the Defender", "plate", None, "Plate Legs (Sta/Def)"), ("Carbide Lamp", "off_hand", "of the Sorcerer", None, "tome", "Off-Hand (Int/SP/Crit)")), nxt="hz_garden_cloud"),
        Q("hz_garden_cloud", "Its Own Weather", "hz_garden_khanh", g, _GR[1], [_K("The Cloud in the Cave", 1), _K("Roof Swiftlet", 5)],
          "The cave's so big that it makes its own clouds. The warm air comes in at the garden, and it meets the cold air from the river, and there's a fog. It would come through the camp at about four in the afternoon, and it'd be gone for supper. The scientists put little machines out to measure it. It was a nice cloud. "
          "It hasn't gone home for a long time now. It sits on the garden, and it's got thunder in it, and the trees aren't getting any sun. You only get an hour of it in the day down here. They've grown to a hundred feet on an hour a day, and it's taken that off them. They're dropping their leaves. I walked under them when I was twenty-six, and I'd be sorry if it was me who let them go.",
          "You'll lose sight of each other, so talk the whole time. It doesn't matter what you say.",
          "Wait there a minute, it's nearly the time.\n\nDo you see it, there, on the ferns? It comes down from that corner, and it goes across, and it finishes on that big one with the split trunk.\n\nThe photographers used to run up and down and shout at each other. I'd put my pack down, and I'd stand in it. It's the only place in the whole cave where you can feel warm.",
          R(_GR[1], ("Hour of Sun", "ring", "of the Physician", None, None, "Ring (Int/Spi/Healing)"), ("Doline-Climber's Mail", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"), ("Fern-Shade Cowl", "head", "of the Tiger", "leather", None, "Leather Helm (Agi/Crit)")), nxt="hz_garden_wall", elite=True),
        Q("hz_garden_wall", "The Wall at the End", "hz_garden_khanh", g, _GR[1], [_K("The Wall at the End", 1)],
          "At the far end there's a wall. It's white, and it's wet, and it's as tall as a building with thirty floors. The first people who found it sat down in the mud and they ate their lunch, and they went home. It took them another year to come back with enough bolts. When they got to the top of it they found a hole, and they put their heads out, and it was the jungle, and it was night. "
          "That's the other way out. If the river comes up, then nobody's going to leave by my rope, and we'll have to go over the wall. I went down to look at the bolts, and they're all there, and so is the ladder. But the wall's moved. It's come forty paces nearer to the camp, and it turned around to look at me. I'm a porter. I can carry a boat on my back, but I can't carry you past that.",
          "It's slow on its feet. It's been standing still for three million years, and it's out of practice.",
          "It's gone back to where it was, and it's holding the ladder up for us. I'd call that decent of it.\n\nI climbed it. I'd carried those bolts in, you know, and the ladder, and all the rope, and there was never a turn for the porters. So today I had my turn. I put my head out.\n\nIt isn't Vietnam. I knew that it wouldn't be. It smelled a little bit like it, though, and there were frogs.",
          R(_GR[1], ("Ladder-Bolt Maul", "two_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"), ("White-Wall Vestment", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)"), ("Porter's Turn", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta)")), elite=True),
        Q("hz_wetseason_nets", "Between One Rain and the Next", "hz_wetseason_raimundo", w, _WS[0], [_F("wetseason_float", 6), _K("Caracara on the Ridge", 5)],
          "For half of the year I've got a house by the sea, and I'm a fisherman there. Then the rain comes, and it fills up all of the hollows, and there are a thousand lagoons where there was nothing at all, and there are fish in them. I don't know where they come from. My father said that they sleep in the mud. My daughter's a teacher, and she says that the birds bring the eggs in on their feet. "
          "So we walk in with the nets, and we build a hut out of palm, and we stay until it's dry. I was in my hut when it all went over. I had my nets out in the near lagoon, and the turtles have gone off with them, floats and all. They're wearing them. And the caracaras have worked out that a man who's on his own can only look one way at a time.",
          "Look at the ridge line before you go over. If there's one bird sitting up there, then there are four on the other side.",
          "Six of them, that's enough to hold up one net. One net's enough for me.\n\nI cooked some with coconut, and with a bit of lime. You'll find that there's sand in it. There's sand in everything. I found some in my ear, and I haven't been home for years.\n\nIt's peaceful, isn't it? My daughter says that you can see it from the moon.",
          R(_WS[0], ("Cork-Float Collar", "neck", "of the Monkey", None, None, "Necklace (Agi/Sta)"), ("Net-Mender's Bracers", "wrist", "of the Prophet", "cloth", None, "Cloth Bracers (Int/Spi/Healing)"), ("Lagoon-Walker's Greaves", "legs", "of the Champion", "plate", None, "Plate Legs (Str/Sta)")), nxt="hz_wetseason_dry"),
        Q("hz_wetseason_dry", "The Other Half of the Year", "hz_wetseason_raimundo", w, _WS[1], [_K("The Dry Half of the Year", 1), _K("Dry Wind", 5)],
          "I used to have a mark on a stick, to show me when to pack up. The water goes down by a finger, and then by two fingers, and you've got about three weeks. It's stayed on the top mark since I've been here. It's been the wet season for years, and I'd got used to that. A man could be happy. "
          "This morning it was down by a hand. I walked up to the windward end, and that's where it is, the dry season. It's come to look for us. I'd say that it's every dry season that we didn't have, and they're all in the one place, and it's drinking the lagoons one at a time. I'm not against it. The sand needs its turn. But the fish have got to have time to go down into the mud, and they can't do that in an afternoon.",
          "Go in the evening, and carry your water, and don't stop in the hollows. It'll be hotter down there than up on the top.",
          "There, it's stopped at the third mark. I'll give it another finger by Sunday.\n\nThat's how it should be. I've been standing here and watching the little ones go down, and they put their noses in, and they wriggle, and then there's only a bubble.\n\nI ought to have been missing it, shouldn't I? You can't look forward to the rain if it's already here.",
          R(_WS[1], ("Raimundo's Marked Stick", "two_hand", "of the Physician", None, "staff", "Staff (Int/Spi/Healing)"), ("Dry-Season Hood", "head", "of the Hunt", "mail", None, "Mail Helm (Agi/Int/AP)"), ("Windward Mantle", "shoulder", "of the Tiger", "leather", None, "Leather Shoulders (Agi/Crit)")), nxt="hz_wetseason_bull", elite=True),
        Q("hz_wetseason_bull", "A King Under the Sand", "hz_wetseason_raimundo", w, _WS[1], [_K("The Bull With the Star", 1), _K("Walking Dune", 4)],
          "I'll tell you a thing that we don't tell to visitors. There was a king of Portugal, and he was called Sebastian, and he was twenty-four, and he went to a war and he didn't come back. That's more than four hundred years ago. In my village they'll tell you where he is. He's under the dunes, with his whole court, and on certain nights he comes out as a black bull, with a star on his forehead. "
          "If a brave man strikes the star, then the king's free, and his city comes up out of the sand, and my country goes down under the sea to make room for it. So you can understand that people are careful. He's over by the buried cashew trees. He's been stamping, and the dunes are getting up to go to him. Go and fight him, and tire him out, so that he'll sleep. But I'm asking you, friend. Whatever you do, don't hit the star.",
          "He'll come at you from the wet side. He always comes up out of the foam, even when there isn't any sea.",
          "You're here, and I'm here, and there isn't a city. So you were careful, or else you missed.\n\nI heard him lie down. It went right through the ground, and my cups moved.\n\nMy mother always called him the poor boy, she wouldn't call him the king. He was twenty-four, and he'd been told that he couldn't lose. I put a bit of fish out for him on Fridays.",
          R(_WS[1], ("Court Under the Dunes", "off_hand", "of the Defender", None, "shield", "Shield (Str/Sta)"), ("Fish for a Friday", "ring", "of the Prophet", None, None, "Ring (Int/Spi)"), ("Star-Shy Blade", "main_hand", "of the Assassin", None, "sword_1h", "Sword (Agi/Hit/Crit)")), elite=True),
    ]


# ---- and six behind the first homebrew zones (26 Dec 2026): Plitvice, Ngorongoro, the Skeleton Coast, Iceland's south shore, and two frontiers, the Tsingy of Madagascar and the flooded forest on the Rio Negro
_SL, _CF, _SC, _BB, _TS, _FF = (16, 18), (18, 20), (25, 27), (11, 13), (28, 30), (47, 49)

ZONES["The Black Beach"] = dict(
    kind="skull", parent="The Giant's Hall", levels=_BB,
    creatures={
        "Ewe Off the Hill": _creature("beast_large", _BB[0], False, "ram", DMG("Butts You"), DMG("Runs at the Dog, and It's You", 1.4, 3), BUF("Thick Wool", armor=25)),
        "Skua": _creature("beast_fast", _BB[0], False, "cs_stormcrest_gull", DMG("Dives on Your Head", 0.95), DEB("Won't Leave Off", agility=-7), DMG("Takes the Top of Your Ear", 1.4, 3)),
        "Broken Column": _creature("elemental_bruiser", _BB[1], False, "elemental_earth_2", DMG("Falls on You"), BUF("Six-Sided", armor=35), DMG("Another One Goes", 1.5, 3)),
        "White Water": _creature("elemental_caster", _BB[1], False, "md_moonwater", DMG("Up the Beach", sch="frost"), DEB("In Your Boots", agility=-8), DMG("Backwash", 1.4, 3, "frost")),
        "The Third Troll": _creature("beast_large", _BB[1], True, "rl_maw_of_stone",
            DMG("Half a Fist"), DMG("Brings the Mast Down", 1.7, 3), BUF("Stone to the Shoulder", armor=55, magic_resistance=30), DEB("Bellows at the Sun", attack_power=-14, agility=-9), DMG("Drags Its Leg", 1.2, 4)),
        "The Wave Nobody Counted": _creature("elemental_caster", _BB[1], True, "sun_spume_elemental",
            DMG("Further Up Than the Last One", sch="frost"), DMG("All the Way to the Cliff", 1.7, 4, "frost"), DEB("Takes Your Feet", agility=-10, strength=-10), DOT("Black Sand in It", 0.4, sch="frost", d=4), DMG("Goes Back Out With You", 1.2, 3, "frost")),
    },
    encounters=_skull_table("The Black Beach", {"Broken Column": 2, "Skua": 3}, {
        "The Black Beach": {"Broken Column": 2, "Skua": 3},
        "The Home Field": {"Ewe Off the Hill": 5},
        "The Sands": {"White Water": 4, "Skua": 2, "The Wave Nobody Counted": 0},
        "The Columns": {"Broken Column": 4, "The Third Troll": 0},
        "The Meltwater": {"White Water": 2, "Ewe Off the Hill": 3}}),
    weights={},
    loot={
        "The Third Troll": [
            ("Spar of the Three-Master", "two_hand", "of the Bear", "They nearly had her up the beach. They only wanted another quarter of an hour.", None, "mace_2h"),
            ("Troll-Knuckle Ring", "ring", "of the Champion", "It's stone on the one side, and on the other side it isn't.", None, None),
            ("Sun-Struck Pauldrons", "shoulder", "of the Defender", "He put his arm up to keep the light off his face.", "mail", None),
            ("Basalt-Column Greaves", "legs", "of the Bear", "They're six-sided, and you can't get the pair the wrong way round.", "mail", None),
            ("Rope for a Whole Ship", "waist", "of the Monkey", "It'd go around you eleven times.", "leather", None),
        ],
        "The Wave Nobody Counted": [
            ("Black-Sand Slippers", "feet", "of the Prophet", "You'll be shaking it out for years.", "cloth", None),
            ("Surf-Watcher's Hood", "head", "of the Owl", "You don't turn your back on it. Everybody who lives here says that.", "cloth", None),
            ("Shard of the Skerry", "main_hand", "of the Tiger", "It's as black as a tooth, and it's a good deal sharper.", None, "dagger"),
            ("Seventh-Wave Cloak", "back", "of the Hunt", "They say it's the seventh that you've got to look out for. It's whichever one you weren't looking at.", None, None),
            ("Eiderdown Wraps", "wrist", "of the Physician", "She lines the nest with it, and you wait until she's finished before you take any.", "cloth", None),
        ],
    },
)
ZONES["The Sixteen Lakes"] = dict(
    kind="skull", parent="The Quiet Kingdom", levels=_SL,
    creatures={
        "Bear in the Beeches": _creature("beast_large", _SL[0], False, "fe_ironfur_bear", DMG("Paw"), DMG("Up on Its Hind Legs", 1.5, 3), BUF("Fat for the Winter", armor=35)),
        "Wolf Off the Ridge": _creature("beast_fast", _SL[0], False, "az_timber_wolf", DMG("Bite"), DOT("Doesn't Let Go", 0.35, sch="physical"), DMG("From the Other Side", 1.4, 3)),
        "Lake-Bottom Crayfish": _creature("beast_large", _SL[0], False, "cs_pool_crayfish", DMG("Pinches"), BUF("Lime on Its Back", armor=45), DEB("Has You by the Boot", agility=-10)),
        "Spill": _creature("elemental_caster", _SL[1], False, "cs_water_wisp", DMG("Over the Sill", sch="frost"), DMG("Finds the Gap", 1.5, 3, "frost"), DEB("Wet Moss", agility=-11)),
        "The Sill That Gave Way": _creature("elemental_bruiser", _SL[1], True, "cs_moss_golem",
            DMG("Lime and Moss"), DMG("The Whole Lake Behind It", 1.8, 4, "frost"), BUF("Grows Back", armor=70, magic_resistance=40), DEB("Knee-Deep and Rising", agility=-14), DMG("A Tree Comes With It", 1.2, 3)),
        "Leaf-Fall": _creature("elemental_caster", _SL[1], True, "sk_wind_wyrm",
            DMG("Down the Valley", sch="nature"), DMG("Every Leaf at Once", 1.7, 3, "nature"), DEB("You Can't See the Boards", agility=-14, intellect=-14), DOT("Cold Off the Tops", 0.45, sch="nature", d=4), DMG("Turns at the Falls", 1.2, 4, "nature")),
    },
    encounters=_skull_table("The Sixteen Lakes", {"Wolf Off the Ridge": 3, "Bear in the Beeches": 2}, {
        "The Sixteen Lakes": {"Wolf Off the Ridge": 3, "Bear in the Beeches": 2},
        "The Lower Boards": {"Lake-Bottom Crayfish": 4, "Spill": 2},
        "The Beeches": {"Bear in the Beeches": 4, "Leaf-Fall": 0},
        "The Middle Lakes": {"Spill": 4, "Lake-Bottom Crayfish": 2},
        "The Upper Lake": {"Wolf Off the Ridge": 3, "Spill": 2, "The Sill That Gave Way": 0}}),
    weights={},
    loot={
        "The Sill That Gave Way": [
            ("Travertine Wall", "off_hand", "of the Defender", "It's a leaf, and then it's a leaf with lime on it, and then it's a dam. It takes about a year to a finger's width.", None, "shield"),
            ("Moss-Grown Hauberk", "chest", "of the Hunt", "It's still growing.", "mail", None),
            ("Board-Walker's Boots", "feet", "of the Monkey", "The boards don't have a rail. You get to like it.", "leather", None),
            ("Trout-Blue Pendant", "neck", "of the Prophet", "They hang in the water by the hundred, and they all point the same way.", None, None),
            ("Driftwood Knocker", "main_hand", "of the Champion", "It had been in the lake for four thousand years, and it still smelled of tree.", None, "mace_1h"),
        ],
        "Leaf-Fall": [
            ("Beechmast Robe", "chest", "of the Invoker", "There's a fortnight when the whole valley's that color, and then there's a windy night.", "cloth", None),
            ("Gold-Leaf Circlet", "head", "of the Owl", "It's only leaves, and it's never dropped one.", "cloth", None),
            ("Ridge-Wind Handwraps", "hands", "of the Tiger", "You can lean on it, up there.", "leather", None),
            ("Beech Rod of the Black Queen", "two_hand", "of the Sorcerer", "The valley was dying of thirst, and she came down from the mountain, and it rained until there were lakes.", None, "staff"),
            ("November Band", "ring", "of the Hunt", "That's when you get it to yourself.", None, None),
        ],
    },
)
ZONES["The Crater Floor"] = dict(
    kind="skull", parent="The Open Cage", levels=_CF,
    creatures={
        "Clan Hyena": _creature("beast_fast", _CF[0], False, "hyena_2", DMG("Bites"), DOT("Goes for the Belly", 0.35, sch="physical"), BUF("Whoops for the Others", attack_power=9)),
        "Floor Buffalo": _creature("beast_large", _CF[0], False, "ps_steppe_bison", DMG("Horns"), DMG("Puts Its Head Down", 1.5, 3), BUF("Boss of Horn", armor=45)),
        "Marabou": _creature("beast_fast", _CF[0], False, "bog_heron_stalker", DMG("Stabs", 0.95), DEB("Waits for You to Slow Down", strength=-10), DMG("Straight Through", 1.5, 3)),
        "Soda Wind": _creature("elemental_caster", _CF[1], False, "elemental_air_3", DMG("Stings", sch="nature"), DOT("In Your Eyes", 0.35, sch="nature"), DEB("White Dust", agility=-11, intellect=-9)),
        "The Matriarch of the Munge": _creature("beast_fast", _CF[1], True, "fe_hyena",
            DMG("Cracks Bone"), DMG("All of Her Daughters", 1.7, 3), BUF("First to Eat", attack_power=16, armor=30), DEB("Laughs, and You Don't", strength=-15, agility=-15), DOT("Eighty Teeth's Worth", 0.45, sch="physical", d=4)),
        "The Old Bull of Lerai": _creature("beast_large", _CF[1], True, "ps_woolly_rhino",
            DMG("Horn"), DMG("From Standing to Here", 1.9, 4), BUF("Hide Like a Wagon Tire", armor=80, magic_resistance=40), DEB("Tramples Your Feet", agility=-16), DMG("Swings Round on You", 1.2, 3)),
    },
    encounters=_skull_table("The Crater Floor", {"Floor Buffalo": 3, "Clan Hyena": 2}, {
        "The Crater Floor": {"Floor Buffalo": 3, "Clan Hyena": 2},
        "The Soda Lake": {"Soda Wind": 4, "Marabou": 3},
        "The Fever Trees": {"Marabou": 3, "The Old Bull of Lerai": 0},
        "The Long Grass": {"Floor Buffalo": 5},
        "The Kopjes": {"Clan Hyena": 4, "The Matriarch of the Munge": 0},
        "Under the Wall": {"Soda Wind": 2, "Floor Buffalo": 3}}),
    weights={},
    loot={
        "The Matriarch of the Munge": [
            ("Hyena-Queen's Collar", "neck", "of the Tiger", "It's the daughters who inherit. The sons have to go and find somewhere else to be.", None, None),
            ("Bone-Cracker", "main_hand", "of the Bear", "They'll eat the hooves, and they'll eat the horns if they're let.", None, "fist_weapon"),
            ("Spotted-Hide Leggings", "legs", "of the Monkey", "It's harder to see in long grass than you'd think.", "leather", None),
            ("Night-Whoop Hood", "head", "of the Sorcerer", "It goes up at the end, like a question.", "cloth", None),
            ("Termite-Clay Cuffs", "wrist", "of the Hunt", "They're baked as hard as a pot.", "mail", None),
        ],
        "The Old Bull of Lerai": [
            ("Black-Horn Cudgel", "main_hand", "of the Champion", "He'd broken it himself, on a tree. That's the only way that anybody ought to have one.", None, "mace_1h"),
            ("Fever-Tree Bow", "ranged", "of the Longbow", "The bark's yellow, and it comes off on your hand like chalk.", None, "bow"),
            ("Wallow-Mud Breastplate", "chest", "of the Defender", "It keeps the flies off.", "mail", None),
            ("Oxpecker's Perch", "shoulder", "of the Prophet", "There were always two on him, and they'd shout if they saw you first.", "cloth", None),
            ("Lerai Signet", "ring", "of the Bear", "The forest's got the same name as the trees do, in Maa.", None, None),
        ],
    },
)
ZONES["The Skeleton Coast"] = dict(
    kind="skull", parent="The Falling Star", levels=_SC,
    creatures={
        "Strandwolf": _creature("beast_fast", _SC[0], False, "hyena_1", DMG("Bites"), DOT("Has Hold of Your Arm", 0.4, sch="physical"), DEB("Circles in the Fog", agility=-13)),
        "Black-Backed Jackal": _creature("beast_fast", _SC[0], False, "cs_rift_jackal", DMG("Snaps", 0.95), DMG("In and Out", 1.5, 3), BUF("Never Stands Still", agility=12)),
        "Hand Off the Eduard": _creature("undead_warrior", _SC[1], False, "drowned_sailor_2", DMG("Boathook"), DMG("Sand Runs Out of Him", 1.5, 3), DEB("Asks You for Water", spirit=-14, intellect=-12)),
        "Fog Off the Benguela": _creature("elemental_caster", _SC[1], False, "sk_cloud_elemental", DMG("Cold and Wet", sch="frost"), DEB("You've Lost the Sea", agility=-13, intellect=-12), DOT("Salt on Everything", 0.4, sch="frost")),
        "The Master of the Eduard": _creature("undead_caster", _SC[1], True, "cv_drowned_keeper",
            DMG("Rings the Bell", sch="shadow"), DMG("Four Hundred Yards of Sand", 1.8, 4, "shadow"), DEB("Nobody's Coming", strength=-18, spirit=-18), DOT("Fog in the Lungs", 0.5, sch="shadow", d=4), DMG("Fires a Rocket", 1.3, 3, "fire")),
        "The Iron That Fell": _creature("elemental_bruiser", _SC[1], True, "ab_slag_colossus",
            DMG("Sixty Tons"), DMG("Comes Down Again", 1.9, 4, "fire"), BUF("Hasn't Got a Scratch on It", armor=90, magic_resistance=50), DEB("Pulls at Your Buckles", agility=-18), DMG("Still Hot in the Middle", 1.3, 3, "fire")),
    },
    encounters=_skull_table("The Skeleton Coast", {"Strandwolf": 3, "Black-Backed Jackal": 3}, {
        "The Skeleton Coast": {"Strandwolf": 3, "Black-Backed Jackal": 3},
        "The Gravel Plain": {"Black-Backed Jackal": 4},
        "The Fog Line": {"Hand Off the Eduard": 3, "Fog Off the Benguela": 3, "The Master of the Eduard": 0},
        "The Colony": {"Strandwolf": 4, "Black-Backed Jackal": 3},
        "The Iron That Fell": {"Black-Backed Jackal": 2, "The Iron That Fell": 0},
        "The Roaring Dunes": {"Fog Off the Benguela": 3, "Strandwolf": 2}}),
    weights={},
    loot={
        "The Master of the Eduard": [
            ("Bell of the Eduard", "off_hand", "of the Owl", "They rang it for nine days. You can hear it a long way in fog, but there was nobody to hear it.", None, "tome"),
            ("Ship-Master's Greatcoat", "chest", "of the Prophet", "It's too warm for the desert, and it isn't warm enough for the beach.", "cloth", None),
            ("Sand-Scoured Cutlass", "main_hand", "of the Tiger", "It's been polished by the wind every day for a hundred years.", None, "sword_1h"),
            ("Oilskin of the Middle Watch", "back", "of the Monkey", "He'd felt her touch at ten past four, and he'd thought that it was a whale.", None, None),
            ("Last Rocket", "ranged", "of the Invoker", "He kept one back. They always keep one back.", None, "wand"),
        ],
        "The Iron That Fell": [
            ("Star-Iron Breastplate", "chest", "of the Champion", "A farmer found it with his plow. It was eighty thousand years after it landed, and nobody had moved it since.", "mail", None),
            ("Sky-Metal Gauntlets", "hands", "of the Defender", "There isn't any crater. It must have come in very low and very flat, like a stone off a pond.", "mail", None),
            ("Meteorite Splitter", "two_hand", "of the Bear", "People have tried to cut a piece off to take home. You can see where they gave up.", None, "axe_2h"),
            ("Nickel-Bright Band", "ring", "of the Hunt", "It's older than the ground is.", None, None),
            ("Roaring-Dune Treads", "feet", "of the Assassin", "When you slide down the steep side the whole hill hums, and you can feel it in your teeth.", "leather", None),
        ],
    },
)
ZONES["The Tsingy"] = dict(
    kind="frontier", frontier_type="open", parent="The Skeleton Coast", region="The Falling Star", levels=_TS,
    creatures={
        "Sifaka on the Points": _creature("beast_fast", _TS[0], False, "wt_powder_monkey", DMG("Kicks Off You", 0.95), DEB("Throws Fruit", agility=-14), DMG("Jumps Thirty Feet", 1.5, 3)),
        "Leaf-Tailed Gecko": _creature("beast_fast", _TS[0], False, "wt_bark_lizard", DMG("Bites"), DMG("Was the Tree All Along", 1.6, 3), DEB("Red Mouth", spirit=-12, strength=-12)),
        "Blade That Snapped": _creature("elemental_bruiser", _TS[0], False, "golem_stone_4", DMG("Edge"), DOT("Cuts Through the Boot", 0.45, sch="physical"), BUF("Limestone Teeth", armor=60)),
        "Crocodile in the Cave River": _creature("beast_large", _TS[1], False, "crocolisk_2", DMG("Clamps"), DMG("Rolls", 1.6, 3), DEB("Two Eyes in the Dark", agility=-15)),
        "Fossa": _creature("beast_fast", _TS[1], False, "panther_1", DMG("Claws", 1.05), DMG("Head First Down the Trunk", 1.6, 3), DOT("By the Scruff", 0.4, sch="physical")),
        "The Vorompatra": _creature("beast_large", _TS[1], True, "cv_running_bird",
            DMG("Kick"), DMG("Ten Feet Tall", 1.9, 4), BUF("Sitting on an Egg", attack_power=26, armor=50), DEB("Booms", intellect=-20, strength=-20), DMG("Runs Straight Over You", 1.3, 3)),
        "The Stone You Walk on Tiptoe": _creature("elemental_bruiser", _TS[1], True, "mar_deepstone_behemoth",
            DMG("A Thousand Points"), DMG("The Whole Row of Them", 1.8, 4), DOT("Through the Sole", 0.55, sch="physical", d=4), BUF("Rings When It's Hit", armor=85, magic_resistance=55), DMG("The Gap Closes", 1.3, 3)),
    },
    encounters=_skull_table("The Tsingy", {"Blade That Snapped": 3, "Leaf-Tailed Gecko": 3}, {
        "The Tsingy": {"Blade That Snapped": 3, "Leaf-Tailed Gecko": 3},
        "The Foot of the Blades": {"Leaf-Tailed Gecko": 4},
        "The Lower Cracks": {"Fossa": 3, "Leaf-Tailed Gecko": 3},
        "The Hanging Forest": {"Sifaka on the Points": 5, "Fossa": 2, "The Vorompatra": 0},
        "The Blue Hole": {"Crocodile in the Cave River": 4},
        "The High Points": {"Blade That Snapped": 4, "Sifaka on the Points": 2, "The Stone You Walk on Tiptoe": 0}}),
    weights={},
    loot={
        "The Vorompatra": [
            ("Shell of the Greatest Egg", "off_hand", "of the Defender", "People used to carry water in them. One would hold enough for a family for three days.", None, "shield", "epic"),
            ("Giant's-Quill Mantle", "shoulder", "of the Owl", "They aren't for flying. She was half a ton.", "cloth", None),
            ("Elephant-Bird Spur", "main_hand", "of the Assassin", "It's as long as your hand, and she had six of them.", None, "dagger"),
            ("Runner's Leggings", "legs", "of the Tiger", "She was only seen off a few hundred years ago, and that's hardly any time.", "leather", None),
            ("Nest-Straw Girdle", "waist", "of the Prophet", "It's still warm on the one side.", "cloth", None),
        ],
        "The Stone You Walk on Tiptoe": [
            ("Tiptoe Boots", "feet", "of the Assassin", "That's what the name means. It's the only way that you can walk on it.", "leather", None),
            ("Karst-Blade Glaive", "two_hand", "of the Hunt", "The rain did it. Rain did all of it.", None, "polearm"),
            ("Ringing-Stone Helm", "head", "of the Champion", "If you knock on it, it gives you a note, and it's an A.", "mail", None, "epic"),
            ("Point-Climber's Gloves", "hands", "of the Monkey", "The fingertips have been replaced four times.", "leather", None),
            ("Blue-Hole Drop", "neck", "of the Invoker", "It's a bead of water, and it's never got around to falling.", None, None),
        ],
    },
)
ZONES["The Flooded Forest"] = dict(
    kind="frontier", frontier_type="open", parent="The Wet Season", region="The Slack Tide", levels=_FF,
    creatures={
        "Black Caiman": _creature("beast_large", _FF[0], False, "bayou_alligator", DMG("Clamps On", 1.05), BUF("Lies Quite Still", armor=60), DMG("The Whole of It at Once", 1.6, 3)),
        "Pirarucu": _creature("beast_large", _FF[0], False, "md_boss_fish", DMG("Slams"), BUF("Armored Scales", armor=75), DMG("Comes Up for Air Under You", 1.6, 3)),
        "Hoatzin": _creature("beast_fast", _FF[0], False, "cv_fever_bird", DMG("Hisses and Flaps", 0.95), DEB("Smells Like a Cowshed", spirit=-18, intellect=-14), DMG("Claws on Its Wings", 1.5, 3)),
        "Slack Water": _creature("elemental_caster", _FF[1], False, "elemental_water", DMG("Black and Still", sch="shadow"), DEB("Which Way's Up", agility=-18, intellect=-16), DOT("Under the Leaves", 0.45, sch="shadow")),
        "Fig With Its Arms Full": _creature("beast_basic", _FF[1], False, "vine_strangler_2", DMG("Lashes"), DOT("One Root at a Time", 0.45, sch="nature"), DEB("Arms Pinned", strength=-18)),
        "The Boiuna": _creature("beast_large", _FF[1], True, "lev_kelp_serpent",
            DMG("Coils"), DMG("Pulls the Boat Under", 1.9, 4), DEB("Two Lamps on the Water", agility=-22, spirit=-22), DOT("Tighter When You Breathe Out", 0.55, sch="physical", d=4), DMG("Tail Across the Channel", 1.3, 3)),
        "The Mark Thirty Feet Up": _creature("elemental_caster", _FF[1], True, "dg_holdfast_colossus",
            DMG("Over the Landing", sch="nature"), DMG("The River and All Its Trees", 1.8, 4, "nature"), DEB("Off Your Feet", agility=-22, strength=-22), DOT("Up to Your Chin", 0.55, sch="nature", d=4), DMG("Brings a House With It", 1.3, 3, "nature")),
    },
    encounters=_skull_table("The Flooded Forest", {"Fig With Its Arms Full": 3, "Hoatzin": 3}, {
        "The Flooded Forest": {"Fig With Its Arms Full": 3, "Hoatzin": 3},
        "The Landing": {"Hoatzin": 4, "Fig With Its Arms Full": 2},
        "The Island": {"Fig With Its Arms Full": 4, "Hoatzin": 2},
        "The Drowned Trees": {"Slack Water": 4, "Pirarucu": 2, "The Mark Thirty Feet Up": 0},
        "The Black Water": {"Black Caiman": 4, "The Boiuna": 0},
        "The Fruiting Branches": {"Pirarucu": 4, "Slack Water": 2}}),
    weights={},
    loot={
        "The Boiuna": [
            ("Black-Snake Belt", "waist", "of the Tiger", "It's cut from a skin that she'd finished with. It ran the length of the village.", "leather", None),
            ("Eyes of the Boiuna", "ring", "of the Sorcerer", "People have rowed toward them, and thought that it was a steamer with her lamps lit.", None, None, "epic"),
            ("Scale-Backed Cuirass", "chest", "of the Hunt", "Each one's as big as a dinner plate.", "mail", None),
            ("Channel-Cutter", "two_hand", "of the Bear", "They'll tell you that she made the river by crawling down it.", None, "axe_2h"),
            ("Coil-Marked Vambraces", "wrist", "of the Defender", "They fit very snugly.", "plate", None),
        ],
        "The Mark Thirty Feet Up": [
            ("Floodwood Staff", "two_hand", "of the Physician", "It spent half of its life under water, and it flowered anyway.", None, "staff", "epic"),
            ("High-Water Hood", "head", "of the Invoker", "There's a line around it, and it's the same line that's on the trees.", "cloth", None),
            ("River-Dolphin's Tooth", "neck", "of the Prophet", "It was given. You'd not want one that was taken.", None, None),
            ("Rubber-Tapper's Boots", "feet", "of the Assassin", "They were poured, and not sewn, and they don't let in a drop.", "leather", None),
            ("Acai-Dyed Sleeves", "wrist", "of the Owl", "It doesn't come out. You might as well do the whole shirt.", "cloth", None),
        ],
    },
)
NPCS["hz_blackbeach_gudrun"] = dict(name="Gudrun Arnadottir", zone="The Black Beach", race="human", gender="female", variant=52,
                                    greeting="You'll have coffee. It wasn't a question. Sit there, and don't stand with your back to the sea, even up here. It's a good habit to have.")
NPCS["hz_lakes_dragica"] = dict(name="Dragica Vukelic, Warden", zone="The Sixteen Lakes", race="human", gender="female", variant=38,
                                greeting="Stay on the boards, please. No swimming, and no dogs, and don't pick up the lime. Listen to me. There's been nobody to say it to for years, and it still comes out by itself.")
NPCS["hz_crater_naserian"] = dict(name="Naserian Lekishon", zone="The Crater Floor", race="human", gender="female", variant=27,
                                  greeting="Sopa. Stand here by the fire, and look at the grass, and not at me. You see the ears? That's better. Now we can talk.")
NPCS["hz_skeleton_petrus"] = dict(name="Petrus Shikongo", zone="The Skeleton Coast", race="human", gender="male", variant=47,
                                  greeting="Good morning. I grade the road. It's four hundred kilometers of salt, and I do it once in a week, and in all that time I might see one car. So you'll excuse me if I talk.")
NPCS["hz_tsingy_hery"] = dict(name="Hery Rakotomalala", zone="The Tsingy", race="human", gender="male", variant=29,
                              greeting="Mora mora. That means slowly, slowly. It isn't manners, it's the rock. If you fall over here you'll need to be sewn up.")
NPCS["hz_flooded_iracema"] = dict(name="Iracema Barroso", zone="The Flooded Forest", race="human", gender="female", variant=55,
                                  greeting="Get up out of the water, my child, you don't know who's in it. There, that's better. My house goes up and down with the river, so mind the step. It wasn't there this morning.")
DROPS["Skua"] = ("blackbeach_line", "Bit of Red Wool", "It's off a mitten, and it's been pulled about.", 0.75)
DROPS["Lake-Bottom Crayfish"] = ("lakes_tag", "Brass Lake Marker", "There's a number stamped on it, and it's got lime all round the edge.", 0.75)
DROPS["Marabou"] = ("crater_bead", "Glass Bead", "It's blue, or it's white, or it's red, and every one of them means something.", 0.75)
DROPS["Hand Off the Eduard"] = ("skeleton_letter", "Page From the Log of the Eduard", "The ink's run. You can make out 'fog', and you can make out 'no water'.", 0.75)
DROPS["Sifaka on the Points"] = ("tsingy_rope", "Length of Climbing Rope", "It's got tooth marks in it. They're quite small.", 0.75)
DROPS["Hoatzin"] = ("flooded_seed", "Floating Seed", "It's in a husk as light as a cork. It's meant to go a long way before it stops.", 0.75)
NODE_PARENT.update({"The Black Beach": "giants_hall", "The Sixteen Lakes": "quiet_kingdom", "The Crater Floor": "open_cage", "The Skeleton Coast": "falling_star", "The Tsingy": "falling_star", "The Flooded Forest": "slack_tide"})
HOMEBREW_LEVELS.update({"The Black Beach": list(_BB), "The Sixteen Lakes": list(_SL), "The Crater Floor": list(_CF), "The Skeleton Coast": list(_SC), "The Tsingy": list(_TS), "The Flooded Forest": list(_FF)})


def homebrew_hidden_quests_4():
    b, l, c, s, t, f = "the_black_beach", "the_sixteen_lakes", "the_crater_floor", "the_skeleton_coast", "the_tsingy", "the_flooded_forest"
    return [
        # ------------------------------------------------------------------------------------- the Black Beach
        Q("hz_blackbeach_wool", "Red Mittens", "hz_blackbeach_gudrun", b, _BB[0], [_F("blackbeach_line", 6), _K("Ewe Off the Hill", 5)],
          "This is my grandfather's farm, and it was his grandfather's. There's the hill, and the house, and then there's the sea, and after that you don't get to anything until you're at the South Pole. We've got eighty sheep. We put them up on the hill in June, and in September the whole parish goes up to bring them in. It was September when it happened. I was the only one who'd gone up. "
          "So they're still out, and they've been out for years, and they've forgotten about people. They'll have you over. I've been knitting to pass the time, and I hang it on the line, and those big brown birds have been taking it to line their nests with. That's eleven mittens. I don't mind about the wool. I mind that there's an odd number.",
          "Hold a stick up above your head. The skua goes for the highest thing, and you'd sooner it was the stick.",
          "Let me see. That's a thumb, and that's a cuff, and that's most of a left hand. I can work with that.\n\nI've counted the sheep through the gate, and there are eighty-three. There weren't eighty-three. I'm not going to argue with it.\n\nYou'll take a pair, when they're done. They won't match.",
          R(_BB[0], ("Mittens That Don't Match", "hands", "of the Prophet", "cloth", None, "Cloth Gloves (Int/Spi/Healing)"), ("Sheep-Gate Latch", "main_hand", "of the Champion", None, "mace_1h", "Mace (Str/Sta)"), ("Round-Up Boots", "feet", "of the Monkey", "leather", None, "Leather Boots (Agi/Sta)")), nxt="hz_blackbeach_wave"),
        Q("hz_blackbeach_wave", "Don't Turn Your Back", "hz_blackbeach_gudrun", b, _BB[1], [_K("The Wave Nobody Counted", 1), _K("White Water", 5)],
          "People come here to take pictures. They come in a bus, and they've got the wrong shoes on, and they walk down to the edge with their backs to it so as to be in the picture. I've told them. There's a sign. You get six ordinary ones, and they come up to there, and you think that you've got the measure of it. Then there's one that nobody counted, and it comes all the way to the cliff. "
          "It took my brother's dog, and it very nearly had my brother. We were lucky. Since we came down here that one's stopped going back out again. It stays on the sands, and it goes up and down, and it's looking for somebody who isn't paying attention. I can't bring the sheep along the beach road while it's there. You look as though you'd pay attention.",
          "Watch it the whole time. When it goes out a long way, that's when it's coming.",
          "It's gone out, and it's stayed out. Look, you can see the skerries right down to the weed.\n\nI walked along the edge this morning. I'd not done that since I was a girl. I didn't turn my back on it, mind you.\n\nThere was a stick lying there, right at the tideline, with teeth marks in it. I threw it back in for him.",
          R(_BB[1], ("Tide-Watcher's Staff", "two_hand", "of the Owl", None, "staff", "Staff (Int/Spi)"), ("Wrong Shoes", "feet", "of the Sorcerer", "cloth", None, "Cloth Boots (Int/SP/Crit)"), ("Beach-Road Hauberk", "chest", "of the Defender", "mail", None, "Mail Chest (Sta/Def)")), nxt="hz_blackbeach_troll", elite=True),
        Q("hz_blackbeach_troll", "A Quarter of an Hour", "hz_blackbeach_gudrun", b, _BB[1], [_K("The Third Troll", 1), _K("Broken Column", 4)],
          "Do you see the rocks out in the water? There are three of them. Two of those are trolls, and the tall one's a ship. They'd gone out in the night to steal her, and they were pulling her up to their cave, and they took too long over it. The sun came up. That's what happens to a troll. My grandfather used to tell it, and he'd always finish by saying that there'd been a third one, and that he'd got nearly to the cliff. "
          "He's in the columns. The sun only caught the half of him, and he's been standing there with one arm made of rock since before there was a church here. Now he's got the other arm loose. He's pulling the cliff to pieces to get at the ship. I'm sorry for him, but it's my cliff, and there's puffins in it.",
          "He's slow on his right side. That's the side that was facing east.",
          "He asked you what time it was? He'll have wanted to know if there was still long enough.\n\nThe sun's on him now, and it's all of him this time. He's got his face turned to the others. I think that he looks more comfortable.\n\nI told him that they very nearly did it. It was a good ship. It was only a quarter of an hour.",
          R(_BB[1], ("Quarter-Hour Glass", "neck", "of the Hunt", None, None, "Necklace (Agi/Int/AP)"), ("Cliff-Puffin's Cloak", "back", "of the Prophet", None, None, "Cloak (Int/Spi)"), ("Left Arm of the Third", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)")), elite=True),
        # ------------------------------------------------------------------------------------- the Sixteen Lakes
        Q("hz_lakes_tags", "One to Sixteen", "hz_lakes_dragica", l, _SL[0], [_F("lakes_tag", 6), _K("Spill", 5)],
          "There are sixteen of them, and I'm the warden for all sixteen. They make themselves, did you know? The water's got lime in it, and it catches on the moss, and it turns the moss into stone. Then it grows more moss on that. So every year each dam's a little bit higher, and each lake's a little bit deeper. I measure them on the first of the month. There's a brass plate at the edge of each one. "
          "Then we were moved. I came out of the hut, and I went around with my book, and I got to fourteen. I've been around it a hundred times, and I get fourteen, or I get seventeen. The crayfish have had the plates off. They like anything that shines. And the water won't stay behind the sills, it gets up and it walks to the next one. If I don't know which lake's which, then I can't tell you if they're growing.",
          "The boards are slippery where they're green. The rest of them are slippery as well, but it's worse where they're green.",
          "Number nine, number four, number twelve. Oh, that's number one! That's from the top, that's come a very long way down.\n\nI've been around, and it's sixteen. I did it twice.\n\nThey've grown, too. The big sill's up by a thumb since I was last able to do it. I've written it in the book, and I've put today's date. I had to guess at that.",
          R(_SL[0], ("Warden's Ring of Keys", "waist", "of the Bear", "mail", None, "Mail Belt (Str/Sta)"), ("Lime-Dipped Twig", "ranged", "of the Sorcerer", None, "wand", "Wand (Int/SP/Crit)"), ("Mossy-Board Boots", "feet", "of the Tiger", "leather", None, "Leather Boots (Agi/Crit)")), nxt="hz_lakes_leaves"),
        Q("hz_lakes_leaves", "The Best Week of the Year", "hz_lakes_dragica", l, _SL[1], [_K("Leaf-Fall", 1), _K("Bear in the Beeches", 4)],
          "Everybody wants to come in the summer. I tell them to come at the end of October. The beeches go yellow, and then they go the color of a fox, and it's all in the water as well, upside down. It's a week. Sometimes it's nine days. Then there's a night when the wind gets up, and in the morning they're bare, and I put the chain across the gate and I go home to my sister's. "
          "It's been that week ever since we came here. I thought that it was the kindest thing. But the leaves have started to come down, and they aren't landing. They're going around and around up there in the beechwood, and it's got a shape to it, and it's pulled up two trees that were older than the kingdom next door. The bears should be asleep, too, and they can't settle. I believe that it's tired. It's been the last week of October for years.",
          "It comes down the valley, and it turns when it gets to the falls. Be standing somewhere else by then.",
          "Do you hear how quiet it is? It's only one or two of them coming down, one at a time, the way that they should.\n\nI'm going to put the chain on the gate. I haven't got a sister to go to, not down here, but I'm going to put it on anyway.\n\nThen it'll snow. I'd forgotten that it did that. The falls freeze, and you can walk behind them.",
          R(_SL[1], ("Chain Across the Gate", "neck", "of the Champion", None, None, "Necklace (Str/Sta)"), ("End-of-October Cloak", "back", "of the Sorcerer", None, None, "Cloak (Int/SP/Crit)"), ("Bear-Asleep Mantle", "shoulder", "of the Monkey", "leather", None, "Leather Shoulders (Agi/Sta)")), nxt="hz_lakes_sill", elite=True),
        Q("hz_lakes_sill", "The Black Queen's Rain", "hz_lakes_dragica", l, _SL[1], [_K("The Sill That Gave Way", 1), _K("Wolf Off the Ridge", 5)],
          "There weren't always lakes. My grandmother told it like this. There was a river, and it dried up, and the animals were dying, and everybody prayed for rain. The Black Queen came down off the mountain with all of her people. She took pity on them, and there was thunder, and it rained for days, and when it had finished there were sixteen lakes. She'd left them behind her, like a present. "
          "The top one holds up all the rest of them. If its dam goes, then it takes the next, and that one takes the next. And I went up there this morning, and the dam had got up. It's four thousand years of moss and stone, and it's standing on the bank, and it's got the lake leaning on its back. It's not a wicked thing. I think that it's worn out with holding. The wolves have gone up there as well, for the fish that it's spilling.",
          "Don't get below it. Whatever you do to it, you do it from the side.",
          "It's lain down again. It's gone back into just the same place, and the moss has closed over the crack.\n\nI put my hand on it. It's cold, and you can feel it going by on the other side, the whole lake.\n\nI'll look in on it on the first of the month. It'll have grown by the width of a hair. I'll tell it so. I think that everybody ought to be told.",
          R(_SL[1], ("Hair's Width of Stone", "ring", "of the Physician", None, None, "Ring (Int/Spi/Healing)"), ("Top-Lake Bulwark", "off_hand", "of the Defender", None, "shield", "Shield (Sta/Def)"), ("Queen's-Rain Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)")), elite=True),
        # ------------------------------------------------------------------------------------- the Crater Floor
        Q("hz_crater_beads", "Every Color Means Something", "hz_crater_naserian", c, _CF[0], [_F("crater_bead", 6), _K("Clan Hyena", 5)],
          "My mother brought cattle down here for the salt when she was small. Then there was a rule, and we weren't to live on the floor anymore, and we went up to the rim. I came back down as a ranger, with a radio. She thought that was very funny. It's an old mountain that fell into itself. The wall goes all the way round, and the animals could climb it, but they don't. They've got everything here. "
          "She made me a collar when I got the job. There's white in it for milk, and blue for the sky, and red's for being brave. The string broke on the day that we came down, and it went everywhere, and those big bald birds have eaten the lot. They'll eat a boot. I've found about a third of it. I'm not going to tell you how. The hyenas are after the birds, so you'll have to be quick, or I'll be looking in the hyenas.",
          "The birds stand by the lake, and they look like a lot of old men waiting for a bus. Don't feel sorry for them.",
          "Wash them again. Wash them once more after that.\n\nThis is the orange, that's for a guest. That's the green, and that's for the land. I'd thought that I'd have to make it up from what I'd got left, and it would have said something quite different.\n\nThere, does it sit straight? She'd say that the string was bad. She'd be right, it was my string.",
          R(_CF[0], ("Beaded Collar", "neck", "of the Bear", None, None, "Necklace (Str/Sta)"), ("Ranger's Sleeves", "wrist", "of the Hunt", "mail", None, "Mail Bracers (Agi/Int/AP)"), ("Lakeside Sandals", "feet", "of the Prophet", "cloth", None, "Cloth Boots (Int/Spi/Healing)")), nxt="hz_crater_matriarch"),
        Q("hz_crater_matriarch", "Whose Floor It Is", "hz_crater_naserian", c, _CF[1], [_K("The Matriarch of the Munge", 1), _K("Floor Buffalo", 4)],
          "People come to see the lions. They think that the lion hunts, and that the hyena steals it. On this floor it's the other way about. There are a hundred of them in one family, and it's run by the grandmother, and she knows every one of her daughters by her voice. I've got nothing against her. I've drawn all of their spots in my book, so that I know who's who. "
          "But she's learned something since we came here. She's learned that there isn't anybody on the rim. She's been taking them up the road at night, and there's a village next door that's got children in it. I've put thorns across, and she sat and watched me do it. She's got the buffalo so upset that they'll charge a tree. You needn't kill all of them. You need to show her where the line is, and she'll tell the rest.",
          "She'll look at you, and then she'll look away as if she's bored. That's when the others are behind you.",
          "She's moved the den. She's taken them back to the west side, where they've always been, and she carried the little ones herself.\n\nShe stopped on the way, and she looked at me. We've known each other for eleven years, she and I. I've got her in my book as 'F1'.\n\nI've crossed that out. I've put 'Grandmother'.",
          R(_CF[1], ("Book of Spots", "off_hand", "of the Owl", None, "tome", "Off-Hand (Int/Spi)"), ("Thorn-Fence Gauntlets", "hands", "of the Defender", "mail", None, "Mail Gloves (Sta/Def)"), ("Grandmother's Tooth", "main_hand", "of the Tiger", None, "dagger", "Dagger (Str/Agi)")), nxt="hz_crater_bull", elite=True),
        Q("hz_crater_bull", "The One in the Fever Trees", "hz_crater_naserian", c, _CF[1], [_K("The Old Bull of Lerai", 1), _K("Soda Wind", 5)],
          "When my mother was a girl there were more than a hundred black rhino on this floor. When I started there were fourteen. You sit up all night with a rifle and a flask, and you listen for a car that shouldn't be there. That's the job, that's nearly all of it. The Old Bull's the oldest one that we've got. I've sat up with him for more nights than I've sat up with my own son. "
          "The wind off the lake's gone bad, and it's got into his eyes. He can't see, and he couldn't see much to begin with. He's in the yellow trees, and he's hitting everything he can hear, and he's opened his shoulder. I need to get close enough to wash them out. That'll take about two minutes, and he won't give me two minutes. Will you wear him out for me? You mustn't let him run on that shoulder. And please, bring me back the same number that I started with.",
          "He hears you before he smells you, and he can't see you at all. Get a tree in between, and then get another one.",
          "Hold the lamp. Hold it there, a bit lower. There's a good old man, that's nearly the worst of it.\n\nHe's looking at me. He's got very long eyelashes, nobody ever expects that.\n\nThat's him up. Listen to him, he's gone straight back to eating. That's fourteen, and I'll put it on the radio. I still do that, every night at six o'clock. I say, 'Fourteen, all well.' One day there'll be somebody who says it back.",
          R(_CF[1], ("Six O'Clock Radio", "off_hand", "of the Physician", None, "tome", "Off-Hand (Int/Spi/Healing)"), ("Night-Watch Coat", "chest", "of the Monkey", "leather", None, "Leather Chest (Agi/Sta)"), ("Fourteen, All Well", "ring", "of the Champion", None, None, "Ring (Str/Sta)")), elite=True),
        # ------------------------------------------------------------------------------------- the Skeleton Coast
        Q("hz_skeleton_road", "Four Hundred Kilometers of Salt", "hz_skeleton_petrus", s, _SC[0], [_K("Strandwolf", 5), _K("Black-Backed Jackal", 6)],
          "You make it out of salt, the road. You put down gravel, and you wet it with sea water, and the sun sets it as hard as tar. Then the fog comes in and makes it slippery, and the sand comes over it, and I come along with the grader and I put it right again. My wife used to ask me who it was for. I'd say, 'It's for whoever's coming.' "
          "I've got about eleven kilometers of it here, and then it stops, and there's a red cliff where Terrace Bay ought to be. I've been keeping it up. But there's strandwolves along the seal beach, and they've started to follow the grader. They're brown, and they're shaggy, and they think that I'm going to drop dead. The jackals think so too, and they've been eating the seat.",
          "They'll keep level with you, just inside the fog. If you stop, they'll stop. So don't stop.",
          "I drove it with the window open this morning, and nobody ran alongside. It was nearly lonely.\n\nCome, I'll show you. There, look down the length of that. You could roll an egg on it.\n\nYou're the first who's come along it. I've been trying to think how to say this. It was for you, then. I'd wondered who it was.",
          R(_SC[0], ("Grader-Blade Axe", "main_hand", "of the Bear", None, "axe_2h", "Two-Hand Axe (Str/Sta)"), ("Salt-Road Boots", "feet", "of the Hunt", "mail", None, "Mail Boots (Agi/Int/AP)"), ("Half a Seat Cover", "back", "of the Tiger", None, None, "Cloak (Agi/Crit)")), nxt="hz_skeleton_log"),
        Q("hz_skeleton_log", "The Eduard", "hz_skeleton_petrus", s, _SC[1], [_F("skeleton_letter", 6), _K("The Master of the Eduard", 1)],
          "She's the biggest one on my road. She ran aground in the fog, a hundred and some years ago, and the beach has been growing ever since. Now she's four hundred meters from the water, and she's got a jackal in the wheelhouse. The old people say that when a man got off one of these ships, he'd kiss the sand, because he was saved. Then he'd walk up to the top of the dune, and he'd look. That's why it's called what it's called. "
          "Her crew's still with her. They come out when it's thick, and they walk up to the road and they ask me for water. I give it to them, and it runs straight through. It's the master who won't let them go. He's up on the bridge, and he's ringing for somebody to come. If I'd got the pages of the log, I could read it out over the radio, the way that it should've been done. And somebody's got to make him stop ringing.",
          "He'll put a rocket up. Look at the ground when he does it, or you'll not see anything else for a minute.",
          "'Four in the morning. Fog, and no soundings. I believe we are well clear of the land.' That's in a very neat hand.\n\nI've read out all of the names. There were nineteen, and I read them twice, and I gave the position. I said that it was a long way from anywhere, but that there's a road now.\n\nThey went past me at sundown, all of them together. They were walking along it. One of the young ones said that it was a good road.",
          R(_SC[1], ("Neat Hand of the Master", "off_hand", "of the Invoker", None, "tome", "Off-Hand (Int/SP)"), ("Wheelhouse Mantle", "shoulder", "of the Prophet", "cloth", None, "Cloth Shoulders (Int/Spi/Healing)"), ("Nineteen Names", "neck", "of the Champion", None, None, "Necklace (Str/Sta)")), nxt="hz_skeleton_iron", elite=True),
        Q("hz_skeleton_iron", "The Heaviest Thing There Is", "hz_skeleton_petrus", s, _SC[1], [_K("The Iron That Fell", 1), _K("Fog Off the Benguela", 4)],
          "My uncle was a guide at the farm where they found the big one. You know, the meteorite. It's the largest in the world, and it's as big as a van, and it's flat on the top. It's solid iron. A man was plowing with an ox, and the plow stopped dead with a screech. He'd have been cross! It'd been lying there for eighty thousand years, and it was one hand below the grass. My uncle used to let the children climb up on it. "
          "Well, it's here. I don't know how. I'd say that when they were picking us up it was simply too heavy to put anywhere on purpose. It's at the end of my road, and it's hot, and it lifts up and it drops, and each time it drops I lose fifty meters. The grader's compass points straight at it. I've nothing big enough to move it, and nor did anybody else, ever. Will you go and have a word?",
          "Take off anything loose that's made of iron, and put it in your pack. Then sit on your pack.",
          "It's sitting down. I put my hand flat on it, and it's gone cold, and you can see your face.\n\nI've finished the road off there. I've made a bit of a circle, so that you can turn a car, and I've put a bench. It isn't Terrace Bay. But a road's got to go to something.\n\nI climbed up on it. My uncle never let me do that. He said that I was too big.",
          R(_SC[1], ("End-of-the-Road Sign", "off_hand", "of the Defender", None, "shield", "Shield (Str/Sta)"), ("Compass That Points at It", "ring", "of the Sorcerer", None, None, "Ring (Int/SP/Crit)"), ("Turning-Circle Greaves", "legs", "of the Bear", "mail", None, "Mail Legs (Str/Sta)")), elite=True),
        # ------------------------------------------------------------------------------------- the Tsingy
        Q("hz_tsingy_rope", "Slowly, Slowly", "hz_tsingy_hery", t, _TS[0], [_F("tsingy_rope", 6), _K("Blade That Snapped", 5)],
          "I was a guide. You put a harness on people, and you clip them to the wire, and you take them through the middle of it. There are ladders, and there are bridges, and there's one place where you've got to take off your pack and breathe out. They all say the same thing when they get to the top. They don't say anything. It was the sea floor once, and the rain's been sharpening it ever since. "
          "The night that it happened, I'd left my harness on a hook, and in the morning I'd still got the hook. The bridges have come down. I want to put them back, for the ones who live on the top. There's a whole forest up there, and it can't get to the other half. The sifakas have been cutting up my rope to play with. They don't mean anything by it. The rock does, though. There's pieces that have snapped off, and they've gone looking for people to stand on.",
          "You put the whole foot down flat, and then you put the weight on it. Don't ever grab. You'd open your hand.",
          "That's eighty meters, if I tie the short bits. I've got a good knot for that. My grandfather had it off a sailor.\n\nThere was one sitting on that point there, and she watched me the whole time. She's got a baby on her back. I threw her an end of it, and she held on to it.\n\nI wouldn't say that she was helping. But she held on to it.",
          R(_TS[0], ("Grandfather's Knot", "waist", "of the Assassin", "leather", None, "Leather Belt (Agi/Hit/Crit)"), ("Guide's Clip", "ring", "of the Hunt", None, None, "Ring (Agi/Int/AP)"), ("Whole-Foot Boots", "feet", "of the Defender", "mail", None, "Mail Boots (Sta/Def)")), nxt="hz_tsingy_river"),
        Q("hz_tsingy_river", "The River Underneath", "hz_tsingy_hery", t, _TS[0] + 1, [_K("Crocodile in the Cave River", 5), _K("Leaf-Tailed Gecko", 5)],
          "It's all hollow, under here. The rain goes in at the top through the cracks, and it makes caves, and it makes a river, and it comes out in the blue hole over to the northeast. That's the only sweet water on the plateau. I send a bucket down on a string. Last week I pulled up the string. "
          "There've always been a few crocodiles in the caves. They go in when it's dry, and they sleep, and you step over them. I've done it, with nine Belgians behind me. But they're not sleeping now. They're in the hole, and they've got nothing to eat but whoever's thirsty. You'll see the geckos on the way, or rather you won't. They look like a dead leaf until you put your hand on it. They'd make you jump, and this isn't a place to jump.",
          "If you see two red lights down there and they're close together, it's a small one. If they're a long way apart, then come away from the edge.",
          "Oh, that's cold! That's rain that fell when I was a boy, that is. It takes that long to come down.\n\nThe sifakas have been already. They don't drink, you know, hardly at all, they get it from the leaves. They only came down to look at it.\n\nI've put a bucket out for the crocodiles as well. I've put it on the far side. They were here first.",
          R(_TS[0] + 1, ("String With No Bucket", "two_hand", "of the Hunt", None, "polearm", "Polearm (Agi/Int/AP)"), ("Dead-Leaf Hood", "head", "of the Assassin", "leather", None, "Leather Helm (Agi/Hit/Crit)"), ("Sweet-Water Sash", "waist", "of the Physician", "cloth", None, "Cloth Belt (Int/Spi/Healing)")), nxt="hz_tsingy_bird"),
        Q("hz_tsingy_bird", "The Biggest Bird There Ever Was", "hz_tsingy_hery", t, _TS[1], [_K("The Vorompatra", 1), _K("Fossa", 4)],
          "In the town there's a shop, and it's got an egg in the window. It's as big as my head. It's bigger, it's as big as a bucket. That's the vorompatra. She was taller than that ladder, and she weighed as much as a cow and a half, and she couldn't fly, and she ate fruit. She lived here for longer than there'd been people. Then there were people, and she'd gone inside a few hundred years. We did that. I always told the visitors, I didn't leave it out. "
          "She's in the hanging forest. I saw her. I sat down on the rock without looking, and I've got the holes to show for it. There's one egg, and there's a pair of fossas after it, and she'll come at anything that gets close, because the last time that something with two legs came close, she lost all the rest of them. Drive off the fossas. She won't let you do it quietly. Only don't kill her. I couldn't explain that to anybody.",
          "She'll give you one warning. It's very low, and you'll feel it in your stomach.",
          "She's sat back down on it? And she let you walk away? Then I'll not go near her, and I'll not tell a soul.\n\nI've been thinking about that shop. He wanted four hundred thousand for it, and it was empty. I used to stand and look at it on my way to work.\n\nThis one isn't empty. I put my ear to the ground, over behind the big tree. You can hear it tapping.",
          R(_TS[1], ("Tapping From Inside", "neck", "of the Physician", None, None, "Necklace (Int/Spi/Healing)"), ("Fossa-Claw", "main_hand", "of the Tiger", None, "fist_weapon", "Fist (Str/Agi)"), ("Seat of Hery's Trousers", "legs", "of the Champion", "mail", None, "Mail Legs (Str/Sta)")), nxt="hz_tsingy_stone", elite=True),
        Q("hz_tsingy_stone", "Where You Walk on Tiptoe", "hz_tsingy_hery", t, _TS[1], [_K("The Stone You Walk on Tiptoe", 1)],
          "If you hit it, it rings. Go on, that one there, with your knuckle. Every blade's got a different note, and if you know them you can find your way in the dark. My father taught it to me. He'd stand at the bottom, and he'd say, 'Where are you?' and I'd knock, and he'd know. "
          "There's one up on the high points that's wrong. It's a whole row of them, all joined together at the root, and it's been moving over at night and shutting the cracks. It shut the one that goes to the hanging forest. If it shuts the rest, then that's the sifakas on one side and their fruit on the other. I've knocked on it, and it doesn't ring, it growls. I'd put the last bridge up tomorrow, if I could be sure that there'd be another side to tie it to.",
          "Don't go in between two of them, not even for a second. You'll hear it change its note before it closes.",
          "Listen to this. I'm going to knock, and you tell me.\n\nThat's an A! That's a perfect A, it's as clear as a glass. It's let go of the crack, and there's a wind coming through.\n\nThe bridge is up. I went over it, and I looked back, and there were eleven of them sitting in a row behind me, and they were all waiting for their turn. They're not frightened of the drop. They wanted to see how you did it.",
          R(_TS[1], ("Perfect A", "main_hand", "of the Champion", None, "mace_1h", "Mace (Str/Sta)"), ("Last-Bridge Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)"), ("Eleven in a Row", "shoulder", "of the Owl", "cloth", None, "Cloth Shoulders (Int/Spi)")), elite=True),
        # ------------------------------------------------------------------------------------- the Flooded Forest
        Q("hz_flooded_seeds", "What the River Carries", "hz_flooded_iracema", f, _FF[0], [_F("flooded_seed", 6), _K("Fig With Its Arms Full", 5)],
          "For half of the year I walk to my garden, and for the other half I paddle over the top of it. That's the igapo. The river comes up as high as a house, and it stays for six months, and the trees stand there in it and hold their breath. And that's when they fruit! They drop it in the water, and the fish come in between the branches and eat it, and they carry the seeds away. There are fish up in the trees, my child. My grandson thought that was the way it was everywhere. "
          "The water isn't going anywhere, down here. It goes around. So the seeds come around too, and they've nowhere to land, and it's always the same ones. Those smelly birds are hoarding them. If you fetch me some, I'll put them in the ground with my own hand, up on the island. You'll have to cut back the strangler figs. They've got no manners, they've started taking the trees while they're still in leaf.",
          "You'll smell the bird before you see it. It's like a cow that's been eating flowers.",
          "That's a rubber tree, and that's a cedar. That's an ucuuba. And I don't know that one, and I'm seventy-four, and I know them all.\n\nI'll put it by the step. Then I'll be there when it comes up, and I can ask it.\n\nMy grandson would have eaten it. He ate everything. He'll be eleven now, and he'll be eating them out of house and home.",
          R(_FF[0], ("Seed Nobody Knows", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)"), ("Fig-Cutter's Blade", "main_hand", "of the Tiger", None, "sword_1h", "Sword (Str/Agi)"), ("High-Garden Gloves", "hands", "of the Physician", "cloth", None, "Cloth Gloves (Int/Spi/Healing)")), nxt="hz_flooded_boto"),
        Q("hz_flooded_boto", "The Man in the White Hat", "hz_flooded_iracema", f, _FF[0] + 1, [_K("Black Caiman", 5), _K("Pirarucu", 4)],
          "There's a pink dolphin in this river. We call him the boto. On a night when there's a party, he comes up out of the water, and he's a handsome man in a white suit, and he keeps his hat on, because he's still got a hole in the top of his head. He dances with all the girls, and in the morning he's gone. I danced with somebody like that in 1969. My mother asked me about his hat. I've told you, you don't know who's in the water. "
          "He comes by the step at sundown, and he breathes out, and I say good evening. He's not been for a week. The big caimans have moved into the black water, and they're as long as a canoe, and they hiss at him. And the pirarucu have got up into his channel, and those are the size of a man, and they're in a mood. He's an old gentleman now. I don't like to think of him being hissed at.",
          "Don't get between a mother caiman and the bank. I'd say the same about any mother, but this one's got more teeth.",
          "Shh, he's there, by the post. Did you hear it?\n\nGood evening, you old thing! You're a week late!\n\nHe's got a scar on his back, on the left-hand side. The one that I danced with had one just there, I'd felt it through his shirt. I've never told that to anybody. You can have it, you've earned it.",
          R(_FF[0] + 1, ("White Hat", "head", "of the Sorcerer", "cloth", None, "Cloth Helm (Int/SP/Crit)"), ("Caiman-Bank Leggings", "legs", "of the Monkey", "leather", None, "Leather Legs (Agi/Sta)"), ("Pirarucu-Scale Bulwark", "off_hand", "of the Defender", None, "shield", "Shield (Sta/Def)")), nxt="hz_flooded_boiuna"),
        Q("hz_flooded_boiuna", "Two Lamps on the Water", "hz_flooded_iracema", f, _FF[1], [_K("The Boiuna", 1)],
          "If you're out at night, and you see two lights coming up the river, and they're low down, and they're a good way apart, then you'll think that it's a steamer. You'll think, 'That's good, they'll give me a tow.' My husband's brother rowed toward them. We found the oar. "
          "It's the Boiuna. She's the black snake, she's the mother of the river, and when she turns over in her sleep then the bank falls in. She's in the big pool on the west side. It's a small river now, it only goes around, and she can't stretch out. Each time that she's gone by the bank's a bit further back, and I've moved the house twice. I wouldn't ask you to kill her. I don't believe that you could. I'd ask you to make her go to the bottom and lie down. When she's asleep the water's like glass.",
          "When the lights go out she's not gone away. She's shut her eyes, and it's because she's underneath you.",
          "It's gone flat. Look at that, you could put your cup down on it.\n\nI'll tell you what my grandmother told me. It isn't the snake that you've got to be frightened of. She's only big. You've got to be frightened of not looking, on a dark night, because you want it to be a boat so much.\n\nI put a candle on the water for his brother. It went around once, and it came back, and it'd still not blown out.",
          R(_FF[1], ("Brother's Oar", "two_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)"), ("Glass-Water Ring", "ring", "of the Owl", None, None, "Ring (Int/Spi)"), ("Black-River Hauberk", "chest", "of the Hunt", "mail", None, "Mail Chest (Agi/Int/AP)")), nxt="hz_flooded_mark", elite=True),
        Q("hz_flooded_mark", "As High as the House", "hz_flooded_iracema", f, _FF[1], [_K("The Mark Thirty Feet Up", 1), _K("Slack Water", 5)],
          "Look up at that trunk. You see where it's dark, and then it's pale? It's all to the one line, right through the forest. That's as high as the river gets. When I was a girl my father cut a mark in the doorpost each year, with the date on it, and we'd all guess. The biggest was in fifty-three, and he had to stand on the table. "
          "The river does it because of the rain a thousand miles off, and it goes down again because it's got a sea to go to. This one's got nowhere to go. It's been coming up behind the drowned trees, and it's not stopping at the line. It's got a whole flood in it that hasn't been let down for years. When it comes, it won't be a flood, it'll be a wall, and it'll take the landing and my island and that seed. It wants to go down. Every river does. You'd only be helping it.",
          "Keep one hand on a tree. They've been doing this for a lot longer than you have.",
          "Listen to that. That's the sound I've been waiting for, it's the trees dripping.\n\nIt's going down. It's already down past the first branch. By next month I'll have my garden back, and it'll have all of that good black mud on it, and I'll walk there in my bare feet.\n\nI've cut the mark. I didn't need the table. You cut yours underneath it, that's where the visitors go. There's a bit of a gap above you. I'm keeping that one for my grandson.",
          R(_FF[1], ("Doorpost Knife", "main_hand", "of the Assassin", None, "dagger", "Dagger (Agi/Hit/Crit)"), ("Good Black Mud", "feet", "of the Champion", "plate", None, "Plate Boots (Str/Sta)"), ("Barefoot-Garden Robe", "chest", "of the Prophet", "cloth", None, "Cloth Chest (Int/Spi/Healing)")), elite=True),
    ]


# ---- behind the Old Light (26 Dec 2026): Cappadocia, and the town that's cut under it
_VD, _EF = (37, 39), (40, 42)

ZONES["The Valley of Doves"] = dict(
    kind="skull", parent="The Red Lagoon", levels=_VD,
    creatures={
        "Kite Over the Orchard": _creature("beast_fast", _VD[0], False, "vulture_3", DMG("Rakes", 0.95), DMG("Folds Up and Falls", 1.6, 3), DEB("Between You and the Sun", agility=-15)),
        "Shepherd's Dog, Alone": _creature("beast_fast", _VD[0], False, "sdb_kennel_hound", DMG("Bites", 1.05), BUF("Spiked Collar", armor=55), DMG("Has You Down", 1.5, 3)),
        "Tufa Walker": _creature("elemental_bruiser", _VD[0], False, "golem_stone_3", DMG("Soft Stone"), DMG("The Hat Comes Off", 1.6, 3), BUF("Ash and Rain", armor=65)),
        "Nose-Horned Viper": _creature("beast_fast", _VD[1], False, "serpent_2", DMG("Strikes"), DOT("Venom in the Heel", 0.45, sch="nature"), DEB("Under the Vine", agility=-16)),
        "The Oldest Chimney": _creature("elemental_bruiser", _VD[1], True, "mountain_giant_sandstone",
            DMG("Shrugs"), DMG("Its Whole Front Wall", 1.9, 4), BUF("Ten Million Years of Ash", armor=90, magic_resistance=50), DEB("Dust in Your Eyes", agility=-20), DMG("Somebody's Stair", 1.3, 3)),
        "The Rain That Cut the Valley": _creature("elemental_caster", _VD[1], True, "sk_storm_elemental",
            DMG("Down the Same Old Groove", sch="nature"), DMG("Takes Another Inch", 1.8, 4, "nature"), DOT("Runs Off With the Ground", 0.5, sch="nature", d=4), DEB("Slippery as Soap", agility=-20, strength=-18), DMG("Off the Plateau", 1.3, 3, "nature")),
    },
    encounters=_skull_table("The Valley of Doves", {"Tufa Walker": 3, "Kite Over the Orchard": 3}, {
        "The Valley of Doves": {"Tufa Walker": 3, "Kite Over the Orchard": 3},
        "The Orchard": {"Kite Over the Orchard": 4, "Shepherd's Dog, Alone": 2},
        "The Pigeon Houses": {"Nose-Horned Viper": 5},
        "The Leaning Chimneys": {"Tufa Walker": 4, "The Oldest Chimney": 0},
        "The Painted Room": {"Shepherd's Dog, Alone": 3, "Nose-Horned Viper": 2},
        "The High Bowl": {"Tufa Walker": 3, "Kite Over the Orchard": 2, "The Rain That Cut the Valley": 0}}),
    weights={},
    loot={
        "The Oldest Chimney": [
            ("Door in the Rock", "off_hand", "of the Defender", "There's a hinge on it, and there was a family behind it until 1952.", None, "shield"),
            ("Basalt Cap", "head", "of the Bear", "It's the hard bit on the top. That's what's kept the rain off the rest of it.", "plate", None, "epic"),
            ("Ash-Pale Hauberk", "chest", "of the Hunt", "It was a cloud, once, and it came down hot.", "mail", None),
            ("Soot Off the Kitchen Ceiling", "ring", "of the Sorcerer", "It's eleven hundred years of suppers.", None, None),
            ("Stair-Cutter's Pick", "main_hand", "of the Champion", "You could do a room in a month. It'd be hard by the time that you'd moved in.", None, "axe_1h"),
        ],
        "The Rain That Cut the Valley": [
            ("Mantle of the Wet Spring", "shoulder", "of the Prophet", "It only rains for about three weeks. It's always been enough.", "cloth", None),
            ("Rill-Cut Leggings", "legs", "of the Tiger", "The seams all run downhill.", "leather", None),
            ("Vine-Dresser's Knife", "main_hand", "of the Assassin", "It's got a hook on it for the grapes.", None, "dagger"),
            ("Raindrop on a Dove's Back", "neck", "of the Physician", "It just sits there, and it's perfectly round.", None, None),
            ("Plateau-Walker's Boots", "feet", "of the Hunt", "You can feel through the soles where it's hollow.", "mail", None),
        ],
    },
)
ZONES["Eighteen Floors Down"] = dict(
    kind="frontier", frontier_type="open", parent="The Valley of Doves", region="The Red Lagoon", levels=_EF,
    creatures={
        "Cellar Spider, Eleventh Floor": _creature("beast_fast", _EF[0], False, "spider_4", DMG("Fangs"), DOT("Very Old Venom", 0.45, sch="nature"), DEB("Web Over the Stair", agility=-18)),
        "Granary Rat": _creature("beast_fast", _EF[0], False, "rat_plague_2", DMG("Gnaws", 0.95), DMG("There's Always Another One", 1.5, 3), BUF("Fat on Barley", armor=50)),
        "Oil Lamp, Still Going": _creature("elemental_caster", _EF[0], False, "tf_cold_store_wisp", DMG("Spits", sch="fire"), DOT("Hot Oil", 0.45, sch="fire"), DEB("Smoke With Nowhere to Go", intellect=-18, spirit=-18)),
        "Knock From the Other Side": _creature("undead_caster", _EF[1], False, "cs_hollow_shade", DMG("Three Knocks", sch="shadow"), DMG("Says It's Your Brother", 1.6, 3, "shadow"), DEB("Don't Open It", spirit=-20, strength=-18)),
        "Outrider in the Air Shaft": _creature("undead_warrior", _EF[1], False, "hb_unburied_rider", DMG("Lance"), DMG("Finds the Way In", 1.6, 3), DEB("Hoofbeats Overhead", agility=-20)),
        "The Stone That Shuts": _creature("elemental_bruiser", _EF[1], True, "sr_boss_root_sentinel",
            DMG("Half a Ton"), DMG("Rolls Across", 1.9, 4), BUF("Only Opens From the Inside", armor=110, magic_resistance=70), DEB("Your Hand's in the Slot", agility=-24, strength=-24), DMG("Grinds in the Groove", 1.3, 3)),
        "What They Went Down There to Get Away From": _creature("undead_warrior", _EF[1], True, "strat_deathcharger",
            DMG("Dust on the Road"), DMG("All of Them at a Gallop", 1.9, 4, "shadow"), DEB("They've Seen Your Smoke", agility=-24, spirit=-24), DOT("Burns the Orchard First", 0.55, sch="fire", d=4), DMG("Comes Back Every Summer", 1.3, 3)),
    },
    encounters=_skull_table("Eighteen Floors Down", {"Granary Rat": 3, "Cellar Spider, Eleventh Floor": 3}, {
        "Eighteen Floors Down": {"Granary Rat": 3, "Cellar Spider, Eleventh Floor": 3},
        "The First Kitchen": {"Granary Rat": 4, "Oil Lamp, Still Going": 2},
        "The Stables": {"Outrider in the Air Shaft": 4},
        "The Wine Press": {"Granary Rat": 5},
        "The Schoolroom": {"Oil Lamp, Still Going": 5},
        "The Crossways": {"Knock From the Other Side": 3, "Cellar Spider, Eleventh Floor": 2, "The Stone That Shuts": 0},
        "The Well": {"Cellar Spider, Eleventh Floor": 5},
        "The Chapel": {"Knock From the Other Side": 4},
        "The Eighteenth Floor": {"Outrider in the Air Shaft": 3, "Knock From the Other Side": 2, "What They Went Down There to Get Away From": 0}}),
    weights={},
    loot={
        "The Stone That Shuts": [
            ("Round Door of the Eighth Floor", "off_hand", "of the Defender", "There's a hole in the middle for a spear, and for having a look.", None, "shield", "epic"),
            ("Groove-Worn Greaves", "legs", "of the Champion", "They only bend the one way.", "plate", None),
            ("Doorkeeper's Belt", "waist", "of the Bear", "It took four people to shut it, and she was one of them.", "plate", None),
            ("Miller's Gloves", "hands", "of the Hunt", "It was the same men who did the millstones.", "mail", None),
            ("Peephole", "neck", "of the Owl", "You hold it up, and you wait until they've gone by.", None, None),
        ],
        "What They Went Down There to Get Away From": [
            ("Bridle Without a Horse", "ring", "of the Assassin", "It still jingles, about an hour before dark.", None, None),
            ("Raider's Long Coat", "chest", "of the Tiger", "It's got pockets for other people's spoons.", "leather", None),
            ("Lance of the Next Summer", "two_hand", "of the Hunt", "There was always one.", None, "polearm", "epic"),
            ("Veil Against the Dust", "head", "of the Invoker", "You could tell how many there were by how high it went.", "cloth", None),
            ("Torch for the Orchard", "ranged", "of the Sorcerer", "They'd burn the trees, and then they'd wait to see who came up.", None, "wand"),
        ],
    },
)
NPCS["hz_doves_zeynep"] = dict(name="Zeynep Kaya, Dove-Keeper", zone="The Valley of Doves", race="human", gender="female", variant=35,
                               greeting="Hos geldin. Come in under the tree, it's cooler. Put your hand out flat, and don't close it, and don't look at them. They'd like it to be their own idea.")
NPCS["hz_eighteen_eleni"] = dict(name="Eleni Sarafoglou", zone="Eighteen Floors Down", race="human", gender="female", variant=60,
                                 greeting="Mind your head. They were all much smaller than you are. My mother said that you could tell who'd been born down here, because they'd duck when they came into a cathedral.")
DROPS["Kite Over the Orchard"] = ("doves_ring", "Leg Ring", "It's a small brass one, off a pigeon, and it's got a number on it and a very tiny tulip.", 0.75)
DROPS["Oil Lamp, Still Going"] = ("eighteen_slate", "School Slate", "Somebody's done the alphabet on it, twice, and the second go's a lot better.", 0.75)
NODE_PARENT.update({"The Valley of Doves": "red_lagoon", "Eighteen Floors Down": "red_lagoon"})
HOMEBREW_LEVELS.update({"The Valley of Doves": list(_VD), "Eighteen Floors Down": list(_EF)})


def homebrew_hidden_quests_5():
    v, e = "the_valley_of_doves", "eighteen_floors_down"
    return [
        Q("hz_doves_rings", "Two Hundred Pairs", "hz_doves_zeynep", v, _VD[0], [_F("doves_ring", 6), _K("Kite Over the Orchard", 5)],
          "You'll have seen the little windows. Those aren't for people. My great-grandfather cut the ones on this side, and he'd hang from a rope to do it, and he painted a border around each so that a dove would know which was hers. We never ate them. It's what they leave behind, you put it on the apricots, and there isn't an apricot like it in the world. "
          "When we came down here they all went up at once. I counted two hundred pairs, and I sat on the roof with my arms out, and I'd got a hundred and forty back by dark. There's kites now. They hang over the orchard with the sun behind them. I find the rings. I'd like to know which ones it was, so that I can stop leaving the light on for them.",
          "They come down out of the sun. Stand by the trunk, and you'll have somewhere to go.",
          "That's number eleven, she was a good one, she'd ride on my hat. This is ninety, and that's ninety's sister.\n\nI'll write them in the book. We've got a book that goes back to 1840. It's mostly just numbers, and then there's the odd one that's got a name, and you wonder what she did.\n\nThere was a new pair in my great-grandfather's window this morning. They weren't mine. They'd come from somewhere, and they'd seen the border.",
          R(_VD[0], ("Painted-Window Band", "ring", "of the Physician", None, None, "Ring (Int/Spi/Healing)"), ("Rope-Cutter's Harness", "waist", "of the Tiger", "leather", None, "Leather Belt (Agi/Crit)"), ("Dove-Ringed Gauntlets", "hands", "of the Champion", "mail", None, "Mail Gloves (Str/Sta)")), nxt="hz_doves_chimney"),
        Q("hz_doves_chimney", "The Whole Front Wall", "hz_doves_zeynep", v, _VD[1], [_K("The Oldest Chimney", 1), _K("Tufa Walker", 5)],
          "This rock's as soft as cheese when you cut into it, and then the air gets to it and it goes hard. So people did. They cut a room, and when there was a baby they cut another one. My grandmother was born in that tall one, on the third floor. The government made them all move out in the fifties, because it had started to come down. She'd go back on Sundays and sweep it. "
          "It's got up. I don't know how else I can say it. It's walking about by the leaning ones with her front door hanging open, and the smaller ones have gone after it, like ducks. I think that it's looking for somebody to live in it. It's not being gentle about it, it's put a wall through my drying shed. Would you make it sit down? You might go up and shut the door, too, if you can.",
          "It leans before it falls. You've got about as long as it takes to say, 'Oh, no.'",
          "You went in? Was the shelf still there? She'd got a shelf by the window, she'd cut it herself, and it wasn't straight.\n\nIt still isn't straight. Oh, I'm so glad.\n\nI took my broom up there this afternoon. I did the stair, and I did the step. I sat in the window for a bit with my feet out. I think that I could hear it settle.",
          R(_VD[1], ("Crooked Shelf", "off_hand", "of the Defender", None, "shield", "Shield (Sta/Def)"), ("Sunday Broom", "two_hand", "of the Owl", None, "staff", "Staff (Int/Spi)"), ("Third-Floor Cloak", "back", "of the Hunt", None, None, "Cloak (Agi/Int/AP)")), nxt="hz_doves_rain", elite=True),
        Q("hz_doves_rain", "Three Weeks in the Spring", "hz_doves_zeynep", v, _VD[1], [_K("The Rain That Cut the Valley", 1), _K("Nose-Horned Viper", 4)],
          "It was all flat, once, and level with the top of those. There were three volcanoes, and they covered everything in ash, and then it rained. That's all that anybody's ever done here. It rained for three weeks every spring, and it went down the same grooves, and it took a little bit more. It made all of this, and it's also what'll be the end of it. You can't have the one without the other. "
          "It hasn't rained since we landed. I was glad, for the first year. Now there's a storm sitting up in the high bowl with three springs in it, and it's going to come down in one go, and there won't be a chimney left standing. I don't want you to stop it. The apricots need it! I'd only like you to break it up a bit, so that we can have it in the usual amounts.",
          "When it starts to run, then get up onto something. It'll take the ground away first, and it'll come for you after.",
          "Do you smell that? That's wet dust. There isn't a better smell.\n\nIt's just raining. It's only raining, look, it's dripping off my hat! There's a small brown river going by my door, and it's about as wide as my foot, and it's got a leaf in it.\n\nThat's another inch off the valley. I don't mind. It'll be a very long time before it gets to my great-grandfather's window. Will you stay and have an apricot?",
          R(_VD[1], ("Usual Amount", "neck", "of the Prophet", None, None, "Necklace (Int/Spi)"), ("Wet-Dust Leggings", "legs", "of the Monkey", "leather", None, "Leather Legs (Agi/Sta)"), ("Groove-Finder", "main_hand", "of the Hunt", None, "axe_1h", "Axe (Agi/Int/AP)")), elite=True),
        Q("hz_eighteen_slates", "The Second Go's a Lot Better", "hz_eighteen_eleni", e, _EF[0], [_F("eighteen_slate", 6), _K("Granary Rat", 5)],
          "I'm eighty-one, and I'm not supposed to be here. I was on a tour. I'd come from Thessaloniki, with my granddaughter, on a bus. My mother was born in the village up there. It was a Greek village, and a Turkish village, both, and they'd borrow each other's salt. Then in 1923 two men sat down at a table somewhere and signed a paper, and everybody who went to the one church had to go, and she'd got two weeks to pack. "
          "She'd tell me about this place. When there was trouble they'd come down here, all of them, with the goats. They might be down for a month. There was a school, so that nobody would fall behind. I was standing in it, with my hand on the wall, when the lights went. I can't go up until I've seen the rest. There's old lamps in there that have never been put out, and they've got at the slates. My mother's was one of them. Would you look?",
          "They'll flare up when they see you. I think it's only that they're pleased to have somebody to be a light for.",
          "Alpha, beta, gamma. She's done her deltas backward. This one's in Turkish, that'd be the baker's girl.\n\nAnd that one's *hers*. She always put a bird in the corner. She put one in the corner of my school reports.\n\nI'm going to sit down for a minute.\n\nShe told me that she'd left it on the desk, because she was coming back on the Monday.",
          R(_EF[0], ("Bird in the Corner", "off_hand", "of the Physician", None, "tome", "Off-Hand (Int/Spi/Healing)"), ("Schoolroom Slippers", "feet", "of the Sorcerer", "cloth", None, "Cloth Boots (Int/SP/Crit)"), ("Goat-Bell Collar", "neck", "of the Defender", None, None, "Necklace (Sta/Def)")), nxt="hz_eighteen_well"),
        Q("hz_eighteen_well", "They Never Told Them Where It Came Up", "hz_eighteen_eleni", e, _EF[0] + 1, [_K("Cellar Spider, Eleventh Floor", 6), _K("Oil Lamp, Still Going", 4)],
          "They were clever, you know. They'd got fifty air shafts, and they'd dug wells at the bottom that didn't go up to the top, so that nobody could put anything in the water. If you came from outside and you found the well up in the village, then you'd only found the one that they wanted you to find. My mother's job was the bucket. She was seven. "
          "I've come over thirsty. I've had half a bottle of water since Tuesday, and I've been saving it. The well's over to the east, past the wine press, and I can hear it. But there's webs right across the stair. They're so old that they've gone gray, and there's something that keeps mending them. I'm not frightened of a spider. I'm frightened of the stairs, and I'd like to have both of my hands for the wall.",
          "Knock on the wall as you go. They'd do that, so that everybody'd know that it was a neighbor.",
          "Give me your arm. How many's that? That's thirty-one, and I counted them all.\n\nIt's so cold! It tastes of pennies. She always said that the water in Thessaloniki tasted of nothing.\n\nThere's a groove in the stone here, right along the lip. That's from the rope. You put your finger in. That'll be hers, and it's everybody else's. It's about two thousand years of somebody's turn to do the bucket.",
          R(_EF[0] + 1, ("Rope Groove", "wrist", "of the Champion", "plate", None, "Plate Bracers (Str/Sta)"), ("Somebody's Turn", "ring", "of the Owl", None, None, "Ring (Int/Spi)"), ("Thirty-One Steps", "legs", "of the Hunt", "mail", None, "Mail Legs (Agi/Int/AP)")), nxt="hz_eighteen_stone"),
        Q("hz_eighteen_stone", "Only From the Inside", "hz_eighteen_eleni", e, _EF[1], [_K("The Stone That Shuts", 1), _K("Knock From the Other Side", 5)],
          "That's the door. It's a millstone, really. It's half a ton, and it stands in a slot, and you put your shoulder to it and it rolls across. You can't shift it from out there, there's nothing to get hold of. There's one on every floor. If they got through the first then you'd go down to the next and you'd shut that. "
          "It's shut now, it's rolled right across the middle of the crossways, and it won't let anybody by, and I think I know why. There are people knocking. I've heard them. They're on the other side, and they say that they're cousins, and that it's quite safe, and won't you come up. My mother told me about that. You never opened to a voice. You'd ask them for the name of the priest's dog. You'll need to send off the knockers, and then somebody's got to tell that stone that it can stand down.",
          "It's not stupid, it's only careful. Don't get between it and the wall.",
          "It rolled back by itself? It went right into its slot?\n\nIt'll have been waiting for somebody to say that it was over. Nobody'd told it. They'd gone up the last time, and everybody was so happy to see the sky, and they'd have run straight past.\n\nI asked them for the name of the dog. I couldn't help it. I put my mouth up to the hole in the middle, and I asked.\n\nThere was one who knew. It was very quiet, and it said, 'Karabas.' I've left that one alone.",
          R(_EF[1], ("Name of the Priest's Dog", "neck", "of the Assassin", None, None, "Necklace (Agi/Hit/Crit)"), ("Shoulder to the Stone", "shoulder", "of the Defender", "plate", None, "Plate Shoulders (Sta/Def)"), ("Millstone Hammer", "main_hand", "of the Bear", None, "mace_2h", "Two-Hand Mace (Str/Sta)")), nxt="hz_eighteen_riders", elite=True),
        Q("hz_eighteen_riders", "Every Summer", "hz_eighteen_eleni", e, _EF[1], [_K("What They Went Down There to Get Away From", 1), _K("Outrider in the Air Shaft", 4)],
          "I used to ask her who it was that they were hiding from. She'd say, 'It depends which year.' There was always somebody. It'd be horses, and dust on the road, and they'd burn the orchard, and they'd stop for a week and then they'd go. They had different flags. She said that you never saw the flag, you only saw the dust. After a while it's not even an army anymore. It's just the thing that comes in the summer. "
          "It's got in. It's on the eighteenth floor. In two thousand years it hadn't got past the fifth! It's down there in the dark, with its horses, and there's nobody left for it to be after, and it's still looking. I'm the last one. I'm the last person alive who was ever told how to shut that door. I'd very much like to go home on the bus, and to be able to say that it's gone.",
          "It'll light something, and it'll wait for you to come out and look. Don't come out. Make it come in to you.",
          "Say it again. It's *gone?*\n\nThen it's all right. You can all come up!\n\nI'm sorry, I had to shout it. Somebody ought to have shouted it.\n\nListen, do you hear that? It's feet, it's a great many feet, and somebody's goat. They're going by us, up the stairs, and there's a small one who's running, and she's got a bucket.\n\nGive me your arm. We'll go up behind them, and we'll take it slowly. I've left the slate on the desk. It's the right place for it. I've put a bird in the other corner.",
          R(_EF[1], ("All of You Can Come Up", "two_hand", "of the Physician", None, "staff", "Staff (Int/Spi/Healing)"), ("Dust-on-the-Road Cloak", "back", "of the Tiger", None, None, "Cloak (Agi/Crit)"), ("Fifth-Floor Breastplate", "chest", "of the Champion", "plate", None, "Plate Chest (Str/Sta)")), elite=True),
    ]


# ============================================================================ UNDER THE OIL (26 Dec 2026)
# A layer. Nobody in the Hush knows that there was a second light, and nobody in the Hush is told.
_PD = (45, 47)
ZONES["The Painted Dark"] = dict(
    kind="layer", parent="The Last Lamp: Under the Oil", region="The Far Bells", levels=_PD,
    creatures={
        "Miner in Red Ochre": _creature("humanoid_warrior", 45, False, "pd_red_miner", DMG("Painted Pick"), DMG("Steps Off the Wall", 1.5, 3), DEB("Wet Red Hand", sch="physical", armor=-45)),
        "Yellow Ram": _creature("beast_large", 45, False, "pd_ochre_ram", DMG("Six Legs of Kicking"), DMG("Comes Down the Hillside", 1.5, 3, "physical"), BUF("Another Coat", armor=80)),
        "Moth in Lamp Blue": _creature("elemental_caster", 45, False, "pd_blue_moth", DMG("Blue Dust", sch="magic"), DOT("In Your Eyes", 0.4), DEB("Around and Around", intellect=-22, agility=-18)),
        "The First Thing She Drew": _creature("beast_fast", 46, True, "pd_first_drawing",
            DMG("Teeth, From Memory"), DMG("Runs Along the Wall", 1.9, 3), DOT("Drags You Down the Stone", 0.5, sch="physical", d=4),
            DEB("Smudged", sch="physical", agility=-26, attack_power=-30), BUF("Goes Back Over the Lines", armor=100)),
        "The Second Light": _creature("elemental_caster", 47, True, "pd_second_light",
            DMG("Falls on Your Face", sch="fire"), DMG("Burns Down an Inch", 2.0, 4, "fire"), DOT("Hot Wax", 0.55, sch="fire", d=4),
            DEB("Every Color at Once", intellect=-28, agility=-24), DMG("Needs Something to Burn", 1.5, 5, "fire"), BUF("Won't Go Out", armor=90, magic_resistance=60)),
    },
    weights={"Miner in Red Ochre": 3, "Yellow Ram": 2, "Moth in Lamp Blue": 2},
    loot={
        "The First Thing She Drew": [
            ("Brush Made From Her Own Hair", "main_hand", "of the Invoker", "It's red as far as the handle, and there's a thumbprint.", None, "wand", "epic"),
            ("Ochre-Handed Gauntlets", "hands", "of the Champion", "She'd put her hand flat on the wall, and blow the red over it.", "plate", None),
            ("Coat of Her Brother's Dog", "chest", "of the Tiger", "It's the wrong color. She'd only ever felt it, after the lamps went.", "leather", None),
            ("Crushed-Blue Leggings", "legs", "of the Sorcerer", "She ground up the good plates to get this blue.", "cloth", None),
        ],
        "The Second Light": [
            ("The Last Inch and a Half", "off_hand", "of the Physician", "She worked it out. An inch was one wall, if she was quick about it.", None, "tome", "epic"),
            ("Shield With a Field on It", "off_hand", "of the Defender", "There's a gate in the corner of the field, and it's been left open.", None, "shield"),
            ("Lampwright's Girl's Hood", "head", "of the Hunt", "She pulled it up when she went past him with the candle.", "mail", None),
            ("Ring of Dried Yellow", "ring", "of the Assassin", "It was the first color she ran out of. She'd done a lot of sun.", None, None),
            ("Sleeve for Wiping Your Eyes", "wrist", "of the Owl", "There's paint on it, and there's salt.", "cloth", None),
        ],
    },
)
HOMEBREW_LEVELS.update({"The Painted Dark": list(_PD)})


if __name__ == "__main__":
    main()
