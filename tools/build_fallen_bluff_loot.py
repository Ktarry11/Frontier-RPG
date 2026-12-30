#!/usr/bin/env python3
"""The Fallen Bluff's loot (docs/fallen_bluff_raid_design.md). Idempotent.

    PYTHONPATH=. python3 tools/build_fallen_bluff_loot.py

Fourteen bosses with twelve pieces each at item level 75, and Cairne's at 78. Three drop a kill, or two and a T1 token from
Nahari (legs), the Mourning Mother (feet) and Cairne (head): Kyle, 13 Dec 2026, "last 3 from fallen bluffs". The rise left until last
drops one more a boss (world/raid.darkened). The trash has fourteen epics of its own and the Eclipse Ember.

Kyle: "I don't want the same generic weapon or armor over and over and over bro", so no two pieces here share a name, a stat line
AND a slot, and every trinket and relic does something, growing with whoever wears it.

A row is (name, slot, what it's made of or the kind of weapon, a stat line from LINES, flavour, proc).
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import tools.build_gallery_zero_loot as GZ  # noqa: E402
from tools.build_fallen_bluff import (BOSSES, CAIRNE, CHOIR, DRINKER, ENGINE, IXAVETH, MOTHER, NAHARI, NEYANI, OROKEN,  # noqa: E402
                                      PACK, SKORRAG, TOTEM, VORGHAST, WARDEN)
from tools.build_underforge_loot import dot, hot, pct, proc  # noqa: E402

OUT = ROOT / "data/loot/raid_fallen_bluff_loot.json"
TOKENS = ROOT / "data/items/set_tokens.json"
TOKEN_SLOTS = {NAHARI: ["legs"], MOTHER: ["feet"], CAIRNE: ["head"]}

S, A, I, P, T = "strength", "agility", "intellect", "spirit", "stamina"
AP, SP, HP = "attack_power", "spell_power", "healing_power"
CP, CS, HIT, SHIT, HA = "crit_chance_physical", "crit_chance_spell", "hit_rating", "spell_hit_rating", "haste"
DO, PA, DE, BV, BR, AR, PEN, MP = ("dodge_rating", "parry_rating", "defense_rating", "block_value", "block_rating", "armor_penetration_pct",
                                   "spell_penetration", "mp5")
FI, FR, SH, NA, HO, AC = (f"{x}_spell_power" for x in ("fire", "frost", "shadow", "nature", "holy", "arcane"))
STR, HYB, AGI, AIN, INT, SPI = "str_physical", "str_int_hybrid", "agi_physical", "agi_int_hybrid", "int_caster", "spi_healer"
#: stat lines: name -> (template, primary, secondary)
LINES = {
    # strength
    "s_crit": (STR, {S: 3, T: 2}, {CP: 2}), "s_hit": (STR, {S: 3, T: 1}, {HIT: 1, AP: 2}), "s_haste": (STR, {S: 3, T: 1}, {HA: 2}),
    "s_pen": (STR, {S: 3, T: 1}, {AR: 1, CP: 1}), "s_ap": (STR, {S: 2, T: 2}, {AP: 4}), "s_crithit": (STR, {S: 3, T: 1}, {CP: 1, HIT: 1}),
    "s_hastecrit": (STR, {S: 3, T: 1}, {HA: 1, CP: 1}), "s_penhit": (STR, {S: 3, T: 2}, {AR: 1, HIT: 1}), "s_big": (STR, {S: 4, T: 2}, {CP: 2, AP: 1}),
    "s_bighaste": (STR, {S: 4, T: 2}, {HA: 1, AR: 1}), "s_bighit": (STR, {S: 4, T: 1}, {HIT: 1, AP: 3}),
    # tanks
    "t_def": (HYB, {T: 3, S: 1}, {DE: 2}), "t_parry": (HYB, {T: 3, S: 2}, {PA: 2}), "t_dodge": (HYB, {T: 3, S: 1}, {DO: 1, DE: 1}), "t_block": (HYB, {T: 3, S: 1}, {BV: 2, BR: 1}),
    "t_hit": (HYB, {T: 3, S: 2}, {HIT: 1, DE: 1}), "t_pardo": (HYB, {T: 3}, {PA: 1, DO: 1}), "t_defblock": (HYB, {T: 3, S: 1}, {DE: 1, BV: 1}), "t_health": (HYB, {T: 5}, {DE: 1}),
    "bear": (AGI, {A: 3, T: 3}, {DO: 1}), "bear_def": (AGI, {A: 2, T: 3}, {DE: 1, DO: 1}), "bear_crit": (AGI, {A: 3, T: 2}, {DO: 1, CP: 1}),
    # strength and intellect
    "p_crit": (HYB, {S: 2, I: 2, T: 1}, {CP: 1, SP: 1}), "p_haste": (HYB, {S: 2, I: 1, T: 1}, {HA: 1, SP: 2}), "p_hit": (HYB, {S: 3, I: 1, T: 1}, {HIT: 1, SP: 1}), "p_big": (HYB, {S: 3, I: 2, T: 1}, {CP: 1, SP: 2}),
    "p_shadow": (HYB, {S: 2, I: 2, T: 1}, {SH: 1, FI: 1}),
    # agility
    "a_crit": (AGI, {A: 3, T: 1}, {CP: 2}), "a_hit": (AGI, {A: 3, T: 1}, {HIT: 1, AP: 2}), "a_haste": (AGI, {A: 3, T: 1}, {HA: 2}), "a_pen": (AGI, {A: 3, T: 1}, {AR: 1, AP: 2}),
    "a_crithaste": (AGI, {A: 3, T: 1}, {CP: 1, HA: 1}), "a_crithit": (AGI, {A: 3, T: 1}, {CP: 1, HIT: 1}), "a_ap": (AGI, {A: 2, T: 2}, {AP: 4}), "a_big": (AGI, {A: 4, T: 2}, {CP: 1, AP: 2}),
    "a_bighaste": (AGI, {A: 4, T: 1}, {HA: 1, HIT: 1}), "a_penhaste": (AGI, {A: 3, T: 1}, {AR: 1, HA: 1}),
    # agility and intellect
    "h_mana": (AIN, {A: 2, I: 2, T: 1}, {AP: 1, MP: 1}), "h_both": (AIN, {A: 2, I: 2, T: 1}, {AP: 1, SP: 1}), "h_crit": (AIN, {A: 2, I: 2, T: 1}, {CP: 1, CS: 1}), "h_haste": (AIN, {A: 2, I: 2, T: 1}, {HA: 2}),
    # casters
    "c_crit": (INT, {I: 3, T: 1}, {SP: 2, CS: 1}), "c_haste": (INT, {I: 3, T: 1}, {SP: 2, HA: 1}), "c_hit": (INT, {I: 3, T: 1}, {SP: 2, SHIT: 1}), "c_pen": (INT, {I: 3, T: 1}, {SP: 2, PEN: 1}),
    "c_fishadow": (INT, {I: 3, T: 1}, {FI: 1, SH: 1, CS: 1}), "c_frarc": (INT, {I: 3, P: 1}, {FR: 1, AC: 1, HA: 1}), "c_nafi": (INT, {I: 3, T: 1}, {NA: 1, FI: 1, CS: 1}), "c_naarc": (INT, {I: 3, T: 1}, {NA: 1, AC: 1, HA: 1}),
    "c_shfr": (INT, {I: 3, T: 1}, {SH: 1, FR: 1, SHIT: 1}), "c_big": (INT, {I: 4, T: 1}, {SP: 3, CS: 1}), "c_bighaste": (INT, {I: 4, T: 1}, {SP: 2, HA: 1, SHIT: 1}), "c_crithaste": (INT, {I: 3, T: 1}, {CS: 1, HA: 1}),
    "c_spirit": (INT, {I: 2, P: 2}, {SP: 3}),
    # healers
    "m_mp5": (INT, {I: 3, P: 1}, {HP: 2, MP: 1}), "m_crit": (INT, {I: 3, T: 1}, {HP: 2, CS: 1}), "m_haste": (INT, {I: 3, P: 1}, {HP: 2, HA: 1}), "m_holy": (INT, {I: 3, T: 1}, {SP: 1, HP: 1, HO: 1}),
    "w_mp5": (SPI, {I: 2, P: 3}, {HP: 2, MP: 1}), "w_crit": (SPI, {I: 2, P: 2}, {HP: 2, CS: 1}), "w_haste": (SPI, {I: 2, P: 2}, {HP: 2, HA: 1}), "w_pure": (SPI, {I: 1, P: 3}, {HP: 3}), "w_big": (SPI, {I: 3, P: 3}, {HP: 3, HA: 1}),
    # spirit first, for the Tideweavers: it's their spell power, and either kind of power counts as the other for them
    "w_tide": (SPI, {I: 1, P: 4}, {HP: 2, HA: 1}),
}
WEAPONS = {"axe_1h", "axe_2h", "sword_1h", "sword_2h", "mace_1h", "mace_2h", "dagger", "fist_weapon", "polearm", "staff", "shield", "tome",
           "bow", "crossbow", "gun", "wand", "thrown", "idol", "libram", "totem"}
N = None

LOOT = {
    WARDEN: [
        ("Lift-Winder's Waistchain", "waist", "plate", "s_hit", "Eleven links of the great chain. It used to hold up half a city, and it'll hold up your trousers.", N),
        ("Cagebar Bracers", "wrist", "plate", "t_parry", "Two bars out of the cage, bent round. There are toothmarks on the inside.", N),
        ("Hands Through the Bars", "hands", "leather", "a_crit", "Gloves made to reach a long way. Nobody's sure how many of the fingers are yours.", N),
        ("Platform-Runner's Belt", "waist", "mail", "a_haste", "The lift boys ran messages between the bluffs. The last message is still tucked in here, and it says to stop the lift.", N),
        ("Wristwraps of the Long Drop", "wrist", "cloth", "c_haste", "Mulgore's a very long way down. Whoever wore these spent the time casting.", N),
        ("Kodo-Calmer's Mitts", "hands", "mail", "m_mp5", "She had a way with kodo, and she was still trying when it turned round.", N),
        ("Cloak of the Last Passenger", "back", "cloth", "t_def", "The fare's still pinned to the collar. Nobody ever came round to collect it.", N),
        ("Kodo-Bell Collar", "neck", "accessory", "w_mp5", "It rang so the kodo wouldn't tread on anybody. You can hear it before you see what's wearing it.", N),
        ("Counterweight", "main_hand", "mace_2h", "s_crit", "It's what the lift weighed, near enough, on the end of a pole.", N),
        ("Lift-Spike", "main_hand", "dagger", "a_crit", "It pinned the platform to the cliff. It's been pulled out, and you're standing on the platform.", N),
        ("Cage Lantern", "off_hand", "tome", "c_spirit", "It hung in the cage so the passengers could see each other. They asked for it to be put out.", N),
        ("Brake-Lever of the Great Lift", "trinket", "accessory", "t_health", "Pull it and everything stops for a moment. It should've been pulled years ago.",
         proc("on_damage_taken", 14, 5, "When you're struck, a 14% chance to pull the Brake: a ward absorbs 60% as much as the blow you just took, for 3 turns. Can't happen again for 5 turns.",
              shield_pct={"pct": 0.6, "name": "The Brake", "duration": 3})),
    ],
    PACK: [
        ("Girdle of Three Appetites", "waist", "leather", "bear_def", "Wolf, lion and kodo, plaited together. It creaks when you're near food.", N),
        ("Lionmane Shoulders", "shoulder", "leather", "bear_def", "The mane still stands up when something's behind you.", N),
        ("Hoofprint Greaves", "legs", "plate", "m_mp5", "There's a hoofprint in the middle of each one, from the inside.", N),
        ("Marrow-Sucker's Wraps", "wrist", "cloth", "w_haste", "It broke bones for what was in them. A clever healer can put it back.", N),
        ("Howl-Stitched Bracers", "wrist", "mail", "c_haste", "Sewn with wolf gut. On a windy night they howl, and something always answers.", N),
        ("Pelt of the One Who Was Weakest", "back", "cloth", "c_haste", "The Pack always knew which one to go for. So will you.", N),
        ("Necklace of Mixed Teeth", "neck", "accessory", "s_crit", "Three kinds of tooth, and one that isn't from an animal.", N),
        ("Ring of the Wolf's Share", "ring", "accessory", "h_crit", "The wolf always ate first. The other two let it, and look where that got them.", N),
        ("Jaw of the Kodo's Head", "main_hand", "axe_1h", "s_hastecrit", "It still chews if you set it down.", N),
        ("Plainstalker's Reach", "main_hand", "polearm", "a_big", "The haft is a lion's thigh. The point's something it didn't manage to swallow.", N),
        ("Idol of the Second Helping", "ranged", "idol", "a_ap", "A little carved wolf with its mouth open. You'll find it's facing a different way each morning.",
         proc("on_weapon_swing", 14, 3, "Your attacks have a 14% chance to take a Second Helping, healing you for 35% of the damage they deal. Can't happen again for 3 turns.", leech_pct=0.35)),
        ("The Pack's Bad Tooth", "trinket", "accessory", "a_crit", "It hurt so much the whole Pack fought harder to forget about it.",
         pct("on_crit", 20, 1, "fb_bad_tooth", "Blood Frenzy", 5, {"damage_dealt_pct": 2}, "Your critical strikes have a 20% chance to start a Blood Frenzy: 2% more damage for 5 turns, stacking up to 4 times. Can't happen again for 1 turn.",
             max_stacks=4)),
    ],
    SKORRAG: [
        ("Skorrag's Apron Strings", "waist", "cloth", "c_fishadow", "In three years he never got anything on the apron.", N),
        ("Seamless Handwraps", "hands", "cloth", "m_haste", "You can't find the join, and it's better if you stop looking for it.", N),
        ("Left Sleeve of the Coat", "wrist", "leather", "a_penhaste", "The coat's got eleven people in it. This one was left-handed.", N),
        ("Coat of the Eleven", "chest", "leather", "h_both", "It's warm, it fits perfectly, and it was finished before you got here.", N),
        ("Tanner's Pit-Boots", "feet", "mail", "m_crit", "He stood in the pits for hours at a time. Nothing gets through these, and you can't get the smell out.", N),
        ("Thick-Skinned Girdle", "waist", "plate", "t_def", "Whoever this was, he had a hard job with them.", N),
        ("Lining", "back", "cloth", "w_crit", "There was a list, and this was on it.", N),
        ("Skorrag's Measuring Cord", "neck", "accessory", "c_crithaste", "A knot for every person he ever measured. The newest one's your height.", N),
        ("Thimble-Ring", "ring", "accessory", "a_crithaste", "It stopped the needle going into him. It never stopped it going into anybody else.", N),
        ("Flensing Knife", "main_hand", "dagger", "a_pen", "He sharpened it every night, and hummed while he did it.", N),
        ("Fleshing Beam", "main_hand", "staff", "bear", "Hides were thrown over it to be scraped. It's taken a lot of weight, and it hasn't bent.", N),
        ("Second-Best Hide", "trinket", "accessory", "t_pardo", "He was saving the best one.",
         pct("on_avoid", 25, 1, "fb_second_hide", "Second Skin", 4, {"armor_pct": 5}, "When you dodge or parry, a 25% chance to grow a Second Skin: 5% more armour for 4 turns, stacking up to 3 times. Can't happen again for 1 turn.",
             max_stacks=3)),
    ],
    NAHARI: [
        ("Quiver-Strap of the Hundredth Death", "waist", "mail", "a_crithit", "She cut a notch in it each time. She stopped at a hundred because there wasn't any strap left.", N),
        ("Glass-Eyed Monnion", "shoulder", "mail", "h_haste", "One of her trophies, worn on the shoulder. It keeps watch behind you.", N),
        ("Fletcher's Fingerwraps", "hands", "cloth", "c_crit", "Wound with sinew at the first two fingers, where the string sat.", N),
        ("Bracers of the Held Breath", "wrist", "leather", "bear_def", "She'd hold her breath for the shot. At the end she didn't need to start again after.", N),
        ("Vambraces of a Good Death", "wrist", "plate", "p_haste", "What she was after, the whole time.", N),
        ("Hound-Keeper's Cinch", "waist", "leather", "m_crit", "Two leads are still tied to it, and there's still something pulling.", N),
        ("Cloak of the Third Time", "back", "cloth", "t_parry", "Two holes have been mended. The third one hasn't.", N),
        ("The Killing Blow", "ring", "accessory", "s_penhit", "She gave it to whoever did it properly.", N),
        ("Nahari's Long Regret", "ranged", "bow", "a_big", "She strung it with her own hair, and she's got it back every time she's died.", N),
        ("Skinning Knife of the Huntress", "main_hand", "sword_1h", "a_haste", "It's for after. She was always very quick about it.", N),
        ("Shaft of the One That Missed", "off_hand", "tome", "w_pure", "She only ever missed once, and she kept the arrow. It's been very good at not hurting people.", N),
        ("Hunter's Mark of Nahari", "trinket", "accessory", "a_hit", "A dab of red clay in a horn. Put it on whoever's next.",
         proc("on_crit", 16, 4, "Your critical strikes have a 16% chance to be followed by a second arrow, blade or claw: a free attack at once. Can't happen again for 4 turns.", extra_attack=True)),
    ],
    OROKEN: [
        ("Oroken's Wrist-Chains", "wrist", "mail", "m_haste", "He's not using them any more, and he asked if you'd take them.", N),
        ("Stormstrung Epaulets", "shoulder", "mail", "a_pen", "A chain ran through each shoulder. They've left the rings in.", N),
        ("Cinder-Totem Cord", "waist", "cloth", "c_nafi", "Singed at one end where the first of the totems woke up.", N),
        ("Girdle of the Grinding Totem", "waist", "plate", "s_pen", "It's a stone belt. It doesn't bend, so you'll have to.", N),
        ("Sandals That Never Touched the Ground", "feet", "cloth", "w_mp5", "He hung there for three years, and the soles are like new.", N),
        ("Upside-Down Legwraps", "legs", "leather", "c_naarc", "You put them on the wrong way round and they fit.", N),
        ("Mantle of the Dry Rain", "back", "cloth", "m_crit", "He called for rain every day he was up there. It only ever fell on him.", N),
        ("Fetish of Four Voices", "neck", "accessory", "c_crit", "Fire, water, earth and air, and they've not agreed on anything since.", N),
        ("Band of the Slack Chain", "ring", "accessory", "p_haste", "One link that came loose. He spent a year looking at it.", N),
        ("Spirit-Drummer's Mallet", "main_hand", "mace_1h", "m_mp5", "The drum's gone. Hit anything you like with it and you'll hear the drum.", N),
        ("Totem of the World Turned Over", "ranged", "totem", "c_haste", "Up is down, and it hurts the other way round as well.",
         proc("on_damage_cast", 12, 4, "Your damaging spells have a 12% chance to Turn Over, striking up to 2 other enemies for 50% as much as nature damage. Can't happen again for 4 turns.",
              splash_damage={"pct": 0.5, "school": "nature", "max_targets": 2})),
        ("Oroken's Last Good Rain", "trinket", "accessory", "m_haste", "A gourd with an inch of rain in it. It was real rain, from before.",
         hot("on_heal_cast", 14, 3, "fb_good_rain", "Good Rain", 4, 2.0, "Your heals have a 14% chance to leave Good Rain on the ally, healing them again over 4 turns, growing with your healing power. Can't happen again for 3 turns.")),
    ],
    DRINKER: [
        ("Lidless Cowl", "head", "cloth", "c_hit", "You can still blink. It can't.", N),
        ("Pool-Bottom Treads", "feet", "leather", "a_hit", "Nobody walked on the bottom of the pools until there wasn't any water in them.", N),
        ("Gauntlets of the Foregone", "hands", "plate", "t_parry", "They're already where the blow's going to land.", N),
        ("Third-Eye Sash", "waist", "leather", "c_spirit", "The buckle looks at whoever you're talking to.", N),
        ("Bindings of What You Were Going to Do", "wrist", "plate", "m_holy", "They tighten just before you make a mistake.", N),
        ("Weeping-Silver Bracers", "wrist", "cloth", "c_shfr", "The silver came off the pools. It runs if you leave it alone too long.", N),
        ("Cloak of the Blind Spot", "back", "cloth", "a_haste", "It's the only thing in the room it hadn't seen.", N),
        ("One of Its Eyes", "neck", "accessory", "a_crithit", "On a cord, looking outward. Don't turn it round.", N),
        ("Ring of the Second Look", "ring", "accessory", "m_crit", "You missed something. Look again.", N),
        ("Gazepiercer", "ranged", "crossbow", "a_pen", "The sight's an eye. You don't have to do the aiming.", N),
        ("Staff of Seen Things", "main_hand", "staff", "c_bighaste", "It was the last thing left standing in the last of the pools, and it knows how this goes.", N),
        ("Phial of the Last Vision", "trinket", "accessory", "c_haste", "A mouthful of the pools. Whoever drinks it sees one thing, and it's always the same thing.",
         proc("on_damage_or_heal_cast", 13, 4, "Your damaging and healing spells have a 13% chance to See It Coming, returning 5% of your mana. Can't happen again for 4 turns.",
              grant_resource={"resource": "mana", "pct_max": 0.05})),
    ],
    MOTHER: [
        ("Sleeves of a Great Many Arms", "chest", "cloth", "c_big", "Most of them are sewn shut. One wasn't, and now it is.", N),
        ("Tear-Track Bracers", "wrist", "leather", "m_haste", "There's a groove worn down the middle where it all ran.", N),
        ("Hand-Me-Down Gloves", "hands", "mail", "a_crithaste", "They've been held a lot.", N),
        ("Pallbearer's Mantle", "shoulder", "plate", "t_hit", "Worn smooth on the left side, where the weight goes.", N),
        ("Cradle-Rope Cincture", "waist", "cloth", "m_crit", "It rocked something, once. You catch yourself swaying.", N),
        ("The Kept Wristband", "wrist", "mail", "h_haste", "It won't go past your knuckles, and then it does.", N),
        ("Shroud With Room for Two", "back", "cloth", "w_big", "You'd swear it's lighter on one side.", N),
        ("Locket With No Picture", "neck", "accessory", "t_health", "She showed it to everybody. Nobody had the heart to say.", N),
        ("Band of the Held Hand", "ring", "accessory", "w_mp5", "Warm on one side, where somebody else's finger would be.", N),
        ("Grief, Carried", "off_hand", "shield", "t_def", "It's a door. She had it in her arms and she wouldn't put it down.", N),
        ("Lullaby", "main_hand", "mace_1h", "w_big", "She hit people with it very gently, over and over, until they slept.", N),
        ("The Last One She Let Go", "trinket", "accessory", "w_crit", "A small carved kodo with an ear chewed off.",
         proc("on_heal_cast", 14, 4, "Your heals have a 14% chance to reach out and Hold On to up to 2 other allies for 35% as much. Can't happen again for 4 turns.",
              splash_heal={"pct": 0.35, "max_targets": 2})),
    ],
    CHOIR: [
        ("Quarter of a Robe", "chest", "leather", "m_crit", "It was cut for four. You've got the sleeve, the hood and somebody else's hem.", N),
        ("Hummed Handwraps", "hands", "leather", "bear_def", "Whatever the tune is, it isn't finished.", N),
        ("Moonfire-Scorched Mantle", "shoulder", "cloth", "c_crithaste", "One shoulder's burnt, where one of them wouldn't look what he was doing.", N),
        ("Belt of the Tenor", "waist", "mail", "c_haste", "He came in late, every time.", N),
        ("Root-Tapped Boots", "feet", "plate", "s_haste", "They keep time without you.", N),
        ("Bracers of the Elder Who Remembered", "wrist", "cloth", "w_crit", "He wrote his own name on the inside, so he'd have it.", N),
        ("Barkskin Drape", "back", "cloth", "bear", "Bark, worn soft. It hardens when you're frightened.", N),
        ("Pitch Pipe of the First Voice", "neck", "accessory", "m_haste", "It gives one note, and the other three argue with it.", N),
        ("Ring of Four Knots", "ring", "accessory", "c_crit", "One each. The third's come undone.", N),
        ("Claw of the Bass", "main_hand", "fist_weapon", "a_crit", "He'd rather have been a bear, and in the end they let him.", N),
        ("Idol of the Old Song", "ranged", "idol", "m_haste", "Hold it to your ear. That's the fourth note, and it's all right on its own.",
         hot("on_heal_cast", 15, 4, "fb_old_song", "Old Song", 3, 1.6, "Your heals have a 15% chance to leave a note of the Old Song on the ally, healing them again over 3 turns, growing with your healing power. Can't happen again for 4 turns.")),
        ("The Fourth Note", "trinket", "accessory", "c_crit", "You broke it before it sounded, and this is what was left.",
         pct("on_damage_cast", 12, 6, "fb_fourth_note", "The Fourth Note", 3, {"damage_dealt_pct": 7}, "Your damaging spells have a 12% chance to sound the Fourth Note: 7% more damage for 3 turns. Can't happen again for 6 turns.")),
    ],
    ENGINE: [
        ("Wheelwright's Heavy Belt", "waist", "plate", "t_parry", "The tools are still in it. He never got to take the belt off.", N),
        ("Spoke-Bound Vambraces", "wrist", "plate", "s_crit", "You'll find your arms want to go round.", N),
        ("Greasewrap Gloves", "hands", "leather", "a_penhaste", "Black to the elbow, and they never slip.", N),
        ("Axle-Turner's Pauldrons", "shoulder", "mail", "m_mp5", "It took eight to turn it, before it learned to turn itself.", N),
        ("Trousers of the Night Shift", "legs", "cloth", "c_pen", "The wheel only spoke at night. Somebody had to sit with it.", N),
        ("Hauberk of the Loose Chains", "chest", "mail", "c_crit", "Every link's off the Engine. When you stop moving, it goes on for a bit.", N),
        ("Cloak of the Bound", "back", "cloth", "s_hit", "There are handprints all over it, from people being let down gently.", N),
        ("Freed Ancestor's Beads", "neck", "accessory", "w_pure", "She pressed them into your hand on the way past.", N),
        ("Hub Ring", "ring", "accessory", "t_def", "Everything goes round it, and it doesn't move.", N),
        ("Broken Spoke", "main_hand", "mace_2h", "s_bighaste", "It's where the wheel cracked. It comes round faster than you'd think.", N),
        ("Libram of the Turning Dead", "ranged", "libram", "s_crit", "A page for each of them. You read one out and somewhere the wheel stops.",
         proc("on_crit", 15, 4, "Your critical strikes have a 15% chance to bring the Wheel round, striking up to 2 other enemies for 40% as much. Can't happen again for 4 turns.",
              splash_damage={"pct": 0.4, "school": "physical", "max_targets": 2})),
        ("The Spoke Called Breath", "trinket", "accessory", "s_haste", "It's the only one of the five that isn't scorched.",
         pct("on_crit", 15, 6, "fb_breath_spoke", "Breath", 3, {"damage_dealt_pct": 5}, "Your critical strikes have a 15% chance to land on Breath: 5% more damage and a ward that absorbs 6% of your health for 3 turns. Can't happen again for 6 turns.",
             absorb_pct_max_health=0.06)),
    ],
    NEYANI: [
        ("Unopened Bud Circlet", "head", "leather", "c_crit", "It's a flower. It's thinking about it.", N),
        ("Rootwoven Girdle", "waist", "mail", "h_both", "It takes water at night, so keep it off the floor.", N),
        ("Thornguard Gauntlets", "hands", "plate", "t_block", "The thorns point outward, now.", N),
        ("Gloomwalker Treads", "feet", "leather", "bear_crit", "Tauren boots, a young woman's, resoled twice by somebody who took care over it.", N),
        ("Nineteen-Ring Legguards", "legs", "mail", "m_haste", "Count the rings and you'll get to nineteen.", N),
        ("Petal-Sewn Sleeves", "wrist", "cloth", "m_mp5", "The petals are real. They came off when you cut her free, and they haven't gone brown.", N),
        ("Cloak of the Winter Garden", "back", "cloth", "c_naarc", "Everything on it's planted, and nothing's come up.", N),
        ("Aspirant's Pendant", "neck", "accessory", "m_crit", "Given to druids on their first day.", N),
        ("Ring of the Branch She Held", "ring", "accessory", "a_ap", "Her hand was still closed round it.", N),
        ("Bloom", "main_hand", "sword_2h", "p_big", "It grew like this. Nobody made it, and you can't find where it's meant to be held.", N),
        ("Staff of the Unbloomed", "main_hand", "staff", "m_haste", "It put out one leaf when you picked it up.", N),
        ("Pressed Flower", "trinket", "accessory", "m_crit", "Somebody pressed it in a book a long time ago, and carried it up here.",
         pct("on_heal_cast", 13, 6, "fb_pressed_flower", "In Bloom", 3, {"healing_done_pct": 9}, "Your heals have a 13% chance to come Into Bloom: 9% more healing for 3 turns. Can't happen again for 6 turns.")),
    ],
    TOTEM: [
        ("Mouthpiece Helm", "head", "mail", "c_big", "It opens when you do. Sometimes it goes first.", N),
        ("Belt of Bitten Tongues", "waist", "leather", "s_crithit", "It's the only thing off the totem that keeps quiet.", N),
        ("Muffling Mitts", "hands", "cloth", "w_haste", "For putting over your ears, or somebody else's mouth.", N),
        ("Facepaint Bracers", "wrist", "plate", "s_hastecrit", "The paint's still wet, and it's been wet for three years.", N),
        ("Splinter-Carved Spaulders", "shoulder", "plate", "p_shadow", "One face on each. They don't like each other.", N),
        ("Leggings of the Lowest Face", "legs", "leather", "m_mp5", "He was at the bottom, with all the others stood on his head. He never complained.", N),
        ("Cloak of the Call", "back", "cloth", "a_crithit", "Somebody shouts your name whenever you turn your back.", N),
        ("Choker of the Third Mouth", "neck", "accessory", "c_pen", "It's only pain, and it goes where you point it.", N),
        ("Ring of the Kept Secret", "ring", "accessory", "c_haste", "The totem told somebody once. It took everybody else about a minute.", N),
        ("Shout", "main_hand", "axe_2h", "s_crit", "The blade's a jaw. You'll want to say something as you swing it, and it'll say it for you.", N),
        ("Totem of One Quiet Face", "ranged", "totem", "a_haste", "The one face that never screamed. It bites, though.",
         proc("on_weapon_swing", 13, 4, "Your attacks have a 13% chance to be followed by a Bite: a free attack at once. Can't happen again for 4 turns.", extra_attack=True)),
        ("Say It Again", "trinket", "accessory", "s_ap", "A splinter with half a mouth on it. It remembers the last thing you did, and it liked it.",
         proc("on_crit", 15, 5, "Your critical strikes have a 15% chance to be Said Again, striking up to 3 other enemies for 35% as much. Can't happen again for 5 turns.",
              splash_damage={"pct": 0.35, "school": "physical", "max_targets": 3})),
    ],
    VORGHAST: [
        ("Vorghast's Good Apron", "chest", "plate", "t_def", "For customers.", N),
        ("Knuckle-End Gauntlets", "hands", "plate", "p_haste", "Somebody was saving these for soup.", N),
        ("Rack-Hung Girdle", "waist", "leather", "s_haste", "It's still got the label on, and the label's got a name on it.", N),
        ("Butcher's Boy's Bracers", "wrist", "mail", "a_crit", "He was so proud of them.", N),
        ("Gristle-Laced Boots", "feet", "mail", "c_nafi", "Chewy.", N),
        ("Bone-Broth Wraps", "wrist", "cloth", "m_crit", "They've been boiled for a day and a half. It does people good.", N),
        ("Bloodstained Bunting", "back", "cloth", "w_pure", "He hung it over the counter to make the place more cheerful.", N),
        ("Prime Cut", "neck", "accessory", "a_ap", "It's dried, it's salted, and it's on a string.", N),
        ("Ring Off the Scales", "ring", "accessory", "t_health", "He always had a thumb on them.", N),
        ("Vorghast's Cleaver", "main_hand", "axe_2h", "s_bighit", "It's the size of a door, and it's opened a lot of people.", N),
        ("Boning Knife", "main_hand", "sword_1h", "s_hastecrit", "The small one, for detail.", N),
        ("Kyle's Cut", "trinket", "accessory", "s_crit", "The label says it's reserved.",
         proc("on_weapon_swing", 15, 3, "Your attacks have a 15% chance to take a Cut, healing you for 35% of the damage they deal. Can't happen again for 3 turns.", leech_pct=0.35)),
    ],
    IXAVETH: [
        ("Ixaveth's Fitted Bodice", "chest", "mail", "c_haste", "Forty-one hooks up the back. She did them up herself.", N),
        ("Needle-Case Belt", "waist", "cloth", "c_shfr", "They're in order of size. Put them back in order of size.", N),
        ("Gloves for Delicate Work", "hands", "leather", "h_crit", "She took them off when she was angry. She had them on the whole time.", N),
        ("Hem-Weighted Leggings", "legs", "plate", "m_holy", "There's a hook in the hem every inch, to make them hang properly.", N),
        ("Handmaid's Cuffs", "wrist", "cloth", "w_pure", "They were made to be taken off at the end of the day. There wasn't one.", N),
        ("Collar of Close Attention", "shoulder", "leather", "a_crithaste", "It holds your chin up for you.", N),
        ("Train of the Mother of Hooks", "back", "cloth", "c_crithaste", "It took two people to carry it, and it kept both of them.", N),
        ("Hook and Eye", "neck", "accessory", "a_pen", "It fastens at the back. It's very hard to undo by yourself.", N),
        ("Ring of the Pair", "ring", "accessory", "t_pardo", "There's another one just like it, and you'll feel it when somebody hits them.", N),
        ("The Slow Knife", "main_hand", "dagger", "c_big", "You see it coming the whole way.", N),
        ("Hooked Chain", "ranged", "thrown", "a_hit", "She'd send it out across the room for people, and they'd come.", N),
        ("Thread, Unbroken", "trinket", "accessory", "c_pen", "She sewed the whole hall with it, and there's just as much left on the reel.",
         dot("on_damage_cast", 14, 3, "fb_thread", "Stitched", 4, "shadow", 2.4, "Your damaging spells have a 14% chance to leave the enemy Stitched, taking shadow damage over 4 turns that grows with your spell power. Can't happen again for 3 turns.")),
    ],
    CAIRNE: [
        ("The Chieftain's Other Arm", "shoulder", "plate", "t_hit", "He's got plenty more.", N),
        ("Bloodhoof Warbelt", "waist", "plate", "s_pen", "Every chieftain of the Bloodhoof is burned into the leather. The last name's been burned in eleven times.", N),
        ("Sun-Eaten Robe", "chest", "cloth", "c_big", "There's a hole in the chest of it, exactly round, and you can't see your shirt through it.", N),
        ("Gloves of the Settled Argument", "hands", "mail", "m_haste", "It was settled in the spring. He said so.", N),
        ("Stompers of the High Rise", "feet", "leather", "bear", "The whole rock jumps.", N),
        ("Mantle of the Black Sun", "back", "cloth", "w_haste", "It doesn't throw a shadow. It's the other way about.", N),
        ("The Second Head's Opinion", "neck", "accessory", "p_big", "It disagrees with you, and it's usually right.", N),
        ("Signet of Thunder Bluff", "ring", "accessory", "a_crithit", "It sealed every treaty the tauren ever signed. He was using it to stir his tea.", N),
        ("Runespear of Cairne Bloodhoof", "main_hand", "polearm", "a_big", "It was his grandfather's. It's the one thing up there that hasn't changed.", N),
        ("The Bloodhoof's Bulwark", "off_hand", "shield", "t_block", "He held the gate of Orgrimmar with it, when he was a guest there. Someone ought to carry it home.", N),
        ("Corona", "main_hand", "sword_1h", "s_crit", "A splinter off the edge of the eclipse. Keep it pointed away from anybody you like.",
         dot("on_weapon_swing", 14, 3, "fb_corona", "Corona", 4, "fire", 0.9, "Your attacks have a 14% chance to set the enemy alight with the Corona, dealing fire damage over 4 turns that grows with your power. Can't happen again for 3 turns.")),
        ("What Was Left of Him", "trinket", "accessory", "s_crit", "It's an old reed pipe, with tobacco in it, and it's still warm.",
         pct("on_damage_taken", 14, 6, "fb_left_of_him", "The Old Chieftain", 3, {"damage_dealt_pct": 6, "armor_pct": 6},
             "When you're struck, a 14% chance the Old Chieftain stands with you: 6% more damage, 6% more armour and a ward that absorbs 6% of your health for 3 turns. Can't happen again for 6 turns.",
             absorb_pct_max_health=0.06)),
        ("The Sun in His Chest", "trinket", "accessory", "c_haste", "It's about the size of an egg, and there's nothing in it. You can hear it, though.",
         pct("on_damage_or_heal_cast", 11, 6, "fb_sun_chest", "Total Eclipse", 3, {"damage_dealt_pct": 6, "healing_done_pct": 6},
             "Your damaging and healing spells have an 11% chance to bring on a Total Eclipse: 6% more damage and healing for 3 turns. Can't happen again for 6 turns.")),
    ],
}

TRASH = [
    ("Bluff-Guard's Password", "neck", "accessory", "s_hit", "It's written on the back. It was his daughter's name.", N),
    ("Hide Nobody Was In", "back", "cloth", "bear_def", "It got up on its own. It took four of you to talk it into lying down.", N),
    ("Seer's Apology", "ranged", "wand", "c_hit", "It always felt bad about being right.", N),
    ("Wheel-Hand's Spanner", "main_hand", "mace_1h", "t_hit", "It fits everything on the Engine, and most people's heads.", N),
    ("Little Cleaver", "main_hand", "axe_1h", "s_crit", "For beginners.", N),
    ("Novice's Counting Beads", "ring", "accessory", "w_pure", "She got to ninety-nine.", N),
    ("Huntsman's Calling Horn", "off_hand", "tome", "m_mp5", "He'd blow it once, and everybody would look at the same person.", N),
    ("Post-Hung Pelt", "back", "cloth", "h_both", "It blinked, so it was coming with you.", N),
    ("Chain for Two Hounds", "waist", "mail", "a_crithaste", "It's better with one.", N),
    ("Stargazer's Plated Cord", "waist", "plate", "c_crithaste", "There's one notch for every night that it was clear. There are eleven.", N),
    ("Mourner's Kneeling-Straps", "legs", "plate", "t_def", "Worn through at the knees, both of them.", N),
    ("Wailer's String", "wrist", "cloth", "c_hit", "Tie one end to somebody you trust.", N),
    ("Lesson-Rod of the Elder Rise", "main_hand", "staff", "c_spirit", "He'd tap the board with it, and there wasn't a board any more.", N),
    ("Winder's Crank", "main_hand", "fist_weapon", "a_hit", "It isn't attached to anything, so keep turning it.", N),
    ("Label Off the Rack", "trinket", "accessory", "a_crit", "It's blank. He'd left it for you to fill in.",
     proc("on_crit", 14, 5, "Your critical strikes have a 14% chance to be Written In: a free attack at once. Can't happen again for 5 turns.", extra_attack=True)),
]
MATERIAL = {"item_id": "eclipse_ember", "name": "Eclipse Ember", "rarity": "rare", "sell_price": 1600, "icon_id": "eclipse_ember",
            "description": "A coal that burns black, with a thin gold edge. It was the sun's, and it wants to go back."}


def _make(row, ta, tw, ilvl):
    name, slot, kind, line, flavour, pr = row
    template, primary, secondary = LINES[line]
    weapon = kind if kind in WEAPONS else None
    was, GZ.ILVL = GZ.ILVL, ilvl
    try:
        return GZ.make((name, slot, None if weapon else kind, weapon, template, primary, secondary, line, flavour, pr), ta, tw)
    finally:
        GZ.ILVL = was


def build():
    ta, tw = GZ._templates()
    out = {"_notes": "The Fallen Bluff (tools/build_fallen_bluff_loot.py). Three a boss from its own twelve, or two and a T1 token from Nahari, the "
                     "Mourning Mother and Cairne; one more each on the rise left until last. Cairne's are item level 78."}
    for b in BOSSES:
        out[b] = [_make(r, ta, tw, 78 if b == CAIRNE else 75) for r in LOOT[b]]
    out["_trash_epics"] = [_make(r, ta, tw, 75) for r in TRASH]
    out["_material"] = MATERIAL
    names = [d["name"] for v in out.values() if isinstance(v, list) for d in v]
    twice = {n for n in names if names.count(n) > 1}
    if twice:
        raise SystemExit(f"named twice: {twice}")
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tok = json.loads(TOKENS.read_text(encoding="utf-8"))
    for b, slots in TOKEN_SLOTS.items():
        tok["bosses"][b] = {"tier": "T1", "slots": slots, "guaranteed": True, "types": ["plate", "mail", "leather", "cloth"]}
    TOKENS.write_text(json.dumps(tok, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"The Fallen Bluff loot: {len(names)} items written")


if __name__ == "__main__":
    build()
