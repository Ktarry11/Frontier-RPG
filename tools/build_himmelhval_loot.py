#!/usr/bin/env python3
"""Himmelhval's loot (docs/himmelhval_raid.md). Idempotent.

    PYTHONPATH=. python3 tools/build_himmelhval_loot.py

The first raid of tier 2: eight bosses with sixteen or seventeen pieces each at item level 86, and the Heart's at 89. Three drop a kill. The trash has fourteen epics of its own, and splinters of the iron bands.

Kyle: "I don't want the same generic weapon or armor over and over and over bro", and "I always pushed for EACH class AND spec to get gear representation". So there are two pieces of every kind of armor in every slot, one for the ones who hit things and
one for the ones who don't, no two share a stat line and a slot, and every trinket and relic does something, growing with whoever wears it.

A row is (name, slot, what it's made of or the kind of weapon, a stat line from tools/build_fallen_bluff_loot.LINES, flavor, proc).
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import tools.build_gallery_zero_loot as GZ  # noqa: E402
from tools.build_fallen_bluff_loot import _make  # noqa: E402
from tools.build_himmelhval import BLODVARR, BOSSES, HEART, HRAFNIR, JARNKETT, PERLIND, SLIGRA, ULFGRIM, VARGRIND  # noqa: E402
from tools.build_underforge_loot import dot, hot, pct, proc  # noqa: E402

OUT = ROOT / "data/loot/raid_himmelhval_loot.json"
ILVL, LAST = 86, 89
N, ACC = None, "accessory"

LOOT = {
    HRAFNIR: [
        ("Line-Burned Gloves", "hands", "cloth", "c_crithaste", "Four thousand feet of rope have gone through them, all of it in a hurry.", N),
        ("Cuffs of the Long Evening", "wrist", "cloth", "w_haste", "They're off his good shirt. He only wore it when he was coming into port.", N),
        ("Deckhand's Quiet Boots", "feet", "leather", "a_crit", "There are forty giants on that ship, and you couldn't hear one of them.", N),
        ("Belt of the Man on the Rail", "waist", "leather", "bear_crit", "It's got a hook on the back, so that somebody can pull you in again.", N),
        ("Reel-Minder's Grips", "hands", "mail", "a_penhaste", "Keep your thumbs out of it. It says so, on the thumbs.", N),
        ("Lookout's Wristguards", "wrist", "mail", "m_crit", "You shade your eyes with them. There's a groove where everybody has.", N),
        ("Ironhook's Shot-Belt", "waist", "plate", "s_penhit", "It's for harpoon heads. There are loops for nine, and he'd only have used the one.", N),
        ("Bracers From Under the Mast", "wrist", "plate", "t_dodge", "Three lines came down on them, and then he did.", N),
        ("Hrafnir's Boat Cloak", "back", "cloth", "a_crithit", "It's cut short on the one side, so it doesn't get in the way of his arm.", N),
        ("Tooth on a Bootlace", "neck", ACC, "s_crithit", "It's from the first one that he ever brought in. She was very small.", N),
        ("Ring Off the Masthead", "ring", ACC, "a_pen", "The best line on the ship used to run through it.", N),
        ("Never Missed", "two_hand", "polearm", "a_big", "He'd named it when he was young, and he'd had no reason to change it.", N),
        ("Harpoon Gun, Sawn Down", "ranged", "gun", "a_bighaste", "It took two of them to lift it, before the saw.", N),
        ("Ironhook's Gutting Hook", "main_hand", "fist_weapon", "a_crithaste", "He was called after it. It might have been the other way about.", N),
        ("Bag of Spare Barbs", "ranged", "thrown", "a_pen", "They go in very easily.", N),
        ("Whetstone on a String", "trinket", ACC, "a_hit", "He never sat down without getting it out.",
         pct("on_weapon_swing", 14, 5, "hv_whetstone", "Fresh Edge", 3, {"damage_dealt_pct": 6}, "Your attacks have a 14% chance to put on a Fresh Edge: 6% more damage for 3 turns. Can't happen again for 5 turns.")),
        ("Pin From the Hoist", "trinket", ACC, "t_hit", "It holds up four tons. It's got a very small label on it that says not to lose it.",
         proc("on_damage_taken", 14, 5, "When you're struck, a 14% chance to drop the Pin: a ward absorbs 65% as much as the blow you just took, for 3 turns. Can't happen again for 5 turns.",
              shield_pct={"pct": 0.65, "name": "Pinned", "duration": 3})),
    ],
    ULFGRIM: [
        ("Apron Strings of the Harvest", "waist", "cloth", "c_pen", "He'd tie it on every morning, and he'd say, \"Right, then.\"", N),
        ("Sawdust Slippers", "feet", "cloth", "w_mp5", "They put sawdust down, on the deck, and it gets everywhere.", N),
        ("Winch-Greaser's Gloves", "hands", "leather", "a_hit", "You'll never drop anything again, and nobody'll ever want to shake your hand.", N),
        ("Tally-Keeper's Wraps", "wrist", "leather", "c_nafi", "There's a stroke for every barrel. They go the whole way round, and they start again.", N),
        ("Cooper's Girdle", "waist", "mail", "h_haste", "It's a barrel hoop. It's really only a barrel hoop.", N),
        ("Boots From the Bottom Step", "feet", "mail", "m_mp5", "It was warm down there. Whoever had them used to take off his socks.", N),
        ("Both-Hands Gauntlets", "hands", "plate", "s_hastecrit", "They're both for the right hand. You get used to it.", N),
        ("Cleats of the Tipping Deck", "feet", "plate", "t_parry", "Everybody else went over the side. You were quite all right.", N),
        ("Harvestmaster's Leathers", "back", "cloth", "s_haste", "It's waterproof, and it's as well that it is.", N),
        ("Bung on a Chain", "neck", ACC, "m_haste", "If you pull it out then you'll have to drink the lot.", N),
        ("Ring of Good Measure", "ring", ACC, "t_def", "He never gave anybody short. It was the only thing that they'd ever say for him.", N),
        ("Ulfgrim's Long Knife", "main_hand", "sword_1h", "s_big", "It's for the first cut, and it wants a steady hand.", N),
        ("Ulfgrim's Short Knife", "main_hand", "dagger", "a_crithaste", "It's for all of the other ones.", N),
        ("Stave-Splitter", "main_hand", "axe_1h", "s_hit", "They made four hundred barrels a week with it, and they never had enough.", N),
        ("Bung Mallet of the Last Barrel", "two_hand", "mace_2h", "h_both", "You only need to tap it in. He'd never been able to only tap.", N),
        ("Fuse, Four Seconds", "trinket", ACC, "c_nafi", "You've got three of them left.",
         proc("on_damage_cast", 13, 4, "Your damaging spells have a 13% chance to light the Fuse, striking up to 2 other enemies for 55% as much as fire damage. Can't happen again for 4 turns.",
              splash_damage={"pct": 0.55, "school": "fire", "max_targets": 2})),
        ("Red Thumbprint", "trinket", ACC, "s_ap", "He'd test how thick it was, before he put the lid on.",
         dot("on_weapon_swing", 14, 3, "hv_thumbprint", "Bled Out", 4, "physical", 0.95, "Your attacks have a 14% chance to leave the enemy Bled Out, dealing physical damage over 4 turns that grows with your power. Can't happen again for 3 turns.")),
    ],
    SLIGRA: [
        ("Ring-Marked Cuffs", "wrist", "cloth", "c_fishadow", "The marks go all the way round. There were eleven rows, and they've all healed up.", N),
        ("Sash of Shed Skin", "waist", "cloth", "m_haste", "She left it on a rock, and she never came back for it.", N),
        ("Shoulders of the Smallest Gap", "shoulder", "leather", "a_pen", "You can get in anywhere that your head goes. She taught you that.", N),
        ("Hands That Let Go", "hands", "leather", "w_mp5", "It's harder than you'd think, and you're very good at it.", N),
        ("Wall-Walker's Treads", "feet", "mail", "a_haste", "They stick to whatever you put them on. Put them on the floor first.", N),
        ("Belt of Little Mouths", "waist", "mail", "c_naarc", "They only ever want to know when dinner is.", N),
        ("Bitten Vambraces", "wrist", "plate", "p_haste", "She tried both of them, and she didn't care for either.", N),
        ("Gauntlets That Pulled Her Off", "hands", "plate", "m_holy", "Somebody had hold of somebody, and neither of them would let go. That's how it was won.", N),
        ("Cloak of the Lamprey Queen", "back", "cloth", "c_pen", "It's always a little damp. It gleams when there's a storm coming.", N),
        ("Necklace of the Inmost Ring", "neck", ACC, "a_haste", "They're the smallest ones, and they're the sharpest.", N),
        ("Milk Tooth of the Queen", "ring", ACC, "h_mana", "She was no bigger than your finger, once, and she lived on a crumb.", N),
        ("Sligra's Bite", "main_hand", "fist_weapon", "a_pen", "It opens by itself. You've got to remember to close it.", N),
        ("Needle Out of the Wound", "main_hand", "dagger", "c_crit", "Somebody'd broken it off in there, sewing.", N),
        ("Spit in a Bottle", "ranged", "wand", "c_pen", "Point it well away from your boots.", N),
        ("Idol of the Hungry Brood", "ranged", "idol", "a_crithit", "There's a dozen of them, all in a ring, and each one's biting the next.",
         proc("on_weapon_swing", 14, 3, "Your attacks have a 14% chance to Hang On, healing you for 40% of the damage they deal. Can't happen again for 3 turns.", leech_pct=0.40)),
        ("Lamprey in a Jar", "trinket", ACC, "a_crithaste", "It's been very sweet since it was fed.",
         proc("on_crit", 16, 3, "Your critical strikes have a 16% chance to be Tasted, healing you for 45% of the damage they deal. Can't happen again for 3 turns.", leech_pct=0.45)),
        ("Clean Edge of a Bad Cut", "trinket", ACC, "w_crit", "If you've got a clean edge then you can sew it. Saelith says so.",
         hot("on_heal_cast", 15, 3, "hv_clean_edge", "Stitched Up Straight", 4, 2.2, "Your heals have a 15% chance to leave the ally Stitched Up Straight, healing them again over 4 turns, growing with your healing power. Can't happen again for 3 turns.")),
    ],
    JARNKETT: [
        ("Mantle of Slack Chain", "shoulder", "cloth", "c_frarc", "It's lovely and light, if you don't think about it.", N),
        ("Unlinking Gloves", "hands", "cloth", "w_big", "There isn't a knot in the world that wouldn't rather be undone.", N),
        ("Dropped-Link Belt", "waist", "leather", "a_ap", "It fell off him, and it only just missed you.", N),
        ("Boots of the Heavy Step", "feet", "leather", "bear_def", "Each one of them's a ton of iron being dropped.", N),
        ("Leggings of the Long Haul", "legs", "leather", "s_pen", "It took nineteen years. There's a patch on the seat.", N),
        ("Spaulders of the Broken Link", "shoulder", "mail", "h_crit", "They used to be one piece, and they're a good deal happier.", N),
        ("Rivet-Warmer's Mitts", "hands", "mail", "c_crit", "You could fry an egg on them. Somebody has.", N),
        ("Pauldrons of the Fifth Link", "shoulder", "plate", "t_block", "It's the last one that came off him, and it was the hardest.", N),
        ("Stompers of the Chain Colossus", "feet", "plate", "s_bighit", "He's got no more use for feet.", N),
        ("Cloak of Fine Mesh", "back", "cloth", "t_pardo", "Three hundred thousand links, and every one was closed by hand.", N),
        ("Collar of the Third Serpent", "neck", ACC, "t_health", "It was the one that got up again.", N),
        ("Ring Made of One Link", "ring", ACC, "s_bighaste", "Hervor would tell you that it isn't sound. Wear it anyway.", N),
        ("Jarnkett's Fist", "two_hand", "mace_2h", "s_big", "It was on the end of his arm, and it still wants to close.", N),
        ("Shield of the Hammered Links", "off_hand", "shield", "t_defblock", "Eighteen smiths had a go at it. You can count the places.", N),
        ("Loose End of the Chain", "main_hand", "mace_1h", "t_health", "It's the end that nobody was holding.", N),
        ("Hook-and-Shackle", "main_hand", "axe_1h", "a_hit", "One end's for catching hold of them, and the other end's for keeping it that way.", N),
        ("Unbroken Fifth Link", "trinket", ACC, "t_defblock", "You hit it with everything that you had. It's got a small scratch on it.",
         pct("on_avoid", 25, 1, "hv_fifth_link", "Another Link", 5, {"armor_pct": 6}, "When you dodge or parry, a 25% chance to put on Another Link: 6% more armor for 5 turns, stacking up to 3 times. Can't happen again for 1 turn.", max_stacks=3)),
        ("Serpent's Hook-Eye", "trinket", ACC, "s_pen", "There were three of them, and they'd all to go down together.",
         proc("on_crit", 15, 4, "Your critical strikes have a 15% chance to swing on Round, striking up to 2 other enemies for 45% as much. Can't happen again for 4 turns.", splash_damage={"pct": 0.45, "school": "physical", "max_targets": 2})),
    ],
    BLODVARR: [
        ("Waders of the Red Tide", "feet", "cloth", "c_shfr", "It came up to here, and then it came up to here.", N),
        ("Hem Held Out of the Wet", "legs", "cloth", "w_pure", "She'd one hand for the hem, and one hand for you.", N),
        ("Leggings of the Rising Water", "legs", "leather", "a_crithaste", "You keep finding that you're somewhere else.", N),
        ("Drift-Mantle", "shoulder", "leather", "w_haste", "It lies down flat when it's calm, and it gets up when it isn't.", N),
        ("Hood of the Lowest Hall", "head", "leather", "h_haste", "It was waiting on a hook by the door. The hook's under water now.", N),
        ("Spindrift Bracers", "wrist", "mail", "a_crithit", "There's red on them, and it moves about.", N),
        ("Greaves of the Dry Floor", "legs", "mail", "m_holy", "For about as long as it takes to say it, there wasn't a drop on the ground.", N),
        ("Girdle of the High-Water Mark", "waist", "plate", "m_mp5", "There's a line across it, and a date. That was today.", N),
        ("Breakwater Pauldrons", "shoulder", "plate", "s_haste", "It came down on them like a wall, and they were a better wall.", N),
        ("Cloak That Won't Dry", "back", "cloth", "w_mp5", "You've hung it up by the fire twice. It's asked you not to.", N),
        ("Drop That Runs Uphill", "neck", ACC, "c_big", "It wants to go home. It's always pulling to the north.", N),
        ("Ring of the Two Currents", "ring", ACC, "c_nafi", "It's hot on the one side, and it's cold on the other.", N),
        ("Staff of the Rising Red", "two_hand", "staff", "c_big", "It's a little deeper every time that you put it down.", N),
        ("Tidewall's Edge", "main_hand", "sword_1h", "c_shfr", "There's a wave in the metal, and it's still breaking.", N),
        ("Book of Soundings", "off_hand", "tome", "w_mp5", "Somebody went through these halls with a weight on a string, and wrote down how deep it was. The last page just says, \"Deep.\"", N),
        ("Totem of the Turning Tide", "ranged", "totem", "m_crit", "You put it in at the edge, and you wait.",
         proc("on_heal_cast", 14, 4, "Your heals have a 14% chance to run on along the Tide to up to 2 other allies for 40% as much. Can't happen again for 4 turns.", splash_heal={"pct": 0.40, "max_targets": 2})),
        ("Steam in a Stoppered Flask", "trinket", ACC, "c_frarc", "You'd get that, if the two halves of him ever met.",
         dot("on_damage_cast", 14, 3, "hv_steam", "Scalded Through", 4, "fire", 2.6, "Your damaging spells have a 14% chance to leave the enemy Scalded Through, taking fire damage over 4 turns that grows with your spell power. Can't happen again for 3 turns.")),
        ("Cupful of the Ebb", "trinket", ACC, "m_mp5", "It was going down. That was the only good thing you'd seen all day.",
         proc("on_heal_cast", 13, 4, "Your heals have a 13% chance to catch the Ebb, returning 5% of your mana. Can't happen again for 4 turns.", grant_resource={"resource": "mana", "pct_max": 0.05})),
    ],
    PERLIND: [
        ("Veil of the Pearl Door", "head", "cloth", "w_crit", "You can see out of it perfectly well. It's only that everything's a bit kinder.", N),
        ("Shoulders to Lean On", "shoulder", "cloth", "m_crit", "She was watching how you did it. She'd have liked to see it before.", N),
        ("Hood of the Still Lagoon", "head", "leather", "c_spirit", "If you keep quiet then you can hear the reef.", N),
        ("Oyster-Shell Jerkin", "chest", "leather", "bear", "It's rough on the outside, and nobody's ever seen the inside.", N),
        ("Hauberk of the Doorkeeper", "chest", "mail", "m_haste", "It's been worn by somebody who was standing still, for longer than there've been doors.", N),
        ("Moonrise Epaulets", "shoulder", "mail", "c_haste", "One's waxing, and the other's on the wane.", N),
        ("Breastplate of the Lowered Shield", "chest", "plate", "t_pardo", "You only get to wear this one if you didn't need to.", N),
        ("Crown of the Door That Opened", "head", "plate", "p_shadow", "She said, \"Go on, then,\" and she meant it.", N),
        ("Cloak of Mother-of-Pearl", "back", "cloth", "m_crit", "It's a different color for everybody. She says that yours is the best.", N),
        ("Moon on a Thread", "neck", ACC, "w_big", "It was full, when she gave it to you, and it's been full ever since.", N),
        ("Seal of the Pearl Door", "ring", ACC, "m_mp5", "There's no lock, and there never was. She just wanted to be asked.", N),
        ("Shield of the Moon and Sun", "off_hand", "shield", "m_haste", "You turn it over, and it's the other one.", N),
        ("Lance-Light", "main_hand", "mace_1h", "m_crit", "You hold it up, and whoever's worst hurt can see you.", N),
        ("Knocker of the Pearl Door", "main_hand", "mace_1h", "c_haste", "Three times, please, and then wait.", N),
        ("Lamp-Post of the Way In", "two_hand", "staff", "w_haste", "She'd leave it lit for anybody who was late.", N),
        ("Libram of the Gentle Hand", "ranged", "libram", "p_hit", "It's all one sentence. \"Be quick, and be gentle.\"",
         pct("on_damage_or_heal_cast", 13, 5, "hv_gentle_hand", "Go On, Then", 3, {"damage_dealt_pct": 6, "healing_done_pct": 6}, "Your damaging and healing spells have a 13% chance for her to say, \"Go On, Then\": 6% more damage and healing for 3 turns. Can't happen again for 5 turns.")),
        ("Pearl She'd Been Saving", "trinket", ACC, "w_pure", "It took her a thousand years, and it started with a bit of grit.",
         pct("on_heal_cast", 15, 5, "hv_coat_of_pearl", "Coat of Pearl", 3, {}, "Your heals have a 15% chance to put a Coat of Pearl on the ally: a ward that absorbs 9% of their health for 3 turns. Can't happen again for 5 turns.", on_healed=True, absorb_pct_max_health=0.09)),
        ("Splinter of the Sun Side", "trinket", ACC, "p_crit", "It throws back whatever you give it.",
         pct("on_weapon_swing", 13, 5, "hv_sun_side", "Judged Fairly", 4, {"damage_dealt_pct": 5}, "Your attacks have a 13% chance for you to be Judged Fairly: 5% more damage and a ward that absorbs 6% of your health for 4 turns. Can't happen again for 5 turns.", absorb_pct_max_health=0.06)),
    ],
    VARGRIND: [
        ("Stoker's Leggings", "legs", "cloth", "c_nafi", "You sit a long way back from it, and they still smoke.", N),
        ("Robe of the Fire Inside", "chest", "cloth", "c_bighaste", "It's very well behaved. It's only ever burned down the one tent.", N),
        ("Leggings of the Four Iron Legs", "legs", "leather", "bear_crit", "You could stand in a door in these until somebody asked you nicely.", N),
        ("Lock-Picker's Cuffs", "wrist", "leather", "a_crit", "There are nine picks sewn into the lining. None of them worked. The hammer did.", N),
        ("Boiler-Room Vest", "chest", "leather", "s_crit", "You'd take it off, only it's the one with the pockets.", N),
        ("Tinker's Kilt of the Hot Pipes", "legs", "mail", "a_bighaste", "It whistles when you run.", N),
        ("Visor of the Boiling Point", "head", "mail", "c_big", "There's a little needle in the corner of your eye, and it's on its way to the red.", N),
        ("Bolted Legguards", "legs", "plate", "t_hit", "They were bolted on from the inside. Nobody's worked out how it got out again.", N),
        ("Keyhole Helm", "head", "plate", "s_pen", "You can see everything that you need to.", N),
        ("Cloak of Good Gray Smoke", "back", "cloth", "h_mana", "You can never be certain which side of it you're on.", N),
        ("Key That Fits Nothing", "neck", ACC, "a_big", "Vargrind was the lock. There's never been a key.", N),
        ("Washer of the Fourth Rivet", "ring", ACC, "c_hit", "That's the one that did it.", N),
        ("Door-Taker", "two_hand", "axe_2h", "s_bighaste", "Somebody once asked how you got past a door like that. You showed them.", N),
        ("Steam-Vented Rifle", "ranged", "gun", "a_crithit", "It's got a valve on it. If it starts to scream, then let go.", N),
        ("Vargrind's Lower Jaw", "main_hand", "sword_1h", "t_parry", "It's got teeth, and it's quite happy to have something to hold on to.", N),
        ("Hinge of the Last Door", "main_hand", "axe_1h", "s_crithit", "It swings both ways.", N),
        ("Pressure Gauge, Cracked", "trinket", ACC, "s_hastecrit", "It says six. It only goes up to five.",
         pct("on_crit", 20, 1, "hv_pressure", "Building Up", 5, {"damage_dealt_pct": 2}, "Your critical strikes have a 20% chance to start Building Up: 2% more damage for 5 turns, stacking up to 5 times. Can't happen again for 1 turn.", max_stacks=5)),
        ("Coal That Never Went Out", "trinket", ACC, "c_crithaste", "They lit it in the first year, and they shut the door on it.",
         pct("on_damage_cast", 12, 6, "hv_coal", "Stoked Up", 3, {"damage_dealt_pct": 8}, "Your damaging spells have a 12% chance to get you Stoked Up: 8% more damage for 3 turns. Can't happen again for 6 turns.")),
    ],
    HEART: [
        ("Crown of the Reef at Night", "head", "cloth", "c_crithaste", "It goes blue, and green, and gold. If you wait then somebody'll do it back.", N),
        ("Robe of the Ninth Quiet Night", "chest", "cloth", "w_big", "She'd got to nine, all by herself. She's on her tenth.", N),
        ("Vest of the Slow Tide", "chest", "leather", "a_bighaste", "It's a good deal slower than yours is, and it does the same job.", N),
        ("Mask of the Open Eye", "head", "leather", "a_big", "It's gold, and it finds you.", N),
        ("Scales of the Blue Light", "chest", "mail", "a_big", "They came off her when she stretched. She hadn't stretched in eight hundred years.", N),
        ("Helm of the Storm at Play", "head", "mail", "h_both", "It used to come down out of the north with her in front of it.", N),
        ("Breastplate of the Four Broken Bands", "chest", "plate", "s_bighaste", "They were made to hold something in. Now they're only made to keep things out.", N),
        ("Legplates of Him Who Held the Hammer", "legs", "plate", "s_big", "He put it down. It's the bravest thing that he ever did, and nobody saw him do it.", N),
        ("Cloak of Himmelhval's Wing", "back", "cloth", "c_bighaste", "There wasn't any wind. It moved all the same.", N),
        ("Beat, Caught in Amber", "neck", ACC, "t_parry", "It goes about once a minute. You get so that you look forward to it.", N),
        ("Signet of the Eighteen Crowns", "ring", ACC, "s_big", "It was on the door. It fell off when she laughed.", N),
        ("Songkeeper's Ring", "ring", ACC, "w_haste", "You've only got the low part. She does the rest.", N),
        ("Band-Cutter", "two_hand", "sword_2h", "s_bighit", "It went through four bands of black iron, and it stopped a hair short of her.", N),
        ("Her Song, Going North", "ranged", "bow", "a_big", "It sings when you let go. It's got nearly all of it right.", N),
        ("First Thunder of the Spring", "main_hand", "dagger", "c_bighaste", "It's been down there in the dark with her, waiting to be let out.", N),
        ("Hammer of the Drum That Stopped", "main_hand", "mace_1h", "w_big", "You keep it wrapped up in a cushion. There's a duck on it.", N),
        ("Lullaby in Eighteen Verses", "off_hand", "tome", "c_big", "They'd play her to sleep with it, before there was a hammer.", N),
        ("Heart-Warden's Greatstaff", "two_hand", "staff", "bear", "It's a spar off the Long Evening. She'll not be needing it.", N),
        ("The Beat Between", "trinket", ACC, "c_big", "You wait, and you wait, and you've nearly given up.",
         proc("on_damage_cast", 13, 4, "Your damaging spells have a 13% chance to set off the Beat, striking up to 3 other enemies for 45% as much as nature damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.45, "school": "nature", "max_targets": 3})),
        ("Pebble She Kept", "trinket", ACC, "t_dodge", "She gave one of them back. She'd kept more than one.",
         pct("on_damage_taken", 14, 6, "hv_pebble", "Kept Safe", 3, {"armor_pct": 8, "damage_dealt_pct": 5}, "When you're struck, a 14% chance to be Kept Safe: 8% more armor, 5% more damage and a ward that absorbs 8% of your health for 3 turns. Can't happen again for 6 turns.", absorb_pct_max_health=0.08)),
        ("Lightning, Half Asleep", "trinket", ACC, "a_big", "Don't shout. It's been a long day for it.",
         proc("on_weapon_swing", 13, 4, "Your attacks have a 13% chance to wake the Lightning: a free attack at once. Can't happen again for 4 turns.", extra_attack=True)),
    ],
}
TRASH = [
    ("Winchman's Neckerchief", "neck", ACC, "h_crit", "It's got a map of a harbor on it, and the harbor's been crossed out.", N),
    ("Feather From the Wrong Gull", "back", "cloth", "h_crit", "The others won't sit with it.", N),
    ("Cable-Splicer's Spike", "main_hand", "dagger", "a_hit", "You can join any two things with it, and they'll stay joined.", N),
    ("Whistle for a Lunch That Never Came", "trinket", ACC, "h_haste", "Nobody's ever heard it.",
     pct("on_weapon_swing", 12, 6, "hv_lunch", "Lunch Break", 3, {"damage_dealt_pct": 5}, "Your attacks have a 12% chance to call a Lunch Break: 5% more damage for 3 turns. Can't happen again for 6 turns.")),
    ("Barrel Lid", "off_hand", "shield", "t_hit", "It says \"THIS SIDE UP\" on both sides.", N),
    ("Runner's Lucky Socks", "feet", "cloth", "c_haste", "They were lucky the once.", N),
    ("Flenser's Oilskin", "chest", "leather", "h_haste", "There's a sandwich in the pocket, and it's too late for it.", N),
    ("Droplet on a Pin", "ring", ACC, "c_fishadow", "It keeps trying to get to the other one.", N),
    ("Half of a Broken Link", "wrist", "plate", "s_crit", "Something picked up the other half, and walked off in it.", N),
    ("Sentinel's Spare Visor", "head", "mail", "m_mp5", "\"No further,\" it says, every time that you put it on.", N),
    ("Crawler-Shell Gloves", "hands", "plate", "t_health", "They're still a bit too hot. Blow on them.", N),
    ("Counting-Beads of the Drum-Sworn", "off_hand", "tome", "m_haste", "One, two, and then you've got to duck.", N),
    ("Drum-Smith's Tongs", "main_hand", "mace_1h", "s_haste", "They've held a good many things that didn't want holding.", N),
    ("Ray-Wing Mantle", "shoulder", "cloth", "w_mp5", "If you hold out your arms, then you'll come down a little slower.", N),
]
MATERIAL = {"item_id": "cooled_iron_band", "name": "Splinter of the Iron Bands", "rarity": "rare", "sell_price": 2200, "icon_id": "cooled_iron_band",
            "description": "Black iron that's been bent back and forth once a minute for eight hundred years. It's still warm on the inside."}


def build():
    ta, tw = GZ._templates()
    out = {"_notes": "Himmelhval (tools/build_himmelhval_loot.py). Three a boss from its own sixteen or more, at item level 86, and the Heart's are 89."}
    for b in BOSSES:
        out[b] = [_make(r, ta, tw, LAST if b == HEART else ILVL) for r in LOOT[b]]
    out["_trash_epics"] = [_make(r, ta, tw, ILVL) for r in TRASH]
    out["_material"] = MATERIAL
    rows = [d for v in out.values() if isinstance(v, list) for d in v]
    names = [d["name"] for d in rows]
    twice = {n for n in names if names.count(n) > 1}
    seen, same = {}, []
    for d in rows:
        k = (d["slot"], d.get("weapon_type") or d.get("armor_type"), d["identity"])
        same += [f"{d['name']} and {seen[k]}"] if k in seen else []
        seen[k] = d["name"]
    if twice or same:
        raise SystemExit(f"named twice: {twice}; the same line in the same slot: {same}")
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Himmelhval loot: {len(names)} items written")


if __name__ == "__main__":
    build()
