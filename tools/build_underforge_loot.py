#!/usr/bin/env python3
"""The Underforge's loot (claude/raid_tier1_design.md). Idempotent.

    PYTHONPATH=. python3 tools/build_underforge_loot.py

Kyle, 13 Dec 2026: "Don't forget we want an actual variety of loot. See what drops with leviathan, gallery zero,
sunless call and ensure a very wide mix of loot. Don't forget things like necklace and trinkets. Variety of loot.
Variety....I keep stressing that. And crafting recipes too!"

What the survey of the other three found, and what this raid does about it:
  * Gallery Zero and the Sunless Call drop only wrists, waists, cloaks, jewellery, trinkets and weapons. The Underforge
    keeps that spread and adds one piece a boss in a set slot (head, shoulders, legs, feet, hands, one chest), the way
    the old raids had pieces outside their tier set.
  * Their trinkets were all one kind of proc: a percentage buff for three turns. Here every trinket and relic does
    something of its own: absorb shields, a free attack, damage that arcs, damage over time that spreads, leeching,
    heals that splash and linger, mana back, pets driven on, armour that stacks. All of it grows with gear; none of it
    is a flat number.
  * Every relic is here (an idol, a libram, a totem), every weapon type turns up, and weapons of one type come fast or
    slow (Kyle, 8 Dec 2026: fast and slow weapons must play differently).
  * Patterns: tools/build_underforge_patterns.py.

Eight bosses (Lancer Prime Kaedris is optional, and drops three of his ten), the trash's eight epics, and the raid's
material, the Storm-Forged Ingot. Thrundvar drops two of his twelve and the T1 chest token.
"""
import copy
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools.build_gallery_zero_loot import buff_proc, make, _templates  # noqa: E402

OUT = ROOT / "data/loot/raid_underforge_loot.json"
TOKENS = ROOT / "data/items/set_tokens.json"
SKARN, VEY, SENT = "Skarnvald, the Gate-Thane", "Skald-Chief Vey'thrar", "The Foundry Sentinel"
CALYX, CORV, KAED = "Calyx, the Living Crucible", "Corvane the Grafted", "Lancer Prime Kaedris"
ILV, THRUN = "Forgemaster Ilvane Ostra", "Thrundvar, the Engine That Hungers"

#: THE T1 TOKEN (Kyle, 13 Dec 2026): "Actually chest." Thrundvar alone carries it, guaranteed, its armour type rolled
#: from all four.
TOKEN_SLOTS = {THRUN: ["chest"]}
NO_TOKEN = [SKARN, VEY, SENT, CALYX, CORV, KAED, ILV]


def pct(trigger, chance, icd, eid, name, turns, mods, text, **extra):
    p = buff_proc(trigger, chance, icd, eid, name, turns, mods, text)
    p["apply_effect"].update(extra)
    return p


def proc(trigger, chance, icd, text, **keys):
    """A proc that isn't a plain buff: a shield, a splash, a free attack, a leech, mana back."""
    p = {"trigger": trigger, "chance": chance, "icd": icd, "describe": text}
    p.update(keys)
    return p


def dot(trigger, chance, icd, eid, name, turns, school, coef, text, **keys):
    p = {"trigger": trigger, "chance": chance, "icd": icd, "describe": text,
         "apply_effect": {"effect_id": eid, "name": name, "effect_type": "dot", "duration": turns, "potency": 0,
                          "damage_school": school, "power_coef": coef, "on_target": True}}
    if trigger == "on_weapon_swing":
        p["apply_effect"]["power"] = "attack"
    p.update(keys)
    return p


def hot(trigger, chance, icd, eid, name, turns, coef, text):
    return {"trigger": trigger, "chance": chance, "icd": icd, "describe": text,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "hot", "duration": turns,
                             "heal_total": 0, "heal_power_coef": coef, "on_healed": True, "on_target": False}}


#: weapons that come faster or slower than their type's usual speed (Kyle: fast and slow must play differently).
#: The damage scales with the speed, so the damage a second stays where the curve puts it.
SPEED = {}

