"""The mythic wings of the five countries behind Stenhald's North Door: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by
tools/mythic_wings_data.py, which says how the rows read. The maps are tools/handbuilt_mythic_wings_26.py, the bosses' scripts are combat/encounters/mythic_wings_26.py and the
creatures' pictures are tools/thunvald_wings_art.py."""
from tools import handbuilt_mythic_wings_26 as W
from tools.build_underforge_loot import hot, pct

HW, HC, B, EC, BL, BF, UW = "humanoid_warrior", "humanoid_caster", "elemental_bruiser", "elemental_caster", "beast_large", "beast_fast", "undead_warrior"
BOWLS, CUPS, MIND, JAR, KITS = W.FLOORS
BOSSES = {
    "The Bowl That Was Never Emptied": (EC, "tw_full_bowl", None, "nature", ("Slops", "Over the Side", "Tells You What It Heard", "Goes Green", "Somebody's Secret", "Ripples", "It's Been Listening"), True, 2.8),
    "The Rain She Asked For": (EC, "tw_her_rain", None, "frost", ("First Drops", "Heavier Than That", "Drums on Your Helmet", "In Off the Lake", "Runs Down Your Neck", "Smells of Summer", "She Did Ask"), True, 3.2),
    "The Man Who Does the Cups": (HC, "tw_cup_man", None, "arcane", ("Polishing Cloth", "Breathes on You", "Sees His Face in It", "Moves You Half an Inch", "Tuts", "No Fingermarks", "He's Never Won Anything Himself"), True, 2.8),
    "Everybody Who Was Ever Right": (HW, "tw_was_right", None, "holy", ("Said So at the Time", "Heavy Gold Cup", "Points It Out", "Goes Over It Again", "Laurels in Your Eyes", "Laughs at You Kindly", "There's Only One Chair"), True, 3.2),
    "The Name That He Nearly Had": (EC, "tw_nearly_name", None, "arcane", ("Begins With a G", "It'll Come to Him", "Sounds Like It", "Rhymes With It", "Slips Away", "No, It's Gone", "On the Tip of His Tongue"), True, 2.8),
    "What He Came In Here For": (B, "tw_came_in_for", None, "arcane", ("Something About a Spoon", "It Was Important", "Goes Out and Comes In Again", "Pats Its Pockets", "Stands There", "Four Hundred Feet of It", "He Had It a Minute Ago"), True, 3.2),
    "The Cork": (B, "tw_cork", None, "physical", ("Squeaks", "Half a Turn", "Wedges You In", "Crumbles", "Bobs Up", "Good and Tight", "Only One Way Out"), True, 2.8),
    "The Bolt That Was Too Good to Use": (EC, "tw_best_bolt", None, "nature", ("Down the Side of the Glass", "Forks", "Touches Every Wall", "Too Bright to Look At", "Thunder, Afterward", "Rattles the Lid", "They Were Keeping It for Best"), True, 3.2),
    "The Quartermaster, Who's Got Your Size": (HC, "tw_quartermaster", None, "physical", ("Tape Measure", "Sign Here", "Breathe In", "It'll Give", "One Between Two", "Throws a Boot", "Stores Are for Storing"), True, 2.8),
    "The Army That Never Turned Up": (UW, "tw_no_army", None, "physical", ("Two Thousand Left Feet", "Shoulder to Shoulder", "Eyes Front", "Empty Sleeve", "Drums a Long Way Off", "Shields Up", "They Were Expected on the Tuesday"), True, 3.2),
}
TRASH_ROWS = {
    W.T0A: (EC, "tw_drop", (BOWLS,), "Drips It in Your Ear", "frost", "Says It Again", "dot"),
    W.T0B: (B, "tw_ladle", (BOWLS,), "Dips", "physical", "Has a Taste of You", "debuff"),
    W.T0C: (BL, "tw_bowl_frog", (BOWLS,), "Kicks Off", "nature", "Holds His Breath", "stun"),
    W.T1A: (HW, "tw_second", (CUPS,), "Very Nearly", "physical", "It Was the Sun in His Eyes", "debuff"),
    W.T1B: (B, "tw_lidded_cup", (CUPS,), "Clangs", "physical", "Lid Down on Your Fingers", "stun"),
    W.T1C: (BF, "tw_bunting_moth", (CUPS,), "Eats the Gold Thread", "physical", "Flaps", "bleed"),
    W.T2A: (EC, "tw_half_tune", (MIND,), "La, La", "arcane", "Goes Round and Round Your Head", "debuff"),
    W.T2B: (B, "tw_no_name", (MIND,), "Whatsit", "physical", "You Know the One", "stun"),
    W.T2C: (EC, "tw_stair_idea", (MIND,), "It Was a Good One", "fire", "Goes Out Like a Candle", "dot"),
    W.T3A: (EC, "tw_tingle", (JAR,), "Pins and Needles", "nature", "Up Your Arm", "dot"),
    W.T3B: (B, "tw_fingerprint", (JAR,), "Smudges You", "physical", "Presses", "debuff"),
    W.T3C: (BF, "tw_loose_label", (JAR,), "Sticks to You", "physical", "Do Not Shake", "stun"),
    W.T4A: (UW, "tw_uniform", (KITS,), "Fits Nobody", "physical", "Does Itself Up Round You", "stun"),
    W.T4B: (B, "tw_boots", (KITS,), "Left", "physical", "Right", "stun"),
    W.T4C: (BL, "tw_weevil", (KITS,), "Goes Through the Seam", "physical", "Goes Through You", "bleed"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Bowl That Was Never Emptied": [("Ladle of the Oldest Sister", "main_hand", P, "mace_1h", "high_healer"), ("Sash Off a Folded Cloth", "waist", A, "leather", "nature"), ("Spaulders of Standing Water", "shoulder", A, "mail", "tide_healer"), ("Leggings Wet to the Thigh", "legs", A, "plate", "strength_haste")],
    "The Rain She Asked For": [("Staff for Calling It Down", "main_hand", P, "staff", "nature"), ("Hood With the Rain Still On It", "head", A, "cloth", "frost"), ("Bracelet of Nine Drops", "wrist", A, "leather", "healer"), ("Cloak That She Stood Out In", "back", A, None, "spirit_healer")],
    "The Man Who Does the Cups": [("Bottle of the Good Polish", "off_hand", P, "tome", "arcane_crit"), ("White Cotton Gloves, Giant's", "hands", A, "cloth", "holy"), ("Belt You Can See Your Face In", "waist", A, "plate", "crusader"), ("Soft Shoes for a Hard Floor", "feet", A, "leather", "agility")],
    "Everybody Who Was Ever Right": [("Sword Nobody's Ever Beaten", "main_hand", P, "sword_1h", "strength_crit"), ("Laurels, Four Hundred Years Old", "head", A, "leather", "rogue_crit"), ("Chestplate of the Foregone Conclusion", "chest", A, "plate", "vanguard"), ("Winner's Ring", "ring", A, None, "strength_hit")],
    "The Name That He Nearly Had": [("Wand That Begins With a G", "ranged", P, "wand", "caster"), ("Whatever You Call These", "wrist", A, "mail", "hunter"), ("Mantle of the Next Word", "shoulder", A, "cloth", "haste_caster"), ("Necklace He'd Know if He Saw It", "neck", A, None, "caster_crit")],
    "What He Came In Here For": [("That Big Axe", "main_hand", P, "axe_2h", "strength_crit"), ("His Other Boots", "feet", A, "mail", "storm"), ("Robe With the List in Its Sleeve", "chest", A, "cloth", "arcane_crit"), ("Trousers He Was Wearing All Along", "legs", A, "leather", "bear")],
    "The Cork": [("Bung Mallet", "main_hand", P, "mace_1h", "strength_hit"), ("Corkboard Shield", "off_hand", P, "shield", "bulwark"), ("Hat With a Very Tight Band", "head", A, "mail", "tide_healer"), ("Gloves for a Stiff Lid", "hands", A, "leather", "feral")],
    "The Bolt That Was Too Good to Use": [("Fork of the Best Lightning", "main_hand", P, "dagger", "storm"), ("Greaves That Went Off", "legs", A, "mail", "mail_caster"), ("Pauldrons, Scorched Down One Side", "shoulder", A, "plate", "strength_crit"), ("Sash With a Spark in It", "waist", A, "cloth", "nature")],
    "The Quartermaster, Who's Got Your Size": [("Bow, Archers for the Use Of", "ranged", P, "bow", "hunter_precise"), ("Vest, Leather, One", "chest", A, "leather", "agility"), ("Boots, Plate, Pairs of", "feet", A, "plate", "tank"), ("Wraps, Wrist, Assorted", "wrist", A, "cloth", "shadow")],
    "The Army That Never Turned Up": [("Pike From the Two Thousand", "main_hand", P, "polearm", "vanguard"), ("Helm With the String Still On", "head", A, "plate", "bulwark"), ("Marching Gloves", "hands", A, "mail", "hunter"), ("Cloak From the Third Rank", "back", A, None, "strength_haste")],
}
TRINKETS = {
    "The Rain She Asked For": ("Cloth That Says Tuesday", "w_haste", "It's damp. It's always a little bit damp, and it's always warm.",
        hot("on_heal_cast", 16, 5, "my26_cloth", "Soft Rain", 5, 1.9, "Your heals have a 16% chance to fall on the ally as rain, healing the ally again over 5 turns. Can't happen again for 5 turns.")),
    "Everybody Who Was Ever Right": ("Cup for Taking Part", "a_ap", "It was at the back, behind all the others. It's the only one that's got a dent in it.",
        pct("on_weapon_swing", 12, 5, "my26_cup", "Good Effort", 4, {"attack_power": 241}, "Your attacks have a 12% chance to grant 241 Attack Power for 4 turns. Can't happen again for 5 turns.")),
    "What He Came In Here For": ("Knot in a King's Handkerchief", "c_haste", "It's to remind him of something. It's a very good knot.",
        pct("on_damage_cast", 12, 5, "my26_knot", "That Was It", 4, {"spell_power": 116, "haste": 48}, "Your damaging spells have a 12% chance to grant 116 Spell Power and 4% more haste for 4 turns. Can't happen again for 5 turns.")),
    "The Bolt That Was Too Good to Use": ("Label Off the Best Jar", "c_big", "'DO NOT,' it says. There's a corner gone, and so you'll never know what.",
        pct("on_damage_cast", 14, 5, "my26_label", "Saved for Best", 4, {"spell_power": 128}, "Your damaging spells have a 14% chance to grant 128 Spell Power for 4 turns. Can't happen again for 5 turns.")),
    "The Army That Never Turned Up": ("Counter Bell", "t_health", "You haven't touched it. It's rung twice since you picked it up.",
        pct("on_damage_taken", 12, 5, "my26_bell", "Reinforcements", 4, {"armor_pct": 14}, "When you're struck you have a 12% chance to call for help: 14% more armor for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {
    BOWLS: "A rain-wife catches the rain in a bowl, and she listens to it, and she tells you what it said. Then she's meant to pour it away. The sisters were good at the first part. There was always one that you'd want to hear again, or one that you'd rather nobody else did, and you'd carry that one down here and put a cloth over it. It adds up, over nine hundred years.",
    CUPS: "Every hall in Thunvald's got a room for the winners. This one's got a carpet. The trouble was that you'd win, and they'd bring you up here and sit you down, and you'd hear the others laughing through the floor. They'd have got the barrel open by then. Everybody stayed for about as long as you'd stay in a church, and then they'd go down and join the losers.",
    MIND: "He kept a great deal in his head, and most of it's still there. You can see where things were put down in a hurry. There's a spoon that he was very fond of. There's a key, and it might be to the whole kingdom, or it might be to the shed. The king's been dead for a long time, but you don't stop trying to think of a word because of that.",
    JAR: "The Jar House has a rule that you never open one unless you've got a use for it. They caught this one in the first year, off the top of the highest mast, on the worst night that there's ever been. It was perfect. They built it a jar as big as a chapel, and they wrote 'BEST' on it. They've been waiting for an occasion. It's had a long time to get ready.",
    KITS: "They signed for two thousand. It was all made, and it was all paid for, and the carts came on the Monday. There's a boot in here for everybody who said that they'd come. When the pool took the road, there were four hundred and six on it, and the rest had had second thoughts and gone home, and lived. Nobody's ever come back to hand in the paperwork.",
}
BOSS_LORE = {
    "The Bowl That Was Never Emptied": "It's got a cloth beside it that's never been unfolded. Somebody caught this one, and she listened to about half of it, and she put it down here without a word to anyone and went and got her coat. It's been telling the rest of it to the wall. It'd be very glad to have somebody to finish it with.",
    "The Rain She Asked For": "It'd been a dry year, and she went out on the step in her best dress and asked. You don't get a particular rain by asking, as a rule. This one came from a long way off. It came down on her, and nowhere else, and it never told her a single thing. She said that it was the nicest one she'd ever had. She couldn't pour it out.",
    "The Man Who Does the Cups": "He comes in at six, and he starts on the left. By the time that he's got to the end of the right, there's dust on the first one. He's done it for fifty years. He's been offered a cup of his own for it, and he said that he'd only have to clean it. You've left a footprint on the carpet.",
    "Everybody Who Was Ever Right": "Put enough winners in the one room, and nobody there can lose. It sounds all right. They can't play at anything, and they can't have an argument, and they've each told the story so often that it's the same story. They've run together a bit. There's one chair left, and one man in it, and he's right about absolutely everything.",
    "The Name That He Nearly Had": "It belongs to somebody he'd met twice. She'd had a yellow hat. He knew it, and he'd opened his mouth to say it, and it wasn't there, and he died about nine years later still going through the alphabet. It can feel you thinking. It's hoping that you might be the one who gets it.",
    "What He Came In Here For": "He stood in the middle of the room with his hand up, and he said, 'Now, then.' You've done it. The difference is that he was four hundred feet tall, and so it was a very big thing to have forgotten. It never got done. It's still standing where he left it, right at the back, and it's getting impatient.",
    "The Cork": "It took eleven of them to get it in, and the last one had to jump on it. It's got one job. It's kept the best bolt in the world in the bottom of a jar for four hundred years by sitting very still, and by not thinking about it. It would like you to come away from there. It'd like you not to touch anything.",
    "The Bolt That Was Too Good to Use": "Every other bolt that they ever caught has lit a lamp, or split a rock, or been let go over the sea on a feast day. This one heard about it through the glass. It's never struck anything. It's gone up and down in here, and it's looked at its own reflection, and it's practiced. It thinks that you're the occasion.",
    "The Quartermaster, Who's Got Your Size": "He'd counted it in, and he can't count it out until somebody signs. It's as simple as that. He's got a pencil behind his ear, and he's got it all laid out, and he's looking at you over the counter with his head on one side. You could tell him that the war's off. He'd want to see that in writing.",
    "The Army That Never Turned Up": "It's a uniform for everybody who thought better of it. They hang very straight. They've drilled every morning, with nobody inside them, and they've got it perfect, and nobody's ever told them that it was for nothing. When you walk out in front of them you can hear all of the buttons turn round. They think that you've come to lead them.",
}
