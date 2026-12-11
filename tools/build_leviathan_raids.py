#!/usr/bin/env python3
"""The sea's four leviathans made raid level. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_leviathan_raids.py

Kyle, 11 Dec 2026: "Make leviathan raid level perhaps". Before this they were rare-roll elites (multiplier 5.0, loot at
item level 68) that could come up out of nowhere on any roll in their maps, and three story quests sent a party to kill
them. A raid-level fight can't ambush a party that's out gathering, so:

  * THE HUNT IS A CHOICE. Each leviathan is quest_only (world/creature_manager: never in an ordinary roll) and is fought
    at its lair as a scripted fight (data/quests/quest_fights.json): the Serpent's Coil, the Shark's Run, the Glowfields
    and the Ghost's Hollow. The shadows overhead (world/underwater_effects) still show them passing.
  * ONCE A WEEK. The hunts are weeklies (world/faction_dailies "weekly"), each from someone who wants it dead for their own
    reasons: Trader Skeezle in Bellmoor (the Coil eats his cargo), Bellkeeper Noz at the Wall-Bell (the Shark), and
    Lastglow's Deep-Hunter (the Lure and the Ghost). Each pays 250 standing, the quest cap.
  * THE STORY QUESTS SCOUT instead of kill (tools/sea_kelp_quests.py, sea_coral_quests.py, sea_abyss_quests.py): find the
    lair and learn its ways, and the weekly opens after. Nothing later in the story waits on a raid kill.
  * RAID LOOT. Item level 75, every piece epic (T1's level), three of eleven a kill, spread across armour types, roles and
    weapon kinds (data/loot/sea_leviathan_loot.json; entities/boss_loot.MULTI_DROP reads it).
  * RAID MECHANICS. combat/encounters/leviathans.py: three phases, six or seven mechanics each.
  * RAID NUMBERS. Their health and damage ("tune" in creatures.json) are fitted with tools/sim_quest_fight.py: a party in
    heroic gear with consumables and enchants (h66_prepared) wins rarely, a T1 party (t1) usually.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

CREATURES = ROOT / "data/creatures/creatures.json"
FIGHTS = ROOT / "data/quests/quest_fights.json"
QUESTS = ROOT / "data/quests/sea_leviathans.json"
LOOT = ROOT / "data/loot/sea_leviathan_loot.json"
FACTIONS = ROOT / "data/factions/factions.json"
ILVL = 75
A, W = "armor", "weapon"
G = 10000
COIL, SHARK, LURE, GHOST = "Grandmother Coil", "The Pale Shark", "The Lure", "The Trench Ghost"
#: three more (Kyle, 11 Dec: "how about we add 3 new leviathans. We also need like druid tank weapon etc."), each in a map
#: that had none and none in the Shallows (the brief): a turtle with a forest on its back in the Holdfasts, a bell-jelly
#: that rings with light over the Coral Gardens, and the Brine Court's chained mantis shrimp in the Brine Marches
HILL, BELL, FIST = "The Walking Hill", "The Bell Mother", "The Boiling Fist"
#: the new three's creature rows, kits and stand-in sprites until Kyle's LV2 art: name -> (kit id, sprite id, school,
#: stand-in source sprite, hue shift (or, negative, a hue to set outright), saturation)
NEW = {
    HILL: ("the_walking_hill", "lev_walking_hill", "nature", "turtle_snapping", 0.08, 1.15),
    BELL: ("the_bell_mother", "lev_bell_mother", "holy", "sea_lagoon_jelly", -0.13, 1.3),
    FIST: ("the_boiling_fist", "lev_boiling_fist", "fire", "sea_spur_crab", 0.0, 1.5),
}

#: leviathan -> its health and damage on top of its rare row and multiplier, fitted with tools/sim_quest_fight.py
#: (11 Dec 2026, 10-12 fights a config: heroic gear prepared wins about one fight in five, T1 every time; the Coil, the first, a little more)
TUNE = {COIL: {"health": 1.6, "damage": 2.9}, SHARK: {"health": 2.0, "damage": 4.5},
        LURE: {"health": 1.6, "damage": 3.7}, GHOST: {"health": 1.3, "damage": 1.9},
        HILL: {"health": 1.8, "damage": 6.0}, BELL: {"health": 1.6, "damage": 2.9}, FIST: {"health": 1.9, "damage": 8.0}}

#: the lair fights: id -> (leviathan, map, lair spot (tools: build_recruit_quests._sub_spot), where, intro, won)
LAIRS = {
    "lev_grandmother_coil": (
        COIL, "The Kelp Halls", (123, 95), "Grandmother Coil's bed in the Serpent's Coil",
        "The kelp round the Serpent's Coil goes still, all of it at once. Grandmother Coil comes down out of the stalks "
        "without a sound, and she's bigger than the bell.",
        "Grandmother Coil sinks into her own bed and doesn't move again. Her brood scatters into the halls."),
    "lev_the_pale_shark": (
        SHARK, "The Reef Wall", (81, 74), "the Shark's Run",
        "Every small fish on the Shark's Run vanishes in the same moment. The Pale Shark comes up out of the blue, "
        "white as bone and the length of Rizzle's boat.",
        "The Pale Shark rolls over and sinks into the blue, slowly, until even her white is gone."),
    "lev_the_lure": (
        LURE, "The Glow Plains", (55, 35), "the brightest of the Glowfields",
        "A light like an Oaren's drifts toward you across the Glowfields. Behind it, the dark opens into a mouth.",
        "The light on the stalk flickers out, and the plains are only as bright as their own glowfields again."),
    "lev_the_trench_ghost": (
        GHOST, "The Lantern Trench", (28, 57), "the Ghost's Hollow",
        "The motes round the Ghost's Hollow go dark one by one. Something pale and long as the trench slides down the "
        "ledges toward you, and it doesn't make a sound.",
        "The Trench Ghost drifts down past the ledges, into the dark it came from, and the motes come back on."),
    "lev_the_walking_hill": (
        HILL, "The Holdfasts", (40, 96), "the Walking Hill's bed in the Silt Fields",
        "The hill in the Silt Fields lifts its head. The Walking Hill rises out of the silt with a whole forest still "
        "growing on its back, and the floor tilts under you.",
        "The Walking Hill settles into the silt and goes still. The crawlers on its shell scatter into the holdfasts."),
    "lev_the_bell_mother": (
        BELL, "The Coral Gardens", (107, 92), "the Bell Mother's circle over the Spawning Terraces",
        "A ring of gold light pulses over the Spawning Terraces, and you hear it in your teeth before you see it. The "
        "Bell Mother drifts down, trailing a hundred threads.",
        "The Bell Mother's light goes out ring by ring, and her bell drifts down onto the terraces like a fallen "
        "lantern."),
    "lev_the_boiling_fist": (
        FIST, "The Brine Marches", (34, 58), "the Court's pen in the Spawning Pens",
        "The Eelmasters drop the chains. The Boiling Fist uncurls in a flash of every colour, and the water round its "
        "claws starts to boil.",
        "The Boiling Fist folds its claws and sinks to the floor of the pen. The steam clears, and the Eelmasters are "
        "gone."),
}

#: the weeklies: id -> (title, leviathan's fight, giver, faction, scouting quest it waits on, desc, accept, done)
WEEKLIES = {
    "lev_wk_grandmother_coil": (
        "Grandmother's Week", "lev_grandmother_coil", "bm_trader", "oaren", "kf_grandmother_coil",
        "That serpent ate a crate of my best deepglass on its way through the halls, and she's been eating my porters' "
        "nerve ever since. Ama'zuri found where she sleeps, and Ama'zuri also says nobody's going to kill her with "
        "fewer friends than a war party. I'll pay for a war party, because leviathan scale sells for more than pearls up "
        "top. She heals up and comes back every week, so I'll pay every week too. Go down to the Serpent's Coil and put "
        "Grandmother Coil in the ground.",
        "Take flasks, take food, and take a healer who doesn't panic. I'm not paying for funerals, I'm paying for scale.",
        "You did it, and the porters are carrying again without being bribed. Same time next week, friend? She'll be "
        "back, and so will my money."),
    "lev_wk_the_pale_shark": (
        "White in the Blue", "lev_the_pale_shark", "cw_bellkeeper", "deepcallers", "cw_the_pale_shark",
        "My brother rings his bell up in the kelp, and I ring mine here, and twice this month I've rung it for a diver "
        "who didn't come back up the wall. It's her, the Pale Shark, every time. Malia's learned her run and I've "
        "learned that she doesn't stay dead, because the old Deepcallers killed her once and she came back the next "
        "season. Fine, then we'll kill her every week. Take a proper crew down to the Shark's Run and kill the Pale "
        "Shark.",
        "When she drags somebody out into the blue, hit her hard and fast. That's the only thing that makes her let go.",
        "The bell's quiet tonight, and I like it quiet. I'll ring it once for you, which is a thing I never do for "
        "anybody alive."),
    "lev_wk_the_lure": (
        "The False Light", "lev_the_lure", "lg_deep_hunter", "oaren", "db_the_lure",
        "I hunt with my light dimmed so the deep forgets I'm here, and the Lure hunts with a light like mine turned up "
        "as bright as it'll go. It's taken eleven of my people since the winter, and it took them because they thought "
        "it was one of us calling. It grows the light back every week, the way a weed grows back. Bring every friend "
        "you trust and kill the Lure out on the Glowfields, before somebody else swims toward it.",
        "When its light breaks into little lights, they're the ones it's sending to fetch you. Put them out first.",
        "The plains are dark the right way again. I'll go out tonight with my light dimmed, and nothing will be "
        "pretending to be me."),
    "lev_wk_the_trench_ghost": (
        "Long as the Trench", "lev_the_trench_ghost", "lg_deep_hunter", "oaren", "db_the_trench_ghost",
        "Tikka thinks the Ghost guards the sealed door, and I think it guards nothing and is simply hungry. Either way "
        "it comes up the ledges every week, it takes whoever's on them, and our scouts have stopped going past the "
        "Hollow. I won't send them into the trench while it's there. Gather a war party, go down to the Ghost's Hollow "
        "and kill the Trench Ghost.",
        "Listen for the whisper getting louder. When it does, the Ghost goes for whoever is keeping you all alive.",
        "The scouts went past the Hollow this morning, and every one of them came back. That's the best thing I've "
        "heard all week."),
    "lev_wk_the_walking_hill": (
        "Plates Off the Hill", "lev_the_walking_hill", "bm_tf_goblin_riveter", "deepcallers", "kf_the_walking_hill",
        "Every rivet in Bellmoor's mine, and every plate they hold together came off something I had to fight for. "
        "That old turtle on the Silt Fields grows plates thicker than a hull, and it sheds a new set every week when "
        "the crawlers chew the old ones loose. I can't get them off it while it's alive, and I can't kill it with a "
        "hammer. So I'm hiring a war party every week, for as long as it keeps growing them. Go out to the Silt Fields "
        "and kill the Walking Hill.",
        "It pulls into its shell when it's hurt. Hit the crawlers on its back while it hides, and it'll come out angry.",
        "Look at the thickness on that. I'll have plates for every mat in Bellmoor by spring. Same time next week, and "
        "bring the same crew, because that one knew what it was doing."),
    "lev_wk_the_bell_mother": (
        "The Ringing Light", "lev_the_bell_mother", "td_tf_oaren_clam_singer", "oaren", "cw_the_bell_mother",
        "I sing to the clams all day so they'll open, and every time the Bell Mother rings on the terraces, every clam "
        "in the gardens snaps shut for a day. I used to think her light was beautiful, and it still is, but she grows "
        "a new bell every week and rings it louder. The young singers can't work, and the pearl-takers have nothing to "
        "take. I've never asked anyone to kill anything before. Please gather a war party, go to the Spawning Terraces "
        "and quiet the Bell Mother.",
        "When she rings, her threads drift loose and look for something to hold. Cut them before they find you.",
        "The clams opened this morning, every one of them, and I sang until my light hurt. Thank you. She'll ring "
        "again by next week, and I'm sorry to ask, but I will."),
    "lev_wk_the_boiling_fist": (
        "Break the Fist", "lev_the_boiling_fist", "td_tf_oaren_veteran", "oaren", "cw_the_boiling_fist",
        "Four hundred years ago the Court had no beast like this, and we held the Pickets with spears. Now they loose "
        "the Boiling Fist on my wardens every week, and every week we carry somebody home who'll never glow again. The "
        "captain says it can't be chained by us and can't be killed by a few. Then bring more than a few. The "
        "Eelmasters heal it in the pens after every fight, so I'll pay every week it comes back. Go down to the "
        "Spawning Pens and kill the Boiling Fist.",
        "Its strike boils the water round you. Get out of the steam before the second one comes.",
        "The pens went quiet, and the Court's guards stood at the Pickets without their beast behind them. They looked "
        "smaller. I'll be there next week with the coin, and I'll be watching from the wall."),
}

#: leviathan -> 10 to 12 hand-built epics (name, slot, kind, type, identity for the base, flavour, mix, proc or None).
#: Kyle, 11 Dec 2026, showing an Elemental Mage Staff (two schools, two resistances, spell penetration): "when I'm
#: thinking cool epics I think like this. Like wild shit". So no identity stat lines here: each piece has its own mix
#: (shares of its budget, priced by world/jewelcrafting.stat_costs, then fitted to the item level curve), a resistance
#: that suits the beast it came off, and most carry an Equip: proc with exact numbers. A piece with a proc is fitted a
#: little under the curve (PROC_TAKES) to pay for it. Procs suit the stats (frontier loot rules).
PROC_TAKES = 0.9
#: what a flat point of resistance costs a piece out of the rest of its stats
RES_PRICE = 1.5


def _buff(eid, name, trig, chance, icd, stats, turns=3):
    return {"trigger": trig, "chance": chance, "icd": icd,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns,
                             "stat_mods": stats, "on_target": False}}


LOOT_ROWS = {
    COIL: [
        ("Grandmother's Patience", "main_hand", W, "staff", "nature",
         "Cut from a stalk she'd coiled round for a hundred years. It still bends toward warm water.",
         {"nature_spell_power": .3, "arcane_spell_power": .2, "intellect": .2, "haste": .15, "spell_penetration": .15, "nature_resistance": 10},
         {"trigger": "on_damage_cast", "chance": 5, "icd": 8, "reset_cooldown": {"all": True},
          "describe": "Your damaging spells have a chance to finish every cooldown you have waiting. She waited a "
                      "hundred years, so you needn't."}),
        ("Fang of the Coil", "main_hand", W, "dagger", "assassin", "One of her front teeth. She has others.",
         {"agility": .4, "attack_power": .3, "hit_rating": .15, "crit_chance_physical": .15, "nature_resistance": 5},
         {"trigger": "on_weapon_swing", "chance": 12, "icd": 0, "damage_flat": 90, "school": "nature",
          "heal_flat": 45, "describe": "Your attacks have a chance to inject Ancient Venom for 90 nature damage and "
                                      "heal you for 45 as she feeds."}),
        ("Coilbreaker Greataxe", "main_hand", W, "axe_2h", "strength_crit",
         "Ama'zuri says the blade went into her neck and came out notched. The notch is still there.",
         {"strength": .35, "attack_power": .3, "crit_chance_physical": .2, "stamina": .15, "nature_resistance": 8},
         {"trigger": "on_kill", "chance": 100, "icd": 2,
          "apply_effect": {"effect_id": "lev_coilbreaker", "name": "Grandmother's Hunger", "effect_type": "buff",
                           "duration": 4, "stat_mods": {"strength": 160, "haste": 30}, "on_target": False},
          "describe": "Your killing blows fill you with Grandmother's Hunger: 160 Strength and 30 Haste Rating for 4 "
                      "turns."}),
        ("Coilscale Battleplate", "chest", A, "plate", "tank",
         "Her scales overlap the way good plate should, and they've taken worse hits than yours.",
         {"stamina": .45, "defense_rating": .2, "parry_rating": .2, "block_value": .15, "nature_resistance": 10},
         dict(_buff("lev_old_scales", "The Coil Closes", "on_damage_taken", 10, 4, {"armor_pct": 15,
                                                                                    "damage_taken_pct": -0.08}),
              describe="When you're struck, you have a chance to coil up: 15% more armour and 8% less damage taken "
                       "for 3 turns.")),
        ("Coil-Hide Leggings", "legs", A, "leather", "healer",
         "Soft as kelp and as tough as her. Healers who wear them say the halls feel smaller.",
         {"healing_power": .5, "spirit": .2, "intellect": .15, "mp5": .15, "nature_resistance": 10},
         {"trigger": "on_heal_cast", "chance": 10, "icd": 3, "smart_heal_pct": 25,
          "describe": "Your heals have a chance to coil out to your most wounded ally for 25% as much again."}),
        ("Kelpwoven Coil Vestments", "chest", A, "cloth", "high_healer",
         "Bellmoor's weavers used her shed skin for the lining. They wouldn't take money for it.",
         {"healing_power": .55, "intellect": .25, "mp5": .2, "nature_resistance": 10},
         {"trigger": "on_heal_cast", "chance": 10, "icd": 3, "grant_resource": {"resource": "mana", "amount": 120},
          "describe": "Your heals have a chance to restore 120 mana."}),
        ("Shed Skin of the Coil", "back", A, None, "wildheart",
         "A whole season's shed skin, light enough to swim in and old enough to remember the bell going down.",
         {"agility": .35, "intellect": .25, "stamina": .25, "haste": .15, "nature_resistance": 12},
         {"trigger": "on_damage_taken", "chance": 8, "icd": 5, "heal_flat": 160,
          "describe": "When you're struck, you have a chance to slough the wound off like an old skin, healing you "
                      "for 160."}),
        ("Eye of the Old Serpent", "neck", A, None, "caster_crit",
         "Pearl-white and as big as a fist. If you look into it long enough, it looks back.",
         {"spell_power": .45, "crit_chance_spell": .3, "spell_penetration": .25, "nature_resistance": 6},
         {"trigger": "on_crit", "chance": 20, "icd": 3, "grant_resource": {"resource": "mana", "amount": 90},
          "describe": "Your critical strikes have a chance to restore 90 mana as the Eye looks back."}),
        ("The Hundred-Year Heart", "trinket", A, None, "tank",
         "Her heart, or a stone that grew where it used to be. It beats about once an hour.",
         {"stamina": .6, "defense_rating": .4, "nature_resistance": 6},
         {"trigger": "on_damage_taken", "chance": 10, "icd": 6, "heal_flat": 300,
          "describe": "When you're struck, you have a chance to take a Slow, Old Breath that heals you for 300."}),
        ("Coilback Spaulders", "shoulder", A, "mail", "earthen",
         "Two of her ridge-plates, still green at the edges where the kelp grew into them.",
         {"agility": .35, "intellect": .25, "attack_power": .25, "haste": .15, "nature_resistance": 8}, None),
        ("Bellmoor Mourning Cuffs", "wrist", A, "cloth", "spirit_caster",
         "Bellmoor's weavers wore these to ring the drowned bell. They'd like you to keep them now.",
         {"spell_power": .45, "intellect": .3, "spirit": .25, "nature_resistance": 5}, None),
    ],
    SHARK: [
        ("Pale Hunter's Spear", "main_hand", W, "polearm", "trailblazer",
         "The old Deepcallers' boat-spear that killed her once. They fished it out of her the second time.",
         {"agility": .4, "attack_power": .3, "crit_chance_physical": .2, "stamina": .1, "frost_resistance": 8},
         dict(_buff("lev_blood_in_the_water", "Blood in the Water", "on_crit", 25, 3, {"haste": 45,
                                                                                         "attack_power": 90}),
              describe="Your critical strikes have a chance to put Blood in the Water: 45 Haste Rating and 90 attack "
                       "power for 3 turns.")),
        ("Shark-Jaw Knuckles", "main_hand", W, "fist_weapon", "agility",
         "Two rows of her teeth riveted to brass. The goblins call them the dentist.",
         {"agility": .45, "attack_power": .3, "hit_rating": .15, "stamina": .1, "frost_resistance": 5},
         {"trigger": "on_weapon_swing", "chance": 12, "icd": 0, "damage_flat": 80, "school": "physical",
          "describe": "Your attacks have a chance to bite with Rows of Teeth for 80 physical damage."}),
        ("Sharkskin Bulwark", "off_hand", W, "shield", "shield_tank",
         "Pale hide stretched on a reefiron frame. Blades slide off it the way they slid off her.",
         {"stamina": .5, "block_value": .3, "defense_rating": .2, "frost_resistance": 8},
         {"trigger": "on_block", "chance": 20, "icd": 3, "damage_flat": 70, "school": "physical",
          "describe": "When you block, you have a chance to rake your attacker with sharkskin for 70 physical "
                      "damage."}),
        ("Ghost-Shark Hauberk", "chest", A, "mail", "tide_healer",
         "Scale as white as she was. On the wall it's very hard to see the wearer against the blue.",
         {"healing_power": .5, "intellect": .3, "mp5": .2, "frost_resistance": 10},
         dict(_buff("lev_feeding_frenzy", "Feeding Frenzy", "on_heal_cast", 10, 4, {"haste": 45}),
              describe="Your heals have a chance to set off a Feeding Frenzy: 45 Haste Rating for 3 turns.")),
        ("Ampullae Circlet", "head", A, "mail", "mail_caster",
         "Set with the little pores she felt you through. The wearer feels the water move before anything comes.",
         {"spell_power": .4, "intellect": .2, "crit_chance_spell": .2, "haste": .2, "frost_resistance": 8},
         dict(_buff("lev_ampullae", "Feel the Water Move", "on_damage_cast", 10, 3, {"crit_chance_spell": 45}),
              describe="Your damaging spells have a chance to grant 45 Spell Crit Rating for 3 turns.")),
        ("Pale Fin Mantle", "shoulder", A, "cloth", "frost",
         "Two fin-tips of a shark the length of a boat, and they're still cold.",
         {"frost_spell_power": .3, "fire_spell_power": .2, "intellect": .25, "spell_penetration": .25, "frost_resistance": 8},
         {"trigger": "on_damage_cast", "chance": 10, "icd": 2, "damage_flat": 75, "school": "frost",
          "describe": "Your damaging spells have a chance to drag a Cold Wake behind them for 75 frost damage."}),
        ("Wallrunner Treads", "feet", A, "leather", "bear",
         "Made for the switchbacks on the wall, so you can stand on a ledge and not be knocked off it.",
         {"stamina": .4, "agility": .3, "dodge_rating": .3, "frost_resistance": 8},
         dict(_buff("lev_off_the_wall", "Off the Wall", "on_avoid", 20, 3, {"agility": 90}),
              describe="When you dodge or parry, you have a chance to kick Off the Wall for 90 Agility over 3 "
                       "turns.")),
        ("Shark's-Tooth Choker", "neck", A, None, "healer", "Three teeth on a sealskin cord. Malia wears the fourth.",
         {"healing_power": .55, "intellect": .25, "mp5": .2, "frost_resistance": 5},
         {"trigger": "on_heal_cast", "chance": 10, "icd": 4, "smart_heal_pct": 25,
          "describe": "Your heals have a chance to Pass the Tooth, sending 25% as much again to your most wounded "
                      "ally."}),
        ("Ampulla of the Pale Shark", "trinket", A, None, "rogue_crit",
         "The little jelly-filled pore she felt your heartbeat through. Now it feels theirs.",
         {"attack_power": .6, "hit_rating": .4, "frost_resistance": 4},
         dict(_buff("lev_smell_blood", "Smell Blood", "on_crit", 15, 6, {"crit_chance_physical": 60}),
              describe="Your critical strikes have a chance to make you Smell Blood: 60 Crit Rating for 3 turns.")),
        ("Reef Wall Legplates", "legs", A, "plate", "strength_crit",
         "Cut to climb the wall in. The knees are scraped white from a hundred switchbacks.",
         {"strength": .4, "stamina": .3, "crit_chance_physical": .3, "frost_resistance": 10}, None),
        ("Finless Grips", "hands", A, "cloth", "frost",
         "Sewn from the stub where the Deepcallers took her fin. They're never quite warm.",
         {"frost_spell_power": .3, "shadow_spell_power": .2, "crit_chance_spell": .3, "intellect": .2, "frost_resistance": 6},
         {"trigger": "on_kill", "chance": 100, "icd": 2, "grant_resource": {"resource": "mana", "amount": 200},
          "describe": "Your killing blows restore 200 mana as you feed."}),
    ],
    LURE: [
        ("The Lure's Own Light", "off_hand", W, "tome", "arcane_crit",
         "The lamp off her stalk, bound in black coral. It still glows like an Oaren saying hello.",
         {"arcane_spell_power": .25, "fire_spell_power": .2, "intellect": .25, "crit_chance_spell": .3, "arcane_resistance": 8},
         {"trigger": "on_damage_cast", "chance": 10, "icd": 3, "damage_flat": 100, "school": "arcane",
          "describe": "Your damaging spells have a chance to make the Lure Flicker for 100 arcane damage."}),
        ("Deeplight Wand", "ranged", W, "wand", "arcane",
         "A filament from the lure's edge, sealed in deepglass. It points at whatever is hiding.",
         {"arcane_spell_power": .3, "frost_spell_power": .2, "spell_penetration": .3, "intellect": .2, "arcane_resistance": 5}, None),
        ("Abyssal Crossbow", "ranged", W, "crossbow", "deadeye",
         "Strung with her jaw sinew. It has never once missed a light in the dark.",
         {"agility": .4, "attack_power": .35, "hit_rating": .25, "arcane_resistance": 5},
         dict(_buff("lev_lure_sighted", "Lure-Sighted", "on_weapon_swing", 12, 3, {"attack_power": 140}),
              describe="Your attacks have a chance to grant 140 attack power for 3 turns.")),
        ("Lanternfish Aegis", "off_hand", W, "shield", "mender",
         "A shield of her lit scales. Allies standing behind it glow a little warmer.",
         {"healing_power": .55, "intellect": .25, "mp5": .2, "arcane_resistance": 8},
         {"trigger": "on_heal_cast", "chance": 12, "icd": 3, "smart_heal_pct": 30,
          "describe": "Your heals have a chance to send 30% as much again to your most wounded ally."}),
        ("Anglerhide Jerkin", "chest", A, "leather", "skirmisher",
         "Black hide that drinks light. In the Abyss the wearer is a shadow among shadows.",
         {"agility": .4, "attack_power": .35, "hit_rating": .25, "arcane_resistance": 10},
         dict(_buff("lev_into_the_dark", "Into the Dark", "on_avoid", 20, 3, {"attack_power": 120,
                                                                              "crit_chance_physical": 30}),
              describe="When you dodge or parry, you have a chance to slip Into the Dark for 120 attack power and 30 "
                       "Crit Rating over 3 turns.")),
        ("Gulf-Jaw Greaves", "legs", A, "plate", "tank", "Hinged like her jaw, so they open wide and close tight.",
         {"stamina": .45, "defense_rating": .25, "parry_rating": .3, "arcane_resistance": 10},
         {"trigger": "on_parry", "chance": 25, "icd": 2, "damage_flat": 90, "school": "physical",
          "describe": "When you parry, you have a chance to Snap Shut on your attacker for 90 physical damage."}),
        ("Bait-Line Cord", "waist", A, "mail", "hunter",
         "The stalk she dangled her light from, braided into a belt that never tangles.",
         {"agility": .4, "attack_power": .35, "intellect": .25, "arcane_resistance": 6}, None),
        ("Lure-Lit Signet", "ring", A, None, "agility",
         "A tiny lit pearl from her throat. It flickers faster when there's danger.",
         {"agility": .4, "attack_power": .35, "haste": .25, "arcane_resistance": 5},
         dict(_buff("lev_borrowed_light", "Borrowed Light", "on_crit", 15, 5, {"haste": 45}),
              describe="Your critical strikes have a chance to flicker with Borrowed Light: 45 Haste Rating for 3 "
                       "turns.")),
        ("The Second Light", "trinket", A, None, "healer",
         "She had two. Nobody ever saw the second one, because everybody who did was already swimming toward it.",
         {"healing_power": .6, "mp5": .4, "arcane_resistance": 4},
         dict(_buff("lev_flicker_faster", "Flicker Faster", "on_heal_cast", 12, 5, {"haste": 60}),
              describe="Your heals have a chance to make you Flicker Faster: 60 Haste Rating for 3 turns.")),
        ("Angler's Veil", "head", A, "cloth", "arcane",
         "A hood of her lit skin. Lastglow's children say whoever wears it is easy to find in the dark.",
         {"spell_power": .45, "intellect": .25, "spell_penetration": .3, "arcane_resistance": 8},
         {"trigger": "on_damage_cast", "chance": 8, "icd": 4, "grant_resource": {"resource": "mana", "amount": 100},
          "describe": "Your damaging spells have a chance to light a Lamp in the Dark, restoring 100 mana."}),
        ("Filament Needle", "main_hand", W, "dagger", "haste_caster",
         "A single lit thread from her lure, hardened in deepglass. It hums when you cast.",
         {"spell_power": .5, "haste": .3, "intellect": .2, "arcane_resistance": 5}, None),
    ],
    GHOST: [
        ("Ghostbone Greatsword", "main_hand", W, "sword_2h", "vanguard",
         "A spar of her pale bone, ground to an edge. It's lighter than it looks, which is unsettling.",
         {"strength": .4, "attack_power": .3, "hit_rating": .2, "stamina": .1, "frost_resistance": 6,
          "shadow_resistance": 6},
         {"trigger": "on_weapon_swing", "chance": 12, "icd": 0, "damage_flat": 110, "school": "frost",
          "describe": "Your attacks have a chance to cut with the Pale Edge for 110 frost damage."}),
        ("Ghost-Light Glaives", "ranged", W, "thrown", "sharpshooter",
         "Thin bone blades that whistle in water. She never made a sound, and these are louder than she was.",
         {"agility": .4, "attack_power": .35, "crit_chance_physical": .25, "shadow_resistance": 5},
         {"trigger": "on_crit", "chance": 15, "icd": 3, "reset_cooldown": {"all": True, "turns": 2},
          "describe": "Your critical strikes have a chance to knock 2 turns off every cooldown you have."}),
        ("Translucent Shroud", "chest", A, "cloth", "shadow",
         "You can see through it, mostly. What you can't see through moves.",
         {"shadow_spell_power": .4, "frost_spell_power": .25, "intellect": .15, "spell_penetration": .2,
          "shadow_resistance": 8, "frost_resistance": 8},
         dict(_buff("lev_through_the_veil", "Through the Veil", "on_damage_cast", 10, 3, {"spell_power": 90,
                                                                                            "spell_penetration": 20}),
              describe="Your damaging spells have a chance to pull you Through the Veil: 90 spell power and 20 "
                       "spell penetration for 3 turns.")),
        ("Trench-Ghost Visage", "head", A, "plate", "crusader",
         "A helm cut from the front of her skull. The eye-holes were her eye-holes.",
         {"strength": .3, "intellect": .25, "attack_power": .25, "crit_chance_physical": .2, "shadow_resistance": 8},
         {"trigger": "on_weapon_swing", "chance": 10, "icd": 2, "heal_flat": 100,
          "describe": "Your attacks have a chance to mend you with Ghostly Light for 100."}),
        ("Hollowed Grips", "hands", A, "leather", "rogue_crit",
         "Cold, always, as cold as the bottom of the trench. Your hands get used to it.",
         {"agility": .4, "attack_power": .35, "crit_chance_physical": .25, "frost_resistance": 6},
         {"trigger": "on_weapon_swing", "chance": 10, "icd": 0, "damage_flat": 60, "school": "frost",
          "describe": "Your attacks have a chance to leave Trench-Cold in the wound for 60 frost damage."}),
        ("Trench Warden's Gauntlets", "hands", A, "mail", "tide_healer",
         "Lastglow's wardens made them from her fin-bones, and they gave them away because nobody would wear them.",
         {"healing_power": .5, "intellect": .3, "haste": .2, "frost_resistance": 8}, None),
        ("Cold-Water Cloak", "back", A, None, "tank_any",
         "A sheet of her torn-sail fin. Water runs off it, and so do most other things.",
         {"stamina": .6, "dodge_rating": .4, "frost_resistance": 7, "shadow_resistance": 7},
         dict(_buff("lev_fade", "Fade Into the Trench", "on_damage_taken", 8, 5, {"damage_taken_pct": -0.2}, 2),
              describe="When you're struck, you have a chance to Fade Into the Trench and take 20% less damage for 2 "
                       "turns.")),
        ("Pale Lamp Band", "ring", A, None, "haste_caster",
         "A ring of her bone round a speck of Oaren light that she swallowed and never put out.",
         {"spell_power": .45, "haste": .3, "intellect": .25, "shadow_resistance": 5}, None),
        ("Lantern Swallowed Whole", "trinket", A, None, "shadow",
         "The Oaren lamp she swallowed, still burning in a twist of her gut. It's warmer than you'd think.",
         {"spell_power": .6, "spell_penetration": .4, "shadow_resistance": 4},
         {"trigger": "on_damage_cast", "chance": 10, "icd": 4, "damage_flat": 120, "school": "shadow",
          "describe": "Your damaging spells have a chance to let out the Swallowed Light for 120 shadow damage."}),
        ("Pale Ribcage Pauldrons", "shoulder", A, "plate", "tank",
         "Two of her ribs, bent round a steel frame. When something hits them, they close.",
         {"stamina": .5, "defense_rating": .25, "block_value": .25, "frost_resistance": 6, "shadow_resistance": 6},
         dict(_buff("lev_ribs_close", "The Ribs Close", "on_block", 15, 4, {"armor_pct": 20}, 2),
              describe="When you block, you have a chance to close The Ribs: 20% more armour for 2 turns.")),
        ("Trench-Walker Breeches", "legs", A, "leather", "spirit_healer",
         "Lastglow's wardens wear them to walk the trench floor. They've never been dry.",
         {"healing_power": .5, "intellect": .25, "spirit": .25, "shadow_resistance": 8}, None),
    ],
    HILL: [
        ("Hillbreaker Maul", "main_hand", W, "mace_2h", "bear_weapon",
         "A root of the oldest holdfast on its back, gone as hard as iron. Bears, and the druids who become them, "
         "swing it like a twig.",
         {"stamina": .4, "agility": .3, "dodge_rating": .3, "nature_resistance": 10},
         dict(_buff("lev_into_the_shell", "Into the Shell", "on_damage_taken", 10, 5, {"armor_pct": 20}),
              describe="When you're struck, you have a chance to pull Into the Shell: 20% more armour for 3 turns.")),
        ("Holdfast Keeper's Blade", "main_hand", W, "sword_1h", "tank",
         "Forged in Bellmoor from a holdfast plate and a brinesilver edge. It's heavy for its size, so it stays where "
         "you put it.",
         {"stamina": .4, "strength": .2, "defense_rating": .2, "parry_rating": .2, "nature_resistance": 5}, None),
        ("Carapace of the Walking Hill", "off_hand", W, "shield", "shield_tank",
         "A plate off its shell, cut round and backed with ironkelp. Moss still grows on the front.",
         {"stamina": .5, "block_value": .3, "defense_rating": .2, "nature_resistance": 8},
         {"trigger": "on_block", "chance": 20, "icd": 3, "heal_flat": 120,
          "describe": "When you block, you have a chance to Hold Fast and heal for 120."}),
        ("Silt-Stride Sabatons", "feet", A, "plate", "strength_crit",
         "Made for walking the Silt Fields without sinking. They leave a print that's still there a week later.",
         {"strength": .4, "crit_chance_physical": .3, "hit_rating": .3, "nature_resistance": 5}, None),
        ("Idol of the Walking Hill", "ranged", W, "idol", "healer",
         "A knot of holdfast root carved into a turtle with a forest on its back. It's always a little damp.",
         {"healing_power": .6, "mp5": .4, "nature_resistance": 4},
         {"trigger": "on_heal_cast", "chance": 10, "icd": 4, "grant_resource": {"resource": "mana", "amount": 90},
          "describe": "Your heals have a chance to draw on Old Growth, restoring 90 mana."}),
        ("Rootwoven Wristwraps", "wrist", A, "leather", "healer",
         "Holdfast fibre woven by Bellmoor's Oaren. They tighten a little when someone near you is hurt.",
         {"healing_power": .5, "intellect": .3, "spirit": .2, "nature_resistance": 5}, None),
        ("Mossback Mantle", "shoulder", A, "cloth", "nature",
         "Two pads of living moss off its shell, stitched to sea silk. Nobody's found a way to stop it growing.",
         {"nature_spell_power": .3, "fire_spell_power": .2, "intellect": .3, "crit_chance_spell": .2, "nature_resistance": 8},
         dict(_buff("lev_slow_tide", "Slow Tide", "on_damage_cast", 8, 4, {"haste": 45}),
              describe="Your damaging spells have a chance to catch the Slow Tide: 45 Haste Rating for 3 turns.")),
        ("Stone-Heart Girdle", "waist", A, "mail", "mail_caster",
         "Linked from the little stones it swallows to keep itself on the floor.",
         {"spell_power": .45, "intellect": .3, "crit_chance_spell": .25, "nature_resistance": 5}, None),
        ("The Hill's Long Memory", "trinket", A, None, "bear",
         "A ring of its shell, one band for every year. Somebody stopped counting at four hundred.",
         {"stamina": .4, "dodge_rating": .35, "agility": .25, "nature_resistance": 4},
         dict(_buff("lev_old_footing", "Old Footing", "on_avoid", 15, 5, {"dodge_rating": 60}),
              describe="When you dodge or parry, you have a chance to find Old Footing: 60 Dodge Rating for 3 "
                       "turns.")),
        ("Barnacle-Strung Longbow", "ranged", W, "bow", "deadeye",
         "Ironkelp limbs and a string of its own sinew. The barnacles on the grip are still alive.",
         {"agility": .45, "attack_power": .35, "hit_rating": .2, "nature_resistance": 5},
         {"trigger": "on_weapon_swing", "chance": 10, "icd": 2, "damage_flat": 90, "school": "nature",
          "describe": "Your attacks have a chance to loose Barnacle Shards for 90 nature damage."}),
        ("Turtleback Hauberk", "chest", A, "mail", "hunter",
         "Scale cut from the soft plates under its shell. It bends where a hauberk shouldn't, which is the point.",
         {"agility": .4, "attack_power": .35, "intellect": .25, "nature_resistance": 10}, None),
    ],
    BELL: [
        ("Clapper of the Bell Mother", "main_hand", W, "mace_1h", "healer",
         "The weight that hung in the middle of her bell. It still hums when you hold it still.",
         {"healing_power": .55, "intellect": .25, "mp5": .2, "holy_resistance": 5},
         {"trigger": "on_heal_cast", "chance": 10, "icd": 4, "smart_heal_pct": 30,
          "describe": "Your heals have a chance to make The Bell Ring, sending 30% as much again to your most "
                      "wounded ally."}),
        ("Tolling Greatstaff", "main_hand", W, "staff", "holy",
         "A rod of gold-white coral from the terraces, hung with a ring of her bell. It tolls when you cast.",
         {"holy_spell_power": .3, "fire_spell_power": .2, "intellect": .3, "crit_chance_spell": .2, "holy_resistance": 10},
         {"trigger": "on_damage_cast", "chance": 10, "icd": 3, "damage_flat": 110, "school": "holy",
          "describe": "Your damaging spells have a chance to Toll for 110 holy damage."}),
        ("Bell-Gold Breastplate", "chest", A, "plate", "plate_healer",
         "Plate washed in the gold of her bell. It glows faintly when the wearer heals, the way she did.",
         {"healing_power": .5, "intellect": .3, "mp5": .2, "holy_resistance": 10},
         {"trigger": "on_heal_cast", "chance": 10, "icd": 4, "grant_resource": {"resource": "mana", "amount": 120},
          "describe": "Your heals have a chance to Ring Out, restoring 120 mana."}),
        ("Libram of the Ringing Light", "ranged", W, "libram", "healer",
         "The hymns Tidelight's singers wrote for her before she started stinging. The pages glow at the edges.",
         {"healing_power": .6, "intellect": .4, "holy_resistance": 4},
         dict(_buff("lev_hymn_rises", "The Hymn Rises", "on_heal_cast", 12, 5, {"haste": 50}),
              describe="Your heals have a chance to make The Hymn Rise: 50 Haste Rating for 3 turns.")),
        ("Glasswing Cowl", "head", A, "cloth", "high_healer",
         "Cut from the edge of her bell, as clear as glass. You can almost see what the wearer's thinking.",
         {"healing_power": .5, "spirit": .25, "intellect": .25, "holy_resistance": 8}, None),
        ("Stinging Thread", "off_hand", W, "dagger", "assassin",
         "One of her trailing threads, dried and stiffened into a blade. It still stings.",
         {"agility": .4, "attack_power": .35, "hit_rating": .25, "nature_resistance": 5},
         {"trigger": "on_weapon_swing", "chance": 12, "icd": 0, "damage_flat": 70, "school": "nature",
          "describe": "Your attacks have a chance to Sting for 70 nature damage."}),
        ("Trailing Tendril Leggings", "legs", A, "leather", "rogue_crit",
         "Long and loose like her threads, and just as hard to get hold of.",
         {"agility": .4, "attack_power": .3, "crit_chance_physical": .3, "holy_resistance": 8}, None),
        ("Bellward Pauldrons", "shoulder", A, "plate", "shield_tank",
         "Two curved plates of her bell, backed with reefiron. Blows ring off them.",
         {"stamina": .45, "defense_rating": .25, "block_value": .3, "holy_resistance": 8}, None),
        ("The Ringing Pearl", "trinket", A, None, "caster_crit",
         "A pearl that formed inside her bell and rang every time she did. It still does, quietly.",
         {"spell_power": .6, "crit_chance_spell": .4, "holy_resistance": 4},
         dict(_buff("lev_resonance", "Resonance", "on_crit", 15, 5, {"spell_power": 100}),
              describe="Your critical strikes have a chance to set up Resonance: 100 spell power for 3 turns.")),
        ("Bell-Glass Wand", "ranged", W, "wand", "holy",
         "A sliver of her bell, sealed in deepglass. It glows gold when it's pointed at something hurt.",
         {"holy_spell_power": .3, "shadow_spell_power": .2, "intellect": .3, "haste": .2, "holy_resistance": 5}, None),
        ("Gilded Ribbon Girdle", "waist", A, "plate", "strength",
         "Gold-washed links hung with ribbons of her bell. They ring when you swing.",
         {"strength": .4, "attack_power": .3, "crit_chance_physical": .3, "holy_resistance": 5}, None),
    ],
    FIST: [
        ("Cavitation Knuckles", "main_hand", W, "fist_weapon", "agility",
         "Two of its club-plates riveted to a brass grip. Punch hard enough and the water flashes.",
         {"agility": .4, "attack_power": .35, "crit_chance_physical": .25, "fire_resistance": 5},
         {"trigger": "on_weapon_swing", "chance": 12, "icd": 0, "damage_flat": 100, "school": "fire",
          "describe": "Your attacks have a chance to land a Boiling Strike for 100 fire damage."}),
        ("Club of the Boiling Fist", "main_hand", W, "mace_2h", "strength_crit",
         "Its whole striking claw, hafted on reefiron. Swing it underwater and they'll hear the crack a mile off.",
         {"strength": .4, "attack_power": .3, "crit_chance_physical": .3, "fire_resistance": 8},
         {"trigger": "on_crit", "chance": 20, "icd": 3, "damage_flat": 120, "school": "fire",
          "describe": "Your critical strikes have a chance to make The Water Boil for 120 fire damage."}),
        ("Eelmaster's Feeding Axe", "off_hand", W, "axe_1h", "strength_hit",
         "The Court's keepers cut its food with this. It's never been cleaned, and it never needed to be.",
         {"strength": .4, "hit_rating": .3, "attack_power": .3, "fire_resistance": 5}, None),
        ("Kettle-Shell Gauntlets", "hands", A, "plate", "tank",
         "Cut from the plates over its eyes. They're hot to the touch, always.",
         {"stamina": .45, "parry_rating": .3, "defense_rating": .25, "fire_resistance": 8},
         {"trigger": "on_parry", "chance": 25, "icd": 2, "damage_flat": 80, "school": "fire",
          "describe": "When you parry, you have a chance to Counterpunch for 80 fire damage."}),
        ("Sixteen-Colour Gaze", "head", A, "mail", "mail_caster",
         "A helm set with lenses from its eyes. It sees colours nobody has names for, and so do you.",
         {"fire_spell_power": .3, "nature_spell_power": .2, "intellect": .3, "crit_chance_spell": .2, "fire_resistance": 8},
         dict(_buff("lev_every_colour", "Every Colour", "on_damage_cast", 10, 4, {"crit_chance_spell": 50}),
              describe="Your damaging spells have a chance to show you Every Colour: 50 Spell Crit Rating for 3 "
                       "turns.")),
        ("Brinepool Robes", "chest", A, "cloth", "fire",
         "Sea silk soaked in the boiling water round its pen. It's never been cold since.",
         {"fire_spell_power": .3, "shadow_spell_power": .2, "intellect": .25, "haste": .25, "fire_resistance": 10}, None),
        ("Totem of the Boiling Marsh", "ranged", W, "totem", "tide_healer",
         "A plate of its shell carved with the Oaren's old warding. It stays warm in your hand.",
         {"healing_power": .6, "mp5": .4, "fire_resistance": 4},
         {"trigger": "on_heal_cast", "chance": 10, "icd": 4, "grant_resource": {"resource": "mana", "amount": 100},
          "describe": "Your heals have a chance to Draw the Heat, restoring 100 mana."}),
        ("Rainbow-Plate Bracers", "wrist", A, "mail", "tide_healer",
         "Two plates off its tail, each a different colour depending on the light.",
         {"healing_power": .5, "intellect": .3, "haste": .2, "fire_resistance": 5}, None),
        ("The Fist's Last Strike", "trinket", A, None, "strength_crit",
         "The flash it made the moment it died, caught in a twist of deepglass.",
         {"strength": .5, "crit_chance_physical": .5, "fire_resistance": 4},
         dict(_buff("lev_faster_than_sight", "Faster Than Sight", "on_weapon_swing", 10, 5, {"haste": 60}),
              describe="Your attacks have a chance to strike Faster Than Sight: 60 Haste Rating for 3 turns.")),
        ("Marshglass Rifle", "ranged", W, "gun", "deadeye",
         "A goblin barrel with a sight cut from its eye-lens. You can see through the steam with it.",
         {"agility": .4, "attack_power": .35, "crit_chance_physical": .25, "fire_resistance": 5}, None),
        ("Strike-Plate Treads", "feet", A, "leather", "bear",
         "Its belly plates, made to take a hit from something that hits faster than sight.",
         {"stamina": .45, "agility": .3, "dodge_rating": .25, "fire_resistance": 5}, None),
    ],

}


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, d):
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _template(mix):
    """The stat family an epic's own mix leans toward, so its sockets and socket bonus suit it (a healer's shield
    took +5 Strength from its base's line): healing first, then caster, agility, strength; a stamina piece with no
    main stat (a tank's cloak, a tank's trinket) takes the stamina bonus."""
    g = mix.get
    if g("healing_power") or g("mp5") or g("spirit", 0) >= .2 and not g("strength"):
        return "spi_healer"
    caster = g("intellect", 0) + sum(v for k, v in mix.items() if k.endswith("spell_power"))
    if g("strength") and g("intellect"):
        return "str_int_hybrid"
    if g("agility") and g("intellect", 0) >= .2:
        return "agi_int_hybrid"
    if caster >= max(g("agility", 0), g("strength", 0), .01):
        return "int_caster"
    if g("agility"):
        return "agi_physical"
    if g("strength"):
        return "str_physical"
    return "str_int_hybrid" if g("stamina") else "str_physical"


def build_loot(bad):
    import build_crafted_gear as C
    import build_faction_rewards as BFR
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    from tools.build_return_voyage_content import kit_slug
    C.PICKER = Picker()
    out, names = {}, set()
    for lev, rows in LOOT_ROWS.items():
        if not 10 <= len(rows) <= 12:
            bad.append(f"{lev}: 10 to 12 pieces (Kyle), not {len(rows)}")
        built = []
        for (name, slot, kind, typ, ident, flavour, mix, proc) in rows:
            if name in names:
                bad.append(f"{name}: twice")
            names.add(name)
            iid = "lev_" + kit_slug(name)
            d, b = BFR.author_unique(iid, name, slot, kind, typ, ident, ILVL, "epic", flavour, 0)
            bad += [f"{lev}: {x}" for x in b]
            for k in ("price", "faction"):
                d.pop(k, None)
            d["item_id"] = iid
            d["flavor_text"] = flavour
            d["sell_price"] = max(d.get("sell_price", 0), ILVL * 80)
            # the hand-built mix in place of the identity's line: shares of the budget, each stat bought at its own
            # price; a resistance is a flat number (its price is steep, so it comes out of the rest of the budget)
            from world import jewelcrafting as J
            from entities.item_budget import PRIMARY, budget_ratio
            costs = J.stat_costs()
            res = {k: v for k, v in mix.items() if k.endswith("_resistance")}
            shares = {k: v for k, v in mix.items() if k not in res}
            bad += [f"{name}: no price for {k}" for k in shares if k not in costs]
            if abs(sum(shares.values()) - 1.0) > 0.01:
                bad.append(f"{name}: the mix comes to {sum(shares.values()):.2f}")
            d["primary_stats"] = {k: 100 * v / costs[k] for k, v in shares.items() if k in PRIMARY}
            d["secondary_stats"] = {k: 100 * v / costs[k] for k, v in shares.items() if k not in PRIMARY}
            if proc:
                d["proc"] = dict(proc)
            d["stat_template"] = _template(shares)
            unclash(d)
            target = PROC_TAKES if proc else 1.0
            fit_to_curve(d, target)
            full = sum(v * costs.get(k, 1.0) for g in ("primary_stats", "secondary_stats") for k, v in d[g].items())
            # the item curve doesn't price resistances (entities/item_budget: "not priced"), and the stat table's 10
            # a point is the price of a resistance gem; a raid epic's flavour resistance is charged RES_PRICE a point
            taken = sum(n * RES_PRICE for k, n in res.items())
            if taken > 0.3 * full:
                bad.append(f"{name}: its resistances take {taken / full:.0%} of the budget")
            f = (full - taken) / full
            for grp in ("primary_stats", "secondary_stats"):
                d[grp] = {k: v * f for k, v in d[grp].items()}
            d["secondary_stats"].update(res)
            for grp in ("primary_stats", "secondary_stats"):
                d[grp] = {k: int(round(v)) for k, v in d[grp].items()}
            built.append(d)
        out[lev] = built
    return out


#: the new three's kits, on the Coil's shape (the boss scripts carry the real fight): name -> [(ability, school), ...]
NEW_KITS = {
    HILL: [("The Shell Comes Down", "physical"), ("Flipper Sweep", "physical"), ("Pulled Under the Silt", "nature"),
           ("The Floor Tilts", "nature"), ("A Hundred Years Awake", "nature")],
    BELL: [("Bell-Weight", "holy"), ("Stinging Threads", "nature"), ("Tangled in Threads", "nature"),
           ("The Bell Rings", "holy"), ("Light Drawn Upward", "holy")],
    FIST: [("The Fist", "physical"), ("Cavitation", "fire"), ("Speared and Dragged", "physical"),
           ("The Water Boils", "fire"), ("Faster Than Sight", "fire")],
}


def ensure_new():
    """The new three's creature rows, kits and stand-in sprites. A sprite that's already there (Kyle's LV2 art, once
    it's sliced in) is never touched."""
    from PIL import Image, ImageEnhance
    import colorsys
    cr = load(CREATURES)
    kits = load(ROOT / "data/creatures/ability_kits.json")
    base = kits["kits"]["grandmother_coil"]
    for lev, (kid, spr, school, src, hue, sat) in NEW.items():
        cr["creatures"][lev] = dict(cr["creatures"].get(lev) or {}, template="beast_large", level_range=[60, 60],
                                    is_boss=True, ability_kit=kid, boss_multiplier=5.0)
        kit = []
        for (row, (name, sch)) in zip(base, NEW_KITS[lev]):
            a = json.loads(json.dumps(row))
            a["name"], a["school"] = name, sch
            kit.append(a)
        kits["kits"][kid] = kit
        out = ROOT / "assets/creatures" / f"{spr}.png"
        if not out.exists():
            im = Image.open(ROOT / "assets/creatures" / f"{src}.png").convert("RGBA")
            big = im.resize((600, int(600 * im.height / im.width)), Image.LANCZOS)
            px = big.load()
            for y in range(big.height):
                for x in range(big.width):
                    r, g, b, a = px[x, y]
                    if a:
                        h, l, sv = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
                        r2, g2, b2 = colorsys.hls_to_rgb(-hue if hue < 0 else (h + hue) % 1.0, l, min(1.0, sv * sat))
                        px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)
            big.save(out)
    save(CREATURES, cr)
    save(ROOT / "data/creatures/ability_kits.json", kits)


