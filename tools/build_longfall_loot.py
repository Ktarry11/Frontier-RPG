#!/usr/bin/env python3
"""Longfall's loot, the third raid of tier 2. Idempotent.

    PYTHONPATH=. python3 tools/build_longfall_loot.py

Four bosses with nineteen to twenty-one pieces each at item level 86, and Uthgar's at 89, since there are only the four of them to dress everybody. The rules, and the writing out, are tools/raid_builder.loot's.

A row is (name, slot, what it's made of or the kind of weapon, a stat line from tools/build_fallen_bluff_loot.LINES, flavor, proc).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import raid_builder  # noqa: E402
from tools.build_longfall import BOSSES, GHOLM, MORAGH, TAG, UTHGAR, VELISSA  # noqa: E402
from tools.build_underforge_loot import dot, hot, pct, proc  # noqa: E402

N, ACC = None, "accessory"
LOOT = {
    GHOLM: [
        ("Watchman's Wool Socks", "feet", "cloth", "c_naarc", "He'd had them on for the night shift. It's been a long night shift.", N),
        ("Tower Keeper's Sash", "waist", "cloth", "w_big", "There's a ring on it for the key, and a ring for the other key.", N),
        ("Sandblind Cowl", "head", "cloth", "m_crit", "You can't see a thing in it, and neither can the crab.", N),
        ("Sideways Boots", "feet", "leather", "a_crithit", "They'll go forward, if you ask them, but they won't like it.", N),
        ("Shell-Cracker's Wraps", "hands", "leather", "a_ap", "One good one's better than ten little ones. That's all there is to it.", N),
        ("Soft-Shell Vest", "chest", "leather", "w_mp5", "It's very comfortable, and you feel a bit exposed.", N),
        ("Gunner's Sleeves", "wrist", "mail", "a_crit", "Somebody up there had steadied himself on the same bit of wall for eight hundred years.", N),
        ("Coat of Small Claws", "chest", "mail", "h_haste", "They wave when you go by.", N),
        ("Kilt of Kelp and Plate", "legs", "mail", "c_haste", "It dries stiff. Then it wants to be wet again.", N),
        ("Gholm's Elbow", "shoulder", "plate", "s_bighaste", "It bends the wrong way, and it bends very fast.", N),
        ("Barnacled Greaves", "legs", "plate", "t_defblock", "You could scrape them off. They've been there for longer than you have.", N),
        ("Grip of the Right Claw", "hands", "plate", "s_hit", "The left one's for show. This one's for keeping hold of you.", N),
        ("Curtain From the Tower Window", "back", "cloth", "a_hit", "It's got a hole in it, at about the height of an eye.", N),
        ("Key Out of a Crab", "neck", ACC, "s_pen", "There's nothing behind it but the inside of a crab.", N),
        ("Ring of the Night Shift", "ring", ACC, "t_block", "\"All quiet,\" it says on the inside, and somebody's added, \"so far.\"", N),
        ("Gholm's Left Claw", "main_hand", "axe_1h", "s_big", "It still shuts by itself. Mind where you put it down.", N),
        ("Tower Gun, Off Its Mount", "ranged", "gun", "a_big", "They'd eight hundred years to get the sights right.", N),
        ("Flagpole of the Drowned Watch", "two_hand", "polearm", "s_hit", "There's no flag. There's a very old eel.", N),
        ("Door From the Watchtower", "off_hand", "shield", "t_def", "Somebody's written on it, \"Knock, and wait to be told.\"", N),
        ("Crack in the Shell", "trinket", ACC, "s_bighaste", "Put your thumbs in it, and pull.",
         pct("on_crit", 15, 5, "lf_crack", "Wide Open", 3, {"armor_penetration_pct": 7}, "Your critical strikes have a 15% chance to find them Wide Open: they ignore 7% more armor for 3 turns. Can't happen again for 5 turns.")),
        ("Pebble Off the Hill", "trinket", ACC, "t_block", "It's a good deal heavier than a pebble ought to be.",
         proc("on_damage_taken", 14, 5, "When you're struck, a 14% chance to pull your head in: a ward absorbs 60% as much as the blow you just took, for 3 turns. Can't happen again for 5 turns.", shield_pct={"pct": 0.60, "name": "Head In", "duration": 3})),
        ("Drowned Champion's Straps", "chest", "leather", "s_crithit", "He'd been the strongest man in Vesterby, and the anchor had been stronger.", N),
        ("Trench-Runner's Leggings", "legs", "leather", "h_both", "They've got the lamp-grease on the knees. You could find your way home by it.", N),
    ],
    MORAGH: [
        ("The Whale-Road", "two_hand", "staff", "w_tide", "It leans toward the nearest deep water. It's been leaning toward you.", N),
        ("Night Swimmer's Shawl", "shoulder", "cloth", "c_haste", "Don't look at it. Keep looking at my hand.", N),
        ("Gloves of the One Who Held the Rope", "hands", "cloth", "m_haste", "She'd got hold of it, and she'd got hold of you, and neither of them was going anywhere.", N),
        ("Trousers of Pitch Black", "legs", "cloth", "c_fishadow", "You can't find the pockets.", N),
        ("Mask of Too Many Teeth", "head", "leather", "a_pen", "It isn't smiling. It's only shaped like that.", N),
        ("Lamplit Leggings", "legs", "leather", "w_haste", "They've got a nice warm sort of a glow, and you ought to be more worried about it.", N),
        ("Lurker's Belt", "waist", "leather", "a_crit", "It's very patient.", N),
        ("Gill-Slit Hauberk", "chest", "mail", "a_bighaste", "Breathe in. No, through the side.", N),
        ("Shoulders of the Second Lamp", "shoulder", "mail", "c_nafi", "There was one, and then there were two, and you'd both seen it.", N),
        ("Gloves That Reach", "hands", "mail", "m_mp5", "It's only a little farther. It's always only a little farther.", N),
        ("Shoulders Out of a Jawbone", "shoulder", "plate", "t_hit", "You're standing in it. It's perfectly safe, now.", N),
        ("Helm of the Long Dark", "head", "plate", "s_haste", "It's got a lamp on it. You've put a sock over the lamp.", N),
        ("Diver's Sabatons", "feet", "plate", "p_crit", "They're for going down in. There's another pair for coming up.", N),
        ("Cloak With the Light Behind It", "back", "cloth", "c_nafi", "From in front there's only the edge of you.", N),
        ("Filament", "neck", ACC, "c_crit", "It's as thin as a hair, and it hasn't gone out yet.", N),
        ("Ring of the Warm Kitchen", "ring", ACC, "w_crit", "It smells of bread, and you're four miles down.", N),
        ("Snaggletooth", "main_hand", "dagger", "a_big", "It leans to one side, and so does the wound.", N),
        ("Lure on a Long Stick", "two_hand", "staff", "c_haste", "Hold it out in front of you, and something'll come and look.", N),
        ("Bone of a Previous Visitor", "main_hand", "mace_1h", "c_nafi", "He'd got quite a long way in.", N),
        ("Wand of the Nice Light", "ranged", "wand", "c_big", "Everybody turns round when you lift it. Then you've got them.", N),
        ("Idol of the Little Lamp", "ranged", "idol", "w_mp5", "It's a fish, holding up a light, and looking the other way.",
         proc("on_heal_cast", 14, 4, "Your heals have a 14% chance to shine on up to 2 other allies for 42% as much. Can't happen again for 4 turns.", splash_heal={"pct": 0.42, "max_targets": 2})),
        ("Moragh's Third Eye", "trinket", ACC, "a_haste", "She'd two for looking, and this one was for knowing where you were.",
         pct("on_weapon_swing", 13, 5, "lf_third_eye", "Seen You", 3, {"damage_dealt_pct": 6}, "Your attacks have a 13% chance to have Seen You: 6% more damage for 3 turns. Can't happen again for 5 turns.")),
        ("Jar With the Light Still On", "trinket", ACC, "c_haste", "Put the lid on it before you go to sleep.",
         dot("on_damage_cast", 14, 3, "lf_jar", "Lit Up", 4, "fire", 2.6, "Your damaging spells have a 14% chance to leave the enemy Lit Up, taking fire damage over 4 turns that grows with your spell power. Can't happen again for 3 turns.")),
    ],
    VELISSA: [
        ("Robe of Four Hundred Voices", "chest", "cloth", "m_crit", "It murmurs. If you listen, it's mostly people asking where they are.", N),
        ("Bracelets of Loose Strings", "wrist", "cloth", "w_big", "Don't pluck them. Well, only the once.", N),
        ("Veil of the Matinee", "head", "cloth", "w_haste", "She'd do two on a Saturday.", N),
        ("Hushed Slippers", "feet", "leather", "w_big", "You could walk through a room full of sleeping people, and she'd made sure that there was one.", N),
        ("Spaulders of the Understudy", "shoulder", "leather", "c_crit", "She knew every word of it, and she'd only ever wanted somebody to be ill.", N),
        ("Bodice of Black Scales", "chest", "leather", "a_crithaste", "They all lie the same way. Stroke it the other way, and you'll want a bandage.", N),
        ("Crown of the Trench Siren", "head", "mail", "c_haste", "It's coral, and it's sharp, and she'd wear it to breakfast.", N),
        ("Belt of Borrowed Words", "waist", "mail", "m_crit", "They're all somebody's last ones. Be nice to them.", N),
        ("Leggings of the Black Tide", "legs", "mail", "a_crithaste", "It goes out, and you think that you're all right.", N),
        ("Breastplate of the Stopped Ears", "chest", "plate", "p_haste", "There's wax in the lining. There was a sailor with a very good idea.", N),
        ("Bracers of the Last Verse", "wrist", "plate", "m_crit", "There's a verse that she never sings. It's got the way out in it.", N),
        ("Girdle of the Tied Mast", "waist", "plate", "s_big", "\"Don't untie me, whatever I say,\" he said. They'd all taken it as a joke.", N),
        ("Mantle of Drowned Hair", "back", "cloth", "w_haste", "It drifts, even when you're standing still, even when you're indoors.", N),
        ("Voice in a Locket", "neck", ACC, "w_haste", "It says your name, and it gets it right.", N),
        ("Ring of the Held Note", "ring", ACC, "c_crithaste", "You'll run out of breath before it does.", N),
        ("Bow of the Drowned Harp", "ranged", "bow", "a_pen", "It's got the lowest string of all on it. They hear it, and they stop to listen.", N),
        ("Tuning Fork of Velissa", "main_hand", "mace_1h", "m_haste", "Everything in the room hums, and some of it breaks.", N),
        ("Conductor's Rapier", "main_hand", "sword_1h", "c_crit", "And two, and three, and *now.*", N),
        ("Songbook With the Pages Wet", "off_hand", "tome", "m_crit", "They're stuck together. It's probably for the best.", N),
        ("Staff of the Low String", "two_hand", "staff", "m_haste", "It's what the harp was hung on. It's still got a bit of a tune in it.", N),
        ("Totem of the Answering Shell", "ranged", "totem", "c_nafi", "You talk in one end, and somebody else comes out of the other.",
         proc("on_crit", 16, 3, "Your critical strikes have a 16% chance to be Answered, striking up to 2 other enemies for 45% as much as nature damage. Can't happen again for 3 turns.", splash_damage={"pct": 0.45, "school": "nature", "max_targets": 2})),
        ("Your Own Voice, Returned", "trinket", ACC, "m_haste", "It's a bit hoarse. It's been doing eight shows a week.",
         pct("on_heal_cast", 14, 5, "lf_own_voice", "Loud and Clear", 3, {"healing_done_pct": 8}, "Your heals have a 14% chance to come out Loud and Clear: 8% more healing for 3 turns. Can't happen again for 5 turns.")),
    ],
    UTHGAR: [
        ("Mantle of Four Fathoms", "shoulder", "cloth", "w_haste", "It pushes down on you, very gently, the way that somebody does when they want you to sit.", N),
        ("Leggings of the Slow Current", "legs", "cloth", "c_big", "It turned, and you were on the other side of him, and you'd not moved your feet.", N),
        ("Handwraps of the Long Haul", "hands", "cloth", "c_big", "There's a blister for every hundred years.", N),
        ("Huscarl's Light Fingers", "wrist", "leather", "a_bighaste", "There's a pocket up the sleeve, and there's always something in it.", N),
        ("Chain-Hauler's Harness", "chest", "leather", "a_big", "It goes over the one shoulder. It's worn a groove in everybody who's had it.", N),
        ("Hood of the Lookout Below", "head", "leather", "m_haste", "\"Nothing yet,\" he'd say, every morning. He was facing the wrong way.", N),
        ("Helm of the One Who Landed", "head", "mail", "a_big", "He fell four miles, and he got up, and he asked who was in charge. Nobody said anything.", N),
        ("Wristguards of the Heaving Line", "wrist", "mail", "c_big", "Give it a pull, and then listen. There's somebody up there who's just said, \"Did you feel that?\"", N),
        ("Deep-Crown Pauldrons", "shoulder", "mail", "m_haste", "The coral's still growing. You'll have to let them out by the spring.", N),
        ("Breastplate of the Long Way Up", "chest", "plate", "s_big", "It's got four miles of water pressed into it, and it's never let in a drop.", N),
        ("Legplates of the Listing Deck", "legs", "plate", "t_parry", "You lean the one way, and she leans the other, and you get along.", N),
        ("Gauntlets of a Hand Lower", "hands", "plate", "s_bighaste", "A hand's breadth a night. It doesn't sound like much.", N),
        ("Waistguard of the Drowned King", "waist", "plate", "t_dodge", "There isn't a buckle. It's never come off.", N),
        ("Sail of the Ship on Her Side", "back", "cloth", "a_bighaste", "It fills up, now and then, with nothing at all, and pulls.", N),
        ("Shackle Off the Long Chain", "neck", ACC, "s_bighaste", "It was holding a good deal up, until lately.", N),
        ("Ring of the King of the Deep", "ring", ACC, "t_parry", "It says MINE, all the way round, so there isn't a place where it stops.", N),
        ("Ring That Came Down in a Teacup", "ring", ACC, "c_bighaste", "Somebody took it off to do the washing-up, at the top of the sky, and put it on the windowsill.", N),
        ("Uthgar's Trident, Mended", "two_hand", "polearm", "a_crithit", "You can see where it broke. It's the strongest bit of it, now.", N),
        ("Coral-Crusted Greatsword", "two_hand", "sword_2h", "s_pen", "It was somebody's, once, and then it was everybody's.", N),
        ("Mooring-Cutter", "two_hand", "axe_2h", "s_crithit", "It's for when there isn't the time to untie it.", N),
        ("Hand of the Collector", "main_hand", "fist_weapon", "s_big", "Whatever comes down, it's already closing on it.", N),
        ("Shell of the Deep Throne", "off_hand", "shield", "t_parry", "He'd sit in it when nobody was looking.", N),
        ("Blade of the Turned Tide", "main_hand", "sword_1h", "t_block", "It's always on its way back to you.", N),
        ("Link by Link", "trinket", ACC, "s_hit", "You pull, and you hold, and you pull.",
         pct("on_weapon_swing", 20, 1, "lf_haul", "Hauling In", 5, {"damage_dealt_pct": 2}, "Your attacks have a 20% chance to start you Hauling In: 2% more damage for 5 turns, stacking up to 5 times. Can't happen again for 1 turn.", max_stacks=5)),
        ("Bubble From the Top", "trinket", ACC, "c_naarc", "It's full of somebody's afternoon. It smells of cut grass.",
         proc("on_damage_cast", 13, 4, "Your damaging spells have a 13% chance for the Bubble to go off, striking up to 3 other enemies for 46% as much as frost damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.46, "school": "frost", "max_targets": 3})),
        ("Last Breath, Saved", "trinket", ACC, "w_mp5", "Somebody'd taken it at the top, and held it the whole way down.",
         hot("on_heal_cast", 15, 3, "lf_last_breath", "Deep Breath", 4, 2.3, "Your heals have a 15% chance to give the ally a Deep Breath, healing them again over 4 turns, growing with your healing power. Can't happen again for 3 turns.")),
    ],
}
TRASH = [
    ("Hermit's Spare Oar", "main_hand", "mace_1h", "s_hit", "It'd been using it as a front door.", N),
    ("Kitchen-Light Hood", "head", "leather", "c_haste", "It's got a hole for the lamp, and a much bigger hole for the teeth.", N),
    ("Gulper-Skin Gloves", "hands", "mail", "h_crit", "They fit anybody. They fit two people.", N),
    ("Deckhand's Good Luck Penny", "neck", ACC, "a_hit", "He threw it over the side, and then he went and got it.", N),
    ("Understudy's Notes", "off_hand", "tome", "c_crithaste", "\"Second verse: LOUDER.\" It's underlined three times.", N),
    ("Treads of the Loose Undertow", "feet", "mail", "h_haste", "They'd like to go over there. They'd like you to come with them.", N),
    ("Huscarl's Second-Best Legguards", "legs", "plate", "s_haste", "They were somebody else's best ones.", N),
    ("Gunner's Spyglass, Full of Sea", "trinket", ACC, "a_crithit", "There's a very small fish in it. It looks enormous.",
     proc("on_crit", 14, 5, "Your critical strikes have a 14% chance to get a second look: a free attack at once. Can't happen again for 5 turns.", extra_attack=True)),
    ("Somebody's Other Shoe", "feet", "plate", "t_health", "There's only the one. It's very big, and it does for both.", N),
]
MATERIAL = {"item_id": "drowned_iron", "name": "Drowned Iron", "rarity": "rare", "sell_price": 2200, "icon_id": "drowned_iron",
            "description": "It fell off the edge of the sky, and it's been four miles down for eight hundred years. It weighs more than it did."}


def build():
    raid_builder.loot(TAG, "Longfall", BOSSES, LOOT, TRASH, MATERIAL, last=UTHGAR)


if __name__ == "__main__":
    build()