#: (name, slot, armour, weapon, template, primary, secondary, identity, flavour, proc)
SKARN_LOOT = [
    ("Gate-Thane's Warhelm", "head", "plate", None, "str_int_hybrid", {"stamina": 3, "strength": 2},
     {"defense_rating": 2, "parry_rating": 1}, "tank_parry",
     "Granite set in iron, with a slot for the eyes and nothing for the ears. A thane was meant to watch, not listen.",
     None),
    ("Bracers of the Long Watch", "wrist", "plate", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "mp5": 1}, "plate_healer_mp5",
     "The Kharad kept a healer at every gate. These were hers, and the gate never fell while she wore them.", None),
    ("Warden's Rune-Belt", "waist", "leather", None, "agi_physical", {"agility": 3, "stamina": 2},
     {"dodge_rating": 2}, "bear_dodge",
     "Every buckle is a rune of holding. They were cut for a warden twice your size, so the last hole is new.", None),
    ("Cord of the Shut Gate", "waist", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "spell_hit_rating": 1}, "caster_spell_hit",
     "Plaited from the rope that hauled the gate shut. Nobody's untied the knot.", None),
    ("Thanesguard Wristwraps", "wrist", "mail", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"crit_chance_physical": 1, "hit_rating": 1}, "agility_crit_hit",
     "Mail rings over hide, worn by the archers on the gatehouse wall. They never had to shoot.", None),
    ("Cloak of the Kharad Watch", "back", "cloth", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"defense_rating": 1, "block_value": 1}, "tank_block",
     "Grey wool, heavy as a blanket. The wardens slept in them on the wall.", None),
    ("Torc of the Gate-Thane", "neck", "accessory", None, "str_physical", {"strength": 3, "stamina": 1},
     {"armor_penetration_pct": 1, "crit_chance_physical": 1}, "strength_armpen",
     "Twisted bronze, thick as a finger. It was a gift from the first thane to the last, and it passed through forty "
     "hands between.", None),
    ("Seal-Keeper's Ring", "ring", "accessory", None, "agi_int_hybrid", {"agility": 2, "intellect": 2, "stamina": 1},
     {"attack_power": 2, "mp5": 1}, "hunter_mana",
     "A ring for whoever held the seal's key. The key is long gone; the ring still opens nothing.", None),
    ("Skarnvald's Rune-Wall", "off_hand", None, "shield", "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"block_value": 2, "block_rating": 1}, "shield_tank",
     "The shield the rune-light came off. Hit it hard enough and you can still see the runes move.", None),
    ("Gate-Bar Greataxe", "main_hand", None, "axe_2h", "str_physical", {"strength": 4, "stamina": 2},
     {"crit_chance_physical": 2, "armor_penetration_pct": 1}, "strength_crit_slow",
     "Forged from the bar that held the gate. It still swings like it's falling into its brackets.", None),
    ("Libram of the Held Line", "ranged", None, "libram", "str_int_hybrid", {"stamina": 2, "strength": 2},
     {"defense_rating": 1, "block_value": 1}, "paladin_tank_relic",
     "The Kharad's oath of the gate, copied out by a paladin who stood the line beside them.",
     pct("on_block", 25, 5, "uf_held_line", "The Line Holds", 4, {"armor_pct": 4},
         "When you block, a 25% chance the Line Holds: 4% more armour for 4 turns, stacking up to 3 times. Can't "
         "happen again for 5 turns.", max_stacks=3)),
    ("Rune of the Unbroken Gate", "trinket", "accessory", None, "str_int_hybrid", {"stamina": 3},
     {"defense_rating": 2}, "tank_absorb",
     "A rune stone cut from the gate itself. Hold it and you feel the weight of every blow it ever turned.",
     proc("on_damage_taken", 12, 5,
          "When you're struck, a 12% chance the Gate Holds: a ward absorbs 50% as much as the blow you just took, "
          "for 3 turns. Can't happen again for 5 turns.",
          shield_pct={"pct": 0.5, "name": "The Gate Holds", "duration": 3})),
]

