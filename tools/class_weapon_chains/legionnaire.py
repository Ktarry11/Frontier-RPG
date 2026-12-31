"""The Legionnaire's: Ferrumar. A lost legion that's still sending in its pay chits, eighty years on."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "legionnaire", "Legionnaire", "The Ninth Column"
AS, SF, SE, SR = "The Abyssal Sands", "The Shimmering Flats", "Stonetalon East", "The Salt Road"
START = {"item_id": "clwq_pay_chit", "name": "Pay Chit, Ninth Column", "icon": "cb_soil_page",
         "description": "It's for six coppers and a pair of boots. It's dated last month. The Ninth Column marched out eighty years ago."}
PEOPLE = [
    who("tessaly", "Paymaster Tessaly Orm", AS, 69, 19, "human", "female", "human/female/earth_w6", "If you want paying, it's the left-hand queue. If you want an argument, that's the left-hand queue too."),
    who("old_brannoc", "Brannoc Sill", SE, 30, 30, "dwarf", "male", "dwarf/dwarf_2", "I mend roads. The Ninth built this one. It's never needed me yet."),
]
FORMS = [
    # Kyle, 31 Dec 2026: a shield, and the line's his (a nod to Grim Dawn). The picture's his too
    form("last_word", "Requital", "Ferrumar, the Last Word", "off_hand", "shield", "tank", ("gear_epic_crafted_elementium_bulwark", .08, 1.0, 1.0), {"strength": 30, "stamina": 60}, {"defense_rating": 30, "block_value": 40},
         lambda g: proc("block", 60, 3, f"When you block, Ferrumar has a chance to answer: the attacker takes {round(260 * g)} damage and deals 8% less for 3 turns, and your Retaliation hits 25% harder for 3 turns.",
                        curse("answered", "Answered", 3, damage_dealt_pct=-8), buff("last_word", "Struck a Nerve", 3, retaliation=25), damage_flat=round(260 * g), school="physical"),
         "What do you mean taken? That sounds grim."),
    form("long_road", "Ravager", "Ferrumar, the Long Road", "two_hand", "axe_2h", "melee_dps", ("gear_epic_axe_2h_1", .05, 1.1, 1.05), {"strength": 156, "stamina": 64}, {"crit_chance_physical": 74, "hit_rating": 40},
         lambda g: proc("weapon_swing", 13, 4, f"Your weapon strikes have a chance to open the enemy to the bone: they bleed over 4 turns for 75% of your attack power, and you gain {round(30 * g)} Haste Rating for 4 turns.",
                        dot("open_to_the_bone", "Open to the Bone", 4, "physical", .75, attack=True), buff("long_road", "Marching Pace", 4, haste=round(30 * g))),
         "The Ninth cut every tree on the way with it, and one or two of the locals."),
    form("wrecking_crew", "Cataclysm", "Ferrumar, the Wrecking Crew", "main_hand", "mace_1h", "melee_dps", ("gear_epic_mace_1h_1", .04, 1.1, 1.0), {"strength": 78, "stamina": 30}, {"crit_chance_physical": 40, "hit_rating": 20},
         lambda g: proc("crit", 24, 4, f"Your critical strikes have a chance to bring the wall down: {round(380 * g)} damage to your target and 60% as much to up to 3 other enemies.",
                        damage_flat=round(380 * g), school="physical", splash_damage={"pct": .6, "school": "physical", "max_targets": 3}),
         "Every wall's a door, if you've brought enough powder."),
]
QUESTS = [
    step(ID, 1, "Six Coppers and Some Boots", AS, None, "tessaly",
         "It's a legion pay chit, and it's been filled in very neatly. You know the form. You've stood in line with one just like it.\n\nBut there isn't a Ninth Column. There was one, and they teach it to recruits. Three hundred marched into the Abyssal Sands to build a road, eighty years ago, and they never came out of the other end. So who wants boots?",
         [talk("clwq_pay_chit", "Take the chit to the paymaster at Cartfall, in the Abyssal Sands")], "It's been stamped, too. Somebody still has the stamp.",
         "Oh good, you've got one as well. That makes nine hundred and sixty.\n\nThey come every month, regular as rain. My mother had the desk before me, and hers before that, and we've kept every one. Command says they're a joke, or it's a clerk who's gone mad. But I'm a paymaster, and I can count. It was three hundred pairs of boots to begin with. This month it's forty-one.\n\nWhoever they are, there are fewer of them every year. And they've never asked for help. They only ask for boots."),
    step(ID, 2, "The Best Road in the World", AS, "tessaly", "old_brannoc",
         "Their road starts just outside. You can't miss it, because it's the only straight thing for a hundred miles. Follow it for me and see how far they got. A legion marks its own stones.\n\nThen go and see Brannoc Sill in Stonetalon East. He mends roads for a living, and he told me once that he'd found a piece of theirs, up in the mountains. That's on the other side of the world. I told him that he was drunk.",
         [look(AS, "Follow the Ninth's road along the Glasswall and out to the Long Collapse, in the Abyssal Sands", [
             (106, 70, 6, "It's a beautiful road. It's got a camber on it, and ditches. Every hundred paces there's a stone with a IX on it, and a number, and the number's how many of them were left."),
             (64, 106, 6, "The road goes straight down into the sand here, and the stones go with it. Two hundred and eighty. Two hundred and sixty. They didn't stop. They took their hats off, by the look of it, and they went on underneath."),])],
         "Mind your boots. I haven't any spare.",
         "I wasn't drunk. I'd had a drink, that's a different thing.\n\nIt's here, look. It comes up out of the mountain, straight as a ruler, and it goes over that ridge and back down into the ground. It's got a IX on it. I've followed it for years. It comes up in Arathi and it comes up in the salt. They've gone right around the world.\n\nThey were ordered to build a road to the enemy, you see. And nobody ever told them where that was."),
    step(ID, 3, "Forty-One", SF, "old_brannoc", "tessaly",
         "The last bit that I know about's in the Shimmering Flats, out by the Deep Pan. The mortar was still wet. I sat down and I waited for them, but I'm slow, and they're not.\n\nGo and have a look at it. And if you see them, for pity's sake don't salute. If you salute, you're an officer, and they'll ask you for orders.",
         [look(SF, "Find the end of the Ninth's road at the Deep Pan, in the Shimmering Flats", [
             (166, 72, 6, "Forty-one people are laying a road. They're very old, or they're something past old, and their uniforms are mostly darning. They've got a rhythm to it. A woman with a hammer looks up at you, and she looks at your boots, and you can see that she likes them."),
             (176, 78, 6, "There's a tent here with a table in it, and a pay stamp, and an ink bottle that's been filled up with salt water. Somebody's pinned their orders to the pole. \"Build until relieved.\" There's no signature. There's a claw mark.")])],
         "I'd take a stone back for the paymaster. She's never seen one.",
         "It was real all along! Oh, my poor grandmother. She used to say, \"What if it's real?\" and we'd all laugh.\n\nBuild until relieved! That isn't one of ours. I know every general's hand for a hundred years back, and there's never been one with a claw.\n\nThere's a thing in the old rolls, General Vastarr. He took command of the Ninth on the road, and nobody had ever sent him. I'd thought that it was a clerk's mistake. It wants a road, doesn't it? It can't walk anywhere that there isn't one. And it's got them to build it one to everywhere."),
    step(ID, 4, "The Column's Iron", "The Exclusion Zone", "tessaly", "old_brannoc",
         "Only their own commander can relieve them. She was Captain Ferrumar, and she's not one of the forty-one. She worked out what he was, and she got as far as the Exclusion Zone, with her shield, to warn somebody. She died in the queue.\n\nArchivist Nine had it put into storage. It's in a box with a number on it. He's never opened it. Go when they've doubled the guard, because that's when he has the boxes brought up around him, so that he can count them.",
         [boss_down("Archivist Nine", "The Exclusion Zone", heroic=True), fetch("clwq_ferrumar_iron")],
         "He'll ask you for a form. I've filled one in for you. It's very rude.",
         "You see how it comes apart? It's a shield, and there's an axe folded up behind it, and there's a hammer in the bottom. That's a legion for you. You only get to carry one thing, so you make it three.\n\nThe pin's gone, though. There's nothing holding it together but spite."),
    step(ID, 5, "A Pin That'll Hold", "The Underforge of the First House", "old_brannoc", "tessaly",
         "I could make you a pin, and it'd last for a year. This wants to last until relieved.\n\nThe Foundry Sentinel, down in the Underforge, has got one bolt in it that holds up everything else. It's never been oiled, and it's never moved. Knock the thing over, pull that out, and hit it into this with a rock.\n\nThen go by the paymaster. She's got something she wants to give you, and she won't tell me what it is. She's been crying all over the ledger.",
         [boss_down("The Foundry Sentinel", "The Underforge of the First House"), fetch("clwq_sentinel_bolt")],
         "It's the bolt that isn't shiny.",
         "It's a relief order. I've written it out properly, in triplicate. It's got the right date on it, and it's got a real signature, because I went to the Warchief's own clerk and I stood on his foot until he signed it.\n\nAnd I've got forty-one pairs of boots. They're good ones. I've been putting a pair by every month since I was nineteen.\n\nThere's a wagon outside. You carry the order, and I'll drive."),
    step(ID, 6, "Until Relieved", SR, "tessaly", "tessaly",
         "They've come up by the Broken Column, on the Salt Road. It's the last stretch. I've had a look at Brannoc's map, and if they join this one up then it's a ring, and he can go anywhere he likes.\n\nHe'll be there to see it finished. He's a stickler. He'll have an inspection. He calls somebody out by name, and it's got to be that person who answers, and nobody else. If you've been called and you don't step up, he'll have the hide off all of you. If you do, he can't stand it. Nobody's ever answered him before.\n\nI'll be behind you, giving out boots.",
         [fight("clw_general_vastarr", "Relieve General Vastarr of his command with your party at the Broken Column, on the Salt Road")],
         "They're nice boots. I had them lined.",
         "I read it out. I had to stand on the wagon. \"The Ninth Column is relieved, with thanks.\" And they put down their hammers, all forty-one, all at the same time.\n\nThe woman on the end asked me if it was a good road. I said it's the best one in the world. I said that people go to market on it. She said, \"Oh, that's nice. We did wonder.\" And she tried on her boots, and she walked up and down a bit, and then she wasn't there.\n\nThe last one signed for all of them. I've filed it. The book balances, for the first time in eighty years.\n\nThis is Captain Ferrumar's, and there's nobody left to outrank you. It's a shield if you're holding, and it's an axe if you're going forward, and it's a hammer if there's something in the way. You're dismissed, soldier, and that's an order, so go and get some lunch."),
]
DROPS = {
    "Archivist Nine": ("clwq_ferrumar_iron", "Box 4417", "It rattles, and it says \"One (1) implement, assorted.\"", 1.0, "cb_brass_fitting"),
    "The Foundry Sentinel": ("clwq_sentinel_bolt", "The Bolt That Isn't Shiny", "You've had it in your hand for an hour, and it hasn't got any warmer.", 1.0, "cb_plank"),
}
CREATURES = {
    "General Vastarr": ("humanoid_warrior", 61, 2.4, "cs_boss_gilded_commander", "boss", "physical", ["Swagger Stick", "Finds a Loose Button", "Kit Inspection"], "Has the Hide Off Everybody"),
    "Vastarr's Provost": ("humanoid_warrior", 60, 1.3, "ae_legionary", "warrior", "physical", ["Boots You in the Shin", "Reads Out Your Name", "Extra Drill"], None),
}
TUNE = {"General Vastarr": (2.4, 2.4)}
FIGHTS = [
    dict(id="clw_general_vastarr", zone=SR, at=(28, 36), radius=6, level=60, trial="challenge", waves=[["General Vastarr", "Vastarr's Provost", "Vastarr's Provost"]], where="the Broken Column", tune={"health": 2.6, "damage": 5.6},
         intro="The road stops ten paces short of its own beginning. Between the two ends there's a general, twelve feet tall and covered in medals, and when he turns his head you can see that there's nobody inside the collar. \"You're late,\" says the uniform, \"so fall in!\"",
         won="The medals come off one by one and roll away down the road. The coat stands there a moment longer. \"By whose order?\" it wants to know. Behind you, on top of a wagon, somebody unfolds a piece of paper.",
         trial_words={"title": "Called out", "nobody": "He's looking along the line", "mark_name": "Called Out by the General", "mark": "\"One pace forward, {who}!\" He wants {who} to answer him, and nobody else will do.",
                      "met": "{who} answers him, right in the medals! General Vastarr hasn't got anything to say to that!", "missed": "\"Nothing to say for yourself?\" says the General, and he takes it out on everybody!", "stagger_name": "Answered Back"}),
]
