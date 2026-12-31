"""
Silithus's quests (55-60): Cenarion Hold, the three outside maps and the two dungeons (docs/silithus_brief.md). Read by
tools/build_silithus_quests.py.

THE STORY. The hives have become one mind and it's teaching itself to talk, by listening. It learned hello from the druids'
posts and haggling from the salt traders. Then a town came through from the Sahara and went under the sand, and the hive
got to it first, and now there are things walking about in the townspeople's clothes. Out on the dunes there's one hive that
heard the same words and got something else out of them. It worked out that if there's a "you" then there has to be an "I",
and it left.

Nobody knows whether the hive means any harm by talking. Nobody says what's behind the gate. The gate stays shut.

THE UNJOINED'S LINES are written the way they talk (tools/build_cenarion_hold.py), so tools/build_silithus_quests.py lets
their givers off the full-sentence rule.
"""
from tools.build_durotar_quests import kill, fetch
from tools.shattered_reaches_quests import R, explore as _explore, deliver, carry, boss

EAST, SOUTH, WEST = "salt_road", "drowned_dunes", "hivelands"
TOWN, RIDGE = "cenarion_hold", "fire_plume_ridge"
TAMAT, THROAT, MOUTHS = "tin_tamat", "hives_throat", "hives_throat:_the_hundred_mouths"

CALANDRATH, RUNELA, PESK, DORNAN, OSHAWI, HANU, THAELIS, TAWA, LORIEN, NGAIO, GRENDA, MAREN, ILYRA, VROKKA = (
    "chd_innkeeper", "chd_flightmaster", "chd_general", "chd_smith", "chd_cook", "chd_elder", "chd_archdruid", "pt_chd_herbs",
    "chd_scholar", "chd_transcriber", "chd_veteran", "chd_healer", "chd_sentinel", "pt_chd_hide")
JOSS, TAKLIT, GHALI, IDRISS, MYRRHIN = ("sie_pass_watcher", "sie_well_keeper", "sie_well_trader", "sie_pan_boss", "sie_post_druid")
ZEINABOU, AKLI, MINA, HAMADOU, BILAL, MOUSSA, TENTH, STONE = (
    "sis_caravan_leader", "sis_salt_trader", "sis_smith", "sis_tea_man", "sis_guide", "sis_schoolteacher",
    "sis_unjoined_speaker", "sis_unjoined_keeper")
SEFA, HILD, BROKEN = "siw_camp_captain", "siw_camp_scholar", "siw_unjoined_guard"
QUINTIS = "ugf_hive_reader"

#: the caravan is the zone's second hub (Kyle: "Both")
HUB_GIVERS = {CALANDRATH, RUNELA, PESK, DORNAN, OSHAWI, HANU, THAELIS, TAWA, LORIEN, NGAIO, GRENDA, MAREN, ILYRA, VROKKA,
              ZEINABOU, AKLI, MINA, HAMADOU, BILAL, MOUSSA,
              # the Quiet Mounds and the Last Camp are safe camps with several people in them, and send you to the door beside them
              TENTH, BROKEN, HILD}
UNJOINED = {TENTH, STONE, BROKEN}
#: the druids' own pay the Circle. The Unjoined's pay the Unjoined (tools/build_unjoined_shelf.py), and so does Hamadou, who
#: sends you to them
FACTIONS = {**{g: "cenarion_circle" for g in (HANU, THAELIS, TAWA, MYRRHIN, ILYRA, QUINTIS)},
            **{g: "the_unjoined" for g in (TENTH, STONE, BROKEN, HAMADOU)}}
FIGHTS = {}


def k(target, n, zone=EAST):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=EAST, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


FETCH_DROPS = {
    "Pan Vulture": [("siq_vulture_plume", "Vulture Plume", "A long grey-brown feather with a curl at the end. It smells of "
                     "lunch, and it wasn't a nice lunch.")],
    "Road Viper": [("siq_viper_gland", "Road Viper Gland", "A little gold sac about the size of a grape. Keep it upright, and "
                    "don't think about grapes.")],
    "Post Spitter": [("siq_amber_sac", "Amber Voice-Sac", "A soft amber bag from under a spitter's jaw. If you squeeze it, it "
                      "says half of a word.")],
    "Glass Scorpid": [("siq_clear_glass", "Shard of Clear Glass", "Sand that melted all at once and set before it could "
                       "settle. You can see your hand through it, and your hand looks further away than it is.")],
    "Roof Scuttler": [("siq_salt_slab", "Stolen Salt Slab", "A corner of a grey slab with a rope mark across it, and tooth "
                       "marks across that.")],
    "Haboob": [("siq_round_stone", "Wind-Rounded Stone", "A pebble that's been blown round and round until there's nothing "
                "left to knock off. No two of them are quite the same.")],
    "Row Spitter": [("siq_seed_crystal", "Seed Crystal", "An amber crystal no longer than your thumb. It's humming, and it "
                     "hums louder when you point it west.")],
}
STARTER_DROPS = {}
STARTER_IDS = {}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=TOWN, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi, description=desc,
             objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt, _prefix=prefix,
             _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: v for kk, v in engine.items() if v})
    return q


