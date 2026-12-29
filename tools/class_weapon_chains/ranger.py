"""The Ranger's: Sylvarris. The last post rider's bow, and one letter that never got there."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, look, proc, step, talk, who

ID, CLASS, TITLE = "ranger", "Ranger", "The Last Letter West"
HW, AW, WN, MA, DWE = "Hinterlands West", "Arathi West", "Wetlands North", "Madderfell", "Deadwind East"
START = {"item_id": "clwq_undelivered_letter", "name": "Letter, Very Late", "icon": "cb_soil_page",
         "description": "It's been carried a long way by somebody who kept it dry. The address has worn off, all but the word \"West.\""}
PEOPLE = [
    who("arrowood", "Postmistress Ilse Arrowood", HW, 34, 128, "human", "female", "human/female/earth_w11", "We've been closed for thirty years. What've you got?"),
    who("mattern", "Old Joss Mattern", AW, 62, 100, "human", "male", "human/male/earth_m14", "I'm not deaf. I heard you coming two hours ago. You walk like a cow."),
]
FORMS = [
    form("far_shot", "Archery", "Sylvarris, the Far Shot", "ranged", "bow", "ranged_dps", ("gear_epic_bow_1", .4, 1.1, 1.1), {"agility": 50, "stamina": 14}, {"crit_chance_physical": 30, "hit_rating": 14},
         lambda g: proc("crit", 20, 4, f"Your critical strikes have a chance to find the gap: {round(330 * g)} damage, and the target's armor is lowered by {round(500 * g)} for 4 turns.",
                        curse("the_gap", "The Gap", 4, armor=-round(500 * g)), damage_flat=round(330 * g), school="physical"),
         "She'd hit an apple at four hundred paces. She'd have to go and get it herself, though."),
    form("long_ride", "Farstrider", "Sylvarris, the Long Ride", "ranged", "bow", "ranged_dps", ("gear_epic_bow_1", .02, 1.1, 1.05), {"agility": 46, "stamina": 20}, {"crit_chance_physical": 20, "haste": 12, "hit_rating": 12},
         lambda g: proc("weapon_swing", 13, 4, f"Your shots have a chance to go off at a gallop: you shoot again at once, and gain {round(32 * g)} Haste Rating for 4 turns.",
                        buff("long_ride", "The Long Ride", 4, haste=round(32 * g)), extra_attack=True),
         "The mail goes at dawn. It goes whether or not you've finished your breakfast."),
    form("short_way", "Brigand", "Sylvarris, the Short Way Home", "main_hand", "dagger", "melee_dps", ("gear_epic_dagger_1", .4, 1.0, 1.0), {"agility": 72, "stamina": 28}, {"crit_chance_physical": 40, "attack_power": 40},
         lambda g: proc("crit", 22, 4, f"Your critical strikes have a chance to cut a purse and a tendon: the target bleeds over 4 turns for 85% of your attack power, and loses 24 Haste Rating.",
                        dot("purse_and_tendon", "Cut Tendon", 4, "physical", .85, attack=True), curse("limping", "Limping", 4, haste=-24)),
         "It was for opening letters. She'd open other things with it, if they stopped the horse."),
]
QUESTS = [
    step(ID, 1, "Very Late", HW, None, "arrowood",
         "It's a letter. The seal's not broken. Somebody's carried it inside their coat for years, by the shape of it, and it's taken an arrow at some point, and they've sewn it up.\n\nThere's a post rider's stamp on the corner, a running horse. The Lordaeron post hasn't run since the war. But there's one old office that never took down the sign.",
         [talk("clwq_undelivered_letter", "Take the letter to the postmistress at the Bothy, in Hinterlands West")], "You put it in your own coat. It seems the thing to do.",
         "That's Sylva's stitching. Give me a moment. I'm all right.\n\nSylva Reyne was our last rider. When the plague came, everybody else turned their horses around, and quite right too. She'd got four hundred and twelve letters in her bags, and she said, \"They've been paid for.\" And she went in.\n\nShe delivered four hundred and eleven. I've got the receipts. They'd come in from all over, for years, in all sorts of hands. Somebody'd signed for one on the back of a wanted poster. And then they stopped. I thought that she'd finished. I hoped she had, anyway. But there's one left."),
    step(ID, 2, "Four Hundred and Eleven", AW, "arrowood", "mattern",
         "The address has gone, but she'd have known it by heart. If you follow her round, you might see where it was going. She always changed horses at Refuge Pointe, with Joss Mattern. He was sweet on her. He'd never admit it.\n\nShe used to leave a mark at every stop, so that the next rider would know the road was good. It's a horseshoe with an arrow through it.",
         [look(WN, "Find Sylva's marks at Dun Modr and Ironbeard's Tomb, in Wetlands North", [
             (150, 24, 6, "It's cut into the gatepost, low down, where you'd only see it from a saddle. There's a horseshoe and an arrow, and under it there's a date. It's fifteen years after the war ended. She'd been going all of that time."),
             (128, 70, 6, "There's another mark here, and this one's shaky. She's scratched a line of words below it. \"Something's got the bag's scent. It isn't after me. It wants the letter. Don't use this road.\"")])],
         "Take some oats. Joss never has any.",
         "You say that was fifteen years? She was here a good deal later than that, lad, or lass, I can't see so well. She was here last winter.\n\nShe'd gone gray. So had the horse. She sat right there and she said, \"One more, Joss, and then I'm done, and I'll come back and you can make me that supper.\" So I bought a chicken.\n\nShe left her bow. She'd never leave her bow. She said it was slowing her down. She meant that she couldn't draw it any more, but I didn't say anything, and she didn't either."),
    step(ID, 3, "Who It's For", MA, "mattern", "arrowood",
         "She told me one thing about that last letter. She said that it was to somebody who'd moved. She'd gone right across the world after them, and every time she got there they'd moved again. The last she'd heard, they'd gone to a dyers' town by the name of Madderfell. I'd never heard of it. I expect that it's one of those new places.\n\nThere was something following her. She'd hear it in the night, sort of flapping, like paper. Keep your ears open.",
         [look(MA, "Ask after a woman with a mailbag at Motley and the Weld Ring, in Madderfell", [
             (94, 160, 6, "They remember her. She'd stood in the square and read out the name on the envelope, and nobody'd known it. An old dyer thought about it all night, and then he ran after her. The name was his. He'd changed it, coming through. He'd never caught her up."),
             (160, 40, 6, "The horse is buried here. She's done it properly, with stones. Beside it there's a mark in the clay, a horseshoe with an arrow, and it's pointing east. There's something else as well. All around the grave the ground's covered in little scraps of torn paper.")])],
         "Tell the horse that Joss said hello. His name was Biscuit.",
         "Then we know who it's for! Tobias Weller, who's called something else now. His mother wrote it. She was on Darrow Street in Andorhal, and she'd not have had long.\n\nAnd I know what's following it. I'd hoped that it was only a story they tell the new riders. When a post office dies with letters in it, sometimes they all get up. It's called the Dead Letter. It's everything that nobody ever read. It can't bear it that one of them's going to get there."),
    step(ID, 4, "A String for the Bow", "The Royal Hive", "arrowood", "mattern",
         "Joss sent her bow along with you, did he? He'll want it back. It's not strung. She'd cut the string, so that she'd stop trying.\n\nIt was silithid silk. The only sort that's long enough comes from the big one, Resin-Mother Vex'ith, in the Royal Hive, and she won't spin it unless the whole nest's stirred up. You'd need a hundred yards. She'd have done it on her lunch hour, Sylva would.",
         [boss_down("Resin-Mother Vex'ith", "The Royal Hive", heroic=True), fetch("clwq_queen_silk")],
         "Mind the resin. It doesn't come out.",
         "That's the note that it used to make. Give it here, I've got to sit down.\n\nIt's called Sylvarris. That's elvish, she got it off some elf in a card game. She said it meant \"I'll be there.\" I looked it up after she'd gone. It means \"I'll be late.\" She'd have known that, too."),
    step(ID, 5, "Something to Aim By", "Gallery Zero", "mattern", "arrowood",
         "She couldn't see so well either, by the end. She'd a sight on that bow made out of a watch glass, and it's cracked.\n\nThey've got a lens in that Gallery Zero. It belongs to Overseer Sannoreth. He looks at people through it and writes things down. They say that you can see a man's whole address in it. Well, you've got a letter with the address worn off. I'd call that a public service.",
         [boss_down("Overseer Sannoreth", "Gallery Zero"), fetch("clwq_overseers_lens")],
         "Don't let him write you down.",
         "Hold it up, then. Hold it to the envelope.\n\nThere he is, \"Tobias Weller.\" And the rest of it's coming up now, look. It's the road to Deadwind. He left Madderfell to go after her! He's been following her all this time to get his letter, and she's been going round and round to find him.\n\nAnd she's there too. The glass doesn't lie. She's at the Broken Bridge, and she's stopped moving, and there's something all around her like snow."),
    step(ID, 6, "They've Been Paid For", DWE, "arrowood", "arrowood",
         "She'll be holding on, because she's stubborn. You go and get her.\n\nIt's fast, the Dead Letter, and it hunts. It gets nearer and nearer, and when it's on top of you it goes through everybody like a gale. So don't let it get there. Slow it, trip it, pin it to something, and it's got to start over. You've got the longest bow in the world, so use it.\n\nAnd it'll shake loose whatever's in it. They're not wicked, those letters. They only wanted reading.",
         [fight("clw_dead_letter", "Run down the Dead Letter with your party at the Broken Bridge, in Deadwind East")],
         "It'll be four hundred and twelve, if you're quick.",
         "He read it out loud. He's seventy, and he stood on that bridge in the wind and he read it. It wasn't very long. \"Dear Toby, it's washing day. The cat's had her kittens in your good hat. Come home when you can, or don't, if it's nice there.\"\n\nHe laughed until he couldn't stand up.\n\nSylva had her back against the rail. She'd got her eyes shut, and I thought, oh no. And she said, \"I'll need a signature.\"\n\nShe's at Joss's. He's burned the chicken. I've taken the sign down, and I've given it a coat of paint, and I've put it back up again. There are a hundred thousand more of them lying all over that bridge, you see, and somebody's got to sort them.\n\nShe says that the bow's yours. It'll go a long way, or it'll go fast, and there's a knife in the grip for the short cut. You know what it means, so don't be."),
]
DROPS = {
    "Resin-Mother Vex'ith": ("clwq_queen_silk", "A Hundred Yards of Silk", "It hums if you hold it tight. It's one note, and it's a good one.", 1.0, "cb_linen_thread"),
    "Overseer Sannoreth": ("clwq_overseers_lens", "The Overseer's Glass", "Everybody that you look at through it has got a neat little label.", 1.0, "cb_gem_chip"),
}
CREATURES = {
    "The Dead Letter": ("elemental_caster", 61, 2.4, "dw_book_flock", "boss", "shadow", ["Paper Cuts by the Hundred", "Not Known Here", "Reads You Aloud"], "Goes Through Everybody Like a Gale"),
    "Unopened Bill": ("humanoid_rogue", 60, 1.2, "cs_animated_ledger", "warrior", "physical", ["Last Reminder", "Folds Itself Sharp", "Sum Outstanding"], None),
    "Unsent Apology": ("humanoid_caster", 60, 1.2, "cs_lecture_phantom", "caster", "shadow", ["Never Quite Says It", "Blot of Ink", "Tears Itself Up"], None),
}
TUNE = {"The Dead Letter": (2.1, 3.0)}
FIGHTS = [
    dict(id="clw_dead_letter", zone=DWE, at=(50, 44), radius=6, level=60, trial="hunt", waves=[["The Dead Letter"]], where="the Broken Bridge", tune={"health": 3.4, "damage": 9}, torn=["Unopened Bill", "Unsent Apology"],
         intro="There's a woman with gray hair sitting against the rail with a mailbag in her arms. Around her the air's white. It isn't snowing. It's envelopes, thousands and thousands of them, and they've got a sort of a face.",
         won="The wind drops, and they all come down at once, very slowly, and they lie on the bridge like a fall of snow. One of them's landed on your boot. It's addressed in crayon.",
         trial_words={"title": "The Dead Letter's this many lengths off", "here": "On you", "bite": "It goes through everybody like a gale, and there's blood on the envelopes! It'll have to turn around!",
                      "held": "You've pinned a corner of it to the bridge! It loses {n}!", "torn": ["A whole bundle's torn loose, and it stands up, and it's got a red stamp on it!", "Something falls out of the wind, folded very small, and it starts to unfold."],
                      "lines": ["\"Is that my bow?\" says the woman at the rail, without opening her eyes. \"You're dropping your elbow.\"", "There's an old man running up the road, waving his hat, and shouting that it's him, he's Toby!"]}),
]