VEY_LOOT = [
    ("Skald's Mantle of Long Verses", "shoulder", "cloth", None, "spi_healer", {"intellect": 2, "spirit": 3},
     {"healing_power": 2, "mp5": 1}, "spirit_healer",
     "Embroidered with every verse the skalds ever sang. The last verse runs off the hem and stops.", None),
    ("Bindings of the Bound Choir", "wrist", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "spell_penetration": 1}, "pen_caster_wrist",
     "The choir wore these when Vey'thrar bound them. They're still warm where the chains sat.", None),
    ("Drum-Hide Girdle", "waist", "mail", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "haste": 1}, "mail_healer_haste",
     "Cut from a drum that split in the middle of a war-song. The drummer kept going on the rim.", None),
    ("Belt of the Answered Call", "waist", "plate", None, "str_physical", {"strength": 3, "stamina": 1},
     {"haste": 1, "attack_power": 2}, "strength_haste",
     "Worn by whoever answered the horn first. There was always a fight over it.", None),
    ("Wristguards of the Ring", "wrist", "leather", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"nature_spell_power": 1, "arcane_spell_power": 1, "crit_chance_spell": 1}, "balance_schools",
     "Leather from the Skald's Ring, where moonlight came down a shaft no one ever found the top of.", None),
    ("Shroud of the Last Verse", "back", "cloth", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"hit_rating": 1, "attack_power": 2}, "agility_hit",
     "A skald's travelling cloak, patched at the elbows. It smells of smoke and old songs.", None),
    ("Chorus-Bone Necklace", "neck", "accessory", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "spell_penetration": 1}, "caster_pen",
     "Three little bones on a cord, one for each singer. They click in time when you cast.", None),
    ("Skald-Chief's Band", "ring", "accessory", None, "str_int_hybrid", {"strength": 2, "intellect": 2, "stamina": 1},
     {"crit_chance_physical": 1, "healing_power": 2}, "paladin_hybrid",
     "Heavy gold, cut with the skald-chief's mark. He sang the oath that sealed the forge with it on.", None),
    ("War-Horn of the Thanes", "off_hand", None, "tome", "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "crit_chance_spell": 1}, "healer_held",
     "A curling horn bound in silver. Blow it and the hurt stand straighter, though it makes no sound you can hear.",
     None),
    ("Staff of the Skald's Ring", "main_hand", None, "staff", "int_caster", {"intellect": 4, "stamina": 1},
     {"spell_power": 2, "crit_chance_spell": 1, "hit_rating": 1}, "caster_staff",
     "A standing stone's sliver, bound in oak. The runes on it are verses, and the verses rhyme.", None),
    ("Vey'thrar's Crescendo", "main_hand", None, "mace_1h", "spi_healer", {"intellect": 3, "spirit": 2},
     {"healing_power": 2, "haste": 1}, "healer_mace_fast",
     "A rune-hammer the skald-chief kept time with. It's lighter than it looks, and quicker.", None),
    ("The Song That Holds", "trinket", "accessory", None, "spi_healer", {},
     {"healing_power": 3, "spirit": 1}, "healer_splash",
     "A verse cut into a slip of horn. Read it aloud and the words carry further than your voice does.",
     proc("on_heal_cast", 12, 4,
          "Your heals have a 12% chance to carry the Song That Holds to up to two other allies for 30% as much. "
          "Can't happen again for 4 turns.",
          splash_heal={"pct": 0.3, "max_targets": 2})),
]

SENT_LOOT = [
    ("Sentinel-Plate Sabatons", "feet", "plate", None, "str_physical", {"strength": 3, "stamina": 2},
     {"hit_rating": 1, "crit_chance_physical": 1}, "strength_hit_crit",
     "Pried off the Sentinel's own feet. They ring on stone like a hammer on an anvil.", None),
    ("Hammer-Floor Bracers", "wrist", "plate", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"dodge_rating": 1, "defense_rating": 1}, "tank_dodge",
     "Dented the same way on both arms. Whoever wore them caught a lot of hammers.", None),
    ("Pour-Line Belt", "waist", "leather", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "mp5": 1}, "druid_healer_mp5",
     "A leather belt scorched black on one side, where the pour ran too close.", None),
    ("Cogwork Wristguards", "wrist", "mail", None, "agi_int_hybrid", {"agility": 2, "intellect": 2, "stamina": 1},
     {"attack_power": 1, "spell_power": 1}, "tinker_hybrid",
     "Little brass gears turn inside them when you move your hand. Nobody knows what they're counting.", None),
    ("Smelter's Sash", "waist", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"fire_spell_power": 1, "arcane_spell_power": 1, "haste": 1}, "fire_arcane",
     "Spun from slag wool. It never quite stops smoking.", None),
    ("Cloak of the Hammer Floor", "back", "cloth", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"dodge_rating": 1, "defense_rating": 1}, "tank_back",
     "Heavy leather sewn to a back of iron scale. It's kept the sparks off a hundred smiths.", None),
    ("Pendant of the Struck Anvil", "neck", "accessory", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "spell_hit_rating": 1}, "caster_spell_hit_neck",
     "A chip of the Sentinel's anvil, still ringing faintly if you hold it to your ear.", None),
    ("Signet of the Measured Blow", "ring", "accessory", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "crit_chance_spell": 1}, "healer_crit",
     "A gauge ring the First House used to check a hammer's weight. It fits a finger just as well.", None),
    ("Hammerfall", "main_hand", None, "mace_2h", "str_physical", {"strength": 4, "stamina": 2},
     {"attack_power": 2, "haste": 1}, "strength_haste_slow",
     "The Sentinel's own hammer, cut down to a size you can lift. It still wants to fall.", None),
    ("Rivet-Gun of the Foundry", "ranged", None, "gun", "agi_physical", {"agility": 3, "stamina": 1},
     {"hit_rating": 1, "attack_power": 2}, "agility_gun",
     "It was built to drive rivets into storm plate. It does the same to anything else.", None),
    ("Sentinel's Spare Fist", "main_hand", None, "fist_weapon", "agi_physical", {"agility": 3, "stamina": 1},
     {"haste": 1, "crit_chance_physical": 1}, "agility_fist_fast",
     "The Sentinel had six hands and kept a spare. This is the spare, and it's fast.", None),
    ("Cog of the Falling Hammer", "trinket", "accessory", None, "str_physical", {},
     {"attack_power": 3, "crit_chance_physical": 1}, "physical_extra_attack",
     "A brass cog off the Sentinel's arm. Wind it and it turns twice for every turn you give it.",
     proc("on_crit", 15, 4,
          "Your critical strikes have a 15% chance to let the Hammer Fall Again: a free attack at once. Can't happen "
          "again for 4 turns.",
          extra_attack=True)),
]

