"""The Guardian's: Bastivar. Eleven people held a stair for a city that was told they'd run away."""
from tools.class_weapon_chains import boss_down, buff, curse, fetch, fight, form, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "guardian", "Guardian", "The Eleventh Shield"
VM, FF, AB = "The Veyrward March", "The Fading Firmament", "The Ascendant Bastions"
START = {"item_id": "clwq_shield_boss", "name": "Shield Boss With a Number", "icon": "cb_ranger_badge",
         "description": "It's stamped ELEVEN. The other side's been polished flat by somebody's thumb, over a good many years."}
PEOPLE = [
    who("oswin", "Quartermaster Oswin Hale", VM, 138, 98, "aetherian", "male", "aetherian/aetherian_m9", "Name, number, and what did you break? It's always something."),
    who("perrin", "Perrin Vause", FF, 100, 196, "aetherian", "male", "aetherian/aetherian_m17", "I'm only the lamplighter. I've only ever been the lamplighter."),
]
FORMS = [
    form("sand_and_roar", "Gladiator", "Bastivar, the Sand and the Roar", "two_hand", "mace_2h", "melee_dps", ("gear_epic_mace_2h_1", .1, 1.2, 1.1), {"strength": 152, "stamina": 68}, {"crit_chance_physical": 76, "hit_rating": 40},
         lambda g: proc("crit", 20, 4, f"Your critical strikes have a chance to bring the crowd to its feet: you attack again at once, and gain {round(100 * g)} attack power and {round(26 * g)} Haste Rating for 3 turns.",
                        buff("sand_and_roar", "The Roar", 3, attack_power=round(100 * g), haste=round(26 * g)), extra_attack=True),
         "They came to see a fight. It'd be rude to disappoint them."),
    form("raised_standard", "Inspiration", "Bastivar, the Raised Standard", "two_hand", "mace_2h", "melee_dps", ("gear_epic_mace_2h_1", .58, 1.0, 1.15), {"strength": 140, "stamina": 80}, {"crit_chance_physical": 60, "hit_rating": 44, "haste": 14},
         lambda g: proc("weapon_swing", 13, 5, "Your weapon strikes have a chance to raise the Standard: the target takes 6% more damage from everybody for 4 turns, and up to 2 other enemies are hit for 40% as much.",
                        curse("under_the_standard", "Under the Standard", 4, damage_taken_pct=.06), splash_damage={"pct": .4, "school": "physical", "max_targets": 2}),
         "You can see it from the very back. That's the point of it."),
    form("eleventh_shield", "Vanguard", "Bastivar, the Eleventh Shield", "main_hand", "mace_1h", "tank", ("gear_epic_mace_1h_2", .6, .9, 1.1), {"strength": 34, "stamina": 62}, {"defense_rating": 40, "block_value": 60},
         lambda g: proc("block", 36, 5, f"When you block, ten more shields have a chance to come up beside yours: you gain {round(1000 * g)} armor and a ward that absorbs 8% of your maximum health for 3 turns.",
                        buff("ten_more", "Ten More Beside You", 3, armor=round(1000 * g)), ward("eleven", "Eleven Shields", 3, .08)),
         "One's a shield, and two's a gap. Eleven's a wall."),
]
QUESTS = [
    step(ID, 1, "Number Eleven", VM, None, "oswin",
         "It's the middle out of a tower shield, and it's Caeloran work, old and heavy. The city guard stamps every shield with its bearer's number. This one's eleven.\n\nYou know the story. Everybody who's ever carried a shield up there knows it. Ten guards died holding the Emptied Stair in Lastlight, and the eleventh ran away. They don't issue that number now.",
         [talk("clwq_shield_boss", "Take the shield boss to the quartermaster at the Wall Gate, in the Veyrward March")], "You put your thumb on the back of it. It fits into the groove.",
         "Put that away! Where people can see it, honestly.\n\nI've got the register here. I've got every shield that we ever gave out. Ten of them came back from that Stair, and I hung them up myself, and we don't talk about the other one.\n\nBut look at that thing. If you'd run, you'd have dropped it. That's what you do, it weighs forty pounds. Nobody drops their shield and then goes and rubs the back of it for thirty years."),
    step(ID, 2, "The Emptied Stair", FF, "oswin", "perrin",
         "The Emptied Quarter's up in the Fading Firmament. It started to come apart, and they had one stair to get everybody out by, and there was something on that stair that wasn't going to let them.\n\nNine thousand people came down. Ten guards didn't. That's the official report, and I've always thought it was very short. Would you go and walk it? You know what a line looks like. Count the marks for me.",
         [look(FF, "Walk the Emptied Stair in the Emptied Quarter, in the Fading Firmament", [
             (55, 146, 6, "It's a good wide landing. They stood here, shoulder to shoulder, and the stone's worn where they braced. You count the heel marks. You count them again. There are eleven pairs, and they're all facing the same way."),
             (62, 152, 6, "Behind the landing there's a door to a cellar, and it's been held shut from the outside. Somebody's boot has scored a groove in the step. He'd been standing here with his back to the others, holding this door, while they held the stair."),
             (50, 154, 6, "Somebody lights the lamp on this landing. The oil's fresh. There are ten notches in the post, one for each name, and a blank space where the next would go.")])],
         "I'll keep the register open. Bring me a number.",
         "I don't know anything about it. I just light the lamps.\n\nOh, all right, sit down.\n\nI was number eleven. The captain told me to hold the cellar door. There were two hundred children in that cellar, and something was trying to get in to them from underneath. He said, \"Don't turn around, Vause, whatever you hear.\" So I didn't. I heard all ten of them. I didn't turn around.\n\nWhen it was over I opened the door and I walked the kids out. And at the bottom somebody asked me, \"Where were you?\""),
    step(ID, 3, "What Was Under the Stair", AB, "perrin", "perrin",
         "I never told them. What could I tell them? I had my back to it. It's true, isn't it? They all died, and I was looking the other way.\n\nBut I'll tell you what's been keeping me up. The thing on the stair died. The one under the door didn't. It stopped, that's all. It got tired. And last week, on the Ascent Causeway, a whole patrol went down through the paving. Go and see if the edges are smooth. If they're smooth, then I know what it is.",
         [look(AB, "Look at the hole in the Ascent Causeway, in the Ascendant Bastions", [
             (160, 142, 6, "It's as wide as a cart, and it goes straight down, and the edges are as smooth as a bowl. Down at the bottom, a long way off, something's knocking. It knocks four times, and then it waits, as if it was at a door."),
             (166, 136, 6, "There's a shield here, brand-new, with a neat round piece bitten out of it. It belonged to somebody who'd been a guard for eleven days.")])],
         "If it knocks, for heaven's sake don't knock back.",
         "It's smooth, and it's four knocks.\n\nThat's it, then. That's the Undermost. It's been working its way along under the city for thirty years, trying every door. It wants the other side of that cellar. There's a school there now.\n\nI'm sixty-one, and I've got a bad hip and a ladder. But I know how it pushes."),
    step(ID, 4, "The Captain's Mace", "The Ascendant Spire", "perrin", "oswin",
         "Captain Bastivar had a mace. He used to bang it on his shield to keep us in time. If you could hear it then you knew where the line was. I could hear it through that door right up to the end.\n\nThe Ascendancy took it for a trophy. It's on the wall behind Exarch Lucan Thessaly, at the very top of the Spire. He gives speeches in front of it about sacrifice. He's at his worst when the whole garrison's turned out to listen.\n\nTake it back to Oswin. He was a good lad, the captain's nephew. I don't suppose he remembers me.",
         [boss_down("Exarch Lucan Thessaly", "The Ascendant Spire", heroic=True), fetch("clwq_captains_mace")],
         "If he starts on about duty, you've got my permission to interrupt.",
         "That's my uncle's. That's got my tooth marks on it, I was two.\n\nYou're certain that it was eleven pairs? And there was a door?\n\nI've got the drawings of that quarter. I've had them for thirty years. There's a cellar marked, right there on the landing, and I never thought to ask who was minding it. I hung up ten shields, and I left a hook empty, and I told people it was because he didn't deserve it."),
    step(ID, 5, "Something That Doesn't Give", "The Underforge of the First House", "oswin", "perrin",
         "It's cracked, down the middle. I could rivet it, but he'd want it done right.\n\nThere's a gate thane in the Underforge called Skarnvald. He's been standing in front of the same door for longer than there's been a Caelora, and nobody's ever got past him who didn't go through him. He's got a rivet in his breastplate that they say was the first one that anybody ever made. You put that through this, and it'll stay put.\n\nThen take it to Perrin. And would you ask him if he'd come down here? I've got to fill in a form, and I can't do it by myself.",
         [boss_down("Skarnvald, the Gate-Thane", "The Underforge of the First House"), fetch("clwq_first_rivet")],
         "Salute him, before and after. He's one of ours, in a way.",
         "What does he want me to come down there for?\n\nIt's a lovely job. Listen to that. That's the note. That's exactly the note.\n\nDo you hear that knocking? It's found the cellar."),
    step(ID, 6, "Don't Turn Around", FF, "perrin", "oswin",
         "It'll come up the stair and it'll come at the door, both. There are five bars on the door. Somebody's got to stand on the landing, and I'd say all of you, and there'll be more of them the longer it goes on. Any that get by you are going to go straight for the bars, so turn them around. It sends its big ones up, one at a time. And when it's light, or it's lost its temper, then it'll come itself.\n\nI'll be on the door. I'll have my back to you. I'm not going to turn around, whatever I hear, because I know that you'll be there.\n\nBang it on your shield, would you? So that I can tell where the line is.",
         [fight("clw_emptied_stair", "Hold the landing with your party on the Emptied Stair, in the Fading Firmament")],
         "Two hundred and six, this time. I counted them in.",
         "We did it properly. We had the whole guard out, on the parade ground, and I read it from the register, and I'd crossed out the old line and put in a new one. \"All eleven of them held.\"\n\nHe didn't know what to do with his hands. And then this great big sergeant came out of the ranks, and she must have been forty, and she said, \"You had a green scarf. You told us a story about a duck.\" And then there was another one, and another one. There were ninety of them, from that cellar. Half of my guard.\n\nI've hung up his shield. The hook fits it perfectly.\n\nThe mace is for you. My uncle's name's on it, so you keep them in time. It'll work a crowd, or it'll hold up a flag, or it'll stand in a line. And he'd like you to have the number, too, if you want it. He says that it's only ever needed somebody to stand next to."),
]
DROPS = {
    "Exarch Lucan Thessaly": ("clwq_captains_mace", "Captain Bastivar's Mace", "There are small tooth marks on the pommel.", 1.0, "cb_ranger_badge"),
    "Skarnvald, the Gate-Thane": ("clwq_first_rivet", "The First Rivet", "It's a bit crooked. You can tell that whoever made it had never seen one.", 1.0, "cb_brass_fitting"),
}
CREATURES = {
    "The Undermost": ("elemental_bruiser", 61, 2.4, "ms_boss_grindstone", "boss", "physical", ["Four Knocks", "Smooth Round Bite", "Tries Every Door"], "Comes Up Under Your Feet"),
    "Undermost Knuckle": ("elemental_bruiser", 60, 1.5, "mar_boss_landslide", "warrior", "physical", ["Raps on the Stone", "Rolls Up the Stair", "Packs Itself Tight"], None),
    "Undermost Tooth": ("elemental_bruiser", 60, 1.5, "cs_rubble_elemental", "warrior", "physical", ["Grinds Down", "Chews the Step", "Worn to a Point"], None),
    "Stair-Gnawer": ("beast_basic", 60, 1.0, "cs_shardlight_bat", "beast", "physical", ["Nips at the Heel", "Drops From the Ceiling", "Gnaws the Strap"], None),
    "Stair-Shover": ("elemental_bruiser", 60, 1.0, "cs_spark_imp", "warrior", "physical", ["Pushes in Line", "Elbow of Stone", "Heads Down"], None),
}
TUNE = {"The Undermost": (2.0, 2.2)}
FIGHTS = [
    dict(id="clw_emptied_stair", zone=FF, at=(55, 148), radius=6, level=60, trial="gate", where="the Emptied Stair", tune={"health": 3.0, "damage": 7.5}, help="Bastivar's Drum",
         waves=[["Stair-Shover", "Stair-Gnawer", "Stair-Shover"]], comes=["Stair-Gnawer", "Stair-Shover", "Stair-Shover"], champions=["Undermost Knuckle", "Undermost Tooth"], boss="The Undermost",
         intro="Behind you an old man in a green scarf puts his shoulder to a cellar door, and he shuts his eyes. Under your feet something knocks four times. All the lamps on the stair go out but one.",
         won="It goes back down the stair in pieces, and the last piece knocks once, not very hard. \"Can I turn around now?\" asks the old man.",
         trial_words={"runner": "{who} squeezes past you, and goes for the cellar door!", "runs": "Going for the Door", "turned": "You've dragged it back into the line.", "bar": "A bar cracks behind you. Perrin shouts that he's still there.",
                      "lost": "The last bar goes, and the cellar door comes open.", "title": "The cellar door", "until": "until the last of them's through", "champion": ["The landing jumps. Something like a fist's coming up the stair, one step at a time.", "The next one's all teeth, and it's eating the banister."],
                      "dawn": "The stair falls in. What comes up out of the hole is as big as the landing, and it's lost its temper.", "karghul": "You bang the mace on your shield, once, and it sounds as if there are ten more of them beside you.",
                      "breaks": "The Undermost turns its back on you and leans its whole weight on the cellar door! Hurt it, and make it turn around!", "faced": "It lets go of the door, and comes for you."}),
]
