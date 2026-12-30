#!/usr/bin/env python3
"""What the Eighteen Thrones drops. Idempotent.

    PYTHONPATH=. python3 tools/build_eighteen_thrones_loot.py

Nine pieces from each of the twelve kings at item level 89, and the Oath's fourteen at 92. The writing out is tools/raid_builder.loot's, and it sees to it that no two pieces here have the same stats in the same slot. (It's the first raid at 89, so
nothing before it can be the same.)

A row is (name, slot, what it's made of or the kind of weapon, a stat line from tools/build_fallen_bluff_loot.LINES, flavor, proc).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import raid_builder  # noqa: E402
from tools.build_eighteen_thrones import ARNBJORN, AURVALD, BOSSES, EIRVIND, HALDAN, HRODGAR, NOBODY, OATH, ROALD, SIGVAT, SVERKER, THORKEL, VARDULF, VEMUND  # noqa: E402
from tools.build_underforge_loot import dot, hot, pct, proc  # noqa: E402

N, ACC = None, "accessory"
MATERIAL = {"item_id": "crown_gold", "name": "Gold From Eighteen Crowns", "rarity": "rare", "sell_price": 2600, "icon_id": "crown_gold", "description": "There's a dent in it, from the inside. It's a good deal lighter than it was."}
LOOT = {
    VEMUND: [
        ("Collar of Every Name", "shoulder", "cloth", "c_crit", "They're all in there, in very small letters. Yours is by the left ear.", N),
        ("Marble-Dust Slippers", "feet", "cloth", "w_haste", "You leave a white footprint. It takes a while to wear off.", N),
        ("Doorman's Gloves", "hands", "leather", "a_crit", "He'd open it for anybody. He'd only want to know who.", N),
        ("Plinth-Worn Greaves", "feet", "plate", "t_def", "They've stood in the one place for a very long time, and they're used to it.", N),
        ("Breastplate of the Third Statue on the Left", "chest", "plate", "s_crit", "He's still up there. He's a good deal colder.", N),
        ("Vemund's Long Spear", "two_hand", "polearm", "s_crithit", "It's marble as far as the end, and then it isn't.", N),
        ("Chisel He Was Finished With", "main_hand", "dagger", "a_pen", "There's always one more bit that wants doing.", N),
        ("Signet of You There", "ring", ACC, "m_crit", "It hasn't got a name on. He'd be mortified.", N),
        ("Name on a Folded Paper", "trinket", ACC, "m_crit", "HALLGRIM, HAS A BAD EAR, it says.",
         pct("on_heal_cast", 14, 5, "et_name", "Remembered", 4, {"armor_pct": 10}, "Your heals have a 14% chance to leave the ally Remembered: 10% more armor and a ward that absorbs 8% of their health for 4 turns. Can't happen again for 5 turns.", on_healed=True, absorb_pct_max_health=0.08)),
    ],
    SIGVAT: [
        ("Oilskin of the Open Harbor", "chest", "leather", "a_hit", "There's room in it for two. There'd have to be.", N),
        ("Tide-Line Leggings", "legs", "cloth", "c_frarc", "They're wet up to there. They're always wet up to there.", N),
        ("Harbor King's Coif", "head", "mail", "m_crit", "You can hear a bell in it, if you turn your head.", N),
        ("Belt With a Boathook On", "waist", "plate", "s_hit", "It's for bringing people in.", N),
        ("Boots Full of Sea", "feet", "mail", "a_crithaste", "You've tipped them out twice.", N),
        ("Sigvat's Anchor, the Small One", "two_hand", "mace_2h", "s_big", "He'd use this one for dinghies.", N),
        ("Oar That Was Laid Down", "two_hand", "staff", "w_mp5", "She'd set it on the quay, very carefully, so as not to scratch anything.", N),
        ("Lifeline", "neck", ACC, "t_health", "It's tied on at your end. That's all that you can do about it.", N),
        ("Bottle of the Last High Water", "trinket", ACC, "c_frarc", "It goes up and down.",
         proc("on_damage_cast", 14, 4, "Your damaging spells have a 14% chance to bring the Tide in, striking up to 3 other enemies for 45% as much as frost damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.45, "school": "frost", "max_targets": 3})),
    ],
    SVERKER: [
        ("Handkerchief of State", "back", "cloth", "w_mp5", "It's four yards across, and it's never been dry.", N),
        ("Weeping King's Mantle", "shoulder", "cloth", "m_mp5", "It fits you better if you've had a bad week.", N),
        ("Slippers for a Wet Floor", "feet", "leather", "h_mana", "They squeak. It's quite cheering.", N),
        ("Rain-Rung Gauntlets", "hands", "plate", "m_crit", "It sounds lovely on them, at night.", N),
        ("Downpipe Bracers", "wrist", "mail", "m_haste", "It goes in at the elbow, and it comes out over your fingers.", N),
        ("Sverker's Curved Sword", "main_hand", "sword_1h", "s_haste", "There's a groove down the middle, for the water.", N),
        ("Cup for Somebody Else's Tears", "off_hand", "tome", "m_mp5", "It's got a lid on, and it's got a name on the lid, and it isn't his.", N),
        ("Libram of There, There", "ranged", "libram", "m_haste", "It's only got the one word in it. It's got it twice.",
         proc("on_heal_cast", 14, 4, "Your heals have a 14% chance to be shared, returning 5% of your mana. Can't happen again for 4 turns.", grant_resource={"resource": "mana", "pct_max": 0.05})),
        ("Good Cry, Bottled", "trinket", ACC, "w_pure", "You'll feel ever so much better.",
         hot("on_heal_cast", 15, 3, "et_cry_hot", "All Out Now", 4, 2.4, "Your heals have a 15% chance to get it All Out Now, healing them again over 4 turns, growing with your healing power. Can't happen again for 3 turns.")),
    ],
    ARNBJORN: [
        ("Moss Robe of the Mire King", "chest", "cloth", "w_crit", "It's still growing. You've got a small fern under the arm.", N),
        ("Bog-Oak Pauldrons", "shoulder", "leather", "bear", "They're six thousand years old, and they're a bit damp.", N),
        ("Sunk-to-Here Leggings", "legs", "mail", "h_both", "There's a line on them, and it says HERE.", N),
        ("Marsh-Light Helm", "head", "leather", "h_crit", "Something in the front of it keeps on suggesting a short cut.", N),
        ("Waders of the Last One Out", "feet", "plate", "t_dodge", "He'd held the gate for everybody else.", N),
        ("Arnbjorn's Crook", "two_hand", "staff", "c_nafi", "It'd fetch back a sheep. It'd never fetch back a person. He'd not have used it for that.", N),
        ("Fever-Bright Knife", "main_hand", "dagger", "c_crit", "You feel quite well. You feel *extremely* well.", N),
        ("Gate Ring With No Gate On", "ring", ACC, "h_haste", "You can go, if you want to.", N),
        ("Kind Light in a Jar", "trinket", ACC, "h_both", "It goes round you once, before bed, to check.",
         proc("on_crit", 14, 5, "Your critical strikes have a 14% chance to have the Kind Light come out, giving back 5% of your mana. Can't happen again for 5 turns.", grant_resource={"resource": "mana", "pct_max": 0.05})),
    ],
    ROALD: [
        ("Straw Coat of the Bread Country", "chest", "leather", "a_haste", "It rustles, and it's the warmest thing that you've ever had on.", N),
        ("Napkin of the King's Own Table", "waist", "cloth", "c_haste", "You tuck it in at the front.", N),
        ("Helping Hands", "hands", "cloth", "w_big", "They keep on passing things to people.", N),
        ("Threshing-Floor Sabatons", "feet", "plate", "s_haste", "You could dance in them, if there was a barn.", N),
        ("Reaping-Belt of the Long Row", "waist", "leather", "s_big", "You could swing something from that, and never feel it.", N),
        ("Barn-Door Legguards", "legs", "plate", "t_block", "There's a cat asleep behind the left one.", N),
        ("Roald's Flail", "main_hand", "mace_1h", "s_big", "He'd hung it up. He'd only got it down for you.", N),
        ("Lid of the Big Pot", "off_hand", "shield", "t_defblock", "It keeps things in, and it keeps things out.", N),
        ("Ring Baked in a Loaf", "ring", ACC, "s_big", "You get a wish for that. And a dentist.", N),
        ("Another Helping, Wrapped", "trinket", ACC, "s_haste", "You can have it on the way home.",
         pct("on_weapon_swing", 13, 5, "et_plate_t", "Second Helping", 3, {"damage_dealt_pct": 7}, "Your attacks have a 13% chance to be worth a Second Helping: 7% more damage for 3 turns. Can't happen again for 5 turns.")),
    ],
    EIRVIND: [
        ("Cloak of Every Month", "back", "cloth", "a_haste", "It's April by the collar, and by the hem you'd want a scarf.", N),
        ("Wreath of the Turning Year", "head", "leather", "c_big", "It's in bud on the one side.", N),
        ("Hartsblood Hood", "head", "leather", "a_crithaste", "There are two holes in the top. You don't need them yet.", N),
        ("Leaf-Fall Leggings", "legs", "leather", "a_big", "They come down every autumn. Wear something under.", N),
        ("Shoulders of the Quiet Wood", "shoulder", "mail", "a_crit", "Nothing's called out since you put them on.", N),
        ("Bark-Hard Grips", "hands", "mail", "h_crit", "If you count the rings on the left one, it's older than the king.", N),
        ("Eirvind's Bow, Unstrung", "ranged", "bow", "a_crit", "You've put a string on it. It's thinking about whether to let you.", N),
        ("Antler, Shed", "main_hand", "axe_1h", "a_haste", "He'd left it by a tree, so that somebody could use it.", N),
        ("Nail Out of the Feast Tree", "neck", ACC, "a_big", "They pulled four hundred of those. It's stopped creaking.", N),
        ("Whistle for Something a Long Way Off", "trinket", ACC, "a_hit", "It's got up.",
         proc("on_weapon_swing", 13, 5, "Your attacks have a 13% chance for something out of the wood to have a go as well: a free attack at once. Can't happen again for 5 turns.", extra_attack=True)),
    ],
    HRODGAR: [
        ("Stormcrown Hauberk", "chest", "mail", "a_penhaste", "Don't touch the doorknob.", N),
        ("Storm-Rider's Jerkin", "chest", "leather", "c_crithaste", "There's a scorch on it the shape of a tree.", N),
        ("Lightning-Struck Leggings", "legs", "mail", "c_naarc", "Nine times. She never minded, after the sixth.", N),
        ("Static Wraps", "wrist", "cloth", "c_naarc", "Every cat in Tordenvik's following you.", N),
        ("Helm With the Weather In", "head", "plate", "s_crithit", "It's brightening up by the left ear.", N),
        ("Hrodgar's Other Gauntlets", "hands", "plate", "s_pen", "There wasn't anybody in them. Then there was, and it was you.", N),
        ("Bolt That Came for Somebody Else", "two_hand", "axe_2h", "s_hastecrit", "He'd got in the way.", N),
        ("Knuckles of the Near Miss", "main_hand", "fist_weapon", "a_crithit", "You can smell burning. It's all right, it's you.", N),
        ("Totem of the Count to Three", "ranged", "totem", "c_nafi", "One. Two.",
         proc("on_damage_cast", 14, 4, "Your damaging spells have a 14% chance to be heard a moment later, striking up to 2 other enemies for 50% as much as nature damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.5, "school": "nature", "max_targets": 2})),
        ("Nine Pins on a Card", "trinket", ACC, "c_naarc", "They're Sigga's. She said that you'd earned the lend of them.",
         pct("on_damage_cast", 13, 5, "et_pins", "Struck, and Didn't Mind", 3, {"damage_dealt_pct": 8}, "Your damaging spells have a 13% chance to leave you Struck, and Didn't Mind: 8% more damage for 3 turns. Can't happen again for 5 turns.")),
    ],
    THORKEL: [
        ("Snow King's Furs", "back", "cloth", "t_def", "There's somebody's footprint on the hem. They were right behind him.", N),
        ("Boots That Wait for You", "feet", "cloth", "c_shfr", "They won't go any faster than the slowest one of you.", N),
        ("Frostbitten Spaulders", "shoulder", "plate", "t_parry", "You can't feel them. That's how you know that they're working.", N),
        ("Rope Belt of the Column", "waist", "mail", "h_haste", "There's a loop on the back for whoever's next.", N),
        ("Ring-Walker's Legguards", "legs", "plate", "s_crithit", "They've been round in a circle for six hundred years. They go beautifully round corners.", N),
        ("Thorkel's Winter Sword", "two_hand", "sword_2h", "s_big", "It's as long as a boat, and it's about as easy to turn.", N),
        ("Icicle Off the King's Beard", "ranged", "wand", "c_shfr", "It ought to have melted by now.", N),
        ("Coal in a Cup", "ring", ACC, "t_def", "It's come all the way from Nordglim, and it's still lit.", N),
        ("Lantern for Whoever's Last", "trinket", ACC, "t_health", "He'd hold it up, every so often, and look back.",
         proc("on_damage_taken", 13, 5, "When you're struck, a 13% chance that nobody's left behind: a ward absorbs 70% as much as the blow you just took, for 3 turns. Can't happen again for 5 turns.", shield_pct={"pct": 0.7, "name": "Nobody Left Behind", "duration": 3})),
    ],
    HALDAN: [
        ("Emberhand Apron", "chest", "plate", "p_big", "There's a small, scorched handprint on the front of it, about knee-high.", N),
        ("Scorched Work Shirt", "chest", "cloth", "c_fishadow", "It's more hole than shirt. It's his good one.", N),
        ("Tong-Marked Bracers", "wrist", "plate", "s_crithit", "He'd grabbed hold of the wrong thing.", N),
        ("Smith-King's Burned Gloves", "hands", "leather", "a_pen", "He's got small, clever hands. You've had to let these out.", N),
        ("Hammerman's Hide", "chest", "leather", "s_crithit", "It's seen a good many hammers.", N),
        ("Bellows-Boy's Breeches", "legs", "leather", "bear_crit", "They puff.", N),
        ("Hammer You Took Off Him", "main_hand", "mace_1h", "s_hit", "He looked as if he'd like it back, and he looked as if he wouldn't.", N),
        ("Haldan's Anvil Hammer", "two_hand", "mace_2h", "p_big", "It rings for a long time after you've stopped.", N),
        ("Thumbnail of a Flaw", "neck", ACC, "s_pen", "He'd left them a way in. It's only very small.", N),
        ("Link Number One, a Rubbing", "trinket", ACC, "s_crit", "His mark's on it, and beside that it says, \"if you'll let me.\"",
         dot("on_weapon_swing", 14, 3, "et_link_dot", "Struck Hot", 4, "fire", 1.0, "Your attacks have a 14% chance to leave the enemy Struck Hot, dealing fire damage over 4 turns that grows with your power. Can't happen again for 3 turns.")),
    ],
    AURVALD: [
        ("Red Coat of the Lantern King", "chest", "cloth", "m_haste", "Every one of the buttons is a lamp. You've left the top one on.", N),
        ("Lamplighter's Hood", "head", "cloth", "c_bighaste", "You can't see a thing out of it. Everybody can see you.", N),
        ("Wick-Trimmer's Wraps", "wrist", "leather", "h_mana", "They smell of oil, and of somebody up very late.", N),
        ("Shaded Spaulders", "shoulder", "plate", "m_holy", "There's a little cloth, on a hook, for when it's bedtime.", N),
        ("Night-Watch Legguards", "legs", "mail", "m_mp5", "\"I'll stay up,\" he said.", N),
        ("Aurvald's Lamp on a Chain", "main_hand", "mace_1h", "m_crit", "It swings by itself, a bit, on a still evening.", N),
        ("Lens Off the Big One", "off_hand", "tome", "c_crithaste", "You could light a town with it. He did.", N),
        ("Ring That's Always On", "ring", ACC, "c_crithaste", "You've tried it under the pillow.", N),
        ("Lamp-Snuffer on a Long Handle", "trinket", ACC, "w_big", "He'd never been able to find it. It was in his other pocket.",
         pct("on_heal_cast", 14, 5, "et_snuff", "Sleep Now", 3, {"damage_taken_pct": -0.06}, "Your heals have a 14% chance to turn it down for the ally: 6% less damage taken for 3 turns. Can't happen again for 5 turns.", on_healed=True)),
    ],
    VARDULF: [
        ("Chain-Rubbed Harness", "chest", "mail", "a_big", "It's worn through on the one shoulder. It's always the same shoulder.", N),
        ("Heel-Dug Boots", "feet", "leather", "a_pen", "There are two grooves in the floor up there, a foot deep, and they fit them.", N),
        ("Girdle of the Long Lean", "waist", "leather", "bear_def", "You lean back on it, and it doesn't give.", N),
        ("Haul-Rope Grips", "hands", "plate", "t_hit", "They won't open all the way.", N),
        ("Helm of the First to Swear", "head", "plate", "s_bighaste", "He'd said it in front of everybody.", N),
        ("Vardulf's Open Hand", "main_hand", "fist_weapon", "a_big", "It took him a very long time, a finger at a time.", N),
        ("Last Yard of the Fourth Chain", "two_hand", "polearm", "a_bighaste", "It used to have something on the end of it.", N),
        ("Bent Link, Worn on a String", "neck", ACC, "a_penhaste", "There isn't any weight on it now.", N),
        ("Tenth Verse", "trinket", ACC, "a_big", "You know how it goes. Everybody knows how it goes, now.",
         pct("on_crit", 14, 5, "et_verse", "Let Go Now", 3, {"damage_dealt_pct": 8}, "Your critical strikes have a 14% chance to have somebody start to hum: 8% more damage for 3 turns. Can't happen again for 5 turns.")),
    ],
    NOBODY: [
        ("Coat With the Stars In", "back", "cloth", "c_big", "You put your hand in the pocket, and it keeps on going.", N),
        ("Mantle of No Country", "shoulder", "cloth", "c_fishadow", "It hasn't got a crest on. There's a place where he's picked it off.", N),
        ("Empty Sleeves", "wrist", "cloth", "w_pure", "They'll hold whatever you like.", N),
        ("Hollow King's Bracers", "wrist", "leather", "a_crit", "They fit you. They'd fit anybody.", N),
        ("Belt of What Was Dropped", "waist", "mail", "c_bighaste", "There's a button on it, and a key, and somebody's front tooth. He'd kept all of it.", N),
        ("Iron-Under-Gold Helm", "head", "leather", "bear_crit", "It's plain, on the inside. It says HOME.", N),
        ("Night Between Two Stars", "main_hand", "sword_1h", "a_haste", "It isn't there, until it is.", N),
        ("Idol of the Coat With Nobody In", "ranged", "idol", "a_haste", "It looks up at you, or it would.",
         pct("on_weapon_swing", 13, 5, "et_idol", "I've Got It", 3, {"damage_dealt_pct": 7}, "Your attacks have a 13% chance for somebody to say \"I've got it\": 7% more damage for 3 turns. Can't happen again for 5 turns.")),
        ("One Hand to Hold", "trinket", ACC, "t_pardo", "After a moment, it holds on.",
         pct("on_damage_taken", 14, 5, "et_hand", "Held On To", 4, {"armor_pct": 8}, "When you're struck, a 14% chance to be Held On To: 8% more armor and a ward that absorbs 8% of your health for 4 turns. Can't happen again for 5 turns.", absorb_pct_max_health=0.08)),
    ],
    OATH: [
        ("Robes of All Eighteen", "chest", "cloth", "c_big", "There's a strip of everybody's coat in it. Seluna did the seams.", N),
        ("Vestment of the Kept Word", "chest", "cloth", "w_haste", "You can keep it, or you can give it back. It's the same word.", N),
        ("Promise-Breaker's Tunic", "chest", "leather", "a_big", "Somebody had to.", N),
        ("Hauberk of We Said", "chest", "mail", "h_crit", "It says it in eighteen voices, if you walk quickly.", N),
        ("Oath-Forged Breastplate", "chest", "plate", "s_big", "It got up off the floor by itself, once. It's behaving, now.", N),
        ("Bulwark of the Hands That Held", "chest", "plate", "t_health", "They'd have held on forever. That was the trouble.", N),
        ("The Oath's Edge", "two_hand", "sword_2h", "s_bighaste", "There's a crack in it, all the way down, and the light comes out.", N),
        ("Eighteenth Voice", "two_hand", "staff", "c_big", "He's stopped shouting. He's got quite a nice voice.", N),
        ("Said and Done", "main_hand", "axe_1h", "s_bighaste", "It's two words, and it's got two edges.", N),
        ("Quiet, Afterward", "main_hand", "dagger", "a_big", "A very long way down, something as big as a country breathed out.", N),
        ("Mace of the Mended Promise", "main_hand", "mace_1h", "w_big", "\"If you fall,\" it says round the handle, \"I'll catch you.\"", N),
        ("Wall of the Eighteen", "off_hand", "shield", "t_health", "Every one of them put his shoulder to it.", N),
        ("Crown, Let Go Of", "trinket", ACC, "c_big", "There are dents all round it, and they're from the inside.",
         proc("on_damage_cast", 14, 4, "Your damaging spells have a 14% chance for one of the eighteen to say it with you, striking up to 3 other enemies for 50% as much as arcane damage. Can't happen again for 4 turns.", splash_damage={"pct": 0.5, "school": "arcane", "max_targets": 3})),
        ("Net-Mender's Knot", "trinket", ACC, "a_crithaste", "\"That's eighteen,\" said the ring-master. \"That's all of them. Everybody *breathe.*\"",
         proc("on_crit", 15, 5, "Your critical strikes have a 15% chance for somebody to be there under you: a free attack at once. Can't happen again for 5 turns.", extra_attack=True)),
    ],
}
TRASH = [
    ("Footman's Other Glove", "hands", "cloth", "c_hit", "He's got the one. He's been looking for this for eight hundred years.", N),
    ("Lion-Wool Leggings", "legs", "leather", "a_crithaste", "They moult.", N),
    ("Harbormaster's Wet Hat", "head", "cloth", "m_mp5", "There's a small crab in it. He says that he was here first.", N),
    ("Reaper's Stubble Boots", "feet", "mail", "h_both", "Mind the ends.", N),
    ("Straggler's Mittens", "hands", "mail", "m_haste", "They're on a string, so that he'd never lose one.", N),
    ("Chamberlain's Drip Tray", "off_hand", "tome", "w_haste", "It's nearly full.", N),
    ("Hauler's Shoulder Pad", "shoulder", "plate", "s_crit", "There's only the one. He only ever used the one side.", N),
    ("Courtier's Marble Fan", "main_hand", "dagger", "a_hit", "Snap.", N),
    ("Weigher's Brass Thumb", "ring", ACC, "a_big", "It's heavier than it ought to be. That's the point of it.", N),
    ("Lamp-Imp's Belt of Sparks", "waist", "leather", "c_crit", "It's put three of your shirts out.", N),
    ("Mourner's Wet Sash", "waist", "leather", "c_hit", "She'd wrung it out for you.", N),
    ("Owl-Watcher's Girdle", "waist", "plate", "c_crit", "There's a feather in the buckle, and it always points at whoever's talking.", N),
    ("Voice-Rung Vambraces", "wrist", "plate", "c_haste", "They hum the one word.", N),
    ("Straggler's Frozen Cuffs", "wrist", "leather", "s_crit", "He says that you'll want to keep moving.", N),
    ("Star-Guard's Wristplates", "wrist", "plate", "t_defblock", "He'd nobody to guard. He's got you.", N),
]


def build():
    raid_builder.loot("eighteen_thrones", "The Eighteen Thrones", BOSSES, LOOT, TRASH, MATERIAL, last=OATH, ilvl=89, top=92, fresh=True)


if __name__ == "__main__":
    build()