CALYX_LOOT = [
    ("Crucible-Glass Handwraps", "hands", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"fire_spell_power": 1, "shadow_spell_power": 1, "crit_chance_spell": 1}, "fire_shadow_hands",
     "Spun glass cloth, cool to the touch however hot the pour. Calyx sloughed them off like skin.", None),
    ("Bands of the Hardening", "wrist", "leather", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "armor_penetration_pct": 1}, "agility_armpen",
     "They harden when you're struck and soften when you're not. The Crucible did the same.", None),
    ("Layered Crystal Girdle", "waist", "plate", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 1, "healing_power": 1, "crit_chance_spell": 1}, "plate_caster_holy",
     "Five layers of crystal, each one grown over the last. You can count the fights in them like rings in a tree.",
     None),
    ("Melt-Runner's Cord", "waist", "mail", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"hit_rating": 1, "haste": 1}, "agility_haste_hit",
     "Worn by the ones who ran the melt from the crucible to the moulds. None of them ran slowly.", None),
    ("Cloak of the Living Pour", "back", "cloth", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "haste": 1}, "healer_haste",
     "It ripples when you walk, like the pour does. It's never quite the same colour twice.", None),
    ("Shard-Heart Choker", "neck", "accessory", None, "str_int_hybrid", {"stamina": 3},
     {"block_value": 1, "defense_rating": 1}, "tank_block",
     "A shard of Calyx's heart, still faintly warm, set in a plain iron collar.", None),
    ("Ring of the Cooling Crucible", "ring", "accessory", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"hit_rating": 1, "crit_chance_physical": 1}, "agility_hit_crit",
     "A drop of the melt, cooled into a band. It's never quite round.", None),
    ("Wand of the Living Crucible", "ranged", None, "wand", "int_caster", {"intellect": 2, "stamina": 1},
     {"spell_power": 2, "haste": 1}, "caster_wand_haste",
     "A glass rod with the melt still moving inside it. It fires what it holds.", None),
    ("Crucible-Tongs", "main_hand", None, "polearm", "agi_physical", {"agility": 4, "stamina": 2},
     {"hit_rating": 1, "armor_penetration_pct": 1}, "agility_polearm",
     "The long tongs that lifted Calyx's heart from the fire. Someone ground an edge on both jaws.", None),
    ("Melt-Ladle Mace", "main_hand", None, "mace_1h", "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "crit_chance_spell": 1}, "caster_mace",
     "A ladle head on a forged shaft. The bowl still glows when you swing it.", None),
    ("Idol of the Layered Bark", "ranged", None, "idol", "agi_physical", {"agility": 2, "stamina": 2},
     {"dodge_rating": 1, "defense_rating": 1}, "bear_relic",
     "A little crystal bear, grown in layers like Calyx. It hardens in your hand when something hits you.",
     pct("on_dodge", 40, 1, "uf_layered_bark", "Layered Bark", 4, {"armor_pct": 3},
         "When you dodge, a 40% chance to grow a Layer: 3% more armour for 4 turns, stacking up to 5 times. Can't "
         "happen again for 1 turn.", max_stacks=5)),
    ("Seed of the Living Crucible", "trinket", "accessory", None, "int_caster", {},
     {"spell_power": 3, "haste": 1}, "dot_spread",
     "A bead of the melt that never set. Drop it on a wound and the wound spreads.",
     proc("on_damage_cast", 10, 2,
          "Each tick of your damage over time has a 10% chance to Spread, dealing that tick again to up to two "
          "other enemies. Can't happen again for 2 turns.",
          ticks_only=True, splash_damage={"pct": 1.0, "school": "same", "max_targets": 2})),
]

