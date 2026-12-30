#!/usr/bin/env python3
"""What the Nine of Thunvald drop. Idempotent.

    PYTHONPATH=. python3 tools/build_t2_hunts_loot.py

Nine pieces each at item level 86, and two of them a kill. The writing out is tools/raid_builder.loot's, and it sees to it that nothing here has the same stats in the same slot as anything out of the T2 raids.

A row is (name, slot, what it's made of or the kind of weapon, a stat line from tools/build_fallen_bluff_loot.LINES, flavor, proc).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import raid_builder  # noqa: E402
from tools.build_underforge_loot import dot, hot, pct, proc  # noqa: E402

N, ACC = None, "accessory"
STEINGRUND, VALKRA, AZHAR = "Steingrund, the Walking Mountain", "Valkra, the Thunderbird", "Azhar of the Golden Mask"
KAGEMORI, AMBERIS, CINDRAK = "Kagemori, the Moonlit Blade", "Amberis, the Hive Queen", "Cindrak, the Comet Drake"
BRANNOK, MAHAGAN, SKAGRATH = "Brannok of the Lava", "Mahagan the War Elephant", "Skagrath the Kraken"
BOSSES = [STEINGRUND, VALKRA, AZHAR, KAGEMORI, AMBERIS, CINDRAK, BRANNOK, MAHAGAN, SKAGRATH]
LOOT = {
    STEINGRUND: [
        ("Sash of the High Pond", "waist", "cloth", "m_crit", "There's a frog in it. He came with it.", N),
        ("Moss-Backed Leggings", "legs", "leather", "bear_def", "They're warm, and they're a little damp, and birds like them.", N),
        ("Heron-Feather Cloak", "back", "cloth", "w_crit", "She'd stood on his shoulder for thirty years, and it was a very good view.", N),
        ("Kneecap of the Mountain", "shoulder", "plate", "t_pardo", "It's a good deal of kneecap.", N),
        ("Boulder-Rider's Boots", "feet", "mail", "a_hit", "You run on the top of it, and you run the other way.", N),
        ("Steingrund's Little Toe", "two_hand", "mace_2h", "s_bighit", "He's got nine more. He'll not miss it until the winter.", N),
        ("Pebble From Inside His Ear", "ring", ACC, "t_hit", "It'd been in there for two hundred years, and it had been driving him mad.", N),
        ("Totem of the Next Hill But One", "ranged", "totem", "m_mp5", "It's always a bit farther off than you left it.",
         proc("on_heal_cast", 13, 4, "Your heals have a 13% chance to find a Spring, returning 5% of your mana. Can't happen again for 4 turns.", grant_resource={"resource": "mana", "pct_max": 0.05})),
        ("Acorn Off the Mountain", "trinket", ACC, "bear", "Give it a couple of hundred years.",
         pct("on_damage_taken", 14, 5, "hu_acorn", "Put Down Roots", 4, {"armor_pct": 8}, "When you're struck, a 14% chance to Put Down Roots: 8% more armor and a ward that absorbs 7% of your health for 4 turns. Can't happen again for 5 turns.", absorb_pct_max_health=0.07)),
    ],
    VALKRA: [
        ("Down of the Thunderbird", "chest", "cloth", "c_crithaste", "It's as soft as anything, and it'll stop your heart if you stroke it the wrong way.", N),
        ("Skiff-Captain's Gloves", "hands", "leather", "a_haste", "One's for the tiller, and one's for hanging on.", N),
        ("Stormquill Bracers", "wrist", "mail", "a_haste", "You could write a very angry letter with them.", N),
        ("Helm With the Feather In", "head", "mail", "a_crithit", "It's pointing at wherever she is.", N),
        ("Talon Off the Left Foot", "main_hand", "fist_weapon", "a_hit", "It'd go right round a horse.", N),
        ("Longbow of the Upper Air", "ranged", "bow", "a_ap", "The arrows go up, and they think about it, and they come down somewhere else.", N),
        ("Lightning Rod of the Third Skiff", "two_hand", "staff", "c_nafi", "That's the one that burned. This was all that was left standing.", N),
        ("Egg Tooth", "neck", ACC, "a_penhaste", "It's what she got out with, to begin with.", N),
        ("Tail Feather, Still Falling", "trinket", ACC, "a_ap", "You keep on letting go of it. It hasn't come down yet.",
         proc("on_weapon_swing", 14, 4, "Your attacks have a 14% chance to call a Spark down, striking up to 2 other enemies for 45% as much as nature damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.45, "school": "nature", "max_targets": 2})),
    ],
    AZHAR: [
        ("Auctioneer's Best Slippers", "feet", "cloth", "c_crit", "They curl up at the toes, and there's a small bell on the left one, so that you know who's winning.", N),
        ("Sleeves With Something Up Them", "wrist", "cloth", "c_bighaste", "It's a card. It says SOLD.", N),
        ("Hired Blade's Vest", "chest", "leather", "a_hit", "He'd been paid until Thursday, and he stopped at Thursday.", N),
        ("Belt of the Forty Empty Chairs", "waist", "mail", "c_big", "They were all bidding. You just couldn't see who.", N),
        ("Lot Nine, a Breastplate", "chest", "plate", "s_crithit", "\"Slightly used,\" it says on the ticket. That was you, using it.", N),
        ("Golden Mask, the Second One", "head", "cloth", "c_haste", "There was another one under this. You didn't look under that.", N),
        ("Azhar's Gavel", "main_hand", "mace_1h", "s_crithit", "Everybody stops talking.", N),
        ("Ring With the Ticket Still On", "ring", ACC, "p_big", "You'd have gone higher.", N),
        ("Paddle Number Seventeen", "trinket", ACC, "c_hit", "Don't scratch your nose with it.",
         pct("on_damage_cast", 13, 5, "hu_paddle", "Outbid", 3, {"damage_dealt_pct": 7}, "Your damaging spells have a 13% chance to have somebody Outbid: 7% more damage for 3 turns. Can't happen again for 5 turns.")),
    ],
    KAGEMORI: [
        ("Rain-Spotted Straw Hat", "head", "leather", "a_haste", "It's only ever just stopped raining.", N),
        ("Wraps of the Four Hundredth", "wrist", "leather", "a_hit", "He'd put on clean ones, in case.", N),
        ("Sash of the Best of Friends", "waist", "leather", "a_pen", "He'd tie it, and he'd bow, and he'd ask after your mother.", N),
        ("Quiet Sandals", "feet", "leather", "h_haste", "The grass doesn't bend, and you ought to look into that.", N),
        ("Kagemori's Moonlit Blade", "two_hand", "sword_2h", "s_haste", "He told you that you'd be needing it more than he would.", N),
        ("Companion Blade", "main_hand", "sword_1h", "a_crit", "It's for indoors.", N),
        ("Bead for Every One of Them", "neck", ACC, "a_crithaste", "He could tell you all of their names. He'd liked them very much.", N),
        ("White Hair, Braided", "ring", ACC, "a_crithit", "It shines, a bit, when there's a moon, and there's always a moon.", N),
        ("Breath Between Two Cuts", "trinket", ACC, "a_penhaste", "It's where he kept everything.",
         pct("on_avoid", 25, 3, "hu_breath", "Still as Water", 3, {"damage_dealt_pct": 8}, "When you dodge or parry, a 25% chance to be Still as Water: 8% more damage for 3 turns. Can't happen again for 3 turns.")),
    ],
    AMBERIS: [
        ("Robe of the Whole Summer", "chest", "cloth", "w_haste", "It hums, on a warm day, and so do you.", N),
        ("Pollen-Dusted Shoulders", "shoulder", "cloth", "m_mp5", "Don't stand near a window.", N),
        ("Honey-Stiffened Cuffs", "wrist", "mail", "m_haste", "You can take them off. It'll just take a while.", N),
        ("Barley-Gold Legguards", "legs", "plate", "m_crit", "You could lose them in a field, and you'd be sorry.", N),
        ("Amberis's Own Sting", "two_hand", "polearm", "a_hit", "She can grow another one. She's got one in already.", N),
        ("Royal Jelly, One Spoon", "off_hand", "tome", "w_big", "It's in a very small pot, and it's got a lid like a crown.", N),
        ("Six-Sided Ring", "ring", ACC, "m_crit", "It fits in with all of the others. There aren't any others.", N),
        ("Idol of the Drone Who Stayed Home", "ranged", "idol", "w_haste", "He's asleep in a flower, with his feet in the air.",
         hot("on_heal_cast", 15, 3, "hu_honey", "Honey on It", 4, 2.2, "Your heals have a 15% chance to put Honey on It, healing them again over 4 turns, growing with your healing power. Can't happen again for 3 turns.")),
        ("Comb, Still Full", "trinket", ACC, "m_holy", "You've got it on your fingers. You've got it on everything.",
         pct("on_heal_cast", 14, 5, "hu_comb", "Sticky Fingers", 3, {}, "Your heals have a 14% chance to leave a coat of honey on the ally: a ward that absorbs 9% of their health for 3 turns. Can't happen again for 5 turns.", on_healed=True, absorb_pct_max_health=0.09)),
    ],
    CINDRAK: [
        ("Mantle of the Long Way Round", "shoulder", "cloth", "c_big", "He's back every seventy-six years. You're early.", N),
        ("Gloves Scorched on the One Side", "hands", "cloth", "c_haste", "The other side's got ice on.", N),
        ("Cloak of the Tail", "back", "cloth", "c_frarc", "It goes on for some time after you've left the room.", N),
        ("Starfall Spaulders", "shoulder", "mail", "c_crithaste", "They're only small ones. They stopped being hot about a week ago.", N),
        ("Crater-Walker's Sabatons", "feet", "plate", "s_crit", "Wherever you stand, it's a bit lower than it was.", N),
        ("Cindrak's Front Tooth", "main_hand", "dagger", "c_big", "It was the first thing to get here.", N),
        ("Wand of the Second Wish", "ranged", "wand", "c_crithaste", "You'd used up the first one on not being where it landed.", N),
        ("Piece of the Dark Between", "neck", ACC, "c_frarc", "There's a very great deal of nothing in it.", N),
        ("Cinder That Came the Whole Way", "trinket", ACC, "c_pen", "It's older than the ground is.",
         proc("on_damage_cast", 13, 4, "Your damaging spells have a 13% chance to drop a Star, striking up to 3 other enemies for 45% as much as fire damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.45, "school": "fire", "max_targets": 3})),
    ],
    BRANNOK: [
        ("Ash-Gray Vestments", "chest", "cloth", "c_fishadow", "That's what's left of the last ones.", N),
        ("Cooled-Lava Belt", "waist", "plate", "s_bighaste", "It's still soft on the inside. Breathe out.", N),
        ("Brannok's Side of the Argument", "hands", "plate", "s_crit", "He started it.", N),
        ("Surtrek's Side of the Argument", "wrist", "plate", "s_hit", "He started it.", N),
        ("Helm of the Younger Brother", "head", "plate", "p_haste", "By about a minute. It's come up a good deal.", N),
        ("Surtrek's Burning Sword", "main_hand", "sword_1h", "s_crit", "He leaned on it for a thousand years, and pretended not to look over.", N),
        ("Chimney Cap", "off_hand", "shield", "t_health", "It's to keep things in.", N),
        ("Ring They Both Wanted", "ring", ACC, "s_crithit", "Their mother said that they could share it, and look what happened.", N),
        ("Two Halves of a Hot Stone", "trinket", ACC, "s_crit", "If you put them together then you can't get them apart again.",
         dot("on_weapon_swing", 14, 3, "hu_stone", "Hot Underfoot", 4, "fire", 0.95, "Your attacks have a 14% chance to leave the ground Hot Underfoot, dealing fire damage over 4 turns that grows with your power. Can't happen again for 3 turns.")),
    ],
    MAHAGAN: [
        ("Saddle-Blanket Cloak", "back", "cloth", "s_hit", "It's red, and it's got gold on the edges, and it smells very strongly of elephant.", N),
        ("Archer's Perch-Harness", "chest", "leather", "h_crit", "You can lean right out in it. He doesn't mind.", N),
        ("Kesara's Red Pauldrons", "shoulder", "plate", "s_crit", "She'd a different pair for each city. These were for the tenth.", N),
        ("Marching Greaves of the Ninth City", "feet", "plate", "s_hit", "They opened the gate, that time. They'd heard about the other eight.", N),
        ("Nose-Ring of Good Behavior", "neck", ACC, "t_def", "He'd never needed it. He'd put it on himself, in the mornings.", N),
        ("Kesara's Long Spear", "two_hand", "polearm", "s_big", "He'd put it a good way off, and you went and found it.", N),
        ("Gold Cap Off a Tusk", "main_hand", "mace_1h", "s_crit", "The other one's still on. He's rather proud of it.", N),
        ("Tower Shield of the Red Howdah", "off_hand", "shield", "t_dodge", "It was one side of it. The other sides are still up there.", N),
        ("Bag of Very Good Peanuts", "trinket", ACC, "t_pardo", "He's looking at you.",
         proc("on_damage_taken", 13, 5, "When you're struck, a 13% chance for somebody large to stand in the way: a ward absorbs 65% as much as the blow you just took, for 3 turns. Can't happen again for 5 turns.", shield_pct={"pct": 0.65, "name": "In the Way", "duration": 3})),
    ],
    SKAGRATH: [
        ("Ink-Blotted Leggings", "legs", "cloth", "c_haste", "You can see a butterfly in it, or your father.", N),
        ("Sucker-Marked Jerkin", "chest", "leather", "bear_crit", "They're all exactly round, and they go all the way up.", N),
        ("Rigger's Shoulders", "shoulder", "leather", "a_haste", "You hang on with those, when you've run out of hands.", N),
        ("Hull-Mender's Gauntlets", "hands", "mail", "m_crit", "There are eleven nails in the left one, and somebody's thumb-print in the tar.", N),
        ("Bilge-Walker's Sabatons", "feet", "plate", "t_dodge", "It was only up to the ankle when you'd put them on.", N),
        ("Beak of Skagrath", "main_hand", "axe_1h", "a_pen", "It opens nuts, and crabs, and ships.", N),
        ("Harpoon With an Arm Still On", "ranged", "gun", "a_crithaste", "It's not very clear who's got hold of whom.", N),
        ("Ring He Took Off the Cook", "ring", ACC, "a_hit", "He'd only wanted to see how it came off.", N),
        ("Eighth Arm, the Shy One", "trinket", ACC, "h_crit", "It holds on to your sleeve.",
         proc("on_crit", 14, 5, "Your critical strikes have a 14% chance for another arm to join in: a free attack at once. Can't happen again for 5 turns.", extra_attack=True)),
    ],
}


def build():
    raid_builder.loot("t2_hunts", "The Nine of Thunvald", BOSSES, LOOT, out_name="t2_hunts")


if __name__ == "__main__":
    build()
