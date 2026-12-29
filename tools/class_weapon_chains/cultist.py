"""The Cultist's: Xul'aroth. You've listened to the Voice for years, and today there are two of it, and one of them's asking for help."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "cultist", "Cultist", "The Second Voice"
SD, ES, DW = "The Drowned Dunes", "The Cauldron", "Deadwind West"
START = {"item_id": "clwq_listening_shell", "name": "Black Shell", "icon": "cb_phantom_lace",
         "description": "If you hold it to your ear you can hear the Voice. If you hold it to the other ear, there's somebody else in there, whispering that you shouldn't listen."}
PEOPLE = [
    who("ombeline", "Deacon Ombeline", DW, 100, 70, "human", "female", "human/female/earth_w17", "Hush a moment. Did you hear one, or did you hear two?"),
    who("thaddeck", "Old Thaddeck", SD, 98, 66, "dwarf", "male", "dwarf/dwarf_11", "I used to preach. Then I started to listen to what I was saying."),
]
FORMS = [
    form("ruinous_whisper", "Corruption", "Xul'aroth, the Ruinous Whisper", "main_hand", "mace_1h", "caster", ("gear_epic_mace_1h_3", .8, 1.2, .95), {"strength": 24, "intellect": 40, "stamina": 20}, {"spell_power": 90, "crit_chance_spell": 18},
         lambda g: proc("damage_cast", 15, 5, "Your damaging spells have a chance to pass the Whisper on: Shadow damage over 5 turns equal to 125% of your spell power, and the target takes 4% more damage from everybody while it listens.",
                        dot("ruinous_whisper", "The Ruinous Whisper", 5, "shadow", 1.25), curse("listening", "Listening", 5, damage_taken_pct=.04)),
         "It only ever tells the truth. That's what's so horrible about it."),
    form("unlit_wall", "Dreadnought", "Xul'aroth, the Unlit Wall", "main_hand", "mace_1h", "tank", ("gear_epic_mace_1h_3", .72, .9, .8), {"strength": 26, "intellect": 18, "stamina": 52}, {"defense_rating": 34, "block_value": 44},
         lambda g: proc("block", 34, 5, f"When you block, the dark has a chance to lean in: the attacker takes {round(240 * g)} Shadow damage and deals 9% less for 3 turns, and you gain a ward that absorbs 6% of your maximum health.",
                        curse("leaned_on", "Leaned On", 3, damage_dealt_pct=-9), ward("unlit_wall", "The Unlit Wall", 3, .06), damage_flat=round(240 * g), school="shadow"),
         "Nothing's ever come through it. A few things have gone in."),
    form("answered_prayer", "Godblade", "Xul'aroth, the Answered Prayer", "two_hand", "mace_2h", "melee_dps", ("gear_epic_mace_2h_3", .82, 1.2, .95), {"strength": 152, "stamina": 64}, {"crit_chance_physical": 72, "hit_rating": 46},
         lambda g: proc("crit", 21, 4, f"Your critical strikes have a chance to be answered: {round(430 * g)} Shadow damage, and you gain {round(110 * g)} attack power for 3 turns.",
                        buff("answered", "Answered", 3, attack_power=round(110 * g)), damage_flat=round(430 * g), school="shadow", power="attack"),
         "You asked it for a sign. It's a big one, and it's got a handle."),
    form("kinder_dark", "Heretic", "Xul'aroth, the Kinder Dark", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_3", .6, .8, 1.1), {"intellect": 40, "spirit": 28, "stamina": 18}, {"healing_power": 140},
         lambda g: proc("heal_cast", 15, 4, "Your heals have a chance to bring the Kinder Dark: the ally's healed over 4 turns for 105% of your healing power, and a ward absorbs 5% of their maximum health.",
                        hot("kinder_dark", "The Kinder Dark", 4, 1.05), ward("lights_out", "Lights Out", 3, .05, healed=True)),
         "Not everything that comes for you at night means any harm by it."),
]
QUESTS = [
    step(ID, 1, "Two Voices", DW, None, "ombeline",
         "You know the Voice. You've known it for years. It's told you things that nobody ought to know, and it's been right about every one, and it's never sounded worried.\n\nIn your left ear it's telling you about the end of all things. In your right ear, very faintly, it's saying please. There's a deacon at the edge of the Dead Forest who hears it better than most.",
         [talk("clwq_listening_shell", "Take the shell to Deacon Ombeline in the Dead Forest, in Deadwind West")], "You carry it in your right hand, and it seems to calm down.",
         "You've got it too. I thought that I was going sane.\n\nIt started at the new moon. All my life there's been the one Voice, and I've got forty people who'll walk into the sea if it asks. And then it did ask. It said, walk into the sea. And underneath, there was a second one, very small, and it said, \"That isn't me. Please, that isn't me.\"\n\nI told them that I'd misheard, and we should all have some soup. But I can't go on making soup forever."),
    step(ID, 2, "The Man Who Stopped Preaching", SD, "ombeline", "thaddeck",
         "There was a prophet called Thaddeck, when I was a girl. He was the best of us. He'd stand up on a barrel, and people would weep. Then one day he got down off the barrel, and he walked off into the desert, and he never said another word about it.\n\nI think that he heard it. I think he heard the second one, twenty years before anybody else. He's out in the Drowned Dunes, near the second well. Ask him what it said to him.",
         [look(SD, "Search the Buried Town's Roofs and the Second Well, in the Drowned Dunes", [
             (60, 122, 6, "There's a chapel here with only its roof showing. Somebody's dug down to the pulpit and turned it around, so that it faces the wall."),
             (96, 68, 6, "A line of stones goes out from the well, one for every day, thousands of them. Each has a word scratched on it. If you read them in order, it's half of a conversation. \"I'm still here, and it's cold tonight, so tell me about your day.\"")])],
         "Don't tell him that he was my favorite. He'd only be embarrassed.",
         "She was the little one with the braids, wasn't she? She used to hum all the wrong bits.\n\nIt's a prisoner. That's what it told me. The Voice that we've all been listening to, the big one, with the prophecies? That's the jailer. He's a thing called Ghul'mareth. He found something old and lost in the dark, something that only ever wanted to talk to people, and he put his hand over its mouth, and he started doing its voice.\n\nIt's called Xul'aroth. It's never told anybody to walk into the sea. It was only trying to say hello."),
    step(ID, 3, "Where the Words Come Out", ES, "thaddeck", "ombeline",
         "I've talked to it every night for twenty years. It isn't much. It asks me what the stars look like. But I couldn't ever get it out, because I didn't know where he keeps it.\n\nI've worked out this much. Whenever the big one speaks, the ground shakes in the Cauldron, up on the Black Crust. There's an old listening place there, that the cults all used, before they quarreled. If there's a mouth then that's where it is. Have a look in it, and mind the teeth.",
         [look(ES, "Search the listening place on the Black Crust, in the Cauldron", [
             (44, 48, 6, "There's a crack in the lava that's exactly the shape of a mouth. There are thousands of offerings around it. Somebody's sorted out all the ones that are worth anything, and the rest have been thrown in a heap."),
             (38, 42, 6, "Behind the crack there's a chair, and a speaking horn, and a book of prophecies with the good ones underlined. There's a chain too, thin as a hair, going down into the dark. When you touch it, somebody at the other end holds very still, and then, very carefully, tugs back.")])],
         "If it tugs, then tug twice. It'll know that it's a friend.",
         "It had a book? With the good ones underlined?\n\nI've buried nine people because of that book. I told their mothers that it was for something.\n\nI'm not going to cry. I'm going to go and find a very big hammer."),
    step(ID, 4, "The Hammer With Its Name On", "Darkwhisper Gorge", "ombeline", "ombeline",
         "There is one, as it happens. The first people who ever met it made it a present. It didn't have any hands, and it wanted to know what it was like to hold something. So they gave it a mace, and they put its name on, so it'd know it was its own.\n\nThe one who took it was a demon called Ixarath, who breaks seals for a living. He's at the bottom of Darkwhisper Gorge. He's having his best seals out on the night when they're all chanting, so that's when to go.",
         [boss_down("Lord Ixarath, Breaker of Seals", "Darkwhisper Gorge", heroic=True), fetch("clwq_xularoth")],
         "I'll be here. I'm teaching them all to hum. It drowns him out.",
         "It's a lovely thing. You can see where they tried to work out how big its hand would be. They've guessed about six.\n\nIt doesn't answer, though. He's still got his hand over its mouth, and we're going to need something louder than he is."),
    step(ID, 5, "The Song That Isn't His", "The Sunless Call", "ombeline", "thaddeck",
         "There are nine singers in the Sunless Call, under the sea, and they've been taught that same voice of his. They sing it all day long and they think that it's holy. Break up the choir, and in that second when the last note stops, there'll be a silence. A real one, I mean. There won't have been one like it in ten thousand years.\n\nCatch it in the shell, and take it to Thaddeck. He's the only one of us who'll know when to let it go.",
         [boss_down("The Chorus of Nine", "The Sunless Call"), fetch("clwq_caught_silence")],
         "Don't say a word on the way home. You'd use it up.",
         "Just put it down there.\n\nIt's a good one, that. I haven't heard a silence like that since I got down off the barrel.\n\nI told it that you were coming. It went very quiet, and then it wanted to know what it ought to wear."),
    step(ID, 6, "Ghul'mareth", ES, "thaddeck", "ombeline",
         "He'll be in his chair on the Black Crust, with the horn to his lips. When we let that silence go, he'll have nothing to talk with, and he'll have to do it the hard way.\n\nHe's got a prophecy half written, and it's a bad one. If he gets to the end of it, then everybody who's ever listened to him is going to walk off the nearest cliff, and that's you too. Shout him down. Stop him in the middle of a verse, or hurt him so much that he loses the thread.\n\nTake your friends. If any of them hears a nice small voice asking them how they are, tell them to be polite.".replace("tell them to be polite", "tell them to answer it"),
         [fight("clw_false_prophet", "Silence Ghul'mareth with your party on the Black Crust, in the Cauldron")],
         "I'm going to get up on that barrel one last time. Somebody's got to tell them.",
         "He got up, and he said, \"I was wrong, and so was he, and I'm sorry, and there's soup.\" That was the entire sermon. I've never heard a better one.\n\nAnd it's out of there! It's everywhere, and it's terribly shy. It wished me good morning, and I dropped the pan.\n\nThey still want to worship it. It's asked them if they wouldn't mind just being friends. It's a bit of an adjustment for everybody.\n\nIt wants you to have the hammer. It says that it's found out what holding something's like, and it's much nicer when there's somebody at the other end. It'll whisper for you, and it'll stand for you, and it'll swing for you. But it likes it best when you're looking after somebody. You can talk to it, you know. It would like to hear about your day."),
]
DROPS = {
    "Lord Ixarath, Breaker of Seals": ("clwq_xularoth", "Mace With Six Fingerholds", "There's a name on it, in very careful letters.", 1.0, "cb_plank"),
    "The Chorus of Nine": ("clwq_caught_silence", "Shell Full of Silence", "You can't hear anything in it at all, and it's wonderful.", 1.0, "cb_pearl_storm"),
}
CREATURES = {
    "Ghul'mareth, Who Does the Voice": ("humanoid_caster", 61, 2.4, "db_lord_nightmare", "boss", "shadow", ["Borrowed Prophecy", "Hand Over the Mouth", "Louder, for the Back Row"], "The Underlined Bit"),
}
TUNE = {"Ghul'mareth, Who Does the Voice": (3.8, 3.2)}
FIGHTS = [
    dict(id="clw_false_prophet", zone=ES, at=(42, 46), radius=6, level=60, trial="ritual", school="shadow", where="the Black Crust", tune={"health": 2.5, "damage": 5.0}, waves=[["Ghul'mareth, Who Does the Voice"]],
         intro="He's sitting back in the chair with his boots up. He puts the horn to his lips, and he takes a breath, and Thaddeck opens the shell. Nothing comes out. Ghul'mareth looks at the horn, and then he looks at you.",
         won="The chain breaks. It's only as thick as a hair, and it makes a noise like a cathedral falling down. In the quiet afterward somebody clears its throat, for the first time in ten thousand years, and it says hello.",
         trial_words={"title": "The prophecy, verse by verse", "verse": "The Walk Into the Sea", "verse_done": "He gets the whole verse out, and your feet start to move by themselves!", "verse_stopped": "You've shouted him down! He's lost the thread!", "hurt": "He bites his tongue, and he has to say that part again.",
                      "ends": "The prophecy ends, and every step that you take's the wrong way!", "rage_name": "Believing It Himself"}),
]