CORV_LOOT = [
    ("Grafted Legguards", "legs", "leather", None, "agi_physical", {"agility": 3, "stamina": 2},
     {"attack_power": 2, "crit_chance_physical": 1}, "agility_crit_legs",
     "Leather with crystal grown through it at the knee. It moves with you, which is the unsettling part.", None),
    ("Isselt's Graft-Bracers", "wrist", "cloth", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "mp5": 1}, "spirit_healer_mp5",
     "Isselt's own, with the crystal still growing out of the lining. It doesn't hurt. That's the worst of it.", None),
    ("Brannoc's Shell-Belt", "waist", "plate", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"parry_rating": 1, "dodge_rating": 1}, "tank_avoid",
     "Grown from the shell that covered Brannoc. Half of it is still trying to cover you.", None),
    ("Grafter's Sash", "waist", "leather", None, "agi_int_hybrid", {"agility": 2, "intellect": 2, "stamina": 1},
     {"attack_power": 1, "healing_power": 1}, "felsworn_hybrid",
     "Every loop holds a graft that was never used. They're labelled in a hand that shakes.", None),
    ("Bracers of the Unwilling Smith", "wrist", "mail", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"nature_spell_power": 1, "fire_spell_power": 1, "crit_chance_spell": 1}, "elemental_schools",
     "Worn by a smith who didn't want the graft. The crystal grew in anyway.", None),
    ("Cloak of the Grafted", "back", "cloth", None, "str_int_hybrid", {"strength": 2, "intellect": 2, "stamina": 1},
     {"crit_chance_physical": 1, "spell_power": 2}, "paladin_dps",
     "Its lining is crystal thread, grown through the weave. It hums when you swing a weapon.", None),
    ("Corvane's Choker of Shards", "neck", "accessory", None, "agi_int_hybrid", {"agility": 2, "intellect": 2,
                                                                                "stamina": 1},
     {"attack_power": 2, "haste": 1}, "hunter_haste",
     "A ring of crystal splinters he cut off himself. He grew them back by morning.", None),
    ("Band of Two Smiths", "ring", "accessory", None, "str_int_hybrid", {"stamina": 3},
     {"dodge_rating": 1, "defense_rating": 1}, "tank_dodge",
     "Two rings grown together into one, a smith's name on each side.", None),
    ("Graft-Knife", "main_hand", None, "dagger", "agi_physical", {"agility": 3, "stamina": 1},
     {"hit_rating": 1, "crit_chance_physical": 1}, "agility_dagger_fast",
     "The knife Corvane opened them with. It's light, it's quick, and it's never been cleaned.", None),
    ("Crystal-Grown Crossbow", "ranged", None, "crossbow", "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "crit_chance_physical": 1}, "agility_crossbow",
     "The stock grew out of a dead smith's bench. The string is crystal thread, and it doesn't fray.", None),
    ("Brannoc's Shell", "off_hand", None, "shield", "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "mp5": 1}, "healer_shield",
     "The shell that grew over Brannoc while he worked. Lighter than steel, and it heals what it covers.", None),
    ("Graft of Two Hands", "trinket", "accessory", None, "agi_physical", {},
     {"attack_power": 3, "hit_rating": 1}, "pet_physical",
     "A little crystal hand. Hold it and something nearby moves when you move.",
     pct("on_crit", 20, 4, "uf_two_hands", "Two Hands", 3, {"damage_dealt_pct": 25},
         "Your critical strikes have a 20% chance to Graft your pets to you: they deal 25% more damage for 3 turns. "
         "Can't happen again for 4 turns.", on_pets=True)),
]

KAED_LOOT = [
    ("Lancer Prime's Greaves", "legs", "mail", None, "agi_physical", {"agility": 3, "stamina": 2},
     {"hit_rating": 1, "armor_penetration_pct": 1}, "agility_armpen_legs",
     "Mail made in a mould, every ring the same. He mirrored whoever he fought, and his legs never tired.", None),
    ("Mirrored Wristguards", "wrist", "plate", None, "str_physical", {"strength": 3, "stamina": 1},
     {"haste": 1, "hit_rating": 1}, "strength_haste_hit",
     "Polished so bright that whoever you face sees themselves first.", None),
    ("Assembly-Line Girdle", "waist", "cloth", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "haste": 1}, "spirit_healer_haste",
     "Stamped out by the hundred for the lancers' menders. This is the only one left.", None),
    ("Lancer's Pennant-Cloak", "back", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "hit_rating": 1}, "caster_hit_back",
     "A pennant off a lance, long enough to wear. The First House's mark is picked out in storm-thread.", None),
    ("Prime's Gorget", "neck", "accessory", None, "str_physical", {"strength": 3, "stamina": 1},
     {"crit_chance_physical": 1, "haste": 1}, "strength_crit_haste",
     "The rank collar of the Lancer Prime. The others on the line had a number. He had a name.", None),
    ("Seal of the Line", "ring", "accessory", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "spell_hit_rating": 1}, "caster_spell_hit",
     "Every lancer in the bay wore one, and every one is engraved with the same face.", None),
    ("Kaedris's Lance", "main_hand", None, "polearm", "str_physical", {"strength": 4, "stamina": 2},
     {"armor_penetration_pct": 1, "crit_chance_physical": 1}, "strength_polearm",
     "Storm-steel, made for a charge. It still pulls forward in your hands.", None),
    ("Mirror-Edge Sabre", "main_hand", None, "sword_1h", "agi_physical", {"agility": 3, "stamina": 1},
     {"crit_chance_physical": 1, "haste": 1}, "agility_sword_fast",
     "A short, fast blade polished to a mirror. Kaedris carried it for when the lance was too long.", None),
    ("Shield of the Mirrored Guard", "off_hand", None, "shield", "str_physical", {"stamina": 3, "strength": 2},
     {"block_value": 2, "parry_rating": 1}, "shield_tank_parry",
     "Its face is a mirror. It gave back half of everything that hit it, and the other half to whoever carried it.",
     None),
    ("Mirror of the Lancer Prime", "trinket", "accessory", None, "str_int_hybrid", {"stamina": 3},
     {"parry_rating": 1, "defense_rating": 1}, "tank_riposte",
     "A disc of polished storm-steel. Look into it during a fight and you'll see the blow coming.",
     proc("on_avoid", 30, 3,
          "When you dodge or parry, a 30% chance to Mirror the blow: a free attack at once. Can't happen again for "
          "3 turns.",
          extra_attack=True)),
]