def main():
    bad = []
    ensure_new()
    loot = build_loot(bad)
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1

    cr = load(CREATURES)
    for lev, t in TUNE.items():
        c = cr["creatures"][lev]
        c["quest_only"] = True
        c["raid_boss"] = True
        c["tune"] = dict(t)
    save(CREATURES, cr)

    fj = load(FIGHTS)
    for fid, (lev, zone, at, where, intro, won) in LAIRS.items():
        fj["fights"][fid] = {"zone": zone, "at": list(at), "radius": 3, "level": 60, "waves": [[lev]],
                             "intro": intro, "between": [], "won": won, "objective": fid, "where": where,
                             "scales": False}
    save(FIGHTS, fj)

    quests = []
    for qid, (title, fid, giver, faction, after, desc, acc, done) in WEEKLIES.items():
        lev, zone = LAIRS[fid][0], LAIRS[fid][1]
        from world.zone_keys import zone_key
        quests.append({
            "quest_id": qid, "title": title, "giver_npc_id": giver, "turn_in_npc_id": giver,
            "zone": zone_key(zone), "level_min": 60, "level_max": 60, "description": desc,
            "objectives": [{"type": "fight", "target": fid, "count": 1, "label": f"Kill {lev} at {LAIRS[fid][3]}"}],
            "accept_text": acc, "turn_in_text": done, "requires_quests": [after], "repeatable": True,
            "reward_gold": 30 * G, "reward_exp": 0, "elite": True,
            "faction_daily": {"faction": faction, "giver": giver, "kind": "leviathan", "weekly": True}})
    save(QUESTS, {"_about": "The leviathans' weekly hunts (tools/build_leviathan_raids.py).", "quests": quests})

    fac = load(FACTIONS)
    for qid, (_t, _f, _g, faction, *_r) in WEEKLIES.items():
        f = fac["factions"][faction] if "factions" in fac else fac[faction]
        f.setdefault("quest_rep", {}).setdefault("capstones", {})[qid] = 250
    save(FACTIONS, fac)

    save(LOOT, dict({"_notes": "The leviathans, raid level (tools/build_leviathan_raids.py): three of eleven a kill, every "
                               "piece epic at item level 75."}, **loot))
    # the armour line (fit_to_curve sets the stats; the curve pass sets armour the way every other item's is)
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(LAIRS)} lairs, {len(quests)} weeklies, {sum(len(v) for v in loot.values())} items at {ILVL}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