def build():
    out = []
    A = out.append

    # ================================================================================= THE SALT ROAD (55-57)
    A(Q("six_the_pass_is_open", "The Pass Is Open", QUINTIS, 54, 55, "Pass-Dug",
        "They've dug the pass through at last. I've sat above this hive for a season listening to it hum, and I thought that I "
        "knew the sound. Then last week the hum changed. It had gaps in it, and I went cold, because gaps are what you put "
        "between words. If there's an answer to that, it's on the other side of the rock. Take my notes west through the pass to "
        "the Salt Road, and give them to Joss Merrick. He'll know who in Cenarion Hold ought to be woken up.",
        [deliver("siq_quintis_notes", "Take Quintis's notes through the pass to Joss Merrick on the Salt Road")],
        "It's a long way through and there's no light, so if you hear somebody ahead of you, ask them something hard.",
        "Quintis has written down a hum, with the gaps marked, and that's the most Quintis thing I've ever held.\n\nI'll tell you "
        "what's funny, though. Our people at the posts have been writing down the same one, and theirs has got words in it now.",
        zone=RIDGE, turn_in_npc_id=JOSS, nxt="six_mind_the_pass",
        grant_items=carry("siq_quintis_notes", "Quintis's Notes", "Eleven pages of a single long wavy line. There are gaps in the "
                          "line, and he's circled every one.")))
    A(Q("six_mind_the_pass", "Mind the Pass", JOSS, 55, 55, "Pass-Dug",
        "We moved four thousand tons of rock to open this road, and it turns out the scorpids were very fond of the rock. They've "
        "all come down to live on the road instead. They go the same colour as the ground, and they don't move until your boot's "
        "already on the way down. I had a mule driver through this morning who'd been stung twice, and the mule had been stung "
        "once, and I couldn't tell you which of them was angrier. Clear out the Saltback Scorpid for me, anywhere along the road.",
        [k("Saltback Scorpid", 8)],
        "Look where you're putting your feet, and then look again, because that's not a rock.",
        "I walked down as far as the well and back, and I only screamed the once, and that really was a rock.\n\nThat'll do "
        "nicely. Go on up to the Hold when you're ready. It's the gate on the north side of the road, with the blue lanterns.",
        zone=EAST))
    A(Q("six_what_the_water_costs", "What the Water Costs", TAKLIT, 55, 55, "Well-Keeper's",
        "You've drunk, and now you'll tell me your news, and I'll tell you mine, and then we're even. A man came to "
        "the well last night to fill a jar. He was wearing my cousin's robe. He thanked me very nicely, he told me the weather was "
        "fine, and he walked away with the jar upside down. My cousin's been missing for a month. Zeinabou has to hear about it, "
        "and I can't leave the water. Take the robe's sash to her, south down the dune road, at the Caravan.",
        [deliver("siq_indigo_sash", "Take the sash to Zeinabou at the Caravan on the Drowned Dunes")],
        "He dropped it at the edge of the light. I haven't washed it, because I couldn't tell you whose it'd be now.",
        "I wove this myself. I gave it to him the winter he got married.\n\nSit down, please. I'm going to be quiet for a moment, "
        "and then I'm going to ask you to do something for me.",
        zone=EAST, turn_in_npc_id=ZEINABOU, nxt="six_somebody_elses_clothes",
        grant_items=carry("siq_indigo_sash", "Indigo Sash", "A long blue sash that's been worn soft. It's been tied in a knot that "
                          "no person would ever tie.")))
    A(Q("six_dont_say_it_back", "Don't Say Hello Back", MYRRHIN, 55, 56, "Listener's",
        "There are nine mounds past this post and they've all got the same word, and the word's hello. They say it to the rocks, they say it "
        "to each other, and at night they all say it at once, and I've ended up with my head under a blanket. I thought it was rather "
        "sweet for the first week. Then one of the trainees said it back. They followed her home. The Post Scuttler does most of "
        "the talking, down at the Listening Posts, and I need a few less voices so that I can hear what's underneath.",
        [k("Post Scuttler", 10)],
        "Whatever it says to you, and however well it says it, you don't answer.",
        "Can you hear that? There's one voice left, a long way down, and it isn't saying hello.\n\nIt's saying "
        "the trainee's name. Go and tell them up at the Hold that I'd like another druid out here, please, and a bigger blanket.",
        zone=EAST))
    A(Q("six_eight_minutes", "Eight Minutes", IDRISS, 56, 57, "Pan-Cutter's",
        "A salt pan's an honest thing. You cut the slab, you stack the slab, and the ground doesn't argue. This one's started to "
        "argue. The wind picks up the loose salt and it stands up on end and it goes for my cutters, and I've got a boy who can't "
        "open his eyes. It isn't weather, because weather doesn't wait for you to put your tools down. Get rid of the Salt Devil "
        "for me, out here on the White Pans, and I'll have my people back at work by the afternoon.",
        [k("Salt Devil", 7)],
        "Tie something over your mouth, and if you've cut yourself today, you're about to find out where.",
        "It's quiet, and you can hear the saws again. That's the best sound there is.\n\nMy father would've liked this pan. He'd have "
        "said it was too small, and then he'd have cut every last inch of it.",
        zone=EAST))
    A(Q("six_pesks_hats", "Pesk's Hats", PESK, 55, 56, "Wide-Brimmed",
        "I've sold a hat to everybody in this Hold who's got a head. So now I've got to sell them a second hat, and for that "
        "it needs a feather in it. That's business, and I didn't invent it. There's a vulture that hangs about over the salt "
        "waiting for one of the cutters to have a lie down, and it's got a lovely plume. Get me some off the Pan Vulture, down at the "
        "White Pans or anywhere along the road. Tail ones, and nothing with a bit of somebody on it.",
        [fetch("siq_vulture_plume", 6)],
        "If you lie down and keep still they'll come to you, and then it's all about who sits up first.",
        "Ooh, look at the curl on that. I'm calling it the Gentleman of the Pans, and it's forty silver more.\n\nI've put one by "
        "for you, at cost. All right, it's nearly at cost."))
    A(Q("six_eleven_plants", "Eleven Plants", TAWA, 55, 56, "Greengrass",
        "There are two plants in this desert that'll save your life, and today I've got neither. What I've got is Healer Maren "
        "with six people in her beds, all bitten on the ankle. Now, you can make a cure for a snake out of the snake. It's an old "
        "way, and it's slow, and it tastes like a boot, and it works. The Road Viper lies up along the road and round the foot of "
        "the Hold. Bring me the glands, and don't let them get warm on the way back.",
        [fetch("siq_viper_gland", 6)],
        "It strikes at whatever's moving, so if you can manage it, be somebody standing next to somebody who's moving.",
        "These are nice and full, and you've kept them cool. You'd be surprised how many people put them in a trouser pocket.\n\n"
        "Four of the six will be walking by tomorrow. The other two were walking already, and they just like Maren's soup."))
    A(Q("six_the_wash", "What Lives in a Dry River", GRENDA, 56, 57, "Scarhand's",
        "There's a river out west that hasn't had any water in it for a thousand years. The pincers don't care. They dug themselves "
        "in when it dried up and they've been in a bad temper ever since. I want that wash clear, and I'll tell you why. The last "
        "time the hive came for this rock, it came up the river bed, where you can't see it from the wall. Everybody's listening to "
        "the front door, so somebody had better go and look at the back one. Kill the Dry Wash Pincer, and tell me what the ground's "
        "like under them.",
        [k("Dry Wash Pincer", 6), explore(48, 128, "Look at the river bed below the bend")],
        "Get round behind it, because it's got one good side and that's the side that's looking at you.",
        "It's soft, you say, and it's fresh, and the holes all point this way.\n\nI'm going to go and have a word with the "
        "elder. You've done well. I'm not saying that to be nice, I don't do that."))
    A(Q("six_something_older", "Something Older", HANU, 56, 57, "Stillhorn",
        "North-west of here there's a stone column with letters on it that nobody's ever been able to read. The hive won't go near "
        "it. In thirty years I haven't seen so much as a beetle in its shadow. I always took that for luck. Now that the hive's "
        "learning to read us, I'd like to know what it's already read over there. The stones have got up and started walking, too, "
        "which they've never done in my time. Go to the Broken Column, look at the writing, and settle the Column Watcher down.",
        [explore(34, 44, "Look at the writing on the Broken Column", radius=5), k("Column Watcher", 5)],
        "I've always bowed to it on my way past, and nothing has ever hit me, so you might try that first.",
        "The letters were lit, then, and there was sand swept up round the bottom, in a ring, by something with a great many feet."
        "\n\nSo they do go there. They go when we aren't looking, and they stop at the edge, and they wait. I don't like that at all."))
    A(Q("six_fourteen_notebooks", "Fourteen Notebooks", LORIEN, 56, 57, "Vael'tar's",
        "They haven't got tongues, you know. I was terribly excited when I found that out. What they've got is a little amber "
        "bag under the jaw, and they keep the sounds in it. They don't say hello because they mean hello. They say it because "
        "they've still got some left. I need to know if they're all carrying the same words or if they've been given different "
        "ones to look after. Take the sacs off the Post Spitter, down at the Listening Posts, and do try not to squeeze them.",
        [fetch("siq_amber_sac", 6)],
        "If one of them goes off in your hand, write down what it says, and then wash the hand, because it's horrible stuff.",
        "This one's got 'water' in it, and this one's got 'how much', and that's Akli's voice, I'd know it anywhere. This one's "
        "only breathing.\n\nThey're each carrying one piece. It isn't a crowd of them learning to talk, it's a single sentence, and "
        "it's walking about on six hundred legs.",
        nxt="six_the_second_lesson"))
    A(Q("six_the_second_lesson", "The Second Lesson", NGAIO, 57, 57, "Tamihana's",
        "Lorien's got his bags all laid out in a row, and he thinks it's a sentence. I've taught beginners for nineteen years, and "
        "I know exactly what it is. It's a shopping list. You start with hello, and then it's water, and how much, and where is, and my "
        "name is. That's lesson one in every classroom in the world. So I'd like to hear lesson two. Go down to the Listening Posts, "
        "right in among the mounds where it's loudest, and stand still until it says something that you haven't heard "
        "before. The Post Digger won't like you being there, so see to a few of those first.",
        [explore(172, 132, "Stand among the mounds and listen", radius=4), k("Post Digger", 5)],
        "In lesson two you learn to ask questions, so please come back and tell me that I'm wrong.",
        "It asked you where you sleep. That's a proper question, with the verb in the right place and everything.\n\nI used to give "
        "a sticker for that one. Would you go and tell Ilyra to put another two on the gate? I'm just going to sit here."))
    A(Q("six_the_taxman", "The Taxman", GHALI, 56, 57, "Camel-Driver's",
        "I've got eleven camels, and I used to have thirteen. There's a hyena down in the Dry Wash, and he's as big as a calf, and "
        "my cousins call him the Tax Collector, because he comes on the same night each month and he always takes the best one. He's got "
        "a whole crowd that follows him about to eat what he leaves. I can't watch the road and the river bed. I'd like you to thin "
        "out the Dry Wash Hyena, and if you should meet the big fellow himself, tell him that Fatima sends her regards. She was the "
        "grey one.",
        [k("Dry Wash Hyena", 8)],
        "They laugh before they rush you, so when it sounds as if you've said something funny, get your back to a rock.",
        "Eleven last night and eleven this morning, and I counted them by name.\n\nOne of them licked my ear. I don't think she's "
        "stopped hating me. I think she wanted the salt.",
        zone=EAST))

    # ================================================================================= THE DROWNED DUNES (56-58)
    A(Q("six_somebody_elses_clothes", "Somebody Else's Clothes", ZEINABOU, 57, 58, "Attaher's",
        "There was a town on our road, and we'd stop there every autumn. It came through with us, and the dune came down on "
        "top of it the same night. We dug until our hands bled, and we got a great many of them out. The ones we didn't get to are "
        "walking about up there on the roofs, and they wave to me. They aren't my friends. There's something with too many legs "
        "standing up inside my friends' clothes. Go to the Buried Town's Roofs, in the south-west of the dunes, and take those robes "
        "back from the Borrowed Neighbour.",
        [k("Borrowed Neighbour", 8, SOUTH)],
        "They'll ask how your mother is. It's what you say here. Don't let it make you slow.",
        "Thank you. I've folded them, and I've put the names with them, and when there's time we'll do it properly.\n\nMy cousin "
        "wasn't one of them. I looked at every hem. I don't know if I'm glad."))
    A(Q("six_the_one_in_a_hurry", "The One in a Hurry", AKLI, 56, 57, "Salt-Trader's",
        "A fellow came to buy salt. He was good, too. He said that my price was an insult, he said his children would starve, he "
        "walked away and he came back. I was enjoying myself. Then I offered him tea and he said no, he had to go. Nobody's ever said "
        "no to the tea. So I looked down at his feet, and there were six of them. While I was looking, his friends went out the back "
        "with my stock. The Roof Scuttler's got it, over on the rooftops of the buried town, and I'd like it returned.",
        [fetch("siq_salt_slab", 6)],
        "They don't even eat it. I think they saw that we wanted it, and they'd like to know why.",
        "That's a chewed one, and that's a chewed one, and oh, this one they've stacked. They've tied it, look, with my own knot."
        "\n\nI'm eighty, and I've finally been robbed by somebody who was paying attention."))
    A(Q("six_minas_window", "A Cross for Here", MINA, 57, 58, "Silversmith's",
        "Each town on the road had its own cross, and you'd wear your father's, so that anybody who found you would know where to "
        "carry you home to. I've been making one for this place. The silver's easy. I want something in the middle that could "
        "only have come from here, and there's a field in the dunes where the sand turned to glass on the day we landed. The Glass "
        "Scorpid grows it on its back. Go to the Glass Field, south of the wells, and bring me some clear pieces.",
        [fetch("siq_clear_glass", 6)],
        "Hold it up to the sun before you keep it, because if there's a bubble in it then it'll break in the fire.",
        "It's perfectly clear, and if you tip it you can see both moons in it at once.\n\nI still don't know what the place is "
        "called. I've asked everybody, and they all say 'here'. I think that might be it. I think I'll just write 'here'."))
    A(Q("six_the_right_order", "The Right Order", BILAL, 56, 57, "Pathfinder's",
        "The dunes came across in one piece. My father taught me them in a song, and the song still works, so I can walk from the "
        "camp to the wells with my eyes shut. But somebody's added a verse. There's a dune in the Long Dunes that isn't in the song, "
        "and on some mornings it's on the left, and on some mornings it's on the right. I'm nearly sure I know what it is. Go and stand "
        "on three of them for me in the east, and tell me which of the three was warm.",
        [explore(158, 62, "Stand on the dune the song calls the Camel", zone=SOUTH),
         explore(176, 92, "Stand on the dune the song calls the Widow", zone=SOUTH),
         explore(158, 124, "Stand on the dune that isn't in the song", zone=SOUTH)],
        "Walk softly, and don't stamp your feet, and if the ground hums, don't hum back.",
        "The last one, then, and it was warm, and it was breathing. I thought as much.\n\nAt home we had a word for the thing that "
        "owns the ground you've put your tent on. It's not a frightening word. You just always pay him.",
        nxt="six_rent"))
    A(Q("six_rent", "Rent", BILAL, 58, 60, "Landlord's",
        "We call him the Landlord. He goes round the Long Dunes from the camp to the glass and back again, all day and all night, "
        "and you can see the sand lift up over him as he comes. For a year he's let us be. Last night he came up under the "
        "camel lines. We lost four animals and a boy's leg, and I've sung every verse I know, and it hasn't helped. I don't hate him. "
        "He was here before the song was. But I can't move ninety people again. Bring your friends, and make him move instead.",
        [boss("The Landlord", SOUTH)],
        "Get up on the rock when he turns toward you, because he can't come up through rock. Don't go alone.",
        "I felt it stop. I was standing here with a glass in my hand, and the tea went flat and still.\n\nI've put him in the "
        "song, and he's got a whole verse. It'd be wrong to leave him out of it.",
        elite=True))
    A(Q("six_the_third_glass", "The Third Glass", HAMADOU, 56, 57, "Tea-Maker's",
        "You've had your three glasses, so now you're family, and family carries things. There are some white ones in a ring of "
        "little houses, up in the north-west of the dunes. They came to the edge of my fire one night, all in a line, and they "
        "didn't take a thing. They just watched me pour. The tall one lifted its foot like this, as if it was holding a glass. "
        "I've thought about that every day since. Take this pot to it, at the Quiet Mounds, and pour it from high up, so that it "
        "sings.",
        [deliver("siq_blue_teapot", "Take Hamadou's teapot to Tenth-of-Many at the Quiet Mounds")],
        "If anybody asks you, tell them you're selling something. Not everybody here's ready to hear about it.",
        "Hot. Is bitter! Is... oh. Is less bitter. Why it changes? You did not change it. I changed?\n\nThe man with fire gave this. To "
        "who? To we? No. There is one glass. One glass is for one. He gave to I. I will sit down now.",
        turn_in_npc_id=TENTH, nxt="six_the_small_cold_word",
        grant_items=carry("siq_blue_teapot", "Hamadou's Second-Best Teapot", "A blue enamel teapot with a chip in the spout, "
                          "wrapped in a cloth to keep it hot.")))
    A(Q("six_the_small_cold_word", "The Small Cold Word", TENTH, 57, 58, "Unjoined",
        "You want to know how we left. I say it. In hive there is one voice, and it is all of us, and it is never quiet. Then we "
        "heard people. People say you. You! Who is you? If there is you, then there is also a not-you. I thought it, and it was "
        "quiet. So quiet. I was afraid, and I was one. Now hive sends the tall ones to bring us back in. Dune Longleg, in the "
        "Long Dunes, east. They step on our houses. Please. Make them less.",
        [k("Dune Longleg", 8, SOUTH)],
        "I do not know the word for what I will owe you. You can tell me the word after.",
        "They are less. My houses are standing. All my... no. Not my. Each one's houses are standing. Each one has one.\n\nThe word "
        "is thank you? It is two words. Thank. You. That is a good word. It has you in it.",
        zone=SOUTH))
    A(Q("six_a_stone_each", "A Stone Each", STONE, 56, 57, "Unjoined",
        "This is my stone. I found it. When voice comes in the night and says come back, come back, I hold it, and I say, this is "
        "mine, so there is a me. Then voice is small. But there are six new ones. They have no stone! They shake. They cannot "
        "all hold my stone, because it is mine. You see the problem? The big wind makes good ones. The Haboob, out in dunes. "
        "Round. Each one different. It must be each one different!",
        [fetch("siq_round_stone", 6)],
        "Not two the same. If two are the same, then it does not work, and they will be sad, and also I will be sad.",
        "This one for her. This one for him. This one is ugly, and he wants it. He says it is the best one. He is wrong. He can be "
        "wrong! That is allowed!\n\nLook. They stopped shaking.",
        zone=SOUTH))
    A(Q("six_whos_ringing_the_bell", "Who's Ringing the Bell", MOUSSA, 57, 58, "Schoolmaster's",
        "I rang that bell myself, at eight each morning, for eleven years. The school's under thirty feet of sand, and I've got the "
        "clapper here in my pocket. So it can't ring. It rang this morning at eight. Then I heard them all say good morning, teacher, "
        "the way that the little ones do, all in one breath, and I've got every one of my little ones safe in Zeinabou's camp. "
        "There's a hole broken in the roof of the town, just west of here, and the Borrowed Watchman walks round it. I'd like you to get "
        "past him, stand by it, and listen.",
        [explore(58, 125, "Listen at the hole in the roof", zone=SOUTH), k("Borrowed Watchman", 5, SOUTH)],
        "I'd go myself, but I got as far as the edge yesterday, and I found I was straightening my collar.",
        "They're doing their numbers. They're chanting them, and there's somebody correcting them when they go wrong.\n\nIt's got a "
        "class down there. Something's sat down at my desk, and it's opened my register, and it's started teaching. I'm going to need you "
        "to come back with some friends.",
        zone=SOUTH))

    # ================================================================================= THE HIVELANDS (58-60)
    A(Q("six_the_last_fire", "The Last Fire", THAELIS, 58, 58, "Oakshade's",
        "There's a camp at the west end of the Salt Road, and past it there's nothing that's ours. Captain Leota's held it for two "
        "months with eleven people. She writes to me every day. Her letters used to be short, and rude, and full of requests for "
        "socks. The last three have been charming. I may be a foolish old man, but I'd feel a great deal better if somebody went and "
        "looked at her. Take her the socks, at the Last Camp in the Hivelands, and see what she says.",
        [deliver("siq_socks", "Take the socks to Captain Sefa Leota at the Last Camp")],
        "If she's gracious about it, come straight back, and don't turn round.",
        "It's about bloody time somebody sent socks. I've asked that old tree for socks nine times. What do you mean, charming?\n\nI haven't sent "
        "him a letter in a week. We haven't got any paper.",
        turn_in_npc_id=SEFA, nxt="six_a_nice_street",
        grant_items=carry("siq_socks", "Nine Pairs of Socks", "Thick grey socks, darned by somebody who's had centuries to get good "
                          "at it.")))
    A(Q("six_a_nice_street", "A Nice Street", SEFA, 58, 59, "Last-Camp",
        "We watched them build it. It took them one night. There are eight houses out there in two straight rows, with a well in the "
        "middle, and they're all the same house. They've even got the same crack in the same wall. In the morning somebody comes out "
        "of every door and says good morning, and they all go in again, and then they do it again. My lot have started waving. I "
        "can't have that. Go to the Copied Street, have a look at that well, and knock down the Street Neighbour until they stop "
        "coming out.",
        [explore(127, 63, "Look down the well on the Copied Street", zone=WEST), k("Street Neighbour", 8, WEST)],
        "The doors are painted on. That's the bit that got me. Don't walk into one with your back turned.",
        "There was no water in it, I'll bet. No, there wouldn't be. They've seen that we stand round it, and they haven't worked out "
        "what for.\n\nIt's not a trap, is it? I'd nearly rather it was. I think they just thought that it looked nice.",
        zone=WEST))
    A(Q("six_under_arrest", "Under Arrest", ILYRA, 59, 60, "Dawnwatch",
        "We've had another one at the gate. This one had a coat on, and a spear, and it told me that I was under arrest. I asked it "
        "what for. It thought about that for a very long time, and then it went away to find out. They've copied the caravan's guards "
        "and they've copied mine, and they're walking a beat on that street of theirs. I won't have my sentinels wondering who's "
        "on the next watch. The Street Constable's the one you're after, on the Copied Street in the Hivelands.",
        [k("Street Constable", 6, WEST)],
        "They hold the spear by the wrong end. It still hurts, so please don't laugh until you've finished.",
        "I've changed the password at the gate, and it's a joke now. You have to laugh in the right place.\n\nIt's kept out two of "
        "them already. It's also kept out Smith Ashby, but he'll get there."))
    A(Q("six_in_rows", "In Rows", HILD, 58, 59, "Emberlode",
        "I've been digging up crystals since I was as high as this hammer, and I'll tell you something about them. They don't grow in "
        "rows. There's a field to the north with four hundred of the things planted out like cabbages, and every one leans the "
        "same way. The diggers go up and down with a wee trowel, and the spitters come along behind and water them. I need some of the "
        "little ones to see what they're listening to. The Row Spitter carries the seed, up in the Crystal Rows. And do "
        "something about the Hive Digger while you're at it.",
        [fetch("siq_seed_crystal", 5), k("Hive Digger", 5, WEST)],
        "Mind where you're treading up there. I kicked one over by accident and the whole field went quiet.",
        "Hold that up. Now turn round, slowly. D'you hear it? It goes up when you're facing the gate.\n\nThey aren't cabbages, "
        "lad, they're ears. They've planted themselves four hundred ears, and they've pointed the lot at a shut door.",
        zone=WEST))
    A(Q("six_practice", "Practice", LORIEN, 59, 59, "Vael'tar's",
        "I've had a report that it's writing, and I haven't slept. There's a great black wall out in the Hivelands, and it's covered in "
        "scratches, and the scouts say that the scratches change overnight. You do understand what that means? Talking's only noise, "
        "and any parrot can manage it. If it's writing, then it's got something that it wants to remember. Go and find the Practice Wall, "
        "get close enough to read it, and keep the Hive Scuttler off you while you copy down whatever's on the bottom line.",
        [explore(94, 102, "Copy down the bottom line of the Practice Wall", zone=WEST), k("Hive Scuttler", 8, WEST)],
        "Copy it exactly, even if it's nonsense, and please don't correct the spelling.",
        "It's the same line, over and over, four hundred times, and it's getting neater. 'We will be good.' Where on earth has "
        "it heard that?\n\nOh, I know where. There's a schoolroom under that sand."))
    A(Q("six_the_best_word", "The Best Word", BROKEN, 59, 60, "Unjoined",
        "I was a door. In hive, some are doors. You stand, you are shut, that is all. One day voice says, open, and I did not want "
        "to. I said no. It was not in the voice! It was in me. They took my left arm for it. I still have the no. The other doors are "
        "there, at Throat, west. Hive Shieldhead. They also want to say it, I think. They do not know that they can. I tried to tell "
        "them. They only shut. So. It has to be you, and it has to be quick. Please, be quick.",
        [k("Hive Shieldhead", 8, WEST)],
        "Do not hit the front. I was very good at front. Go round.",
        "It is done. I knew two of them. We stood next to each other for a long time, and we did not know there was a next to.\n\n"
        "I am sad. This is mine also? The sad? All right. I will keep it. I will put it with the no.",
        zone=WEST))
    A(Q("six_shut", "Shut", THAELIS, 60, 60, "Oakshade's",
        "I'm going to ask you to go and look at a door. I was there when it was closed. I'd have been about your age, if you'll allow "
        "for the difference, and I put my hand flat on it when it was done, and I felt it stop. I've not been back since. I tell people "
        "that it's my knees. The hive's gathering in front of it now. They don't touch it, and they don't dig at it. The Hive Shieldhead's standing out there in "
        "lines, like people waiting for a shop to open. Go to the Shut Gate, in the far south-west, and put your hand on it for me.",
        [explore(32, 143, "Put your hand on the Shut Gate", zone=WEST), k("Hive Shieldhead", 6, WEST)],
        "It ought to be cold. That's all I want to know. Just tell me that it's cold.",
        "It was warm, then.\n\nWell, it's still shut, and that's a good door, and I helped to hang it. Thank you for telling me the truth. I'm going to "
        "go and sit by the moonwell for a while, and then I'm going to start writing some letters."))
    # ================================================================================= TIN TAMAT (58-60)
    A(Q("six_class_dismissed", "Class Dismissed", MOUSSA, 58, 60, "Schoolmaster's",
        "I've had time to think about it, and I'm not frightened now, I'm cross. That's my room. I painted the wall myself, and I "
        "built each of those benches to fit a child that I knew. There's a thing at the front of it called the Teacher, and it makes "
        "them say the same line all day, and it's never told them that they've done well. I don't care what they are. Nobody "
        "learns anything that way. Go down through the roof into Tin Tamat with your friends, and end the lesson for me.",
        [boss("The Teacher", TAMAT)],
        "It's the west side of the long street. You'll hear them before you see them, and please be careful of the benches.",
        "It's quiet, isn't it? I didn't hear the bell this morning, and I'd been standing here waiting to be angry.\n\nWhat was on the "
        "wall? 'We will be good.' I never wrote that. I've never made a child write that in my life. I wonder where it heard it.",
        elite=True))
    A(Q("six_no_deal", "No Deal", AKLI, 58, 60, "Salt-Trader's",
        "You remember the one in a hurry? He's opened a shop. He's down there in Tin Tamat with my scales and my stock, and he "
        "calls himself Fair Price, and Bilal says that he does me to the life, right down to the cough. I've been copied before. My son "
        "did it for years. But my son knew when to shake hands, and this one doesn't. He keeps on until there's nothing left of whoever "
        "he's talking to. Two of our people went down to buy the salt back. Go and close his shop.",
        [boss("Fair Price", TAMAT)],
        "Don't let him start. If he says that he's got children, he hasn't, and if you say a number, you're finished.",
        "You didn't pay him anything? Not even a little? Good, because he'd have taken it as a sign.\n\nThis is my own scale, and he's "
        "had his thumb on it for so long that there's a dent. That's a compliment, I think. I'm going to keep it like that."))
    A(Q("six_one_short", "One Short", TENTH, 59, 60, "Unjoined",
        "When we left, it was night. Forty of us. We ran. We did not know how to count then, it was a new thing. In the morning we "
        "count. Thirty nine. We count again, and it is still thirty nine! One went to the well for water. In the town, under. We did not "
        "wait. Nobody said wait. I did not say wait. I hear it at night now, and it does not say we, and it does not say I. It only "
        "makes the sound. It cannot come back from that. The caravan calls it "
        "the Thing in the Well. Go into Tin Tamat. Please make it stop hurting.",
        [boss("The Thing in the Well", TAMAT)],
        "It wears our blue. If it stops when it sees the blue, then be quick, while it is remembering.",
        "It stopped? It looked at you, and it stopped, for a little. Then it knew.\n\nWe are thirty nine. But there is a stone here, "
        "and it is for number forty, and nobody else can have it. That is how you do it? You keep the place? Yes. I will keep the place.",
        zone=SOUTH, elite=True))
    A(Q("six_the_mayors_chain", "The Mayor's Chain", ZEINABOU, 59, 60, "Attaher's",
        "Tin Tamat had a mayor called Kassoum. He was vain and he was kind, and he'd meet us at the edge of the town in "
        "his silver chain, and he'd make a speech so long that the camels sat down. He pushed eleven people up through that roof "
        "before the sand took him. Something's wearing the chain now. It came to the hole last night, and it called me by name, and it "
        "started the speech. It had every word right. Go down with your friends to the Mayor of Tin Tamat, and bring me what's his.",
        [boss("The Mayor of Tin Tamat", TAMAT)],
        "It'll want to shake your hand. Kassoum had a good handshake. Try not to think about it.",
        "It's lighter than I remember. He always said that it was heavy, and that nobody understood how heavy.\n\nWe'll put it in the "
        "sand by the well tonight, and I'll do the speech. I know it as well as that thing did. I'll do it slower.",
        elite=True))

    # ================================================================================= THE HIVE'S THROAT (60)
    A(Q("six_what_the_ears_are_for", "What the Ears Are For", HILD, 60, 60, "Emberlode",
        "I've worked out what they're doing with the crystals. It's one big ear, and the middle of it's down in the hive, where they "
        "started the first row. There's a digger grown into it. The lads call it Amberheart. It was standing in the row when the row "
        "came up, poor beast, and now all the listening goes through it. Four hundred ears, and one head to put it in. If it goes, the "
        "whole field's just a field. Take some friends down the Hive's Throat, and break it as clean as you can.",
        [boss("Amberheart", THROAT)],
        "Don't shout at it. I mean it. It can hear your boots from up here, so think what shouting must be like.",
        "I heard it from here. Every crystal in the Rows went off at once, one long note, and then there wasn't anything.\n\nI held one "
        "up to my ear just now, and it's only a rock. I've never been so glad to be holding a rock.",
        zone=WEST, elite=True))
    A(Q("six_the_door_beside_me", "The Door Beside Me", BROKEN, 60, 60, "Unjoined",
        "There were two of us, at the first chamber. I was left door. Right door was Doorkeeper Ikkat. A long time. When I said no, Ikkat was there. "
        "Ikkat heard it. I looked at Ikkat, and I thought, now you. Say it now! It is easy, it is short. And Ikkat shut. It was Ikkat who "
        "took my arm. I am not angry. I have tried angry. It does not fit. But nobody goes down past Ikkat, and you have to go down. So. "
        "Go to the Hive's Throat. Open the door.",
        [boss("Doorkeeper Ikkat", THROAT)],
        "Ikkat is stronger on the left side. That was always my side.",
        "It is open. Did Ikkat say... no. It is all right. You do not have to tell me.\n\nI will tell you what I think. I think Ikkat "
        "heard me, and wanted to, and was afraid. I can think that. Nobody can make me think a different thing.",
        zone=WEST, elite=True))
    A(Q("six_corrections", "Corrections", LORIEN, 60, 60, "Vael'tar's",
        "It has a scribe! I might have known. I found the same hand on the Practice Wall and on the back of my own tent. It's called "
        "Clerk Ossik, and it copies out every word that the hive has ever heard, and then it goes back and corrects them. It's got a wall "
        "that's only names. I've seen it. Yours was on there, and it had been crossed out twice and done again. I've got the most awful "
        "feeling that I'd like it. Go down the Hive's Throat to the copying room, and see that it doesn't finish the list.",
        [boss("Clerk Ossik", THROAT)],
        "If there's a page with my name on it, I'd rather you didn't tell me how I was spelled.",
        "Thank you. I'm going to sharpen my pens for a while, if that's all right with you.\n\nIt had four hundred words for sand, "
        "you know. We've got one. I can't stop thinking about that. It was paying such very close attention."))
    A(Q("six_ten_thousand_words", "Ten Thousand Words", HANU, 60, 60, "Stillhorn",
        "It said good evening to me on the night this all began, and I've never told anybody that I said it back. I was tired, and "
        "I'd had thirty years of nobody saying it. So I've got some share in this. All the voices come from the one place. It's down "
        "at the bottom of the hive, and it's nothing but mouths, and they call it the Throat. It's got every word that we were ever careless enough to say "
        "out loud. It could call this whole Hold out of the gate, one by one, each in the right voice. Take your friends to the "
        "Hive's Throat. Go down through the hole at the back of it, all the way to the bottom, and make it quiet.",
        [boss("The Throat", MOUTHS)],
        "It'll talk to you. It might even be sorry. I don't know what to tell you about that. Do it anyway.",
        "The desert went quiet at sunset. I sat on the wall, and I waited, and for the first time since the spring nobody wished me "
        "a good evening.\n\nI thought that I'd be pleased. Sit with me a minute. You might say it, if you don't mind.",
        elite=True))
    return out