ILV_LOOT = [
    ("Forgemaster's Scale Smock", "chest", "mail", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "mp5": 1}, "mail_healer_chest",
     "Ilvane worked in this, and mended her golems in it too. The scorch marks are in the shape of hands.", None),
    ("Blueprint Bracers", "wrist", "leather", None, "agi_int_hybrid", {"agility": 2, "intellect": 2, "stamina": 1},
     {"attack_power": 1, "spell_power": 1}, "felsworn_caster_hybrid",
     "Two rolled plans, stiffened and strapped on. One is for a golem. The other has been scratched out.", None),
    ("Reforger's Girdle", "waist", "mail", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"dodge_rating": 1, "block_value": 1}, "tank_mail",
     "Plates that slide over each other like a golem's joints. Ilvane wore it to stand among her work.", None),
    ("Cuffs of the Golem-Wright", "wrist", "plate", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "crit_chance_spell": 1}, "plate_caster",
     "She wrote the golems' orders on the inside of these. Some of the orders are still there.", None),
    ("Cape of the Unbuilt", "back", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"shadow_spell_power": 2, "frost_spell_power": 2}, "shadow_frost",
     "Her apprentices drew on it in chalk. Most of what they drew was never built.", None),
    ("Ilvane's Gauge-Chain", "neck", "accessory", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "crit_chance_spell": 1}, "healer_crit_neck",
     "A chain of little brass gauges, each one reading something different. None of them read zero.", None),
    ("Ring of the Second Reforging", "ring", "accessory", None, "str_physical", {"strength": 3, "stamina": 1},
     {"hit_rating": 1, "attack_power": 2}, "strength_hit",
     "Broken in half and forged back together. The seam is the strongest part.", None),
    ("Ostra's Riveting Hammer", "main_hand", None, "mace_1h", "str_int_hybrid", {"strength": 2, "intellect": 2,
                                                                                "stamina": 1},
     {"spell_power": 1, "crit_chance_physical": 1}, "paladin_mace",
     "A small hammer with a long memory. Every rivet in the Underforge was set with it.", None),
    ("Golem-Wright's Throwing Wedges", "ranged", None, "thrown", "agi_physical", {"agility": 3},
     {"haste": 1, "crit_chance_physical": 1}, "thrower",
     "Iron wedges for splitting a seized joint. They fly true, and they come back with sparks on them.", None),
    ("The Golem-Wright's Ledger", "off_hand", None, "tome", "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "spell_hit_rating": 1}, "caster_held",
     "Every golem she built, with its weight and its weakness. Her handwriting gets smaller toward the end.", None),
    ("Ilvane's Pocket Reforge", "trinket", "accessory", None, "int_caster", {},
     {"spell_power": 2, "healing_power": 2}, "mana_return",
     "A forge the size of a fist. It doesn't make anything. It gives back what you spent.",
     proc("on_damage_or_heal_cast", 12, 4,
          "Your damaging and healing spells have a 12% chance to Reforge, returning 4% of your mana. Can't happen "
          "again for 4 turns.",
          grant_resource={"resource": "mana", "pct_max": 0.04})),
    ("Mended Golem-Heart", "trinket", "accessory", None, "spi_healer", {},
     {"healing_power": 3, "mp5": 1}, "healer_hot",
     "The heart out of a golem she mended a hundred times. It still beats when someone near it is hurt.",
     hot("on_heal_cast", 15, 3, "uf_golem_heart", "Mended", 4, 1.8,
         "Your heals have a 15% chance to leave the ally Mended, healing them again over 4 turns, growing with your "
         "healing power. Can't happen again for 3 turns.")),
]

