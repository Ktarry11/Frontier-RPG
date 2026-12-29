"""The Witch Doctor's: Jin'thala. A loa so small that she's only ever had one believer at a time, and the last one's just been to her own funeral."""
from tools.class_weapon_chains import boss_down, curse, dot, fetch, fight, form, hot, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "witch_doctor", "Witch Doctor", "The Smallest Loa"
HE, AR, FC, SS, BD = "Hinterlands East", "Arathi West", "The Forgotten Coast", "Southern Stranglethorn", "Badlands South"
START = {"item_id": "clwq_thumb_mask", "name": "Mask for a Thumb", "icon": "cb_bone_charm",
         "description": "It's carved from a peach stone. If you put it on your thumb, it clears its throat."}
PEOPLE = [
    who("zalamae", "Old Zalamae", HE, 180, 134, "troll", "female", "troll/troll_w9", "I'm dead, as it happens. It was a lovely service. Sit down, sit down."),
    who("roko", "Roko the Mask-Cutter", SS, 36, 14, "troll", "male", "troll/troll_m8", "I'll do you a tiger for six silver. I don't do small ones. Nobody buys the small ones."),
]
FORMS = [
    form("good_soup", "Brewing", "Jin'thala, Who Made the Soup", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_3", .28, 1.1, 1.05), {"intellect": 40, "spirit": 28, "stamina": 18}, {"healing_power": 138},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to pass the soup around: up to 3 other allies are healed for 30% as much, and the first is healed over 4 turns for 85% of your healing power.",
                        hot("good_soup", "A Bowl of Soup", 4, .85), splash_heal={"pct": .3, "max_targets": 3}),
         "She'll ask you if you've had enough, and there isn't a right answer."),
    form("quick_shadow", "Shadowhunting", "Jin'thala, Who Went Ahead", "main_hand", "mace_1h", "ranged_dps", ("gear_epic_mace_1h_3", .74, 1.0, 1.0), {"agility": 46, "intellect": 26, "stamina": 20}, {"crit_chance_physical": 28, "attack_power": 44},
         lambda g: proc("crit", 22, 4, f"Your critical strikes have a chance to send your shadow in first: {round(320 * g)} Shadow damage, and the target takes 5% more damage from everybody for 3 turns.",
                        curse("shadow_first", "Your Shadow Got There First", 3, damage_taken_pct=.05), damage_flat=round(320 * g), school="shadow"),
         "She's small enough to go through a keyhole. She has, and she'll tell you what they were saying."),
    form("pins", "Voodoo", "Jin'thala, Who Kept the Pins", "main_hand", "mace_1h", "ranged_dps", ("gear_epic_mace_1h_3", .86, 1.0, 1.0), {"agility": 26, "intellect": 46, "stamina": 20}, {"crit_chance_spell": 24, "spell_power": 78},
         lambda g: proc("damage_cast", 16, 5, "Your damaging spells have a chance to use a pin: Shadow damage over 5 turns equal to 125% of your spell power, and the target deals 6% less damage while it's in.",
                        dot("a_pin", "One of Her Pins", 5, "shadow", 1.25), curse("stitch", "A Stitch in the Side", 5, damage_dealt_pct=-6)),
         "She only ever does it to people who deserve it. She keeps a list, and there's a ribbon in it."),
]
QUESTS = [
    step(ID, 1, "It Clears Its Throat", HE, None, "zalamae",
         "You know your loa. There's the panther, and the hawk, and the big snake, and you know what each of them likes for dinner. You put this one on your thumb, and it coughed, and a very small voice said, \"Hello. I don't suppose that you've got anybody?\"\n\nShe's not in any of the songs. But she did tell you where she came from. There's a grave on the hill above Revantusk, with fresh flowers on it.",
         [talk("clwq_thumb_mask", "Take the little mask to the grave above Revantusk, in Hinterlands East")], "\"Oh, good,\" says your thumb. \"I like a walk.\"",
         "You've brought her back! Hello, my love. I'm sorry about all that. I didn't mean to go off without you.\n\nThis is Jin'thala. She's a loa. She's the loa of about that much. If you've lost a needle, she'll find it. If the baby won't settle, she'll go in and hum. She's only ever had one person at a time to believe in her, and for seventy years it was me.\n\nAnd I've died. I went very comfortably. But I hadn't got anybody to hand her on to. A loa with nobody goes out in nine days, and it's been six."),
    step(ID, 2, "Who'd Have Her?", SS, "zalamae", "roko",
         "She's proud, she won't ask. She'll tell you that she's fine. You'll have to ask for her.\n\nTry Roko, in Stranglethorn, he cuts masks. He's an eye for a face. And stop off in Arathi on the way, at Witherbark Hollow. My sister's lot are there. They used to leave a saucer out for the little ones. I'd like to know if anybody still does.",
         [look(AR, "Look for anybody who still leaves a saucer out, at Witherbark Hollow, in Arathi West", [
             (130, 34, 6, "There's a row of small shelves along the wall, each with a saucer. There must be forty. They're all licked clean, and there's nobody in any of them. Under each one there's a pinch of gray ash. \"That's Omi,\" says your thumb. \"That's Little Teb. That's all of my friends.\""),
             (138, 40, 6, "There's one big mask at the end, where the wall's been cleared for it. It's got gold on it. The offerings are piled up as high as your waist. When you look away from it, you hear it swallow.")])],
         "Hum to her if it gets dark. She'd never tell you, but she likes it.",
         "I said I don't do small ones. Oh, is that Zalamae's? She did that with a butter knife. That's a better bit of work than anything on this wall.\n\nI know the big mask. I cut it. A fellow came in with gold, and he wanted something that'd make folk look at it and at nothing else. His name's Vol'zerak. He's a witch doctor, he said. He said that there were too many loa, and that folk didn't know who to give their dinner to.\n\nI thought it was a joke. It was a lot of gold."),
    step(ID, 3, "What He Puts Behind It", FC, "roko", "zalamae",
         "There's nothing behind that mask, is there? I made it. I ought to know. It's only wood.\n\nSo who's eating? He said that he was off to the ruins of Isildien, to do some collecting. I didn't ask what. I've got a bad feeling, and I've got a bag of gold, and I'd swap the two of them for a decent night's sleep.",
         [look(FC, "See what Vol'zerak's been collecting at the Ruins of Isildien, on the Forgotten Coast", [
             (106, 54, 6, "He's had a fire here. There are hundreds of little masks in it, thimbles and acorns and bits of shell. He's burned them, and he's caught what came out, and there's a funnel."),
             (112, 60, 6, "He's left a few of them in a jar, for later. You take the lid off. It's only a bit of warm air, and somebody says thank you, and then it's gone. \"He's eating them,\" says Jin'thala. She's holding on to your thumbnail. \"He's eating them, and then he's wearing them.\"")])],
         "She can stop here with me if she wants. No, I didn't think so.",
         "All of the small ones. Oh, my loves.\n\nThey never did any harm. They hadn't got the size for it. There was one who only did the smell of rain.\n\nWell, there's nothing so dangerous as somebody who thinks you only need the big ones. It's day seven. She's looking a bit thin, isn't she? You can see the hill through her.\n\nI had a rattle. It was hers. They buried it with me, and then somebody dug it up."),
    step(ID, 4, "The Rattle", "Scholomance", "zalamae", "roko",
         "It'll be with the ones who dig things up. They've got a school for it.\n\nThere's a person at Scholomance called Marduk Blackpool. He stands about in the dark in there with a lot of other people's property. When the whole school's roused he puts it all on. He won't know what it is. It's a peach stone, a big one, on a stick, and it's got nine seeds in it. They were from the first tree she ever helped to grow. It was a windy year, and she held on to it.",
         [boss_down("Marduk Blackpool", "Scholomance", "scholomance", heroic=True), fetch("clwq_peach_rattle")],
         "It's got my teeth marks on it. I was only two.",
         "Give it a shake. Oh, that's a happy noise.\n\nShe's sat up! Look, she's got her color back. She's gone and got inside. She says that it's bigger than she remembers.\n\nI've been carving. I couldn't help it. I've done eleven, and I've not sold one. They're all about the size of your thumb. I thought, if there was ever anybody to put in them."),
    step(ID, 5, "Something He Can't Swallow", "The Fallen Bluff", "roko", "zalamae",
         "He'll come for her. She's the last. And he's a big fellow now, he's got a thousand of them in there. You'd want something that he can't get his mouth around.\n\nThere's a totem on the Fallen Bluff, the Totem of Mouths. They built it to eat prayers. But there's one mouth on it that's been sewn shut, right at the bottom. They couldn't make it do it. Whatever's in there wouldn't bite. I'd like that bit of wood. I'd know what to do with it.",
         [boss_down("The Totem of Mouths", "The Fallen Bluff"), fetch("clwq_shut_mouth")],
         "It's a good face, that one. I'd trust it.",
         "He's done her a handle. Hasn't he got lovely hands?\n\nIt's day nine, though. I've counted it twice. She needs somebody by tonight.\n\nI've been watching you. You've carried her up hill and down dale, and you've hummed. You turned your collar up, so that she'd be out of the wind. You've not once asked her what she could do for you.\n\nI don't suppose that you've got anybody?"),
    step(ID, 6, "The Man in the Gold Mask", BD, "zalamae", "zalamae",
         "There, that's done. Look at her glow! You could read by her.\n\nHe's at Angor Fortress, in the Badlands. He's got them in there with him, all those little ones, and he sends them out three at a time with their faces on wrong. As long as they're up, you can't lay a finger on him, he's got them all around him like a coat. So knock their masks off. They'll thank you. And when he's got none of them on him, he's only a man, and you'll have a minute before he puts on some more.\n\nGo on, the pair of you. Have you got a scarf?",
         [fight("clw_volzerak", "Unmask Vol'zerak with your party at Angor Fortress, in the Badlands")],
         "\"I'm not scared,\" says Jin'thala. \"Are you scared? You can hold my hand.\"",
         "I heard it from here! It was like somebody opening a window.\n\nThey all came out. A thousand of them! There's one who does the smell of rain, and she did it all the way up the coast, just to show that she still could. And that Roko had his bag there, with the lid open. He'd made three hundred by then. He'd not slept. They've all moved in. He's got a line out of the door, and the people in it are mostly children, and he's not charging.\n\nAnd you've got mine. I don't mind telling you that I had a bit of a cry.\n\nShe makes a good soup. She'll go on ahead, if you're not sure of the road, and don't let her sit up late with the pins. And one of these days, when you're as old as I am, you look around for somebody who hums.\n\nI'll be off now. It's nearly time for my supper, and there's a very nice young panther who's asked me to dance."),
]
DROPS = {
    "Marduk Blackpool": ("clwq_peach_rattle", "Peach-Stone Rattle", "There are nine seeds in it, and they all sound pleased to see you.", 1.0, "cb_bone_charm"),
    "The Totem of Mouths": ("clwq_shut_mouth", "The Mouth That Wouldn't", "It's got its lips pressed together. You think that it might be smiling.", 1.0, "cb_plank"),
}
CREATURES = {
    "Vol'zerak, Wearing Everybody": ("humanoid_caster", 61, 2.3, "troll_witchdoctor", "boss", "shadow", ["A Thousand Little Voices", "Look at Nothing Else", "Swallows a Prayer"], "Puts On Another Face"),
    "Small Loa, Face On Wrong": ("elemental_caster", 60, 1.1, "cs_star_wisp", "caster", "shadow", ["Smell of Burned Rain", "Loses Your Needle", "Hums It Backward"], None),
}
TUNE = {"Vol'zerak, Wearing Everybody": (2.4, 2.4)}
FIGHTS = [
    dict(id="clw_volzerak", zone=BD, at=(106, 78), radius=6, level=60, trial="wards", where="Angor Fortress", tune={"health": 2.2, "damage": 4.6}, waves=[["Vol'zerak, Wearing Everybody"]], keepers=["Small Loa, Face On Wrong"] * 3,
         intro="The mask's as big as a door, and it's very hard to look at anything else. \"There's one left,\" it says, in about a thousand voices. The rattle in your hand sits up straight. \"I know every one of those,\" says Jin'thala. \"That's Omi, on the end.\"",
         won="The mask comes down on its face with a bang. Behind it there's a man in his socks. And then the air's full of warm small somethings, all of them talking, and one of them goes past your ear smelling of rain.",
         trial_words={"title": "Faces on wrong", "ward_name": "A Coat Made of Prayers", "open_name": "Just a Man", "open_title": "Vol'zerak", "back": "He jams the mask back down on {who}!", "open": "All of the masks are off, and there's only a man in there! Now, while he's cold!",
                      "again": "He reaches into his coat, and he pulls out three more by the scruff of the neck."}),
]
