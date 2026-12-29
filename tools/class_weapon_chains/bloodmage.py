"""The Bloodmage's: Sanguithar. Seven brothers and sisters shared a curse out between them, and the youngest gave hers back."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "bloodmage", "Bloodmage", "The Seventh Share"
FI, SS, DE = "Fenris Isle", "Silverpine South", "Deadwind East"
START = {"item_id": "clwq_seven_cups", "name": "Silver Cup, One of Seven", "icon": "qi_chalice",
         "description": "There's a seven on the bottom of it. However well you wash it, there's a drop of red in it again by the morning."}
PEOPLE = [
    who("rosamund", "Rosamund Vantalle", SS, 84, 98, "human", "female", "human/female/earth_w9", "Come in before the moon does. You can hang your coat on the big one. He doesn't mind."),
    who("casimir", "Casimir Vantalle", FI, 80, 36, "human", "male", "human/male/earth_m21", "Stay on that side of the fire, please. It's for your sake, and it isn't that I don't like you."),
]
FORMS = [
    form("moon_debt", "Accursed", "Sanguithar, the Moon's Debt", "main_hand", "sword_1h", "melee_dps", ("gear_epic_sword_1h_3", .62, 1.0, 1.0), {"agility": 60, "stamina": 30}, {"crit_chance_physical": 36, "attack_power": 34},
         lambda g: proc("crit", 22, 4, f"Your critical strikes have a chance to call in the Moon's Debt: you attack again at once, and gain {round(66 * g)} Agility for 3 turns.",
                        buff("moon_debt", "The Moon's Debt", 3, agility=round(66 * g)), extra_attack=True),
         "It's always a bit sharper on the bright nights."),
    form("house_that_stands", "Eternal", "Sanguithar, the House That Stands", "main_hand", "sword_1h", "tank", ("gear_epic_sword_1h_3", .98, .9, .85), {"agility": 44, "stamina": 52}, {"dodge_rating": 26, "defense_rating": 26},
         lambda g: proc("damage_taken", 15, 5, f"When you're hit, the family has a chance to share it out: you heal for {round(420 * g)}, and gain a ward that absorbs 6% of your maximum health for 3 turns.",
                        ward("shared_out", "Shared Out", 3, .06), heal_flat=round(420 * g)),
         "There's seven of us in here, dear. You'll have to do better than that."),
    form("open_vein", "Sanguine", "Sanguithar, the Open Vein", "main_hand", "sword_1h", "ranged_dps", ("gear_epic_sword_1h_3", .99, 1.4, 1.1), {"agility": 62, "stamina": 26}, {"crit_chance_physical": 40, "hit_rating": 18},
         lambda g: proc("crit", 20, 4, f"Your critical strikes have a chance to open the Vein: Shadow damage over 5 turns equal to 80% of your attack power, and 30% of the hit comes back to you as health.",
                        dot("open_vein", "The Open Vein", 5, "shadow", .8, attack=True), leech_pct=.3),
         "Everything that's owed gets paid. It isn't fussy about whose."),
    form("given_cup", "Fleshweaver", "Sanguithar, the Given Cup", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_1", .97, 1.2, 1.1), {"intellect": 40, "spirit": 26, "stamina": 22}, {"healing_power": 138},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to pass the Cup: the ally's healed over 4 turns for 100% of your healing power, and up to 2 others are healed for 30% as much.",
                        hot("given_cup", "The Given Cup", 4, 1.0), splash_heal={"pct": .3, "max_targets": 2}),
         "She said that it was only blood, and that she'd got plenty."),
]
QUESTS = [
    step(ID, 1, "One of Seven", SS, None, "rosamund",
         "It's a good silver cup, the sort that comes in a set. There's a crest on the side, a house with seven windows, and a number seven underneath.\n\nYou know what that drop in the bottom is. You could pick it out of a crowd. It's cursed blood, and it's old, and it isn't a wolf's and it isn't quite a person's. The house in the crest is in Pyrewood Village.",
         [talk("clwq_seven_cups", "Take the silver cup to the house with seven windows in Pyrewood Village, in Silverpine South")], "It hums a little in your bag, the way that a glass does when somebody sings.",
         "That belongs to Perpetua. Where on earth did you find that?\n\nI'm Rosamund Vantalle. I'm the second eldest. I'd shake hands, but it's nearly dark, and I get a bit bristly.\n\nThere were seven of us, and the curse was only ever meant for Father. When he died it had to go somewhere, and it would have killed whoever got it. So we got out the good cups, and we shared it. A seventh each. You can live with a seventh. You shed, and you go off garlic. And then one night, eleven years ago, the baby of the family gave hers back."),
    step(ID, 2, "Up on the Isle", FI, "rosamund", "casimir",
         "You can't give a seventh back. It's got to be somebody's. Perpetua went off in the night with her cup, and in the morning all of ours were empty. All six of us were as human as you like! We danced around the kitchen. It was a week before anybody thought to ask what that meant.\n\nShe'd taken all of it, you see. The entire curse. And she's never come home.\n\nCasimir went to look for her. He's on Fenris Isle. He stopped writing, and then in the spring my cup started to fill up again.",
         [look(FI, "Follow Casimir's trail around Fenris Isle", [
             (129, 78, 6, "There's a fire with six good chairs around it. They've been carried here from a house, one by one, over the water. Five of them have never been sat in."),
             (81, 108, 7, "The pack at Bloodmoon parts to let you by. There's something written on the lintel of the hall in claw marks, very neatly. \"She isn't here. Please stop bringing us soup.\"")])],
         "Take a scarf for him. He won't ask, but he'll want one.",
         "Is that from Rosa? She's put the initials in.\n\nIt's coming back to all of us. That means she's giving it up again, a bit at a time, and she'd never do that if she could help it. Somebody's draining her. He's drawing it off her like wine from a barrel, and we're getting the drips.\n\nI know who. He used to come to the house, when I was a boy. He called himself the family physician. He wasn't ever interested in making Father better."),
    step(ID, 3, "The Family Physician", DE, "casimir", "casimir",
         "Doctor Radomir Sangrave. He told us all that he was very sorry. He asked if he could have a drop from each of us, for his studies.\n\nThere's a whole curse in one person, now. It'd be worth more than a kingdom to somebody who wanted to live forever and didn't care what it did to the furniture. He had a hunting lodge once, out in Deadwind, on the Ashen Rise. I can't go inside. I can smell her in it, and I don't trust myself.",
         [look(DE, "Search Doctor Sangrave's old lodge on the Ashen Rise, in Deadwind East", [
             (100, 92, 6, "There are eleven years of glass bottles on the shelves, one for each night, and every one's labeled in the same tidy hand. They get paler as they go along."),
             (106, 88, 6, "There's a small bed with straps on it. On the wall beside it, at the height that somebody could reach lying down, there are six names, scratched over and over again. She'd been counting them, so as not to forget which ones she was doing it for.")])],
         "If there's a coat there with yellow buttons, then it's hers.",
         "She counted us?\n\nI thought that she'd got tired of us. I thought that for a whole year, and I said it to Rosa, out loud, at dinner.\n\nHe'll have moved her. He's got to be somewhere that nobody would think twice about a cellar full of blood."),
    step(ID, 4, "Something of Father's", "Scholomance", "casimir", "rosamund",
         "You can't cut a curse out of somebody with a scalpel. He's tried it. But Father had a blade. It was made for the first of us who ever had it, by the one who gave it to him, and it's called Sanguithar. It doesn't care which hand it's in. It just makes sure that what's owed gets shared.\n\nJandice Barov bought it at the estate sale. She's down in Scholomance, and she's got it on her wall. She only comes out from behind her own illusions when the whole place is in session.",
         [boss_down("Jandice Barov", "Scholomance", "scholomance", heroic=True), fetch("clwq_sanguithar")],
         "She'll split herself up into a lot of Jandices. Hit the rude one.",
         "Oh, I remember that! It hung over the stairs. We were never, ever allowed to touch it, and Perpetua used to slide down the banister underneath it with a tray.\n\nIt's gone dull. It hasn't tasted a promise in years."),
    step(ID, 5, "Hers to Give", "The Fallen Bluff", "rosamund", "rosamund",
         "It has to be quenched in blood that was given. It can't be taken or bought, or it'll turn on you. That's what it's for.\n\nThere's a horror on the Fallen Bluff that they call Ixaveth, the Mother of Hooks. She's taken from everybody. But I'm told that there's one phial that she keeps by itself on a string, and she can't open it. It's from a young tauren who walked up and offered his, if she'd let his village go by. She did it, too. She's never known what to do with it since. Go and fetch it, would you?",
         [boss_down("Ixaveth, Mother of Hooks", "The Fallen Bluff"), fetch("clwq_given_blood")],
         "I'll have the others here by the time you're back. I've written to all five.",
         "It only wants one drop, down the middle, and it's gone right in.\n\nEverybody's come home. Casimir's in the kitchen, and he's let them hug him. We've got the cups out.\n\nAnd I know where he's taken her. It was Tobias who saw it, he does the post. There's a doctor who's just taken rooms on Fenris Isle, right in the middle of the pack. He'd hidden her in the one place that smells of nothing but us."),
    step(ID, 6, "The Seventh Share", FI, "rosamund", "casimir",
         "He's got a ward on himself. There are three of his own patients around him, all full of her blood, and they hold it up between them. If you knock one down, the other two will have him back on his feet in no time. You've got to bring all three down together, and then he's got nothing to hide behind. He'll make more. You do it again.\n\nTake your friends, and take us. We'll be in the yard with the cups. When he's down, you put Sanguithar in the middle of the floor, and we'll do the rest. We've done it before.\n\nIt'll be a seventh each. That's all it ever needed to be. You can live with a seventh.",
         [fight("clw_family_physician", "Stop Doctor Sangrave with your party at Bloodmoon Village, on Fenris Isle")],
         "Tell her that it's Rosa, and that I'm not cross about the tray.",
         "She was so light. I carried her out, and she opened one eye, and she said, \"You've got fat.\"\n\nWe did it in the yard, with the moon coming up. We all drank, and then for a bit nobody said anything, and then Tobias's ears went, and we laughed until we had to sit down.\n\nShe's asleep in one of my chairs. There are seven of them now. It turns out that I'd only brought six, so I'm on a bucket.\n\nYou'd better take the blade. It's paid us. It'll share out whatever you give it, so it's a debt, or a wall, or an open vein, or a cup, depending on which of us you ask. She'd like it to be the cup. She said that you looked like you could do with a drink."),
]
DROPS = {
    "Jandice Barov": ("clwq_sanguithar", "Dull Sanguithar", "It's been dusted by somebody who didn't like touching it.", 1.0, "cb_bone_shard"),
    "Ixaveth, Mother of Hooks": ("clwq_given_blood", "Phial That Was Offered", "She'd tied it with a bow.", 1.0, "qi_vial"),
}
CREATURES = {
    "Doctor Radomir Sangrave": ("humanoid_caster", 61, 2.4, "sm_boss_bloodmage", "boss", "shadow", ["Doctor's Lancet", "Bedside Manner", "One for Himself"], "The Whole Bottle"),
    "Sangrave's Patient": ("humanoid_warrior", 60, 1.3, "db_razorclaw_the_butcher", "warrior", "physical", ["Hospital Gown and Claws", "Bites the Hand", "Feels Much Better"], None),
}
TUNE = {"Doctor Radomir Sangrave": (2.0, 2.0)}
FIGHTS = [
    dict(id="clw_family_physician", zone=FI, at=(82, 104), radius=6, level=60, trial="wards", where="Bloodmoon Village", tune={"health": 2.2, "damage": 4.6}, waves=[["Doctor Radomir Sangrave"]], keepers=["Sangrave's Patient"] * 3,
         intro="There's a man in a red coat at the end of the hall, rolling down his sleeves. Behind him somebody very pale's strapped to a chair. \"Visiting hours are over,\" says Doctor Sangrave. \"Gentlemen, if you wouldn't mind?\"",
         won="The bottles go, all along the wall, one after another. In the yard there are six people holding up silver cups. You put the blade down in the middle of the floor, and it starts to sing.",
         trial_words={"title": "His patients", "ward_name": "Doctor's Orders", "open_name": "Nothing to Hide Behind", "open_title": "The doctor", "back": "The others prop {who} up, and he's on his feet again!", "open": "All three of them are down, and there's nothing between you and the doctor!",
                      "again": "Sangrave snaps his fingers, and three more get up off their beds."}),
]
