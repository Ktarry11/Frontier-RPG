#!/usr/bin/env python3
"""The Three Nights' loot. Idempotent.

    PYTHONPATH=. python3 tools/build_three_nights_loot.py

The second raid of tier 2: eight bosses with sixteen to twenty pieces each at item level 86, and Himmelhval's at 89. Three drop a kill, the trash has fourteen epics of its own, and there are links that were never forged.

The same rules as Himmelhval's (tools/build_himmelhval_loot.py): two pieces of every kind of armor in every slot, one for the ones who hit things and one for the ones who don't, and nothing here has the same stats in the same slot as anything
there, so that a bracer from one raid's never only the other one's with a new name.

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
from tools.build_three_nights import AURVALD, BOSSES, CHAMPIONS, EYSTEIN, HALDAN, HER, MORKVIND, NIDGRIM, VIGMAR  # noqa: E402
from tools.build_underforge_loot import dot, hot, pct, proc  # noqa: E402

OUT = ROOT / "data/loot/raid_three_nights_loot.json"
ILVL, LAST = 86, 89
N, ACC = None, "accessory"

LOOT = {
    HALDAN: [
        ("Spark-Holed Sleeves", "wrist", "cloth", "c_crithaste", "There are forty little holes in them, and he could have told you what he was making for each one.", N),
        ("Forge Queen's Slippers", "feet", "cloth", "w_haste", "She'd come down to tell him that it was late. She'd stay, and hold the tongs.", N),
        ("Haldan's First Apron", "waist", "leather", "s_haste", "It goes round him once. By the end it wouldn't have gone round him at all.", N),
        ("Bellows-Boy's Boots", "feet", "leather", "a_haste", "You're up on one, and then you're up on the other one, and it's morning.", N),
        ("Scale-Brusher's Gloves", "hands", "mail", "a_hit", "You've got about four seconds before it's too hot to brush.", N),
        ("Belt of the Quenching Trough", "waist", "mail", "m_haste", "It hisses when you sit down.", N),
        ("Gauntlets of the Young King", "hands", "plate", "s_bighit", "They haven't got a mark on them. He made them for his wedding.", N),
        ("Anvil-Footed Greaves", "feet", "plate", "t_defblock", "He'd stand them by the door, and people would think that somebody was in.", N),
        ("Soot-Black Half Cape", "back", "cloth", "s_crit", "It was red. If you hit it with a stick then it's still red.", N),
        ("Thumbnail on a Chain", "neck", ACC, "s_big", "It's a very small dent in a piece of iron. He pressed it in himself, and he told nobody but his wife.", N),
        ("Ring From the Offcuts", "ring", ACC, "a_crit", "There was a bit left over from the first link, and he didn't like to waste it.", N),
        ("Number One Hammer", "main_hand", "mace_1h", "s_big", "He hung it up when he was done, and he never took it down again.", N),
        ("Long Tongs of Glodmark", "two_hand", "polearm", "s_crit", "You can hold on to something very hot with these, and stay a good way off from what you're doing.", N),
        ("Poker Left in Overnight", "main_hand", "sword_1h", "s_haste", "It's still glowing. It's been glowing for some time now.", N),
        ("Draftsman's Straight-Edge", "main_hand", "dagger", "s_hit", "It was all worked out on paper first. It looked very well on paper.", N),
        ("Bellows, Pocket Size", "trinket", ACC, "s_haste", "Two good puffs, and stand back.",
         dot("on_weapon_swing", 14, 3, "tn_bellows", "Fanned", 4, "fire", 0.95, "Your attacks have a 14% chance to leave the enemy Fanned, dealing fire damage over 4 turns that grows with your power. Can't happen again for 3 turns.")),
        ("Clinker From the First Night", "trinket", ACC, "c_fishadow", "Somebody swept the floor, and kept the one piece.",
         proc("on_crit", 16, 3, "Your critical strikes have a 16% chance to shed Sparks, striking up to 2 other enemies for 45% as much as fire damage. Can't happen again for 3 turns.", splash_damage={"pct": 0.45, "school": "fire", "max_targets": 2})),
    ],
    CHAMPIONS: [
        ("Eldrun's Ringed Sash", "waist", "cloth", "c_haste", "There's a copper ring for every storm that ever came when she called. There's a gap where one didn't.", N),
        ("Water-Carrier's Wraps", "hands", "cloth", "w_mp5", "Somebody's got to run out with the bucket, and run back again, and not look at anybody.", N),
        ("Shoulders of the Second Throw", "shoulder", "leather", "a_crithit", "Everybody ducks for the first one.", N),
        ("Lot-Drawer's Bracers", "wrist", "leather", "w_crit", "The short straw's still tucked in the left one.", N),
        ("Storm-Caller's Cuffs", "wrist", "mail", "c_haste", "Your arm hair never quite lies down again.", N),
        ("Skirmisher's Kilt", "legs", "mail", "a_hit", "Ingvild ran the length of the causeway in one like it, and threw at the end, and didn't stop.", N),
        ("Sunshield's Shoulder", "shoulder", "plate", "t_parry", "Torgeir only ever had the one. He kept the other side turned away.", N),
        ("Girdle of the Causeway", "waist", "plate", "s_crithit", "You can't go left, and you can't go right. It's a great help, he says, when you're deciding.", N),
        ("White-and-Gold Mantle", "back", "cloth", "a_pen", "She'd a clean one for every fight, and she'd generally give it to whoever lost.", N),
        ("Champion's Knuckle-Bone", "neck", ACC, "a_crit", "They'd throw it to see who went first. All six of the sides say \"Ingvild.\"", N),
        ("Ring of Turn and Turn About", "ring", ACC, "h_haste", "It's three thin rings, and they never stop going round.", N),
        ("Ingvild's Left-Hand Spear", "two_hand", "polearm", "a_bighaste", "Watch the right one, she says, and she's very helpful about it.", N),
        ("Three-Headed Quarrel", "main_hand", "mace_1h", "t_parry", "They don't agree about anything, except you.", N),
        ("Torgeir's Tower Shield", "off_hand", "shield", "t_block", "There's a sun on it, and there's somebody's lunch behind it.", N),
        ("Stormhand's Rod", "two_hand", "staff", "c_naarc", "You hold it up, and then you let go of it quickly.", N),
        ("Javelins, a Bundle", "ranged", "thrown", "a_haste", "She'd have thrown the bundle, if somebody hadn't been carrying it.", N),
        ("Storm-Tossed Tunic", "chest", "leather", "h_both", "The left side's still raining.", N),
        ("Bolt That Missed You", "main_hand", "fist_weapon", "a_bighaste", "She could have. You think about that.", N),
        ("Next, Please", "trinket", ACC, "a_bighaste", "It's a small brass bell. It doesn't matter who's winning.",
         proc("on_crit", 14, 5, "Your critical strikes have a 14% chance to ring for the Next one: a free attack at once. Can't happen again for 5 turns.", extra_attack=True)),
        ("Boss of the Sun", "trinket", ACC, "t_parry", "It came off the middle of the shield, and it's still warm from standing in front of people.",
         pct("on_avoid", 25, 4, "tn_sun_boss", "In Front", 3, {"armor_pct": 7}, "When you dodge or parry, a 25% chance to be In Front: 7% more armor and a ward that absorbs 6% of your health for 3 turns. Can't happen again for 4 turns.", absorb_pct_max_health=0.06)),
    ],
    EYSTEIN: [
        ("Hood of the High Table", "head", "cloth", "c_big", "It's very hard to see anybody's face, up at that end, and nobody minded.", N),
        ("Guest's Good Trousers", "legs", "cloth", "w_haste", "They've been let out twice, and that was before the pudding.", N),
        ("Cupbearer's Tunic", "chest", "leather", "c_crit", "You hear everything, if you're the one with the jug.", N),
        ("Gloves of the One Who Wouldn't", "hands", "leather", "s_pen", "He was handed the end of it, and he gave it back.", N),
        ("Oath-Night Coif", "head", "mail", "a_crithaste", "There's an \"I will\" stitched in the lining. It's been unpicked, and it's been sewn in again.", N),
        ("Sandals of the Long Table", "feet", "mail", "c_hit", "It takes a while to walk from one end of it to the other. You'd have time to think.", N),
        ("Kingsguard's Dress Plate", "chest", "plate", "t_hit", "You're meant to stand still in it. It works just as well if you don't.", N),
        ("Legguards of Getting Up Again", "legs", "plate", "p_big", "There's a worn place on both of the knees. Everybody in the hall had one that night.", N),
        ("High King's Ermine", "back", "cloth", "t_def", "It weighs more than he let on.", N),
        ("Seven-Pointed Clasp", "neck", ACC, "p_crit", "Six of the points were there for show.", N),
        ("Ring That Seventeen Kissed", "ring", ACC, "s_crit", "There were eighteen of them. One bent down, and thought about it, and stood up again.", N),
        ("Greatsword of Good Reasons", "two_hand", "sword_2h", "s_big", "There was a chain wound round the blade, so that nobody could say he hadn't thought it over.", N),
        ("Carver of the Oath Feast", "main_hand", "sword_1h", "a_big", "The pig was excellent. It's the only thing that anybody could bring themselves to talk about.", N),
        ("Scepter of the Reasonable Voice", "main_hand", "mace_1h", "c_big", "You'd be halfway home before it came to you what you'd agreed to.", N),
        ("The King's Own Speech", "off_hand", "tome", "w_haste", "\"It's for the children,\" it starts, and he's crossed out the next line four times.", N),
        ("Halberd of the Near Door", "two_hand", "polearm", "s_bighaste", "He was only told that nobody was to leave.", N),
        ("Libram of the Short Oath", "ranged", "libram", "p_crit", "It's got one page in it, and that's got three words on it.",
         pct("on_weapon_swing", 13, 5, "tn_short_oath", "Your Word on It", 3, {"damage_dealt_pct": 5, "healing_done_pct": 5}, "Your attacks have a 13% chance to give Your Word on It: 5% more damage and healing for 3 turns. Can't happen again for 5 turns.")),
        ("End of the Chain He Offered", "trinket", ACC, "t_health", "Somebody has to have it. It's lighter than it was.",
         proc("on_damage_taken", 13, 5, "When you're struck, a 13% chance to Carry It: a ward absorbs 70% as much as the blow you just took, for 3 turns. Can't happen again for 5 turns.", shield_pct={"pct": 0.70, "name": "Carried", "duration": 3})),
        ("Half a Toast", "trinket", ACC, "h_both", "\"To all of us,\" he said, and he lifted it, and he couldn't get any further.",
         pct("on_damage_or_heal_cast", 13, 5, "tn_half_toast", "To All of Us", 3, {"damage_dealt_pct": 6, "healing_done_pct": 6}, "Your damaging and healing spells have a 13% chance to finish the toast, To All of Us: 6% more damage and healing for 3 turns. Can't happen again for 5 turns.")),
    ],
    NIDGRIM: [
        ("Shawl From Number Nine", "shoulder", "cloth", "c_shfr", "It was on the back of a chair. The chair's still in there.", N),
        ("Bed Socks of the Missing House", "feet", "cloth", "m_crit", "They're warm. You try not to think about why they're warm.", N),
        ("Roof-Runner's Leggings", "legs", "leather", "a_hit", "Never stop on a ridge, and never look at what's landing on the next one.", N),
        ("Whelp-Bitten Wraps", "hands", "leather", "c_haste", "It got your whole arm in, and it had no plan at all after that.", N),
        ("Gutter-Climber's Bracers", "wrist", "mail", "a_pen", "There's a good deal of moss in them, and a bird's nest, and nobody in it.", N),
        ("House-Eater's Hide", "chest", "mail", "c_crithaste", "You can see a window in it, when the light's behind you.", N),
        ("Swallowed Doorman's Gauntlets", "hands", "plate", "t_pardo", "He'd stood at that door for thirty years, and he wasn't going to leave it now.", N),
        ("Boots From the Bottom Stair", "feet", "plate", "m_crit", "They were side by side, very neat, right where somebody'd left them.", N),
        ("Dark With Teeth In", "back", "cloth", "c_shfr", "Fold it up with the teeth on the inside.", N),
        ("Door Key, Slightly Chewed", "neck", ACC, "a_crithit", "It still fits. You'd only have to find the door.", N),
        ("Napkin Ring of the Lost Tea", "ring", ACC, "w_mp5", "The table was laid for five.", N),
        ("Rafter-Tooth", "two_hand", "axe_2h", "s_pen", "It's got nails in it. They were there already.", N),
        ("Wing-Claw of Nidgrim", "main_hand", "fist_weapon", "a_big", "It'll take the slates off, one at a time, if you've got the evening.", N),
        ("Fire-Iron of Number Nine", "main_hand", "axe_1h", "s_haste", "That's what got you out.", N),
        ("Chimney-Brush Bow", "ranged", "bow", "a_crithaste", "It's strung with a washing line.", N),
        ("Lump of Cold Smoke", "ranged", "wand", "c_fishadow", "You cough, and something on the far side of the street falls over.", N),
        ("Idol of the Cat Who Got Out", "ranged", "idol", "bear_crit", "She was sitting on the wall when you came along, washing.",
         pct("on_damage_taken", 15, 5, "tn_cat", "Eight More", 3, {"armor_pct": 7}, "When you're struck, a 15% chance to have Eight More: 7% more armor and a ward that absorbs 7% of your health for 3 turns. Can't happen again for 5 turns.", absorb_pct_max_health=0.07)),
        ("Banister Off the Swallowed Stair", "trinket", ACC, "s_crithit", "You came out with it in your hand, and nobody's liked to ask for it back.",
         pct("on_weapon_swing", 14, 5, "tn_banister", "Way Out", 3, {"armor_penetration_pct": 6}, "Your attacks have a 14% chance to find the Way Out: they ignore 6% more armor for 3 turns. Can't happen again for 5 turns.")),
        ("Teacup, Unbroken", "trinket", ACC, "w_haste", "It went all the way down, and it came all the way up again.",
         proc("on_heal_cast", 14, 4, "Your heals have a 14% chance to Pour for everybody, healing up to 2 other allies for 42% as much. Can't happen again for 4 turns.", splash_heal={"pct": 0.42, "max_targets": 2})),
    ],
    AURVALD: [
        ("Coat of the Whole Round", "chest", "cloth", "m_haste", "There's a pocket for the oil, and one for the matches, and one for the list of who's scared.", N),
        ("Robe With No Face Over It", "chest", "cloth", "c_nafi", "It fits everybody. He'd rather hoped that it wouldn't.", N),
        ("Wick-Trimmer's Mitts", "hands", "cloth", "c_nafi", "It'll go on smoking for a bit. You get used to that.", N),
        ("Hood of the Unlit Street", "head", "leather", "a_crithit", "It's only dark if you mind.", N),
        ("Jerkin of the Last Round", "chest", "leather", "w_big", "He'd do the street twice, in case one had gone out behind him.", N),
        ("Lampblack Leggings", "legs", "mail", "c_nafi", "Don't sit down on anybody's good chair.", N),
        ("Epaulets of the Four Lamps", "shoulder", "mail", "m_crit", "Two are on the left, and two are on the right, and somebody has to keep them all going.", N),
        ("Faceless Visor", "head", "plate", "t_dodge", "You can see out of it. There's only a light, if they look in.", N),
        ("Lantern-Bearer's Girdle", "waist", "plate", "t_def", "It's got four hooks on it, and it's heavier when they're empty.", N),
        ("Moth-Eaten Royal Purple", "back", "cloth", "m_mp5", "They can't be blamed. He was the only thing lit for miles.", N),
        ("Flame Under Glass", "neck", ACC, "w_mp5", "It bends toward whoever's coldest.", N),
        ("Ring of Every Window", "ring", ACC, "c_crit", "He swore on it. You can still read some of the names of the streets.", N),
        ("Lantern King's Crook", "two_hand", "staff", "m_mp5", "You can reach the highest one there is with it, if you go up on your toes.", N),
        ("Lamp-Post, Uprooted", "two_hand", "mace_2h", "s_bighaste", "It came up with a good bit of the road on.", N),
        ("Snuffer of the Fifth Lamp", "main_hand", "mace_1h", "c_crit", "There were only four. That's what he'd say, if you asked him.", N),
        ("Lamplight Dirk", "main_hand", "dagger", "m_crit", "It's no good at all for stabbing. It's very good for finding the place.", N),
        ("Totem of the Little Green Light", "ranged", "totem", "h_both", "Leave it on the landing, where they can see it from the bed.",
         pct("on_damage_or_heal_cast", 13, 5, "tn_green_light", "On the Landing", 3, {"damage_dealt_pct": 5, "healing_done_pct": 6}, "Your damaging and healing spells have a 13% chance to put a light On the Landing: 5% more damage and 6% more healing for 3 turns. Can't happen again for 5 turns.")),
        ("Drop of Very Old Oil", "trinket", ACC, "m_crit", "It's enough for one more night, if you turn it right down.",
         hot("on_heal_cast", 15, 3, "tn_old_oil", "Turned Right Down", 4, 2.2, "Your heals have a 15% chance to leave a light on the ally, Turned Right Down, healing them again over 4 turns, growing with your healing power. Can't happen again for 3 turns.")),
        ("Spot in Front of Your Eyes", "trinket", ACC, "c_bighaste", "Look away. No, it's come with you.",
         dot("on_damage_cast", 14, 3, "tn_spot", "Burned In", 4, "holy", 2.6, "Your damaging spells have a 14% chance to be Burned In, dealing holy damage over 4 turns that grows with your spell power. Can't happen again for 3 turns.")),
    ],
    MORKVIND: [
        ("Cowl of the Bad Hour", "head", "cloth", "c_fishadow", "It's always ten past three in there.", N),
        ("Nightshirt of the One Who Slept", "legs", "cloth", "c_crit", "There was a whole street of them awake, and he turned over.", N),
        ("Night-Watch Leggings", "legs", "leather", "h_crit", "If you say \"All's well\" often enough, it's sometimes true.", N),
        ("Antlered Hood", "head", "leather", "bear", "Mind the lintel.", N),
        ("Moor-Walker's Boots", "feet", "leather", "c_spirit", "The ground's quite solid, wherever you've just been.", N),
        ("Shoulders of the Fourth Shape", "shoulder", "mail", "a_crit", "That was the real one. You'd have sworn that it was the second.", N),
        ("Grips of the Steady Hand", "hands", "mail", "m_holy", "Yours were shaking as well. You only did it anyway.", N),
        ("Night Lord's Legplates", "legs", "plate", "s_crit", "They don't make any noise, and it's a good deal worse than if they did.", N),
        ("Bracers of the Shut Door", "wrist", "plate", "t_block", "There were eleven of you leaning on it, and it held.", N),
        ("Moonless Cloak", "back", "cloth", "a_haste", "Nobody can tell you where the edge of it is.", N),
        ("Eclipse on a Cord", "neck", ACC, "c_shfr", "You can look at it for as long as you like. That's what's wrong with it.", N),
        ("Ring of the Held Breath", "ring", ACC, "a_haste", "You put it on, and you count to ten, and you're still there.", N),
        ("Second Ring of the Held Breath", "ring", ACC, "t_dodge", "This one's for if you get to ten, and so is he.", N),
        ("Reaper of the Street", "two_hand", "polearm", "s_ap", "It never got the last house.", N),
        ("Sickle-Moon", "main_hand", "axe_1h", "a_crit", "It's very thin, and it'll be gone by morning.", N),
        ("Bad Dream's Point", "main_hand", "dagger", "c_fishadow", "You know that you're asleep, and it doesn't help.", N),
        ("Crossbow for the Landing", "ranged", "crossbow", "a_penhaste", "It's pointed at the top of the stairs. It's been pointed there since dark.", N),
        ("Book of What It Was Really", "off_hand", "tome", "c_crit", "A coat. A branch. The cat. Then there's a page that somebody's torn out.", N),
        ("Night-Light", "trinket", ACC, "h_mana", "It's shaped like a duck.",
         proc("on_damage_cast", 13, 4, "Your damaging spells have a 13% chance to leave the Night-Light on, returning 5% of your mana. Can't happen again for 4 turns.", grant_resource={"resource": "mana", "pct_max": 0.05})),
        ("Shadow With Nobody in It", "trinket", ACC, "a_pen", "It does what you do, and it's a little bit behind.",
         proc("on_weapon_swing", 14, 4, "Your attacks have a 14% chance for the Shadow to do it as well, striking up to 2 other enemies for 45% as much as shadow damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.45, "school": "shadow", "max_targets": 2})),
    ],
    VIGMAR: [
        ("Mourner's Mantle", "shoulder", "cloth", "w_big", "There was meant to be somebody else to wear it.", N),
        ("Wristwraps of the Last Roll Call", "wrist", "cloth", "m_mp5", "He'd read out all of the names, and he'd wait after each one.", N),
        ("Old Campaigner's Vest", "chest", "leather", "a_pen", "It's more patch than vest. The patches have got patches.", N),
        ("Belt With One Hole Left", "waist", "leather", "m_mp5", "There'd been less to eat every year.", N),
        ("Spaulders of the Old Wall", "shoulder", "leather", "bear_crit", "It only had to hold until everybody was over the bridge.", N),
        ("Sergeant's Hauberk", "chest", "mail", "a_crit", "He never did get promoted. He'd have had to stop shouting.", N),
        ("Girdle of Rope and Wire", "waist", "mail", "a_ap", "That's the last of the rope, and that's the last of the wire.", N),
        ("Marching Boots, Resoled", "feet", "mail", "h_crit", "They've been twice round a country that isn't there now.", N),
        ("Breastplate of the One Who's Left", "chest", "plate", "s_pen", "There are five arrows in it, and he'd stopped noticing at two.", N),
        ("Helm of the Rear Guard", "head", "plate", "t_health", "You don't get to see how it ends, but you can hear them getting away.", N),
        ("Vigmar's Unbuckled Bracers", "wrist", "plate", "m_holy", "He took these off first. He said that he'd not be needing them for sitting down.", N),
        ("Campaign Blanket", "back", "cloth", "a_big", "He'd want you to have it. It gets cold, with nothing round you but sky.", N),
        ("String of Eighteen Tokens", "neck", ACC, "t_defblock", "There's one for each. He'd carried them all this way to give to somebody.", N),
        ("Vigmar's Wedding Ring", "ring", ACC, "s_hastecrit", "It won't go over your knuckle. It wouldn't go over his, either.", N),
        ("Axe, Both Hands", "two_hand", "axe_2h", "s_big", "There's a chip out of it, and he could tell you about that for an hour.", N),
        ("Sixty Years on One Arm", "off_hand", "shield", "t_pardo", "It's in two halves, and somebody's wired them together. It might have been you.", N),
        ("Drill Sergeant's Stick", "main_hand", "mace_1h", "s_pen", "He'd only ever to point it.", N),
        ("Last Knife in the Drawer", "main_hand", "dagger", "a_pen", "It's for bread, and for everything else.", N),
        ("Fist of the Bare Hands", "main_hand", "fist_weapon", "s_hastecrit", "It's a strip of cloth with some dirt in it. He put it on last.", N),
        ("Up Again", "trinket", ACC, "t_def", "It's a coin, and it lands on its edge.",
         pct("on_damage_taken", 14, 6, "tn_up_again", "On One Knee", 3, {"armor_pct": 8, "damage_dealt_pct": 6}, "When you're struck, a 14% chance to get up On One Knee: 8% more armor, 6% more damage and a ward that absorbs 7% of your health for 3 turns. Can't happen again for 6 turns.", absorb_pct_max_health=0.07)),
        ("Chip Out of the Axe", "trinket", ACC, "s_bighit", "He went back for it. It took him a day, and he was very pleased.",
         pct("on_crit", 20, 1, "tn_chip", "One More Notch", 5, {"damage_dealt_pct": 2}, "Your critical strikes have a 20% chance to cut One More Notch: 2% more damage for 5 turns, stacking up to 5 times. Can't happen again for 1 turn.", max_stacks=5)),
    ],
    HER: [
        ("Mantle of the Whole Sky", "shoulder", "cloth", "c_bighaste", "There's room in it for all of her, with nothing in the way.", N),
        ("Leggings of the Low Note", "legs", "cloth", "w_big", "You don't hear that one. You find that you've sat down.", N),
        ("Crown of the Second Verse", "head", "cloth", "w_big", "Nobody'd ever got as far as the second verse with her.", N),
        ("Gloves That Let the Rope Go", "hands", "leather", "a_big", "It's the easiest thing in the world. It took them eight hundred years.", N),
        ("Hood of the Open North", "head", "leather", "w_big", "You keep it up, and you keep looking.", N),
        ("Leggings of the Broken Chain", "legs", "mail", "a_big", "The links go all the way down. None of them are joined to the next one.", N),
        ("Chestguard of the Third Note", "chest", "mail", "c_big", "It's gold, and it's the one that wants the most company.", N),
        ("Pauldrons of the Snapped Shackle", "shoulder", "plate", "s_big", "They were round something, once, that never did any harm.", N),
        ("Helm of the Stopped Song", "head", "plate", "m_crit", "It's quiet in there, and it's a good quiet.", N),
        ("Wing-Shadow", "back", "cloth", "s_big", "It went over you, and it went over the hill, and it took a while.", N),
        ("Blue, Gold, Green", "neck", ACC, "c_bighaste", "It isn't the right order. It's how a small one would do it.", N),
        ("Ring of the Last Lightning", "ring", ACC, "a_big", "It ran out of things to be angry with.", N),
        ("Ring of Coming Home Every Spring", "ring", ACC, "w_big", "She'd called, and she'd waited, and she'd gone away again. She always came back to ask.", N),
        ("Himmelhval's Unmaking", "two_hand", "sword_2h", "s_bighaste", "Somebody cut it out of the link that broke. It's got a flaw in it about the size of a thumbnail.", N),
        ("Song-Bent Bow", "ranged", "bow", "a_bighaste", "Nobody bent it. It was only near her at the time.", N),
        ("Staff of the Answer", "two_hand", "staff", "c_bighaste", "You hum, and you hold it up, and right down at the bottom of the sky something hums back.", N),
        ("Edge of the Last of the Ground", "main_hand", "sword_1h", "c_big", "There's a bit of grass on it still.", N),
        ("Tuning Hammer", "main_hand", "mace_1h", "m_holy", "Tap it once, and everybody in the room takes a breath at the same time.", N),
        ("Shell That She Sang In", "off_hand", "shield", "m_crit", "Put it up to your ear. There's nobody shouting in it.", N),
        ("Three Notes, Sung Back", "trinket", ACC, "w_big", "You got them all, and she stopped to listen.",
         pct("on_heal_cast", 13, 5, "tn_sung_back", "Sung Back", 3, {"healing_done_pct": 9}, "Your heals have a 13% chance to be Sung Back to you: 9% more healing for 3 turns. Can't happen again for 5 turns.")),
        ("Storm With Its Eyes Shut", "trinket", ACC, "c_crit", "It goes right on over, and it doesn't know that you're there.",
         proc("on_damage_cast", 13, 4, "Your damaging spells have a 13% chance to bring the Storm over, striking up to 3 other enemies for 48% as much as nature damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.48, "school": "nature", "max_targets": 3})),
        ("A Light Down at the Bottom", "trinket", ACC, "s_big", "You'd miss it, if you weren't looking. It's trying ever so hard.",
         pct("on_weapon_swing", 13, 5, "tn_small_light", "Not on Your Own", 3, {"damage_dealt_pct": 7}, "Your attacks have a 13% chance to show you that you're Not on Your Own: 7% more damage and a ward that absorbs 5% of your health for 3 turns. Can't happen again for 5 turns.", absorb_pct_max_health=0.05)),
    ],
}
TRASH = [
    ("Prentice's Singed Collar", "neck", ACC, "s_haste", "He's got an eyebrow left. He's very proud of it.", N),
    ("Hauler's Rope Belt", "waist", "cloth", "w_crit", "If everybody pulls, then it's hardly any work at all.", N),
    ("Somebody Else's Invitation", "off_hand", "tome", "c_haste", "It's got your name on it now. Look, it's hardly smudged.", N),
    ("Second's Bench Cushion", "back", "cloth", "c_hit", "She sat on it for eleven years, and she got up once.", N),
    ("Kingsguard's Parade Gloves", "hands", "plate", "s_crithit", "They squeak, if you make a fist.", N),
    ("Hound-Bitten Gaiters", "feet", "leather", "a_crithaste", "It let go in the end. There were tooth marks in the good part of the leather.", N),
    ("Wick in a Twist of Paper", "ring", ACC, "m_haste", "It's just the wick. You'd have to bring your own lamp.", N),
    ("Neighbor's Kitchen Poker", "main_hand", "sword_1h", "s_hit", "He gave it to you afterward. He said that he was ever so sorry.", N),
    ("Whelp's First House", "trinket", ACC, "a_crit", "It's a dovecote. It was a very small whelp.",
     proc("on_weapon_swing", 13, 4, "Your attacks have a 13% chance to take a Mouthful, healing you for 35% of the damage they deal. Can't happen again for 4 turns.", leech_pct=0.35)),
    ("Coat From Under the Stairs", "chest", "cloth", "c_crit", "You checked the sleeves, and then you checked them again.", N),
    ("Doorpost With the Heights On", "two_hand", "mace_2h", "s_hit", "The last mark's about as high as your knee.", N),
    ("Jar of Static", "wrist", "leather", "a_haste", "You put your arm in, and it stayed on.", N),
    ("Harpooner's Empty Quiver", "waist", "mail", "a_crit", "He's still reaching over his shoulder for the next one.", N),
    ("Echo, Bottled", "ranged", "wand", "c_haste", "You say \"Hello?\" and it says it first.", N),
]
MATERIAL = {"item_id": "unforged_link", "name": "Link That Was Never Forged", "rarity": "rare", "sell_price": 2200, "icon_id": "unforged_link",
            "description": "On one night they made it, and on another they didn't. It hasn't decided. It's hot on the side that you're not touching."}


def build():
    from tools.build_himmelhval_loot import LOOT as OTHER, TRASH as OTHER_T
    ta, tw = GZ._templates()
    out = {"_notes": "The Three Nights (tools/build_three_nights_loot.py). Three a boss from its own sixteen or more, at item level 86, and Himmelhval's are 89."}
    for b in BOSSES:
        out[b] = [_make(r, ta, tw, LAST if b == HER else ILVL) for r in LOOT[b]]
    out["_trash_epics"] = [_make(r, ta, tw, ILVL) for r in TRASH]
    out["_material"] = MATERIAL
    rows = [r for rs in LOOT.values() for r in rs] + TRASH
    names = [r[0] for r in rows]
    twice = {n for n in names if names.count(n) > 1}
    seen, same = {(r[1], r[2], r[3]): r[0] for rs in OTHER.values() for r in rs}, []
    seen.update({(r[1], r[2], r[3]): r[0] for r in OTHER_T})
    for r in rows:
        k = (r[1], r[2], r[3])
        if k in seen:
            same.append(f"{r[0]} and {seen[k]} ({r[2]} {r[1]} {r[3]})")
        seen[k] = r[0]
    if twice or same:
        raise SystemExit(f"named twice: {twice}; the same line in the same slot:\n  " + "\n  ".join(same))
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"The Three Nights loot: {len(names)} items written")


if __name__ == "__main__":
    build()
