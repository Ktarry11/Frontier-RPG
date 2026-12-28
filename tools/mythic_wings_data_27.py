"""The mythic wings of Thunvald's four far countries: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by
tools/mythic_wings_data.py, which says how the rows read. The maps are tools/handbuilt_mythic_wings_27.py, the bosses' scripts are combat/encounters/mythic_wings_27.py and the
creatures' pictures are tools/thunvald_wings_art.py."""
from tools import handbuilt_mythic_wings_27 as W
from tools.build_underforge_loot import hot, pct

HW, HC, B, EC, BL, BF, UW = "humanoid_warrior", "humanoid_caster", "elemental_bruiser", "elemental_caster", "beast_large", "beast_fast", "undead_warrior"
LINK, DREAM, WALL, WOOL = W.FLOORS
BOSSES = {
    "The Pattern-Maker, Who Only Did Small Ones": (HC, "tw_pattern_maker", None, "physical", ("Steel Rule", "Rubs You Out", "Measures Twice", "Draws a Line Round You", "Not to Scale", "Snaps His Chalk", "It Was Meant for a Finger"), True, 2.8),
    "The Link That Cracked": (B, "tw_cracked_link", None, "fire", ("Swings Loose", "White at the Edges", "Groans", "Won't Take the Weight", "Rings Wrong", "Spits Sparks", "They Could All Hear It"), True, 3.2),
    "The Sheep It's Been Counting": (BL, "tw_counted_sheep", None, "nature", ("Over the Gate", "One", "And Another One", "Nudges You Along", "Baa", "Woolly in the Head", "There's Always One More"), True, 2.8),
    "The Summer It Dreams About": (EC, "tw_summer", None, "fire", ("Four O'Clock Sun", "Warm Wind", "Hay in the Air", "Bees All Round You", "Not a Cloud", "Shadows Get Longer", "It'd Be a Shame to Wake It"), True, 3.2),
    "The Warden Who Kept One": (HW, "tw_kept_one", None, "physical", ("Regulation Cudgel", "Nothing to See Here", "Hides It Behind Him", "Move Along", "Buttons His Coat Over It", "Wet Boots", "He Looks at It on Sundays"), True, 2.8),
    "The Drawing That Finished Itself": (EC, "tw_finished_drawing", None, "arcane", ("Broad Brush", "Fills In the Sky", "Shades You", "A Bit More Green", "Smudges the Edge", "Steps Out of the Frame", "It's Better Than the Real One"), True, 3.2),
    "The Cat Who Got At It": (BF, "tw_wool_cat", None, "physical", ("Bats You", "Bats You Again", "Rolls On His Back", "All Four Feet", "Goes Mad for a Minute", "Looks at Nothing", "It Was Moving"), True, 2.6),
    "The Ball of Wool, All of It": (B, "tw_wool_ball", None, "physical", ("Rolls", "Over, Under, Round", "Itches", "Drops a Loop on You", "Tightens Its Middle", "Runs Out a Bit More", "It Was Going to Be a Scarf"), True, 3.2),
}
TRASH_ROWS = {
    W.T0A: (BF, "tw_compass", (LINK,), "Pricks a Hole in You", "physical", "Goes Round You Once", "bleed"),
    W.T0B: (B, "tw_offcut", (LINK,), "Hot End", "fire", "Falls on Your Foot", "stun"),
    W.T0C: (HW, "tw_apprentice", (LINK,), "Raps Your Knuckles", "physical", "Half an Inch Out", "debuff"),
    W.T1A: (BF, "tw_dream_bee", (DREAM,), "Bumbles Into You", "nature", "Settles on Your Eyelids", "stun"),
    W.T1B: (B, "tw_haycock", (DREAM,), "Falls on You Softly", "nature", "Down the Back of Your Shirt", "dot"),
    W.T1C: (BL, "tw_field_bull", (DREAM,), "Trots", "physical", "Stops Trotting", "stun"),
    W.T2A: (HW, "tw_break_warden", (WALL,), "With His Mouth Full", "physical", "Tells You It's Shut", "debuff"),
    W.T2B: (EC, "tw_smudge", (WALL,), "Gets on Your Sleeve", "shadow", "Gets on Everything Else", "dot"),
    W.T2C: (BL, "tw_drawn_goat", (WALL,), "Horns, Mostly", "physical", "Legs Are All Wrong", "stun"),
    W.T3A: (BF, "tw_loose_end", (WOOL,), "Whips Round", "physical", "Has You by the Wrist", "stun"),
    W.T3B: (B, "tw_needle", (WOOL,), "In", "physical", "And Through", "bleed"),
    W.T3C: (BF, "tw_wool_moth", (WOOL,), "Has Waited Years for This", "physical", "Makes a Hole", "debuff"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Pattern-Maker, Who Only Did Small Ones": [("Scribing Knife", "main_hand", P, "dagger", "agility"), ("Book of Little Rings", "off_hand", P, "tome", "healer"), ("Ring for the Finger It Was Meant For", "ring", A, None, "caster_crit"), ("Apron-Strap Pauldrons", "shoulder", A, "leather", "nature")],
    "The Link That Cracked": [("Greataxe Cut From a Bad Link", "main_hand", P, "axe_2h", "strength_haste"), ("Girdle With a Weld Across It", "waist", A, "plate", "strength_crit"), ("Hood Full of Sparks", "head", A, "cloth", "fire"), ("Gauntlets of the Ninth Year", "hands", A, "plate", "vanguard")],
    "The Sheep It's Been Counting": [("Crook for the Last One Over", "main_hand", P, "staff", "holy"), ("Fleece Leggings", "legs", A, "cloth", "spirit_healer"), ("Collar of the First One Over", "neck", A, None, "strength_crit"), ("Bracers That Smell of Lanolin", "wrist", A, "mail", "mail_caster")],
    "The Summer It Dreams About": [("Hay-Knife", "main_hand", P, "sword_1h", "agility"), ("Shirt With the Sleeves Rolled Up", "chest", A, "leather", "feral"), ("Straw Hat, Very Large", "head", A, "mail", "hunter"), ("Cloak You Don't Need Today", "back", A, None, "caster")],
    "The Warden Who Kept One": [("Warden's Cudgel", "main_hand", P, "mace_1h", "strength_crit"), ("Coat With Something Flat in the Lining", "chest", A, "mail", "tide_healer"), ("Wet Wool Socks", "feet", A, "cloth", "frost"), ("Gloves With Jam on Them", "hands", A, "leather", "rogue_crit")],
    "The Drawing That Finished Itself": [("Brush as Long as an Oar", "main_hand", P, "polearm", "strength_hit"), ("Palette-Board", "off_hand", P, "shield", "tank"), ("Painted Legguards", "legs", A, "plate", "crusader"), ("Smock With a Sky Down the Front", "shoulder", A, "cloth", "arcane_crit")],
    "The Cat Who Got At It": [("One of His Claws", "main_hand", P, "fist_weapon", "strength_hit"), ("Boots With No Sound to Them", "feet", A, "leather", "agility"), ("Belt With a Bell On, for the Birds", "waist", A, "mail", "storm"), ("Chewed Wristlets", "wrist", A, "leather", "bear")],
    "The Ball of Wool, All of It": [("Needle, One of a Pair", "main_hand", P, "sword_2h", "strength_crit"), ("Scarf, the First Mile", "neck", A, None, "high_healer"), ("Pauldrons in a Double Knit", "shoulder", A, "mail", "hunter"), ("Mittens on a String", "hands", A, "cloth", "haste_caster")],
}
TRINKETS = {
    "The Link That Cracked": ("The Small One, in Brass", "w_big", "It goes round your finger. There's a name on the inside, and it isn't yours.",
        hot("on_heal_cast", 16, 5, "my27_ring", "Made to Fit", 5, 1.9, "Your heals have a 16% chance to hold the ally together, healing the ally again over 5 turns. Can't happen again for 5 turns.")),
    "The Summer It Dreams About": ("Jug From the Shade", "w_crit", "It's still cold. There's a leaf in it, and a wasp, and the wasp's having a lovely time.",
        hot("on_heal_cast", 16, 5, "my27_jug", "Long Cold Drink", 5, 1.9, "Your heals have a 16% chance to pour the ally a drink, healing the ally again over 5 turns. Can't happen again for 5 turns.")),
    "The Drawing That Finished Itself": ("Stub of the Good Charcoal", "c_crit", "You drew a line with it on the back of your hand, and it went on for a bit by itself.",
        pct("on_damage_cast", 14, 5, "my27_stub", "Fills Itself In", 4, {"spell_power": 128}, "Your damaging spells have a 14% chance to be finished for you: 128 Spell Power for 4 turns. Can't happen again for 5 turns.")),
    "The Ball of Wool, All of It": ("End of the Wool", "a_crit", "You've wound it in for an hour. There's no sign of the other end.",
        pct("on_crit", 16, 4, "my27_end", "Keeps On Coming Off", 3, {"attack_power": 270}, "Your critical strikes have a 16% chance to grant 270 Attack Power for 3 turns. Can't happen again for 4 turns.")),
}
LORE = {
    LINK: "Everything that they've ever cast started out as a line on this floor. You can read it, if you go slowly. There are buckles, by the door, and a hinge, and a great many rings. Then it's links, and they get bigger, and the hand that drew them gets worse. The last one goes the whole length of the room. The chalk's been snapped off at the end of it.",
    DREAM: "You'd think that the night would dream about more of the same. It's never been anywhere else, though, and it's heard people talk. So it's put a summer together out of what they said when they were cold. There's hay in it, and bees, and a jug. It's got one or two things wrong. The shadows all point inward, and there isn't anybody else there.",
    WALL: "There's a book in the hut, and you can write what you like in it, so long as it isn't what you saw. A picture's a harder thing to argue with. The wardens have a rule for that. They'll wait until you've come down, and you're asleep, and they'll have it out of your pocket. They're meant to burn them. There are four hundred years of them in here, and they've been framed.",
    WOOL: "Nobody up in Dypnatt will tell you how old the stitch is. It was always there, and there was always somebody a long way up who was meant to be coming back for it. This is what they'd left it in. The wool's all still here, sorted by color, as if they'd only gone to answer the door. The end's been twitching lately. It might be a mouse.",
}
BOSS_LORE = {
    "The Pattern-Maker, Who Only Did Small Ones": "He did rings, mostly. He'd a very light hand. Then they came to him with a number on a bit of paper, and he said that they'd put the point in the wrong place, and they said that they hadn't. He drew it for them. He asked what it was for, and they told him, and he's done nothing since but rub it out and draw it smaller.",
    "The Link That Cracked": "It'd taken nine years, and the whole of the Works stood out in the yard and cheered. It cracked on a Thursday. It wasn't the iron, and it wasn't the fire. They've had it down here ever since, so that nobody would have to walk past it, and they've made another one. If you put your ear to the crack then you can hear what it was asked to hold.",
    "The Sheep It's Been Counting": "It heard that this was how you did it. It's got one sheep, because it had only had the one described to it. It goes over the gate, and it goes round the back, and it goes over the gate. The night's got to eleven million and four. The sheep's lost count as well, and it's beginning to think that it might like to go *through* the gate.",
    "The Summer It Dreams About": "It's every summer that anybody's ever told it. There are about nine hundred of them in there, and so it's rather hot. It's the best thing that the night's got. If you're a night, and you're the longest there's ever been, then you're not going to get to see one, not even from the other side of a window. It would be very hard on it if somebody let the cold in.",
    "The Warden Who Kept One": "They were all to be burned, and he burned them. He did it for thirty years. Then a girl of nine came down off the top with a bit of slate, and she'd done it in chalk, and she'd got it right. He took it off her while she was asleep. He couldn't light the match. He's built a room for it, and he's put all of the others up round it, so that nobody'll ask.",
    "The Drawing That Finished Itself": "She'd only had time to do the hills. He'd hung it at the end there, and he came in one Sunday, and there was a sky. The week after that there was grass. It's gone on by itself, a bit at a time, and it's got as far as the smell. You could walk into it. There's something moving, a long way back, and it's coming down the hill to see who's there.",
    "The Cat Who Got At It": "You could say that he's to blame. She'd put her knitting down for a minute, and there was a cat. It took her a good while to find out what he'd done, and then she couldn't find the end, and she went off to look for it. He's been asleep in the basket ever since. It's a very long time to be left alone with that much wool.",
    "The Ball of Wool, All of It": "There's a mile of it to the ounce, and there's a great many ounces. Somebody wound it by hand. They'd have had to sit there in the evenings, with somebody else holding out their arms. You don't do that for nothing. It's been waiting to find out who it was for, and it's a bit wound up about it.",
}
