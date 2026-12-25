"""Darkshore's quests, talks and scripted fights (docs/darkshore_brief.md). Read by tools/darkshore_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

T, U, A, H, F, D = "darkshore_north", "darkshore_south", "auberdine", "lamplit_house", "cliffspring_falls", "blackwood_den"
(MONA, GUS, DELANAR, PIKE, SHALDRA, CERELLEAN, NAN, ALANNDRA, VAELIS, FIZZEK, AQUINNE, PERPETUA, AMBROSE, FAELIS, SNOOK) = ("dsh_innkeeper", "dsh_shop", "dsh_smith", "dsh_horn", "dsh_harbor", "dsh_druid", "dsh_nan", "dsh_herbs", "dsh_sentinel", "dsh_boat", "dsh_priest", "dsh_tailor", "dsh_oldman", "dsh_lamps", "dsh_grocer")
NAELIN, UDA, KELANIS, WINCE, TIBBET = "dsh_light", "dsh_bones", "dsh_ranger", "dsh_salvage", "dsh_gauge"
THAELAN, INES, ANAYA, MOSS, RAKHA, DECLAN = "dsh_grove", "dsh_scholar", "dsh_anaya", "dsh_bear", "dsh_scout", "dsh_declan"

STARTER_DROPS = {"Highborne Shade": [("dsq_invitation", "Invitation, Water-Stained", "It's in a very old hand. It asks for the pleasure of the company of Cerellean Whiteclaw, at the lighting of the lamps, on an evening ten thousand years ago.", 0.2)]}
STARTER_IDS = {"dsq_invitation": "dsh_the_pleasure_of_your_company"}
FETCH_DROPS = {
    "Shingle Crawler": [("dsq_leg", "Crawler Leg", "It's as long as your arm, and it's still got some fight in it.")],
    "Dark Strand Cultist": [("dsq_lens", "Piece of the Great Lens", "It's curved, and it's as clear as water. You can see your own thumb through it, a good deal bigger.")],
    "Highborne Shade": [("dsq_spoon", "Silver Spoon of Ameth'Aran", "There's a moon on the handle. It's been polished every day for ten thousand years.")],
}
CALLED = {"Shingle Crawler": "crawlers", "Moonstalker Prowler": "moonstalkers", "Thistle Bear": "bears", "Cliffspring Fisher": "fishers", "Dark Strand Cultist": "cultists", "The Pale Moonstalker": "pale", "Old Limpet-Back": "Limpet-Back",
          "Highborne Shade": "shades", "Fog Stalker": "stalkers", "Raging Grizzly": "grizzlies", "Blackwood Warrior": "warriors", "Blackwood Shaman": "shaman", "Reef Crawler": "crawlers", "The Lady With the Lamp": "Lady", "Longtooth of the Spit": "Longtooth",
          "Servant Who Stayed On": "servants", "Guest, Late for Dinner": "guests", "Watchman of Ameth'Aran": "watchmen", "Hound of the House": "hounds", "Lamp-Mist": "mist", "Housekeeper Ysille": "Ysille", "The Evening Choir": "choir", "Watch-Captain Theladris": "Theladris", "The Held Breath": "breath",
          "Weir-Builder": "builders", "Cliffspring Diver": "divers", "Lady Vesthra of the Weir": "Vesthra", "Blackwood Den-Guard": "guards", "Sleepless Pathfinder": "pathfinders", "Den-Mother Urshka": "Urshka"}

FIGHTS = {
    "dsh_burn_it_off": dict(zone="Darkshore North", at=[38, 108], radius=5, level=17, waves=[["Highborne Shade", "Highborne Shade", "Fog Stalker"], ["Dark Strand Cultist", "Dark Strand Cultist", "Fog Stalker"], ["Highborne Shade", "Highborne Shade", "Fog Stalker", "Fog Stalker"]], where="the foot of the light on Keeper's Point",
                            intro="Naelin puts the flame to the wick, and he stands back. It catches, and it's so bright that you can see the bones in your own hand. All along the point the fog pulls away from it, and there are people standing in it, and they don't want to go.",
                            between=["The light goes around, and you can see fifty yards of open water. You haven't seen fifty yards of anything since you got here. Something's coming up the path behind you, and it's chanting.", "There's a star. There's only the one, straight up, and Naelin says a word under his breath that they don't teach at the temple. The last of the fog's coming in off the land, all at once."],
                            won="It goes out like a tide. It slides down off the point, and it goes over the shingle, and it's gone, and there's the sea. There's miles and miles of it.\n\nThere's a ship on it. She's a mile out, with her sails in rags, and she's got three small boats tied on behind her. Somebody on the deck's holding a tin horn, and he's looking straight at the light, and he's forgotten to blow it."),
}

TOPICS = {
    "dsh_who_answers": {
        "echo": ("\"It's an echo off the cliffs.\"", "Leander thought so too, for the first night. An echo gives you back what you said. He sounds one long note, and it answers with three short ones."),
        "naga": ("\"The naga have found themselves a horn.\"", "They have horns, and they're made of shell, and they sound like something being sick. I know every noise that comes off that water. I've had nothing else to do."),
        "ferry": ("\"The Silverwake carried a tin horn, for the harbor. It's three short for 'coming in'.\"", "Three short.\n\nThree short, for 'I am coming in, make ready the lines'. I taught them that myself. I stood on this pier with a class of nine, and I made them do it until the gulls left.\n\nIt's been three years. They had food for two days. I had a sister on that ship, and I've had her name in this book, and I've never let myself put my hand over it.\n\nThey're out there. They're going up and down in the fog, and they're listening for a harbor. We've been telling them where we are every four minutes, and it isn't enough. They need something to steer by. They need the light."),
        "tree": ("\"It's coming from the Tree.\"", "Nobody's seen the Tree for three years. I won't tell you that it's there, and I won't tell you that it isn't. I'll only tell you that it never had a horn."),
    },
    "dsh_good_evening": {
        "revenge": ("\"You're angry. You want somebody to pay for it.\"", "With whom would I be angry? She's been at the bottom of the sea for ten thousand years, and I'm told that it hasn't agreed with her."),
        "lost": ("\"You don't know that you're dead.\"", "I'd wondered if you were going to mention it. Yes. I know. I had it explained to me by a woman with a small brush, and she cried a good deal more than I did."),
        "stand": ("\"It's the fog. You can stand up in it. When it goes, so do you.\"", "That's it exactly. You're quicker than the gentleman with the notebook.\n\nThere was nothing, and then it was a Tuesday, and there was a mist coming in off the sea, and I found that I had hands. We all did. So the house has kept it going. There's a breath down there in the well, everybody's last one, and they let it out a little at a time.\n\nI ought to tell them to stop. I know about the ship. He told me. He sat there on his bench, and he told me that there are sixty people out on the water who can't find their way home, and he didn't ask me for anything.\n\nI've had three years of evenings. It's more than most people are given twice."),
        "orders": ("\"Somebody's making you stay here.\"", "Nobody's ever made me do anything. My mother would be glad to tell you about it. She's in the dining room."),
    },
    "dsh_what_do_you_say": {
        "rest": ("\"Tell them to rest.\"", "They've had ten thousand years of rest. One of them told me that it was very dull, and asked what was on."),
        "name": ("\"Ask them their names.\"", "Their names.\n\nWe say the same prayer for all of them. 'For those who were lost at Ameth'Aran.' It's a beautiful prayer. I've said it every year of my life, and I've never thought to ask who they were.\n\nThere's a girl who comes as far as the gate. She stands there with a tray. I've been walking around her.\n\nI'm going to go out there with some paper, and I'm going to start with her."),
        "sorry": ("\"Tell them that you're sorry.\"", "I tried that. She said, 'Whatever for?' and she asked me if I'd mind moving off the rug. There wasn't a rug."),
        "nothing": ("\"I shouldn't say anything at all.\"", "That's what I've been doing. I'm four thousand years old, and I've been hiding from a housemaid."),
    },
}

QUESTS = [
    # ================================================================ three short
    Q("dsh_off_the_boat", "Off the Boat", FIZZEK, "Ratchet-Run", 13, 15,
      "Mind the gap! There's always a gap! Welcome to Auberdine, it's a lovely town, and you'll have to take my word for it, since I've only ever seen the first nine feet. I've got a crate of tea here for the inn. They get through more tea on the south side of this harbor than the whole of Kalimdor. "
      "I'd run it up myself, but I've got to turn her around before the horn goes, or I'll lose my place. Could you take it to Mona Careen for me? She's got the big wooden house with its feet in the water.",
      [deliver("dsq_tea", "Take the crate of tea to Innkeeper Mona Careen, in Little Mercy")],
      "It's straight up the pier, and then it's to your right. If you get wet, you've gone too far.",
      "Oh, you darling. That's the good stuff, too. Get in here by the stove, I'll not have you dripping on the step.\n\nSo you'll be wondering. We're from Newfoundland, all of us on this side. We went to our beds there on the Monday, and we got up here on the Tuesday, houses and wharf and all, in the same fog that we'd gone to bed in. The elves came across to see what we were. My mother gave them a scone.\n\nThat's three years ago. It hasn't lifted since. If you want something to do, then go and see Leander, out on the pier. He's got it into his head that something answered him.",
      A, turn_in_npc_id=MONA, nxt="dsh_the_horn", grant_items=carry("dsq_tea", "Crate of Tea", "It says 'THIS WAY UP' on the bottom.")),
    Q("dsh_the_horn", "Leander's Horn", PIKE, "Horn-Keeper's", 13, 15,
      "I sound her every four minutes. I've done it for three years, me and the two boys turn about, day and night. We had three dories out on the water the morning that it happened, that's nine men, and the elves had their ferry out. So you keep a horn going. You don't stop because you're tired. My trouble is that the crawlers have got in under the pier. "
      "They go for the pipe, they like the hum of it, and last night they'd bitten it through, and I was eleven minutes mending it. That's eleven minutes when somebody was listening, and there was nothing. If you'd go up the Long Strand and thin them out, then I'd sleep. I'd stand here and I'd sleep.",
      [kill("Shingle Crawler", 6, zone=T)],
      "Go out by the north gate and keep left until your feet get wet. They'll come up out of the stones at you, so watch where you're standing.",
      "That's quieter already. I can hear myself think, and I'm not sure that I care for it.\n\nI'll tell you what I told Mona. It was about a month back, at the bottom of the night. I gave her the one long pull, and I let go, and I was reaching for my tea. And it came back over the water, from a long way out. It was three short ones.\n\nI thought that it was the cold. But I've heard it on nine nights since. I've written them down.",
      A, nxt="dsh_three_short"),
    Q("dsh_three_short", "Three Short", PIKE, "Listener's", 13, 15,
      "I can't tell where it's coming from. That's fog for you, it puts a sound down wherever it likes. My father used to do it with four men and a chart. You stand one at each end of the bay, and you all point at what you heard, and you draw the lines, and where they cross, that's your boat. I haven't got four men. I've got you, and you've got legs. "
      "Would you go down the coast for me, from the north to the south? Stop at the headland at Mist's Edge, and at the Long Strand, and out on Keeper's Point, and down at Drowned Bay. Take them in that order, since she's moving. I'll be sounding. You listen for what comes after.",
      [steps([(54, 26, "The horn goes, a long way south of you. You hold your breath. There it is. It's three short notes, very faint, and it's off to the south and west."), (60, 60, "It's a bit louder here. It's nearly due west of you. Something out there's got a slow creak in it as well, like a door."), (34, 107, "It's so close now that you find that you've put your hand up to wave. It's gone by you, and it's going south."), (64, 187, "The horn sounds. You count to twenty before you get your answer, and it's very faint, and it's away to the south. They've missed the harbor again.")],
             "Listen for the answer, down the coast from the north to the south", T, wrong="You've taken them out of order, and she's moved. Leander said to go from the north to the south.")],
      "Leave your hood down, and don't stamp about. You'll want to cough, because everybody does.",
      "West, and south, and gone by us, and gone. Give me that pencil.\n\nLook at that. She isn't drifting. You see how straight that is? She's going up and down, up and down, like a man looking for his keys. There's somebody at the wheel of that.\n\nTake that up to Shaldra. She's the harbormistress, she's there at the top of the pier with the book. I'd go myself, but I think that I might sit down.",
      A, nxt="dsh_who_answers"),
    Q("dsh_who_answers", "Who Answers?", SHALDRA, "Harbor Ledger", 13, 16,
      "Leander has sent you to me with a line on a piece of paper. He's a good man, and he's very tired, and I've told him for a month that it's the wind. I would like it to be the wind. If it's the wind, then I needn't do anything, and nothing's changed, and I can rule another line in the book. "
      "You've stood in four places and you've listened to it. You've got no reason to be kind to me. So you tell me what you think that it is, and I'll tell you if you're wrong. Who is it that's answering our horn?",
      [ask("ferry")],
      "Think about what it said, and how often. A horn's like a hand. People only wave it in so many ways.",
      "I'll write it down. No, I'll write it in ink.\n\nThere's a light on Keeper's Point, north of here. It's the oldest on this coast. It hasn't been lit since the first winter, because the great lens was broken, and nobody thought that there was anyone to light it for.\n\nNaelin Duskwatch still lives out there. He hasn't come into town for two years. Go and tell him that I said three short. He'll know what it means. He was in my class.",
      A, nxt="dsh_dark_lamp"),
    Q("dsh_dark_lamp", "The Dark Lamp", NAELIN, "Lightkeeper's", 14, 16,
      "She told you three short, and she's certain of it? I beg your pardon, I'll have to put this down. I've had the lamp trimmed every night for three years. I don't know why. I couldn't light it, there's no lens, it'd be a candle in a bucket. There are robed people up at Bashal'Aran, they call themselves the Dark Strand. They came in the first winter, those cultists, and they broke it out of its frame, and they carried it off. "
      "They want it for looking into, I think. They pray to whatever they see. I've got the frame still, and I've got the lead to set it. If you could get me back four good pieces, then I could make a light. It wouldn't be as pretty as it was.",
      [kill("Dark Strand Cultist", 5, zone=T), fetch("dsq_lens", 4)],
      "It's up the road and to the east, under the mountain. Wrap the pieces up in something, they'll take your fingers off.",
      "That's the rim, and that's the bull's-eye. That's the bull's-eye! It isn't even scratched!\n\nHold the frame for me. A little higher than that. That's got it, I think.\n\nNow I'll tell you the bad news, because you've been honest with me. I can light it, and it'll be the brightest thing in Kalimdor, and it won't get as far as the end of the point. You can't shine a light through this. I've stood out here for three years, and I've watched it, and it doesn't come in off the sea like a fog ought to. It comes from behind me. It comes off the land.",
      T, nxt="dsh_off_the_land"),
    Q("dsh_off_the_land", "Off the Land", NAELIN, "Fogbound", 14, 16,
      "I've got a string here with knots in it. I hang it off the gallery with a feather on the end, and it tells me which way the fog's going, and I write it down. I've got three years of it. It comes up from the south, every hour of every day. It comes up the road, past the town and past my door, and it goes out over the water, and it stops there. That isn't weather. Weather changes its mind. "
      "There's a druid called Thaelan who camps in the Grove, below the Wildbend. If there's something wrong with the land down there, then he'll have felt it in his feet. Would you take him the book? Tell him that I'd like it back.",
      [deliver("dsq_logbook", "Take Naelin's logbook to Thaelan Rootspeaker, at the Grove in Darkshore South")],
      "You'll go through Auberdine and out by the south gate. Keep to the road once you're past the ruins, and if anybody wishes you good evening, then it's only manners to say it back.",
      "This is Naelin's book, isn't it? He's drawn the feather, look, every single time. He always was a careful boy.\n\nNorth, and north, and north. And it's strongest at dusk. That's when I feel it, too. The old tree here shudders, as if somebody'd opened a door on it.\n\nI haven't wanted to say this aloud. There's only one thing south of the town that ever breathed. It's Ameth'Aran, and it's been under the ground for ten thousand years.",
      U, turn_in_npc_id=THAELAN, nxt="dsh_out_of_the_ground", grant_items=carry("dsq_logbook", "Naelin's Logbook", "There are three years in it, and there's a small neat feather on every page.")),
    Q("dsh_out_of_the_ground", "Out of the Ground", THAELAN, "Rootspeaker's", 15, 17,
      "I went up there, in the spring, to see for myself. I'm not a brave man. There are shades walking about on the terraces, and most of them won't trouble you, they've got somewhere to be. But there are some who've forgotten everything except that it hurt. They took hold of my arm, and it's still cold. "
      "Then there are the things in the road. I've been calling them stalkers. They aren't anybody. It's only the fog, when it's been left to itself for too long. I can't put my hands on the ground there and listen with all of that going on. Would you clear me a bit of quiet, up at Ameth'Aran?",
      [kill("Highborne Shade", 5, zone=U), kill("Fog Stalker", 3, zone=U)],
      "If one of them speaks to you nicely, then leave that one be. It's the ones who don't speak that you'll need to watch.",
      "I felt that. It was like a held note stopping.\n\nI put my ear to the ground, while you were gone. I heard water. It's a long way down, and it's round, and there's something in it that goes in, and out, and in. It's a moonwell. There's a moonwell under there, and it's breathing.\n\nThe Highborne never dug a well without writing on the stones around it. If it's down there, then it'll say so, up on the terraces.",
      U, nxt="dsh_written_on_the_stones"),
    Q("dsh_written_on_the_stones", "Written on the Stones", THAELAN, "Stone-Reader's", 15, 17,
      "They were a proud people, and they couldn't leave a wall alone. There'll be four stones on the terraces, at the four quarters. You'd read them the way that you'd walk around a well, in the direction that the moon goes. So you'd begin in the east, and you'd go to the south, and then the west, and you'd finish in the north. "
      "I'd go myself, but I'd stop at every word, and I'd argue with the grammar. Read them in the proper order, and then come and tell me what they say. I've got an idea that I won't like it.",
      [steps([(146, 70, "It's in the east. The letters are as sharp as if they'd been cut this morning. 'THIS WELL WAS SUNK FOR THE GREAT HOUSE, THAT ITS LAMPS SHOULD NEVER WANT.'"), (126, 86, "It's in the south, and it's lying on its face. You've got to lift the edge. 'LET NO ONE GO DOWN TO IT EXCEPT BY THE LADY'S LEAVE.'"), (104, 70, "This one's in the west, by the water. 'WHAT IS SAID OVER THE WELL, THE WELL WILL KEEP.'"), (120, 58, "It's in the north. Somebody's scratched it, in a great hurry, with something that wasn't a chisel. 'IT KEPT IT. IT KEPT ALL OF IT. WE BREATHED IN'")],
             "Read the four stones of Ameth'Aran, from the east, the way that the moon goes", U, wrong="That's out of order, and it doesn't make sense. Thaelan said to begin in the east, then the south, the west and the north.")],
      "If a word looks like 'lamp', then it's 'lamp'. If it looks like 'wife', then it's also 'lamp'. It was a difficult language.",
      "'What is said over the well, the well will keep.'\n\nThey were all standing over it. The ground opened, and four hundred people breathed in at the same moment, and nobody ever breathed out.\n\nIt's kept it, all this time. And then a village came up out of nowhere, in the middle of a fog, and something down there thought, 'Oh. So that's how you do it.'\n\nThere's a lady by the statue who isn't like the others. I saw her in the spring, and I lost my nerve. Go and talk to her, will you? You've got an honest sort of face.",
      U, nxt="dsh_good_evening"),
    Q("dsh_good_evening", "Good Evening", ANAYA, "Dawnrunner's", 15, 17,
      "Good evening to you, I'm Anaya. You'll be the one who's been reading the walls. I'm glad that somebody has, my uncle was up a ladder for a year. I'm sorry about the others. They weren't always like that. They used to be such good company, and then one of them remembers the ceiling. "
      "You've got a question, and you're being very well brought up about it. You've come to ask me why we don't go. I'd like to hear you tell me, though. I've got into the habit of thinking about it by myself, and I'd like to know how it looks from the outside.",
      [ask("stand")],
      "You needn't be careful of my feelings. I've found that they're a good deal tougher than my hands.",
      "He was a druid, and I was a very silly girl in a very nice house. I'd told him that I'd come down to the harbor to see him, in the evening, when the lamps were lit. I was ten thousand years late.\n\nHe was there. He was sitting on a bench. He'd gone gray.\n\nWell, there are sixty people on the water, and it won't do.\n\nThe house won't listen to me. My mother's still giving a dinner. I'll have the front door opened for you. You'll have to go in there and tell them that the party's over.",
      U, nxt="dsh_the_party"),
    Q("dsh_the_party", "Dinner Is Served", ANAYA, "Dinner Guest's", 16, 18,
      "You go in by the front, and there's a long hall. The dining room's on your left. Ysille has the run of it. She was our housekeeper, and she brought me up, and she'll come at you with a carving knife because of your boots. I'd ask you to be quick with her. She was always good to me. "
      "The music room's on the other side. There's a choir. They were singing when it happened, and they've held on to the last note ever since, and it's that, you see, it's that which won't let anybody in the house sit down. While they're still singing it, it's still that night. If they stopped, then I think that people would start to look at one another.",
      [boss("Housekeeper Ysille", H), boss("The Evening Choir", H)],
      "Wipe your feet, and then wipe them again. It won't make any difference, but she'll have seen you do it.",
      "They've stopped singing. Do you hear that? I'd forgotten that you could hear the sea from here.\n\nDid Ysille say anything, at the end?\n\n'Tell Miss Anaya that her supper's in the oven.'\n\nYes, that's her all over. Give me a moment. I don't have to breathe, and I find that I keep doing it.",
      U, nxt="dsh_the_held_breath"),
    Q("dsh_the_held_breath", "The Held Breath", ANAYA, "Last Breath's", 16, 18,
      "There's a stair at the end of the hall, and there's a man standing at the top of it. That's Theladris, who was captain of our watch, and my father told him that nobody was to go down to the well. Nobody ever told him that he could stop. You won't talk him around. I tried it with tears, once, when I was nine. "
      "Then there's the well. It isn't a person, what's in there. It's the breath that we all took. It's been let out by the spoonful, for three years, so as to keep us on our feet. If you break it, then there won't be any more. What's on the coast already will hang about for a while. But it'll be only fog, and it'll do what fog does.",
      [boss("Watch-Captain Theladris", H), boss("The Held Breath", H)],
      "It'll try to get into your chest. Let it all out before you go down the stair, and take small sips.",
      "I felt it go. It was like putting down something that I'd been carrying up a hill.\n\nI'm still here, look. You can nearly see the statue through me. There's a little of it left, lying about in the low places. It'd keep the house going for a month, or it'd keep one person for a good deal longer than that.\n\nI said that to Cerellean, and I wish that I hadn't. He's gone and spoken to that nice man with the horn, and now there's an argument. Shaldra wants all of it burned off tonight. They're both quite right. You'd better go and hear them, since it's you that'll have to do it.",
      U),
    # ================================================================ the choice
    Q("dsh_let_it_lift", "Let It Lift", SHALDRA, "Clear Night's", 16, 18,
      "I've known Cerellean for six thousand years, and I've never seen him happy until this spring. So I know what I'm asking of him. But I've got sixty-one names in this book, and nine more from across the harbor, and they've been out there for three years. There are children on that ship who've never seen the sun. I won't bring them in by inches. "
      "Naelin says that if he lights the great lamp tonight, while it's thin, then it'll burn off every scrap from here to Ashenvale. What's left of Ameth'Aran won't like that, and neither will those people in the robes. Will you go out to Keeper's Point and stand with him while he does it?",
      [stand("dsh_burn_it_off", "Stand at the foot of the light on Keeper's Point while Naelin burns the fog off")],
      "It's this, or it's Cerellean's way, and it can't be both. Once it's gone, then it's gone.",
      "She came in at dawn. I've never seen a ship so badly kept. They'd been living on fish, and rain, and on my sister's temper. Seventy, I counted. I'd lost nobody. I'd lost nobody at all.\n\nI asked the captain about the Tree. He looked at me, and he said, 'We never found it, Shaldra. And we never found that it wasn't there. It's a very big sea.'\n\nAnd you can see the sky. Uncle Ambrose has been standing in the road with his mouth open since six o'clock.\n\nCerellean was on his bench, when the light came around. She was sitting next to him. He says that she'd got as far as asking him what he'd like to do tomorrow. He told me to thank you. I think that he meant it. I think that it'll be a while.",
      A, requires_quests=["dsh_the_held_breath"], excludes_quests=["dsh_leave_a_little"], nxt="dsh_a_letter_for_declan"),
    Q("dsh_leave_a_little", "Leave a Little", CERELLEAN, "Evening Walk's", 16, 18,
      "I've no right to ask it. I'll say that first. Leander's a sailor, and he says that you needn't burn off a whole sky to bring in the one ship. He'd go out to meet her. He's got a long rope, and his two boys, and a dory. He'd have the horn on the pier and a bell in the boat, and he'd bring her down the line between them by ear. It'd take a week, and it'd be hard, and it'd be done by people who know what they're about. "
      "It'd leave a little. It'd be a mist, no more than that, down by the harbor, in the evenings. I'd need the road kept clear of the stalkers, so that what's left lies quiet, and I'd need some mageroyal to plant along the pier. It likes to grow where it's damp, and it holds the mist. I've waited for ten thousand years. I'd be glad of an hour a day.",
      [kill("Fog Stalker", 5, zone=U), gather("herb_mageroyal", 3)],
      "It's this, or it's Shaldra's way. I'll abide by it, whichever you choose. I've had some practice.",
      "They brought her in on the sixth night. I was on the pier. You couldn't see a thing. You could hear the horn, and the bell, and the horn, and then you could hear somebody on the water say, 'Is that Mona's kitchen? Is that toast?'\n\nThere were seventy of them. Shaldra's had her hand over her mouth since Thursday. She's asked them about the Tree, and they never found it, and they never found that it wasn't there. She's written that down.\n\nIt's still gray in the mornings. There's a bit of sun by noon, and Uncle Ambrose goes about telling everybody that he'd said so.\n\nAnd it comes in at dusk, about as high as your knee. I've planted it all the way along. She says that it's very pretty. She says that I might have done it a little sooner.",
      A, requires_quests=["dsh_the_held_breath"], excludes_quests=["dsh_let_it_lift"], nxt="dsh_a_letter_for_declan"),
    Q("dsh_a_letter_for_declan", "Letter for Declan", PIKE, "Brother's", 16, 18,
      "They're home, and I've had a sleep. I had nineteen hours of it, and Mona had to hold a mirror to me. There's the one thing that I haven't mended. I've got a brother. Declan was here with the rest of us that first morning. He'd a wife in one of those dories, that's Siobhan, and by the end of the year he'd stopped going out on the pier with me. He said that I was a fool with a boiler. "
      "I hit him, God forgive me. He got on the Ratchet boat, and somebody told Fizzek that he's cooking for the orcs, in Orgrimmar. She's down there in my kitchen. She's as thin as a rail, and she's asked me where he is. I've written it all out. Would you put it in his hand?",
      [deliver("dsq_letter", "Take Leander's letter to his brother Declan Pike, in Orgrimmar")],
      "He's got my nose, and he's got a ladle. If he won't read it, then you read it out.",
      "I don't want it. You can tell him that I'm doing fine.\n\nIs that his writing? He always presses too hard. Look at that, he's gone through the page.\n\n'She's home, Dec. She's home, and she's asking for you, and I'm sorry about your tooth.'\n\nYou'll have to take this. Take the ladle. Somebody'll have to stir that, it catches.\n\nWhen's the next boat? No, it doesn't matter, I'll run it. I'll run it, and I'll swim the last bit. Is she really *home*?",
      A, turn_in_npc_id=DECLAN, grant_items=carry("dsq_letter", "Leander's Letter", "He's pressed so hard that you could read it with your thumb.")),
    # ================================================================ Auberdine
    Q("dsh_fish_and_brewis", "Fish and Brewis", NAN, "Nan's Kitchen", 13, 15,
      "Now, you can't make a proper fish and brewis without a bit of fish, and there's been no cod on this shore since we got here. I've tried it with everything. I tried it with a thing that had two heads. But those big crawlers, up on the Strand, there's a grand bit of meat in the leg, if you've got a hammer. "
      "I've the whole of the south side to feed, and the elves have started coming to the back door with a plate. They think that I don't see them. Would you ever get me some legs, duckie? Four would do it. Six would do it with some left over for the cat.",
      [fetch("dsq_leg", 5)],
      "You'll want to twist, and then pull. If it's still got the crab on the other end, then twist again.",
      "Look at the size of that! That's a leg and a half!\n\nThat goes in the pot, and that goes in, and there's your hard bread, and there's a few scrunchions. You sit there until it's done. I'll have no arguments.\n\nThat's the elf one's plate, on the end. The tall girl who does the lamps. She never says a word. She washed it up after herself, the last time, and she'd put a flower on it. I had to go and look at the sea for a minute.",
      A),
    Q("dsh_cats_in_the_fog", "Cats in the Fog", VAELIS, "Gate-Warden's", 13, 15,
      "I've stood at this gate since the town was built, and there've always been moonstalkers in those woods. We used to have an understanding. They'd see me, and I'd see them, and they'd go around. Now neither of us can see a thing, and they've worked out that it suits them better. They came as far as the lamps, last night. They took a goat. "
      "I liked that goat. It belonged to the people across the harbor, and it used to come and stand with me. I'd go after them, but there's only one of me, and if I leave the gate then it's just a hole in a wall. Would you see to some of the moonstalkers on the north road?",
      [kill("Moonstalker Prowler", 6, zone=T)],
      "Don't look for the cat, you won't see it. Look for the bit of fog that isn't moving.",
      "I heard the last one from here. That'll give them something to think about.\n\nThey've sent me another goat. The man with the accordion walked it across. He said that it was a loan. It's got a ribbon on.\n\nI told him that a Sentinel doesn't keep pets. He said, 'No, my love, of course you don't,' and he left it here anyway. It's eating my cloak. I haven't got the heart to move.",
      A, nxt="dsh_the_pale_one"),
    Q("dsh_the_pale_one", "The Pale One", VAELIS, "White Hunter's", 14, 16,
      "There's one that I didn't tell you about, because I didn't want to send you after it green. It's as white as milk. My mother used to talk about it. She called it the pale moonstalker, and she'd say that it only came down off the mountain when something was very wrong. I took it for a story. Then I saw it, on Tuesday, and it saw me. "
      "It's up at Mist's Edge. The other moonstalkers follow it. They do what it does, and it's got a taste for people now, so they will too. I don't like to say this of anything so old. But I've got children on both sides of that harbor, and they're learning to walk.",
      [kill("The Pale Moonstalker", 1, zone=T), kill("Moonstalker Prowler", 3, zone=T)],
      "It'll let you see it, just the once. That's when you need to look behind you.",
      "So it's done. I'm sorry for it. I'd have liked it to be a story.\n\nMy mother was a Sentinel. She was on the Silverwake, she'd gone out to the Tree to see her sister. I don't tell people that. I tell them that I'm watching the road.\n\nIf you're ever out on the pier, late, and Leander's asleep on his feet, then you give that horn a pull for me. I'd do it myself. I'm on duty.",
      A),
    Q("dsh_kettles_and_glaives", "Kettles and Glaives", DELANAR, "Nightforge", 13, 15,
      "I need charcoal, and I need the wood for it. It used to come down the coast in a cart, from people whom I'd known for a thousand years. They've stopped coming. I expect that they got as far as the gate, and they looked at it, and they went home. I've got nineteen kettles here, and I've got a leg for a stove, and somebody's false teeth. "
      "I was offered a commission by the temple once, for a blade to be carried in front of the moon. It took me sixty years. I'd rather have done the teeth. Would you cut me some ash? There's good standing timber on both sides of the town.",
      [gather("wood_ashwood", 4)],
      "Take it from the ones that've come down already, if you can. The rest have had a hard enough time.",
      "That'll burn clean. Thank you.\n\nDo you see this? It's the first kettle that I mended for them. I'd never seen one. I put silver in the seam, and I chased a vine down the spout. She said, 'My love, it's for boiling water.' She keeps it on a shelf, and she's never boiled a thing in it.\n\nI've learned to do them plain. But I sign them, underneath, very small. I don't think that anybody's noticed.",
      A),
    Q("dsh_things_that_love_the_dark", "Things That Love the Dark", ALANNDRA, "Fernsong's", 13, 15,
      "I've grown herbs on this coast since before there was a town, and I've been wrong about all of them. I'd always written that briarthorn wants the sun. I'd written it in four books. It's had no sun for three years, and it's taller than I am, and it's in flower! I've never been so delighted to be such a fool. "
      "I want to know if it's the same everywhere, or if I've only got a clever one. If you're going out on the road, would you bring me a few sprigs of whatever you find? I'd like some that's grown up in the north, where it's thickest. I'll do the rest. I'll be up all night. I've bought a new notebook.",
      [gather("herb_briarthorn", 4)],
      "It'll scratch you, and you mustn't scratch it back. Take it just above the second leaf.",
      "Oh, look at that. Look at the back of the leaf! It's gone silver! It's been drinking the fog!\n\nDo you know, there's a boy across the harbor who wanted to be a botanist. He's called Fergus, he's nineteen. He'd read about photosynthesis. He sat on that wall and he explained it to me, and I'd known it for four thousand years, and I'd never thought about it from the leaf's side.\n\nI've put his name on the notebook, next to mine.",
      A),
    Q("dsh_what_do_you_say", "What Do You Say?", AQUINNE, "Moonlight's", 14, 16,
      "You've been south? You've met them? I don't mean the ones who scream. I mean the others, the ones who wish you good evening. I've been a priestess for three thousand years, and I've buried a great many people, and I've always known exactly what to tell them, because they've never been able to say anything back. "
      "There's one who comes up the road at dusk. She stands at the south gate, and she looks at our lamps, and then she goes away again. I ought to speak to her. I've got it all prepared, and then I see her, and I go and polish something. What would you say to somebody who's been dead for ten thousand years?",
      [ask("name")],
      "Tell me honestly. I've already thought of all of the holy things, and they sounded dreadful.",
      "She's called Tishaeli. She was a kitchen maid. She was sixteen, and she'd been sent out for ice, and she was on the step when it happened. She's been trying to think what she did with the bucket.\n\nI've got forty-one names now. I do an hour every evening, and they queue up for it.\n\nIt's going to be a very long prayer, next year. I think that I'll have to bring some chairs.",
      A),
    # ================================================================ Darkshore North
    Q("dsh_bears_behaving_badly", "Bears Behaving Badly", KELANIS, "Swiftbow's", 14, 16,
      "The bears here eat thistles. That's all that they've ever done. You could walk past one with a fish in your hand, and it'd look at the thistle. Then it went dark, and the thistles went, and I've got four hundred hungry bears who've only just found out what their teeth are for. They don't enjoy it. You can see it in their faces. "
      "I've lost two rangers off the Mistwood road. I'm not angry with the bears. But I can't bring the sun back, and I can't feed them, and I've got to get people up and down this coast alive. I need you to bring the numbers down, and I'd be grateful if you'd do it quickly and not make a sport of it.",
      [kill("Thistle Bear", 6, zone=T)],
      "They'll stand up first. That's when they're making up their minds, so don't you wait for the answer.",
      "Thank you. I heard two of our own go by on the road just now, and they were *talking*. Nobody's talked on that road since the autumn.\n\nI've been putting thistle seed down. I do it on my rounds, a pinch here and there, wherever there's a gap in the trees. Alanndra gave me a sack of it. She says that it might have learned something.\n\nThere was a cub at my fire last night. It'd found one, and it had carried it all of the way there to eat it in the warm. It's only got the one ear. I haven't named it. I'm not going to name it.",
      T),
    Q("dsh_the_ones_who_came_here", "The Ones Who Came Here", UDA, "Stillwater's", 13, 16,
      "They come here to die. It's always been this beach. My grandmother walked up from Mulgore to see them, and her grandmother did, and they'd each give them a song, because nobody should lie down in a strange place without one. I came to do the same. Then the fog came, and I couldn't see the way home, and I thought, 'Well, Uda. You've got a lot of songs.' "
      "I've lost my voice this week, with the damp. There are three who haven't had theirs. I can teach it to you, it's only the one line. You'd start with the one nearest the sea, since she got the least far, and then you'd go to the one in the middle, and then you'd go to the great one, up by the grass. She nearly made it.",
      [steps([(59, 73, "She's right at the edge. The tide's got most of her. You hum it, and you feel a bit of a fool, and then a wave comes in and it's in time with you."), (71, 64, "This one's lying on his side, as if he'd got comfortable. You sing it a little bit louder. There's a bird sitting on him, and it doesn't fly away."), (62, 56, "She's as long as a street. She'd got her chin up on the grass. You put your hand on the bone, and you sing her the whole of it, and nobody's there to hear, and you find that you've taken your hat off.")],
             "Sing to the three great beasts on the Long Strand, from the sea up to the grass", T, wrong="Uda said to start with the one nearest the sea, and work your way up to the grass.")],
      "It doesn't matter if you can't sing. They haven't got anything to compare it to.",
      "I heard you. The whole beach heard you. You went flat on the last one, and I think that she'd have liked that.\n\nI've sat here for three years, wondering why they come. I had thought that it must be holy. I think now that it's just that somebody went first, and the next one didn't want to be alone.\n\nThere's an old man from the village who brings me soup. He sits there, and he doesn't talk, and then he goes. I asked him why, and he said, 'Well, you were by yourself, maid.' There you are, you see. It's the same thing.",
      T),
    Q("dsh_half_a_river", "Half a River", TIBBET, "River-Gauge", 14, 16,
      "Half of it's gone! It's a scandal! I've got a stick, and I've got a graph. The Cliffspring was up to the fourth notch for the whole of the first year, and then it went down to the second notch, and it did it in a *week*. Rivers don't do that. You've got to have either a drought, and I've been damp for three years, or you've got to have somebody with a wall. "
      "I went up to look, and there are naga all along the bank, with spears, and they're fishing out what's left. I counted eleven of them, and then one of them counted me. If you'd clear the fishers off, then I could get up as far as the falls, and I could prove it. I do so want to prove it!",
      [kill("Cliffspring Fisher", 6, zone=T)],
      "They don't like being splashed, which you'd think they'd have thought about.",
      "Thank you! I got all of the way to the pool! I got a reading! It's going *in* at the top at the fifth notch, and it's coming *out* at the second!\n\nThat's three notches of river, and it's inside the hill. There's a cave behind the waterfall. I put my head in, and somebody hissed at it.\n\nI'm an engineer. I know a dam when I can't see one. You'll have to go in there and tell her that it isn't hers.",
      T, nxt="dsh_the_weir"),
    Q("dsh_the_weir", "The Weir", TIBBET, "Weir-Breaker's", 14, 16,
      "She's called Lady Vesthra, she shouts it a good deal. I've been listening at the back of the falls with a tin cup. She's built a weir in there, right across the hill, and she's sitting on top of it. She isn't even using the water! She's only got it. I've met people like that. I used to work for one. "
      "It's the town's river. They've got two hundred people drinking out of it, and they've had to put a rope around the well. I've done the sums, and if you take her off the top of it, then the weight of the water ought to do the rest. You'd want to be standing to one side at that point. I can't say so strongly enough.",
      [boss("Lady Vesthra of the Weir", F)],
      "You go in through the water itself. It's very cold, and you'll say a word. I said it too, and I'm a member of a society.",
      "It's at the FOURTH NOTCH! It's at the FOURTH NOTCH! I was standing right here, and it took my stick!\n\nI don't care. I've got another stick.\n\nThey rang the bell, down in the harbor. The lady from the inn sent me up a whole pie, and it's got 'NOTCH 4' on the top of it in pastry. I'm going to have to write to somebody. I don't know who. I'm going to write to *everybody*.",
      T),
    Q("dsh_look_at_the_seats", "Look at the Seats", WINCE, "Beachcomber's", 13, 16,
      "I go through what comes ashore. Somebody's got to. There's plenty of it that's only wood. But when there's a boat, you've got to go and look, because it might be one of ours, and somebody up there's got a light in the window for it. You look at the seats. If they're worn, then somebody sat there. If there's a name cut in one, then you've got to go up and knock on a door. "
      "I've done it twice. I can't face these three. They came in on Sunday, and I've been standing here with my hands in my pockets. Would you do it for me? You'd start with the big wreck to the north, then there's the rowboat, and there's a skiff to the south of that.",
      [steps([(62, 180, "It's a big one, and it's been under the sea for a hundred years. There's coral on the seats. Nobody's waiting for this one anymore."), (70, 191, "It's only a rowboat. The seats have never been sat on. There's a price on it, in chalk. It's fallen off somebody's deck."), (66, 200, "It's a skiff, and it's one of theirs. You can tell from the paint. The seats are worn as smooth as glass. There's a name cut into the middle one, and it says 'SIOBHAN'. The rope on the front of it hasn't snapped. It's been untied.")],
             "Look at the seats of the three boats in Drowned Bay, from the north to the south", T, wrong="Wince said to start with the big wreck, and then it's the rowboat, and then it's the skiff to the south.")],
      "If it's bad, then you tell me straight. I've had it both ways, and it's better quick.",
      "It said 'Siobhan'? That's Declan Pike's missus. That was her own boat, she built it. I'll have to go up and tell Leander.\n\nWhat do you mean, it was untied?\n\nYou don't untie yourself from a sinking boat. You'd cut it. You'd only sit there and pick out a knot if you'd got the time, and if you'd got something else to get into. You'd only do that if you were alongside of a *ship*.\n\nI'm not going to say anything. I'm not going to say one word to anybody until I'm sure. But I'm going to go and stand up there for a bit, where I can see the water.",
      T),
    # ================================================================ Darkshore South
    Q("dsh_nobody_sleeps", "Nobody Sleeps", MOSS, "Moss-Ear's", 15, 17,
      "Blackwood sleep in winter. All of us, in the hill, in the leaves. It gets dark, and we sleep. It gets light, and we wake up. That's how you know. Now it's a bit dark all the time, and it's never dark, and it's never light. So we lie down, and we don't sleep, and we get up. That's three winters now. "
      "Moss-Ear went for a walk, so his head is better. The others aren't better. The warriors hit the trees. They hit the deer, and the elves on the road, and then they cry. The shaman say that it's spirits. Moss-Ear says that they're very, very tired. You hit them, please, so that they lie down. Do it hard. They'll wake up sore, and they'll say thank you.",
      [kill("Blackwood Warrior", 4, zone=U), kill("Blackwood Shaman", 3, zone=U)],
      "Hit on the top of the head. It's the thickest bit. Moss-Ear knows this from his cousin.",
      "You hear that snoring? That's Korg, he snores like a tree falling! Moss-Ear hasn't heard Korg for three years!\n\nAh, it's a good noise. Moss-Ear is going to sit here and listen to it.\n\nBut there are forty cubs, and they are in the hill, with Urshka. She is Den-Mother. She has carried them to bed every night, and they get up, and she carries them back. She is the strongest of us, and she is the most tired. She won't let anybody in.",
      U, nxt="dsh_den_mother"),
    Q("dsh_den_mother", "Den-Mother", MOSS, "Den-Mother's", 15, 17,
      "Urshka isn't bad. You must know this first. When Moss-Ear was small, he fell in the river, and she came in after him, and she was already old. But she thinks that everyone who comes to the den has come to wake the cubs. She broke Moss-Ear's arm. She didn't know that it was him. He saw her face, after, when she knew. "
      "She won't lie down while there's somebody standing up. So somebody must go in there, and must make her lie down. It's a hard thing to ask of you. Thaelan has made a drink for her, with herbs, and Moss-Ear will bring it when it's safe. Then she will sleep, and the cubs will see her sleeping, and they will sleep. They only want to do what she does.",
      [boss("Den-Mother Urshka", D)],
      "Go quiet past the shelves. If a cub looks at you, then don't talk. Put your finger on your mouth, like this.",
      "She drank it, and she said Moss-Ear's name, and she said, 'Did you wash?' and she was asleep.\n\nThen the little one came and got under her arm. Then there was another one. Then there were so many that you couldn't see her.\n\nThere's forty of them. Moss-Ear counted them twice. They are all asleep.\n\nMoss-Ear is going to go in there and lie down, too. You will watch the road? You don't need to do it for long. It's only until the spring.",
      U),
    Q("dsh_nine_days_of_nothing", "Nine Days of Nothing", RAKHA, "Splitlip's", 15, 17,
      "They told me, 'Rakha, go north, and find out what the elves are hiding.' So I came up here, and I sat on a rock, and I've got a full report. It says, 'Fog.' It's got a second page. That says, 'More fog.' I could go home tomorrow. I've got a commander who never stops talking, and I've got a bunk under a man who sings. I don't want to go home. "
      "I need a reason to stay on, that's all. There's grizzlies on the river, and they've got a real grudge about something. If they were to come down on Ashenvale, that'd be a military matter. So I'd need somebody to look into it. You could look into it quite hard, with an axe.",
      [kill("Raging Grizzly", 6, zone=U)],
      "I'd come with you, but I'm observing. I'm doing it now, look.",
      "Six of them! That's an incident! I can get another three weeks out of an incident!\n\nHere's page three. 'There are grizzlies, they're large, and the situation's developing.'\n\nThere's an old human on the spit who catches flatfish. He walked over on the fourth day, and he gave me one. He'd cooked it. He didn't ask me what I was doing here, and he didn't look at my axe. We just had a bit of fish, and we looked at where the sea was.\n\nI'm not putting him in the report. He's nobody's business.",
      U, nxt="dsh_a_situation"),
    Q("dsh_a_situation", "Developing Situation", RAKHA, "Long Spit", 16, 18,
      "I've had a letter from my commander. He says, 'What do you mean, developing?' So it's got to develop. I've had a look about, and I think that I've got just the thing. There are crawlers all over the Long Spit. They've had the old man's nets, and they've had his lunch, and on Friday they had him up a post for two hours. He told me that he'd been admiring the view. "
      "That's an attack on a neutral party. I looked it up. That's an act of war, near enough, if you count crabs. I'd clear them off by myself, but I want to be able to write that I sent for help. It looks better. You clear me some crawlers off the spit, and I'll do the spelling.",
      [kill("Reef Crawler", 6, zone=U)],
      "Watch the big one with the teeth, if you see him. He isn't a crab. I've left him out so far. I'm saving him for the spring.",
      "It says here, 'The spit's secured, and the local population's grateful.' He's the population. He's sent you this.\n\nI had an answer to page three, as well. It's five words long. 'Good work, and stay there.'\n\nHe wants me to stay there! I've read it so many times that it's come apart!\n\nI'm going to build a bit of a roof. The old man's got some nails. He says that the sun used to go down right there, in the gap, and it'd go the whole way along the water to your feet. I'd like to see that. I'll put it in for the summer.",
      U),
    Q("dsh_the_good_silver", "The Good Silver", INES, "Field Notes", 15, 17,
      "I'm an archaeologist. I trained for it in Lisbon. I've dug up spoons before, and you get one, and it's black, and it's bent, and you write forty pages about it, and you put it in a drawer. There are people walking around on those terraces with the whole canteen! I saw a shade polishing one. She was using her sleeve. I nearly died of it. "
      "I've asked them. Some of them are perfectly lovely, and they've promised to look one out for me, and then they forget. But the angry shades have got them too, and they aren't using them. They're holding on to them, that's all, because it was the last thing in their hands. Would you bring me a few of the spoons? I'll be so careful with them.",
      [kill("Highborne Shade", 4, zone=U), fetch("dsq_spoon", 4)],
      "If one of them asks for it back, then for heaven's sake give it to her. I'll write that up instead.",
      "It's got teeth marks, do you see? It's got tiny little teeth marks, there, on the bowl of it. That's a baby's.\n\nDo you know, I'd have been so happy with that? Three years ago? I'd have got a paper out of it. 'Evidence of Infant Weaning in Highborne Households'.\n\nI know whose it is. She's called Lyssirae. I met her on the steps. She was seven months old, and her mother's still carrying her.\n\nI'm going to take it back. I'm going to take them all back. I don't think that I'm an archaeologist anymore. I think that I might be a neighbor.",
      U),
    Q("dsh_the_lady_with_the_lamp", "The Lady With the Lamp", INES, "Lamplight's", 16, 18,
      "I've lost a student. She isn't dead, thank God, she's in Auberdine with a broken ankle. She'd been walking back in the dusk, and there was a lady on the path with a lamp. She was beautifully dressed. She said, 'This way, my dear, it's quicker.' And she walked her straight off the edge of the quay. "
      "She does it to everybody. I've got nine accounts of it. I asked the shades about her, up on the terraces, and they all looked at their feet. Somebody said that there'd been a fire on the night of the lamps, before the ground went, and that she'd led the guests out by the wrong door. I think that she's still trying to get it right. I don't think that she can.",
      [kill("The Lady With the Lamp", 1, zone=U), kill("Highborne Shade", 3, zone=U)],
      "You'll see the light first. Whatever she says to you, look at the ground, and not at the lamp.",
      "It's gone out, hasn't it? I saw it go, from here. It was just gone, like that, between one step and the next one.\n\nDid she say anything?\n\n'Is that everybody?'\n\nOh, the poor woman. And what did you say to her?\n\nThat was the right thing to say. I hope that you'd have said it even if it wasn't true. I'm going to write her down as having got them all out. I'm the only one who's keeping a record, so I don't see who's going to stop me.",
      U),
    Q("dsh_the_pleasure_of_your_company", "The Pleasure of Your Company", "item:dsq_invitation", "Late Guest's", 15, 17,
      "It's an invitation, on good stiff paper, and the ink's run. It says, 'The Lady of the House requests the pleasure of the company of Master Cerellean Whiteclaw, at the lighting of the lamps.' Somebody's written on the back of it, in a much quicker hand, and they've underlined it twice. 'DO come, Mother says that you may. She's sitting you next to me.' "
      "It never got sent. It must have been in somebody's hand when the ground went. There's a druid of that name in Auberdine. He's usually on the last bench on the pier, in the evenings, and he always sits at the one end of it.",
      [deliver("dsq_invitation", "Take the invitation to Cerellean Whiteclaw, on the pier in Auberdine")],
      "You might let him sit down first. It's come a long way, and it won't spoil if you wait a minute more.",
      "I thought that they hadn't asked me.\n\nI was nobody. I'd got mud on my feet, and I'd no family. I stood at the bottom of the hill that night, and I could see all of the windows. I thought, 'Well, she's changed her mind.' I'd turned around. I was going home. That's the only reason that I wasn't on the hill.\n\nI've had that for ten thousand years. 'She'd changed her mind.'\n\n'Mother says that you may.'\n\nWould you excuse me? It's nearly dusk. I've got to go and put on a clean shirt.",
      A, turn_in_npc_id=CERELLEAN),
]
