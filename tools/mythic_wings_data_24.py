"""Thunvald's first four mythic wings, the sea road's and the farm road's: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by
tools/mythic_wings_data.py, which says how the rows read. The maps are tools/handbuilt_mythic_wings_24.py, the bosses' scripts are combat/encounters/mythic_wings_24.py and the
creatures' pictures are tools/thunvald_wings_art.py."""
from tools import handbuilt_mythic_wings_24 as W
from tools.build_underforge_loot import hot, pct

HW, HC, B, EC, BL, BF, UW = "humanoid_warrior", "humanoid_caster", "elemental_bruiser", "elemental_caster", "beast_large", "beast_fast", "undead_warrior"
NEST, POCKET, TENTH, PAIR = W.FLOORS
BOSSES = {
    "The Lookout, Who's Still Shouting": (UW, "tw_lookout", None, "physical", ("Long Iron Staff", "LOOK OUT", "Points Behind You", "Bangs on the Mast", "Shouts It Again", "Leans Right Over", "Nobody Ever Looks"), True, 2.8),
    "What He Was Shouting About": (BL, "tw_what_he_saw", None, "frost", ("Very Long Wing", "Tail Like a Bowsprit", "Comes Up Underneath", "Blocks Out the Sun", "Goes Round for Another Look", "Takes the Rail Off", "It's Seen the Rest of the Ship"), True, 3.2),
    "The Lint, Three Hundred Years of It": (EC, "tw_lint", None, "arcane", ("Soft Slap", "Gets Up Your Nose", "Clings", "Rolls You in It", "There's a Pin in There", "Makes Your Hair Stand Up", "There's Always More"), True, 2.8),
    "The Letter He Was Meant to Carry": (BL, "tw_letter", None, "arcane", ("Paper Cut", "To Whom It May Concern", "Unfolds", "Reads Itself Out", "Hot Wax", "By Return of Post", "It Was Urgent"), True, 3.2),
    "The Tithe-Man, One in Ten": (HC, "tw_tithe_man", None, "shadow", ("One for Me", "Counts on Your Fingers", "Chalks You Up", "Rounds It Up", "Checks Your Pockets", "Signs for You", "He's Never Been a Grain Short"), True, 2.8),
    "Everybody's Tenth": (EC, "tw_everybodys", None, "nature", ("Tenth of a Cart", "Tenth of a Winter", "Somebody's Good Coat", "Hail and Barley", "Tenth Chicken", "A Bit of the Sea", "It'd Like the Other Nine"), True, 3.2),
    "The Dresser, Who Can't Get It Flat": (HW, "tw_dresser", None, "physical", ("Mill-Pick", "Taps All Round You", "Blows the Dust Off", "Takes a Bit More Off", "Squints Along You", "Starts Again", "There's a High Spot Somewhere"), True, 2.8),
    "The Old Pair, Still Grinding": (B, "tw_old_pair", None, "physical", ("Upper Stone", "Nether Stone", "Goes Round", "Goes Round Again", "Feeds You In", "Finer Than That", "They've Not Been Apart Since the Beginning"), True, 3.2),
}
TRASH_ROWS = {
    W.T0A: (UW, "tw_topsail_hand", (NEST,), "Hauls on You", "physical", "In the Net", "stun"),
    W.T0B: (EC, "tw_full_sail", (NEST,), "Fills Up", "nature", "Goes Bang", "debuff"),
    W.T0C: (BF, "tw_gull", (NEST,), "Off With Your Hat", "physical", "Goes for the Rope Hand", "bleed"),
    W.T1A: (B, "tw_coin", (POCKET,), "Heads", "physical", "Tails", "stun"),
    W.T1B: (BF, "tw_lining_moth", (POCKET,), "Eats a Hole in You", "physical", "Dust in Your Eyes", "debuff"),
    W.T1C: (BL, "tw_crumb", (POCKET,), "Stale", "physical", "Breaks a Tooth", "bleed"),
    W.T2A: (UW, "tw_tenth_man", (TENTH,), "Swings the Scythe", "physical", "Stands Where He's Told", "bleed"),
    W.T2B: (BL, "tw_tenth_sheep", (TENTH,), "Butts You Along", "physical", "Counts Itself", "stun"),
    W.T2C: (EC, "tw_tenth_weather", (TENTH,), "Rains on You Only", "frost", "Wet Through", "dot"),
    W.T3A: (HW, "tw_mill_pick", (PAIR,), "Chip", "physical", "Chip, Chip, Chip", "bleed"),
    W.T3B: (B, "tw_grit", (PAIR,), "Gets Between Your Teeth", "physical", "Wears You Down", "debuff"),
    W.T3C: (BL, "tw_works_crab", (PAIR,), "Nips", "physical", "Drags You to the Groove", "stun"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Lookout, Who's Still Shouting": [("Cupped Hands", "hands", A, "mail", "hunter"), ("Hood With the Ears Cut Out", "head", A, "leather", "rogue_crit"), ("Boots That Never Came Down", "feet", A, "plate", "bulwark"), ("Shawl for the Long Watch", "shoulder", A, "cloth", "spirit_healer")],
    "What He Was Shouting About": [("Spar It Took Off in Passing", "two_hand", P, "polearm", "strength_crit"), ("Wide White Underside", "back", A, None, "agility"), ("Hauberk of the Second Look", "chest", A, "mail", "storm"), ("Leggings of the Shadow Going Over", "legs", A, "cloth", "frost")],
    "The Lint, Three Hundred Years of It": [("Pin That Was in There", "main_hand", P, "dagger", "caster_crit"), ("Belt Full of Fluff", "waist", A, "cloth", "high_healer"), ("Wristguards Picked Clean", "wrist", A, "leather", "bear"), ("Clinging Pauldrons", "shoulder", A, "plate", "strength_haste")],
    "The Letter He Was Meant to Carry": [("Letter-Opener for a Giant's Post", "two_hand", P, "sword_2h", "vanguard"), ("Gloves With Ink on Them", "hands", A, "cloth", "arcane_crit"), ("Band of Red Sealing-Wax", "ring", A, None, "high_healer"), ("Satchel-Strap Girdle", "waist", A, "leather", "feral")],
    "The Tithe-Man, One in Ten": [("Ledger of Nine Columns", "off_hand", P, "tome", "shadow"), ("Counting-House Slippers", "feet", A, "cloth", "haste_caster"), ("Chalk-Marked Legguards", "legs", A, "plate", "tank"), ("Chain With a Tenth Link", "neck", A, None, "hunter_precise")],
    "Everybody's Tenth": [("Scythe-Blade, a Tenth of the Harvest", "main_hand", P, "axe_1h", "strength_hit"), ("Robe of Nine Different Weathers", "chest", A, "cloth", "nature"), ("Tenth Man's Mantle", "shoulder", A, "mail", "mail_caster"), ("Bracers Made of Everybody's Buttons", "wrist", A, "plate", "crusader")],
    "The Dresser, Who Can't Get It Flat": [("Pick That's Worn to a Stub", "main_hand", P, "mace_1h", "tide_healer"), ("Knee-Pads of Forty Years", "legs", A, "leather", "agility"), ("Eye-Shield, White With Dust", "head", A, "plate", "strength_crit"), ("Ring He Took Off to Work", "ring", A, None, "tank_any")],
    "The Old Pair, Still Grinding": [("Half of the Nether Stone", "off_hand", P, "shield", "bulwark"), ("Greatmaul Off the Runner's Rim", "two_hand", P, "mace_2h", "strength_haste"), ("Hood With Flour in the Seams", "head", A, "cloth", "holy"), ("Belt of the Deep Furrow", "waist", A, "mail", "hunter")],
}
TRINKETS = {
    "What He Was Shouting About": ("Lookout's Tin Horn", "a_ap", "It's only got the one note, and it carries for nine miles, and nobody's ever turned round.",
        pct("on_weapon_swing", 12, 5, "my24_look", "Behind You!", 4, {"attack_power": 241}, "Your attacks have a 12% chance to grant 241 Attack Power for 4 turns. Can't happen again for 5 turns.")),
    "The Letter He Was Meant to Carry": ("Broken Seal", "c_crit", "It's still got half of a thumbprint in it. Somebody'd been in a hurry.",
        pct("on_damage_cast", 12, 5, "my24_seal", "It Can't Wait", 4, {"spell_power": 116, "haste": 48}, "Your damaging spells have a 12% chance to grant 116 Spell Power and 4% more haste for 4 turns. Can't happen again for 5 turns.")),
    "Everybody's Tenth": ("Tenth of a Loaf", "w_crit", "It's warm. You've cut a bit off it every day, and there's always been that much left.",
        hot("on_heal_cast", 16, 5, "my24_loaf", "There's Enough to Go Round", 5, 1.9, "Your heals have a 16% chance to mend the ally again over 5 turns. Can't happen again for 5 turns.")),
    "The Old Pair, Still Grinding": ("Pebble From Between the Stones", "t_block", "It went in as big as a cow. It's round, and it's smooth, and it isn't going to get any smaller.",
        pct("on_damage_taken", 12, 5, "my24_pebble", "Can't Be Ground Any Finer", 4, {"armor_pct": 14}, "When you're struck you have a 12% chance to harden: 14% more armor for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {
    NEST: "She went over with all hands, and she hung there. The lookout was at the top of the mast, and then he was at the bottom of it, and it didn't seem to him that anything had changed. He'd seen something. He'd been shouting about it for a good minute before she turned over. He's gone on shouting, because nobody's told him that they'd heard.",
    POCKET: "A mason gets paid by the foot, and there's nobody ever going to look in a statue's pocket. He did it anyway. He cut the lining, thread by thread, and he put some fluff in the corners. Then he asked around, about what the man would've had on him that day. They told him about the coin, and the bit of bread. They went quiet when he asked if there was anything else.",
    TENTH: "It's one in ten. It's a fair law, and it's an old one, and nobody's ever written down what it was one in ten *of*. So they brought a tenth of the barley, and that was all right. Then somebody brought a tenth of the snow off his roof, for a joke, and the Tithe-Man wrote it down. He's not a man who jokes. He came back the next year for the rest.",
    PAIR: "There've been nine mills on that river, and there was one before them. It was two stones and a man with a stick. They ground so well that nobody could bear to stop them, and then nobody could work out how. The mill got built on top, and there've been three hundred years of other stones up there. The old pair have been going round down here in the dark. They've had nothing between them but each other.",
}
BOSS_LORE = {
    "The Lookout, Who's Still Shouting": "He'd got the best eyes in the fleet, and he saw it before anybody. He shouted as loud as he could. The wind was the wrong way. He's got it into his head that if he can only find the right words then they'll look round in time. He's tried 'Look out,' and he's tried 'Behind you,' and he's tried all of their names.",
    "What He Was Shouting About": "It wasn't doing any harm. It'd come up to see what the big shadow was, and it put a wing under the keel, as you'd put a hand under a leaf. It didn't know that she'd go over. It's come back every day since. It thinks that they're waving.",
    "The Lint, Three Hundred Years of It": "The mason carved a little of it. The rest just came. It's bits of flag, and it's pigeon, and it's the dust off everybody who ever came to look up at him. It's got a pin in it, and a button, and somebody's hopes. It doesn't want to be got rid of. Nothing else in there has ever kept him company.",
    "The Letter He Was Meant to Carry": "It's addressed, and it's sealed, and it was urgent. It was put in his hand, and he put it in his pocket. That's all that anybody can tell you for certain. It's been waiting ever since for somebody to take it the rest of the way, and it's got a good deal to say, and it doesn't much mind who to.",
    "The Tithe-Man, One in Ten": "He's very fair. He'll count your sheep, and he'll take the tenth, and he won't take an eleventh if you beg him to. He counted the people, once, when he'd run out of sheep. They'd stood in a line because he'd asked them to. He's looking at you, now, and his lips are moving, and he's got as far as nine.",
    "Everybody's Tenth": "It's a cart, and a cow, and a wet Sunday. It's a tenth of a wedding. It's all been in that bay together, for a very long time, and there was enough in it of everybody to make somebody. It isn't greedy. It only knows that it's a tenth of something, and it would like to see the rest.",
    "The Dresser, Who Can't Get It Flat": "A stone wants dressing once a month. He came down to do the old pair, because he'd thought that it was a shame. He got one groove right, and it made the next one look wrong. He's been at it for forty years. He's taken off about nine feet. He's sure that there's a high spot, and he's just seen you standing on it.",
    "The Old Pair, Still Grinding": "One of them lies still, and the other one goes round. It's what they've always done. They've ground barley, and bones, and the stick, and the man. When there was nothing left they ground each other, and they've got very fine at it, and they fit so well now that you couldn't get a knife in. You've gone and stood in between.",
}
