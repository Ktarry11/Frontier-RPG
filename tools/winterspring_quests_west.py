"""
Winterspring West's quests (55-57): Timbermaw Post, Starfall, Lake Kel'Theril, Winterfall Hollow, Frostfire Hot Springs
and the Frostfire Grotto, with Everlook's jobs on this side of town. Part of tools/winterspring_quests.py.
"""
from tools.winterspring_quests_common import (  # noqa: F401
    Q, k, boss, explore, fetch, deliver, gather, carry,
    EV, WW, GROTTO,
    HRUK, RUSK, GRIZZLE, GABBY, PIP, WICKET, VIZZLE, QUILL, NIXA, DAZZLE, FIZZWICK, TAZZ, MIZZY, KRANK, SPROKKIT,
    RUUK, GHALA, ILYARA, THALONIUS, SABINE, RABINE,
    KEL_RUINS, KEL_RUINS_S, KEL_SHORE, KEL_EAST, HOLLOW_EDGE, BARRENS_N, BARRENS, EV_TOWER, EV_SKYWARD, EV_WORKS)


def build(A):
    # ============================================================================== TIMBERMAW POST (the way in)
    A(Q("wq_word_to_the_envoy", "Word to the Envoy", RUUK, 55, 55, "Snowmane",
        "You came up through the tunnel, so you've seen what we hold it against. The Winterfall used to come down to "
        "this post to trade honey for salt, and my own mother had cousins among them. Now they come down with the rot "
        "in their eyes and they don't know my name. The Elders sent Hruk Snowmane to the goblin town to speak for us, "
        "and he needs to know how bad the hollow has got. Carry this cord to him in Everlook, east along the road past "
        "the lake.",
        [deliver("wsq_ruuks_cord", "Bring Ruuk's knotted cord to Envoy Hruk Snowmane in Everlook")],
        "Every knot on that cord is a Winterfall we've had to turn back this moon. Hruk can read it faster than I "
        "can tell it.",
        "So many knots. Ruuk has been busy, and I've been sitting in a goblin's warm house arguing about tariffs.\n\n"
        "I'm Hruk Snowmane, and I speak for the Timbermaw in Everlook. If you've walked through the hollow on your "
        "way here, then you've already seen more of my cousins this year than I've seen in three.",
        zone=WW, turn_in_npc_id=HRUK,
        grant_items=carry("wsq_ruuks_cord", "Ruuk's Knotted Cord", "A cord of braided bark with a knot tied for every "
                          "Winterfall turned back at the tunnel this moon. There are a great many knots."),
        rewards=[("hands", "armor", "leather", "agility"), ("wrist", "armor", "cloth", "healer"),
                 ("feet", "armor", "plate", "tank")]))
    A(Q("wq_bears_at_the_mouth", "Bears at the Mouth", RUUK, 55, 55, "Postkeeper's",
        "Every traveller who comes up out of the tunnel is tired and cold, and the Shardtooth Bears have learned "
        "that. They wait in the snow beside the tunnel mouth and take whoever walks out slowest. Last week it was a "
        "goblin with a pack of lamp oil, and the week before it was one of my own cubs, who's lucky to still have "
        "both ears. My warriors can't hold the post and hunt bears at the same time. Thin them out round the tunnel "
        "mouth and the spruce below it.",
        [k("Shardtooth Bear", 8, WW)],
        "Go at them from upwind. A shardtooth that smells you coming will stand and fight, and one that doesn't "
        "will run straight onto your blade.",
        "The snow by the mouth is quieter already. My cub says thank you, and also that he wants to come with you "
        "next time.\n\nHe's not coming with you next time.",
        zone=WW))
    A(Q("wq_runners_on_the_snow", "Runners on the Snow", RUUK, 55, 56, "Frostpaw",
        "The Winterfall Runners are the young ones, the fastest of my cousins, and the rot has made them faster. "
        "They come down from Winterfall Hollow at night and run circles round the post, howling our names wrong. "
        "Ghala says they're scouting for something bigger. My father taught me never to raise a paw to a Winterfall, "
        "and every night I break that rule a little more. Go up toward the hollow and put the runners down before "
        "they bring the rest.",
        [k("Winterfall Runner", 8, WW)],
        "They'll try to lead you away from each other. Don't follow one into the trees, because there are always "
        "two more waiting there.",
        "They didn't come last night. It's the first quiet night since the snow came in.\n\nWhatever they were "
        "scouting for, it'll have to find another way to us. Go and tell Hruk in Everlook what you saw in the "
        "hollow, if you haven't already.",
        zone=WW, requires_quests=["wq_word_to_the_envoy"]))
    A(Q("wq_the_slow_spirits", "The Slow Spirits", GHALA, 55, 56, "Spiritbound",
        "The spirits this far north are slow, and they only answer if you stand where they are and wait. Three places "
        "have been calling to me since the rot came: the edge of Winterfall Hollow, the old spruce in the Spruce "
        "Barrens, and the eastern shore of Lake Kel'Theril. My knees won't carry me that far in this snow any more. "
        "When I was a cub I walked all three in a day and was back before supper. Go and stand in each of them, and "
        "listen for as long as it takes.",
        [explore(HOLLOW_EDGE, "Listen at the edge of Winterfall Hollow", WW),
         explore(BARRENS_N, "Listen in the old spruce of the Spruce Barrens", WW),
         explore(KEL_EAST, "Listen on the eastern shore of Lake Kel'Theril", WW)],
        "You won't hear words. It'll feel more like cold water running uphill. When you feel that, you've heard "
        "what they wanted to say.",
        "Uphill, at all three. That's what I was afraid of.\n\nThe rot didn't blow in on the wind, and it didn't "
        "come out of the lake. It's coming up from underneath, out of the ground, and the hollow is just where it "
        "first broke the surface.",
        zone=WW))
    A(Q("wq_what_the_mystics_carry", "What the Mystics Carry", GHALA, 56, 56, "Mossmane",
        "Now that I know the rot comes up from below, I need to know how the Winterfall are drinking it. The Winterfall "
        "Mystics in the hollow carry fetishes that they dip in something every morning, and I think that's how it "
        "spreads from one of them to the next. Bring me the fetishes and I'll find out what's on them. My grandmother "
        "carved fetishes for the Winterfall once, when we still traded, and I'd know her work anywhere. If one of "
        "hers has been turned to this, I'd rather know.",
        [fetch("wsq_rot_fetish", 6, "Rot-Stained Fetishes from Winterfall Mystics in Winterfall Hollow")],
        "Wear gloves when you take them, and don't keep them in the same bag as your food. I'm not sure what's on "
        "them, and finding out is why you're carrying them.",
        "This one is my grandmother's. I'd know that knot anywhere.\n\nWhat's on them is root sap, black and thick, "
        "from roots that never saw daylight. Hruk needs to hear this, and the Elders after him.",
        zone=WW, requires_quests=["wq_the_slow_spirits"]))

    # ============================================================================== STARFALL AND LAKE KEL'THERIL
    A(Q("wq_the_quiet_shore", "The Quiet Shore", ILYARA, 55, 56, "Dawnsong",
        "The shore of Lake Kel'Theril used to be the quietest place in Winterspring, and Starfall liked it that way. "
        "Since the worlds came together, the Kel'Theril Apparitions have been walking out over the ice every night, "
        "and some of them walk right up to our gate. They don't speak and they don't stop, and two of my sentinels "
        "won't stand the night watch any more. The goblins in Everlook think we're quaint for keeping a watch at "
        "all. Clear the apparitions off the shore so my sentinels can do their job.",
        [k("Kel'Theril Apparition", 8, WW)],
        "Moonlight won't hurt them, but steel will, which is a mercy of sorts. Don't let them get behind you on "
        "the ice.",
        "The ice is empty tonight, for the first time in weeks.\n\nThalonius says they're restless because "
        "something woke them, and he's probably right. Go and hear him out, because he's been waiting for someone "
        "who'll listen.",
        zone=WW))
    A(Q("wq_wards_that_still_work", "Wards That Still Work", ILYARA, 56, 57, "Starfall",
        "The Highborne who built Kel'Theril set guardians in their ruins, and the Kel'Theril Ward-Constructs are still "
        "doing the job they were made for, ten thousand years late. They used to stand still in the rubble and let us "
        "pass. Now they're awake and they're walking the ruins, and they've started coming down to the shore after "
        "anyone they see. My mother told me once that the Highborne made nothing that knew how to stop. Break the "
        "constructs in the Ruins of Kel'Theril before they reach the village.",
        [k("Kel'Theril Ward-Construct", 6, WW)],
        "Strike at the joints, where the plates meet. The runes are tougher than they look, and they'll throw your "
        "spell straight back at you.",
        "They've stopped walking. My mother would be glad to hear she was wrong about something.\n\nThere's still "
        "the archmage, though, and the constructs were only ever his guards.",
        zone=WW))
    A(Q("wq_what_the_dead_want", "What the Dead Want", THALONIUS, 56, 56, "Moonwell",
        "The moonwell still answers me, even this far north, but the Highborne on the lake don't. They grew restless "
        "when the worlds came together, and they want someone to listen to them, but they won't come near a druid. "
        "There are two places in the Ruins of Kel'Theril where they gather thickest: the broken hall in the middle and "
        "the stair down to the water. I've studied the Highborne for longer than Everlook has stood, and I've never "
        "seen them want anything before. Go and stand among them in both places, and tell me what they're saying.",
        [explore(KEL_RUINS, "Stand in the broken hall of the Ruins of Kel'Theril", WW),
         explore(KEL_RUINS_S, "Stand on the stair down to Lake Kel'Theril", WW)],
        "They'll be cold to you, but they won't attack someone who's only listening. Don't draw a weapon until "
        "you've heard them out.",
        "A name, over and over. Vaelthas, and the word for a door.\n\nArchmage Vaelthas was the last of the "
        "Highborne here, and he's the one holding the others on the lake. Something has woken him, and he's "
        "trying to open a door that should stay shut.",
        zone=WW, requires_quests=["wq_the_quiet_shore"]))
    A(Q("wq_archmage_vaelthas", "Archmage Vaelthas", THALONIUS, 57, 57, "Frostbrow",
        "Archmage Vaelthas has been dead for ten thousand years, and he still won't lie down. The others on the lake "
        "are only following him, and as long as he walks the Ruins of Kel'Theril they'll keep walking too. Whatever "
        "door he's trying to open, it isn't one the living want opened. My order would rather I tried to reason with "
        "him, and I've tried, three times, and three times he's frozen my moonwell solid. Find him in the ruins and "
        "let him rest.",
        [boss("Archmage Vaelthas", WW)],
        "He'll call the cold down on you before you're close. Keep moving, and don't let the ice take your feet.",
        "It's done, then. I felt the lake go quiet the moment he fell.\n\nThe others will lie down now, I think, the way "
        "they did before. I'll write to Moonglade tonight and tell them we found what woke the dead, even if we "
        "never found why.",
        zone=WW, requires_quests=["wq_what_the_dead_want", "wq_wards_that_still_work"]))
    A(Q("wq_a_highborne_locket", "A Highborne Locket", "item:wsq_highborne_locket", 56, 57, "Nighthaven",
        "You took a silver locket off one of the Lingering Highborne by the lake. There's a lock of white hair inside, "
        "and the name round the rim is written in old Darnassian. On the back, in a much newer hand, it's addressed "
        "to Rabine Saturna in Nighthaven. Somebody meant to send this a long time ago. Moonglade is west through the "
        "pass, past Starfall.",
        [deliver("wsq_highborne_locket", "Bring the Highborne locket to Rabine Saturna in Nighthaven")],
        "The pass is the cold way into Moonglade, but it's the short one. Keep to the trail through the rocks.",
        "I know this hair. It was cut from my teacher's teacher, the day she went north to Kel'Theril and didn't "
        "come back.\n\nShe promised she'd send word, and she did, in the end. Ten thousand years is a long time "
        "for a letter, but I'm glad it came.",
        zone=WW, turn_in_npc_id=RABINE))

    # ============================================================================== FROSTFIRE HOT SPRINGS
    A(Q("wq_chimaeras_in_my_springs", "Chimaeras in My Springs", SABINE, 55, 56, "Springkeeper's",
        "I ran a hot springs lodge outside Takhini, near Whitehorse, for twenty years, and I've never had to fight a "
        "guest for the water. The Frostfire Chimaeras think these springs are theirs. They sit in the hottest pools "
        "all day, and when I come down to clean they try to bite my head off, both heads at once. My plan is to "
        "open the springs to tired people coming down off that tunnel, and I can't do that with two-headed lizards "
        "in the bath. Clear them out of Frostfire Hot Springs for me.",
        [k("Frostfire Chimaera", 8, WW)],
        "Watch out for their breath. One head spits frost and the other spits venom, and they'll take turns.",
        "Now that's a view. Steam on the snow and nobody biting anybody.\n\nAt Takhini we'd get the aurora over "
        "the pools in February, all green and moving. It's the same here, if you can believe it.",
        zone=WW))
    A(Q("wq_the_frostfire_matriarch", "The Frostfire Matriarch", SABINE, 57, 57, "Steamspring",
        "The chimaeras you cleared out weren't the problem. They were her children. The Frostfire Matriarch is the "
        "biggest of them, and she's built her nest in the deepest pool at the top of the springs. As long as she's "
        "there, the others will keep coming back to her, and I'll keep finding them in my pools. My husband used to "
        "say I'd fight a moose for the last cup of coffee, and he wasn't wrong. Please put an end to her.",
        [boss("The Frostfire Matriarch", WW)],
        "Her hide's thicker than her children's, and she's meaner. If both heads hiss at once, back off and let her breathe out.",
        "That's the last of them, then. The springs are mine.\n\nThe furbolgs who live in the caves below have "
        "been howling at night, though, and they sound like they're boiling. Captain Rusk in Everlook knows "
        "more about that than I do.",
        zone=WW, nxt=None, requires_quests=["wq_chimaeras_in_my_springs"]))

    # ============================================================================== EVERLOOK'S JOBS IN THE WEST
    A(Q("wq_the_hollow_first", "The Hollow First", HRUK, 56, 56, "Elder's",
        "Ruuk's cord tells me Winterfall Hollow was the first of their camps to turn. Before the rot, it was the "
        "camp where their young went to learn the old songs. Now the Winterfall Ravagers hold it with the Winterfall Mystics, "
        "and the songs they sing there are ugly. The Elders have asked me to find out whether any of my cousins "
        "can still be brought home, and I can't find that out while the hollow belongs to them. Break their hold "
        "on Winterfall Hollow, west of here along the road.",
        [k("Winterfall Ravager", 8, WW), k("Winterfall Mystic", 6, WW)],
        "If one of them stops and looks at you, really looks, then leave it be. That's the only sign we have that "
        "someone is still in there.",
        "None of them stopped. I was afraid of that.\n\nThe hollow was the first to turn, but it isn't where the rot "
        "began. Ghala at the post thinks it came up from underneath. I'll ask you to go deeper when you're ready.",
        zone=WW, requires_quests=["wq_word_to_the_envoy"]))
    A(Q("wq_ragepaw_the_steam_mad", "Ragepaw the Steam-Mad", RUSK, 56, 57, "Boltjaw",
        "There's a cave under Frostfire Hot Springs, all steam and boiling water, and a band of Winterfall have holed "
        "up in it. That would be the furbolgs' business, except their leader, Ragepaw, keeps coming up out of it and "
        "attacking anybody on the springs road. My guards found a goblin trader last week who'd been boiled in his own "
        "boots, and I've had complaints. The Everlook Guard pays for this kind of thing, and the Mayor pays the Guard. "
        "Go into the Frostfire Grotto and put Ragepaw the Steam-Mad down.",
        [boss("Ragepaw the Steam-Mad", GROTTO)],
        "You'll want friends along. The grotto's tight and wet, and everything down there's angry before you've said hello.",
        "Ragepaw's finished, then, and the springs road is open, and that trader's family can stop writing to me.\n\nI'll "
        "put your name in the Guard's book. That's worth more in this town than you'd think.",
        zone=GROTTO))
    A(Q("wq_the_scalding_spring", "The Scalding Spring", TAZZ, 57, 57, "Rivetsnap",
        "Every boiler in Everlook is fed from the same hot water that comes up under Frostfire, and for a month the "
        "water's been coming up wrong. It's too hot, it stinks of sulphur, and it's eating through my pipes faster "
        "than I can patch them. My scouts say there's a water elemental living in the deepest pool of the Frostfire "
        "Grotto, and the Winterfall in there worship it. A boiler that bursts takes a whole street with it, and I've "
        "seen it happen. Go down there and put an end to the Scalding Spring.",
        [boss("The Scalding Spring", GROTTO)],
        "Don't stand in its steam. It'll cook you slower than a fire would, but it'll cook you all the way through.",
        "The pressure gauges dropped back to normal this morning, all at once. Every engineer in the Works cheered.\n\n"
        "There's one more pipe I want to replace, but that's a job for my apprentices, and they owe me.",
        zone=GROTTO))
    A(Q("wq_the_west_survey", "The West Survey", WICKET, 55, 55, "Surveyor's",
        "I drew every map of Winterspring there's ever been, and since the worlds came together I've had to tear up "
        "all of them. The rivers moved, the hills changed shape, and there's spruce where there used to be bare snow. "
        "Every caravan that leaves this town is following a map I drew, and half of them come back lost. Start with the "
        "west, which is the side I know best and the side that changed least. Go and look at the ruins on the lake, "
        "the old spruce in the barrens and the lake's eastern shore, and tell me what's where.",
        [explore(KEL_RUINS, "Survey the Ruins of Kel'Theril", WW),
         explore(BARRENS, "Survey the Spruce Barrens", WW),
         explore(KEL_EAST, "Survey the eastern shore of Lake Kel'Theril", WW)],
        "Look for anything that's moved. Hills, streams, the lake's edge. If it's changed, I want it on paper.",
        "The lake's moved west by a hundred paces, and the barrens have grown a forest that wasn't there.\n\nI'll "
        "have the new sheet drawn by tomorrow. The east is next, and that's where it all gets strange.",
        zone=WW))
    A(Q("wq_the_grand_tour", "The Grand Tour", GRIZZLE, 55, 55, "Frostcog",
        "Welcome to Everlook, the richest town north of anywhere! Three years ago a whole new country fell out of the "
        "sky onto my doorstep, and I've doubled the size of this town every year since. You can't help a town you've "
        "never seen, and I want every newcomer who walks through my gate to know where the money is. Go and look at "
        "the water tower in the square, the zeppelin tower in Skyward and the Works down south. Then come back and "
        "tell me it's the finest town you've ever seen.",
        [explore(EV_TOWER, "See the great water tower in Boomtown Square", EV, radius=6),
         explore(EV_SKYWARD, "See the zeppelin tower in Skyward", EV, radius=6),
         explore(EV_WORKS, "See the Works in the south-east of town", EV, radius=6)],
        "Don't let Tazz in the Works talk your ear off about boilers. He'll do it, and he'll charge you for the "
        "privilege.",
        "The finest town you've ever seen? I knew you'd say that.\n\nNow, I've got a whole country full of trouble "
        "out there, and every one of those troubles is costing me money. Let's talk about how you can help with that.",
        zone=EV))
    A(Q("wq_bad_for_business", "Bad for Business", GRIZZLE, 55, 56, "Mayor's",
        "The road west from my gate is the only road from Everlook to the tunnel, and every Winterspring Snow Wolf in the "
        "west has decided it's their dinner table. Three caravans came in short this week, and one of them was carrying "
        "my new carpets. I don't mind telling you I took that personally. The Everlook Guard says it can't spare the "
        "men, so I'm asking you to spare me the wolves. Go west along the Everlook Road and make it safe to carry a "
        "carpet on.",
        [k("Winterspring Snow Wolf", 10, WW)],
        "Bring back the carpets if you find them. They're green, with gold thread, and they cost more than you do.",
        "The road's clear of wolves, and not a single carpet. I suppose I'll have to order more.\n\nStill, that road's "
        "open again, and an open road is money in the bank. Pip will want to know about you.",
        zone=WW))
    A(Q("wq_the_biggest_story_in_town", "The Biggest Story in Town", GABBY, 55, 55, "Sprocketmouth",
        "Hear ye, hear ye, there are ghosts walking on Lake Kel'Theril! That's the story everybody wants and nobody "
        "can tell me properly, because nobody's been out there to look. The night-elves at Starfall won't talk to a "
        "goblin with a bell, which I think is rude. I need an eyewitness, somebody who's stood on the shore and seen "
        "them with their own eyes. Go out to the western shore of Lake Kel'Theril and tell me what's walking on the "
        "ice.",
        [explore(KEL_SHORE, "Watch the ice from the western shore of Lake Kel'Theril", WW)],
        "I'll want everything you can remember: what they wore, which way they walked, whether they looked at "
        "you. People pay for details.",
        "Highborne, walking out over the ice in a line and never looking back? That's going on the front of "
        "tomorrow's sheet, and I'm putting your name under it.\n\nHear ye, hear ye! You'll be famous by lunchtime.",
        zone=WW))
    A(Q("wq_old_spruceback", "Old Spruceback", PIP, 56, 57, "Ledgerwhistle",
        "Every bounty in Winterspring goes through my book, and the oldest line in it belongs to a bear called Old "
        "Spruceback. He's been killing trappers in the Spruce Barrens since before the worlds came together, and he "
        "got bigger after. Seven hunters have signed for this bounty, and none of them have come back to collect. "
        "The book has to balance eventually, and my hands are getting tired of holding the money. Find Old Spruceback "
        "in the Spruce Barrens and close his line in my book.",
        [boss("Old Spruceback", WW)],
        "He'll pin you in the snow if he gets the chance. Keep your feet under you and don't fight him in the deep "
        "drifts.",
        "Old Spruceback, closed. I've been waiting eleven years to draw a line through that name.\n\nHere's your "
        "money, and the seven hunters' families get theirs too. The book balances.",
        zone=WW))
    A(Q("wq_shardtooth_pelts", "Shardtooth Pelts", VIZZLE, 55, 55, "Furbottom",
        "Winterspring pelts are the warmest in the world, and the Shardtooth Bear's is the warmest in Winterspring. "
        "Every noble in Stormwind wants a shardtooth rug, and every one of them is willing to pay me three times what "
        "it's worth. My last trapper went back to Booty Bay because he said the bears were too big. They are too big. "
        "That's what makes them valuable. Bring me pelts from the Shardtooth Bears in the Spruce Barrens, as clean "
        "as you can manage.",
        [fetch("wsq_shardtooth_pelt", 6, "Shardtooth Pelts from Shardtooth Bears in Winterspring West")],
        "No holes in the middle, please, because a holed rug's only a very expensive mat.",
        "Look at the coat on that. My hand disappears right into it.\n\nThese are going south on the next zeppelin, "
        "and somebody in Stormwind is going to be very warm and much poorer.",
        zone=WW))
    A(Q("wq_a_letter_for_sabine", "A Letter for Sabine", QUILL, 55, 55, "Sparkfeather",
        "Letters come up the mountain once a week, and half of them are addressed to places that aren't there any "
        "more. This one's addressed to Sabine Lachance, at a hot springs lodge in a place called Takhini, and I've "
        "worked out that she's living at Frostfire Hot Springs now. Somebody wrote it a long time ago, judging by the "
        "stamp, and it's been through a lot of hands to get here. Every letter I deliver to the right person makes "
        "the job worth doing. Take it to her at the springs, south of the lake.",
        [deliver("wsq_letter_sabine", "Bring the letter to Sabine Lachance at Frostfire Hot Springs")],
        "Don't let it get wet. The springs are steamy, and the ink's already running.",
        "That's my sister's writing. She wrote it the week before everything changed.\n\nShe's telling me about her "
        "garden, and the tomatoes she couldn't get to grow. I'll read the rest tonight, by myself.",
        zone=WW, turn_in_npc_id=SABINE,
        grant_items=carry("wsq_letter_sabine", "A Letter for Sabine Lachance", "A worn envelope with a strange stamp, "
                          "addressed to a lodge near Takhini. It's been opened and resealed by at least three "
                          "postmasters.")))
    A(Q("wq_tainted_firewater", "Tainted Firewater", NIXA, 55, 56, "Brassbuckle",
        "Everything that comes into Everlook gets counted, taxed and stamped, and lately somebody's been bringing in "
        "Winterfall firewater without the stamp. Firewater I could live with. This stuff is black at the bottom of "
        "the jug, and the three goblins who drank it are in Dr. Mercier's clinic with their eyes gone dark. The "
        "Winterfall Runners carry it in jugs on their belts, and they've been trading it to somebody at the west gate. "
        "Take the jugs off the runners before any more of it reaches my town.",
        [fetch("wsq_tainted_firewater", 6, "Jugs of Tainted Firewater from Winterfall Runners in Winterspring West")],
        "Don't drink any, obviously. Don't even open the jugs. I've seen what's in them move.",
        "Every jug's stamped seized and locked in my office. Dr. Mercier will want a look at one.\n\nThe goblins who "
        "drank it are going to recover, she thinks. The next ones might not have.",
        zone=WW))
    A(Q("wq_screechers_on_the_pass", "Screechers on the Pass", NIXA, 56, 56, "Customs",
        "The goods that come over the Moonglade Pass are supposed to come through my gate. Lately half the parcels "
        "arrive with holes in them, and the druids at Nighthaven swear they sent them full. It's the Winterspring "
        "Screechers, the big owls up in the pass. They dive on the mules and tear open anything that smells of food or "
        "shines. My ledgers don't balance, and that's the one thing in this town I won't allow. Go up to the Moonglade "
        "Pass in the north-west and clear the screechers off it.",
        [k("Winterspring Screecher", 8, WW)],
        "Keep your head down when you hear them. They'll dive from above, and they always go for the eyes.",
        "The next three mules came through with their parcels whole. My ledgers are balancing again.\n\nI'll "
        "stamp your papers myself, which is something I don't do for just anybody.",
        zone=WW))
    A(Q("wq_the_lake_course", "The Lake Course", DAZZLE, 55, 55, "Quickspark",
        "Sled racing on the ice is the fastest sport in Kalimdor, and only half as dangerous as it looks. I've decided "
        "the next big race goes round Lake Kel'Theril, because the ice there's the best in Winterspring. The problem is "
        "that my last sled went through the ice, and I'd rather the next one didn't. Before I start selling tickets, "
        "somebody needs to walk the course. Go and check the ice at the western shore, the stair below the ruins and "
        "the eastern shore.",
        [explore(KEL_SHORE, "Check the ice on the western shore of Lake Kel'Theril", WW),
         explore(KEL_RUINS_S, "Check the ice below the stair of the Ruins of Kel'Theril", WW),
         explore(KEL_EAST, "Check the ice on the eastern shore of Lake Kel'Theril", WW)],
        "If you hear a crack, run. If you hear another one after it, you're already late, so run faster.",
        "Thick ice all the way round? That's the best news I've had all winter.\n\nThe ghosts walking across it are "
        "a problem, but I'm told the night-elves are sorting that out. I'll call it atmosphere on the posters.",
        zone=WW))
    A(Q("wq_elk_on_the_course", "Elk on the Course", DAZZLE, 56, 56, "Racer's",
        "The course round Lake Kel'Theril is perfect, except for the Boreal Bull Elk. They stand in the middle of the "
        "racing line like they own it, and when a sled comes past they charge it. I lost two sleds and a very good "
        "driver to elk last week. He's fine, but he says he won't race again until the elk are gone. Go out to the "
        "snowfields round the lake and teach the bull elk to stay off my course.",
        [k("Boreal Bull Elk", 8, WW)],
        "They're bigger than they look from a sled, and they look pretty big from a sled. Go in from the side.",
        "Not a single elk on the course this morning. My driver's agreed to come back.\n\nI'm calling the race the "
        "Everlook Thousand. It's not a thousand of anything, but it sounds good on a poster.",
        zone=WW, requires_quests=["wq_the_lake_course"]))
    A(Q("wq_chimaera_on_the_menu", "Chimaera on the Menu", FIZZWICK, 55, 56, "Fizzwick's",
        "A warm bed and a hot meal are what keep people coming back to my inn, and I'm running out of hot meals. The "
        "supply carts from the tunnel are always late, and the menu's down to porridge and something I'm calling "
        "stew. A trapper told me chimaera flank tastes like goat, and I've decided to believe him. The Frostfire "
        "Chimaeras live in the hot springs south of the lake, and they come pre-steamed. Bring me some of the flank "
        "and I'll put it on the board.",
        [fetch("wsq_chimaera_flank", 6, "Chimaera Flank from Frostfire Chimaeras at Frostfire Hot Springs")],
        "Take the flank from the side without the venom gland. I'm not sure which side that is, so be careful.",
        "It does taste like goat. Mostly goat, anyway, with a little something extra at the end.\n\nIt's going on the "
        "board tonight as Frostfire Special. Your first plate is on the house.",
        zone=WW))
    A(Q("wq_highborne_scrap", "Highborne Scrap", KRANK, 55, 56, "Scrapmonger",
        "There's money in the snow if you know where to dig, and the best digging in Winterspring is the Ruins of "
        "Kel'Theril. The Kel'Theril Ward-Constructs walking round those ruins are made of old elven metal, and the "
        "engineers in the Works will pay anything for it. It's lighter than steel and it doesn't rust, and nobody "
        "alive knows how to make it. My grandfather would've sold his own teeth for a single plate. Bring me "
        "ward-plates from the constructs in the ruins.",
        [fetch("wsq_highborne_relic", 6, "Highborne Ward-Plates from Kel'Theril Ward-Constructs")],
        "The night-elves at Starfall won't like it, so don't mention me. They think the ruins are sacred, and I "
        "think they're profitable.",
        "Look at the shine on that. Ten thousand years in the snow and not a spot of rust.\n\nThe engineers will be "
        "fighting over these by supper. I'll make sure you get your cut before they start.",
        zone=WW))
    A(Q("wq_dreamfoil_in_the_snow", "Dreamfoil in the Snow", MIZZY, 55, 56, "Vialtwist",
        "Winterspring grows things that don't grow anywhere else, and dreamfoil is the one I can't get enough of. It "
        "grows wild out in the west, under the spruce and along the creeks, and it makes the best cold remedy in "
        "Kalimdor. Dr. Mercier wants a crate of it for her clinic, and I want a crate of it for me. My last batch "
        "turned me blue for a week, and I need to work out why. Gather dreamfoil for me out in Winterspring.",
        [gather("herb_dreamfoil", 8, "Dreamfoil gathered in Winterspring")],
        "Pick the leaves, not the roots. The roots are where the interesting side effects live, and I've had enough of those.",
        "Lovely, fresh and a little frozen, which is exactly how I like them.\n\nHalf goes to the clinic and half goes "
        "into my next experiment. If I turn blue again, I'll know who to blame.",
        zone=WW))
    A(Q("wq_ghosts_on_the_toll_road", "Ghosts on the Toll Road", SPROKKIT, 55, 56, "Sprokkit's",
        "The west gate's the road to the tunnel and the Timbermaw, and everything that comes along it pays a toll. "
        "Lately the Lingering Highborne have been walking up the road from the lake at night, right through my gate, "
        "and they never pay. My captain says I should've stopped them. You try stopping something that walks through "
        "the bars. Go out to the lake and put the lingering Highborne to rest before they make me look bad again.",
        [k("Lingering Highborne", 8, WW)],
        "They don't hit hard, but they're cold enough to freeze your fingers to your sword. You'll want gloves on.",
        "No ghosts at the gate last night, and the captain says I'm doing a good job.\n\nI didn't tell him it was "
        "you. I'm sure you understand.",
        zone=WW))
    A(Q("wq_the_toll_notice", "The Toll Notice", SPROKKIT, 55, 55, "Tollgate",
        "The Mayor's raised the toll on the west road again, and somebody has to tell the Timbermaw at the post. That "
        "somebody's supposed to be me, but Ruuk looked at me the last time like I was something he'd stepped in. "
        "Furbolgs don't pay tolls, they say, because the road was theirs before the town was. They've got a point, "
        "and I don't want to argue it with a bear the size of a door. Take the notice to Ruuk Frostpaw at Timbermaw "
        "Post, by the tunnel.",
        [deliver("wsq_toll_notice", "Bring the Mayor's toll notice to Ruuk Frostpaw at Timbermaw Post")],
        "Hand it over and walk away fast. I've never seen him read one before throwing it in the fire.",
        "Another toll notice. I'll read it later.\n\nI've read it. It's in the fire now, and you can tell the goblin "
        "at the gate that the Timbermaw will keep walking the road their grandmothers walked, toll or no toll.",
        zone=WW, turn_in_npc_id=RUUK,
        grant_items=carry("wsq_toll_notice", "The Mayor's Toll Notice", "A stiff printed notice with the Mayor's seal, "
                          "announcing a new toll on the west road. The print is very small at the bottom.")))
