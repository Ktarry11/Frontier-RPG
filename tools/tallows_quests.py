"""The Tallows' quests, talks and scripted fights (docs/tallows_brief.md). Read by tools/tallows_data.py; about half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

T, G, D, C = "tallows", "long_gutter", "dipping_house", "cold_stubs"
(POSY, TUCK, BRANNOCK, CRIMP, SNUB, NIB, MOSSY, DOLLOP, STITCH, PEG, CORA, DEREK, FENWICK, LUMA) = ("tal_innkeeper", "tal_shop", "tal_smith", "tal_dipper", "tal_priest", "tal_nib", "tal_herbs", "tal_cook", "tal_hide", "tal_school", "tal_vendor_cora", "tal_fire", "tal_runner", "tal_watch")
DIBBLE, HUM, WIDOW, CODEX, SQUEAK, SERGEANT = "tal_gate", "tal_bees", "tal_widow", "tal_codex", "tal_draft", "tal_sergeant"

STARTER_DROPS = {"King's Snuffer": [("talq_stub", "Candle With a Name On It", "It's been put out with somebody's fingers. There's a name scratched down the side, in very small letters, and it says 'Tansy'.", 0.12)]}
STARTER_IDS = {"talq_stub": "tal_tansy"}
FETCH_DROPS = {
    "Tallow Slug": [("talq_tallow", "Lump of Clean Tallow", "It's soft, and it's warm, and it smells a bit of Sunday lunch.")],
    "Singed Moth": [("talq_wick", "Half-Eaten Wick", "There's a good two inches left on it, once you've cut off the chewed end.")],
    "King's Snuffer": [("talq_taken", "Taken Candle", "It isn't lit. There's a bit of ribbon around it that somebody tied on purpose.")],
    "Amber Drone": [("talq_comb", "Wedge of Dark Comb", "It's so thick that it hasn't noticed it's been cut.")],
    "Crusted Digger": [("talq_plate", "Wax Plate, Shed", "It's as hard as a saucer, and it's got a digger's whisker stuck in it.")],
}
CALLED = {"Tallow Slug": "slugs", "Singed Moth": "moths", "Amber Drone": "drones", "Crusted Digger": "diggers", "Soot Curl": "soot", "Runoff": "runoffs", "King's Snuffer": "snuffers", "Gone-Out": "Gone-Outs", "Old Drizzle": "Drizzle", "The Bee Who's in Charge": "charge", "Captain Pinch": "Pinch", "Forty Winks": "Winks", "Draft-Soot": "soot", "Cold Runoff": "runoffs",
          "Poured Guard": "guards", "Vat Hand": "hands", "Batch-Wax": "wax", "Sir Sconce, Who Has the Door": "Sconce", "The Batch That Went Wrong": "batch", "Her Dusty Majesty": "Majesty", "Mother Dip, Who Makes Them All": "Mother", "King Guttering the Twentieth": "King", "The Last Inch": "inch",
          "Cold Stub": "stubs", "Smoulder": "smoulders", "The Smoke That Stayed": "smoke"}

FIGHTS = {
    "tal_tell_them": dict(zone="The Tallows", at=[108, 84], radius=5, level=41, waves=[["King's Snuffer", "King's Snuffer", "Soot Curl"], ["King's Snuffer", "Runoff", "Soot Curl"], ["King's Snuffer", "King's Snuffer", "King's Snuffer", "Runoff"]], where="the foot of the First Flame",
                          intro="The whole town's come. They're standing on the wax with their candles on, hundreds of them, and Nib's got up on a crate, and he's taken off his hat. There isn't anything lit under it. There hasn't been for forty years. Nobody's making a sound. Some of the King's snuffers are pushing in at the back, and they've got their poles out.",
                          between=["\"I went out on a Thursday,\" Nib says. \"I was frying an egg. I thought that I'd better finish the egg.\" Somebody laughs, and then puts a paw over their mouth.", "There's a girl near the front with a very tall candle. She reaches up, and she takes hold of the flame between two fingers, and it goes out. She stands there. She looks at her own paws. \"I'm still here,\" she says."],
                          won="The last snuffer's down, and when you turn around, it's dark. It's nearly dark. There's the First Flame, and there's one small lantern, and there are hundreds and hundreds of faces.\n\nThey've all put them out.\n\nNobody's fallen over. There's a thread of smoke going up from every one of them, and somebody at the back's started to giggle, and now it's going around."),
}

TOPICS = {
    "tal_you_no_take": {
        "threat": ("\"It's a threat. It means that they'll fight you for it.\"", "They would think that, wouldn't they, if they'd got a sword in their hand. We're four feet tall, dear, and most of us have asthma. We don't make threats. Have another go."),
        "greedy": ("\"You think that everybody wants to steal your candles.\"", "But who'd want to? They're only any good to the one who's wearing them. No, it isn't that. Think about who you'd say it to."),
        "promise": ("\"It's half of a promise. There's another half that I'm supposed to say.\"", "There now! Oh, there now, look, I've come over all funny.\n\nIt's the oldest thing that we've got. You say it when you meet somebody in the dark, and you don't know them. I say, 'You don't take my candle,' and you say, 'And I won't take yours.' And then we've promised, you see, and we both know that we can walk on.\n\nWe say it at weddings. We say it to the babies.\n\nOur cousins went up to dig, a long time ago, up where the sun is. They'd have said it to everybody they met. They'd have said it in *your* language, to be nice. I've always wondered if anybody ever said the other half."),
        "rude": ("\"I thought that it was just something kobolds shout.\"", "Do we shout it? I suppose that we might, if we were frightened. And if nobody'd answered."),
    },
    "tal_a_candle_for_somebody": {
        "white": ("\"White. It's for somebody I've lost.\"", "Mm. I thought so, you were looking at the white ones. We'll put that one here, by mine. Then they've got somebody to talk to."),
        "red": ("\"Red. It's for somebody I love, and they're a long way off.\"", "Ay, look at your face! That one burns fast, I'm warning you. You'd better go home before it's finished."),
        "yellow": ("\"Yellow. It's for me. I'd like to get home in one piece.\"", "Good! Nobody ever asks for that one. They're all so shy. I'll do you a big one, it'll last until you're old."),
    },
    "tal_nibs_egg": {
        "paint": ("\"That isn't a flame. That's a bit of painted tin.\"", "Keep your voice down! Is it that obvious? I did it over last spring. I wasn't happy with the orange.\n\nYou'd better sit down. I'll tell you, because you're not from here, and because I'm so old that it hardly matters.\n\nI went out forty years ago. I was at the stove. There was a draft, and I felt it go, just like that, and I thought, 'Well, Nib, that's you.' And I stood there, and I waited for it. The egg was starting to catch. So I thought that I'd better just see to the egg.\n\nI'm still waiting."),
        "short": ("\"It's very short. I'm sorry. You can't have long left.\"", "That's what they've all been saying to me since before you were born. They bring me cake. You're not looking at it properly, are you? Look at the flame."),
        "bright": ("\"It's the steadiest one in town. It doesn't even flicker.\"", "No, it doesn't, does it? Everybody else's does. There's a draft in here you could fly a kite in. Go on, you've nearly got it."),
        "new": ("\"It's a new one. You've had it changed.\"", "You can't have it changed! They're one each. Everybody knows that. It's what we all say, at any rate. You're warm, though."),
    },
}

QUESTS = [
    # ================================================================ one each
    Q("tal_no_candle", "You've Come With No Candle", DIBBLE, "Doorkeeper's", 37, 39,
      "Oh dear, you poor thing. You haven't got a candle on! I didn't like to say so in front of the others. You're taking it very well. When did it happen? You'll be a bit confused, I expect. You're dead, you see. It goes out, and then you're dead, and you wander about. We get a lot of them through here, but they don't usually talk. "
      "You feel warm, though, which is funny. Look, I'm not a priest, I only do the door, but I'd say that there's been some sort of mistake in the paperwork. You want a new one, and they won't sell you one in town without the tallow. Fetch me some off the slugs, they're all over the hill out here, and I'll get it dipped for you. Then nobody needs to know.",
      [fetch("talq_tallow", 6), kill("Tallow Slug", 4, zone=T)],
      "The slugs are lit as well, but that doesn't count, they've got lots. If anybody stops you, then say that you've just popped out.",
      "That's lovely clean tallow, that is. I'll do you a tall one! You've got years.\n\nThere, now it's on. It's a bit crooked. You look ever so much better, there's some color in you.\n\nYou'd better go in and see Mother Snub, up at the temple. She does the new ones. She's got to teach you the words, and she'll want a look at your ears.",
      T, nxt="tal_you_no_take"),
    Q("tal_you_no_take", "The Words at the Door", SNUB, "Seven-Flamed", 37, 39,
      "Did Dibble send you in? And that's your first candle, is it, at your age? We won't talk about it. You come and stand here by me. When we get a new one, I hold them up to the First Flame, and I light them, and I teach them the words. They're usually about so big, and they usually cry. "
      "You'll have heard the words already, I think. Our cousins in your country say them all the time, I'm told. They say, 'You no take candle.' I've had travelers in here who did me an impression of it. They thought that it was very funny. I've been wanting to ask one of you for years. What is it that you think we're saying?",
      [ask("promise")],
      "You can't get it wrong, dear. You can only not have thought about it yet.",
      "So nobody did. I thought not. I'd always hoped.\n\nBut you know it now, and that's one. Say it with me, and we'll do it properly.\n\n'You don't take my candle.'\n\n*And I won't take yours.*\n\nThat's you done! You're ours, now, whatever you've got on your feet. Get yourself something to eat. And if you see anybody out there with a grey face who doesn't answer when you say it, then don't be cross with them. They've gone out. They can't hear us anymore.",
      T, nxt="tal_who_goes_out"),
    Q("tal_who_goes_out", "Who's Gone Out", LUMA, "Night-Watch", 37, 39,
      "I count the lights. I go up on the inn roof last thing, and I count every flame in Wick End, and I write it down, and then I go to bed. It was four hundred and eleven in the spring. It was three hundred and sixty last night, and nobody was ill. They were all young. They'd got inches left. "
      "I want you to look at some of them for me. There are three who still come back and stand where they used to stand, and I can't do it, I know them too well. There's Pip, over by the honey hill. There's my sister's boy, he's under the tall wickwood. And there's one by the Saucers who used to run the ferry. Hold your light up to them. Look at the wicks. I've got to know if they burned out, or if somebody's done it.",
      [steps([(112, 150, "It's a girl, and she's got honey on her sleeve. She's looking straight at you, and she isn't seeing anything. The wick's still white at the bottom. There's a pinch mark on it, like two fingers."), (170, 66, "He's standing with one paw on the tree, as if he'd just stopped for a breath. His candle's as tall as your arm. The wick's been pinched flat."), (74, 112, "He's got an oar in his hand. There's wind coming from somewhere, and it's blown right through him, and the wax has run all down the one side. Nobody's touched this one.")],
             "Hold your light up to Pip by the honey hill, then the boy in the Wickwood, then the ferryman at the Saucers", T, wrong="Luma gave you them in order: Pip first, by the honey hill, and then the boy in the Wickwood, and then the ferryman.")],
      "They won't hurt you, those three. You can talk to them, I always do.",
      "Two of them were pinched, and one of them was blown?\n\nThen it isn't an illness. It's two different things.\n\nI know who pinches. I just didn't think that he'd do it to a *girl*. It used to be thieves. It used to be a punishment.\n\nThat's the King's people, that is. They've got a pole for it.",
      T, nxt="tal_the_kings_share"),
    Q("tal_the_kings_share", "The King's Share", LUMA, "Tax-Dodger's", 38, 40,
      "We've got a king. He's called Guttering, and he's the twentieth one, and he lives over in the Long Gutter, in the Dipping House. He's quite an old man. He should've gone out years ago. The story is that he took a second candle, when his own got low, off somebody who'd died. Then he took another one. He's got a crown of them now. "
      "They call it the King's share. The snuffers come around, and they pinch you out, and they take what's left to him, and he burns it. They used to only do it over there, on the other side of the gate. Go through, and thin the snuffers out for me, and bring me back anything that they've taken. There'll be a name on it somewhere. There's always a name.",
      [kill("King's Snuffer", 7, zone=G), fetch("talq_taken", 4)],
      "They'll go for your candle first. You hold on to your hat.",
      "Oh, that's Marl's. And that one's little Dabney, he'd only just been measured for boots.\n\nThey're no use to anybody now. You can't light them again. You get the one, and it's lit once, and that's all that there is. That's what they teach you.\n\nI'll take them around to the families.\n\nYou might go and sit with old Nib, at the inn. He's eighty-one, and he's got about half an inch left, and he's always so cheerful. I don't know how he does it. It'd do you good.",
      T, nxt="tal_nibs_egg"),
    Q("tal_nibs_egg", "Nib's Egg", NIB, "Egg-Fryer's", 37, 40,
      "Sit down, sit down, you're letting the draft in. My name's Nib. I'm eighty-one, and I'm on my last half an inch, and I've been on it for a good while now. People come and they hold my hand. It's very nice. I get a lot of cake. "
      "You've got sharp eyes on you, though. You've been looking at my candle ever since you came in, and you've been too well brought up to say anything about it. Nobody here ever would. They all look at the floor, because it's so short, you see, and it upsets them. So you're the first one who's had a proper look. Go on, then. What do you think of it?",
      [ask("paint")],
      "I won't be offended. I'm past all that.",
      "So that's my secret, and it's a very stupid one. I've been dead for forty years, and I've had eleven grandchildren.\n\nI ought to have told them. I was going to do it that same night. But I thought, 'What if it's only me? What if I say it doesn't matter, and some young fool goes and blows his out, and he drops down dead?' I couldn't have that on me. So I got out my paints.\n\nBut they're not dead, are they, those ones out there? They felt it go, and they'd been told what comes next. So they went and did it.\n\nNobody's stopping them. They've just got no egg.",
      T, nxt="tal_which_way_it_leans"),
    Q("tal_which_way_it_leans", "Which Way It Leans", NIB, "Draft-Finder's", 39, 41,
      "It was a draft that did me. It came right through the town, and there'd never been one before, not in three thousand years. There's a roof on the world here. There's nowhere for a wind to come from! And now there's one every day, and it's getting stronger, and it took that ferryman. "
      "The King does the pinching, but he doesn't do that. So who's left the door open? I'm too old to go and look. You've got a nice tall candle, though. Take it through into the Long Gutter, and hold it up, and see which way the flame leans. If you do it in three places, then you'll have three lines, and where they cross, there's your door. I was a surveyor, you know, before I was dead.",
      [steps([(150, 74, "You hold still, and you wait for it. The flame lies right over, and it's pointing back at the way you came in. So it's coming from the south and west."), (128, 128, "It's stronger here, and it's cold. The flame goes blue at the bottom. It's coming straight up the gutter from the south."), (76, 186, "You've got to put your hand around it. All of the dust on the ground's been combed one way. There's a black gap in the rock down there, and it's breathing.")],
             "Hold up your candle by the Counting Gate, then in the bend of the Gutter, then above the Draft", G, wrong="It has to be done going down the Gutter, or the lines won't cross: the Counting Gate, then the bend, and then above the Draft.")],
      "Don't let it go out. I know what I said. All the same, I'd rather that you didn't, it upsets people.",
      "It's a gap in the rock, and it's *breathing*? Well, I never did.\n\nThat's the Shut Side. There's a door there. My grandfather showed me it when I was small. It was as thick as a house, and it was sealed all around with wax, and he said that there's nothing on the other side but dark, and that it goes on forever.\n\nSomebody's gone and opened that. You'd need a key for it. There's only the one key, and it hangs in the Dipping House.\n\nNow, what would a man with twenty candles want with the dark?",
      T, nxt="tal_the_door_of_the_dipping_house"),
    Q("tal_the_door_of_the_dipping_house", "Sir Sconce", CRIMP, "Dipper's", 39, 41,
      "I worked there. I was forty years in the Dipping House, and my mother before me. Every candle that's ever been on anybody's head came out of those vats. You'd get a message that there was a baby coming, and you'd dip one, and you'd think about it while you did it. You'd think of something kind. That's all that goes into it, really. It's tallow, and a bit of string, and that. "
      "He stopped us making them. There hasn't been a baby's candle dipped in two years. He's got them all pouring guards now. There's Sir Sconce on the door, and he used to be such a gentleman, he held my umbrella. And on the floor of the first room there's something that I'm ashamed of. It's a batch that went wrong. I was on shift. Would you see to them both? I'd like to go back in there, and I can't get past.",
      [boss("Sir Sconce, Who Has the Door", D), boss("The Batch That Went Wrong", D)],
      "If the batch gets hold of you, then get your friends to pull you out before it's set.",
      "You got through! Is the big vat still standing? Is the blue one?\n\nI'll tell you what I did. I was dipping, and they came in and they told me about my husband. I didn't stop. I ought to have stopped, and I'd got forty on the rack, and I just went on. You mustn't ever dip when you feel like that. It got up off the rack, and it was all of them, all in one.\n\nSo that's gone. I can stop thinking about it.\n\nIt's Mother Dip that you'll have to watch for. She's in the long room. She taught me everything that I know.",
      T, nxt="tal_eight_more_arms"),
    Q("tal_eight_more_arms", "Eight More Arms", CRIMP, "Wick-Twister's", 39, 41,
      "She was the best there's ever been. She could dip ten at a time, and think of something different for every one. She got old, and her hands went, so she made herself some more hands. She made them out of wire and wick. It was two of them, and then it was four. And the King said that he wanted guards, and she'd got all of those arms, and she'd stopped thinking of anything at all. "
      "There's something up in the rafters over her, as well. It came for the light, and it's got fat on wicks, and all of her moths call it Majesty. You can't get to the Mother without it coming down on your head. I don't want her hurt. I don't suppose that there's a way to do it without. Would you just make her put them down?",
      [boss("Her Dusty Majesty", D), boss("Mother Dip, Who Makes Them All", D)],
      "She'll have one on the go when you get there. She's always got one on the go. Don't let her finish it.",
      "Did she put all eight of them down?\n\nAnd then what did she do?\n\nShe looked at her own two. Oh, my poor Mother.\n\nHere, she'd got this in her apron, had she? That's a baby's candle. It's a lovely one. It hasn't got a name on it yet. She'd been making it on the quiet, under the bench, with her real hands.\n\nI'm going to go in there tonight and light the vats.",
      T, nxt="tal_the_twentieth"),
    Q("tal_the_twentieth", "The Twentieth", LUMA, "Kingless", 40, 41,
      "I did the count again. It was three hundred and forty-four. I've been thinking about it, and I've been trying to be fair. I'd be frightened too, if I were him. He's a hundred and nineteen, and every night he's got to sit there and watch twenty of them burn down, and think about where he's going to get the next one. But that's Marl on his head, and that's Dabney. "
      "I've got a paper here from Mother Snub that says he isn't the king. I don't know if it works like that. You'd have to go in and show it to him, and I think that he'd set fire to it. So you'd better take your friends. He's in the last room, on that great melted chair, and he can't see you very well, because of all the wax. Go and tell the King that it's time.",
      [boss("King Guttering the Twentieth", D)],
      "He'll light one off the other, if you give him the chance. You've got to keep putting them out. I know how that sounds.",
      "I saw it from the roof. There were twenty of them in that top window, and then there were nineteen, and it went right down to one. That'd be his own. He'd still got it. It was hardly the size of a pea.\n\nWhat did he say?\n\n*'Is that all it was?'*\n\nWhat did he mean by that? What was all it was?\n\nIt went out, and he was still talking to you.\n\nI think that I'd better sit down. I think that you and Nib had better tell me about something.",
      T),
    # ================================================================ the choice
    Q("tal_tell_them", "Tell Them", NIB, "Plain-Speaker's", 40, 41,
      "Well, she knows. She came in here, and she looked at my bit of tin, and she shouted at me for an hour, and then she had some cake. She wants it told. She wants everybody up at the First Flame, and she wants me on a crate, with my hat off. I'm eighty-one, and I've got a good thing going. "
      "She's right, though. There are fifty of them standing out there in the dust, waiting to be dead, and it's because of a thing that somebody told them. If I'd said so forty years ago then they'd be having their tea. So I'll do it. I've only got to say it out loud. The King's snuffers won't like it, they've got no job after this. Would you stand in front of the crate?",
      [stand("tal_tell_them", "Stand by the crate at the First Flame while Nib tells them about the egg")],
      "It's this, or it's what Mother Snub wants, and it can't be both. Once it's been said, you can't put it back in the box.",
      "I was on that crate for two hours. They wanted to know about the egg. They wanted to know *everything* about the egg.\n\nDo you know what they did? They went out into the Gutter, all of them, in the dark, holding on to each other's tails. They went to every one of those poor souls, and they said, 'It's all right, it doesn't count. Do you want some supper?'\n\nThere's a few that didn't hear it. They'll try them again tomorrow.\n\nMother Snub's not talking to me. She'll come around. She's still got hers lit. A lot of them have. They say that it's only that they like it.",
      T, requires_quests=["tal_the_twentieth"], excludes_quests=["tal_light_them_again"], nxt="tal_the_other_half"),
    Q("tal_light_them_again", "Light Them Again", SNUB, "Wick-Lighter's", 40, 41,
      "Nib's told me. I've known about it for years, dear. You don't stand next to a man at every funeral and not notice that he's wearing a bit of tin. He wants to tell them all that it doesn't matter. And he's right, it doesn't, and I'm asking you not to let him. "
      "You've seen what they're like with each other. They're so careful. They walk around each other on the stairs. You put out four hundred candles, and what have you got? You've got four hundred people in a cave. So I'll tell them something else. I'll tell them that you can be lit again, by a friend, off of theirs, and that it's always been so, and I've only just found the page. I'll write the page. The Gone-Outs in the Unlit Rows won't come quietly, they've forgotten how. Knock the cold out of some of them, and get me clean tallow, and I'll do the rest.",
      [kill("Gone-Out", 6, zone=G), fetch("talq_tallow", 5)],
      "It's this, or it's Nib on a crate. You can't un-tell a thing, dear, but you can always tell it later.",
      "I lit the first one off my own collar. It was that girl, Pip. I said, 'You don't take my candle.' And she looked at me, and she said, 'And I won't take yours.' Then she asked me what day it was!\n\nThey've got it into a line, now. Each one lights the next. There's never been such a noise in here.\n\nThen Nib came, and he'd brought his real one. He'd kept it in a drawer. I lit it for him, and he said, 'You wicked old woman,' and he's been crying into his whiskers ever since.\n\nIs it a lie? I don't know. I said that you could be lit again. And look at them.",
      T, requires_quests=["tal_the_twentieth"], excludes_quests=["tal_tell_them"], nxt="tal_the_other_half"),
    Q("tal_the_other_half", "The Other Half", SNUB, "Promise-Keeper's", 40, 41,
      "There's one more thing, and it's a long way, and I wouldn't ask it. I keep on thinking about our cousins, up there in your mines, saying half of a promise to people with swords. How many years has it been? I've had it written out. It's got both of the halves on it, and there's a bit of wax on the bottom where I've put my paw. "
      "You're the only one of ours who can go up there and not get chased. I want it to go to somebody who's heard it. I don't want a lord, he'd only put it in a drawer. I want somebody who's been down a mine, and who's heard us say it, and didn't know. Luma says that you've got a big red city with a lot of old soldiers in it. There must be one of them who can't sleep.",
      [deliver("talq_words", "Take the words to Old Sergeant Hroth, who guards the ore wagons in Orgrimmar")],
      "Don't read it at him. Just put it in his hand, and sit down next to him.",
      "I can't read this without my... give it here.\n\n*You don't take my candle, and I won't take yours.*\n\nI was twenty-six years on mine clearance. We did Durotar, and we did the Barrens, and I was up at Hillsbrad. They all said it. Every single one of them said it, and they'd hold their paws up, like that. We used to say it back at them, in a funny voice.\n\nThey were waiting for me to say the rest of it.\n\nThere was a little one, at the back of Dustwind Cave. He said it to me three times. He kept on saying it slower, as if I hadn't understood him.\n\nLeave me the paper. Go on, now. There are kobolds in the pit under the south wall this very week, and I've got the order here on my desk, and I think that I'm going to go down there by myself.",
      T, turn_in_npc_id=SERGEANT, grant_items=carry("talq_words", "The Words, Both Halves", "It's written out in very careful Orcish, and there's a paw print at the bottom, in wax.")),
    # ================================================================ Wick End, and what's around it
    Q("tal_open_flames", "Four Hundred Open Flames", DEREK, "Inspector's", 37, 39,
      "I'm Derek Plumb. I did twenty-two years with West Yorkshire Fire and Rescue, and then I did eight as an inspector, and I've seen some things. I closed down a nightclub that was made of straw bales. Do you know what this town's built out of? It's built out of *wax*. The walls are wax, and the street's wax. There's a naked flame on every single person in it, and they've never heard of a door that opens outward. "
      "I haven't slept since I got here. I've drawn up a list. I'm not going to get them to put the candles out, I'm not daft. But I can get rid of the runoffs. It's when a big lump goes soft, and it gets up, and it walks off down the hill, still alight. There were three in the high street last week. You get rid of those, and I might shut my eyes for an hour.",
      [kill("Runoff", 7, zone=T)],
      "Don't use water on them! It's a fat fire. That's how you lose your eyebrows.",
      "That's seven off the list. There are two hundred and six left, but I've had worse Mondays.\n\nI said to the innkeeper, 'What do you do if there's a fire?' She thought about it. She said, 'We've got one, thank you, dear, it's in the kitchen.'\n\nThey've made me a hat. It's got a candle on it. I'm the fire inspector!\n\nI've been wearing it. It'd be rude not to.",
      T, nxt="tal_means_of_escape"),
    Q("tal_means_of_escape", "Means of Escape", DEREK, "Fire-Warden's", 38, 40,
      "Right, item two on the list is means of escape. If that lot goes up, then where does everybody go? You've got to have an assembly point. You want three of them, and they want to be a long way from anything that drips. I've marked them on a plan, but I did it from the roof, with a telescope, and I don't trust it. "
      "Would you walk it for me? You'd start on the flat bit by the south road, and then you'd go to the edge of the Saucers, and then right up to the hard ground under the amber falls. You stand there, and you look up, and you think, 'If I was four feet tall and in a panic, would I be all right here?' It's a very useful thing to think. I've thought it everywhere that I've ever been.",
      [steps([(146, 160, "It's flat, and it's open, and there's nothing over you but roof. There's a small family having a picnic on it. They offer you a bun."), (82, 120, "It's cooler down here by the pools. You'd have room for a hundred. There's a sign already, and it says 'Mind the Edge', so somebody's thought about it."), (64, 56, "It's hard as brick underfoot, and there's a good echo. You look up at the falls. It's a hundred feet of old wax, right over your head, and you can hear it ticking.")],
             "Walk Derek's assembly points: the south road, then the Saucers, then the hard ground under the falls", T, wrong="Derek's numbered them. It's the south road first, then the Saucers, and then the falls.")],
      "Take your time, and don't run. That's rule one. Nobody ever does rule one.",
      "Not the falls, then. I'll cross that off. I knew it, I had a feeling in my knees.\n\nThat's two, though! That's two more than they had. We're having a drill on Thursday. I've got a bell.\n\nI had a card that I used to give to people. It said, 'Get out, stay out, call us out.' I tried it on them, and Mother Snub said, 'Out *where*, dear?'\n\nI hadn't got an answer for that. I've been thinking about it.",
      T),
    Q("tal_no_seconds", "No Seconds", POSY, "Innkeeper's", 37, 39,
      "They've been at the curtains. They've been at the tablecloths, and yesterday one of them sat down on Mr. Nib's own head. It's the moths! They come in off the Wickwood when the lamps go up, and they'll eat anything with a wick in it. They used to just bump about a bit. I never minded that. But they've started to come in a crowd. "
      "I had a full house on Friday, and by nine o'clock there were four guests sat there in the dark, with their hats chewed, not knowing whether to order. It's no way to run an inn. Would you go up there and cut the moths down for me? And if they've left any of the wicks, then bring them home. I can plait them.",
      [kill("Singed Moth", 8, zone=T), fetch("talq_wick", 4)],
      "They'll come straight at your light. So you needn't bother looking for them.",
      "Oh, that's a weight off. Look at this one, there's two inches of good wick on that.\n\nI'll do you a pie. You're not from the King, are you? You'd have said. Only there's a gentleman upstairs who's paid for a week, and he's never lit his lamp, and he asked me how tall everybody was.\n\nI told him that we don't measure.",
      T),
    Q("tal_hum_first", "You Hum First", HUM, "Honey-Hummer's", 37, 39,
      "You didn't hum. You've got to hum! You can't just walk up on them like that, how would you like it? You go 'mmm', like that, down in your nose, and they know that it's you. I've had these hives since I was nine, and I've been stung the once, and that was the day that I'd got a cold. "
      "They won't have it, though, this lot by the big arch. They've gone sour. They're twice the size that they should be, and I hum at them, and they hum something back that I don't like. It's the drones who are doing it. They're supposed to sit about! I need them driven off, before they turn the others, and I need their comb out of there, for it'll be as black as boots.",
      [kill("Amber Drone", 7, zone=T), fetch("talq_comb", 4)],
      "You'd better hum anyway. It won't stop them, but it's good manners.",
      "Ooh, that's dark. That's gone right over. You couldn't put that on toast, it'd take the toast.\n\nDo you know what they're feeding on? It's all soot, and it's coming in on the draft, and it settles on the flowers. Well, we've no flowers. It settles on the mushrooms.\n\nThere was one sat in the middle of them, wasn't there? She was big, and quite calm about it all, as if she was in charge. That's who's doing the humming.",
      T, nxt="tal_whos_in_charge"),
    Q("tal_whos_in_charge", "Who's in Charge", HUM, "Queenless", 38, 39,
      "She isn't the queen. That's what's bothering me. I know the queen, I've known her for years, and she's a very retiring sort of person. This one's just turned up. She's sat down in the middle, and she's told everybody that she's in charge, and they've believed her! It happens with people as well. "
      "I went up last night, and I listened. She's got them all humming the same note, and it's a cold one, it's got no middle in it. It isn't one of ours. I think she's heard it through that gap, from whoever's on the other side, and she's learned it off them. You'll have to have it out with her. I can't, I'd only try to see her side of it.",
      [kill("The Bee Who's in Charge", 1, zone=T)],
      "Go for her, and not for the rest of them. They'll stop when they've got nobody to ask.",
      "They've gone quiet. That's just the ordinary quiet.\n\nI had a look at them, and they were all sat about, looking at each other. It was a bit embarrassing for everybody. So I hummed, and one of the old ones hummed back.\n\nI've been trying to get that other note out of my head. It goes down at the end. It isn't angry. It's more like somebody calling a sheep in.\n\nHere, have a jar. It's off the good hill.",
      T),
    Q("tal_what_the_diggers_found", "What the Diggers Shed", STITCH, "Coat-Maker's", 37, 39,
      "I make a coat. It's just the one, really. I've been making it for thirty years, and people buy it before it's done, and I start again. You take a bit of everybody's old one, and you put it in. It's a good warm coat, and it's got half the town in it. But it isn't proof against a draft. We never needed one that was! "
      "So I've been looking at the diggers, down by the Saucers. They go right through a hill of cold wax, and they come out the other side with a coat on like a dinner plate. They shed it, when they've grown. If I had some of that, then I could sew it into the lining. They're awful bad-tempered about it, mind. I'd say that you'll have to put a few of the diggers down first.",
      [kill("Crusted Digger", 6, zone=T), fetch("talq_plate", 4)],
      "They come up under your feet. If the floor gets warm, then that's one of them, and you'd better hop.",
      "Will you look at that? It's as light as a biscuit. I could get four in each side.\n\nYou give me your sleeve. No, just the corner of it, you won't miss it. You're in the coat now.\n\nI had an outsider ask me what it's *for*, if I never finish it. I said that I didn't know what he meant. He's in it too. He's under the left arm.",
      T),
    Q("tal_what_soot_wants", "What the Soot Wants", PEG, "Schoolteacher's", 38, 40,
      "I've got nineteen in my class, and they've all stopped doing their sums, and it's because of the soot. It comes in under the door. It curls up in the corner, and it's got two little red eyes, and it writes on the board when I've got my back turned. It isn't rude. It's only ever the one word. It writes 'more'. "
      "We've always had a bit of soot. You get it on the ceiling, and you wipe it off. It's what's left when a thing's burned, that's all, and it never wanted anything before. But there's been so much burned over in the Gutter, so many at once, that it's started to get ideas. Would you clear it out from the Wickwood, for me? They walk to school through there.",
      [kill("Soot Curl", 7, zone=T)],
      "Shut your mouth when it comes at you. It'll go for the inside.",
      "They came in this morning with clean faces. I nearly didn't know them.\n\nI asked them what the soot was. It was for a composition. I thought that they'd say it was a monster.\n\nOne of them put, 'It's people's candles that didn't get to finish.' She's only six.\n\nI've given her a star. I went and stood in the cupboard for a bit, afterward.",
      T, nxt="tal_the_smoke_that_stayed"),
    Q("tal_the_smoke_that_stayed", "The Smoke That Stayed", PEG, "Cold-Stub's", 38, 40,
      "There's a cave on the south side called the Cold Stubs. It's a graveyard. When you've gone out, properly gone, when you were old and it was time, they take what's left of your candle there, and they put it in a saucer, and it's got a little shelf. I've got my mother there, and I've got both of my gran's. There are thousands. You can go in and say good morning. "
      "You can't now, though. There's something in there that's come up off the oldest ones. It's smoke, and it stayed. It's lying on the shelves like a cat, and it's breathing all of them in. Some of the stubs have got up, and they're walking about, and they're bumping into the walls. That's somebody's gran! I can't take the children in there to see that. Would you put the stubs back to sleep, and clear the air?",
      [kill("Cold Stub", 5, zone=C), boss("The Smoke That Stayed", C)],
      "Say good morning when you go in. It's only manners, and it can't do any harm.",
      "I took them this afternoon, two by two. They'd all brought a cloth. We did the first four shelves.\n\nThe little one, the one with the star, she found one with no name on it. She asked me whose it was, and I didn't know. So she's put her own name on it. She says that they can share.\n\nI don't know what I'm supposed to be teaching these children. I've only got long division.",
      T),
    Q("tal_burning_question", "It Burns Better Down Here", BRANNOCK, "Bellows-Man's", 38, 40,
      "I can't get it hot enough. I've got tallow, and I've got wax, and I've got more tallow! It's a lovely light, and it'd cook you an egg, but it won't so much as blush a bit of mithril. My father only ever made spoons. I want to make a *hinge*. That Derek's asked me for a door that opens the other way, and I've been lying awake with it. "
      "There's good ore in the wall of the Gutter, and nobody's ever touched it, because what would you do with it? But there's a new wind coming up through there, isn't there? You can lose a hat in it. So I've made a pair of bellows out of a door that isn't being used. You bring me the ore, and I'll stand it in the draft, and we'll see what happens.",
      [gather("ore_mithril", 5)],
      "Look for it where the wax has worn thin. It's got a sort of a blue look to it.",
      "No, stand further back than that!\n\nIt went *white*. Did you see it? It went white, and it sang!\n\nThat's the first hinge that's ever been made in Wick End. Listen to that. It doesn't even squeak.\n\nIt's a terrible thing, that draft, I know that it is. It's put out I don't know how many. It's only that if you stand in just the right place, and you've got something heavy to hold on to, then it's the best fire that there's ever been.",
      T),
    Q("tal_hat_garden", "The Hat Garden", MOSSY, "Hat-Gardener's", 37, 39,
      "Don't pull at that, it's growing. I keep them on my hat, because it's warm up there, by the flame, and I always know where they are. That one's for coughs. That one's for if you can't stop thinking. This big one isn't for anything, he just lives there. "
      "I've run out of the leaf that goes with them, though. It's fadeleaf, and it used to come down the hole from your side on somebody's boots, and it's taken to the Tallows like a duck to water. You'll find it out by the hills, wherever there's a bit of dirt showing. If you've got the eye for herbs, then would you fetch me some? There's a lot of coughing at the school. It's that soot.",
      [gather("herb_fadeleaf", 5)],
      "Take the outside ones, and leave the middle. Then it'll be there for the next person, and that might be you.",
      "Oh, that's lovely, that is. You've left the roots on, look, you've been taught.\n\nHold still a minute. You've got one starting, just there behind your candle. It's only a little brown one. It must've come in on the leaf.\n\nI wouldn't pick it. I'd give it a week, and see what it says.",
      T),
    Q("tal_cook_with_it", "You Can Cook With It", DOLLOP, "Pie-Maker's", 38, 40,
      "You can fry in it, and you can bake with it, and you can seal a jar. I've done a pudding that's nothing else. You can have too much of a good thing, though. I'd give my back teeth for a bit of fish that didn't taste of candle. "
      "There used to be some in the Saucers. They were little blind ones, and they'd come up to the light, and you could have them with a bit of vinegar. There's a thing in there now that's eaten the lot. He's called Drizzle, he's a slug, and he's the size of a cart, and he's older than the inn. He's got about sixty flames on him. He's quite pretty, from up the hill. Go and shift old Drizzle for me, and I'll do you the first plate.",
      [kill("Old Drizzle", 1, zone=T)],
      "Don't stand downhill of him. When he goes over, he goes over.",
      "Is he really gone? I could kiss you, only I'd set you alight.\n\nThere's one there, look, it's come right up to the edge. There's a whole family of them. They must've been living in the mud, and waiting for him to die.\n\nI'm not going to eat those. Not the first ones. We'll let them get their breath back.\n\nWould you like some pudding?",
      T),
    Q("tal_a_candle_for_somebody", "A Candle for Somebody", CORA, "Quiapo", 37, 39,
      "Kandila, very cheap! You want one for love, or for exams? My name's Corazon, and I had my table outside Quiapo church for thirty-four years, right by the door. There's red for love, and green for money, and white is for somebody who's died. Black, I don't sell you, you go home and think about it. I went to sleep behind my table on a Friday, and I woke up here. I thought, 'Well, Lord, that's very funny.' "
      "Nobody buys from me here, they've all got one already! So I give them away. I give one to everybody who comes in by that door, because nobody walks this far in the dark for nothing. Come, sit down here. You don't have to pay me. You've only got to tell me what color, and who it's for, and I'll light it, and I'll keep an eye on it for you.",
      [ask("white", "red", "yellow")],
      "You don't have to tell me the name out loud. You can only think it. He's got good ears.",
      "You see how it's gone straight up? That's a good sign. That, or the draft's stopped.\n\nI light one every night for my husband. Before, I'm thinking that he's looking for me, in Manila, he's going to every hospital. Now I'm thinking, maybe he only came home, and he saw my table was gone, and he said, 'Ay, she sold everything.'\n\nThat's the one I pray for. It's not less true, no? Nobody's come to tell me.",
      T),
    # ================================================================ the Long Gutter
    Q("tal_two_candles", "Two Candles", WIDOW, "Widow's", 39, 41,
      "He's called Osric. We were married for nineteen years. He went over by the Unlit Rows to mend a fence, and the draft came through, and he felt it go. He came home. He put his tools away in the right place, and he sat down in his chair, and he looked at me as if I was a wall. In the morning he'd gone out to stand with the rest of them. "
      "I've got his candle. He'd left it on the hook. There are eight inches on it! He's out there somewhere, and there are so many of them, and I can't look every one of them in the face, though I've tried. He had a gray coat on, and he'd one button that I'd sewn on in blue. Would you take your light down the rows? You'd start at the top end, by the fence, and go along to the middle, and then down to the bottom.",
      [steps([(104, 88, "There are eleven of them by the fence, in a line, as if they're waiting for a bus. None of them has got a gray coat."), (114, 96, "They turn to look at your light. They all do it together, and it's very quiet. There's a gray coat, but the buttons are all black, and she's somebody's mother."), (120, 102, "He's standing by a post that's come loose, with one paw flat on the top of it, holding it up. It's a gray coat. The third button's blue.")],
             "Carry your light down the Unlit Rows, from the fence to the middle to the bottom end", G, wrong="Marta said to start at the fence, and go along to the middle, and then down to the bottom end.")],
      "They won't hurt you if you go slowly. They only want to see what's shining.",
      "He was holding up a post? That's my Osric. That's the fence that he went out to mend.\n\nI went down there, and I took hold of his sleeve, and I said the words, and he didn't say them back. But he looked at the candle, and he looked at me, and then he reached out and he straightened my collar. He always did that. He did it every single morning, and it used to drive me up the wall.\n\nHe's *in* there.\n\nWhy would a dead man care about my collar?",
      G),
    Q("tal_tansy", "Tansy", WIDOW, "Name-Reader's", 39, 41,
      "You found that on one of the snuffers? Let me see it. That's Tansy, that is. She was the ferryman's girl. I didn't know that they'd got her as well. She was going to be married in the spring, and she'd made that ribbon herself. "
      "There's a captain. They bring them all to him, and he measures them, and he writes it in a book, and he only sends the long ones to the King. He keeps the short ones for himself, to read by. He's called Pinch, and I don't know what he was called before that. He stands about up by the Counting Gate, with that pole. I'd like there not to be a Captain Pinch. I'm not a violent woman. I'd just like it.",
      [kill("Captain Pinch", 1, zone=G)],
      "He'll go for your light, and he's quick. Keep a friend close by, with another one.",
      "Is that the book?\n\nThere's hundreds in here. He's put how long they were, and what they were wearing. He's got such neat writing. He's put 'Osric, fence-mender, eight inches, not collected.'\n\nI'm going to keep this. Somebody's going to have to go down those rows, one day, and call out all of the names, and I'd like it if they'd got them right.",
      G),
    Q("tal_a_number_and_a_column", "One Candle, Cream, Lit", CODEX, "Cataloguer's", 39, 41,
      "I'm with the Crimson Codex. We've had a camp under Alterac for three years, and we've catalogued eleven thousand objects, and I was told that there wasn't anything past the place where the light stops. I walked for two days in the dark with my hand on the wall. Then I came around a corner, and there was a man selling pies. "
      "I've filled four books! I've got one entry that won't sit right, though. It's the guards. They're poured, from the same mold, and they come out of that House forty at a time. I've measured nine of them, and every one's got something pressed into its chest, on the inside, where nobody'd see it. I need a few more to be sure. You'd find the guards in the Dipping House, and I'm afraid that they'll object.",
      [kill("Poured Guard", 8, zone=D)],
      "Do try to break them neatly. If it's possible, I'd like the fronts.",
      "It's a thumbprint, in every one of them, and it's always the same thumb. She's pressed it in while it was warm. It's what you'd do with a pie.\n\nI believe it's Mother Dip. She was told to make soldiers, and she did as she was told, and she put that in where he wouldn't find it.\n\nMy form's got a column for 'Purpose'. I've been looking at it for an hour. I think that I'm going to write 'Loved', and see if anybody at the Bastion sends it back.",
      G),
    Q("tal_forty_winks", "A Letter for the Third Row", FENWICK, "Runner's", 39, 41,
      "I carry the post, and it's from Wick End down to the Dipping House, and I've done it in under an hour. I'm the fastest there is! You've got to be, or the flame doesn't keep up. I've got one letter that I can't deliver, though. I've been carrying it for a month, and I've gone right past the place four times. "
      "It's for Osric. He's gone out, you see. He's stood in the third row, and he won't know what it is. I've looked, and there isn't a rule about it. The post's got to go to who it's for. It's from his sister, and she's in the mines, up on your side, and she doesn't know. Would you take it to his wife? She's over by the Rows, with the two candles. I've stood behind a rock and watched her, and I couldn't do it.",
      [deliver("talq_letter", "Take Osric's letter to Marta, by the Unlit Rows in the Long Gutter")],
      "If she asks why it's late, then it's my fault. Say that I had a stone in my shoe.",
      "It's from Bettany. She writes such a big hand, look, you can read it from here.\n\n'Dear Os, it's all go here. We've got a new seam, and a man with a sword comes on Thursdays. I hope that your knee's better. Mine went out last week in the wet, and I was so frightened, and then nothing happened. I haven't told the others. I lit it again off the lamp. Do you think that I'm in trouble?'\n\n...\n\nI've got to read that again.\n\nThat's what she's put, look. She's put that *nothing happened*.",
      G, turn_in_npc_id=WIDOW, grant_items=carry("talq_letter", "Letter for Osric", "It's come a long way, and it's been carried about for a month. It's addressed in very big writing.")),
    Q("tal_what_it_brings", "What It Brings With It", SQUEAK, "Draft-Sitter's", 39, 41,
      "Shh, you sit down low, here, behind the rock, and keep your paw around it. I come every day. They all think I'm cracked. That's the Draft, down there. It put my dad out, he had the ferry. I was going to be angry at it. I came down here with a big stick. "
      "Only it's got things in it. There, did you hear that? That's a bell. There's somebody in there, and they've got a bell, and it's always at the same time of day. I can't get all of the tune from here, because the rock's in the way. You'd hear a bit of it from up on the bend, and a bit from the wall on the west side, and then you'd get the end of it right down by the gap. I'm not allowed to go that close. I promised my mum.",
      [steps([(70, 188, "It's faint up here. It goes *dum, dum*, and then there's nothing for so long that you think you've made it up."), (56, 193, "It's clearer by the wall. There's a long note, and it hangs there. You can smell something, and it takes you a minute, because it's grass."), (44, 210, "It's right in your face, and it's cold. The last note goes down at the end, like somebody calling a sheep in for the night. And then, a very long way off, something says *baa*.")],
             "Listen to the Draft from the bend, then from the west wall, then right down by the gap", G, wrong="You've got to get the tune in order, or it isn't a tune. It's the bend first, then the west wall, and then the gap.")],
      "If you hear the bell, then stop still. It's rude to stamp about while somebody's playing.",
      "*Dum, dum*, and then there's a long one, and then it goes down at the end. I've got it! I've got the whole thing!\n\nIt's not for us, is it? I don't think that they know we're here. It's just somebody calling somebody in for their tea.\n\nI thought that it was going to be a monster. I'd have liked it better, I think. I don't know what to do with my stick.\n\nIt's all dark in there. They must have got awfully good at the bells.",
      G),
    Q("tal_smells_of_grass", "Something That Smells of Grass", CORA, "Peddler's", 38, 40,
      "You know what they never had, these people? They never had flowers. I tell them, 'At my table there was sampaguita, there was jasmine, you'd smell it from the bus.' They look at me like I'm talking about the moon. They don't know about the moon also. "
      "I'd like to do one candle with a real smell in it, for that girl who sits by the Draft, whose father's gone. She's always asking me what's grass. There's purple lotus growing down there in the Gutter, where the wet comes through. It's not jasmine. But I put it in the wax, and I close my eyes, and it's not so far. You get me some, ha? You pick it nicely.",
      [gather("herb_purple_lotus", 4)],
      "Smell it first, before you pick. If it smells like nothing, then leave it, it's not ready.",
      "Ay, that's good. That's very good. Wait, I'm putting it in now.\n\nSmell it now. No, close your eyes.\n\nIt's six in the morning, and it rained, and the lady with the garlands is just sitting down. There's a jeepney, he's got the radio on.\n\nI'm going to give the girl this one. I'm going to tell her, 'This is grass, and this is flowers, and this is Manila.' She'll have to work out by herself which one is which.",
      T),
]
