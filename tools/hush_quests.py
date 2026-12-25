"""The Hush's quests, talks and scripted fights (docs/hush_brief.md). Read by tools/hush_data.py; about half of them have something to kill or gather in them.

THE VOICE. Nobody who was born here has a word for anything that you'd do with your eyes. They hear, they feel, they smell and they count. Only the visitors say 'look' and 'see' (Anneliese doesn't bother), and Yusuf
says it when he thinks that nobody's listening.
"""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

F, B, L, U, M = "white_fold", "far_bells", "last_lamp", "last_lamp:_under_the_oil", "moonmilk"
(MORWEN, EWAN, HILDA, UNA, BRONA, TAM, HESPER, ALASDAIR, RORY, ANNA, YUSUF, SHEEP) = ("hsh_innkeeper", "hsh_shop", "hsh_smith", "hsh_hide", "hsh_cook", "hsh_herbs", "hsh_elder", "hsh_ringer", "hsh_rory", "hsh_tuner", "hsh_painter", "hsh_counter")
AILSA, FERGUS, NAN, DOUGAL, CLERK = "hsh_ailsa", "hsh_post", "hsh_stones", "hsh_gate", "hsh_clerk"

STARTER_DROPS = {"Miner With No Light": [("hshq_tally", "Tally Stick, Snapped", "It's got notches cut in it, and they stop at twenty-nine. You can feel where he'd started on the next one.", 0.12)]}
STARTER_IDS = {"hshq_tally": "hsh_thirty"}
FETCH_DROPS = {
    "Strayed Ram": [("hshq_wool", "Good Hank of Wool", "It's so white that it's hard to look at for long. Nobody here knows that.")],
    "Long-Billed Feeler": [("hshq_quill", "Feeler's Quill", "It bends right around your finger, and it springs back.")],
    "Pale Mole": [("hshq_moleskin", "Bit of Moleskin", "It's got no nap to it. You can stroke it either way.")],
    "Whisker Bear": [("hshq_whisker", "Whisker, As Long As Your Arm", "If you hold one end, then you can feel somebody breathing at the other side of the room.")],
}
CALLED = {"Strayed Ram": "rams", "Listening Hound": "hounds", "Long-Billed Feeler": "feelers", "Pale Mole": "moles", "Thunderfoot": "Thunderfoot", "The One Who Answers": "answers", "Whisker Bear": "bears", "Shore Listener": "crabs", "Quiet One": "quiet", "Far Hound": "hounds",
          "The Ninth Hound": "ninth", "Table for Eight": "Table", "Miner With No Light": "miners", "Lamp Golem": "golems", "Door Hound": "hounds", "Door-Warden Baird": "Baird", "The Unlit Watch": "Watch", "What Learned Its Name": "name", "Lampwright Orrin, Who Kept It": "Orrin", "The Mouth": "Mouth",
          "The Last Lamp, Still Lit": "lamp", "Milk-Pale Crawler": "crawlers", "The Milk That Got Up": "milk"}

FIGHTS = {
    "hsh_light_the_house": dict(zone="The Far Bells", at=[64, 52], radius=5, level=44, waves=[["Quiet One", "Quiet One", "Far Hound"], ["Far Hound", "Far Hound", "Quiet One"], ["Quiet One", "Quiet One", "Quiet One", "Whisker Bear"]], where="the lamp-house by the Lamp Gate, in the Far Bells",
                                intro="They've all come up the rope, the whole of Coldbyre, with one hand on the shoulder in front. Dougal's got the oil in. Yusuf's got the flint, and he's shaking so hard that he's dropped it twice. \"Somebody ought to say something first,\" says Hilda. Out in the grass, something's heard them all come.",
                                between=["\"It's going to hurt a bit,\" Yusuf's telling them. \"It'll feel as if somebody's pushed you. You mustn't be frightened. Keep your lids down, and count ten.\" They're all counting. They're not counting together.", "The flint catches. There's a crackle, and a smell of hot dust, and then the big glass starts to hum. You can feel the warm of it come over your shoulder. Nobody behind you is making any noise at all."],
                                won="It goes out across the whole of the Hush. The grass is white. It's white all the way to the wall, and it's moving, and the sheep are white, and there's a river in the middle of it like a long piece of string.\n\nThere's not one of them who's said a word. They're all holding on to each other.\n\nThen old Hesper puts up her hand, and she turns it over, and she turns it back. \"Is that me?\" she wants to know. \"Is that *all* me?\""),
}

TOPICS = {
    "hsh_what_is_it_youre_doing": {
        "smelling": ("\"I'm smelling. I've got a very good nose.\"", "No, you're not. You breathe in for that. You've been sat there with your nose shut like a door, and you still knew that I'd picked up my cup."),
        "listening": ("\"I'm only listening, the same as you.\"", "You're a dreadful listener, my dear. You didn't notice the kettle. It's something else. You turn your *face* at things."),
        "seeing": ("\"It's called seeing. I do it with my eyes.\"", "With my... these? The wet ones?\n\nWell, I never. Everybody's got those. We thought that they were only for crying.\n\nSay it again. *Seeing.* My grandmother had that word. She'd say it in her sleep. She was four when the last of the lamps went out, and she'd never tell us what it meant. She only said that it was no use to anybody now, and to eat my cheese."),
        "magic": ("\"It's a sort of magic. I can't explain it.\"", "I'm a hundred and one. If it was magic then I'd have a headache. Try again, and don't be clever."),
    },
    "hsh_what_color_is_it": {
        "tell": ("\"It's white. All of it's white, and it's beautiful.\"", "*Thank you.* Oh, thank you. You don't know. Three years! I've been standing in the middle of the most beautiful thing that anybody's ever painted, and I've had to say, 'Mm, yes, nice and dry underfoot.'"),
        "ask": ("\"Why haven't you ever told them?\"", "The old lady asked me not to. She doesn't know what it is, but she could hear that it was something, in my voice. She said, 'Is it a thing that we could have?' And I thought about what comes when you light a lamp here. So I said no."),
        "lie": ("\"I hadn't noticed. It's only grass.\"", "Only grass! Go and stand over there, please. I'm very upset with you."),
    },
}