THRUN_LOOT = [
    ("Crown of the Conduits", "head", "leather", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"spell_power": 2, "haste": 1}, "druid_caster_head",
     "A ring of dead conduit wire bent into a circlet. Lightning still finds its way to it in a storm.", None),
    ("Engine-Shackle Bracers", "wrist", "plate", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"parry_rating": 1, "defense_rating": 1}, "tank_parry_wrist",
     "Cut off the chains that held Thrundvar to its cradle. The links that are left still strain.", None),
    ("Belt of the Hungering Core", "waist", "leather", None, "str_physical", {"strength": 3, "stamina": 2},
     {"hit_rating": 1, "haste": 1}, "leather_strength",
     "A belt of storm-tanned hide round a hungry iron buckle. It pulls tighter after every fight.", None),
    ("Stormwire Cord", "waist", "cloth", None, "int_caster", {"intellect": 3},
     {"nature_spell_power": 1, "arcane_spell_power": 1, "haste": 1}, "nature_arcane",
     "Conduit wire braided into a cord. Your hair stands up when you tie it.", None),
    ("Cloak of the Caged Storm", "back", "cloth", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"crit_chance_physical": 1, "armor_penetration_pct": 1}, "agility_armpen",
     "It billows when there's no wind, and it always billows toward the Engine.", None),
    ("Heart-Wire Pendant", "neck", "accessory", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "haste": 1}, "caster_haste",
     "A coil of wire from the Engine's heart. It's warm, and it's hungry, and it feeds you.", None),
    ("Band of the Engine's Hunger", "ring", "accessory", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "crit_chance_spell": 1}, "healer_crit_ring",
     "A ring of black storm-steel. It drinks the light around it, but it gives the hurt their colour back.", None),
    ("Thrundvar's Conduit-Edge", "main_hand", None, "sword_2h", "str_physical", {"strength": 4, "stamina": 2},
     {"crit_chance_physical": 2, "hit_rating": 1}, "strength_sword_slow",
     "A greatsword cut from a conduit blade. Lightning runs down the fuller when it swings.", None),
    ("Engine-Breaker's Bow", "ranged", None, "bow", "agi_physical", {"agility": 3, "stamina": 1},
     {"crit_chance_physical": 1, "attack_power": 2}, "agility_bow",
     "Strung with conduit wire and bent from the Engine's cradle arm. It cracks like thunder.", None),
    ("Storm-Axe of the First House", "main_hand", None, "axe_1h", "agi_physical", {"agility": 3, "stamina": 1},
     {"haste": 1, "attack_power": 2}, "agility_axe",
     "A sky smith's hatchet, quick and bright, with a storm in the head of it.", None),
    ("Totem of the Caged Storm", "ranged", None, "totem", "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "crit_chance_spell": 1}, "shaman_relic",
     "A little iron cage with a spark trapped in it. When you call lightning, it answers too.",
     proc("on_damage_cast", 12, 4,
          "Your damaging spells have a 12% chance to Arc, striking up to three other enemies for 40% as much as "
          "nature damage. Can't happen again for 4 turns.",
          splash_damage={"pct": 0.4, "school": "nature", "max_targets": 3})),
    ("The Engine's Hunger", "trinket", "accessory", None, "str_physical", {},
     {"attack_power": 3, "haste": 1}, "physical_leech",
     "A shard of the Engine's core. It feeds on what you hit, and shares.",
     proc("on_weapon_swing", 15, 3,
          "Your attacks have a 15% chance to Feed, healing you for 30% of the damage they deal. Can't happen again "
          "for 3 turns.",
          leech_pct=0.3)),
]

