"""The Witch Hunter's: Hexenbane. The most famous sword in the order was a present, from the wrong sort of person."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "witch_hunter", "Witch Hunter", "Who Made the Sword"
DW, VE, SN, WI, LG = "Deadwind West", "Vespermere", "Silverpine North", "Winterspring South", "The Long Gutter"
START = {"item_id": "clwq_love_letter", "name": "Letter in the Lining", "icon": "cb_cinder_script",
         "description": "You found it sewn inside an old hunter's coat. \"I've made you a sword,\" it says. \"Please don't use it on me.\""}
PEOPLE = [
    who("gessner", "Brother Archivist Emeric Gessner", DW, 90, 62, "human", "male", "human/male/earth_m19", "Lower your crossbow, please. There's a dog asleep on the other end of it."),
    who("rosamund", "Rosamund Pike", WI, 48, 28, "human", "female", "human/female/earth_w24", "If you're here to burn me, you'll have to wait. I've got bread in."),
]
FORMS = [
    form("black_plate", "Black Knight", "Hexenbane, the Black Vow", "main_hand", "sword_1h", "tank", ("gear_epic_sword_1h_2", .75, .6, .75), {"agility": 34, "stamina": 62}, {"defense_rating": 38, "parry_rating": 32},
         lambda g: proc("parry", 40, 4, f"When you parry, the Vow has a chance to answer: {round(240 * g)} Shadow damage, and a ward absorbs 7% of your maximum health for 3 turns.",
                        ward("black_vow", "The Black Vow", 3, .07), damage_flat=round(240 * g), school="shadow"),
         "He swore he'd stand between her and the door. He didn't say which side."),
    form("quiet_bolt", "Boltslinger", "Hexenbane, the Quiet Word", "main_hand", "sword_1h", "melee_dps", ("gear_epic_sword_1h_2", .55, .8, 1.0), {"agility": 72, "stamina": 28}, {"crit_chance_physical": 40, "hit_rating": 20},
         lambda g: proc("crit", 22, 4, f"Your critical strikes have a chance to have a bolt behind them: {round(340 * g)} Shadow damage, and the target's armor is lowered by {round(500 * g)} for 3 turns.",
                        curse("quiet_word", "A Quiet Word", 3, armor=-round(500 * g)), damage_flat=round(340 * g), school="shadow"),
         "It's a good idea to have the conversation first. It's quicker the other way, though."),
    form("good_dog", "Houndmaster", "Hexenbane, and the Dog", "two_hand", "sword_2h", "melee_dps", ("gear_epic_sword_2h_1", .75, .7, .9), {"agility": 152, "stamina": 66}, {"crit_chance_physical": 72, "attack_power": 90},
         lambda g: proc("weapon_swing", 13, 4, f"Your weapon strikes have a chance to bring the dog in: he bites for {round(280 * g)} damage, and the target bleeds over 4 turns for 65% of your attack power.",
                        dot("dog_bite", "Bitten by a Good Dog", 4, "physical", .65, attack=True), damage_flat=round(280 * g), school="physical"),
         "His name's Button. He's been dead since the first king of Stromgarde, and he'd still like a biscuit."),
    form("right_question", "Inquisition", "Hexenbane, the Right Question", "main_hand", "sword_1h", "melee_dps", ("gear_epic_sword_1h_2", .0, 1.2, 1.0), {"agility": 74, "stamina": 28}, {"crit_chance_physical": 34, "haste": 20},
         lambda g: proc("weapon_swing", 14, 4, f"Your weapon strikes have a chance to ask the Question: Fire damage over 4 turns equal to 80% of your attack power, and you gain {round(34 * g)} Haste Rating for 4 turns.",
                        dot("the_question", "The Right Question", 4, "fire", .8, attack=True), buff("warmer", "Getting Warmer", 4, haste=round(34 * g))),
         "It isn't \"Are you a witch?\" It's \"Who told you to ask?\""),
]
QUESTS = [
    step(ID, 1, "Please Don't Use It on Me", DW, None, "gessner",
         "It's a love letter. It was sewn into the coat on purpose, right over the heart. It's signed with an R, and there's a pressed flower in it, and it's got a hex on it that keeps it from fading. So a witch wrote it.\n\nEverybody in your order knows Hexenbane. It's the first sword, it's the one that killed more witches than the plague. They made you kiss a picture of it. And here's somebody saying that she made it.\n\nThere's an archivist who lives by himself at Deadman's Crossing. They sent him there for asking questions.",
         [talk("clwq_love_letter", "Take the letter to the archivist at Deadman's Crossing, in Deadwind West")], "You sew the lining up again. It doesn't feel right to leave it open.",
         "Shut the door. Were you followed?\n\nI found one just like it, eleven years ago. I put it in my report. I was told that there wasn't a letter, and that there'd never been an archivist, and I was given this hut.\n\nThe founder of our order was Aldric Thorne. He had a sword that could tell a witch from a woman who's only got a cat. It'd go cold for a real one. That's what it's for. It isn't to kill them. It's to stop us killing the wrong people. And who do you suppose could make a thing like that?"),
    step(ID, 2, "R", WI, "gessner", "rosamund",
         "Her name was Rosamund Pike. She's on our list. She's number one on the list, and she's never been crossed off.\n\nThey burned her house down in Silverpine, at Olsen's Farthing. I've always wanted to go and look at it. And there's a story that somebody saw her in the north, in the snow, but that was sixty years ago, and she'd have been two hundred then.\n\nTake the dog, if you like. He's very fond of people that he shouldn't be.",
         [look(SN, "Look over what's left of the house at Olsen's Farthing, in Silverpine North", [
             (28, 20, 6, "They burned it, and it's grown over with roses, and there's not a thorn on any of them. There's a dog's grave by the step. \"Here's Button, who bit the Bishop.\""),
             (34, 26, 6, "There's a forge in the cellar, a small one, for somebody with small hands. The anvil's got two sets of initials on it. There's a row of tallies on the wall, and somebody's written over it, \"People that it's let go.\" There are more than nine hundred.")])],
         "I'd knock before you go in.",
         "You've got his coat on. Turn around, would you? You've let the hem down.\n\nYes, I'm her. I'm a witch, and I'm two hundred and sixty, and I've got a bad back. I met Aldric when he came to burn me. I'd got a dog who didn't like him, and I'd got soup on, and we got talking.\n\nI made him that sword so he'd stop getting it wrong. It worked, too. He let nine hundred people go. And there was somebody in his order that it went cold for, every single time that she walked by. He told me on a Thursday. By the Friday he was dead, and the sword was gone, and she was in his chair."),
    step(ID, 3, "The Woman in the Chair", VE, "rosamund", "gessner",
         "She called herself Mother Ottilie, then. She'll have called herself other things since. She's been running your order for two hundred years. She's a witch, dear, and she's a proper bad one. She hunts the rest of us because we'd know her.\n\nShe always did like a high place with a lot of bells. I hear that there's a city like that nowadays, Vespermere, all rooftops. Go and look at the Monasteries. Look up at the windows, and count the candles.",
         [look(VE, "Look in on the Monasteries and the Bishop's Leads, in Vespermere", [
             (20, 88, 6, "There's an abbey on the roofs that isn't on the map, with your order's mark over the door. There are eighty candles in the chapel window, and one lit for each witch that's been burned this year. They're the wrong color. They're leaning toward one room, as if somebody was breathing them in."),
             (84, 18, 6, "You can see into the study from here. There's an old woman writing letters. She's got a face like somebody's favorite aunt. There's a mirror behind her, and there's nobody at the desk in it.")])],
         "If she's looking back at you, you count to three, and then you run.",
         "She signed my papers. She gave me a boiled sweet.\n\nI've burned four people for that woman. I was good at it. I said that I'd asked questions, but I didn't ask them soon enough, did I? I only started when it was a baker that I'd known as a boy.\n\nWe need the sword. If it goes cold in front of the whole order, then that's proof. I know where it is, too. It's been in the report the whole time. She'd given it to somebody who'd never look at it twice."),
    step(ID, 4, "Lent to the Crusade", "Hearthglen", "gessner", "rosamund",
         "It's in Hearthglen. She lent it to the Scarlets, as a mark of esteem. There's a High General Abbendis, who wears it on parade when she's got all of her troops turned out.\n\nIt's been cold for her for twenty years, on and off, depending on who's standing next to her. She's told people that it's drafty.",
         [boss_down("High General Abbendis", "Hearthglen", "hearthglen", heroic=True), fetch("clwq_hexenbane_cold")],
         "I'd wear gloves, because it'll be freezing.",
         "Hello, old thing. Oh, look at the state of you. They've painted you red.\n\nPut your hand on it. No, on mine as well. There, do you feel that? It's gone cold, and that's because of me. Now you let go, and you put it next to the dog. It's warm as toast.\n\nIt still knows. But they've filed off the bit on the hilt that I wrote for him. I'd better do it again. It needs doing in something that can't tell a lie."),
    step(ID, 5, "What I Wrote on It", "The Sunless Call", "rosamund", "gessner",
         "There's a thing down in the Sunless Call that's called the Shadow of Tethys. It's nothing but the truth about something very big. You can't see it, only where it isn't. If you cut a piece off, it's the blackest ink there is, and it won't write a word that isn't so. I once tried to put \"I'm over him.\" It broke the pen.\n\nI'm too old to go swimming. You bring it to Emeric, and I'll come down to him. I'll leave the bread to cool.",
         [boss_down("Shadow of Tethys", "The Sunless Call"), fetch("clwq_true_ink")],
         "It'll want to follow you home. Don't let it.",
         "She walked in with a basket. She's number one on the list, and she wiped her feet.\n\nI told her about the four. I told her all of their names. She didn't say that it was all right, because it isn't. She said, \"Well, you'd better come and help me stop there being a fifth.\" And then she wrote on the sword, and it let her, so it must be true. It says, \"He only ever wanted to be sure.\"\n\nMother Ottilie's moved the chapter. She's got wind of us. They're in the Tallows, at the Snuffed Flame."),
    step(ID, 6, "It's Gone Cold", LG, "gessner", "rosamund",
         "We've got to do it quietly. If the whole chapter wakes, they'll fight for her, and they're good people, or they think so. I don't want to hurt any more of those.\n\nShe'll have sisters on the watch. If one of them sees you, stop her, before she gets to the bell. Every time that it rings, there'll be more of them on the stairs, and if it's rung five times then we've lost.\n\nGet the old woman in front of that mirror, with the sword in your hand. Let it go cold where they can see it.\n\nThe dog's coming. I couldn't stop him. He's got something against bishops.",
         [fight("clw_mother_ottilie", "Bring Mother Ottilie to book with your party at the Snuffed Flame, in the Long Gutter")],
         "If I'm not back, there's a baker's widow in Southshore. Give her this.",
         "It frosted over. The whole blade, right up to your elbow, and every one of those girls saw it. And then they looked in the mirror, and there was nobody there. You could've heard a pin drop.\n\nThey're not going to be a chapter anymore. They've taken the sign down. Emeric's reading them my tally, all nine hundred, and he's telling them how to do it. You ask, and then you ask again, and then you say you're sorry to have bothered them.\n\nHe went to see the baker's widow. She threw a bun at him. He's going again on Friday.\n\nYou keep that. It'll stand in a doorway, and it'll have a quiet word, and it'll ask the right question. And there's a dog in it, did you notice? He's been in there the whole time, silly old thing. I had wondered where he'd got to.\n\nIt goes cold when I hold it, and that's all right. That's how I know it's still him."),
]
DROPS = {
    "High General Abbendis": ("clwq_hexenbane_cold", "Hexenbane, Painted Red", "It's a good deal colder on the side that she stood on.", 1.0, "cb_plank"),
    "Shadow of Tethys": ("clwq_true_ink", "Ink That Can't Lie", "You try to write that you weren't frightened. It won't come out.", 1.0, "cb_brine"),
}
CREATURES = {
    "Mother Ottilie, Nobody's Aunt": ("humanoid_caster", 61, 2.2, "hb_pyre_abbess", "boss", "shadow", ["Boiled Sweet", "Signs Your Papers", "Breathes In a Candle"], "Nobody in the Mirror"),
    "Sister on the Watch": ("humanoid_rogue", 60, 1.0, "priest_hooded", "warrior", "physical", ["Holds the Light to Your Face", "Goes for the Rope", "Sharp Elbow"], None),
    "Sister Off the Stairs": ("humanoid_warrior", 60, 1.1, "ad_priestess", "warrior", "holy", ["Still in Her Nightcap", "Swings a Candlestick", "Calls You a Heretic"], None),
}
TUNE = {"Mother Ottilie, Nobody's Aunt": (2.6, 2.4)}
FIGHTS = [
    dict(id="clw_mother_ottilie", zone=LG, at=(144, 134), radius=6, level=60, trial="alarm", where="the Snuffed Flame", tune={"health": 2.5, "damage": 5.0}, waves=[["Mother Ottilie, Nobody's Aunt"]], lookout="Sister on the Watch", guard="Sister Off the Stairs",
         intro="She's at her desk with her spectacles on, and she looks up, and she smiles, and she holds out a paper bag. \"Now, which of you's going to tell me who sent you?\" says Mother Ottilie. Behind her there's a mirror with a chair in it.",
         won="The frost runs up the blade, and there's a sound of eighty candles going out. In the doorway there are thirty girls in their nightgowns, and they're not looking at you. They're looking at the mirror.",
         trial_words={"title": "The chapter bell", "marks": ["All asleep", "A door creaks", "Candles lit", "On the stairs", "Everybody up"], "lookout": "A sister comes around the corner with a lantern, and she stops dead. Catch her, before she gets to the rope!", "rung": "The bell goes, and there are bare feet on the stairs!",
                      "lost": "The bell goes for the fifth time. The whole chapter's in the doorway, and she's put her spectacles back on, and she's crying. Emeric pulls you out."}),
]
