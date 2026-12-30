#!/usr/bin/env python3
"""Heroic stage 2 (docs/heroic_design.md): the Frontier Mark, the Frontier Quartermasters and what they sell, and one
heroic-only item per dungeon. Idempotent.

    PYTHONPATH=. python3 tools/build_heroic_rewards.py

Kyle, 21 Nov 2026, in order: "Yeah build stage 2"; "the badge vendor can have multiple tabs. We can organize it by
armor slot and type and weapon slot. We will have heroic sales and maybe some more expensive buy only blues"; "Ensure
the vendor is well organized and sleek and sexy. Make the more expensive blues higher ilvl"; "Don't call them badge of
honor. We are Frontier RPG"; "So quartermaster to sell will be in capital cities only. Org, UC, and Auerlion".

THE MARK. Every boss killed on a heroic run drops five Frontier Marks, one a head for a party (world/heroic.MARKS_PER_BOSS). It's a material, so it
stacks in the bag and the quartermasters barter for it (world/vendor_manager: a vendor's `barter`).

THE QUARTERMASTERS, one in each capital: Orgrimmar, the Undercity and Aurelion. Their shelf is tabbed by armour type
and weapon slot (a vendor's `tabs`, ui/screens/vendor_screen.py) and sorted by slot inside each tab. Two lines:
  * the Pathfinder line, item level 66 (a heroic boss's level): every armour slot in all four types, cloaks, necks,
    rings, and a weapon for every hand;
  * the Horizon line, item level 68 and dearer, sold nowhere else: the big armour slots, jewellery and weapons, each in
    the stat mix the Pathfinder piece in that slot doesn't have.

HEROIC-ONLY ITEMS. Each dungeon's last boss (the highest-level boss on its last floor) on a heroic run has a one-in-five chance at an item nothing else drops,
item level 66, worn at 60. The 26 highest dungeons' items wear Kyle's sheet HB1 (tools/slice_heroic_icons.py).

Nothing here goes on the auction house: quartermaster gear and heroic-only items are bound to whoever earned them
(world/market/goods._secret_names, world/market/catalog.py).
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

OUT = ROOT / "data/items/heroic_rewards.json"
MATS = ROOT / "data/gathering/materials.json"
VENDORS = ROOT / "data/npcs/vendors.json"
MARK = "frontier_mark"
MARK_DEF = {
    "name": "Frontier Mark",
    "material_type": "reagent",
    "profession": "trade_goods",
    "tier": "endgame",
    "description": "A heavy medallion of bronze and gold, struck for whoever brings down a dungeon's master on a heroic "
                   "run. The Frontier Quartermasters in Orgrimmar, the Undercity and Aurelion trade for nothing else.",
    "stack_limit": 500,
    "vendor_price": 0,
    "sell_price": 0,
    "icon_id": MARK,
}
HEROIC_ILVL = 66
#: THE SHELF'S TWO LINES (Kyle, 4 Dec 2026: "We do need to expand out frontier mark shop. It's beyond trash right now.
#: We can just sell heroics in there sorted by tabs"; "I mean literally buying heroic items. Like any dungeon drop. As
#: they are dropped. Sorted by slot / armor. Ensure that this makes sense"; "We will have an option for heroic, then
#: one for frontier (some more expensive ilvl 69 purples) which are custom").
#:   HEROIC    every boss drop of every heroic dungeon, exactly as it drops on a heroic run (world/atlas.drop_item:
#:             the authored piece rebuilt at item level 66), and each dungeon's heroic-only item. Never a hidden
#:             level's boss (those stay hidden), never a named epic or a set token (they're their own systems).
#:   FRONTIER  the quartermasters' own pieces, the old Pathfinder and Horizon looks, now item level 69 epics: above
#:             Exalted rep and T1 (68), under Cairne (71). Dearer, as they should be.
FRONTIER_ILVL = 69
#: marks by slot. A heroic run pays one per boss (three or four a dungeon, each dungeon once a market day), so a heroic
#: piece is a run or a few, and a Frontier epic is most of a week's heroics
#: (Kyle, 4 Dec 2026: "Price according to slot bro. 2H is 1H and OH. Chest more than boots etc. Logic") - the big
#: pieces cost most, then shoulders, gloves and boots, then belt and the small slots; a two-hander is exactly a
#: one-hander plus an off-hand. Frontier is two and a half times Heroic, the same ladder.
HEROIC_PRICE = {"chest": 25, "legs": 25, "head": 25, "shoulder": 20, "hands": 18, "feet": 18, "waist": 15,
                "wrist": 12, "neck": 15, "back": 15, "ring": 15, "trinket": 22, "ranged": 18,
                "main_hand": 30, "off_hand": 20}
HEROIC_PRICE["two_hand"] = HEROIC_PRICE["main_hand"] + HEROIC_PRICE["off_hand"]
FRONTIER_PRICE = {k: int(round(v * 2.5)) for k, v in HEROIC_PRICE.items()}
TWO_HANDED = {"staff", "sword_2h", "axe_2h", "mace_2h", "polearm"}
LINES = [["heroic", "Heroic"], ["frontier", "Frontier"]]
HEROIC_ONLY_CHANCE = 0.2

#: stat template -> the crafting identity that writes it (tools/build_crafted_gear.IDENTITIES)
IDENT = {"int_caster": "caster", "spi_healer": "healer", "agi_physical": "agility", "agi_int_hybrid": "hunter",
         "str_physical": "strength", "str_int_hybrid": "crusader"}
NOUN = {("cloth", "head"): "Hood", ("cloth", "shoulder"): "Mantle", ("cloth", "chest"): "Robe",
        ("cloth", "hands"): "Handwraps", ("cloth", "waist"): "Cord", ("cloth", "legs"): "Leggings",
        ("cloth", "feet"): "Slippers", ("cloth", "wrist"): "Cuffs",
        ("leather", "head"): "Cap", ("leather", "shoulder"): "Shoulderpads", ("leather", "chest"): "Jerkin",
        ("leather", "hands"): "Grips", ("leather", "waist"): "Belt", ("leather", "legs"): "Breeches",
        ("leather", "feet"): "Boots", ("leather", "wrist"): "Bracers",
        ("mail", "head"): "Coif", ("mail", "shoulder"): "Spaulders", ("mail", "chest"): "Hauberk",
        ("mail", "hands"): "Gauntlets", ("mail", "waist"): "Girdle", ("mail", "legs"): "Legguards",
        ("mail", "feet"): "Treads", ("mail", "wrist"): "Wristguards",
        ("plate", "head"): "Helm", ("plate", "shoulder"): "Pauldrons", ("plate", "chest"): "Breastplate",
        ("plate", "hands"): "Gauntlets", ("plate", "waist"): "Waistguard", ("plate", "legs"): "Legplates",
        ("plate", "feet"): "Sabatons", ("plate", "wrist"): "Vambraces"}
SLOTS = ("head", "shoulder", "chest", "hands", "waist", "legs", "feet", "wrist")
#: THE FRONTIER LINE (Kyle, 4 Dec 2026: "Show me the frontier gear? ... It must be varied and appealing. Unique
#: trinkets are always great, or cloaks or rings/necklace"; "Give epics better names"; "These should not be dropable.
#: Only bought"). Item level 69 epics sold by the quartermasters and nowhere else: no loot table, shelf or chest
#: holds one (tools/qa_heroic_rewards.py checks). Three sets in each armour type (two in cloth), a full eight pieces
#: each, then named cloaks, necks, rings, trinkets that do something, and a weapon for every hand.
#: set word -> (armour type, crafting identity, flavour)
SETS = {
    "Starwake": ("cloth", "caster_crit", "Silk woven on a loom that only runs under a clear night sky. The thread "
                                         "keeps a little of the starlight it was spun in."),
    "Hearthlight": ("cloth", "high_healer", "Cut for the healers who keep a camp alive through the long nights, "
                                            "and warm the way a kitchen fire is warm."),
    "Duskrunner": ("leather", "rogue_crit", "Oiled black hide that doesn't creak, made for people who'd rather "
                                            "nobody heard them coming."),
    "Wildreach": ("leather", "wildheart", "Hide from the far plains, stitched with charms that the wind seems to "
                                          "like."),
    "Briarguard": ("leather", "bear", "Layered hide over a lining of ironwood bark. It's turned claws bigger than "
                                     "any you'll meet."),
    "Trailwarden": ("mail", "hunter", "Close-linked mail that turns a blade and still lets you draw a bow all day."),
    "Rainsong": ("mail", "tide_healer", "Every ring was quenched in rainwater. When it's wet, you can hear it "
                                        "hum."),
    "Stormcaller": ("mail", "storm", "Copper threaded through the links, so the lightning knows where it's "
                                     "welcome."),
    "Ironvow": ("plate", "strength_crit", "Heavy plate stamped with an oath nobody who wears it has broken yet."),
    "Sunhallow": ("plate", "plate_healer", "Gilded plate that holds the morning light longer than it should."),
    "Stonewall": ("plate", "tank", "Plate built to stand in a dungeon's doorway and not move, however much comes "
                                   "through it."),
}
#: Armour lines added after the shelf's first build. They're authored after everything else, so the icon palette hands
#: every older piece the same picture it always had.
LATE_SETS = {
    # Kyle, 4 Dec 2026: the Barbarians' leather strength line, the one armour niche the shelf didn't sell
    "Tuskbreaker": ("leather", "strength_hit", "Thick hide off something that charged, cured over a smoky fire and "
                                           "studded with iron wherever the blows tend to land."),
}
#: the named pieces: (name, slot, kind, armour or weapon type or None, crafting identity, flavour, proc or use)
PROC_AP = {"trigger": "on_crit", "chance": 15, "icd": 4,
           "apply_effect": {"effect_id": "fq_ember_first_camp", "name": "First Camp's Fire", "effect_type": "buff",
                            "duration": 3, "stat_mods": {"attack_power": 58}, "on_target": False},
           "describe": "Your critical strikes have a chance to grant 58 attack power for 3 turns."}
UNIQUE = [
    # ---- trinkets: every one of them does something, and the thing it does suits its stats
    ("Lodestar of the Far Road", "trinket", "armor", None, "caster",
     "A compass needle sealed in glass that points at whatever you're about to burn.",
     ("proc", {"trigger": "on_damage_cast", "chance": 10, "icd": 4,
               "apply_effect": {"effect_id": "fq_lodestar", "name": "True North", "effect_type": "buff",
                                "duration": 3, "stat_mods": {"spell_power": 40}, "on_target": False},
               "describe": "Your damaging spells have a chance to grant 40 spell power for 3 turns."})),
    ("Hourglass of the Long March", "trinket", "armor", None, "haste_caster",
     "The sand inside runs uphill when you turn it over. Nobody at the quartermaster's will say why.",
     ("use", {"is_instant": True, "cooldown": 10, "effect_type": "buff", "duration": 3,
              "stat_mods": {"spell_power": 55}, "name": "Borrowed Time",
              "describe": "Use: gain 55 spell power for 3 turns. A free action, every 10 turns."})),
    ("Ember of the First Camp", "trinket", "armor", None, "agility",
     "A coal from the first fire anyone lit out here. It's never gone cold.", ("proc", PROC_AP)),
    ("Stormglass Shard", "trinket", "armor", None, "hunter_crit",
     "A splinter of glass fused by lightning. It crackles when you swing.",
     ("proc", {"trigger": "on_weapon_swing", "chance": 12, "icd": 3, "damage_flat": 50, "school": "nature",
               "describe": "Your attacks have a chance to strike the target with lightning for 50 nature damage."})),
    ("Trailblazer's Warhorn", "trinket", "armor", None, "strength",
     "One long blast and everyone behind you remembers why they came.",
     ("use", {"is_instant": True, "cooldown": 10, "effect_type": "buff", "duration": 3,
              "stat_mods": {"strength": 34}, "name": "Sound the Advance",
              "describe": "Use: gain 34 strength for 3 turns. A free action, every 10 turns."})),
    ("Lantern of the Lamplighter", "trinket", "armor", None, "high_healer",
     "The lamplighters walked the roads at dusk so nobody got lost. This was the last lamp they carried.",
     ("proc", {"trigger": "on_heal_cast", "chance": 10, "icd": 4,
               "apply_effect": {"effect_id": "fq_lamplighter", "name": "Lamplight", "effect_type": "buff",
                                "duration": 3, "stat_mods": {"healing_power": 65}, "on_target": False},
               "describe": "Your healing spells have a chance to grant 65 healing power for 3 turns."})),
    ("Wellspring Phial", "trinket", "armor", None, "spirit_healer",
     "Water from a spring nobody's found twice. A sip goes a very long way.",
     ("use", {"is_instant": True, "cooldown": 12, "effect_type": "restore_resource",
              "restore_resource_type": "mana", "name": "Drink Deep",
              "ranks": [{"rank": 1, "level_req": 1, "cost": 0, "effect_value": 0, "mana_restore_pct": 12}],
              "describe": "Use: restore 12% of your mana. A free action, every 12 turns."})),
    ("Seed of the Mending Grove", "trinket", "armor", None, "tide_healer",
     "It sprouts a little whenever you heal someone, then shrinks back when nobody's looking.",
     ("proc", {"trigger": "on_heal_cast", "chance": 10, "icd": 4, "splash_heal": {"pct": 0.25, "max_targets": 3},
               "describe": "Your heals have a chance to also heal up to three other allies for a quarter as "
                           "much."})),
    ("Cairnstone Aegis", "trinket", "armor", None, "tank",
     "A stone from a cairn on the old border, carved with every name it guarded.",
     ("proc", {"trigger": "on_damage_taken", "chance": 10, "icd": 5,
               "apply_effect": {"effect_id": "fq_cairnstone", "name": "Cairn's Ward", "effect_type": "buff",
                                "duration": 3, "absorb_pct_max_health": 0.07, "stat_mods": {}, "on_target": False},
               "describe": "When you're struck, you have a chance to raise a ward that absorbs 7% of your "
                           "health."})),
    ("Oathkeeper's Sigil", "trinket", "armor", None, "crusader",
     "Pressed into wax by a paladin who walked out here alone and came back with a company.",
     ("use", {"is_instant": True, "cooldown": 10, "effect_type": "buff", "duration": 3,
              "stat_mods": {"attack_power": 50, "healing_power": 40}, "name": "Keep the Oath",
              "describe": "Use: gain 50 attack power and 40 healing power for 3 turns. A free action, every 10 "
                          "turns."})),
    # ---- the stranger ones (Kyle, 4 Dec 2026: "Let's get some more creative ones bro"): each one changes how you
    # play a little rather than adding a number, and every amount in them grows with the wearer's power
    ("Grave-Bell of the Old Mile", "trinket", "armor", None, "void",
     "It rang for every traveller buried along the old mile. Now it rings when you hurt something, and somebody "
     "else gets better.",
     ("proc", {"trigger": "on_damage_cast", "chance": 15, "icd": 3, "school_filter": "shadow",
               "leech_pct": {"pct": 0.3, "smart": True},
               "describe": "Your shadow damage has a chance to send 30% of it to heal your most wounded ally."})),
    ("Thundercloud in a Bottle", "trinket", "armor", None, "storm",
     "A little grey storm sulks inside the glass. Uncork it and it isn't little anymore.",
     ("proc", {"trigger": "on_damage_cast", "chance": 12, "icd": 4,
               "splash_damage": {"pct": 0.5, "school": "nature", "max_targets": 3},
               "describe": "Your damaging spells have a chance to arc to up to three other enemies for half as "
                           "much as nature damage."})),
    ("Moth-Lantern of the Gloaming", "trinket", "armor", None, "fire",
     "The moths inside never burn up. They just wait to be let out.",
     ("proc", {"trigger": "on_crit", "chance": 25, "icd": 4, "school_filter": "fire",
               "apply_effect": {"effect_id": "fq_mothfire", "name": "Moth-Fire", "effect_type": "dot",
                                "duration": 4, "potency": 20, "damage_school": "fire", "power_coef": 0.6,
                                "on_target": True},
               "describe": "Your fire critical strikes have a chance to loose a swarm of burning moths on the "
                           "target, burning it over 4 turns. Grows with your spell power."})),
    ("Duelist's Knot", "trinket", "armor", None, "rogue_crit",
     "A sword-knot from a duelling school that only taught one lesson: let them miss, then answer.",
     ("proc", {"trigger": "on_avoid", "chance": 35, "icd": 3, "extra_attack": True,
               "describe": "When you dodge or parry, you have a chance to strike back at once with a free "
                           "attack."})),
    ("Toll-Penny of the High Road", "trinket", "armor", None, "assassin",
     "The bridge-trolls took a penny from everyone who crossed. This is the one they took back.",
     ("proc", {"trigger": "on_weapon_swing", "chance": 15, "icd": 3, "leech_pct": 0.35,
               "describe": "Your attacks have a chance to heal you for 35% of the damage they deal."})),
    ("Shepherd's Pipe", "trinket", "armor", None, "high_healer",
     "Its note carries a long way, and whoever hears it stands a little straighter.",
     ("proc", {"trigger": "on_heal_cast", "chance": 12, "icd": 3,
               "apply_effect": {"effect_id": "fq_shepherds_toll", "name": "Shepherd's Toll", "effect_type": "hot",
                                "duration": 4, "heal_total": 80, "heal_power_coef": 0.5, "on_healed": True,
                                "on_target": False},
               "describe": "Your heals have a chance to leave the Shepherd's Toll on the ally you healed, healing "
                           "them again over 4 turns. Grows with your healing power."})),
    ("Last Light of a Dying Star", "trinket", "armor", None, "caster_crit",
     "A splinter of a star that went out. It drinks in whatever it watches die.",
     ("proc", {"trigger": "on_kill", "chance": 100, "icd": 2,
               "grant_resource": {"resource": "mana", "pct_max": 0.08},
               "describe": "When an enemy dies to your attack, you drink in its last light and restore 8% of your "
                           "mana."})),
    ("Rimeheart of the Frozen Warden", "trinket", "armor", None, "shield_tank",
     "A heart of blue ice cut from a warden who stood at a gate for a hundred winters.",
     ("proc", {"trigger": "on_damage_taken", "chance": 12, "icd": 4,
               "shield_pct": {"pct": 0.6, "name": "Rime Shell", "duration": 3},
               "describe": "When you're struck, you have a chance to freeze over, absorbing damage equal to 60% of "
                           "the blow you just took."})),
    ("Crow-Caller's Feather", "trinket", "armor", None, "hunter_crit",
     "Hold it up and the crows come. They're not fussy about which enemy they pick at.",
     ("proc", {"trigger": "on_crit", "chance": 20, "icd": 4,
               "splash_damage": {"pct": 0.35, "school": "physical", "max_targets": 2},
               "describe": "Your critical strikes have a chance to send crows at up to two other enemies, tearing "
                           "them for 35% as much."})),
    ("Rallying Pennant of the Vanguard", "trinket", "armor", None, "strength_crit",
     "Tied to the spear of whoever led the charge. Nobody ever wanted to be the one who untied it.",
     ("proc", {"trigger": "on_kill", "chance": 100, "icd": 4, "heal_flat": 60, "power": "health",
               "heal_power_coef": 0.05,
               "apply_effect": {"effect_id": "fq_rally", "name": "Rally", "effect_type": "buff", "duration": 3,
                                "stat_mods": {"attack_power": 90}, "on_target": False},
               "describe": "When you land a killing blow, you rally: heal for 60 and gain 90 attack power for 3 "
                           "turns."})),
    # a bear or beetle tank's trinket (Kyle, 4 Dec 2026: "Build one for bear/beetle tank. So agi/defense/dodge")
    ("Den-Mother's Tooth", "trinket", "armor", None, "feral_guard",
     "Pulled from the jaw of the oldest bear in the high woods. She lived that long by letting them swing, and "
     "getting harder to hurt every time they missed.",
     ("proc", {"trigger": "on_dodge", "chance": 50, "icd": 1,
               "grant_resource": {"resource": "rage", "amount": 5},
               "apply_effect": {"effect_id": "fq_den_mother", "name": "Thickened Hide", "effect_type": "buff",
                                "duration": 4, "max_stacks": 5, "stat_mods": {"armor_pct": 3},
                                "on_target": False},
               "describe": "When you dodge, you have a chance to gain 5 rage and thicken your hide, raising your "
                           "armour by 3% for 4 turns. Stacks up to 5 times."})),
    # pets, heals over time and damage over time (Kyle, 4 Dec 2026: "a spell pet one for necromancer / stormbringer
    # etc and physical pet one too. Also resto druid / vizier hot Healer. Or a dot dps")
    ("Phylactery of Bound Spirits", "trinket", "armor", None, "caster",
     "Whatever's trapped in the skull hums when your servants fight, and they fight harder for hearing it.",
     ("proc", {"trigger": "on_damage_cast", "chance": 15, "icd": 4,
               "apply_effect": {"effect_id": "fq_bound_spirits", "name": "Bound Fury", "effect_type": "buff",
                                "duration": 3, "stat_mods": {"damage_dealt_pct": 25}, "on_pets": True},
               "describe": "Your damaging spells have a chance to drive your pets into a fury, raising the damage "
                           "they deal by 25% for 3 turns."})),
    ("Packleader's Collar", "trinket", "armor", None, "hunter",
     "Taken off the first wolf that ever followed a frontier hunter home. The pack still knows the smell of it.",
     ("proc", {"trigger": "on_crit", "chance": 20, "icd": 4,
               "apply_effect": {"effect_id": "fq_packleader", "name": "Pack Frenzy", "effect_type": "buff",
                                "duration": 3, "stat_mods": {"damage_dealt_pct": 25}, "on_pets": True},
               "describe": "Your critical strikes have a chance to send your pets into a frenzy, raising the "
                           "damage they deal by 25% for 3 turns."})),
    ("Unwithering Bloom", "trinket", "armor", None, "healer",
     "A flower from a glade where nothing's ever died. It opens a little wider every time something mends.",
     ("proc", {"trigger": "on_heal_cast", "chance": 10, "icd": 2, "ticks_only": True, "smart_heal_pct": 100,
               "describe": "Each tick of your heals over time has a chance to bloom, healing your most wounded ally "
                           "for as much again."})),
    ("Rot-Heart of the Mire", "trinket", "armor", None, "void",
     "It still beats, slowly, and everything near it starts to go soft.",
     ("proc", {"trigger": "on_damage_cast", "chance": 10, "icd": 2, "ticks_only": True,
               "splash_damage": {"pct": 1.0, "school": "same", "max_targets": 2},
               "describe": "Each tick of your damage over time has a chance to spread, dealing that tick again to "
                           "up to two other enemies."})),
    # ---- cloaks
    ("Cloak of Falling Stars", "back", "armor", None, "caster_crit",
     "Dark blue wool stitched with silver. Now and then one of the stitches falls.",
     ("proc", {"trigger": "on_damage_cast", "chance": 6, "icd": 5, "damage_flat": 90, "school": "arcane",
               "describe": "Your damaging spells have a chance to call down a falling star on the target for 90 "
                           "arcane damage."})),
    ("Mantle of the Long Night", "back", "armor", None, "assassin",
     "The colour of the sky an hour before dawn, which is when the people who wore it did their work.", None),
    ("Drape of the Quiet Shore", "back", "armor", None, "tide_healer",
     "Sea-grey linen that smells of salt for years. It calms whoever's lying under it.", None),
    ("Banner of the Last Outpost", "back", "armor", None, "strength_hit",
     "Cut down from the flagpole of an outpost that held. The stitching's been mended a dozen times.", None),
    ("Pelt of the Pale Stalker", "back", "armor", None, "bear",
     "A white cat's pelt from the high steppe. It's still warm, and it's always a little too heavy.", None),
    ("Windrider's Shawl", "back", "armor", None, "hunter",
     "Light as a feather and cut to stay out of the bowstring's way.", None),
    # ---- necks
    ("Locket of the Starwell", "neck", "armor", None, "arcane",
     "There's a tiny night sky inside, and it isn't the one above you.", None),
    ("Choker of the Ashen Pass", "neck", "armor", None, "strength_hit",
     "Black iron links taken off a gate that burned. They still smell of smoke.", None),
    ("Pendant of the Wayside Shrine", "neck", "armor", None, "high_healer",
     "Travellers used to leave these at roadside shrines. This one was left for you.", None),
    ("Fang of the Alpha", "neck", "armor", None, "feral",
     "One tooth on a leather cord. The rest of the pack keeps its distance from whoever wears it.", None),
    ("Torc of the Unbowed", "neck", "armor", None, "tank",
     "A heavy bronze torc. It's said nobody who wore it ever knelt to anyone.",
     ("proc", {"trigger": "on_block", "chance": 20, "icd": 4, "heal_flat": 60,
               "describe": "When you block, you have a chance to heal for 60."})),
    # ---- rings
    ("Band of the Endless Road", "ring", "armor", None, "traveller",
     "Worn smooth on the inside by a hand that never stopped walking.", None),
    ("Signet of the Seventh Gate", "ring", "armor", None, "precise_caster",
     "Six gates fell before the seventh held. This was its warden's ring.", None),
    ("Ember-Glass Loop", "ring", "armor", None, "battlemage",
     "A band of red glass with a slow fire moving inside it.", None),
    ("Knot of Wild Thorns", "ring", "armor", None, "wildheart",
     "Living briar, twisted into a ring. It doesn't prick the person it likes.", None),
    ("Ironbark Seal", "ring", "armor", None, "tank_any",
     "Ironwood polished harder than steel, with a seal cut into its face.", None),
    ("Tidebound Pearl", "ring", "armor", None, "healer_stam",
     "A grey pearl set in silver. It's always cool, and it's always a little damp.", None),
    ("Gravel-Oath Band", "ring", "armor", None, "strength_hit",
     "Two scouts swore an oath on a handful of gravel and pressed it into this band.", None),
    ("Ring of Hollow Shadows", "ring", "armor", None, "dark_haste",
     "Black stone that drinks the light around it. Your hand looks a little thinner when you wear it.", None),
    # ---- weapons, one for every hand
    ("Starfall Spire", "main_hand", "weapon", "staff", "caster_crit",
     "A staff of black wood topped with a stone that fell out of the sky still burning.", None),
    ("Wellspring Crook", "main_hand", "weapon", "staff", "high_healer",
     "A shepherd's crook cut from a willow that grew over a spring. It's never dry to the touch.", None),
    ("Breaker of the Last Wall", "main_hand", "weapon", "sword_2h", "strength_crit",
     "Forged to open a wall that wouldn't fall. It fell.", None),
    ("Ridgecleaver", "main_hand", "weapon", "axe_2h", "strength",
     "An axe heavy enough that the smith who made it needed help lifting it off the anvil.", None),
    ("Skyline Halberd", "main_hand", "weapon", "polearm", "strength_hit",
     "Long enough to reach the horizon, or near enough. The blade's edge never seems to dull.", None),
    ("Mountainfall Maul", "main_hand", "weapon", "mace_2h", "bruiser",
     "Its head is a single stone that rolled down a mountain and didn't stop until someone caught it.", None),
    ("Duskfang Saber", "main_hand", "weapon", "sword_1h", "rogue_crit",
     "A curved blade that catches the last light of the day and keeps it.", None),
    ("Trailcutter Hatchet", "main_hand", "weapon", "axe_1h", "agility",
     "Built to clear a path through anything, and it's not fussy about what.", None),
    ("Sceptre of the Lantern-Bearer", "main_hand", "weapon", "mace_1h", "healer",
     "A light burns in the cage at its head. It's never needed oil.", None),
    ("Emberglass Kris", "main_hand", "weapon", "dagger", "fire",
     "A wavy blade of red glass. It hisses in the rain.", None),
    ("Whisper of the Pass", "main_hand", "weapon", "dagger", "assassin",
     "A thin dagger made for one quick word in the dark.", None),
    ("Talons of the Steppe", "main_hand", "weapon", "fist_weapon", "rogue_crit",
     "Three hooked blades on a leather grip, after the hawks that hunt the high steppe.", None),
    ("Wall of the Far Gate", "off_hand", "weapon", "shield", "shield_tank",
     "The last gate on the old border was a shield like this one, and nothing got past it.", None),
    ("Sunward Aegis", "off_hand", "weapon", "shield", "crusader",
     "A gilded shield with a sunburst on its face. It's warm even in the snow.", None),
    # four more shields (Kyle, 4 Dec 2026: "Caster dps (crit based) Healer, tanks, agi shield (tinkerer lol)")
    ("Aegis of the Seventh Star", "off_hand", "weapon", "shield", "caster_crit",
     "A shield of black glass with seven silver stars set in it. Hit it and they flare.", None),
    ("Ward of the Mending Hearth", "off_hand", "weapon", "shield", "healer",
     "Round and plain, painted with a hearth fire. Whoever stands behind it feels warmer.", None),
    ("Bulwark of the Unbroken Line", "off_hand", "weapon", "shield", "tank",
     "The line held at the last ford because the woman with this shield didn't take a step back.", None),
    ("Cogwork Kite-Shield", "off_hand", "weapon", "shield", "agility",
     "A gnomish shield with a clockwork rim that spins when it's hit. Nobody's sure it needs to.", None),
    ("Atlas of Unmapped Stars", "off_hand", "weapon", "tome", "arcane",
     "Every page is a chart of sky nobody's sailed under yet.", None),
    ("Book of Roadside Prayers", "off_hand", "weapon", "tome", "spirit_healer",
     "Prayers written by travellers in every hand and language, and every one of them was answered.", None),
    ("Longshot of the Open Plains", "ranged", "weapon", "bow", "hunter_crit",
     "A plainsman's bow, long enough to reach the next hill.", None),
    ("Thunderstride Rifle", "ranged", "weapon", "gun", "hunter_precise",
     "A dwarf-made rifle with a voice you'll hear across a valley.", None),
    ("Ironwind Arbalest", "ranged", "weapon", "crossbow", "agility",
     "A steel-limbed crossbow that takes a winch to draw and a mountain to stop.", None),
    ("Cinder Rod of the Wastes", "ranged", "weapon", "wand", "fire",
     "A blackened rod that spits sparks whenever it's pointed at something.", None),
    ("Dewlight Wand", "ranged", "weapon", "wand", "healer",
     "A slim wand of pale wood. A bead of dew always clings to its tip.", None),
]


#: an identity the crafting table doesn't have: the feral tank who lives on agility, defense and dodge
FERAL_GUARD = ({"stamina": 0.3, "agility": 0.3, "defense_rating": 0.2, "dodge_rating": 0.2}, "agi_physical")
#: More leans, so no two pieces of the 60 endgame read the same (Kyle, 4 Dec 2026: "then make sure things are
#: different bro"). Spell crit is the healer's crit stat (combat/abilities.py), haste works for anyone.
EXTRA_IDENTS = {
    "healer_crit": ({"healing_power": 0.5, "intellect": 0.2, "crit_chance_spell": 0.3}, "spi_healer"),
    "healer_haste": ({"healing_power": 0.5, "intellect": 0.25, "haste": 0.25}, "spi_healer"),
    "healer_stam": ({"healing_power": 0.5, "stamina": 0.3, "intellect": 0.2}, "spi_healer"),
    "crusader_crit": ({"attack_power": 0.35, "strength": 0.25, "intellect": 0.2, "crit_chance_physical": 0.2},
                      "str_int_hybrid"),
    "hunter_haste": ({"attack_power": 0.4, "agility": 0.3, "haste": 0.3}, "agi_physical"),
    "healer_deep": ({"healing_power": 0.45, "mp5": 0.3, "spirit": 0.25}, "spi_healer"),
    "healer_bright": ({"healing_power": 0.45, "spirit": 0.25, "crit_chance_spell": 0.3}, "spi_healer"),
    "tank_block": ({"stamina": 0.5, "defense_rating": 0.3, "block_value": 0.2}, "str_physical"),
    "hunter_keen": ({"attack_power": 0.35, "agility": 0.3, "intellect": 0.2, "crit_chance_physical": 0.15},
                    "agi_int_hybrid"),
}
#: A jewellery set's second ring leans a different way from its first, and from every other ring on the shelf, so
#: the pair isn't one ring twice.
SECOND_RING = {"fq_starcrossed": "haste_caster", "fq_hearthkeeper": "healer_haste", "fq_bloodline": "agility",
               "fq_oathstone": "tank_weapon", "fq_stillwater": "arcane", "fq_hollow_chorus": "hex",
               "fq_cinderborn": "sturdy_caster", "fq_thunderhead": "nature", "fq_verdant": "high_healer",
               "fq_tidecaller": "healer_deep", "fq_lightbearer": "healer_bright", "fq_shieldwall": "tank_block",
               "fq_thickhide": "bear", "fq_ironjaw": "strength", "fq_longwatch": "hunter_haste",
               "fq_dawnward": "crusader_crit", "fq_beastbond": "hunter_keen", "fq_binders_covenant": "spirit_caster"}



#: JEWELLERY SETS (Kyle, 4 Dec 2026: "set (bonuses) for rings / necklace"; then "another 8-12 unique sets ... options
#: for other casters, healers, tank style, and melee and ranged"): a neck and two rings each, one set for
#: each role, two pieces for a stat and all three for something that happens (world/gear_sets.py runs them)
JEWEL_SETS = {
    "fq_starcrossed": {
        "name": "The Starcrossed Trinity", "ident": "caster_crit",
        "pieces": [("Starcrossed Choker", "neck", "Three stars on a silver chain, always a little out of line."),
                   ("Starcrossed Band", "ring", "One of the three. It's cold until the other two are near."),
                   ("Starcrossed Signet", "ring", "The last of the three. Line them up and see what happens.")],
        "bonuses": {"2": {"stats": {"spell_power": 30}},
                    "3": {"proc": {"trigger": "on_crit", "chance": 100, "icd": 2,
                                   "grant_resource": {"resource": "mana", "pct_max": 0.04},
                                   "describe": "Your critical strikes line up the stars and return 4% of your "
                                               "mana."}}}},
    "fq_hearthkeeper": {
        "name": "The Hearthkeeper's Circle", "ident": "spirit_healer",
        "pieces": [("Hearthkeeper's Locket", "neck", "A lock of hair from everyone the hearthkeeper ever "
                                                     "nursed back to their feet."),
                   ("Hearthkeeper's Ring", "ring", "Warm, like a hand on your shoulder."),
                   ("Hearthkeeper's Band", "ring", "Worn thin by years of kneeling beside cots.")],
        "bonuses": {"2": {"stats": {"healing_power": 45}},
                    "3": {"proc": {"trigger": "on_heal_cast", "chance": 15, "icd": 4,
                                   "apply_effect": {"effect_id": "fq_hearthward", "name": "Hearthward",
                                                    "effect_type": "buff", "duration": 3, "stat_mods": {},
                                                    "absorb_pct_max_health": 0.06, "on_target": False,
                                                    "on_healed": True},
                                   "describe": "Your heals have a chance to leave a Hearthward on the ally you "
                                               "healed, absorbing 6% of their health."}}}},
    "fq_bloodline": {
        "name": "The Bloodline of the Pack", "ident": "rogue_crit",
        "pieces": [("Bloodline Fang-Torc", "neck", "A torc strung with the teeth of a pack that hunted together "
                                                   "for nine generations."),
                   ("Bloodline Claw Ring", "ring", "A curved claw bent round into a ring."),
                   ("Bloodline Bone Ring", "ring", "Carved from the alpha's last bone, so the pack runs with "
                                                   "you.")],
        "bonuses": {"2": {"stats": {"attack_power": 50}},
                    "3": {"proc": {"trigger": "on_crit", "chance": 15, "icd": 4, "extra_attack": True,
                                   "describe": "Your critical strikes have a chance to bring the pack in with "
                                               "you, granting a free attack at once."}}}},
    "fq_oathstone": {
        "name": "The Oathstone Bond", "ident": "tank",
        "pieces": [("Oathstone Gorget", "neck", "A slab of grey stone on an iron collar, carved with an oath "
                                                "to stand."),
                   ("Oathstone Ring", "ring", "A stone ring that gets heavier when you think about running."),
                   ("Oathstone Seal", "ring", "The seal that sealed the oath. It's never come off a hand that "
                                              "broke it.")],
        "bonuses": {"2": {"stats": {"defense_rating": 15, "stamina": 15}},
                    "3": {"proc": {"trigger": "on_damage_taken", "chance": 10, "icd": 5,
                                   "apply_effect": {"effect_id": "fq_oath_holds", "name": "The Oath Holds",
                                                    "effect_type": "buff", "duration": 3,
                                                    "stat_mods": {"armor_pct": 10}, "on_target": False},
                                   "describe": "When you're struck, you have a chance to hold the oath, raising "
                                               "your armour by 10% for 3 turns."}}}},
    "fq_stillwater": {
        "name": 'The Lens of Stillwater', "ident": "arcane_crit",
        "pieces": [('Stillwater Pendant', 'neck', 'A drop of water that never fell, held still in crystal.'), ('Stillwater Loop', 'ring', 'Look through it and the world bends a little.'), ('Stillwater Band', 'ring', 'Clear as a frozen lake, and just as cold.')],
        "bonuses": {"2": {"stats": {'arcane_spell_power': 45}}, "3": {"proc": {'trigger': 'on_crit', 'chance': 20, 'icd': 4, 'splash_damage': {'pct': 0.4, 'school': 'arcane', 'max_targets': 2}, 'describe': 'Your critical strikes have a chance to refract through the lens, striking up to two other enemies for 40% as much arcane damage.'}}}},
    "fq_hollow_chorus": {
        "name": 'The Hollow Chorus', "ident": "void",
        "pieces": [('Hollow Chorus Choker', 'neck', "You can hear singing when it's quiet. Nobody else can."), ('Hollow Chorus Ring', 'ring', 'One voice of the choir. It wants the others back.'), ('Hollow Chorus Band', 'ring', 'The quietest voice, and the hungriest.')],
        "bonuses": {"2": {"stats": {'shadow_spell_power': 45}}, "3": {"proc": {'trigger': 'on_damage_cast', 'chance': 10, 'icd': 2, 'ticks_only': True, 'leech_pct': 0.5, 'describe': 'Each tick of your damage over time has a chance to drain half of it back to you as health.'}}}},
    "fq_cinderborn": {
        "name": 'The Cinderborn Oath', "ident": "fire",
        "pieces": [('Cinderborn Torc', 'neck', "Forged in a fire that's still burning somewhere under the mountain."), ('Cinderborn Ring', 'ring', "Too hot to hold for long, and you won't want to."), ('Cinderborn Seal', 'ring', 'Pressed into molten rock by someone who swore never to let it cool.')],
        "bonuses": {"2": {"stats": {'fire_spell_power': 45}}, "3": {"proc": {'trigger': 'on_crit', 'chance': 30, 'icd': 4, 'school_filter': 'fire', 'apply_effect': {'effect_id': 'fq_cinderburn', 'name': 'Cinderburn', 'effect_type': 'dot', 'duration': 3, 'potency': 20, 'damage_school': 'fire', 'power_coef': 0.5, 'on_target': True}, 'describe': 'Your fire critical strikes have a chance to set the target smouldering, burning it over 3 turns. Grows with your spell power.'}}}},
    "fq_thunderhead": {
        "name": 'The Thunderhead Accord', "ident": "storm",
        "pieces": [('Thunderhead Amulet', 'neck', 'A bead of storm-glass that flickers before the weather turns.'), ('Thunderhead Ring', 'ring', 'It tingles when you point at something.'), ('Thunderhead Band', 'ring', 'Copper and iron twisted together, so the lightning has somewhere to go.')],
        "bonuses": {"2": {"stats": {'nature_spell_power': 45}}, "3": {"proc": {'trigger': 'on_damage_cast', 'chance': 10, 'icd': 4, 'damage_flat': 80, 'school': 'nature', 'describe': 'Your damaging spells have a chance to call down a lightning strike on the target for 80 nature damage.'}}}},
    "fq_verdant": {
        "name": 'The Verdant Ring', "ident": "healer",
        "pieces": [('Verdant Chain', 'neck', 'A chain of living vine. It blooms when someone near you is healing.'), ('Verdant Ring', 'ring', 'A green ring that smells of rain on leaves.'), ('Verdant Band', 'ring', 'It grows a little every spring. Nobody knows where it gets the gold.')],
        "bonuses": {"2": {"stats": {'healing_power': 45}}, "3": {"proc": {'trigger': 'on_heal_cast', 'chance': 10, 'icd': 2, 'ticks_only': True, 'grant_resource': {'resource': 'mana', 'pct_max': 0.02}, 'describe': 'Each tick of your heals over time has a chance to return 2% of your mana.'}}}},
    "fq_tidecaller": {
        "name": "The Tidecaller's Promise", "ident": "tide_healer",
        "pieces": [("Tidecaller's Shell", 'neck', 'Hold it to your ear and you hear the sea, and something calling back.'), ("Tidecaller's Ring", 'ring', 'Mother-of-pearl, cool and always a little wet.'), ("Tidecaller's Loop", 'ring', "Worn by a shaman who promised the sea she'd send everyone home.")],
        "bonuses": {"2": {"stats": {'healing_power': 30, 'mp5': 6}}, "3": {"proc": {'trigger': 'on_heal_cast', 'chance': 12, 'icd': 3, 'splash_heal': {'pct': 0.3, 'max_targets': 2}, 'describe': 'Your heals have a chance to wash over up to two other allies for 30% as much.'}}}},
    "fq_lightbearer": {
        "name": "The Lightbearer's Vow", "ident": "healer_crit",
        "pieces": [("Lightbearer's Medallion", 'neck', 'A gold sun, worn smooth by a thumb that rubbed it before every prayer.'), ("Lightbearer's Ring", 'ring', 'It glows faintly in the dark, enough to read by.'), ("Lightbearer's Signet", 'ring', 'The seal of an order that swore to carry the light into every dark place.')],
        "bonuses": {"2": {"stats": {'healing_power': 45}}, "3": {"proc": {'trigger': 'on_crit', 'chance': 25, 'icd': 4, 'smart_heal_pct': 50, 'describe': 'Your critical heals and strikes have a chance to send half as much healing to your most wounded ally.'}}}},
    "fq_shieldwall": {
        "name": 'The Shieldwall Covenant', "ident": "shield_tank",
        "pieces": [('Shieldwall Gorget', 'neck', 'Plate links taken from the shoulders of a line that never broke.'), ('Shieldwall Ring', 'ring', 'A band of beaten steel, scarred where a blade caught it.'), ('Shieldwall Signet', 'ring', 'Every member of the wall wore one, and every one of them held.')],
        "bonuses": {"2": {"stats": {'block_value': 30, 'stamina': 15}}, "3": {"proc": {'trigger': 'on_block', 'chance': 20, 'icd': 3, 'damage_flat': 60, 'describe': 'When you block, you have a chance to slam the attacker with your shield for 60 damage.'}}}},
    "fq_thickhide": {
        "name": 'The Thickhide Clan', "ident": "feral_guard",
        "pieces": [('Thickhide Fang-Cord', 'neck', 'Teeth from every bear the clan ever raised, strung on a thong of their hide.'), ('Thickhide Claw Ring', 'ring', "One great claw, bent round. It's still sharp."), ('Thickhide Bone Band', 'ring', "Carved from an old bear's bone, polished by a lifetime of paws.")],
        "bonuses": {"2": {"stats": {'dodge_rating': 15, 'agility': 15}}, "3": {"proc": {'trigger': 'on_dodge', 'chance': 30, 'icd': 3, 'heal_flat': 50, 'describe': 'When you dodge, you have a chance to shake it off and heal for 50.'}}}},
    "fq_ironjaw": {
        "name": 'The Ironjaw Brotherhood', "ident": "strength_crit",
        "pieces": [('Ironjaw Chain', 'neck', 'A heavy chain that once held a gate. It still holds.'), ('Ironjaw Knuckle-Ring', 'ring', 'Made for a fist, and better for hitting than for wearing.'), ('Ironjaw Seal', 'ring', "The brotherhood only had one rule, and it's cut into the face of this ring.")],
        "bonuses": {"2": {"stats": {'strength': 20}}, "3": {"proc": {'trigger': 'on_weapon_swing', 'chance': 12, 'icd': 3, 'apply_effect': {'effect_id': 'fq_deep_wound', 'name': 'Deep Wound', 'effect_type': 'dot', 'duration': 3, 'potency': 20, 'damage_school': 'physical', 'power_coef': 0.3, 'on_target': True}, 'describe': 'Your attacks have a chance to open a deep wound, making the target bleed over 3 turns. Grows with your attack power.'}}}},
    "fq_longwatch": {
        "name": 'The Longwatch Company', "ident": "hunter_precise",
        "pieces": [('Longwatch Whistle-Cord', 'neck', 'The signal whistle of a company that watched the border for a hundred years.'), ('Longwatch Ring', 'ring', 'A thumb-ring, grooved by ten thousand bowstrings.'), ('Longwatch Signet', 'ring', "The company's mark, a single open eye.")],
        "bonuses": {"2": {"stats": {'attack_power': 50}}, "3": {"proc": {'trigger': 'on_crit', 'chance': 15, 'icd': 4, 'extra_attack': True, 'describe': 'Your critical strikes have a chance to let you loose a second shot at once.'}}}},
    "fq_dawnward": {
        "name": 'The Dawnward Compact', "ident": "crusader",
        "pieces": [('Dawnward Pendant', 'neck', 'A sunburst on a chain, warm as the first light over a hill.'), ('Dawnward Ring', 'ring', 'Silver, with a little gold sun set in it.'), ('Dawnward Seal', 'ring', 'The seal of a pact between those who fight and those who mend.')],
        "bonuses": {"2": {"stats": {'attack_power': 30, 'healing_power': 30}}, "3": {"proc": {'trigger': 'on_damage_cast', 'chance': 12, 'icd': 3, 'smart_heal_pct': 30, 'describe': 'Your attacks have a chance to heal your most wounded ally for 30% of the damage they deal.'}}}},
    # pets (Kyle, 4 Dec 2026: "Maybe a pet one too?"): one for the beast-masters, one for the summoners
    "fq_beastbond": {
        "name": "The Beastbond Pact", "ident": "hunter",
        "pieces": [("Beastbond Totem-Cord", "neck", "A cord braided with fur from every animal that's ever "
                                                    "followed you home."),
                   ("Beastbond Ring", "ring", "Your pet sniffs at it, then settles, as if it's been told something."),
                   ("Beastbond Band", "ring", "A ring of carved horn. Animals don't startle near it.")],
        "bonuses": {"2": {"stats": {"attack_power": 50}},
                    "3": {"proc": {"trigger": "on_cast", "chance": 12, "icd": 4,
                                   "apply_effect": {"effect_id": "fq_beastbond", "name": "Beastbond",
                                                    "effect_type": "buff", "duration": 4,
                                                    "stat_mods": {"damage_dealt_pct": 20}, "on_pets": True},
                                   "describe": "Your abilities have a chance to bind you to your pets, raising "
                                               "the damage they deal by 20% for 4 turns."}}}},
    "fq_binders_covenant": {
        "name": "The Binder's Covenant", "ident": "caster",
        "pieces": [("Binder's Phylactery-Chain", "neck", "A tiny bone cage on a chain. Something inside agreed "
                                                         "to serve."),
                   ("Binder's Ring", "ring", "Inscribed with the terms of a pact. The small print is very small."),
                   ("Binder's Seal", "ring", "The seal that closes every binding. It's never been broken.")],
        "bonuses": {"2": {"stats": {"spell_power": 30}},
                    "3": {"proc": {"trigger": "on_cast", "chance": 12, "icd": 4,
                                   "apply_effect": {"effect_id": "fq_binders_covenant", "name": "Covenant Bound",
                                                    "effect_type": "buff", "duration": 4,
                                                    "stat_mods": {"damage_dealt_pct": 20}, "on_pets": True},
                                   "describe": "Your spells have a chance to call on the covenant, raising the "
                                               "damage your summoned servants deal by 20% for 4 turns."}}}},
}

#: CLOAKS THAT DO SOMETHING (Kyle, 4 Dec 2026: "let's get some unique cloaks")
CLOAKS = [
    ("Cloak of the Wandering Fog", "rogue_crit",
     "Grey wool that never quite stops moving, as if there were a breeze only it can feel.",
     {"trigger": "on_avoid", "chance": 30, "icd": 3,
      "apply_effect": {"effect_id": "fq_out_of_fog", "name": "Out of the Fog", "effect_type": "buff",
                       "duration": 2, "stat_mods": {"attack_power": 70}, "on_target": False},
      "describe": "When you dodge or parry, you have a chance to step out of the fog with 70 attack power for 2 "
                  "turns."}),
    ("Mantle of the Ember Wake", "fire",
     "Its hem smoulders. It's never burned through, and it's never gone out.",
     {"trigger": "on_damage_cast", "chance": 12, "icd": 3, "school_filter": "fire",
      "apply_effect": {"effect_id": "fq_ember_wake", "name": "Ember Wake", "effect_type": "dot", "duration": 3,
                       "potency": 15, "damage_school": "fire", "power_coef": 0.4, "on_target": True},
      "describe": "Your fire spells have a chance to leave an Ember Wake on the target, burning it over 3 turns. "
                  "Grows with your spell power."}),
    ("Shroud of the Gravewind", "void",
     "It flutters toward whatever's dying. The spirits it catches go to work for you.",
     {"trigger": "on_kill", "chance": 100, "icd": 3, "leech_pct": {"pct": 0.5, "smart": True},
      "describe": "When an enemy dies to your attack, its spirit heals your most wounded ally for half the blow "
                  "that killed it."}),
    ("Cloak of Mended Wings", "healer",
     "Stitched from the feathers of birds the healers saved. It's lighter than it should be.",
     {"trigger": "on_heal_cast", "chance": 10, "icd": 4,
      "grant_resource": {"resource": "mana", "pct_max": 0.03},
      "describe": "Your heals have a chance to return 3% of your mana."}),
    ("Wolfskin of the Last Winter", "tank_any",
     "The pelt of a wolf that walked out of the worst winter anyone remembers. It's still not cold.",
     {"trigger": "on_damage_taken", "chance": 15, "icd": 4, "heal_flat": 50,
      "describe": "When you're struck, you have a chance to catch a second wind and heal for 50."}),
    ("Stormcloak of the Highest Peak", "storm",
     "Cut on a summit in a thunderstorm. The hairs on your arms stand up when you wear it.",
     {"trigger": "on_crit", "chance": 20, "icd": 4,
      "apply_effect": {"effect_id": "fq_static_charge", "name": "Static Charge", "effect_type": "buff",
                       "duration": 3, "stat_mods": {"haste": 40}, "on_target": False},
      "describe": "Your critical strikes have a chance to charge you, granting 40 haste rating for 3 turns."}),
    ("Banner-Cloak of the Silver Vow", "crusader",
     "A paladin's banner cut down into a cloak after the last stand. It still remembers the charge.",
     {"trigger": "on_damage_or_heal_cast", "chance": 10, "icd": 4,
      "apply_effect": {"effect_id": "fq_silver_vow", "name": "Silver Vow", "effect_type": "buff", "duration": 3,
                       "stat_mods": {"attack_power": 50, "healing_power": 40}, "on_target": False},
      "describe": "Your attacks and heals have a chance to renew the Silver Vow: 50 attack power and 40 healing "
                  "power for 3 turns."}),
]


def stock_rows(late=False):
    """[(id, name, slot, kind, type, identity, flavour, effect)] in shelf order: the sets, then the named pieces."""
    rows = []
    for word, (armour, ident, flav) in (LATE_SETS if late else SETS).items():
        for slot in SLOTS:
            name = f"{word} {NOUN[(armour, slot)]}"
            rows.append((name, slot, "armor", armour, ident, flav, None))
    if late:
        return [("fq_" + n.lower().replace(" ", "_").replace("'", "").replace("-", "_"),) + r
                for r in rows for n in [r[0]]]
    rows += UNIQUE
    rows += [(name, "back", "armor", None, ident, flav, ("proc", proc)) for name, ident, flav, proc in CLOAKS]
    for set_id, st in JEWEL_SETS.items():
        rings = [n for n, sl, _f in st["pieces"] if sl == "ring"]
        rows += [(name, slot, "armor", None,
                  SECOND_RING[set_id] if len(rings) > 1 and name == rings[1] else st["ident"], flav, None)
                 for name, slot, flav in st["pieces"]]
    return [("fq_" + n.lower().replace(" ", "_").replace("'", "").replace("-", "_"),) + r
            for r in rows for n in [r[0]]]


#: the sea's heroic-only dungeons' last bosses -> (item id, name, slot, kind, type, identity, flavour): epic at 69
SEA_HEROIC_ONLY = {
    "Admiral Halloway Grey": ("hb_greys_sealed_orders", "Grey's Sealed Orders", "neck", "armor", None,
                              "strength_haste", "A sealed letter in an oilskin pouch on a chain. Nobody's opened it, "
                              "and the wax still looks fresh."),
    "Lady Iskarra, the Queen's Hand": ("hb_hand_of_the_queen", "Hand of the Queen", "hands", "armor", "cloth",
                                       "haste_caster", "Gloves of gold scale, cut for four hands and taken in for "
                                       "two."),
    "Queen Sythara": ("hb_crown_eels_coil", "The Crowned Eel's Coil", "waist", "armor", "mail", "hunter_precise",
                      "A belt of black and gold eel-skin, and the eel's crest is still on the buckle."),
    "Kettleheart, the Vent's Core": ("hb_pressure_born_signet", "Pressure-Born Signet", "ring", "armor", None,
                                     "bulwark", "A ring of black glass the vents squeezed out of nothing. It's "
                                     "warm all the way through."),
    # the Hollow Below, heroic only under Desolace's Bone Fields (20 Dec 2026)
    "The Heart Below": ("hb_hide_of_the_oldest_herd", "Hide of the Oldest Herd", "chest", "armor", "leather", "feral",
                        "Kodo hide from the oldest graves. The green in the veins came up from below, and it hasn't "
                        "faded."),
    "The First Lantern": ("hb_light_the_oaren_kept", "The Light the Oaren Kept", "back", "armor", None,
                          "spirit_healer", "A cloak woven round a single pearl of cold light. It hums, very "
                          "quietly, like something counting."),
}
#: dungeon's last boss -> (item id, name, slot, kind, armour or weapon type, stat identity, flavour, icon or None).
#: Kyle, 4 Dec 2026: "then make sure things are different bro". Each item names its own build_crafted_gear identity
#: (crit, hit, haste, a school, a tank or bear profile) so no two read the same; a plain template name still works.
#: heroic-only epics drawn for their piece (HX1, 20 Dec 2026); the rest of SEA_HEROIC_ONLY take the palette's
#: pictures these already wear, held still: the picker deals from a pool, so a new item shuffles everybody behind it
ICON_PINS = {"hb_hand_of_the_queen": "gear_inv_gauntlets_15", "hb_admirals_long_coat": "gear_inv_chest_leather_02", "hb_underjaw_chain_belt": "gear_inv_belt_33",
             "hb_crown_eels_coil": "gear_inv_belt_15"}
SEA_ICON = {"The Heart Below": "gear_epic_hx_hide_of_the_oldest_herd"}

HEROIC_ONLY = {
    "Prince Audric, Next in Line": ("kon_stub_with_a_name_on_it", "Stub With His Father's Name on It", "trinket", "accessory", None, "int_caster",
                                    "It's for the sunset. He'd had it in his pocket the whole time.", None),
    "Harborlord Edvard": ("sot_good_evening_bell", "Bell He Rang at Every Door", "trinket", "accessory", None, "spi_healer",
                          "It's a small silver bell. You can't hear it without wanting to say good night to somebody.", None),
    "Toralf, Master of the Drum": ("hja_four_hundred_and_eleven", "Four Hundred and Eleven", "trinket", "accessory", None, "str_physical",
                                   "It's a string of counting-beads. There's one more on it than he thought, and he hadn't needed to move that one.", None),
    "The Unpicker": ("dyp_first_stitch", "The First Stitch", "ring", "accessory", None, "str_physical",
                     "It's one loop of white thread. It's holding up everything that came after it.", None),
    "Warden Ulfar, Who Says There's Nothing to See": ("isb_page_with_a_coffee_ring", "Page With a Coffee Ring on It", "trinket", "accessory", None, "agi_int_hybrid",
                                                       "It's a line, right across, and there's a mountain on it. She'd shaded it.", None),
    "The Long Night, Who's Only Sat Down": ("nor_the_first_green", "The First Bit of Green", "neck", "accessory", None, "agi_int_hybrid",
                                  "It's only small. You could put your hand right round it, and it'd come out between your fingers.", None),
    "Brynjulf, Master of the Works": ("glo_plate_kept_warm", "Plate She Kept Warm", "trinket", "accessory", None, "int_caster",
                                      "It's been in the oven for nine years. You can still tell that it was stew.", None),
    "The Recruiter, Very Well Preserved": ("myr_crust_from_her_kitchen", "Crust From Her Kitchen", "trinket", "accessory", None, "str_int_hybrid",
                                           "He'd kept it in his pocket for three hundred years. It's gone brown, and it still smells of bread.", None),
    "The Storm Queen, Come for Her Children": ("trd_audgeirs_spoon", "Audgeir's Spoon", "neck", "accessory", None, "int_caster",
                                               "It's very small, and it's been polished until you can see your face in it. There are forty-four marks on the handle.", None),
    "The First of Her": ("stm_first_veil", "The Sheet Off the Block", "shoulder", "armor", "cloth", "healer",
                         "It still smells a bit of burned toast. Somebody'd kept it folded up for eight years.", None),
    "Hrolf, Who's Never Lost": ("hlm_hrolfs_coat", "Hrolf's Gray Coat", "chest", "armor", "leather", "rogue_crit",
                                "Ottar's been holding it for forty years. It's never had a mark on it, and it's still warm.", None),
    "Ragnfrid, Who's Still Waiting": ("rgn_ring_out_of_the_gutter", "Cloak With a Gutter Round the Hood", "back", "armor", "cloth", "int_caster",
                                      "It lets it out at the back, down a little tail. There's something stuck in it, and you can feel it with your thumb.", None),
    "King Eystein, Who Said He'd Carve": ("stn_never_sat_down", "Legplates That Never Sat Down", "legs", "armor", "plate", "str_physical",
                                          "There isn't a mark on the back of them. He was always just about to.", "gear_epic_hx_reserve_plate_legs"),
    "King Skuli, Who's Got the Votes": ("hgl_visiting_boots", "Skuli's Visiting Boots", "feet", "armor", "leather", "rogue_crit",
                                        "He had them resoled every spring. You can't go and sit with somebody in boots that squeak.", "gear_epic_hx_reserve_leather_boots"),
    "The Runner": ("kvf_when", "The Word for Stop", "hands", "armor", "mail", "hunter_precise",
                         "It's a pair of big mail mittens, held up with the palms out. Anybody would know what you meant.", "gear_epic_hx_reserve_mail_hands"),
    "The Green Huntsman": ("bsk_the_fortieth_button", "The Fortieth Button", "ring", "armor", None, "hunter_haste",
                            "It's off a green coat. He'd always thought that he must have lost it looking for you.", "gear_epic_hx_reserve_ring_2"),
    "The Old Woman of the Last Sheaf": ("snv_handful_from_before", "The Handful in the Middle", "neck", "armor", None, "healer_crit",
                                        "It's a few plain seeds in a twist of cloth. She'd carried them through every winter that there's been.", "gear_epic_hx_reserve_neck_1"),
    "What He'd Rather You Didn't Know": ("vdm_looked_after", "Shade Enough for Two", "back", "armor", None, "tank_block",
                                         "It's cut a good deal too wide for one person. That was on purpose.", "gear_epic_hx_reserve_cloak_1"),
    "Hraudung, Who Wouldn't Turn Back": ("skv_way_enough", "Way Enough", "back", "armor", None, "haste_caster",
                                         "Ninety men have had a corner of it. You put it round somebody when they've come far enough, and they're too tired to say so.", "gear_epic_hx_reserve_cloak_2"),
    "The Night Underneath": ("arr_one_nights_worth", "One Night's Worth", "ring", "armor", None, "haste_caster",
                             "It's gold most of the way round, and there's a black edge to it. The black's what holds the rest of it on.", "gear_epic_one_nights_worth"),
    "What They Pressed": ("ery_warm_side_of_the_bed", "Warm Side of the Bed", "back", "armor", None, "bulwark",
                          "It was never quite big enough for the two of them. Neither of them ever said so.", "gear_epic_warm_side_of_the_bed"),
    "The Khan Underfoot": ("wbw_candle_from_below", "Candle, From Below", "off_hand", "armor", None, "high_healer",
                          "It burns blue on this side. On the other side somebody's reading by it, and they've got to a good bit.", "gear_epic_candle_from_below"),
    "What's Making Him Better": ("bnc_ring_that_tells_the_weather", "Ring That Tells the Weather", "ring", "armor", None, "rogue_crit",
                 "It gets tight about an hour before the rain. You'll never be caught without a coat.", "gear_epic_ring_that_tells_the_weather"),
    "The Bishop Who's Building a Stair": ("dnc_button_off_his_good_coat", "Button Off His Good Coat", "neck", "armor", None, "strength_crit",
                                 "It's tied on with a bit of red wool. It was the only thing that they had to send.", "gear_epic_button_off_his_good_coat"),
    "What's Eating the Blossom": ("upd_which_ways_up", "Which Way's Up?", "off_hand", "armor", None, "arcane_crit",
                                  "It's a small cushion, and she embroidered it herself. You can read it from either end.", "gear_epic_which_ways_up"),
    "The Last Wet Fathom": ("pts_little_ones_shell", "It's in There if You Listen", "neck", "armor", None, "high_healer",
                            "It's a small shell, and it's still soft. Hold it up to your ear. You'd think that it was only your own blood going round, but it's a bit too slow for that.", "gear_epic_in_there_if_you_listen"),
    "The Cloth of Every Color": ("clr_dress_for_the_dance", "Something to Wear to the Dance", "chest", "armor", "cloth", "haste_caster",
                                 "She cut it out of the last clean yard, on the kitchen table, in an evening. It's only got the one row of stitching, and it fits.", "gear_epic_dress_for_the_dance"),
    "Everybody's Staff": ("rnd_walked_here_twice", "Walked Here, Twice", "main_hand", "weapon", "staff", "high_healer",
                          "It's got your name on it, and it's got somebody else's name under that, and they're both worn down to about the same.", "gear_epic_walked_here_twice"),
    "Captain Lowell Pruitt": ("ol_four_seconds", "Four Seconds", "ring", "armor", None, "precise_caster",
                              "That's how long he froze for. She's never told him, and she isn't going to.", "gear_epic_four_seconds"),
    "The Mouth": ("hu_second_to_last_light", "What Thirty People Walked Toward", "trinket", "armor", None, "haste_caster",
                  "It's cold, and it's about as big as an egg, and it's very pretty. You'd have gone to see what it was. Anybody would.", "gear_epic_what_thirty_walked_toward"),
    "King Guttering the Twentieth": ("tl_is_that_all_it_was", "Is That All It Was", "ring", "armor", None, "fire",
                                     "It's what was left of his own one, and it's no bigger than a pea. It was enough. It had always been enough.", "gear_epic_is_that_all_it_was"),
    # the homebrew levelling zones' dungeons (world/homebrew_zones.py, 24 Dec 2026)
    "Chief Engineer Grix Fullbore": ("hb_fullbores_pressure_gauge", "Fullbore's Pressure Gauge", "neck", "armor", None, "vanguard",
                                     "The needle's been in the red for so long that it's forgotten there's anywhere else to be.", "gear_epic_fullbores_pressure_gauge"),
    "The Stand-In": ("hb_paper_crown_of_the_stand_in", "Paper Crown of the Stand-In", "head", "armor", "cloth", "haste_caster",
                       "It's paper, and it's painted gold. From the back of the hall you'd never have known.", "gear_epic_paper_crown_of_the_stand_in"),
    "The Cuckoo, Who's Been Fed": ("hb_wing_it_grew_on_the_way_down", "Wing It Grew on the Way Down", "back", "armor", "cloth", "vanguard",
                                   "It had about four seconds, and it made very good use of them.", "gear_epic_cloak_of_the_one_that_jumped"),
    "The Postmaster General": ("hb_hat_with_nobody_in_it", "Hat With Nobody in It", "head", "armor", "leather", "healer",
                               "It's very well looked after. It nods, sometimes, when you're not wearing it.", "gear_epic_hat_with_nobody_in_it"),
    "Old Mother Tarn, Who Wants It Back": ("hb_cup_on_a_chain", "Cup on a Chain", "off_hand", "weapon", "tome", "healer",
                                           "Anybody can have a drink from it. You've only got to put a bit back.", "gear_epic_cup_on_a_chain"),
    "The Big One, Listening": ("hb_second_to_last_note", "Second to Last Note", "ranged", "weapon", "wand", "frost",
                               "You point it, and everybody leans in.", "gear_epic_second_to_last_note"),
    "Somebody Who's Still Falling": ("hl_caught_him", "Caught Him", "hands", "armor", "cloth", "healer",
                                      "All that you had to do was put your arms out. In nine hundred years, nobody had.", "gear_epic_caught_him"),
    "Step Nine Thousand and One": ("hl_fish_cut_stone", "Belt of the Fish-Cut Stone", "waist", "armor", "plate", "strength_hit",
                                   "It's a belt with a stone set in it, and there's a fish on the stone. He never thought that it would. She did.", "gear_epic_fish_cut_stone"),
    "The Held Breath": ("ds_the_last_thing_they_all_said", "The Last Thing They All Said", "neck", "armor", None, "spirit_healer",
                        "It's a small round bottle on a chain, with the cork in. It fogs up when you hold it. If you put it to your ear, somebody's just about to speak.", "gear_epic_the_last_thing_they_all_said"),
    "The Burr in Her Side": ("hb_collar_with_your_name_on_it", "Collar With Your Name on It", "neck", "armor", None, "feral",
                                 "It's got a bell on it, and the bell doesn't ring. She's seen to that.", "gear_epic_collar_with_your_name_on_it"),
    "The Wish With No Penny": ("hb_a_penny_of_your_own", "A Penny of Your Own", "main_hand", "weapon", "mace_1h", "high_healer",
                               "It grants wishes. You do have to hit somebody with it quite hard.", "gear_epic_a_penny_of_your_own"),
    "The Front Tree, Holding On": ("hb_branch_hed_have_given_you", "Branch He'd Have Given You", "main_hand", "weapon", "staff", "caster_crit",
                                   "You only had to ask. It's got one bud on it, and it's thinking about it.", "gear_epic_branch_hed_have_given_you"),
    "The Long Shadow, Getting Up": ("hb_needle_for_a_very_large_coat", "Needle for a Very Large Coat", "main_hand", "weapon", "dagger", "agility",
                                    "It's what she used. There's still a bit of thread in it, and the thread hasn't got any color.", "gear_epic_needle_for_a_very_large_coat"),
    "Director Fayre, Who Only Does Fine": ("hb_pen_she_wouldnt_put_down", "Fayre's Gold Quills", "ranged", "weapon", "wand", "haste_caster",
                                           "They only write the one word. If you lean on them a bit, then you can get them to do 'Fine, for Now'.", "gear_epic_pen_she_wouldnt_put_down"),
    "The Astronomer Royal, Still Counting": ("hb_pointer_he_counted_them_with", "Pointer He Counted Them With", "main_hand", "weapon", "staff", "haste_caster",
                                             "The end's worn down to nothing. If you hold it up at night then it goes to the first one all by itself.", "gear_epic_staff_of_the_long_count"),
    "The Harbormaster, Still Signing Them In": ("hb_piece_of_the_drowned_bell", "Piece of the Drowned Bell", "off_hand", "weapon", "shield", "tank",
                                  "It's the piece that says who it was made for. If you're hit hard enough then the whole harbor hears about it.", "gear_epic_shield_off_the_drowned_bell"),
    # the ten dungeons whose last boss had no piece (20 Dec 2026), each on its own HX1 icon (tools/slice_heroic_only_hx1.py)
    "The Marrowmaw": ("hb_marrow_gnawed_bracers", "Marrow-Gnawed Bracers", "wrist", "armor", "mail", "hunter",
                      "The Marrowmaw chewed on these for a while and gave up. The tooth marks go right through the "
                      "links.", "gear_epic_hx_marrow_gnawed_bracers"),
    "Hrimthal, the Bound Winter": ("hb_bindings_of_the_bound_winter", "Bindings of the Bound Winter", "hands",
                                   "armor", "plate", "tank", "Gauntlets forged round the chains that held Hrimthal. "
                                   "The frost on them never melts, even by a fire.",
                                   "gear_epic_hx_bindings_of_the_bound_winter"),
    "The Thunderwell's Heart": ("hb_thunderwell_mantle", "Thunderwell Mantle", "shoulder", "armor", "mail", "storm",
                                "The copper rods on the shoulders still catch the odd spark, so most people "
                                "who wear it stop wearing a hat.", "gear_epic_hx_thunderwell_mantle"),
    "Rear Admiral Corvina Sallow": ("hb_sallows_boarding_cutlass", "Sallow's Boarding Cutlass", "main_hand",
                                    "weapon", "sword_1h", "warblade", "Sallow led every boarding party herself, "
                                    "and this went over the rail first.", "gear_epic_hx_sallow_s_boarding_cutlass"),
    "Crew-Boss Maud Varrow": ("hb_gemcutters_leggings", "Gemcutter's Leggings", "legs", "armor", "cloth",
                              "precise_caster", "Maud kept the best cuts sewn into her trousers, where nobody on "
                              "the crew would think to look.", "gear_epic_hx_gemcutter_s_leggings"),
    "Founder Casimir Ardenne": ("hb_the_founders_signet", "The Founder's Signet", "ring", "armor", None, "crusader",
                                "Ardenne sealed the first charter with this ring. He never took it off.",
                                "gear_epic_hx_the_founder_s_signet"),
    "The Eighth Anchor": ("hb_anchor_chain_girdle", "Anchor-Chain Girdle", "waist", "armor", "mail", "vanguard",
                          "A few links off the chain that held the Eighth Anchor down. They still pull a little "
                          "toward the ground.", "gear_epic_hx_anchor_chain_girdle"),
    "Lord-Keeper Aubrec Thrane": ("hb_lord_keepers_quiet_hood", "Lord-Keeper's Quiet Hood", "head", "armor", "cloth",
                                  "shadow", "Thrane wore it in the Chamber of Silences. The veil's sewn shut, and "
                                  "it doesn't seem to matter.", "gear_epic_hx_lord_keeper_s_quiet_hood"),
    "Hierarch Cassius Morvaine": ("hb_treads_of_the_bound_hierarch", "Treads of the Bound Hierarch", "feet", "armor",
                                  "cloth", "arcane", "Morvaine's bindings went all the way down to his feet. The "
                                  "straps still glow where the anchor touched them.",
                                  "gear_epic_hx_treads_of_the_bound_hierarch"),
    "Engineer-Commander Lysander Quell": ("hb_quells_blasting_rifle", "Quell's Blasting Rifle", "ranged", "weapon",
                                          "gun", "marksman", "Quell's own rifle, with the charges he never got to "
                                          "set still strapped along the stock.",
                                          "gear_epic_hx_quell_s_blasting_rifle"),
    # the two dungeons built after this list (14 Dec 2026): Uldaman's titan warden and the Black Ordu's khan
    "Archaedas": ("hb_watchers_stoneplate_bracers", "Watcher's Stoneplate Bracers", "wrist", "armor", "plate",
                  "strength_hit", "Cut from the same grey stone as the watcher himself. They still feel faintly "
                  "warm, as if something inside is keeping count.", "gear_epic_wrist_plate_1"),
    "Ghazrath the Patient": ("hb_mantle_of_the_long_wait", "Mantle of the Long Wait", "shoulder", "armor", "leather",
                             "agility", "Felt and horsehide, stitched by somebody who expected to wear it for a "
                             "very long time.", "gear_epic_shoulder_leather_1"),
    # Desolace North's dungeon (20 Dec 2026)
    "Warlord Kazhrok": ("hb_pit_scorched_pauldrons", "Pit-Scorched Pauldrons", "shoulder", "armor", "plate",
                        "strength_haste", "Kazhrok's own pauldrons, scorched green on the side he kept turned to the "
                        "pit.", "gear_wow_shoulder_80"),
    # Dire Maul (21 Dec 2026): its three wings and the evening under the city
    "Alzzin the Wildshaper": ("hb_barkskin_of_the_wildshaper", "Barkskin of the Wildshaper", "chest", "armor",
                              "leather", "skirmisher", "It's warm to the touch, and in spring it buds along the seams. "
                              "Whatever Alzzin was wearing it as, he left it behind in a hurry.",
                              "gear_epic_chest_leather_1"),
    "Prince Tortheldrin": ("hb_pylonglass_girdle", "Pylonglass Girdle", "waist", "armor", "mail", "mail_caster",
                           "The clasp is a splinter of the last pylon. It's still trying to hold something in.",
                           "gear_epic_waist_mail_1"),
    "King Gordok": ("hb_breastplate_of_the_challenger", "Breastplate of the Challenger", "chest", "armor", "plate",
                    "warden", "The Gordok hammered this together out of a palace gate for whoever beats their king. "
                    "They were very surprised when somebody did.", "gear_epic_chest_plate_1"),
    "Prince Tortheldrin, the Evening Before": ("hb_evening_dyed_vestments", "Evening-Dyed Vestments", "chest",
                                               "armor", "cloth", "caster", "The blue is the exact colour of the "
                                               "sky over Eldre'Thalas at the moment it stopped.",
                                               "gear_epic_chest_cloth_1"),
    # Moonglade's three dungeons (23 Dec 2026)
    "The Door": ("hb_threshold_stompers", "Threshold Stompers", "feet", "armor", "plate", "strength_haste",
                 "They were nailed to the bottom of the Door, side by side, facing out.", "gear_epic_hx_reserve_plate_feet"),
    "The Moon's Dream of Itself": ("hb_mantle_of_the_second_silver", "Mantle of the Second Silver", "shoulder", "armor", "cloth", "caster",
                                   "It catches the light even when there isn't any. Lethiel says that her grandmother had a song about it.",
                                   "gear_epic_hx_reserve_cloth_shoulder"),
    "The Other Moon": ("hb_hood_of_the_drowned_moon", "Hood of the Drowned Moon", "head", "armor", "leather", "agility",
                       "From the front it's a hood. From behind, anybody walking after you will swear that the moon's come out.",
                       "gear_epic_hx_reserve_leather_helm"),
    # Silithus's two dungeons (22 Dec 2026)
    "The Mayor of Tin Tamat": ("hb_kassoums_silver_chain", "Kassoum's Silver Chain", "neck", "armor", None, "mender",
                               "Zeinabou asked for the chain back, and then she put it in your hands. She said that he'd "
                               "have wanted it to go to somebody who'd wear it out.", "gear_epic_hx_reserve_neck_2"),
    "The Throat": ("hb_voiceless_plate", "Voiceless Pauldrons", "shoulder", "armor", "plate", "strength_crit",
                   "Black shell with no hum in it at all. You could hear a grain of sand land on them.",
                   "gear_epic_shoulder_plate_1"),
    # Un'Goro's two dungeons (21 Dec 2026)
    "The Arbiter of Kinds": ("hb_seal_of_an_unsorted_kind", "Seal of an Unsorted Kind", "ring", "armor", None, "caster",
                             "The Arbiter had a mark ready for every living thing in the crater. This is the one it made "
                             "for you, and it's blank.", "gear_epic_hx_reserve_ring_1"),
    "The Plume": ("hb_crater_forged_warplate", "Crater-Forged Warplate", "chest", "armor", "plate", "strength_haste",
                  "It set in the shape of a person because there was a person standing there at the time. They're fine. "
                  "They'd like it back.", "gear_epic_hx_reserve_plate_chest"),
    # Maraudon's three wings (20 Dec 2026), one piece each from the wing's last boss
    "Celebras the Cursed": ("hb_hood_of_the_grey_grove", "Hood of the Grey Grove", "head", "armor", "leather",
                            "wildheart", "Celebras wore this hood through all the years his grove lay cursed. The "
                            "green leaves sewn round its edge turned grey along with everything else.", "gear_epic_head_leather_1"),
    "The Foulspore Heart": ("hb_heartroot_leggings", "Heartroot Leggings", "legs", "armor", "leather", "skirmisher",
                            "Leather from a beast the Heart swallowed whole. It came back out stained purple, and "
                            "the stain has never washed out.", "gear_wow_legs_leather_05"),
    "Princess Theradras": ("hb_mossbound_sabatons", "Mossbound Sabatons", "feet", "armor", "mail", "mail_caster",
                           "Moss still grows on them. Leave them by a window and they're greener by morning.",
                           "gear_wow_feet_mail_07_2"),
    "Azurmaw, Eldest of Mazthoril": ("hb_heart_of_the_frozen_clutch", "Heart of the Frozen Clutch", "neck", "armor",
                                     None, "frost", "A chip of the ice round Azurmaw's eggs. Something inside it "
                                     "still moves now and then.", "gear_epic_neck_3"),
    "Lord Ixarath, Breaker of Seals": ("hb_chains_of_the_breaker", "Chains of the Breaker", "waist", "armor", "plate",
                                       "tank", "The seal-chains Ixarath wore round his wrists, forged into "
                                       "a girdle. They're heavier than they look.", "gear_epic_waist_plate_1"),
    "Exarch Lucan Thessaly": ("hb_halo_of_floating_shards", "Halo of Floating Shards", "head", "armor", "plate",
                              "crusader", "The ring of shards the Exarch wore over his helm, still turning "
                              "slowly when nobody's wearing it.", "hb_exarch"),
    "Echo of the Queen": ("hb_tear_of_zin_azshari", "Tear of Zin-Azshari", "neck", "armor", None, "tide_healer",
                          "Sea-glass with seawater sealed inside it. On a quiet night you can hear the tide.",
                          "hb_echo_of_the_queen"),
    "Baron Rivendare": ("hb_deathcharger_spurs", "Deathcharger's Spurs", "feet", "armor", "plate", "strength_hit",
                        "Taken off the Baron's own boots. His horse never came back for them.", "hb_rivendare"),
    "Grand Crusader Victor Hale": ("hb_cloak_of_the_last_crusade", "Cloak of the Last Crusade", "back", "armor",
                                   None, "strength", "Hale's own cloak, the flame on it stitched by his "
                                   "mother before Hearthglen fell.", "hb_victor_hale"),
    "Darkmaster Gandling": ("hb_the_headmasters_register", "The Headmaster's Register", "off_hand", "weapon", "tome",
                            "shadow", "Every student Gandling ever taught, and what became of them. Most of "
                            "the pages end the same way.", "hb_gandling"),
    "The Wound's Heart": ("hb_shard_of_the_wound", "Shard of the Wound", "neck", "armor", None, "earthen",
                          "A sliver of the Heart, cooled and set in iron. It's warm against the skin all the time.",
                          "hb_wounds_heart"),
    "Grand Crusader Dathrohan": ("hb_dathrohans_broken_halo", "Dathrohan's Broken Halo", "head", "armor", "plate",
                                 "strength_crit", "The Grand Crusader's gilded helm, cracked the night the thing "
                                 "inside him stopped pretending.", "hb_dathrohan"),
    "The Warheart": ("hb_governor_of_the_warheart", "Governor of the Warheart", "ring", "armor", None, "assassin",
                     "The crystal that told the Warheart how fast to burn, set in a ring by a deserter at the "
                     "Dawnspear.", "hb_warheart"),
    "Xavras the Gloomtender": ("hb_gloomtenders_pruning_knife", "Gloomtender's Pruning Knife", "main_hand",
                               "weapon", "dagger", "rogue_crit", "Xavras cut her gardens with it. The spores on "
                               "the blade still glow.", "hb_xavras"),
    "The Caldera": ("hb_caldera_cracked_gauntlets", "Caldera-Cracked Gauntlets", "hands", "armor", "mail",
                    "hunter_keen", "Dark iron that went into the Caldera's heart and came out with molten seams "
                    "through it.", "hb_caldera"),
    "Hive-Mother Ahn'thera": ("hb_royal_jelly_wristguards", "Royal Jelly Wristguards", "wrist", "armor", "leather",
                              "feral", "Hide glazed with the Hive-Mother's royal jelly, which sets harder "
                              "than chitin.", "hb_ahnthera"),
    "Thane Morrun the Unmade": ("hb_hammer_of_the_unmade_thane", "Hammer of the Unmade Thane", "main_hand",
                                "weapon", "mace_2h", "strength", "Morrun's hammer, made before he was unmade. "
                                "The runes on it only light for a dwarf.", "hb_morrun"),
    "Zar'gothrax the Unbound": ("hb_unbound_felstaff", "Unbound Felstaff", "main_hand", "weapon", "staff",
                                "fel", "The staff Zar'gothrax was bound with, until he wasn't. The fel "
                                "crystal still remembers him.", "hb_zargothrax"),
    "The Thirst": ("hb_band_of_three_tones", "Band of Three Tones", "ring", "armor", None, "spirit_healer",
                   "Three thin bands that hum in a chord when they touch. The Cistern's water sang the same note "
                   "before the Thirst drank it.",
                  "hb_resonance"),
    "Glassmaw": ("hb_pitboss_gilded_pick", "Pitboss's Gilded Pick", "main_hand", "weapon", "axe_1h",
                 "agility", "Grebble dropped it down Glassmaw's throat years ago. It came back out with the rest "
                 "of Glassmaw.",
                             "hb_grebble_vask"),
    "Captain Ardessa Rake": ("hb_rakes_boarding_pistol", "Rake's Boarding Pistol", "ranged", "weapon", "gun",
                             "hunter_crit", "The captain's pistol, loaded for one shot and kept that way for years.",
                           "hb_tarpot"),
    "High Inquisitor Whitemane": ("hb_whitemanes_last_psalter", "Whitemane's Last Psalter", "off_hand", "weapon",
                                  "tome", "high_healer", "Her prayers, written in her own hand, with every name she "
                                  "ever raised in the margins.", "hb_whitemane"),
    "The Deep Bloom": ("hb_bloomwoven_cowl", "Bloomwoven Cowl", "head", "armor", "cloth", "nature",
                       "Stitched with the Index's catalogue in spore-thread that glows whenever you read anything.",
                       "hb_the_index"),
    "Jen'shala, the House Favourite": ("hb_belt_of_the_house_favourite", "Belt of the House Favourite", "waist",
                                       "armor", "leather", "strength_crit", "The arena's champion's belt. Jen'shala won "
                                       "it from Vek'tar and wore it every fight after.", "hb_vektar"),
    "Herod": ("hb_herods_red_axe", "Herod's Red Axe", "main_hand", "weapon", "axe_2h", "bruiser",
              "The Scarlet Champion's axe, lacquered red so the blood wouldn't show.", "hb_herod"),
    "Arcanist Doan": ("hb_doans_scorched_robe", "Doan's Scorched Robe", "chest", "armor", "cloth", "fire",
                      "Doan's robe, burned at the hem from the night he tried the detonation indoors.", "hb_doan"),
    "Lord Falconcrest": ("hb_falconcrest_longbow", "Falconcrest Longbow", "ranged", "weapon", "bow", "hunter_precise",
                         "A Stromgarde hunting bow with falcons carved down its length.", "hb_falconcrest"),
    "Dark Sorcerer Zul'keth": ("hb_zulketh_plague_sash", "Zul'keth's Plague Sash", "waist", "armor", "cloth",
                               "spirit_healer", "Zul'keth wore it through the worst of the plague and never "
                               "caught it.", "hb_zulketh"),
    "Charlga Razorflank": ("hb_razorflank_thornmail", "Razorflank Thornmail", "chest", "armor", "mail",
                           "hunter_crit", "Mail woven through with the Kraul's thorns, which still grow a little "
                           "every spring.", "hb_razorflank"),
    "Bloodmage Thalnos": ("hb_thalnos_bloodstone_mantle", "Thalnos's Bloodstone Mantle", "shoulder", "armor",
                          "cloth", "blood", "A red crystal at each point, grown from what Thalnos spent "
                          "and never paid back.", "hb_thalnos"),
    "Lord Nightmare": ("hb_nightmare_stitched_boots", "Nightmare-Stitched Boots", "feet", "armor", "leather",
                       "bear", "Black hide sewn with thread that moves when you aren't looking at it.",
                       "hb_lord_nightmare"),
    # the ships and the Eldest Sequoia, on the dungeon list since 21 Nov 2026 (Kyle: "ensure all Dungeons are counting
    # as Dungeons"), and the ten lowest dungeons, wear stock icons
    "Captain Ruel Scuttler": ("hb_scuttlers_sea_cutlass", "Scuttler's Sea Cutlass", "main_hand", "weapon", "sword_1h",
                              "assassin", "The captain's cutlass, salt-pitted and sharper than it looks. He named "
                              "it after his mother.", None),
    "Admiral Hedessa Crane": ("hb_admirals_long_coat", "The Admiral's Long Coat", "chest", "armor", "leather",
                              "wildheart", "Crane's coat, cut long against the spray, with every ship she ever "
                              "took stitched inside the hem.", None),
    "The Eldest": ("hb_heartwood_staff_of_the_eldest", "Heartwood Staff of the Eldest", "main_hand", "weapon",
                   "staff", "healer", "A limb the Eldest let fall when it was done fighting. It still puts out "
                   "leaves in the spring.", None),
    "Baron Aliden Perenolde": ("hb_perenoldes_gate_shield", "Perenolde's Gate Shield", "off_hand", "weapon",
                               "shield", "shield_tank", "Durnholde's gate shield. The Baron's guard held the door "
                               "with it for nine years.", None),
    "Aku'mai": ("hb_akumai_scale_leggings", "Aku'mai Scale Leggings", "legs", "armor", "mail", "healer",
                "Scales off the old hydra, still cold from the deep water.", None),
    "Archmage Arugal": ("hb_arugals_moonlit_wand", "Arugal's Moonlit Wand", "ranged", "weapon", "wand", "arcane",
                        "Arugal called the worgen with it. It only glows under a full moon.", None),
    "Archmage Atiesh": ("hb_amberglass_handwraps", "Amberglass Handwraps", "hands", "armor", "cloth", "haste_caster",
                        "Silk dipped in the tower's amber and left to set.", None),
    "Alpha Fenris": ("hb_fenris_pelt_cloak", "Fenris Pelt Cloak", "back", "armor", None, "agility",
                     "The alpha's own pelt. The pack still follows whoever wears it, a little way.", None),
    "Broodspiral Queen": ("hb_brood_queens_carapace_bracers", "Brood Queen's Carapace Bracers", "wrist", "armor",
                          "plate", "crusader", "Plates of the Queen's shell, fitted to a wrist.", None),
    "Mutanus the Devourer": ("hb_mutanus_dreaming_staff", "Mutanus's Dreaming Staff", "main_hand", "weapon", "staff",
                             "tide_healer", "A druid's staff the Devourer swallowed. It came back out greener.", None),
    "Matriarch Velaxis": ("hb_widowsilk_leggings", "Widowsilk Leggings", "legs", "armor", "cloth", "high_healer",
                          "Spun from the Matriarch's own silk, which is stronger than anything a loom makes.", None),
    "Bazzalan": ("hb_bazzalans_burning_knuckles", "Bazzalan's Burning Knuckles", "main_hand", "weapon",
                 "fist_weapon", "hunter_crit", "They're still warm. They're always warm.", None),
    "Old Ironshell": ("hb_grotto_pearl_ring", "Grotto Pearl Ring", "ring", "armor", None, "caster_crit",
                   "A black pearl the size of a thumbnail, found inside the crab. Nobody asks how it got there.",
                   None),
    "The Underjaw": ("hb_underjaw_chain_belt", "Underjaw Chain Belt", "waist", "armor", "mail", "hunter_precise",
                     "A length of Veyl's anchor chain the Underjaw swallowed, cut down to a belt.", None),
    "Archmagister Solenne": ("hb_solennes_founding_seal", "Solenne's Founding Seal", "neck", "armor", None,
                             "healer", "The seal she shut the Athenaeum with. It's still warm from holding.",
                             None),
}


def jewel_set_defs():
    """The jewellery sets as world/gear_sets.py reads them: name, pieces by slot, bonuses by piece count."""
    out = {}
    for set_id, st in JEWEL_SETS.items():
        slots = iter(["neck", "ring1", "ring2"])
        out[set_id] = {"name": st["name"], "pieces": {next(slots): n for n, _slot, _f in st["pieces"]},
                       "bonuses": st["bonuses"]}
    return out


def build_items():
    import build_crafted_gear as C
    C.IDENTITIES.setdefault("feral_guard", FERAL_GUARD)
    for k, v in EXTRA_IDENTS.items():
        C.IDENTITIES.setdefault(k, v)
    # A Frontier shield keeps the stats it was written with: the crafting table turns any non-healer shield into a
    # tank's, and the caster and tinker shields came out Stamina and block (Kyle, 4 Dec 2026: "Caster dps (crit
    # based) Healer, tanks, agi shield (tinkerer lol)")
    _wid = C.weapon_identity
    C.weapon_identity = lambda wt, ident: ident if wt == "shield" else _wid(wt, ident)
    from crafted_icon_palette import Picker
    from build_faction_rewards import author_unique
    C.PICKER = Picker()
    items, bad, audit = {}, [], []
    def frontier_piece(iid, name, slot, kind, typ, ident, flav, effect):
        # every Frontier piece: item level 69, epic, bought and never dropped (Kyle, 4 Dec 2026)
        d, b = author_unique(iid, name, slot, kind, typ, ident, FRONTIER_ILVL, "epic", flav, 0)
        d.pop("price", None)
        d.pop("proc", None)
        d.pop("use", None)
        if effect:
            d[effect[0]] = json.loads(json.dumps(effect[1]))
        key = "two_hand" if typ in TWO_HANDED else slot
        d.update(frontier_line="frontier", frontier_price=FRONTIER_PRICE[key], bound=True, never_drops=True)
        for set_id, st in JEWEL_SETS.items():
            if name in [p[0] for p in st["pieces"]]:
                d["set_id"] = set_id
        items[iid] = d
        bad.extend(b)
        audit.append((name, slot, kind, typ, C.IDENTITIES[ident][1]))
    for row in stock_rows():
        frontier_piece(*row)
    from world.atlas import run_of_boss
    from world.heroic import item_level_for
    for boss, (iid, name, slot, kind, typ, mix, flav, icon) in HEROIC_ONLY.items():
        # at the level that the dungeon's own heroic pays, never under what its other bosses drop (28 Dec 2026)
        d, b = author_unique(iid, name, slot, kind, typ, IDENT.get(mix, mix), item_level_for(run_of_boss(boss)), "rare", flav, 0)
        d.pop("price", None)
        d.update(heroic_only=boss, bound=True)
        if icon:
            d["icon_id"] = icon
        items[iid] = d
        bad += b
        audit.append((name, slot, kind, typ, C.IDENTITIES[IDENT.get(mix, mix)][1]))
    # THE HIDDEN PLACES' HEROICS (Kyle, 4 Dec 2026: "A heroic-only epic per place"): an epic from each one's last boss,
    # at its heroic level, 68 or 69 (tools/hidden_heroic_only.py, world/heroic.SPECIAL_ITEM_LEVEL). Kept off the
    # shelves and out of the spread check: they're secrets.
    from hidden_heroic_only import HIDDEN_HEROIC_ONLY
    from world.heroic import SPECIAL_ITEM_LEVEL
    for boss, (iid, name, slot, kind, typ, mix, flav, place) in HIDDEN_HEROIC_ONLY.items():
        d, b = author_unique(iid, name, slot, kind, typ, IDENT.get(mix, mix), SPECIAL_ITEM_LEVEL[place], "epic", flav, 0)
        d.pop("price", None)
        d.update(heroic_only=boss, hidden_heroic=True, bound=True, never_on_shelf=True)
        d["required_level"] = 60
        items[iid] = d
        bad += b
    for row in stock_rows(late=True):
        frontier_piece(*row)
    # THE SEA'S FIVE HEROIC-ONLY DUNGEONS (world/heroic.HEROIC_ONLY, 10 Dec 2026): every run there is heroic, so the
    # last boss's heroic-only piece is an epic at their own item level, 69, above the dungeon's own blues
    for boss, (iid, name, slot, kind, typ, mix, flav) in SEA_HEROIC_ONLY.items():
        d, b = author_unique(iid, name, slot, kind, typ, mix, 69, "epic", flav, 0)
        d.pop("price", None)
        d.update(heroic_only=boss, bound=True)
        if boss in SEA_ICON:
            d["icon_id"] = SEA_ICON[boss]
        items[iid] = d
        bad += b
        audit.append((name, slot, kind, typ, C.IDENTITIES[mix][1]))
    keep_off_epics(items)
    own_epic_icons(items)
    for iid, icon in ICON_PINS.items():
        items[iid]["icon_id"] = icon
    return items, bad, audit


#: the trinkets' own pictures (wow.zamimg.com, fetched 4 Dec 2026 into assets/icons/gear/source_fq/), so a lantern
#: looks like a lantern
TRINKET_ART = {"Lodestar of the Far Road": "inv_misc_pocketwatch_01", "Hourglass of the Long March":
               "inv_misc_pocketwatch_02", "Ember of the First Camp": "inv_misc_orb_05", "Stormglass Shard":
               "inv_misc_gem_crystal_01", "Trailblazer's Warhorn": "inv_misc_horn_03", "Lantern of the Lamplighter":
               "inv_misc_lantern_01", "Wellspring Phial": "inv_potion_83", "Seed of the Mending Grove":
               "inv_misc_herb_06", "Cairnstone Aegis": "inv_misc_rune_01", "Oathkeeper's Sigil":
               "spell_holy_sealofsacrifice", "Grave-Bell of the Old Mile": "inv_misc_bell_01",
               "Thundercloud in a Bottle": "inv_potion_44", "Moth-Lantern of the Gloaming":
               "inv_potion_130", "Duelist's Knot": "inv_misc_bandana_03", "Toll-Penny of the High Road":
               "inv_misc_coin_01", "Shepherd's Pipe": "inv_misc_horn_04", "Last Light of a Dying Star":
               "spell_arcane_starfire", "Rimeheart of the Frozen Warden": "spell_frost_frozencore",
               "Crow-Caller's Feather": "inv_feather_05", "Rallying Pennant of the Vanguard":
               "inv_banner_02", "Den-Mother's Tooth": "inv_misc_bone_09",
               "Phylactery of Bound Spirits": "inv_misc_bone_humanskull_01", "Packleader's Collar": "inv_belt_29",
               "Unwithering Bloom": "inv_misc_flower_04", "Rot-Heart of the Mire": "inv_misc_organ_01"}


#: the Tuskbreaker line's pictures, picked by hand from pack icons no epic wears (4 Dec 2026): horn, fur, bone and
#: brown hide, so the eight read as one barbarian's kit
LATE_ART = {"Tuskbreaker Cap": "gear_inv_helmet_25", "Tuskbreaker Shoulderpads": "gear_inv_shoulder_19",
            "Tuskbreaker Jerkin": "gear_inv_chest_leather_02", "Tuskbreaker Grips": "gear_inv_gauntlets_21",
            "Tuskbreaker Belt": "gear_inv_belt_02", "Tuskbreaker Breeches": "gear_inv_pants_wolf",
            "Tuskbreaker Boots": "gear_inv_boots_wolf", "Tuskbreaker Bracers": "gear_inv_bracer_15"}


def own_epic_icons(items):
    """An epic only honours a gear_epic_ icon (gear_icons.resolve_icon): a gear_inv_ id on one is thrown away for the
    epic pool's four stand-ins, and six Frontier cloaks wore the same picture. So every Frontier epic gets its chosen
    picture copied to its own gear_epic_fq_<name>.png and points there."""
    import re
    import shutil
    import hashlib
    gear = ROOT / "assets/icons/gear"
    used = set()

    def _hash(p):
        return hashlib.md5(p.read_bytes()).hexdigest()

    for iid, d in items.items():
        if d.get("rarity") != "epic" or not (d.get("frontier_line") or d.get("hidden_heroic")):
            continue
        src = gear / "source_fq" / f"fq_{TRINKET_ART[d['name']]}.png" if d["name"] in TRINKET_ART else \
            gear / f"{LATE_ART.get(d['name'], d['icon_id'])}.png"
        own = ("gear_epic_hh_" if d.get("hidden_heroic") else "gear_epic_fq_") + re.sub(r"[^a-z0-9]+", "_", d["name"].lower()).strip("_")
        # a ring or neck whose picture another Frontier piece already wears takes the next unused one from the
        # jewellery pool fetched on 4 Dec 2026 (assets/icons/gear/source_fq/jewel_*.png): twenty jewellery sets
        # ran the crafting palette dry
        if src.exists() and d["slot"] in ("ring", "neck") and _hash(src) in used:
            kind = "necklace" if d["slot"] == "neck" else "ring"
            spare = next((p for p in sorted((gear / "source_fq").glob(f"jewel_inv_jewelry_{kind}*.png"))
                          if _hash(p) not in used), None)
            if spare is not None:
                src = spare
        if src.exists():
            used.add(_hash(src))
            if (gear / f"{own}.png").exists():
                from PIL import Image, ImageChops
                a, b = (Image.open(q).convert("RGBA") for q in (src, gear / f"{own}.png"))
                if a.size == b.size and ImageChops.difference(a.convert("RGBa"), b.convert("RGBa")).getbbox() is None:
                    d["icon_id"] = own          # the same picture already, only packed smaller
                    continue
            shutil.copyfile(src, gear / f"{own}.png")
            d["icon_id"] = own


def keep_off_epics(items):
    """Every named epic owns its icon (tools/epic_table.py, Kyle: "every unique item in the game can only have ONE
    icon"), so a piece the palette gave an epic's picture moves to the nearest free one in its pool."""
    import epic_table as ET
    from crafted_icon_palette import pool
    epic = {r[7] for r in ET.WORLD + ET.DUNGEON}
    mine = {d.get("icon_id") for d in items.values()}
    seen = set()
    for iid, d in items.items():
        # a Frontier epic owns its picture too, so two of them never share one (4 Dec 2026)
        clash = d.get("icon_id") in epic or (d.get("rarity") == "epic" and d.get("icon_id") in seen)
        seen.add(d.get("icon_id"))
        if not clash:
            continue
        free = [c for c in pool(d["slot"], d.get("armor_type"), d.get("weapon_type")) if c not in epic | mine]
        if free:
            d["icon_id"] = free[0]
            mine.add(free[0])


def loot_spread(rows):
    """The quartermasters' shelf and the heroic-only items together lean on no armour type, weapon or stat mix."""
    from tools.build_return_voyage_content import loot_audit
    # jewellery, cloaks and trinkets have no armour type: they are counted for their stat mix, never as armour
    return loot_audit([(n, s, "jewel" if (k == "armor" and not t) else k, t if k == "weapon" or t else None, m)
                       for (n, s, k, t, m) in rows])


#: capital -> (vendor id, name, race, gender, variant, facing, x, y, greeting)
QUARTERMASTERS = {
    "orgrimmar": ("fq_orgrimmar", "Frontier Quartermaster Gruka Ashmane", "orc", "female", 6, "down", 93, 82,
                  "Every capital pays for proof that a dungeon's master fell on a heroic run, and the proof is a "
                  "Frontier Mark. Bring me enough of them and you can have anything on this shelf."),
    "undercity": ("fq_undercity", "Frontier Quartermaster Lorran Wicke", "forsaken", "male", 3, "down", 78, 74,
                  "The Dark Lady doesn't hand out gear to anyone who asks. She hands it out for Frontier Marks, and "
                  "I keep the count. Show me yours."),
    "aurelion": ("fq_aurelion", "Frontier Quartermaster Ysane Corvell", "aetherian", "female", 3, "down", 147, 212,
                 "The council keeps a shelf for anyone who's come back from the hardest halls below. Frontier Marks "
                 "are how we know you have, and I'll trade for every one."),
}
TABS = [["cloth", "Cloth"], ["leather", "Leather"], ["mail", "Mail"], ["plate", "Plate"], ["jewelry", "Jewelry"],
        ["main_hand", "Main Hand"], ["off_hand", "Off Hand"], ["ranged", "Ranged"]]


def heroic_shelf(items):
    """The Heroic line: [(sells id, price)] - every drop of every heroic dungeon's bosses as heroicdrop:<boss>|<name>
    (world/vendor_stock resolves it through world/atlas.drop_item, so it's always the piece as it drops), then each
    dungeon's heroic-only item. Hidden levels are left out, and so is anything that isn't a plain piece of gear."""
    from world.shelf_prices import heroic_price
    sys.path.insert(0, str(ROOT))
    from world.atlas import catalogue
    from entities.boss_loot import _load_boss_loot_tables, shares_hoard
    tables = _load_boss_loot_tables()
    out, seen = [], set()
    for run in catalogue():
        if run.get("hidden"):
            continue
        for boss in run["bosses"]:
            if shares_hoard(boss):
                continue
            for d in tables.get(boss) or []:
                if d.get("rarity") == "epic" or not d.get("slot") or d.get("name") in seen:
                    continue
                seen.add(d["name"])
                key = "two_hand" if d.get("weapon_type") in TWO_HANDED or d.get("slot") == "two_hand" else d["slot"]
                out.append((f"heroicdrop:{boss}|{d['name']}", heroic_price(boss, HEROIC_PRICE.get(key, 20))))
    for boss, (iid, name, slot, kind, typ, mix, flav, icon) in HEROIC_ONLY.items():
        key = "two_hand" if typ in TWO_HANDED else slot
        out.append((f"unique:{iid}", heroic_price(boss, HEROIC_PRICE.get(key, 20) + 10)))     # the one-in-five piece costs a little more
    return out


def write_vendors(items):
    from world.zone_keys import zone_key
    raw = VENDORS.read_text(encoding="utf-8")
    vd = json.loads(raw)
    heroic = heroic_shelf(items)
    frontier = [(f"unique:{iid}", d["frontier_price"]) for iid, d in items.items() if d.get("frontier_line")]
    sells = [sid for sid, _p in heroic + frontier]
    prices = dict(heroic + frontier)
    line_by_id = {**{sid: "heroic" for sid, _p in heroic}, **{sid: "frontier" for sid, _p in frontier}}
    by_id = {v["vendor_id"]: v for v in vd["vendors"]}
    for city, (vid, name, race, gender, var, facing, x, y, greet) in QUARTERMASTERS.items():
        rec = dict(vendor_id=vid, name=name, zone=zone_key(city), x=x, y=y, tile_sprite="npc", sells=sells,
                   buys_from_player=False, faction="neutral", gear_level=60, sells_gear=False, race=race,
                   gender=gender, appearance_variant=var, facing=facing, greeting=greet,
                   barter={"currency": MARK, "name": "Frontier Marks", "icon": "frontier_mark", "default": 20,
                           "prices": prices},
                   tabs=TABS, shelf="frontier", lines=LINES, line_by_id=line_by_id)
        if vid in by_id:
            by_id[vid].clear()
            by_id[vid].update(rec)
        else:
            vd["vendors"].append(rec)
    VENDORS.write_text(json.dumps(vd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_mark():
    """Add the mark to data/gathering/materials.json as text, after the "materials" key: the file's formatting is mixed
    and json.dumps would rewrite every line of it."""
    raw = MATS.read_text(encoding="utf-8")
    if json.loads(raw)["materials"].get(MARK) == MARK_DEF:
        return
    if f'"{MARK}"' in raw:
        raise SystemExit(f"{MARK} is in materials.json already but differs; edit it there")
    block = json.dumps({MARK: MARK_DEF}, indent=2, ensure_ascii=False)[1:-1].strip("\n")
    block = "\n".join("  " + line for line in block.splitlines())
    anchor = '  "materials": {\n'
    assert anchor in raw
    MATS.write_text(raw.replace(anchor, anchor + block + ",\n", 1), encoding="utf-8")
    json.loads(MATS.read_text(encoding="utf-8"))


def check(items):
    bad = []
    cr = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    from hidden_heroic_only import HIDDEN_HEROIC_ONLY
    for boss in list(HEROIC_ONLY) + list(HIDDEN_HEROIC_ONLY):
        if boss not in cr:
            bad.append(f"{boss} isn't a creature")
    names = Counter(d["name"] for d in items.values())
    bad += [f"{n} is named twice" for n, c in names.items() if c > 1]
    existing = set()
    # every data file, not just the loot tables: a Frontier name that's also a crafted piece (Dawnsworn, 4 Dec 2026)
    # would be a second copy of the item that a player could make or win
    for p in [q for q in (ROOT / "data").rglob("*.json") if q.name not in ("heroic_rewards.json", "vendors.json")]:
        txt = p.read_text(encoding="utf-8")
        for n in names:
            if f'"name": "{n}"' in txt:
                existing.add(n)
    bad += [f"{n} is already an item somewhere else" for n in sorted(existing)]
    for iid, d in items.items():
        icon = d.get("icon_id")
        if not icon or not (ROOT / f"assets/icons/gear/{icon}.png").exists():
            bad.append(f"{iid} has no icon on disk ({icon})")
    return bad


def main():
    items, bad, audit = build_items()
    bad += check(items)
    bad += loot_spread(audit)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    write_mark()
    OUT.write_text(json.dumps({
        "_doc": "Heroic stage 2 (tools/build_heroic_rewards.py): the Frontier Quartermasters' gear (sold as "
                "unique:<id> for Frontier Marks) and each dungeon's heroic-only item (heroic_only: its last boss).",
        "mark": MARK, "heroic_only_chance": HEROIC_ONLY_CHANCE,
        "heroic_only": {**{boss: row[0] for boss, row in HEROIC_ONLY.items()},
                        **{boss: row[0] for boss, row in SEA_HEROIC_ONLY.items()},
                        **{boss: row[0] for boss, row in __import__("hidden_heroic_only").HIDDEN_HEROIC_ONLY.items()}},
        "sets": jewel_set_defs(),
        "items": items}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_vendors(items)
    # the authored numbers go through the game's one item curve, as every other item has (tools/curve_pass.py): a
    # rebuild without it put 151 pieces off the line and qa_push refused (4 Dec 2026)
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**__import__("os").environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    lines = Counter(d.get("frontier_line") or "heroic_only" for d in items.values())
    subprocess.run([sys.executable, str(ROOT / "tools/build_mythic.py"), "--shelf"], check=True, cwd=ROOT,
                   env={**__import__("os").environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)      # the Mythic line rides on these records
    subprocess.run([sys.executable, str(ROOT / "tools/build_late_gem_patterns.py")], check=True, cwd=ROOT,
                   env={**__import__("os").environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)      # and so do the late gem cuts, which a rebuild took off the shelf (28 Dec 2026)
    print(f"{len(items)} items: {lines['frontier']} Frontier epics ({FRONTIER_ILVL}), "
          f"{lines['heroic_only']} heroic-only; {len(QUARTERMASTERS)} quartermasters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