TRASH_EPICS = [
    ("Seal-Warden's Spike", "main_hand", None, "dagger", "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "spell_penetration": 1}, "caster_dagger",
     "A rune spike the Kharad drove into the seal's joints. It still wants to be driven into something."),
    ("Thunderhall Hound's Collar", "neck", "accessory", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"hit_rating": 1, "attack_power": 2}, "agility_hit_neck",
     "A spiked collar with a bell that rings only when the hound is about to bite."),
    ("Bombardier's Fuse-Wand", "ranged", None, "wand", "int_caster", {"intellect": 2, "stamina": 1},
     {"fire_spell_power": 1, "shadow_spell_power": 1, "crit_chance_spell": 1}, "fire_shadow_wand",
     "A fuse that never finishes burning. Point it and something else does."),
    ("Ghost-Smith's Gloves", "hands", "plate", None, "str_physical", {"strength": 3, "stamina": 2},
     {"crit_chance_physical": 1, "haste": 1}, "strength_hands",
     "You can see your fingers through them in the right light. The ghost who wore them never noticed he was dead."),
    ("Hunger-Wrought Maul", "main_hand", None, "mace_2h", "agi_physical", {"agility": 4, "stamina": 2},
     {"dodge_rating": 1, "attack_power": 2}, "bear_mace",
     "A maul the Hunger-Wrought grew out of their own arms. It's lighter than it should be."),
    ("Choir-Singer's Shawl", "back", "cloth", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "haste": 1}, "healer_back",
     "Grey wool with a bound singer's knot at the throat. It hums a note you can't quite hear."),
    ("Spark of Living Lightning", "trinket", "accessory", None, "int_caster", {},
     {"spell_power": 3, "crit_chance_spell": 1}, "caster_shield",
     "A spark in a glass bead that never goes out. It crackles when you're about to be hit."),
    ("Molten Shard Signet", "ring", "accessory", None, "agi_int_hybrid", {"agility": 2, "intellect": 2,
                                                                         "stamina": 1},
     {"attack_power": 1, "spell_power": 1}, "tinker_ring",
     "A ring of cooled melt with a shard of crystal still hot at its heart."),
]
TRASH_PROCS = {
    "Spark of Living Lightning": pct("on_damage_cast", 10, 5, "uf_living_spark", "Living Spark", 3,
                                     {"damage_dealt_pct": 5},
                                     "Your damaging spells have a 10% chance to wake the Living Spark: 5% more damage "
                                     "and a ward that absorbs 5% of your health for 3 turns. Can't happen again for 5 "
                                     "turns.", absorb_pct_max_health=0.05),
}

MATERIAL = {"item_id": "storm_forged_ingot", "name": "Storm-Forged Ingot", "rarity": "rare", "sell_price": 1400,
            "icon_id": "storm_forged_ingot",               # sheet RM1 (claude/raid_materials_icon_prompt.md)
            "description": "A bar of the First House's storm-steel, still faintly charged. It hums against your "
                           "palm like a bee in a closed hand."}

#: speeds that differ from the type's usual, for the weapons named fast or slow above
FAST, SLOW = 0.8, 1.2
SPEED_OF = {"agility_fist_fast": FAST, "agility_dagger_fast": FAST, "agility_sword_fast": FAST,
            "healer_mace_fast": FAST, "strength_crit_slow": SLOW, "strength_haste_slow": SLOW,
            "strength_sword_slow": SLOW}


def _make(row, ta, tw):
    d = make(row, ta, tw)
    f = SPEED_OF.get(d.get("identity"))
    if f and d.get("attack_speed"):
        d["attack_speed"] = round(d["attack_speed"] * f, 1)
        for k in ("weapon_damage_min", "weapon_damage_max"):
            d[k] = int(round(d[k] * f))
    # the curve's own say on armour and on damage for the weapon's speed, so a fast or slow one lands on it exactly
    sys.path.insert(0, str(ROOT / "tools"))
    from curve_pass import fix_armour
    fix_armour(d)
    return d


def build():
    ta, tw = _templates()
    out = {"_notes": "The Underforge of the First House, the Celestial raid (tools/build_underforge_loot.py). Each boss "
                     "drops three of its pool a kill, Thrundvar two and the T1 chest token; Lancer Prime Kaedris is "
                     "optional. The trash has its own eight epics and the Storm-Forged Ingot."}
    for boss, rows in ((SKARN, SKARN_LOOT), (VEY, VEY_LOOT), (SENT, SENT_LOOT), (CALYX, CALYX_LOOT),
                       (CORV, CORV_LOOT), (KAED, KAED_LOOT), (ILV, ILV_LOOT), (THRUN, THRUN_LOOT)):
        out[boss] = [_make(r, ta, tw) for r in rows]
    trash = []
    for r in TRASH_EPICS:
        d = _make(r + (TRASH_PROCS.get(r[0]),), ta, tw)
        trash.append(d)
    out["_trash_epics"] = trash
    out["_material"] = MATERIAL
    names = [d["name"] for k, v in out.items() if isinstance(v, list) for d in v]
    if len(names) != len(set(names)):
        raise SystemExit("two Underforge items share a name")
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tok = json.loads(TOKENS.read_text(encoding="utf-8"))
    for boss, slots in TOKEN_SLOTS.items():
        tok["bosses"][boss] = {"tier": "T1", "slots": slots, "guaranteed": True,
                               "types": ["plate", "mail", "leather", "cloth"]}
    for boss in NO_TOKEN:
        tok["bosses"].pop(boss, None)
    TOKENS.write_text(json.dumps(tok, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"The Underforge loot: {len(names)} items written")


if __name__ == "__main__":
    build()