QUESTS = [
    # ================================================================ the main road
    Q("hsh_put_that_out", "Put That Out", AILSA, "Rope-Walker's", 40, 42,
      "Whatever that is, would you put it out? It's making the front of my head go funny. It's warm, and it's sort of loud, only it isn't making any noise. That's a lot better. You've come in by the crack, haven't you? You smell of tallow. I'm Ailsa, I've got the sheep on this side. Give me your hand. No, the other one, that one's got a sword in it. "
      "You can't walk about here on your own, you'll be in the river. There's a rope, and there's a post every so often, and every post's got a bell on it. They've all got a different note. You go from the one to the next. If you've rung it, then we know where you are, and if you stop ringing then somebody'll come. Go along it for me, and ring all three. Then you'll be in Coldbyre, and you can have some cheese.",
      [steps([(182, 50, "You put your hand on the post, and you find the bell. It's got a high note, like a cup. A long way off, somebody rings one back."), (166, 72, "It's lower, this one. The rope goes on, and there's a knot in it for every ten steps, and you catch yourself counting."), (146, 96, "It's a big soft bell, and you can feel it in the post. There's a dog barking somewhere, and a door, and you can smell bread.")],
             "Go along the rope, and ring the bell on each of the three posts between Ailsa's hill and Coldbyre", F, wrong="It's one rope, and it only goes the one way. Ailsa said to start at the post nearest to her hill.")],
      "Don't let go of it. I don't care how well you think you're doing.",
      "I heard three come out, and I counted you in! You've got a good heavy tread, I'd know you anywhere now.\\n\\nYou stopped, though, after the second one. There wasn't a bell for a good long while. What were you doing?\\n\\nLooking at it. At what?\\n\\nYou're a funny one. Go in and sit down with Grandmother Hesper, she's by the fire. She likes a funny one.",
      F, nxt="hsh_what_is_it_youre_doing"),
    Q("hsh_what_is_it_youre_doing", "What Is It You're Doing?", HESPER, "Listener's", 40, 42,
      "Come and sit here, where it's warm. Mind the cat. There now, you did it again! You stepped right over her, and she hadn't made a sound. I've been listening to you ever since you came in through that door, and I'll tell you what I've heard. You knew that the stool was there. You knew that I'd got something in my hand. "
      "I'm a hundred and one, and I've had this chair since I was sixty, and there's nobody in Coldbyre who can cross this room without a hand out. You walk about as if somebody's telling you. So there's something that you do, and we don't, and you're too well brought up to mention it. I'd like to know what it is. What is it that you're doing with your face?",
      [ask("seeing")],
      "You won't upset me. I've buried two husbands, and I've eaten Brona's first cheese.",
      "So that's what they're for.\\n\\nWe came down here to dig, you know, a hundred and forty years ago. There were three hundred of us, and we'd got lamps, and that's all that anybody was ever told. Then there weren't any lamps. They had babies, and the babies learned to walk along the wall, and it didn't seem worth bringing up.\\n\\nWe're not broken, then. There's nothing the matter with us. We've only never had anything to do it with.\\n\\nI don't know if I'm pleased. I'd like to sit here for a bit.",
      F, nxt="hsh_things_that_come_for_it"),
    Q("hsh_things_that_come_for_it", "The Ones With the Ears", ALASDAIR, "Bell-Ringer's", 40, 42,
      "She's told me. I ring the big bell, so she tells me everything. I'm not a clever man. But I've got to ask you, that warm thing you came in with, the one that Ailsa had you put out. Did you have it lit all the way down the crack? Because the hounds came in last night, right up to the wall, and they've not done that since I was a lad. "
      "They've got ears like barn doors. They don't bother with us, mostly. We're quiet, and we smell of sheep. They'd heard something, though. There's something that's got them stirred up, and I think it's been going on since that crack came open. I need them turned back, before they get in with the lambs. You can hear them breathe, if you stand still.",
      [kill("Listening Hound", 8, zone=F)],
      "If one of them stops moving, then it's heard your heart. You've got about a second.",
      "That's eight fewer. I've rung it out, so that the hill farms know.\\n\\nThey'd all got their heads turned the same way, had they? Which way?\\n\\nWest. That's the Far Bells. Nobody's been out past the Last Post since my father's time.\\n\\nI'll tell you what he told me. He said that it isn't the hounds that you've got to worry about. He said that the hounds are only running away.",
      F, nxt="hsh_what_color_is_it"),
    Q("hsh_what_color_is_it", "What Color Is It?", YUSUF, "Painter's", 40, 42,
      "Close the door. Is it closed? Have you got a candle? I know that you have, I can smell it. Don't light it! Only let me hold it for a minute. My name's Yusuf. I had a studio in Uskudar, on the third floor, with a north window. I painted the ferries. I painted them for thirty years, and I was never any good at the white. You know, where the water breaks. "
      "Then one morning I'm here, and it's black, and somebody takes my arm, and she says, 'Mind the step.' They've been so kind to me. I found some of that rock that glows a little, in my second week, and I held it up. I sat down on the floor. I've never told them. You've got eyes, you walked in here with a light. I've got to hear somebody say it. What color is it?",
      [ask("tell", "ask")],
      "Say it slowly, if you don't mind.",
      "I've got a hundred and eleven paintings in the cheese store. They're all of here. I do them by that little stone, under a blanket. Brona thinks that I'm ill.\\n\\nNobody's ever going to see them. There isn't one person in this town who could. I've thought about it, and I think that it's the most ridiculous thing that's ever happened to a painter.\\n\\nThere's a cave, though. It's got a door that you can shut. If a person wanted to light something, and she didn't want anybody to know, then she could do it in there.",
      F, nxt="hsh_ailsas_sheep"),
    Q("hsh_ailsas_sheep", "Ailsa's Sheep", YUSUF, "Cave-Lighter's", 41, 43,
      "I asked Ailsa. I said, 'If you could find out what's on the front of your face, and it might hurt, would you want to?' She thought about it for the whole of a milking, and then she said, 'Would the sheep be there?' So I'm going to do it. It's called the Moonmilk. It's where they keep the cheese in summer. "
      "It isn't empty. There's always been a drip in there, and it sets, and it's soft, like curd. It's been setting for a very long time, and now there's a lot of it, and some of it's got up. It doesn't mind the dark. I don't know what it'll do about a candle. Would you go in first, and get rid of the milk that walks? Then I'll bring her, and she'll bring her favorite one, and we'll shut the door.",
      [boss("The Milk That Got Up", M)],
      "Go in on the left side. If you hear it stop dripping, then it's standing up.",
      "We did it. I lit it. I held it down low, behind my hand, and I let it up a bit at a time.\\n\\nShe'd got hold of my sleeve. She didn't say anything for so long that I thought I'd hurt her. Then she put her hand out, and she stopped it, just before it touched, and she *looked at it*. She'd never missed a sheep by an inch in her life.\\n\\nShe said, 'Is that what it's been doing? All this time? It's just been stood there being like *that*?'\\n\\nI've got to go and lie down. She's still in there. She's got four of them now, and she's telling them apart.",
      F, nxt="hsh_past_the_last_post"),
    Q("hsh_past_the_last_post", "Past the Last Post", HESPER, "Lamp-Seeker's", 41, 43,
      "She came and told me. She held my face in both of her hands the whole time. She's twenty-six, and she said to me, 'Gran, there's so much of it.' I'm not a fool, I know what comes next. They'll all want it. And if it was a thing that we could've had, then why did nobody ever go and get it? "
      "There was a lampwright. That's all that my grandmother would say about him. His name was Orrin, and he'd got the last one. Whatever he did with it, it's out past the Far Bells. There are three things out there that she told me to keep away from. There's a hill with no bell on it, and there's a meadow of bones, and there's a place with thirty stones. I kept away from them for a hundred years. I'd like you to go and find out what they are.",
      [steps([(150, 48, "There was a bell here, on the top. There's the post, and there's the hook. Somebody's taken it down, and they've wrapped it up in wool and buried it, so that it couldn't ring."), (70, 172, "It's all ribs. You can walk about inside of them. Whatever these were, there was a whole herd, and they were as big as houses, and they've all been bitten through in one go."), (156, 182, "It's thirty black stones, about as high as you are. Every one of them's been touched so often, in the same place, that there's a hole worn right through it.")],
             "Go to the hill with no bell, then the meadow of bones, then the thirty stones", B, wrong="Hesper gave you them in the order that her grandmother did: the hill first, and then the bones, and then the stones.")],
      "Go quietly, and I'm not saying that to be nice.",
      "So they took the bell down themselves. They were hiding from something.\\n\\nThirty stones, and a hole in every one? I know what that is. My grandmother had a place on the doorpost that she'd always put her thumb. I never asked her who it was for.\\n\\nThirty people. And we've been told all our lives that the lamps ran out.\\n\\nThey didn't run out. Somebody *put them* out.",
      F, nxt="hsh_the_bronze_door"),
    Q("hsh_the_bronze_door", "Ring Before You Swing", DOUGAL, "Door-Warden's", 42, 44,
      "I've kept this road for thirty years, and it doesn't go anywhere. That's what my wife says. It goes to a door. I do a bit of sweeping, and I put my hand on it, and I go home again. It's bronze, and it's warm. It's only a wee bit, but it's always been warm. You'd not think anything of it unless you'd got cold hands. "
      "It was shut from the inside. There's a warden on it, and he's dead, I know that he's dead, but he still rings before he hits you. It's in the regulations. His name was Baird, and he was my great-great-uncle. And there's a big stone thing behind him that they called the Watch. It was built to carry a lamp up and down. It hasn't got one, and it still goes up and down. You'd have to get by the both of them.",
      [boss("Door-Warden Baird", L), boss("The Unlit Watch", L)],
      "If you hear the bell, then get your shield up. He'll never hit you without it, he was very well trained.",
      "That's his bell. It's got my name on it. It's the family one.\\n\\nThe door was warm because there's something burning in there, isn't there? I've had my hand on it every day for thirty years. I told my wife, and she said that it was friction.\\n\\nThere's oil, as well. I can smell it on you. How much is there?\\n\\n*How many barrels?*",
      B, nxt="hsh_nine_hundred_barrels"),
    Q("hsh_nine_hundred_barrels", "Nine Hundred Barrels", HESPER, "Oil-Finder's", 43, 44,
      "It's nine hundred. Dougal's told me that three times, and I've made him go outside and come back in and tell me again. We had nine hundred barrels, and one lamp still lit, and my grandmother grew up feeling her way along a wall. She fell in the river when she was six. She'd a scar that you could put your finger in. "
      "He's still in there. That's what it means, isn't it, if it's burning? Somebody's got to trim it. He'll be two hundred years old, and he's sat down there with the only light in the world, and he's let us think that there wasn't one. There's something in there with him, too, that Dougal says calls out your own name to you from around the corner. You go in to Orrin, and you ask him why. I'd like to hear it. Then you can do as you please.",
      [boss("What Learned Its Name", U), boss("Lampwright Orrin, Who Kept It", U)],
      "If somebody calls you, and you know that they're not there, then don't answer. That's good advice anywhere.",
      "He said what?\\n\\n*'It follows the light. It came up out of the black, and it had thirty of them in the time that it took me to find the door. So I put them all out. I ran up and down in the dark, and I broke every lamp that I could find. I told them that there wasn't any oil. I couldn't do the last one. I couldn't do it. I only wanted to have the one.'*\\n\\nOh, you stupid man. You poor stupid man.\\n\\nHe could've told us. We'd have been frightened, and we'd have been quiet, and we'd have *known*.\\n\\nA hundred and forty years. He could've come up, any day of it, and said that he was sorry.",
      F, nxt="hsh_the_mouth"),
    Q("hsh_the_mouth", "The Mouth", HESPER, "Mouth-Shutter's", 43, 44,
      "So it's true, then, what Alasdair's father said. There is something, and the hounds are only running away from it. It's got no eyes, and it's got a light of its own, on a stalk, hung out in front of it. Isn't that a horrible thing? That's what they'd have walked up to, in the dark. They'd have thought that it was somebody's lamp. "
      "It's asleep under the oil. It's been asleep since he shut that door. It heard your candle, though, or whatever it does down there, and it's turned over. You'll have to go down to the bottom, and you'll have to go in with a light, or it won't come to you. I'm asking you to be bait. I know what I'm asking. We'll all be up on the road with our hands on the rope, and I'll be ringing, so that you'll know which way's home.",
      [boss("The Mouth", U)],
      "When its light goes out, that's when it's got its mouth open. Don't be in front of it.",
      "I heard it shut. I was up on the road, and I felt it in the rope.\\n\\nThirty people. I went over and I told the stones. I put my thumb in every one, and I said, 'It's dead. You can go to bed.'\\n\\nSo there's nothing out there. There's nine hundred barrels, and there's a great glass house with a lamp in it as big as a cow, and there's no reason that we shouldn't.\\n\\nI've never been so frightened in all of my life.",
      F),
    # ================================================================ the choice
    Q("hsh_light_the_house", "Light the House", YUSUF, "Lamp-Lighter's", 43, 44,
      "There was a meeting. It went on for two days. Half of them want it, and they want it tonight! They want the big one, the glass house by the Lamp Gate, that'd light the whole of the Hush from the one wall to the other. Everybody at once, and nobody left out. Ailsa's told them about the sheep. She told it so well that Hilda dropped a hammer. "
      "I've done what I can. I've told them to keep their eyes shut and to count to ten, and to do it a bit at a time. I've told them that it's going to be too much. Then I'll tell them that they've got to do it anyway, because I've got a hundred and eleven pictures in the cheese store. It's going to bring in everything that's out there, the once, before they learn that it's nothing to be afraid of. Would you stand on the step?",
      [stand("hsh_light_the_house", "Stand on the step of the lamp-house while they light it, by the Lamp Gate in the Far Bells")],
      "It's this, or it's Hesper's way, and it can't be both. Once they've seen it, they've seen it.",
      "They wouldn't go home. They sat on the grass until it was morning, or whatever we're going to call it. They kept on touching things and then looking at them, to check.\\n\\nThey've found out that Alasdair's got red hair. *Nobody knew.* He's got no idea what to do about it.\\n\\nI brought the pictures up. I stood them along the wall. They went down the line with their hands out, and then they remembered, and they put their hands behind their backs.\\n\\nBrona stopped at the one of the river. She said, 'That's just exactly how it sounds.'",
      F, requires_quests=["hsh_the_mouth"], excludes_quests=["hsh_whoever_wants_to"], nxt="hsh_the_long_roll"),
    Q("hsh_whoever_wants_to", "Whoever Wants To", HESPER, "Door-Keeper's", 43, 44,
      "There was a meeting. They all shouted, and nobody listened, and I've never heard that in Coldbyre before. Half of them want it all lit up tonight. The other half have gone home and shut their doors, and Una's one of them. She's sixty, and she's the best weaver that there's ever been, and she does it with her thumbs. She said to me, 'What if it's ugly?' "
      "So I don't want the big one. You couldn't get away from it. I want it kept to the Moonmilk, with a good thick door. If you'd like to go and find out, then you go, and somebody'll hold your hand. If you wouldn't, then you needn't, and nobody's to say a word to you about it. The crawlers have got back into it, though, and there are hounds all down the bank. Would you clear me the way, so that an old woman could walk to it?",
      [kill("Milk-Pale Crawler", 6, zone=M), kill("Listening Hound", 4, zone=F)],
      "It's this, or it's the great lamp, and it can't be both. You can open a door later, but you can't shut a sunrise.",
      "I went first. I thought that I'd better.\\n\\nYusuf held the candle. I had my lids shut for the longest time, and he didn't hurry me. Then I opened them, and there was this great pale *creased* thing, all over lines, and it moved when I moved. I said, 'What's that?'\\n\\nHe said, 'That's your hand, Grandmother.'\\n\\nI've had it for a hundred and one years.\\n\\nThere were nine who went in today, and Una wasn't one of them. She's sent up a cloth, though, to go over the door, to stop the draft. She wants to know if it's a nice one. I've told her that it is.",
      F, requires_quests=["hsh_the_mouth"], excludes_quests=["hsh_light_the_house"], nxt="hsh_the_long_roll"),
    Q("hsh_the_long_roll", "Three Hundred Names", YUSUF, "Roll-Carrier's", 43, 44,
      "Hesper's got one more thing to ask, and she's asked me to do it, because I'm the one who can read. Orrin had a book. I've been reading it out to them in the evenings. It's everybody who came down. It's three hundred names, and where they were from, and who they'd left behind. They'd told people that they'd be back by the spring. A hundred and forty years ago, and nobody up there was ever told a thing. "
      "We asked that nice kobold girl who sits on the other side of the crack, and she's asked the one who runs, and it turns out that there's a man. He's a clerk, in a big wet place called Booty Bay, and his name's Coldbyre. Take it to him, would you? Hesper says that she doesn't want anything. She'd only like somebody up there to know that they didn't go off and leave anyone. She says to say that they only got held up.",
      [deliver("hshq_roll", "Take the roll of three hundred names to Barnaby Coldbyre, the shipping clerk in Booty Bay")],
      "He'll be in an office. They've always been very tidy, on that side.",
      "Coldbyre, that's right. Is it about the manifest?\\n\\n'Expedition to the deeps below Alterac. Lampwright, one, by the name of Coldbyre.'\\n\\nThat's my great-great-grandfather. We've got a chair for him. No, I mean that we've *still* got it, we take it with us when we move. My gran used to say, 'He'll be back by the spring.' Every winter she'd say it. It was a sort of a joke, by the end.\\n\\nThere are people alive? *How* many?\\n\\nWhat do you mean, they've only just found out what a sheep looks like?\\n\\nI'm going to need a bigger boat. No, I'm not. What am I going to need? What do you *take* them?",
      F, turn_in_npc_id=CLERK, grant_items=carry("hshq_roll", "Roll of Three Hundred Names", "The ink's gone brown. Somebody's been through it, and put a dot beside thirty of them.")),
    # ================================================================ Coldbyre, and what's around it
    Q("hsh_strays", "Every One of Them Has a Note", SHEEP, "Counter's", 40, 41,
      "A hundred and eighty-eight, and hush, a hundred and eighty-nine. I do the counting. You stand here on the wall, and they come in by the gate, and every one of them's got a bell with a different note, so you know who's who. That one's Margaret, and that's Margaret's mother. Now, there's a gap. You hear it? There should be a sort of a *tonk*. "
      "There's a whole lot of the rams that have gone off up to the Nine Folds, and they've got rid of their bells. They've rubbed them off on the walls! They've gone strange. They'll have your legs out from under you. I need them knocked down and brought to their senses, and I'll have some wool off them while they're lying there, for Una's short.",
      [kill("Strayed Ram", 7, zone=F), fetch("hshq_wool", 4)],
      "They put their heads down first, and you'll hear the grass go. Step to the side.",
      "That's lovely wool. You wouldn't think that it came off something so stupid.\\n\\nThey're coming in, listen. *Tonk.* There he is! That's a hundred and ninety. I can go to bed.\\n\\nIt's very hard, counting sheep. I don't know if you've ever tried it. The trouble is that you nod off.",
      F, nxt="hsh_thunderfoot"),
    Q("hsh_thunderfoot", "Doesn't Follow Bells", SHEEP, "Flock-Leader's", 41, 42,
      "It's a hundred and ninety, and there should be a hundred and ninety-one. I've been putting it off, because it's Thunderfoot. He was the bellwether, he was the one that the rest of them followed, and he had the big low bell, and you'd feel it in your boots. One night he stopped dead in the gate, and he took it off, and he put it down. "
      "He's up in the top fold. He's twice the size that he was, and he's the one who's been calling the others up. You can't have two bells for the one flock. Alasdair says that he's only an animal. I say that he's thought about it. He didn't like being told where to go. I don't blame him, but he's broken two of my ribs, and I'm not having Thunderfoot break the third one.",
      [kill("Thunderfoot", 1, zone=F)],
      "He'll wait until you've stopped moving. So don't stop.",
      "He's down, is he? Where did he fall?\\n\\nFacing the wall. He always wanted to know what was over it.\\n\\nI went up there with his bell, and I hung it on the gatepost. The rest of them came in behind it, as good as gold. I had a listen over that wall, while I was up there. It's just more grass.\\n\\nHe might have been pleased about that. You never know.",
      F),
    Q("hsh_feelers", "They Go for the Seams", UNA, "Weaver's", 40, 42,
      "Come here and give me your hand. Put it flat. That's a hill, there. That's the river, and those are the bells, all along the rope, and that's my mother, with her hair down. It's all in the thread. You read it from the left, with your thumb. It takes me about a year to do a big one, and there's a story in it, and then I let people come and stand and hold on to it. "
      "Those great long-legged things have been at my drying line. They're called feelers. They've got a beak as long as your leg, and they run it along the seams, and they unpick it! I don't know if they're looking for grubs, or if they're reading. I've lost the whole of my uncle's wedding. Would you clear them away from the Combings? And I'd like the quills. You can do a very fine line with a quill.",
      [kill("Long-Billed Feeler", 7, zone=F), fetch("hshq_quill", 4)],
      "They're deaf as a post in front, and sharp as a tack behind. Come at them from the beak end.",
      "These are just right. You could stitch a whisper with that.\\n\\nThey tell me that you've got something extra. Hesper told me. She said that you could be on the other side of the room, and you'd still know what was on my wall. You wouldn't have to touch it at all.\\n\\nI don't know what I think about that. I made it to be *held*.",
      F),
    Q("hsh_molehills", "Something in the Turnips", BRONA, "Cheesewife's", 40, 42,
      "Have you had any of the blue? You've not had any of the blue! Sit down here by me. I don't know why it's called that, it's only what my gran called it. It bites you back. Now, you can't make cheese without milk, and you can't have milk without sheep, and you can't have sheep if they've all fallen down a hole. "
      "It's moles, and they're as big as a cow, and they come up under the pasture along the river, and they leave you a great soft place, and you don't know that it's there until you're in it. I've lost two ewes and a wheelbarrow. If you were to go along the Milk, and put a few of the moles off, then I'd be able to get the herd down to drink. I'll have some of the skin, too. It's the only thing that'll hold a rennet bag.",
      [kill("Pale Mole", 6, zone=F), fetch("hshq_moleskin", 3)],
      "If the ground hums, then don't stand there and wonder about it.",
      "That's lovely and soft. That'll last me ten years.\\n\\nYusuf was in the cheese store again. He was under a blanket. I didn't say anything. I went back out, and I banged the door, and I came in again.\\n\\nHe's not right, that poor man. He cries at grass. I give him the end of the blue, and he eats it all up, and he says, 'It *is* blue,' and then he's off again.",
      F),
    Q("hsh_a_flat_e", "A Flat E", ANNA, "Piano-Tuner's", 40, 42,
      "There, did you hear that? The third post, on the north side. It's a flat E. It's been flat for a week, and nobody will do anything about it. My name's Anneliese Vogt, and I tuned pianos in Vienna for forty-one years. I was born blind, so when the sky fell in, and everybody else on the tram was screaming that they couldn't see, I asked them to please get off my foot. "
      "I like it here very much. Nobody's ever grabbed my elbow. They've got a hundred and forty bells on two miles of rope, and it's the largest instrument in the world, and they've let the damp get into it. I'd like you to go around to three of them for me and give them a good hard tap, and tell me what you hear. I can do the rest from here, if I know which ones have cracked.",
      [steps([(56, 74, "It's by the Nine Folds. You tap it. It goes *dunk*, and that's all. There's a crack in it that you could put a coin in."), (84, 146, "It's down by the river, and it's got moss inside of it. It rings underneath the moss, very low, like somebody humming in another room."), (30, 146, "It's at the Last Post. It rings beautifully, and it goes on for longer than it ought to. It's a moment before you work out that there's another one, a long way out to the west, ringing back.")],
             "Tap the bell at the Nine Folds, then the one by the river, then the one at the Last Post", F, wrong="Anneliese wants them in order, north to south and then out to the west. The Nine Folds is first.")],
      "Tap it with a knuckle, please, not with a sword. I've got to live with these people.",
      "One cracked, one mossy, and the last one's perfect. Good, I can work with that.\\n\\nRinging *back*? There isn't a bell out there. Alasdair told me. They took it down.\\n\\nWas it the same note? *Exactly* the same? And how long after?\\n\\nThen that's not an echo. I know what an echo is. That's somebody learning a tune.",
      F, nxt="hsh_the_one_who_answers"),
    Q("hsh_the_one_who_answers", "The One Who Answers", ANNA, "Perfect-Pitched", 41, 43,
      "I've sat out by the Last Post for four nights, with a hot bottle, and I've listened to it. It's getting better. The first night, it was only the one bell. Then it did the whole of the evening call, all five notes, and it got the last one a bit sharp. Last night it did Fergus's cough. "
      "I had a pupil like that. He could play back anything, and he never had the least idea what it was. There's a shepherd who went out to it on Tuesday. He'd heard his wife. She was in bed, next to him! They found him in time. So there's something out there, and it answers, and I don't think that it's lonely. It'll be in the rough grass around the post. I'd be grateful if you'd close the lid on it.",
      [kill("The One Who Answers", 1, zone=F)],
      "It'll use my voice, I should think. I'd never say 'please help'. I'd say 'excuse me'.",
      "Good, it's stopped. I had it doing the *Moonlight* by the end, and I'm sorry to say that it was better than some.\\n\\nWhat did it say to you?\\n\\nNo, you needn't tell me. I heard mine, on the third night. It was my mother, telling me to come in and wash my hands.\\n\\nI stayed where I was. But I washed my hands.",
      F),
    Q("hsh_what_grows", "Smells of Something Else", TAM, "Herb-Smeller's", 40, 42,
      "Hold it under my nose. No, not so close. That's you, that is, that's leather, and a bit of candle, and you had the blue for your lunch. I can do anybody. I've got no use for my hands, they've gone all knuckle. But I can smell you a fever before you've got it. "
      "There's a thing that grows down along the river bank, with a flower on it. It smells of the top of a baby's head. I need it for the chests. It's been coming up all along there since that crack opened, and it never did before, I think that it must like the draft. My niece fetches it, but she's having a baby herself, and she says that they're all starting to smell the same. It's a khadgar's something. You'd know it better than I would.",
      [gather("herb_khadgar", 5)],
      "If it smells of feet, then it's the wrong one. Bring me that as well, though, I'm out of it.",
      "That's the stuff. There's a good four winters in that.\\n\\nI'll tell you a thing. When you came in, there was a smell on you that I've not had since I was a boy. My granddad kept a wee tin, with a wick in it, and he'd never let on what it was for. He'd take off the lid, and he'd have a sniff, and he'd put it away.\\n\\nIt's lamp oil, isn't it? So he *knew* what it was.",
      F),
    Q("hsh_a_new_clapper", "A New Clapper", HILDA, "Bell-Founder's", 40, 42,
      "You feel the edge of that. Go on, run your nail around it. It's as even as a plate. I cast that on a Tuesday, in the pit, with my sleeves up, and I never burned myself, because you can feel the hot coming a yard off. I don't know how your lot manage it. They tell me that you do it with a big bright fire, and that you all stand about *staring* at it. "
      "I've got a cracked one to do for the Nine Folds. I've got the bronze, I've melted down a gate. I've got nothing for the clapper, though. It wants something with a bit of spite in it. There's truesilver in the rock on the Far Bells side, if you've got a good pick. My father always said that you could hear it. You put your ear to the wall, and it sounds like it's thinking about something.",
      [gather("ore_truesilver", 4)],
      "Knock on it first. If it goes *tock*, then leave it, it's no good. You want the one that goes *ting*.",
      "Oh, that's got a voice on it. You hold that by the end, and I'll...\\n\\n*There.* Did you get that right down your legs?\\n\\nThat'll go two miles. That'll go to the Far Bells and back. There's not been a bell with a clapper like that since they hung the big one.\\n\\nI'm going to put your name on the inside. Nobody'll ever find it, unless they've got very small hands.",
      F),
    Q("hsh_rorys_map", "Rory's Map", RORY, "Map-Maker's", 40, 42,
      "I'm going to make a map. Una does them in wool, but you can't fold those, and they're all about people's weddings. I want one that just tells you where everything *is*. I'm doing it on a bit of slate. You scratch it, and then you put your finger in the scratch. I've done the whole of the river. "
      "I can't do the Combings, though. That's the wood. It's got threads hanging down in it, off of the trees, and I get all turned around. My mum says that I'm not to go. If you went, and you told me how many steps it was from one side to the other, and if there's anything in the middle, then I could put it in! I'd put 'Discovered by' and I'd do your name. You'd have to tell me how it's spelled. I don't know how it's spelled. I don't know what spelling is.",
      [steps([(160, 90, "You go in on the west side. It's forty steps to the first big tree, and the threads brush your face, and they're as soft as hair."), (180, 104, "You're in the middle. Somebody's been here before you. There's a flat stone, and there's a name cut in it, and it's been cut by feel, and it says 'RORYS MUM AGE 9'."), (198, 123, "It's a hundred and thirty steps, all told. You come out on the bank, and there's a soft wind, and you can hear Coldbyre from here.")],
             "Walk through the Combings for Rory, from the west side to the middle to the far bank", F, wrong="You've got to go through it in one line, or the steps won't add up. Start on the west side.")],
      "Count out loud. Then if you get lost, somebody'll hear you being lost.",
      "A hundred and thirty! I'd have said two hundred. I must've been going around.\\n\\nWhat was in the middle?\\n\\n*Rory's mum?*\\n\\nShe said that she'd never been in there! She said that nobody had. She said that there were *bears*.\\n\\nI'm going to put it in. I'm going to put it in, and I'm going to leave it on the table, and I'm not going to say a word.",
      F),
    Q("hsh_lost_property", "Left on the Hook", MORWEN, "Innkeeper's", 40, 42,
      "You can hang it on the hook. It's four steps from the door, at shoulder height, they all are. I've never had a coat go missing in thirty years. Everybody knows their own. I've got one here, though, that's not anybody's. It's been on the end hook since Thursday week. It's oilskin, and it smells of salt, and there's a bottle in the pocket. "
      "I think that it's his at the Last Post. That'd be Fergus, and he comes in on a Thursday, and he has his one pint, and he sits with his back to the wall, and he doesn't say anything, and he goes. He didn't come last week. It's a long way out there, and there's nobody within a mile of him. I don't like to make a fuss. Would you take it out to him? You could just say that you were passing.",
      [deliver("hshq_coat", "Take the oilskin coat to Fergus at the Last Post")],
      "He'll say that he's all right. You listen to how he says it.",
      "I'm all right.\\n\\nThat's my coat. I'd wondered.\\n\\nMorwen sent you, did she? She'd never say so. She puts mine in the thick mug, because of my hands. I've never said anything about it. I ought to have done.\\n\\nI can't come in, you see. Not at the moment. There's things out there in the long grass that weren't there in the spring. If I leave the post, then there's nobody to ring. I've been ringing it every hour for eleven days.\\n\\nYou could sit down. If you're passing.",
      F, turn_in_npc_id=FERGUS, nxt="hsh_fergus_sleeps", grant_items=carry("hshq_coat", "Oilskin Off the End Hook", "It smells of salt. There's half a bottle in the pocket, and there's a clean handkerchief.")),
    Q("hsh_fergus_sleeps", "Eleven Days", FERGUS, "Post-Keeper's", 41, 43,
      "It's the quiet ones. That's what I call them. You'll be stood there, and you'll hear the grass, and you'll hear the river, and then there's a piece missing. There's a place where there ought to be a noise, and it's about as wide as a man, and it's coming toward you. Hounds don't bother me. You can hear a hound. "
      "They're all up the road, on the Far Bells side, just past the gate. They don't like the bell, so I ring it. It's only that I've got to be awake to do that. I'd give you my right arm for three hours. If you'd go through there and break up a few of those quiet things, then I could put my head down on this wall, just here, and I'd not even take my boots off.",
      [kill("Quiet One", 7, zone=B)],
      "You'll not hear them. So listen for where you can't hear anything else.",
      "...\\n\\n...Hm? I wasn't asleep.\\n\\nWhat's this? There's a blanket on me. There's a *pie*.\\n\\nShe's been out here. She's walked the whole of the rope, with her knees, in the middle of the night, and she never woke me.\\n\\nIt's Thursday, isn't it? Would you ring that for me, just for an hour? I've got to go and say something to somebody.",
      F),
    Q("hsh_whiskers", "Longer Than Your Arm", EWAN, "Peddler's", 41, 43,
      "Everything's got its own hook. That's rope, that's twine, and that's good twine. You can put your hand straight on it. What I've not got is whiskers. You stitch one into the brim of a hat, on each side, and you'll never walk into a wall again. Everybody wants them. I had two, and I sold them both to Alasdair, for he's got such a big head. "
      "They're off the bears. There's none this side of the Last Post, so you'd have to go through to the Far Bells. They're great slow things, and they don't mean any harm, but they'll not hand them over. They feel you coming from about here to the inn. I'll take as many as you can carry. You'd be doing it for the old folk, really. It's no joke, a doorframe, when you're ninety.",
      [kill("Whisker Bear", 6, zone=B), fetch("hshq_whisker", 4)],
      "Keep the wind on your front. If a whisker twitches, then it's too late, and he knows how tall you are.",
      "Feel the spring in that! That's a two-winter whisker, that is.\\n\\nI'll do Hesper's first, and I'll not tell her that it's for her age. I'll say that it's the fashion.\\n\\nThere's a pair here for you, too. I know you don't need them. I've heard about your, your... what is it? *Eyes.* All the same, you might want to walk home one night without bothering them.",
      F),
    # ================================================================ the Far Bells
    Q("hsh_thirty", "Thirty", NAN, "Stone-Toucher's", 42, 44,
      "Give me that. It's a tally stick. Twenty-seven, twenty-eight, twenty-nine, and then it's snapped. He'd started on another one. That'll be Ruaridh, then. He was doing the count, on the night that it happened, and we've always had the thirty stones, and we've only ever had twenty-nine names. I come out here on my own. I do them all, every day, with my thumb. I get to the last one, and I say, 'And you, pet.' "
      "So he was the thirtieth. He was counting them, and he didn't know to count himself. The poor lad's still at it. They all are, down in the old hall, behind the bronze door. They're the ones that Orrin wouldn't let back out. They go up and down with their lamps held up, and there's nothing in them. Would you let some of those miners lie down? I'd do it, but I'd know their voices.",
      [kill("Miner With No Light", 8, zone=L)],
      "Tell them that the shift's over. It's what they'll be waiting to hear.",
      "Did you say it? Did they stop?\\n\\nI've done his stone. I had Hilda come out and cut it in, nice and deep. *Ruaridh.* There you are, pet. I've been talking to you for forty years, and I never knew what to call you.\\n\\nThere's a dip in it already. I must've had my thumb there the whole time.",
      B),
    Q("hsh_the_shore", "It Goes Down Forever", NAN, "Shore-Walker's", 42, 44,
      "You don't want to go too near the edge. That's the Black. There's no far side to it, that anybody's found, and my father let down four hundred fathoms of rope, once, and he never felt a bump. He pulled it up, and it'd been tied in a knot. That's where it came from, the thing that did for the thirty. "
      "It's the crabs that I mind, though. They've come right up around the stones. They don't make a sound. They stand there with their two front legs up, listening to you, and they get a bit closer whenever you're talking. I like to talk, when I'm out here! I've got a lot to tell them. Would you clear the crabs back to the water? I've got as far as my cousin's wedding, and I'd like to finish it.",
      [kill("Shore Listener", 7, zone=B)],
      "Don't say anything while you're at it. That's what they're coming for.",
      "That's much better. I can hear myself think.\\n\\nWhere was I? So he's stood there, in front of everybody, and he's got the ring, and he says, 'I will,' and he puts it on the wrong woman's finger. It was her *mother*!\\n\\nThey liked that one. I can always tell.\\n\\nYou can stay for the next bit, if you want to. There's a goat in it.",
      B),
    Q("hsh_ninth_hound", "The Ninth One", FERGUS, "Hound-Counter's", 42, 44,
      "There's nine of them in a pack. There's always nine. You'll hear eight, and you'll think that you've got them all, and you'll turn around to go home. It's the ninth one that you've got to think about. I've known four people who'd tell you so, if they could. "
      "There's one that's been about since I was a boy. It'll follow a flock for a week, and it'll never put a foot wrong, and it only ever takes the last one. I've left the gate open for it. I've stood there with a hammer in my hand. All that I've ever heard is the gate shut, behind me, nice and gently. It lies up on the hill in the Far Bells where there isn't a bell. If you got the ninth, then I believe that the other eight would just go and be dogs.",
      [kill("The Ninth Hound", 1, zone=B)],
      "Count them as they go by. When you've got to eight, duck.",
      "You ducked, then.\\n\\nIt'd be about sixty. It'd be the same age as me. I used to think about that, on a cold night. I used to think, 'Well, there's the two of us still up.'\\n\\nI'll have to find somebody else to be frightened of. I'll have a word with Morwen.",
      B),
    Q("hsh_feel_your_way", "Dead Lamps", DOUGAL, "Lamp-Sorter's", 42, 44,
      "There's a pile of lamps by the gate, as high as my chest. There'd be three hundred of them. They've all been smashed. I used to think that they'd been thrown away because they were empty. You go and put your hand in, though, and it's the glass that's broken. It's every one. Somebody stood there in the dark and hit them with a hammer, one after another, and he must've been crying, for he's missed a good few and hit the wall. "
      "I've got twelve that'd mend. I can do glass, I can do it by the ring of it. I'd want some purple lotus to boil up for the flux, and there's a wet place over by the bones where it's come through. You needn't tell the others what it's for. I'd just like to have them ready. I'd like there to be twelve, on a shelf, that work.",
      [gather("herb_purple_lotus", 4)],
      "Don't put your bare hand in that pile. I've done it for you.",
      "That'll do me. It smells like a wedding in here now.\\n\\n*Ting.* You hear that? That one's whole. That's as good as the day that it was blown. Whoever had this one, he'd wound a bit of red wool around the handle, so that he'd know it was his.\\n\\nHow did he know that it was red?\\n\\nOh, aye. Of course he did.",
      B),
]
