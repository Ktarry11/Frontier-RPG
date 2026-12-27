"""Up country: from Stranglethorn to Deadwind, levels thirty-three to fifty-seven. The eighteenth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. People who had a job to do, and did it, and have noticed since that they were also doing something else.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PLAIN = ("up_elm_word", "up_tozzik_entry", "up_maja_lunch", "up_gunnar_bath")          # who don't shorten things: Elm, the Marshal, and two who learned it as a second language
PRE, FILE, HEAD = "up_", "climb_upcountry", "UP COUNTRY"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def kill(name, count, zone):
    return {"type": "kill", "target": name, "count": count, "zone": zone}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "dry_boot": ("Boot, Nearly Dry", "It's been stuffed with leaves by somebody who meant to come back for it.", ["Zul'Marosh Stonehand", "Rootgrubber Boar"]),
    "race_flag": ("Course Marker Flag", "It's got a number on it, and a tire mark.", ["Dustwheel Scrapper", "Dustwheel Wheelman"]),
    "wax_window": ("Little Wax Shutter", "It's from an upstairs window. There's a thumbprint in it.", ["Tallow Slug", "Runoff"]),
    "ram_bell": ("Bell Off a Strayed Ram", "Each one's got a different note, so that you'll know who's coming.", ["Strayed Ram", "Listening Hound"]),
    "sap_tap": ("Bloodsail Sap Tap", "It's got a cork in it, and the cork's got teeth marks.", ["Bloodsail Sap-Tapper", "Bloodsail Powder Monkey"]),
    "small_storm": ("Squall in a Paper Bag", "It's cross, but it's only a little one.", ["Unfiled Squall", "Rumble"]),
    "cart_brass": ("Harness Brass From Nineteen Mile", "There's a horse's name on the back, and it's Duchess.", ["Cartfall Scavenger", "Sunken Drover"]),
    "bunk_token": ("Bunk Token", "It's a number, and somebody's scratched a smile next to it.", ["Gnawer Lumber-Thief", "Breakyard Salvager"]),
    "climb_ribbon": ("Climber's Ribbon", "It's been rained on for thirty years, and it's still yellow.", ["Gale-Rider Harpy", "Cloudtop Wyvern"]),
    "lens_grit": ("Pinch of Polishing Grit", "It's finer than flour, and it's worth more.", ["Ascendancy Shield Drone", "Shelf Stalker"]),
    "cusco_wedge": ("Mason's Wedge", "It's been hit eleven thousand times, always in the same place.", ["Vilebranch Headhunter", "Granite Bear"]),
    "hawk_ring": ("Letter Ring From a Hawk", "There's a scrap of paper in it, rolled up small.", ["Plaguewing Vulture", "Diseased Black Bear"]),
    "wright_mark": ("Wright's Mark", "It's a little stamp in the iron, and it means that somebody was sure.", ["Overloaded Construct", "Chain-Wind Elemental"]),
    "amber_moss": ("Moss in Amber", "It's still green. You could swear that it's leaning toward the light.", ["Moonlit Wisp", "Hollowbark Treant"]),
    "wage_slip": ("Unsigned Wage Slip", "It's for two silver and a dinner.", ["Rimfall Jackal", "Sunbleached Stalker"]),
    "lance_pin": ("Wing Pin, Bent Back Straight", "He'd thrown it away, and then he'd gone and looked for it.", ["Lancer Recruit", "Mounted Sky Lancer"]),
}

QUESTS = [
    q("sulaa_boots", "Forty Pairs", "gromgol_field_medic", "gromgol", 33, 1,
      "It's boots that I need. I've been a field medic for sixteen years, and if you want to know what wins a war in a jungle, it's boots, and dry ones. I've sent that request in every month. This month somebody upstairs signed it by mistake, and they sent me forty *left* ones.\n\n"
      "I've got forty patients who can all go hopping, or else I've got you. The stonehands up on the ruins strip every camp that they walk through, and they've got no use for a boot, since they've got no toes. They put them in rows. I've seen it through a glass. I think that they like how they look.",
      [fetch("dry_boot", 8), kill("Zul'Marosh Stairwarden", 5, "northern_stranglethorn")],
      "Rights, if you can. I'll take a left if it comes with a friend.",
      "Look at that. That's a man standing on both of his feet, and he's asked me when he can go back out. I told him never, and he laughed, and then he saw that I meant it until Thursday.\n\nI've kept one odd one for my desk. I've got a plant in it.", None, POOL="boots"),
    q("gathrok_middle", "The Middle", "hammerfall_commander", "hammerfall", 41, 3,
      "I hold the middle. I've said it so many times that my own children do the voice. 'The middle is the only part that matters.' Last week the youngest asked me what it's in the middle *of*.\n\n"
      "I walked out to the wall to think about that. On one side I've got pirates breaking up ships on my beach, and on the other I've got a dead king's army that nobody has told to go home. I've been so busy with who's crossing that I've never gone to either end of it. I'm going to walk it, coast to coast, with my boy. I want him to see an ocean without somebody throwing a hook at him.",
      [kill("Wrackline Cutter", 6, "arathi_east"), kill("Wrackline Gunner", 5, "arathi_east")],
      "He's only nine. He'll want to bring back a crab.",
      "Two days there, and two days back, and he talked for all four of them. He put his feet in, and he shouted at the waves in my voice.\n\nWe've got a crab. It's called Middle. I'm informed that it's the only one that matters.", None, POOL="middle"),
    q("ulua_sweet", "Where the Line Went", "stvc_marsh_fisher", "central_stranglethorn", 36, 1,
      "The water kept going sweet. I told you the line had moved, and I told you what I'd do, and I did it. I picked up my mother's nets, and I moved the whole set a mile and a half. She'd have had something to say.\n\n"
      "You know what's living in the old place now? It's nothing but ducks. I'm not used to it. There's ducks, and there's a sort of a pink flower, and children come out from the Bay to swim. I sit there in the evening being angry about it. The crocolisks have come up after the children, though, and I'm not so angry as that. Do that for me, and take the snakes as well.",
      [kill("Snapjaw Crocolisk", 6, "central_stranglethorn"), kill("Greenwater Adder", 6, "central_stranglethorn")],
      "If a duck looks at you, look back. It's the only thing they respect.",
      "They're back in there now, listen to the noise.\n\nMy mother moved these nets twice herself, you know. My aunt told me that last night. She never said. All those years she let me think it was the water that was wrong, and she'd stood right here with wet feet and a face like mine.", None, POOL="ducks"),
    q("tozzik_entry", "One Entry", "sw_race_marshal", "saltwheel", 39, 1,
      "I HAVE AN ENTRY.\n\nI beg your pardon. I had not spoken in that voice for three years, and I find that it was still loaded. There is one name on the sheet for the Saltwheel Open. It is a girl of nineteen with a machine made out of a bath.\n\n"
      "It is not enough for a race. One entry makes a girl going for a drive. But the rules say that the course has to be flagged, and scrutineered, and closed to wildlife, and I have been *longing* to be difficult about those rules. The scrappers have pulled up my markers to patch their trousers. I want every flag back on its post, and I want nothing on that pan with more legs than a goblin.",
      [fetch("race_flag", 9), kill("Crustback Scorpid", 5, "shimmering_flats")],
      "I shall be standing by the gantry with a watch, looking disappointed. It's how she'll know it's real.",
      "She finished the course. The bath came off at the second bend and she did the last mile on what was underneath it, and I am not going to tell you the time, because it is not a good time.\n\nThere are eleven names on the sheet for next year. One of them is Nazzik's. He wrote it very small.", None, POOL="oneentry"),
    q("corwen_kite", "Four Hundred Paces", "wr_ballista_master", "wardenrise", 41, 1,
      "I'll tell you what I miss. I miss kites. Before I had a ballista I had a string and some paper, and I used to stand on my mother's roof and feel the wind come down it into my hand. That's all this is. It's a kite that you don't get back.\n\n"
      "My crews are young. They can hit a war-bird, and they can't tell me which way the wind'll be in a minute's time. So I'm going to have them make kites. There, I've said it. The Commander thinks that it's a new kind of rangefinder. I need one clear afternoon with nothing in the sky that eats paper.",
      [kill("Yard Kite", 6, "veyrward_march"), kill("Bastion Stoop-Hawk", 6, "veyrward_march")],
      "Yes, I know that the birds are called kites as well. I've heard it from every one of them.",
      "Eighteen of them, all up at once, over the wall. You could see men on the Veyr side putting down their bows to look.\n\nThen one went up over there. It was a red one, and it was better than ours. Nobody fired a thing until it got dark, and then we all wound in.", None, POOL="kites"),
    q("luma_nod", "Nodding", "tal_watch", "tallows", 40, 1,
      "I've gone back up on the roof of an evening. I didn't, for a while. You'd look along the street and it'd be like a mouth with teeth out. Then after what you did, a few of them lit again, and one night I saw somebody stop, and bob, and somebody bobbed back.\n\n"
      "I counted sixty-two nods last night. It used to be hundreds. I think that some of them would come back to their windows if they'd got a window. The runoff's carried off all of the shutters, and nobody likes to sit there in a hole. If I had the little shutters, I'd put them up myself. I'm up there anyway.",
      [fetch("wax_window", 8), kill("Singed Moth", 5, "tallows")],
      "Keep them out of the sun. I know that there isn't one. It's only a thing that you say.",
      "I did the last of them at suppertime, and I climbed up, and I waited.\n\nIt started at the far end. It came all the way along, one after another, bob, bob, bob, and then it got to our house, and it was my turn. I'd never been in it before. I'd only ever watched.", None, POOL="nods"),
    q("yusuf_painting", "A Painting for the White Fold", "hsh_painter", "white_fold", 43, 2,
      "I've been lying to them, very badly, for a year. They ask me what the evening's like. I say that it's got a sort of a sound. Last week an old woman patted my hand and she said, 'You needn't, dear. We know that you've got something that we haven't. Is it nice?'\n\n"
      "I was a painter. I didn't know how to answer her, so I'm going to make one that they can have. I'm doing the evening in bells. The low ones are the hill. The little ones are, well, they're me, I suppose. Every ram's got its own note, and the ones that strayed are still wearing theirs. If I hang forty of them just so, along the wall, then the wind will do the rest.",
      [fetch("ram_bell", 8), kill("Pale Mole", 5, "white_fold")],
      "Muffle them with your hand on the way back. I'd like it to be a surprise.",
      "The wind got up at about seven. They all came out, and they stood along the wall with their faces up, and nobody spoke.\n\nThe old woman said, 'Is that the hill?' I said yes. She said, 'It's *enormous*.' I've had a picture in a gallery in Izmir, and I want you to know that it was nothing at all like this.", None, POOL="evening"),
    q("kalisa_cousin", "The Worst Kind", "rw_hunter", "rootwater_isle", 44, 2,
      "A family fight is the worst kind. I said that to you once. I didn't say that it was my family.\n\n"
      "My cousin Jaz is still down there with the Bloodscalp. We learned to throw on the same tree. Yesterday a spear came over the wall and it stuck in my door, and it had our mark on it, the one we made up when we were seven. It means 'come and play'. Under it he'd cut a time, and a place. It might be a trap. I'm going, and I'm going by myself, and I'm not taking a spear. All I'm asking is that there's nobody else on that path who's got a different idea.",
      [kill("Bloodscalp Berserker", 6, "rootwater_isle"), kill("Bloodscalp Axe-Thrower", 5, "rootwater_isle")],
      "If you see a big one with a scar on his lip, I gave him that. It was over a mango.",
      "He'd brought the mango.\n\nWe sat there on that root till it was dark and we didn't fix anything. He thinks that I'm a traitor, and I think he's a fool. But he's got a daughter, and she throws left-handed like me, and he'd like her to have somebody to show her how it's done.", None, POOL="mango", requires_quests=["rwq_the_bloodscalp_climb"]),
    q("aroha_kauri", "The View", "lb_transplant", "mossroof", 45, 1,
      "I came up for the view, eh, and I've been stuck on the third branch for two years. There's always something! There's bark samples, and there's a rope, and somebody's cousin's got their foot caught.\n\n"
      "Ozzu's coming with me. Did he tell you? He's terrified, bless him. We've got it all planned out, except that there's a python who sleeps on the exact limb that we want, she's as long as a bus, and the howlers have worked out that if they shake the branch, then things fall off it. Things like Ozzu. I'm not leaving it another year. I had a mate at home who was always going to do the big one next summer.",
      [kill("Bough Python", 6, "lower_boughs"), kill("Canopy Howler", 6, "lower_boughs")],
      "Look after your fingers. You only get the ten.",
      "I cried, if you want to know. I got up there and I had a whole speech. It's just that you can see the curve of it.\n\nMy mate's name was Dean. I'd brought his chalk bag up with me. I hung it on a twig at the very top, and Ozzu held on to my belt, with his eyes shut, and he said something in Troll. He won't tell me what.", None, POOL="deanbag", requires_quests=["lbq_bark_samples"]),
    q("pim_other", "Something Else to Say", "slk_clerk", "thunderhead", 46, 1,
      "Good morning, and it's going to rain at eleven! I can just say that now. I said it to the milkman. He told me to mind my own business. It was *wonderful*.\n\n"
      "I've been put in charge of the filing. When it was only ever Fine, they stuffed everything else in the cellar, there's twenty years of weather down there in paper bags, and nobody'd labeled it. It's been getting out. I found a small tornado in the biscuits. They don't mean any harm, they only want to have *happened*. If you could catch me a few, I've drawn up a timetable, and everybody's going to get a turn.",
      [fetch("small_storm", 8), kill("Hail, by the Sack", 5, "thunderhead")],
      "Hold the bag by the top. And if it hums, put it down and walk away.",
      "That's everything up to Michaelmas. There's a gale who's been waiting since before I was born, I've given her a whole Saturday.\n\nThe Director came down to look. She stood in front of the timetable with her umbrella. Then she wrote herself in, at the bottom, in pencil. It says, 'Drizzle, if there's room.'", None, POOL="timetable"),
    q("odd_team", "Left and Right", "ab_teamster", "fourth_peg", 47, 1,
      "I went down. You'd cleared the way, and I went down there with a lamp, and I found the second cart, and I found the lead pair. I did what needed doing. It took me four days, on my own, and I didn't want help.\n\n"
      "Their names were Duchess and Bo. I've been driving a new team since the spring and I've not named them. I call them Left and Right. They're good animals. It isn't fair on them. I'd made up my mind to give them the old brasses, the ones off the harness, so there'd be something handed on. But the things that live in that hole had been at the harness before me.",
      [fetch("cart_brass", 7), kill("Pit Shrike", 6, "abyssal_sands")],
      "You'll know Duchess's. She wore through the edge of it, tossing her head.",
      "I put them on this morning. They stood very still for it.\n\nThe left one tossed her head. I'd never seen her do that. So she's Duchess's Girl, for now, until she tells me what she'd like. The other one's Bo. He's nothing like Bo. He bit me.", None, POOL="brasses"),
    q("brann_added", "The Other End of the List", "moj_brann", "camp_mojache", 46, 1,
      "I keep the list. It's a hard thing to keep. You write a name down, and you wait, and mostly in the end you draw a line through it. I've worn out two pens on lines.\n\n"
      "There was a baby born in the west tents last night, and the father came and stood in front of my table, and he asked if I'd put her on it. I said that it isn't that kind of list. He said, 'She walked in. She did it her own way, but she's here now.' I didn't have an answer to that. So there's a new page. There's going to be a naming, with the whole camp, and the Woodpaw can smell a feast from the other side of the hills.",
      [kill("Woodpaw Brute", 6, "high_wilderness"), kill("Woodpaw Reaver", 6, "high_wilderness")],
      "I've sharpened the pencil. I used a pen for the others, and I thought that she ought to have something different.",
      "'Halona Tallgrass came from here, and she's looking for nobody.' That's how it reads.\n\nIt's the same name as mine. I'm the grandfather. I didn't say, did I? I thought that I'd get the words out better if I didn't.", None, POOL="halona"),
    q("maja_lunch", "Out for Lunch", "lsk_caver", "low_sky", 45, 2,
      "We were nine, and we went in on the Saturday, and we were going to be out for lunch. I still have the sandwich. I don't know why I tell you this.\n\n"
      "I've put eleven hundred names on that list, for other people. I've never put down my own nine. When I went to write it, I saw that I was writing it as if they were lost, and we're not. We know exactly where we are, we're four kilometres down with a very good map. So the other eight and I have talked, and we'd like to stop looking for the way up. We'd like to look at the *cave*. There's a whole gallery past the blackwater that nobody has ever been in.",
      [kill("Blackwater Clinger", 6, "low_sky"), kill("Dripstone Walker", 6, "low_sky")],
      "Three lights, always three. And tell somebody when you'll be back.",
      "It's two hundred metres high, and it's white. We turned off our lamps in the middle and nobody breathed. Then Matjaz sneezed, and it went round and round for nearly a minute.\n\nYou get to name it, if you're first. We've called it Lunch.", None, POOL="lunch"),
    q("rosalind_bunk", "Six Hundred and One", "rb_bunkmother", "ribhold", 44, 1,
      "I know who sleeps in every one of those bunks. What I've never told a soul is that I don't sleep in one. I've got a chair. I tell them that I'm doing the books.\n\n"
      "I started it the winter of the drains, when there was somebody who didn't come back to number two hundred and twelve. I thought that I'd wait up. I've waited up ever since. Now the crews have got wind of it, and they've built me a bunk, with a curtain. They want me to pull a token off the hook like anybody else. The trouble's that there aren't any left, the lumber thieves go through the pockets of every coat that's hung up.",
      [fetch("bunk_token", 7), kill("Runaway Log-Hauler", 4, "drydock_reach")],
      "I'll need my own back as well. It's two hundred and twelve. I'd like that one, if it's all the same.",
      "I slept until *noon*. Six hundred people went past that curtain in their socks.\n\nThey'd left a chair by the door, and there was one of them sitting up in it, with the books in his lap. They're doing it in shifts. He'd got all the sums wrong.", None, POOL="bunk212"),
    q("kindal_answer", "They Don't Answer When I Speak", "fm_kindal", "feathermoon_stronghold", 47, 1,
      "There's a man who lives under those trees, and he plants a dozen every day, and he's got a bad knee. I've watched him for a season. I speak to the old ones there, in the right words, as I was taught, and they don't answer me.\n\n"
      "Yesterday I heard him do it. He patted one on the trunk and he said, 'Morning, big fella.' And it *creaked*. I've been a druid's daughter for four hundred years, and I've been speaking to them in the wrong language. I want to go and stand there until I've learned it. It would be easier without a chimaera circling, and there are ogres who've begun to use the place as a shortcut.",
      [kill("Dread Chimaera", 4, "forgotten_coast"), kill("Isildien Brute", 6, "forgotten_coast")],
      "What does 'fella' mean? No, don't tell me. I'd like to ask it.",
      "I said, 'Good morning, big fellow.' There was nothing. I tried it again without the 'good', and I put my hand flat.\n\nIt dropped a great deal of water down my neck. Walt says that's a yes. He says that they're like that with people they've taken to.", None, POOL="bigfella"),
    q("razgul_quiet", "A Hunter With Nothing to Hunt", "mb_huntmaster", "heartwatch", 47, 2,
      "Vyssa's hollow has stayed quiet. I go and sit outside it. I'm the Huntmaster, and there's a good forty hunters who look at me every morning to be told what they're for.\n\n"
      "I sent them out to count owls. I couldn't think of anything else. They came back, and they'd counted a hundred and nine, and one of them had found a nest with two eggs in it, the first that we've had since the rot. They haven't stopped talking about it. So we're the Owl Watch now, until further notice. The drones have started tidying the nests off the boughs, they think that it's litter, and there's a skink that fancies an egg. That we *can* do something about.",
      [kill("Scuttling Gear-Drone", 6, "middle_boughs"), kill("Terrace Skink", 6, "middle_boughs")],
      "Go up quietly. She's sitting, and she's got a look on her like my mother.",
      "Both of them hatched! There were forty of the best hunters on the whole tree lying on a branch on their bellies, holding their breath, and a thing the size of a plum put its head up and shouted at us.\n\nIt's got Vyssa's temper. I've told it so.", None, POOL="owlwatch"),
    q("muzzi_third", "One More Climb", "ub_old_climber", "highrest", 48, 1,
      "Three of us went up. Ruk'tan turned back, and he's a chief now. Zel'ji went on, and you heard her, ringing up there with the rest. I stopped on the ledge. I've told people that it was my knees. My knees were *fine*.\n\n"
      "I was twenty-two and I looked at the next hold, and I thought, no, and that's all that it was. I've been sitting under that hold for fifty years. We'd each got a yellow ribbon, for tying on where you'd got to, and mine blew off my wrist while I was standing there. If I had it, then I'd go back up, only to the ledge, and I'd tie it on. It isn't very high. It's as high as I got.",
      [fetch("climb_ribbon", 6), kill("Gale Windcaller", 5, "upper_boughs")],
      "Any of them would do. They're all somebody's.",
      "I tied it on. Then I looked at the next hold.\n\nIt's just a knob of bark. It's got a good lip to it. I'm seventy-two years old, and I put my hand up, and I thought, well, there's the rope. I went up *four*. Ruk'tan had to come and get me. He was laughing so hard that he could hardly hold on.", None, POOL="yellowribbon"),
    q("talmae_reply", "Toward the Tree", "ub_skywatcher", "highrest", 48, 3,
      "They were sailing toward the tree, and not past it. I've read that log until it came apart. I can read nearly all of it now, and I want to tell you how it ends, because I'm the only one who knows.\n\n"
      "It's not orders. The last page is a list, in the captain's hand, and it's names for a child. There are nine. Seven have been crossed out. They'd seen the tree from a week off, and they thought that it'd be a fine place to have a baby. I can't stop thinking about the two that she'd left. The guardians on that deck are still guarding an empty cradle. I'd like it brought to an end, kindly, and then I'd like to take the cradle down.",
      [kill("Skiff Sentinel", 6, "upper_boughs"), boss("The Skiff Warden", "upper_boughs")],
      "Say that the watch is over. I've worked out how it's pronounced.",
      "It's in my sister's house. She's due in the spring. We've sanded it, and it's a lovely thing, it's shaped like a boat.\n\nShe asked me what I'd call a girl, and I told her. I said that I'd heard it somewhere. She's crossed out everything else.", None, POOL="cradle"),
    q("tahu_yeti", "What the Yeti Was Carrying", "fe_watch_tahu", "twin_colossals", 48, 1,
      "I'm a runner. I'm good at it. I see a thing, and I run and I tell somebody. I've never been told to go back afterward and find out what it was.\n\n"
      "There was a yeti on the ridge at dawn, a mother, and she was carrying something in front of her, very carefully, with both hands. I ran for it. I was halfway to Mojache before I thought that it'd been *snow*. She'd got a big double handful of it, off the top, and she was bringing it down to somewhere warm. I went back. There's a little one in the rocks with a fever. The raiders are coming up that way at noon, and she won't leave him.",
      [kill("Ravenwind Raider", 6, "twin_colossals"), kill("Ravenwind Sea Witch", 5, "twin_colossals")],
      "Don't go near the rocks. I'll be watching her, and she'll be watching me.",
      "It broke in the night. I heard him start to complain, and it was the best noise.\n\nShe walked right past me in the morning with him on her hip. She'd still got a bit of the snow. She put it down on my foot. I don't know who I'm supposed to run and tell about that, so I've told you.", None, POOL="snowhands"),
    q("coryn_window", "A Coin on the Ground", "lw_lensmaster", "lenswatch", 49, 1,
      "On a clear day I can see a coin on the ground. I told you that, and I was showing off. I'll tell you what I look at, when there's nobody here. There's a yard behind the tannery in Orgrimmar, and an old orc sits in it, and he feeds a one-eyed dog under the table when he thinks that his wife's not looking. His wife's always looking.\n\n"
      "I haven't been able to find them for a month. It's not them, it's the lens. It's got a bloom on it, and the grit that I'd polish it with went down with the drones. I expect that they're quite all right. I'd be obliged if you'd hurry.",
      [fetch("lens_grit", 8), kill("Gilded Moth", 5, "sunward_crown")],
      "You might not mention this to the council. I'm meant to be watching the harbor.",
      "There's the yard, and there's the table. There's a second chair, I don't know what that's for. She's sitting down with him. She's got a plate, and she's cutting it up small.\n\nThe dog's on *her* side of the table. Look at his face. He can't believe it either.", None, POOL="onecoin"),
    q("wilfredo_wall", "Twelve Hundred Masons", "hin_mason", "hinterlands_east", 51, 1,
      "They came down off that stair, you remember, each one with his own stone. I thought that they'd go. Where I come from, when you finish, you go home and you drink. They're sitting in my yard. There's twelve hundred of them, and they're all looking at me.\n\n"
      "They want to build something. I said, 'What?' and the one at the front, he shrugged, like my uncle does. So we're going to do a wall. It isn't to keep anybody out! It's a wall for sitting on. It'll go all the way along the cliff, where the sun comes in the evening. They've got the stones and I've got the string, and what we haven't got is wedges, because the Vilebranch have been knocking them into each other.",
      [fetch("cusco_wedge", 8), kill("Cliff Gryphon", 5, "hinterlands_east")],
      "I don't want mortar. If I see any mortar, I'm going to cry.",
      "Four hundred meters, and you can't get a knife in it. I tried to! They were all watching me try, and when it wouldn't go, they banged their hammers.\n\nThey sat down on it, the whole twelve hundred. The sun went in. When I looked again there was nobody there, but it was still warm, all the way along.", None, POOL="sittingwall"),
    q("lorne_spill", "What It Grew", "ce_spill_tender", "celestial_expanse", 51, 2,
      "The masons came down from the city at last. They've brought the stone, and they've brought the order, and I'm to have the Fourth Aqueduct shut by the end of the week. It's Aurelion's water. I've said it myself, a hundred times.\n\n"
      "It's been spilling for nine years, though. I walked down to where it goes, for the first time, and there's a *meadow*. There's cloudfleece lambs, and there's a sort of a reed that I've never seen, and a family has moved in, and they'd got washing out. I've asked the masons if they could do me a smaller hole. They're arguing about it now. While they're about it, I'd like nothing to happen to that meadow that'd settle it for them.",
      [kill("Gale Hawk", 6, "celestial_expanse"), kill("Ringwind Wyrm", 4, "celestial_expanse")],
      "I'm not disobeying anybody. I'm asking for a second opinion.",
      "One bucket in ten. That's what they've left me, it's a neat little notch, and the foreman carved a leaf on it.\n\nI've written it up as 'permitted seepage'. The lady with the washing gave me a cheese. I'm told that I'm to be the godfather of a lamb.", None, POOL="seepage"),
    q("pagewright_shell", "Somebody Must Have Lived on It", "oh_loremaster", "onyxhollow", 53, 1,
      "The Thane asked me what use it is. It's a fair question! There was a sea, and there were people, and they drilled holes in shells, and it was a very long time ago. I'd got as far as the marker stones and I couldn't think of an answer for him, so I said that I'd look into it.\n\n"
      "Then I found the big one. It's right at the edge of the Strand, up on its side, and it isn't a marker. There's a row of handprints along the bottom, about so high. They're *children's* hands. Somebody stood them all in a line and did their hands. We do that. We do that here, on the wall by the school, every autumn. I want to bring him down to see it, and he's not as young as he was, so I'd like a quiet walk.",
      [kill("Strand Bat", 6, "black_strand"), kill("Lantern Sporeling", 6, "black_strand")],
      "He'll say that he's busy. He always says that, and he always comes.",
      "He didn't speak for the whole of the walk back. He'd put his own hand on the end one, and it was ever so small under his.\n\nI've had a note from him this morning. It says, 'I see what use it is.' He's increased my candle allowance.", None, POOL="handprints"),
    q("anders_pigeon", "A Letter Nobody Sent", "wpl_pf_bat_keeper", "bulwark", 53, 1,
      "One of the hawks came in with a letter that I hadn't sent her out for. It had no name on it. It said, 'The weather here is good. How is yours?'\n\n"
      "I thought that it was a joke, but I wrote back. I put, 'Raining.' That was in October, and we've gone on with it. I know that they've got a cat. I know that they don't care for turnips. I've got no idea who they are, or what side they're on, and I haven't asked, because I believe that we'd both have to stop. Now there's three of my birds overdue. The vultures up over Sorrow Hill go for the ring on their leg.",
      [fetch("hawk_ring", 6), kill("Plague-Ridden Wolf", 5, "western_plaguelands_south")],
      "You're not to read them. All right, you may read the one about the cat.",
      "There were four in there from the same hand. They'd been worried! 'You haven't written. I hope that it's only the weather.'\n\nI've told them that it was vultures. I asked my father once why he kept pigeons when we had a telephone, and he said, 'You can't hold a telephone in your hands and feel its heart going.' I was eleven. I thought that he was being difficult.", None, POOL="weatherletter"),
    q("oona_salmon", "Give It a Week", "wpln_pf_angler", "pale_watch", 55, 1,
      "I said that the fish'd come back in a week, and it took them a year and a bit, but I'd never let on to the river that I was worried. There's a salmon under the far bank. I've seen the shoulder on her.\n\n"
      "I'm not going to catch her. I am *not*. She's come up all that way through God knows what, to have her family where her mother did, and I've stood in this water swearing at it for three years, and I'd sooner put down my rod. But there's sludge coming off the top fields again, it's only a trickle, and there's ghouls that wade in after anything that shines. She needs four clear days. I've got a chair, and I've got a stick.",
      [kill("Cauldron Sludge", 6, "western_plaguelands_north"), kill("Withering Ghoul", 6, "western_plaguelands_north")],
      "If the Captain's asking after supper, it's beans.",
      "She's done it. There's a patch of gravel there about the size of a door, and she's gone round it so many times that it's shining.\n\nBeans again tonight, and beans on Friday, and there's not one of them has complained. Lena came down in her good boots and stood on the bank. She asked if she could hold the stick.", None, POOL="salmon"),
    q("elm_word", "A Word From Elm", "es_treant_warden", "emerald_sanctuary", 53, 2,
      "I stand on the line. I do not say much. This morning I said something. It surprised everybody.\n\n"
      "There is an acorn by my left foot. It has been there for a season. I did not mention it. Last night it opened. I am a warden, and there is a line, and it is on the line. In front of it there are wolves that are not well. Behind it there is a camp, with boots. I cannot bend down. I said, 'Mind the acorn.' The Sentinels talked about it for four hours.",
      [kill("Blighted Wolf", 6, "south_felwood"), kill("Moss-Tusk Boar", 6, "south_felwood")],
      "You may talk to it. I have run out.",
      "It is as tall as a cup. They have put a small fence round it. It is a good fence.\n\nThey have moved the line. It goes round, now. I have been asked if I would like to say anything about that. I said, 'Thank you.' That is three things in one year.", None, POOL="acorn"),
    q("hollis_name", "Naming a Link", "af_chainwright", "keelstone", 54, 1,
      "Every link in the First Anchor has got a name, and it's got a wright. I've been at this for twenty years, and I've mended, and I've patched, and I've never forged a new one. It's not been needed. You can't go adding a link to a chain that's been finished for a thousand years.\n\n"
      "Well, it's three degrees better than it was, and the House of Measures says that the Third wants lengthening by one. It's just the one link! I've got the iron, and I've got the fire. The custom is that you put your own stamp in beside the stamps of the wrights that you learned from, and I learned from all of them, by taking their work apart. I'd like to have as many as you can find.",
      [fetch("wright_mark", 8), kill("Ascendancy Engineer", 5, "anchorfields")],
      "I'll do mine last. I've not got one. I'll have to think of something.",
      "It's in now. Did you feel that? The floor sort of *sat down*.\n\nI've stamped it with a little bird. I don't know why. And I had to give it a name, and everybody was looking at me, and they've all got names like Endurance. So it's called Tuesday, and it'll hold.", None, POOL="tuesday"),
    q("williden_montana", "The Bottom of the Garden", "rfg_williden", "marshals_refuge", 54, 2,
      "I've got a piece of somebody's Montana at the bottom of my garden. It's about the size of a barn. It's got a fence post on it, and a bit of a road, and it's always September there. I go and stand in it when the council's meeting.\n\n"
      "Last week I found a letter box. It'd been there all along, under the brambles, and there was a letter in it. It's from a Mrs. Dahl, to whoever's got her bottom field. She'd put, 'If you're reading this then I suppose it went somewhere. Please could you see to the apple tree, it wants pruning in the fall.' It's always fall! I've got the ladder. There are lashers in the branches, and something with a crest keeps lying down on the ladder.",
      [kill("Bloodpetal Lasher", 6, "lakkari_basin"), kill("Marsh Slitherer", 5, "lakkari_basin")],
      "I've never pruned anything. I'm an explorer. I've been told that you just go in with confidence.",
      "I took off a bit too much on the left. I said that I was sorry.\n\nThere's nine apples on it. I put one in the letter box. I know that it doesn't go anywhere, I've looked, there's only the post it's nailed to. It was gone this morning. It'll have been a squirrel. I've written a note for the squirrel, just in case.", None, POOL="mrsdahl"),
    q("morn_oil", "A Flame for Somebody Alive", "cw_shrine_keeper", "cinderwharf", 56, 1,
      "I keep a flame for everybody who's still down in the city. There are two thousand and nine. My cousin says that I'm wasting oil, and then he sends me the oil.\n\n"
      "A woman came up the steps to me last night with one in her hands. She'd taken it off the terrace. I was going to say something sharp. She said, 'This one's me.' She'd walked out by the back way with her mask in a sack, and she'd come to put herself out. I've no rite for that. We stood there looking at it like a pair of fools, and then we both blew. She says that there's others who'd follow, if the road up from the sand was fit to walk.",
      [kill("Castout Cutthroat", 6, "black_strand"), kill("Hive Resinspitter", 5, "black_strand")],
      "Count your own steps as you go. It's how I taught myself not to look behind.",
      "There were eleven, by morning. They stood in a row and they each found their own, and there was a good deal of blowing, and one lad set fire to his beard.\n\nI don't pray for a smaller number. It always seemed like asking for the wrong thing. But it's a thousand, nine hundred and ninety-seven, and I've written it on the wall, so that I can see it go down.", None, POOL="blownout"),
    q("tavin_three", "The Ones Who Laughed", "ab_lancer_deserter", "dawnspear_wreck", 57, 2,
      "Half of them laughed, and three of them followed me. I've told it that way for so long. I found out last night that one of the ones who laughed had put his pin in the ditch the next morning, and he walked three miles before he turned round.\n\n"
      "It was in a letter. He's still there. He's teaching recruits to hold a lance that he doesn't want them to use. He says that there's a hedge at the Proving Grounds that's full of pins. People throw them in there at night, and then in the morning they go back on parade. If I had those, I could give them back, by hand, and I could say, 'You dropped this. The door's round the side.'",
      [fetch("lance_pin", 8), kill("Proving Construct", 5, "ascendant_bastions")],
      "Don't hurt the recruits any more than you've got to. I was one. I couldn't tie my boots.",
      "I went in over the wall with a sack, and I went from bed to bed. I'd thought that they'd shout.\n\nThere's twenty-six of them asleep in the hold. He's here, the one who turned round. He didn't say anything, he only held out his hand for his pin, and I saw that he'd kept the *backing* of it. He'd had it in his pocket this whole time.", None, POOL="turnedround"),
    q("gunnar_bath", "The Bath House", "tp_driller", "thorium_point", 51, 1,
      "We capped it. It's a beautiful cap, and I'm very proud of it, and I've gone and frozen everybody. I hadn't thought. It was that well that was coming up through the bath house floor. There's forty dwarves up there sitting round an empty tub in their towels, looking at me.\n\n"
      "At home, when I was small, everybody went to the pool. You'd have the bank manager, and you'd have the man who owed him money, up to their necks, with snow on their heads. It's how you ran a town. I'm going to put in a small tap. It'll be a sensible, *supervised* tap. The spiders have nested on the pipe, and there's something made of steam who believes that it's hers.",
      [kill("Searing Lava Spider", 6, "gorge_rim"), kill("Fumarole Steamwalker", 6, "gorge_rim")],
      "Bring a towel. It isn't for the work, it's for afterward.",
      "It's forty-one degrees! I have a thermometer, and I'm not ashamed.\n\nThey had the peace talks in there, did you hear? It was only about who'd got whose wheelbarrow. But they'd not spoken for six years, the two of them, and it's very hard to keep up a feud with a duck on your knee.", None, POOL="towel"),
    q("ray_window", "Which Way It's Blowing", "dw_delgado", "deadwind_west", 57, 1,
      "My grandmother kept a coffee can. She'd write down what the wind was doing, every single day, on a bit of paper, and she'd put it in the can. She did it for thirty-one years after they told her that there was nothing to worry about. I used to think that it was sad.\n\n"
      "I've got a can now. I started it the week that I got here. I write it down, which way it's blowing, and what the box says. And I'll tell you something, it's going down. It's not much. You'd never see it if you hadn't written it down every day. I need the reading from the bottom of the hollow to be sure of it, and I'm not sending one of my guys in there with those things soaking in it.",
      [kill("Sickwater Leech", 6, "deadwind_west"), kill("Dissolving Stag", 5, "deadwind_west")],
      "Get upwind before you take the reading. Always be upwind.",
      "It's gone down by half. That's half of what it was in the first week that I wrote it down.\n\nI put it in the can. I just stood there. She was right to do it, you know? It wasn't sad. She knew that somebody was going to need to be able to say, 'Here's what it was, and here's what it is.' I wish I could show her a number that goes *down*.", None, POOL="coffeecan", requires_quests=["dw_downwind"]),
    q("idris_song", "Sung In", "ce_golem_scholar", "halcyon_rest", 51, 2,
      "It was sung in. The storm inside that core, I mean. I've got half of it on my desk, and at night, when it's quiet, it hums, and I've been humming it back without noticing. My landlady's asked me to stop.\n\n"
      "It isn't a war song! I'd assumed that it would be. It goes along, and then it goes back, and then it goes along again. It's a *rocking* tune. Whoever put that storm in there was getting it off to sleep. I'd like to hear it in one that's still whole. There are guardians up at the forges that are standing, but they won't stand still for me, and the smiths' shades object to visitors.",
      [kill("Forge Guardian", 6, "celestial_expanse"), kill("Ancestral Smith", 5, "celestial_expanse")],
      "If one of them stops and tilts its head, you've got the tune right, so keep going.",
      "I sat against its foot with my ear on its shin, and I hummed, and it all went quiet inside, bit by bit, like somebody going round a house and turning down the lamps.\n\nI've been frightened of those things all my life. I've written to the other houses. I put, 'Has anybody tried asking them if they're tired?'", None, POOL="lullaby"),
    q("mazkar_turns", "The One Who's Wrong", "tl_gate_grunt", "talrendis_landing", 57, 1,
      "We take turns being the one who's right. It's Lyreth, on the other side. That's the elf. I'd never told you his name. I had Mondays, Wednesdays and Fridays.\n\n"
      "He's got leave. He's going home for a month, he's got a wife, and he told me on his last night that he'd let me be right the whole time that he's gone. I thought that I'd enjoy it. I've been right for nine days now, and it's *miserable*. There's nobody to be right at. The new one they've sent just stands there. So I'm going to bring something for when he gets back. He says that you can't get a decent stag's antler for a knife handle on his side. I said that he was wrong, and he wasn't.",
      [kill("Mere Thunderhide", 5, "west_azshara"), kill("Autumn Timber Wolf", 6, "west_azshara")],
      "If the new one asks, you're on official business. He believes anything.",
      "He came back on a Tuesday. That's his day. I gave him the knife, and he looked at it, and he said that it was very badly made.\n\nHe's right about that. I did it myself. He's had it on his belt since. He's brought me a jar of something that his wife makes, it's green, it's disgusting. I told him that it was good. That's one each.", None, POOL="tuesdays"),
    q("ganbold_eagle", "One He'd Named", "fc_herd_master", "flame_crest", 56, 1,
      "I said that I wouldn't say his name again, and I haven't. I count the remounts in the morning. I've stopped counting them at night.\n\n"
      "There's a horse come in. She's a dun, with a black stripe, she came in by herself from the west with a broken rein, and she'll not let anybody near her. She was his. I know, because I gave her to him. She was the best foal I ever bred, and he was the best rider, and I was so *pleased* with myself. I can't look at her, and I can't stop feeding her. The wolves followed her in. I'd like to go out there tonight with a halter, and stand still, and see which of us gives in first.",
      [kill("Steppe Wolf", 7, "east_steppes"), kill("Dreadmaul Warhound", 5, "east_steppes")],
      "You can't call a horse by the name that a dead man gave her. Or else you can. I haven't decided.",
      "She gave in first. It was about four in the morning. She put her head down on my shoulder, and it weighed as much as a sack of wet sand, and I said his name, after all. I said it into her neck.\n\nThen I said hers, which is Swallow. He'd named her well. I'm allowed to say that he named her well.", None, POOL="swallow"),
    q("hask_far", "The Far End", "ab_rodman", "fourth_peg", 47, 2,
      "I hold the staff. Peska's got the glass, and she looks at me through it and she reads the number, and I've been standing at the far end of things for eleven years. I like it there. I said that it sounded odd.\n\n"
      "Last Thursday she put up her hand for me to hold still, and she kept it up. She kept it up for about a quarter of an hour. I thought that there was something behind me! When I got back, I asked her what the reading was, and she'd gone red, and she said that she'd forgotten to take it. So I'm going to have to go and stand out there again. I'd like there to be nothing with claws in the way, this time, so that I can stand up straight.",
      [kill("Limestone Crawler", 6, "abyssal_sands"), kill("Glasswall Elemental", 5, "abyssal_sands")],
      "I've washed the shirt. Is that daft? It's four hundred yards. She won't be able to tell.",
      "She could tell. She said, 'That's a clean shirt,' and she'd still got her eye on the glass, and I was four hundred yards away, and she'd *shouted* it.\n\nThe whole camp heard. I've been standing at the far end for eleven years because it's where she looks.", None, POOL="cleanshirt"),
    q("marn_ninety", "Ninety People's Wages", "gv_dig_boss", "glittervein", 52, 1,
      "It's PAYING, this hole! Did you know that? We hit the good seam in the spring, and Steamwheedle has sent me a letter with the word 'delighted' in it, and I had it framed, and then I took it down again.\n\n"
      "Because I went through the books, to see where it'd gone, those eleven months. And there are ninety slips in there that I never signed. They'd *stopped putting in for it*. They could see that I was going under and they all stopped, the whole ninety, and not one of them told me. I found out from a ledger! I'm paying it back tonight, every copper, with interest, and I want the slips in my hand when I do it. The jackals had the box.",
      [fetch("wage_slip", 9), kill("Terrace Basilisk", 5, "glittervein")],
      "Two silver and a dinner, some of these say. They'd written off a dinner. I could spit.",
      "I stood on a crate and I read out every name, and I'd meant to be businesslike.\n\nOne of them put her hand up and she asked if that meant the dinner as well. So I'm cooking for ninety. I've never cooked for one. It's not my fault if it's bad! It'll be entirely my fault. Sit down and eat it.", None, POOL="ninetydinners"),
    q("yuki_label", "Nothing in the Book", "es_volunteer_botanist", "emerald_sanctuary", 54, 1,
      "I've finished the catalogue. That's four hundred and eleven plants, and every one of them's got a drawing, a number and a place. I wrote 'The End' on the last page. I don't know what came over me, you don't put 'The End' in a catalogue.\n\n"
      "Then I went out to post it, and I trod on something, and it isn't in there. It's a tiny thing. It looks like a moss, and it smells like an orange. I know what it is, because I've got one like it in amber, and mine's been dead since before there were elves. It's come *back*. I need to see the old ones next to it, as many as I can get. They're caught up in the bark of the big sleepers, and the wisps are fond of them.",
      [fetch("amber_moss", 7), kill("Ivybound Treant", 5, "south_felwood")],
      "Watch where you put your feet on the way out. I mean it, I've put down string.",
      "It's the same. It's the very same, look, down to the little teeth. It's been waiting in the ground for ten thousand years for somebody to tidy up.\n\nThat's four hundred and twelve. I know more people here than plants now, did you notice? I counted them up. I've crossed out 'The End'.", None, POOL="orangemoss"),
]

SPOTS, TOPICS, FIGHTS, BOSSES, TUNE, BOSS_TUNE = {}, {}, {}, {}, {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


#: three things each, and between the three there's something for the hitters, the casters and the healers or the tanks
def _three(lv, a, b, c):
    return (lv + 4, [a, b, c])


T, C, V, P = "of the Tiger", "of the Champion", "of the Sorcerer", "of the Prophet"
POOLS = {
    "boots": _three(33, ("Two Boots, Both Dry", "feet", C, _a("mail"), S), ("Plant in a Boot", "off_hand", P, None, H), ("Until Thursday", "ring", V, None, I)),
    "middle": _three(41, ("A Crab Called Middle", "neck", C, None, S), ("Boy's Wet Trousers", "legs", T, _a("leather"), A), ("Gath'rok's Other Voice", "head", V, _a("cloth"), I)),
    "ducks": _three(36, ("Mother's Wet Feet", "feet", P, _a("cloth"), H), ("Ulua's Net Needle", "main_hand", T, _w("dagger"), A), ("Pink Reed Flower", "neck", V, None, I)),
    "oneentry": _three(39, ("Half of a Bath", "off_hand", C, _w("shield"), S), ("Very Small Signature", "ring", T, None, A), ("Marshal's Disappointed Watch", "neck", V, None, I)),
    "kites": _three(41, ("Red Kite, Better Than Ours", "back", V, _a("cloth"), I), ("String in Your Hand", "hands", T, _a("leather"), A), ("Ballista Master's Day Off", "chest", C, _a("plate"), S)),
    "nods": _three(40, ("Your Turn in the Window", "off_hand", P, None, H), ("Shutter With a Thumbprint", "main_hand", V, _w("wand"), I), ("Roof-Climber's Slippers", "feet", T, _a("leather"), A)),
    "evening": _three(43, ("Evening in Bells", "neck", P, None, H), ("Painter's Clean Sleeve", "wrist", V, _a("cloth"), I), ("The Hill, Lowest Note", "main_hand", C, _w("mace_1h"), S)),
    "mango": _three(44, ("Come and Play", "two_hand", T, _w("polearm"), A), ("Jaz's Mango Stone", "neck", P, None, H), ("Scar on His Lip", "head", C, _a("mail"), S)),
    "deanbag": _three(45, ("Dean's Chalk Bag", "waist", T, _a("leather"), A), ("The Curve of It", "neck", V, None, I), ("Ozzu's Grip on Your Belt", "hands", C, _a("mail"), S)),
    "timetable": _three(46, ("Drizzle, If There's Room", "ring", P, None, H), ("Small Tornado in a Biscuit Tin", "off_hand", V, None, I), ("A Whole Saturday", "back", T, _a("cloth"), A)),
    "brasses": _three(47, ("Duchess's Brass", "neck", C, None, S), ("New Bo's Bite", "wrist", T, _a("leather"), A), ("Lamp for Four Days Down", "off_hand", P, None, H)),
    "halona": _three(46, ("Pencil for a Different List", "main_hand", V, _w("wand"), I), ("Came From Here", "neck", P, None, H), ("Grandfather's Feast Boots", "feet", C, _a("mail"), S)),
    "lunch": _three(45, ("Sandwich, Never Eaten", "off_hand", P, None, H), ("Third Light", "head", T, _a("leather"), A), ("Matjaz's Sneeze", "ring", V, None, I)),
    "bunk212": _three(44, ("Token Two Hundred and Twelve", "neck", P, None, H), ("Curtain Off a Bunk", "back", V, _a("cloth"), I), ("Six Hundred Pairs of Socks", "feet", C, _a("mail"), S)),
    "bigfella": _three(47, ("Morning, Big Fella", "ring", P, None, H), ("Water Down Your Neck", "chest", T, _a("leather"), A), ("Creaking Staff", "two_hand", V, _w("staff"), I)),
    "owlwatch": _three(47, ("Owl Watch Badge", "neck", T, None, A), ("Thing the Size of a Plum", "off_hand", V, None, I), ("Belly-Down Breastplate", "chest", C, _a("mail"), S)),
    "yellowribbon": _three(48, ("As High as I Got", "wrist", T, _a("leather"), A), ("Four Holds More", "hands", C, _a("mail"), S), ("Yellow Ribbon", "neck", P, None, H)),
    "cradle": _three(48, ("Two Names Left", "off_hand", P, None, H), ("Rib of a Sky Skiff", "two_hand", C, _w("mace_2h"), S), ("Last Page of the Log", "neck", V, None, I)),
    "snowhands": _three(48, ("Double Handful of Snow", "hands", P, _a("cloth"), H), ("Runner Who Went Back", "feet", T, _a("leather"), A), ("Snow on Your Foot", "ring", V, None, I)),
    "onecoin": _three(49, ("Second Chair in the Yard", "off_hand", C, _w("shield"), S), ("One-Eyed Dog's Collar", "neck", T, None, A), ("Lens Without a Bloom", "main_hand", V, _w("wand"), I)),
    "sittingwall": _three(51, ("Hammer That Banged Along", "main_hand", C, _w("mace_1h"), S), ("Still Warm", "back", P, _a("cloth"), H), ("Knife That Wouldn't Go In", "main_hand", T, _w("dagger"), A)),
    "seepage": _three(51, ("One Bucket in Ten", "off_hand", P, None, H), ("Godfather of a Lamb", "shoulder", C, _a("mail"), S), ("Somebody's Clean Washing", "chest", V, _a("cloth"), I)),
    "handprints": _three(53, ("Hand Under Yours", "hands", P, _a("cloth"), H), ("Shell With a Drilled Hole", "neck", T, None, A), ("Increased Candle Allowance", "off_hand", V, None, I)),
    "weatherletter": _three(53, ("How Is Yours?", "neck", P, None, H), ("The One About the Cat", "off_hand", V, None, I), ("Overdue Hawk's Jess", "wrist", T, _a("leather"), A)),
    "salmon": _three(55, ("Gravel the Size of a Door", "off_hand", C, _w("shield"), S), ("Oona's Put-Down Rod", "two_hand", V, _w("staff"), I), ("Beans Again", "waist", P, _a("cloth"), H)),
    "acorn": _three(53, ("Mind the Acorn", "ring", P, None, H), ("Third Thing in a Year", "two_hand", V, _w("staff"), I), ("Line That Goes Round", "waist", C, _a("mail"), S)),
    "tuesday": _three(54, ("Tuesday", "neck", C, None, S), ("Stamp With a Little Bird", "main_hand", T, _w("mace_1h"), A), ("The Floor Sat Down", "feet", V, _a("cloth"), I)),
    "mrsdahl": _three(54, ("Apple in the Letter Box", "off_hand", P, None, H), ("Pruned With Confidence", "main_hand", T, _w("dagger"), A), ("Fence Post, Always September", "two_hand", C, _w("mace_2h"), S)),
    "blownout": _three(56, ("This One's Me", "off_hand", P, None, H), ("Mask in a Sack", "head", C, _a("plate"), S), ("Singed Beard Clasp", "ring", V, None, I)),
    "turnedround": _three(57, ("Pin and Its Backing", "ring", T, None, A), ("Lance Put Down", "two_hand", C, _w("polearm"), S), ("Three Miles in the Morning", "feet", P, _a("cloth"), H)),
    "towel": _three(51, ("Towel for Afterward", "back", P, _a("cloth"), H), ("Supervised Tap", "main_hand", C, _w("mace_1h"), S), ("Snow on Your Head", "head", V, _a("cloth"), I)),
    "coffeecan": _three(57, ("The Coffee Can", "off_hand", V, None, I), ("Upwind Boots", "feet", T, _a("leather"), A), ("A Number That Goes Down", "neck", P, None, H)),
    "lullaby": _three(51, ("Rocking Tune", "neck", P, None, H), ("Ear on Its Shin", "head", V, _a("cloth"), I), ("Guardian's Quiet Hand", "hands", C, _a("mail"), S)),
    "tuesdays": _three(57, ("Very Badly Made Knife", "main_hand", T, _w("dagger"), A), ("Jar of Something Green", "off_hand", P, None, H), ("Right for Nine Days", "head", C, _a("plate"), S)),
    "swallow": _three(56, ("Swallow's Broken Rein", "waist", T, _a("leather"), A), ("Named Well", "neck", P, None, H), ("Four in the Morning Halter", "wrist", C, _a("mail"), S)),
    "cleanshirt": _three(47, ("Clean Shirt", "chest", T, _a("leather"), A), ("Staff at the Far End", "two_hand", V, _w("staff"), I), ("Reading She Forgot", "ring", C, None, S)),
    "ninetydinners": _three(52, ("Two Silver and a Dinner", "ring", P, None, H), ("Crate She Stood On", "off_hand", C, _w("shield"), S), ("Letter That Said 'Delighted'", "neck", V, None, I)),
    "orangemoss": _three(54, ("Smells Like an Orange", "neck", P, None, H), ("Four Hundred and Twelve", "off_hand", V, None, I), ("Stepped-Over String", "waist", T, _a("leather"), A)),
}
