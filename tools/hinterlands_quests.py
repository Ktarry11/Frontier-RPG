"""The Hinterlands' quests, talks and scripted fights (docs/hinterlands_brief.md). Read by tools/hinterlands_data.py; about half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

B, V, J, C, R = "hinterlands_west", "hinterlands_east", "jinthaalor", "weavers_cut", "skulk_rock"
N = "stair_under_the_stair"
(SASSI, RIX, VOLTARO, GRANNY, ELDER, WILF, ZUKA, OTHA, MARROK, JERZA, DRUM, MISHTA, TANJI, MORAG) = ("hin_innkeeper", "hin_shop", "hin_smith", "hin_granny", "hin_elder", "hin_mason", "hin_herbs", "hin_cook", "hin_hide", "hin_boat", "hin_drum", "hin_guard", "hin_soup", "hin_rescue")
ANGUS, RHONA, DOUGAL, ELSA, NKECHI, YSONDE, JUMA, ZALANI, ZUNJARI = "hin_bothy", "hin_gate", "hin_brewer", "hin_elf", "hin_spider", "hin_dream", "hin_look", "hin_altar", "hin_stone"

STARTER_DROPS = {"Vilebranch Headhunter": [("hinq_token", "Net-Weight, Carved", "It's a stone with a hole in it, off of a fishing net. Somebody's scratched a boat on the one side, and on the other side there's a woman waving.", 0.12)]}
STARTER_IDS = {"hinq_token": "hin_something_to_finish"}
FETCH_DROPS = {
    "Vilebranch Headhunter": [("hinq_chip", "Chip Off a Step", "It's a corner of new stone, and there's a thumbprint in the dust on it.")],
    "Grounded Razorbeak": [("hinq_primary", "Flight Feather, Unused", "It's as long as your arm, and there isn't a mark on it. It's never been anywhere.")],
    "Saltwater Snapjaw": [("hinq_snapmeat", "Good Bit of the Turtle", "There's only one good bit, and this is it.")],
    "Shadra's Broodling": [("hinq_silk", "Hank of Hollow Silk", "You could hang a bridge off it. It hums when you walk.")],
}
CALLED = {"Silvermane Howler": "silvermanes", "Grounded Razorbeak": "gryphons", "Vilebranch Scout": "scouts", "Shadra's Broodling": "spiders", "Granite Bear": "bears", "Ravine Shrieker": "shriekers", "Queen of the Roost": "Queen", "The Grey Who Walks Behind": "Grey",
          "Saltwater Snapjaw": "snapjaws", "Vilebranch Headhunter": "headhunters", "Vilebranch Soul-Drummer": "drummers", "Cliff Gryphon": "gryphons", "Jade Ooze of the Rock": "oozes", "Seradane Sleepwalker": "sleepwalkers", "Grandfather Snapjaw": "Grandfather", "The One Who Fell Off": "fell",
          "Step-Layer, Long Dead": "dead", "Vilebranch Kennel Dog": "dogs", "Gust That Can't Get Out": "gusts", "Toll-Keeper Mazj'in": "Mazj'in", "Old Gnasher": "Gnasher", "Vile Priestess Hexx": "Hexx", "The Wind Under the Stair": "wind", "Step Nine Thousand and One": "step", "What They Thought Was Up There": "chair",
          "Fallen Axe-Bearer": "axe-bearers", "Fallen Headhunter": "headhunters", "Fallen Witch Doctor": "doctors", "Landing Ghost": "ghosts", "The First One Over": "first", "Ix'wani, Who Pairs the Sandals": "Ix'wani", "Everybody Who Landed": "landed", "High Priest Mal'kiri, Who Did the Pushing": "Mal'kiri", "Somebody Who's Still Falling": "falling", "The Hand in Your Back": "hand",
          "Web-Hung Broodmother": "broodmothers", "Thread-Runner": "runners", "The Last of Shadra's Daughters": "daughters", "Green That Got In": "green", "Rock-Sick Bat": "bats", "The Slow Green": "green"}

FIGHTS = {
    "hin_the_long_way_up": dict(zone="Hinterlands East", at=[104, 188], radius=5, level=51, waves=[["Vilebranch Headhunter", "Vilebranch Headhunter", "Vilebranch Soul-Drummer"], ["Vilebranch Headhunter", "Vilebranch Soul-Drummer", "Vilebranch Soul-Drummer"], ["Vilebranch Headhunter", "Vilebranch Headhunter", "Vilebranch Soul-Drummer", "Vilebranch Soul-Drummer"]], where="the foot of the stair at Jintha'Alor",
                                intro="She hands you the bowl of beans. She puts one hand on her knee, and she goes up the first step, and then she goes up the second one. She stops for a breath on every tenth. There are Vilebranch coming down out of the trees behind you, and they've got axes, and they haven't looked at who it is.",
                                between=["You look up. She's got as far as the first landing. There's a dead man there, with a stone on his shoulder, and she's stopped in front of him, and she's patting his arm. He puts the stone down.", "It's gone quiet further up. The slow drum's missed a beat. You can see her, if you shade your eyes. She's very small. All the way up the stair, one after another, they're turning around to look at who's come."],
                                won="The last of them gets up on one knee, and he looks past you, and he sees her. He knows her. You can tell by the way that he drops the axe.\n\nShe's sat down. It's about halfway, and she's found a good flat step. The dead are sitting down on either side of her, as far as you can see, up and down. There must be thousands.\n\nYou can't hear what she's telling them. You can see her hands going, though. She's showing them how you do beans."),
}

TOPICS = {
    "hin_the_same_hand": {
        "slaves": ("\"The Vilebranch have got slaves. They're cutting it at night.\"", "I thought so too, for the first week. A slave cuts a hundred stones, and by the end of it you'd know his work anywhere. You'd know his good days, and his bad ones. I've never seen the same hand twice."),
        "magic": ("\"It's magic. Nobody's cutting it.\"", "Magic doesn't slip. Come here, look at this one. You see the scratch? He slipped, and he said a bad word, and then he turned it so that it wouldn't show. That's a person."),
        "one": ("\"Everybody cuts one. Just the one each.\"", "Yes. Yes! You've got the eye!\n\nNine thousand steps, and nine thousand masons, and most of them never held a chisel before in their life. This one was a fisherman, he's cut it like a fish. This one was very old. This one here's a child's, and somebody's helped.\n\nIt's one each, and then they don't come back to do another. And there's a new one every night. So I asked the Elder, 'How many people die in this valley?' He went and he sat down.\n\nHe said, 'About one a day.'"),
        "giant": ("\"There's one mason, and he's very old.\"", "Nine thousand steps, all by himself? I'd like to meet him! No. I'd know him by now. We'd be friends."),
    },
    "hin_doing_beans": {
        "witch": ("\"You're a witch.\"", "Oh, I've been called worse than that by better-looking people. Do your beans."),
        "dead": ("\"You're one of the dead, off the stair.\"", "Cheeky. I've got a few years on me, but I'm warm, feel that. You're getting colder, though. It isn't the dead who came down."),
        "loa": ("\"It's you. You're the one that they're climbing up to.\"", "Mm. You've gone and split that one, look, you pushed too hard.\n\nI had a nice seat up there. I could see both of the seas. They'd come up, and they'd tell me about their babies, and I'd listen. I was a very good listener. Then somebody told them that I'd like it better if they threw a man off the top. I'd never said so! I didn't know where to look. So I didn't look.\n\nAnd I thought, 'Well, Nuhu, if they won't stop, then you'd better go.' I walked down. It took me four days, with my hip. I went past every single one of them on the way, and I said good morning.\n\nThey were all looking up."),
        "nobody": ("\"You're nobody. You're just an old woman who shells beans.\"", "That's right! That's just what I am. You'd be surprised how long it takes to learn it.\n\nHave another think, though. You've not finished your bowl."),
    },
    "hin_who_signs_you_in": {
        "wait": ("\"Keep the pen filled. They might come back.\"", "I've said that every morning for three years. I'd like to hear what else there is."),
        "burn": ("\"Burn the book. It's only making it worse.\"", "I held it over the fire, once. I got as far as smelling the leather. No."),
        "sign": ("\"Sign them in yourself. All forty.\"", "I couldn't. It's got to be the ranger who signs. That's the...\n\nIt's the rule. And who's here to mind it? It's me. I'm the captain. I'm the captain, and I'm the lodge.\n\n'Out, to the east ridge. Back.' That's Maelis. 'Back.' 'Back.' Thirty-nine of them.\n\nThey've come home. I've got it here in writing. I think that I might be able to shut the door tonight."),
        "leave": ("\"Sign yourself out, and go.\"", "And who'd let them in?"),
    },
}

QUESTS = [
    # ================================================================ one more than yesterday
    Q("hin_one_more", "One More Than Yesterday", ANGUS, "Bothy-Keeper's", 48, 50,
      "You'll have seen it if you came over the top. It's off to the east, there's a mountain with a stair up the side of it. I'm a man who likes to keep a log, so I count the steps. I do it with the glasses, first thing, when it's clear. It was eight thousand, nine hundred and ninety-five yesterday. "
      "I've counted it three times this morning, and I've got one more than that, and I always have. It's every day. Nobody's ever seen anybody up there with a trowel. Now, I'm sixty-one, and my eyes water. Would you take the glasses, and count it for me from three places? You'd go to the lakeside, then the old ruin, and then the ridge over by the lodge road. If you get the same as me all three times, then I'm not going daft.",
      [steps([(74, 116, "You rest your elbows on a log, and you count. You lose your place at four thousand, and you start again. It's eight thousand, nine hundred and ninety-six."), (112, 98, "It's nearer from here. You can see that the bottom ones are green, and the top ones are nearly white. It's eight thousand, nine hundred and ninety-six."), (158, 66, "There's some cloud on it now, and you've got to wait. It's eight thousand, nine hundred and ninety-six. There's a bit of dust blowing off the last one, and there isn't any wind.")],
             "Count the steps from the lakeside, then the old ruin, then the lodge road", B, wrong="Angus wants it done in order: the lakeside, then the old ruin, then the ridge by the lodge road.")],
      "It's easiest if you do it in hundreds, and move a pebble from one pocket to the other. If you sneeze, you've got to go back to the start.",
      "The same as me! Oh, thank God for that.\n\nNo, hold on. That's worse, isn't it?\n\nIt'll be nine thousand by the end of the week. I don't like a round number. There's a wee lass up at the dwarves' gate, Rhona, and she says that the wind stopped on the same night that it started. Go and have a word with her. Take her some soup.",
      B, nxt="hin_nobodys_flying"),
    Q("hin_nobodys_flying", "Nobody's Flying", RHONA, "Skybrace", 48, 50,
      "He sent soup? He's a good old soul. Set it down there, and don't look at the birds. They're Wildhammer gryphons, they've carried us for two thousand years, and there's been no wind in this valley for three. It's just stopped. You throw up a handful of grass, and it comes straight down again. They can't get off the ground. "
      "The clan's shut the gate, for the shame of it. I said that I'd stay out with them. Most of them only want to be let alone, but there's a pack of silvermanes that's worked out what a gryphon is when it can't fly. It's a very big hen. They come up from the lake at night, and I've only got the one axe. Would you even it up for me?",
      [kill("Silvermane Howler", 7, zone=B)],
      "They'll come at you in a ring. Pick the one who isn't howling, he's the one who's thinking.",
      "I counted seven of them! They'll have heard that at the lake. Look at them, they've all got their heads up. That's the most interested they've been in a year.\n\nI'll tell you what I saw. I was on the last flight in. We'd the wind behind us, and we came around that mountain, and it was as if somebody had shut a door. We dropped like a stone. I looked back, and there was a light, about four flights up, and it was going *in*.\n\nThere's a mason down in Revantusk who's been at the bottom of that stair with a magnifying glass. You'd better take this to him. It's a bit that landed on us.",
      B, nxt="hin_a_bit_that_landed"),
    Q("hin_a_bit_that_landed", "A Bit That Landed", RHONA, "Stone-Carrier's", 48, 50,
      "I've kept it in my boot. It came down off the top of that stair, the day that we fell. It's got a good square edge on it, and it's as white as milk, and I'm a dwarf. I know stone. There's no stone like that in this mountain. That's from under the sea, that is. Somebody's carried it up. "
      "He's called Wilfredo. He's one of your lot that came in with the sky, or he's from the same place as Angus, I never know. He's staying with the trolls, on the beach, down the cliff path. They're the good ones. You take the east road, and you go over the bridge, and you keep going until you've run out of land.",
      [deliver("hinq_stone", "Take the white stone to Wilfredo Quispe, in Revantusk")],
      "Say to the lass on the cliff path that you've come from me. She'll look at your hands. Just let her.",
      "Give it to me, give it to me. Oh, look at you, you beauty. This is reef. You see the little shell?\n\nSo that's where they're getting it. They go down at night into the water, and they bring up one stone.\n\nSit down, sit down. My name's Wilfredo, and I've been here for three years, and I've been so *happy*, and I'm ashamed of it. I've never seen such a wall. Do you want to know what's strange about it? I'll show you. I won't tell you. You tell me.",
      V, turn_in_npc_id=WILF, nxt="hin_the_same_hand", grant_items=carry("hinq_stone", "White Stone, Squared", "It's got a very small shell in it, and it smells of somebody's boot.")),
    Q("hin_the_same_hand", "The Same Hand", WILF, "Mason's Eye", 49, 51,
      "I've got nine corners here, that I've knocked off nine steps. I shouldn't have, but they were loose. You pick them up, go on. You put your thumb where he put his thumb. Every mason's got a hand. My father could look at a wall across the street, and he'd say, 'That's Julio, and he'd had a fight with his wife.' "
      "So everybody asks me, 'Who's building it?' And the dwarves say that it's nobody, and the trolls won't talk about it, and the Scotsman thinks that it's ghosts. It isn't difficult. You've only got to look at the joints. You tell me. Who's cutting these steps?",
      [ask("one")],
      "Don't look at how good they are. Look at how different they are.",
      "It's one each. It's everybody in this valley who dies, and it's been going on for a thousand years, or it's nearly that. But it used to be slow. It used to be one of theirs, now and again.\n\nThen the sky broke, and there were a great many people. It's been one every night since.\n\nWhat I can't tell you is why. A stone won't tell you why. You go and ask the Elder, and you make him look at you when he says it.",
      V, nxt="hin_cousins"),
    Q("hin_cousins", "Cousins", ELDER, "Torntusk", 49, 51,
      "He told you. I asked him not to. We don't speak about it, down here, because some of it's ours. My grandfather's on that stair. I know which one he is, it's about a third of the way up, and it's crooked. He always cut crooked. We left so that we wouldn't have to do it. It turns out that when you die here, you do it anyway. "
      "The Vilebranch are pleased about it, and they dance every night. Their headhunters have been coming closer to the cliff, and I don't think that they're hunting heads. I think that they're short of steps. Go up there, and push them back from the path. If they're carrying any chips from the stair, then bring them home to me. That's somebody's, every one of them, and I'll see that they go in the sea.",
      [kill("Vilebranch Headhunter", 6, zone=V), fetch("hinq_chip", 4)],
      "They're my cousins, some of them. I'm not asking you to be gentle. I'm only telling you.",
      "That's four people. I'll walk them out at low tide.\n\nI'll tell you what my grandmother told me, and she had it from hers. There was somebody at the top, once. It wasn't a stair to nowhere. She'd a seat up there, and you'd go up, and you'd tell her about your troubles, and she'd listen.\n\nThen she went away. Nobody knows where. The priests said that we'd not climbed high enough.\n\nThere's a girl who used to sweep the altar, to the west of here. Her name's Zalani, and she'd learned the words before she ran. She'll know what they've been told.",
      V, nxt="hin_what_they_were_promised"),
    Q("hin_what_they_were_promised", "What They Were Promised", ZALANI, "Altar-Sweeper's", 49, 51,
      "I'd forgotten that anybody knew my name. I'll help you if I can. You mustn't laugh. When you die in this valley, there's a drum, and you go to it, and there's a priestess. She tells you four things, and you say them back. It's cut into the stones, here at the altar. I used to dust them. "
      "You've got to hear them in the right order, or it's only words. You'd begin with the head, and you'd go to the tall stone, and then to the one that's fallen over, and you'd end up in front of the altar. It'll sound very kind. That's what I couldn't stand, in the end. It sounds so kind.",
      [steps([(36, 126, "It's the great stone head, and it's got its eyes shut. It says, 'SHE HAS TURNED HER FACE AWAY.'"), (55, 124, "It's the tall stone, and it's covered in very small hands. It says, 'IT IS BECAUSE YOU ARE TOO FAR DOWN.'"), (40, 131, "It's lying on its side in the ferns. You've got to pull the moss off it. It says, 'BRING ONE STONE, AND SET IT ON THE LAST.'"), (45, 122, "It's in front of the altar, where your knees would go. There are two dips worn into it. It says, 'WHEN IT IS HIGH ENOUGH, SHE WILL LOOK AT YOU AGAIN.'")],
             "Read the four stones, from the head to the tall stone to the fallen one to the altar", V, wrong="It only makes sense in order. Zalani said to begin with the head, then the tall stone, then the fallen one, and end at the altar.")],
      "If you hear a drum while you're reading, then you stop, and you count backward from ten. Then you can go on.",
      "It's all right to cry. Everybody does, on the last one.\n\n'She'll look at you again.' That's all that they want! There are nine thousand people on that stair, and not one of them wants to hurt anybody. They only want somebody to look up from what she's doing.\n\nAnd Hexx tells them that it's a bit higher. She's always told them that it's just a bit higher.\n\nIt's seven landings up to where she stands. Somebody ought to go up there and tell her that it's enough.",
      V, nxt="hin_nine_thousand"),
    Q("hin_nine_thousand", "Nine Thousand Steps", ELDER, "Stair-Climber's", 50, 52,
      "It'll be nine thousand tonight. I've been counting them too, I just never said. If they get it finished, then I don't know what happens. I don't think that anybody does. But I know who's telling them to do it, and I know who lets them by. I've been an old man on a beach for long enough. "
      "There's a toll-keeper on the first landing, Mazj'in. He takes something off everybody who goes up. He had my mother's ring. Then it's past the kennels, and up two flights, and there's Hexx, with her drum. You stop those two, and it'll be the first quiet night on that mountain in a thousand years. I'd go with you. I'd get as far as the first landing, and I'd see my brother there, and I'd pick up a stone.",
      [boss("Toll-Keeper Mazj'in", J), boss("Vile Priestess Hexx", J)],
      "The dead won't look at you, because they're busy. You go around them, and you say excuse me, and you don't take anything out of their hands.",
      "I heard it stop. Jin'zaro heard it too, and he stopped, and there was just the sea. We all stood there. Tanji dropped a plate.\n\nThis is hers. This is the ring. I'd forgotten that it had a fish on it.\n\nThey haven't put the stones down, though, have they? I can see from here. They're still going up. They don't need her to tell them anymore.",
      V, nxt="hin_the_shut_door"),
    Q("hin_the_shut_door", "The Shut Door", WILF, "Wind-Letter's", 50, 52,
      "I've been thinking about the mortar. I'm sorry, I know, everybody's upset, and I'm thinking about the mortar. But it's lime, and it wants a week to go off, and they lay another on top of it the next night! You can't do that, because it'd slide. You could only do it if there was no wind at all. There'd have to be not one breath of it. "
      "So they've put it somewhere! That's what I think. They've caught the wind, and they've shut it up under the fourth flight, behind the prayer landing, and that's the only thing that's holding that whole stair together. If you let it out then the dwarves will have their birds back. And I think that the top hundred steps are going to have to be very careful.",
      [boss("The Wind Under the Stair", J)],
      "When you open the door, don't be in front of the door.",
      "Did you feel that? Where's my hat gone?\n\nLook at the boats! Look at the *flags*, they've got flags, I never knew that they'd got flags!\n\nLook up there. Over the trees. There's one, and there's two, and that's a whole... oh, look at them go. She'll be crying her eyes out, that girl.\n\nThe stair's still standing, though. I was so sure. I've gone over the numbers. There's something up at the top that's holding it, and it isn't lime.",
      V, nxt="hin_somebodys_turn"),
    Q("hin_somebodys_turn", "Somebody's Turn", TANJI, "Soup-Carrier's", 49, 51,
      "It's my turn for Granny's soup, and I can't go, I've got plate all over the floor and I've cut my foot. Would you take it? She's only over there, by the boats. She'll say that she isn't hungry. You just put it down by her and don't say anything, and she'll eat it. She'll give you some beans to do, and you'd better do them. "
      "I don't know how old she is. She was old when my grandmother was my age. She never comes to the dances. She sits with her back to the mountain, every single day, and if anybody ever talks about the stair, then she starts to hum.",
      [deliver("hinq_soup", "Take the soup to Granny Nuhu, by the boats in Revantusk")],
      "Don't let it slop. She'll know who slopped it.",
      "That's Tanji's soup. She's cut her foot, hasn't she? You tell her to put it up on something.\n\nI'm not hungry. Set it down there.\n\nYou've been up that stair. You've got it on your boots. You got up four flights? That's further than most of them. Were they well? Did they look well to you?\n\nNever you mind why I'm asking. You take this bowl.",
      V, turn_in_npc_id=GRANNY, nxt="hin_doing_beans", grant_items=carry("hinq_soup", "Bowl of Tanji's Soup", "It's hot, and it's full right up to the edge.")),
    Q("hin_doing_beans", "Doing Beans", GRANNY, "Bean-Sheller's", 50, 52,
      "You put your thumb in, and you push, and out they come. You don't have to talk. It's very restful, isn't it, somebody who doesn't talk? I've had a great deal of people talk at me. "
      "You've got a question, though. I can see it going around and around in there like a bee in a jar. You want to ask me who I am. Everybody on this beach has wondered about it for four generations, and they're all too well brought up to say so. You go on, then. You've carried my soup. You tell me who I am, and I'll tell you if you've got it.",
      [ask("loa")],
      "Take your time. There's a whole sack of them.",
      "I never told these ones. They came down with their boats on their heads, those nineteen, and they were so frightened, and I thought, 'Well, there's some who looked where they were going.' So I sat down here with them. I've been so happy. I've got a stool.\n\nBut I hear them at night. I hear every stone go down. They're doing it for me, and I'm down here doing beans.\n\nThere's something up there in my chair, isn't there? I can feel it, in the back of my neck. If you look at an empty chair for long enough, then something'll come and sit in it.\n\nYou'd better go up and see to that last step. It isn't one of mine. It isn't anybody's.",
      V, nxt="hin_the_top_step"),
    Q("hin_the_top_step", "Step Nine Thousand and One", GRANNY, "Last Step's", 50, 52,
      "It's been one each. It's a good rule, that, and it's fair. It's one stone, and it's yours, and you cut it as best you can. This one's different. It's everybody's hands at once, and nobody's in particular. It's what happens when you want a thing so much that you've forgotten what it was. It'll never let them stop, that one. "
      "It'll go on laying itself down in front of them until they've gone right out through the sky. You break that, and they'll have a minute. It'll only be a minute, when there's nothing in front of them to put a foot on. It's all that you need, really, for somebody to turn around.",
      [boss("Step Nine Thousand and One", J)],
      "Mind the edge. I used to say that to everybody, and it's still good advice.",
      "I felt that in my hip.\n\nThey've all stopped. They're just stood there on the stair, in the dark, with their stones in their arms. They don't know what to do.\n\nThat's my fault, that is. I ought to have said something on the way down. I said 'Good morning', but I ought to have stopped, and taken hold of somebody's face.\n\nNow, the mason's got an idea, and I've got one too, and they're not the same. You'd better hear the both of them.",
      V),
    # ================================================================ the choice
    Q("hin_the_long_way_up", "The Long Way Up", GRANNY, "Long Way's", 50, 52,
      "I'm going to go back up. I'm not going to stay there, I've got soup on Thursday. But there are nine thousand people on that stair, and they were promised that somebody'd look at them, and I think that I'd better go and do it. I'll do one at a time. I'll do every one. It might take me a while, with my hip. "
      "You can leave the stair where it is. It's good and wide, and it gets the sun. You could grow beans on that. It's only that some of the living ones won't like it. Hexx's lot have been told all their lives what I look like, and it's not like this. Would you stand at the bottom for me, and see that nobody comes up behind me with an axe?",
      [stand("hin_the_long_way_up", "Stand at the foot of the stair at Jintha'Alor while Granny Nuhu goes up")],
      "It's this, or it's Wilfredo's way, and it can't be both. You carry the bowl.",
      "I got to the four hundredth before I had to come down for my supper. I'll do some more tomorrow.\n\nThere was a man there who'd been carrying the same stone for six hundred years, because he didn't think that it was good enough. I said, 'Let me see it.' It was a lovely stone. He'd put a fish on it.\n\nThey put them down when I've looked at them. Then they come and sit by me for a bit, and then they aren't there.\n\nThe Elder's brought me a better stool. He can't look at me. He keeps on calling me 'ma'am'. I've given him a bowl of beans to do.",
      V, requires_quests=["hin_the_top_step"], excludes_quests=["hin_take_out_the_first_one"], nxt="hin_somebody_waved"),
    Q("hin_take_out_the_first_one", "Take Out the First One", WILF, "First Stone's", 50, 52,
      "She's nine hundred years old, and she's got a bad hip! Nobody's sending her up nine thousand steps. I'm a mason. I know how you take down a wall. You don't knock it down, that's for idiots. You find the first stone that went in, and you take it out, and you say thank you to it. Then you take the next one. "
      "They came down here for the stone, so they can come down for this. Every one of them will come and get his own, and he'll bring it down to the beach, past her stool. She can look at him then, and she needn't get up. I've found it. I've found the first step! It's at the bottom, under four feet of moss. The Vilebranch have gone mad, though, they're all around the foot of it, with their headhunters and their drummers. Clear me a space, and I'll bring my crowbar.",
      [kill("Vilebranch Headhunter", 5, zone=V), kill("Vilebranch Soul-Drummer", 3, zone=V)],
      "It's this, or it's Nuhu's way. We can't take it down if she's sat on it.",
      "It came out like a tooth. It was perfect. Whoever he was, he was the best mason who's ever lived, and I've got to tell you, I kissed it.\n\nThey're coming down. There's a line of them, all the way up. Each one's got his own stone on his shoulder, and he walks down the path, and he goes past her, and she looks up from her beans, and she says his name. She knows all of their names.\n\nThen they walk on into the sea, and they put it back.\n\nIt'll take twenty-five years. I've done the sums. I'll be sixty-six. I can't think of anywhere that I'd rather be.",
      V, requires_quests=["hin_the_top_step"], excludes_quests=["hin_the_long_way_up"], nxt="hin_somebody_waved"),
    Q("hin_somebody_waved", "Something to Finish", ELDER, "Net-Mender's", 50, 52,
      "There's one of them who won't put hers down. I've sat with her. She's my aunt, or she's something like it. When we went, that night, with the boats, her husband and her boy came with us, and she stood there on the third landing, and she waved. She stayed behind so that somebody'd be there to say that we'd gone fishing. It got us a day's start. "
      "They caught her. She's been carrying that stone about ever since, because it's got a name on it, and it isn't hers. It's her boy's. She wants to know if he got away. He did, and he's an old man now, and he mends nets in Orgrimmar. He's called Zun'jari. He never knew what she'd stayed for. Would you take it to him? She's let me have it. She says that you've got a good face.",
      [deliver("hinq_boystone", "Take the stone with his name on it to Zun'jari the Net-Mender, in Orgrimmar")],
      "He's in the city somewhere, with a lot of string. Tell him that it was a Tuesday, and that the tide was right.",
      "I don't want any nets today, I've got plenty of... Where did you get that?\n\nThat's my name on it.\n\nThat's my name as she used to spell it. She couldn't spell. She always put the tail on the wrong way around.\n\nShe stayed so that we'd... I've been angry with her for sixty years. I told my own children that she'd picked the stair over me.\n\nI'm going to shut the shop. No, leave the string. I'm going home, I'm going to go and stand where she can see me. Is she still stood on the landing? I'm going to *wave*.",
      V, turn_in_npc_id=ZUNJARI, grant_items=carry("hinq_boystone", "Stone With a Boy's Name on It", "It's been carried for sixty years, and it's as smooth as an egg.")),
    # ================================================================ Hinterlands West
    Q("hin_feathers", "Never Been Anywhere", RHONA, "Fledgling's", 48, 50,
      "There's a whole brood that hatched after the wind went. They're three years old, and they've never been off the grass. They don't know what the big feathers are for. They've started to pull them out, because they get in the way when they're running. It breaks your heart. And they've gone wild, the ones by the shut gate, they'll go for you if you look at them wrong. "
      "I want to keep the feathers. If the wind ever does come back, then I'll have to show them. I'll have to hold one up, and I'll say, 'This is you.' Would you get me some off the wild gryphons? They'll not hand them over. Try not to hurt them more than you've got to, but I'll warn you, they've got a kick like a mule.",
      [fetch("hinq_primary", 5)],
      "They run in a straight line, with their eyes shut. You step to the side, and you'll be fine.",
      "Look at the length of that! There's not a barb out of place.\n\nI read to them, you know, of an evening. It's only an old flight log of my mother's. 'Up at dawn, wind from the west, saw the sea.' They all come and sit around. They don't know what any of it means, but they go very quiet at 'up'.\n\nI've put these in the rafters, where they can see them.",
      B),
    Q("hin_one_barrel", "One Barrel Left", DOUGAL, "Halfpint's", 48, 50,
      "It's for a wedding. It's a Wildhammer wedding, so it's a serious barrel. I've had it here by me for three years, and I've promised it that I won't, and I haven't. I've had the other thirty-nine. The thing is, a barrel's got a smell to it, and there's nothing that a bear likes better. They come down off the granite, and they sit there. "
      "They just sit there, at the edge of the light, and they look at it. I know how they feel! I've had to sleep on top of it. If you could move a few of those bears along for me, then I could get down and stretch my legs. The bride's still waiting, and so's the lad. They're on different sides of the gate.",
      [kill("Granite Bear", 6, zone=B)],
      "Don't let them get around behind the barrel. If one of them learns how to work the tap, then it's all over.",
      "I've been down! I've walked all the way around it! I'd forgotten that I'd got a bad foot.\n\nI'll tell you a secret. I'm the bride's father. I never said, because folk get sentimental.\n\nShe passes notes under the gate. He's a Scotch lad, one of Angus's, and he fell off a mountain and landed in the middle of our supper. I've met worse. You'll come, won't you? When the gate's open? I'll save you a mug. It'll have to be a small one.",
      B),
    Q("hin_the_ravine", "Shouting in the Ravine", ANGUS, "Rescue Team's", 48, 50,
      "We've had a shout from the ravine, up in the north. There's somebody calling for help, we've all heard it, and it's been going on for two years. We've been in there nineteen times with the stretcher. There's nobody there. It's only the bats. It's these shriekers, and they've learned how to say it, you see, because so many folk have said it to them. "
      "That's how they get their supper. You go in after a voice, and they're all hanging there in the dark, saying 'over here'. I've got a lad who can't sleep for it. But I can't put it in the book as bats, and just leave it, because the one time that I don't go, it'll be somebody. If there were fewer of them, then I'd be able to tell.",
      [kill("Ravine Shrieker", 7, zone=B)],
      "They've got my voice in there, now. If you hear me, it isn't me. I'm here, and I've got the soup on.",
      "It's gone quiet. Do you know, I don't think I've heard that ravine quiet. You can hear the water.\n\nHush a minute, will you?\n\nThere's somebody saying hello down there, and that's not one of theirs. That's a wee girl's voice, or it's a very small... Never mind that now. Get the end of that stretcher. *We can hear you! You stay where you are, hen, we're coming to get you!*",
      B),
    Q("hin_forty_rangers", "Forty Rangers", ELSA, "Dawnrise's", 48, 50,
      "This was a hunting lodge, and then it was a watchtower, and then it was the only thing between the Vilebranch and Silvermoon. There were forty of us. When the world turned over, we were all out on the ridge but me, because I'd a cold. I had a *cold*. I've held the lodge by myself since then, and I've done it by lighting forty fires every night. "
      "They've begun to suspect. They've sent their scouts in, and there's a few in the ruin as well, and they sit there and count the smoke. If they find out that it's one woman with a tinderbox, then they'll be in here by the morning. I'd like there to be fewer of them who can count.",
      [kill("Vilebranch Scout", 7, zone=B)],
      "They'll run before they fight. If one gets away, then for pity's sake make it look as though there's more of you.",
      "I'll put all seven in the book. I'll put, 'One went out on patrol, and one came back.' It's a long time since I've written that second part.\n\nI've been lighting the fires in a different order, do you see, so that it looks as though people are moving about. I give them names. I say, 'Maelis is cooking tonight.' She was a dreadful cook.\n\nI know how it sounds. Would you look at something for me, while you're here? It's the book.",
      B, nxt="hin_who_signs_you_in"),
    Q("hin_who_signs_you_in", "Who Signs You In?", ELSA, "Lodge Book's", 48, 50,
      "It's a simple rule, and it's older than the lodge. You sign out when you leave, and you sign in when you come back, and it's got to be the ranger who does it. That way there's never anybody left on the mountain. If there's a line with only one name on it, then you go and look. "
      "There are thirty-nine lines in here with only the one name. I've been and looked. I looked for the first year, and I found some of them, and I buried them, and they've still not signed in. It's got to be the ranger, you see. I fill the pen every morning, and I leave it open at the page. I don't know what I ought to do with it. What would you do?",
      [ask("sign")],
      "I'd like to hear it from somebody who didn't know them.",
      "I've put the date on it, and I've blotted it.\n\nI only lit the one fire last night. I lit it for me. I sat right up close to it, and I had something hot, and I didn't cook for forty.\n\nI'm going to walk down to that bothy tomorrow. The old man comes up here every month and he leaves firewood on the step, and he's never knocked. I've watched him do it. I think that he can count, too.",
      B),
    Q("hin_isnt_she_wonderful", "Isn't She Wonderful?", NKECHI, "Arachnologist's", 48, 50,
      "I was at the university in Ibadan. I had one small room, and I had four hundred spiders, and the largest was the size of my hand. Then I woke up in a hollow full of ones as big as a *cow*. I didn't scream. I want that on record. I said, 'Oh, you beautiful thing,' and then I went up a tree. "
      "They're starving, the poor things. They used to be fed, here, there was a temple, and people brought them goats. Nobody's come in years. So they've got too many young, and nothing to give them, and they've started on each other. I hate to ask, I really do, but it'd be a kindness to thin the spiders out. And I need some of that silk. I've got a theory about it.",
      [kill("Shadra's Broodling", 5, zone=B), fetch("hinq_silk", 4)],
      "Walk between the threads, and don't touch them. If you hear a note, like a harp, then stop, because that was you.",
      "Listen to this. I've got it pegged between two sticks. Put your ear to it.\n\nThat's somebody very big, and she's down in the Cut, and she's plucking. It's the same four notes. It goes out along every thread in the hollow, and then she waits, and then she does it again.\n\nIt isn't hunting. I've got recordings of hunting. I think that she's calling somebody.\n\nIt's been three years, and I've only just worked out what it says. It's what a baby spider does. It's 'I'm here, where are you?'",
      B, nxt="hin_the_last_daughter"),
    Q("hin_the_last_daughter", "The Last Daughter", NKECHI, "Weaver's Cut", 48, 50,
      "There was a goddess in this hollow, with eight legs. I've talked to the trolls about it. She'd got daughters, and they were as big as houses, and she's dead, and nobody's told them. There's just the one left. She's so old that she's gone blind, and she's in agony, all of her joints have gone. She's still got a thread to every tree. "
      "I've thought about it for a month. I can't cure her. I can't move her. I went in there, and I sat down in front of her, and she put one foot on my hand, ever so lightly, to see who I was. And I wasn't. Would you go in? I'd do it, but I'd never forgive myself, and I don't know how. The broodmothers will come first, and the runners. Be quick, when you get to her.",
      [boss("The Last of Shadra's Daughters", C)],
      "Before you do it, would you put your hand on the thread? Just so that she'll think somebody came.",
      "I felt it stop. I was holding the string.\n\nDid you do what I asked you?\n\nThank you. What did she do? She held on. Of course she did.\n\nI'm not writing that down. I've got a hundred and forty pages on that web, and I'm going to finish it, and it'll be the best thing that anybody's ever done on the subject. But I'm not going to put that part in. That part was hers.",
      B),
    # ================================================================ Hinterlands East
    Q("hin_the_good_bit", "The Good Bit", OTHA, "Stew-Pot", 49, 51,
      "You can't make stew without turtle. You *can*, but it's just fish, and people get sad. There's snapjaws all along the beach, north and south, and they've come in so close since the boats stopped going out that you can't put a foot in the water. They had Rix'tar's other boat. They had my good spoon. "
      "There's only the one good bit on a snapjaw. It's in behind the neck, on the left. My mother showed me, and she never would tell anybody who wasn't family, and now I've told you. So you'll have to come to dinner. Get me five of those, and mind your fingers, and mind your toes as well.",
      [fetch("hinq_snapmeat", 5)],
      "It'll shut its mouth, and it won't open it again until it hears thunder. So don't let it shut it on you.",
      "That's the bit! Look at that, that's beautiful, you've got a gift.\n\nYou sit there. Don't tell me that you've eaten, I can see that you've eaten, that was hours ago.\n\nTanji, you take a bowl of this to Granny. Tell her that there's turtle in it, and tell her that I found the *spoon*!",
      V),
    Q("hin_off_the_beat", "Off the Beat", DRUM, "Beat-Keeper's", 49, 51,
      "It's a slow drum that they've got. You don't hear it so much as you find yourself walking in time to it. We lost two last winter. They were just walking on the beach, and they started to go along with it, and we found their footprints. They were very even. They went right up the cliff path. "
      "So I play against it. I put my beat in between theirs, where they've left a gap, and it breaks it up. I've been doing it for eleven years, every night, and my hands aren't what they were. If there weren't so many of those drummers, then I'd be able to stop for a drink of water. They're up around the altar, in the west, and they're at the foot of the stair.",
      [kill("Vilebranch Soul-Drummer", 6, zone=V)],
      "Hum something while you're doing it. It can be anything. It's better if it's a bit silly.",
      "I had a drink of water! I had it sitting down!\n\nDo you know what I noticed? I'd stopped, and they'd stopped, and there was somebody else. It's very quiet. It's over by the boats, and it's Granny. She's humming, and I think that she's always been humming, and it's *my* beat.\n\nI thought that I made that up. I was ten years old, and I couldn't sleep, and it just came to me. I've been so proud of it.",
      V),
    Q("hin_dust_on_their_hands", "Dust on Their Hands", MISHTA, "Cliff-Path", 49, 51,
      "They come down the path, some nights. They'll look like somebody whom you know. They've got the dust on their hands, and they don't blink, and they walk straight through the village and down into the water, and they come out again with a stone. You don't stop them. You don't want to. "
      "It's what's behind them that I mind. There's one of them who never got as far as laying his. He went off the top. I don't know if he fell, or if somebody helped him, and he's been climbing back up it ever since, and he's angry. He takes hold of people. He's around the foot of the stair, with the headhunters. We all know him as the one who fell. Would you lay him down for me?",
      [kill("The One Who Fell Off", 1, zone=V), kill("Vilebranch Headhunter", 4, zone=V)],
      "He'll come at you from above. I don't know how, there isn't any above. Look up anyway.",
      "Is he lying down?\n\nHe'd got something in his hand, didn't he? He always had it shut. What was it?\n\nIt's a bit of a robe. It's a priestess's robe, it's got the hem on it.\n\nSo he didn't fall, then. I thought not. I'll take that up to the Elder. There was a boy in his family who went up there to be a priest, and they sent a very nice letter.",
      V),
    Q("hin_where_they_landed", "Where They Landed", MISHTA, "Under-Stair", 51, 52,
      "There's a door at the foot of the stair. It's low down, and it's got moss on it, and we never go near it. They used to throw people off the top. You knew that? It was for three hundred years. Everybody down here will tell you about it, and they'll shake their heads, and nobody will ever say where they went. They landed right there, and the ground gave way after a while. "
      "I went and put my ear to the door. There's hammering in there. It's the same as up above, only it's going the other way. They're building it down! I think that they're looking for her too. There's one in there who went over first, and he's made himself the captain of it, and he takes hold of anybody who comes in. And there's Ix'wani, she was a witch doctor, she's got all of their shoes. You'd have to get by them both.",
      [boss("The First One Over", N), boss("Ix'wani, Who Pairs the Sandals", N)],
      "Stay on the ledge, and don't look into the middle. If somebody goes by you, then don't try to catch him. He's too heavy, and he won't thank you.",
      "He was the first? And she's got them all in pairs?\n\nI've been thinking about that all night. Somebody down there's been looking after their shoes.\n\nMy great-aunt went over. She'd red sandals, with a bead on the strap. I don't suppose that you... But of course you'd no time.\n\nDid you really? She's kept them *polished*?",
      V, nxt="hin_who_did_the_pushing"),
    Q("hin_who_did_the_pushing", "Who Did the Pushing", ZALANI, "Kind Word's", 51, 52,
      "His name's still up there on the altar. High Priest Mal'kiri. He's got a very handsome stone. It says that he was gentle. They taught us about him, when I was learning. He'd take you by the arm, and he'd walk you out to the edge, and he'd tell you that you were chosen, and you'd turn your face up. He'd got such a lovely voice. "
      "I used to practice it. I'd practice his voice, with the broom. I want you to go down there and find him, and I want it to be over with. He's in a temple that he's had them make for him, and he's past the place where they all come down. That's the worst of it. There's so many who landed that they've gone together into one. You'll have to go through them. Tell them that I'm sorry. I was only sweeping, but I'm sorry.",
      [boss("Everybody Who Landed", N), boss("High Priest Mal'kiri, Who Did the Pushing", N)],
      "He'll say something kind to you. Keep your back to a wall when he does it.",
      "What did he say to you? No, don't tell me. I'd only hear it in his voice.\n\nI went back up to the altar this morning. I took a hammer. I've never hit a thing in my life, and I made a terrible mess of it, but you can't read the 'gentle' anymore.\n\nThen I swept up. I can't help it.",
      V, nxt="hin_still_falling"),
    Q("hin_still_falling", "Still Falling", DRUM, "Last Landing's", 51, 52,
      "There's a gap in the beat. I've told people about it, and they think that it's me. It's about once in every four minutes, and there's a little rush of air, and then it's gone. I've been hearing it since I was a boy. Zalani came back from that place, and she sat down by me, and she heard it as well, and she went white. It's somebody going past. "
      "He never landed. He went off that stair nine hundred years ago, and there wasn't a bottom yet, or he missed it. He just goes around. Can you think what that's like? You've got your arms out, and your eyes shut, and you're waiting for it. All that he wants is to hit something. You go down there, to the last step that they've made, and you be the thing that he hits. I'll drum for you. I'll give him something to come down on.",
      [boss("Somebody Who's Still Falling", N)],
      "When it goes cold, that's him coming around. Get your feet apart, and don't step back.",
      "I heard it! I was right on the beat, and I heard him land!\n\nThere was nothing after that. I counted out four minutes, and I counted out four more. There wasn't any rush of air. It's just the sea.\n\nI've played eleven years, and I've never had a rest that was really a rest. I'm going to sit here and I'm going to listen to it.",
      V),
    Q("hin_no_sails", "No Sails", JUMA, "Lookout's", 49, 51,
      "I've got a letter that I've got to send every day. It says, 'Sails seen,' and then there's a space for the number. I've put nought in it eleven hundred times. So I thought that I'd better have something else to put. I've started on the gryphons. There's a colony of them along the cliff here, the wild sort, and they've learned how to jump. "
      "They can't fly, mind. They climb up to the top, and they jump off, and they land on whatever's at the bottom. It's been a fisherman, mostly. They've done it to me twice when I was having my dinner. If you'd thin out those gryphons for me, then I could put that in the letter. I could put, 'Gryphons, six.' They'd read that out at supper.",
      [kill("Cliff Gryphon", 6, zone=V)],
      "Don't stand under the edge. It sounds obvious, but you'd be amazed where they'll put a fisherman's hut.",
      "It says, 'Sails, nought, and gryphons, six.' I'll do them a drawing of it as well.\n\nI had an answer, last week. It's the only one that I've ever had. It says, 'Who is this? This post was closed two years ago.'\n\nI've thought about it. I've got a good spot, and there's a woman down there who does a very fine stew. And somebody ought to be looking.\n\nI've written back. I've put, 'Sails, nought, and the weather's lovely.'",
      V),
    Q("hin_let_them_sleep", "Let Them Sleep", YSONDE, "Dream-Warden's", 50, 51,
      "There's a dream on the other side of these trees, and it's a very old one, and it's sick. I'm sorry, I don't mean to alarm you. It isn't catching, as long as you don't sit down. The ones who sleep in there have started to walk. They get up with their eyes shut, and they come through, and they don't know that they've done it. "
      "They were lovely, once. They'd be so upset. If you wake one up, then it's here, and it's frightened, and it can't get back in. But if you put it down hard enough, then it'll simply turn over, and it'll wake up on the right side in the morning. I've been told that you're good at putting things down. Would you do it for some of the sleepwalkers? I'll sing to them, which helps.",
      [kill("Seradane Sleepwalker", 6, zone=V)],
      "Their breath'll make you yawn. If you catch yourself thinking about your bed, then pinch something.",
      "That's six of them, back in their beds. I tucked in the last one. He'd got his tail out.\n\nDo you know what they talk about, when they're walking? It's all in bits. But three of them said the same thing. They said, 'She's on the beach.' They said it as if it was the funniest thing that they'd ever heard.\n\nI've no idea what it means. I thought that you might.",
      V),
    Q("hin_boot_of_theseus", "It Ate My Boot", MARROK, "Two-Knots", 49, 51,
      "I make a good boot. I make the best one on this coast. I walked up to Skulk Rock in a new pair, to see if I could get some moss for the tanning, and I came home in my feet. It was oozes. They're green, and they're all over that hill, and they'd eaten the soles off me before I'd so much as sat down. "
      "I'm not angry about the boots. I'm only interested! It took the leather, and the thread, and it left the *snapjaw*. It couldn't touch it. So I've made some new ones, all out of snapjaw, and I want to know if they'll hold. You're about my size. You put these on, and go up there and kick some oozes. Then you come back and tell me about your feet.",
      [kill("Jade Ooze of the Rock", 7, zone=V)],
      "If your toes start to tingle, then that's a no, and you'll want to run.",
      "Let me see! Lift it up! Look at that, there's not a mark on them, there's not even a bubble!\n\nI'm going to be rich. I'm going to make one for every person in this village, and then I'm going to run out of people.\n\nThere's a bigger one, isn't there? It's down in the crack. I could hear it the last time that I was there. It sounded like somebody getting out of a bath, only it never finished.",
      V, nxt="hin_the_slow_green"),
    Q("hin_the_slow_green", "The Slow Green", VOLTARO, "Skulk Rock", 49, 51,
      "Marrok's told you about his boots, I suppose. I went and looked at the hill. I took a hammer to it. It's quite hollow. That thing down there's been eating it from the inside for three years, and it's about a foot from the river. When it gets in the river, it'll come down over the cliff, and it'll land in the village, and I don't think that it'll stop. "
      "I spent twenty years making chisels, and I didn't ask who they were for. I said that I wouldn't do that again, so I'm asking. I'm asking you to go down into that rock, and to put an end to it, before it's anybody's problem. I've made you something to hit it with. It's snapjaw, on a stick. It's not pretty, and I'm very proud of it.",
      [boss("The Slow Green", R)],
      "It'll lean on you. Don't push back, because that's what it wants. Go around it.",
      "You can hear that it's stopped. The hill's gone back to being a hill.\n\nDid the stick hold, then? Let me see. It's hardly even marked!\n\nI never made a thing in my life that stopped something bad from happening. I've made plenty that went the other way. I think that I'll keep this one. I'll put it over the door.",
      V),
    Q("hin_the_other_purple_ones", "The Other Purple Ones", ZUKA, "Leaf-Reader's", 49, 51,
      "I've made up my mind about the jar. I'm going to throw it out, and I'm going to start again with fresh ones, and this time I'm going to write it down. Nobody in this village ever taught me how to write. It was that nice Morag. She's got as far as 'P' with me. So I can write 'purple'. "
      "I need some purple lotus. It grows up in the forest, wherever there's an old stone, because it likes the company. The dark ones are for sleeping. I give them to the people who've had somebody walk through the village with dust on their hands. There's been a good many who couldn't sleep, this year. Four would do it. If it sings, that's the wrong one.",
      [gather("herb_purple_lotus", 4)],
      "Cut it low down, and thank it. It doesn't mind either way, but it's good for you.",
      "These are the good ones! They haven't got a sound out of them.\n\nI've written it down. It says, 'PURPLE, SLEEP.' And on the other jar I'm going to put... how do you spell 'don't'?\n\nIt's a comma, but it's up in the air? Who decided that?",
      V),
    Q("hin_something_to_finish", "A Woman, Waving", "item:hinq_token", "Net-Weight", 49, 51,
      "It's a net-weight, off of a fishing net, and it was hung on a headhunter's belt with a lot of other things that weren't his. On the one side there's a boat with three people in it. On the other side there's a woman, and she's waving. It's not very well done. Somebody's done it with the point of a hook, and in a hurry, and they've had to do it in the dark. "
      "There are nets like that in Revantusk. The old troll who runs the place has got one hung on his wall, and there's a gap in the row of weights along the bottom of it. It'd be just about that size.",
      [deliver("hinq_token", "Take the carved net-weight to Elder Torntusk, in Revantusk")],
      "It's worn smooth on the side with the boat on. Somebody's held it a good deal.",
      "Where did you get that?\n\nThat's off my uncle's net. He carved it for her in the boat, on the night that we came down, and he threw it back up to her. It's fourteen yards. He said that she caught it.\n\nI was five. I thought that I'd dreamed it.\n\nI'm going to put it back on the net. No, I'm not. I'm going to go up there, as far as the first landing. I've got something that I'd like to give somebody.",
      V, turn_in_npc_id=ELDER),
    Q("hin_white_out", "White-Out", MORAG, "Stretcher-Bearer's", 49, 51,
      "I came down here to fetch some fish for the bothy, and that was two years ago. There's always somebody. I've set four legs this month. It's the turtles, and it's the cliff, and now it's these headhunters. I need splints, and there's nothing on this beach that's straight. It's all driftwood, it's like trying to set a leg with a pretzel. "
      "There's good straight timber up on top. It wants to be softpine, with no knots in it, or it'll snap. If you'd cut me a few lengths and bring them down, then I could stop using people's oars. Captain Jerza's not speaking to me. I did tell her that it was an emergency, and it was, but she'd only got the two.",
      [gather("wood_softpine", 4)],
      "About as long as your leg, and as thick as your wrist. If you're not sure whose leg, then use the long one.",
      "Those are perfect. That's a fibula, that's a fibula, that's a tibia, and that's a new oar for Jerza.\n\nYou know, we've got a saying on the team. You don't ask what they were doing up there. It's the first thing that everybody wants to know, and you never ask it. You just say, 'All right, pal, I've got you.'\n\nI've been thinking about that, looking at that stair.",
      V),
]
