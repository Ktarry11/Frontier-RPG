"""Second roads: the Barrens, Silverpine, Darkshore, the Canopy and the Lenswold, for somebody who's been down them before. The second batch of the quests that
only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. The first time through you were in a hurry, and you fixed things and left. These are what happened after you'd gone: what held, what
didn't, who got the credit, and who's still waiting for something that you said. Some of it only turns up on a later climb, because it takes that long.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "sr_", "climb_second_roads", "SECOND ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": lv + 4, "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


LETTERS, NPCS = [], []
#: furbolgs don't run their words together
PLAIN = ("sr_moss_ear_sleeps",)

QUESTS = [
    # ------------------------------------------------------------------------------------------------ the Barrens
    q("ledger", "The Column Marked You", "crossroads_quartermaster", "crossroads", 12, 1,
      "I count everything that comes through here, and I count it again when it goes. I've got a column in the book for you. It's got forty-one arrows in it, and two water skins, and a mule. You signed for all of it, and you said that you'd bring back what was left.\n\nI'm not asking for the arrows. I know where the arrows are. They're in centaur. "
      "But the caravans have been short on the south road ever since you moved on, and it's the same clan doing it, and they've got the mule. I've seen her. She's wearing beads. I'd like to close that column.",
      [kill("Kolkar Marauder", 7, "central_barrens"), kill("Kolkar Drudge", 6, "central_barrens")],
      "She answers to Button. She bites on the left.",
      "You didn't bring the mule. No, I can see from here, she's up on the ridge with a foal, and there's a centaur boy brushing her. She looks well.\n\nI'll put down that she's been transferred.", "slow_rider"),
    q("slow_rider", "The Slow Way", "crossroads_runner", "crossroads", 13, 1,
      "I can't stop. No, I can, I've got to, I've hurt my foot. I've run this road nine hundred times, and I found out this morning that I couldn't tell you one single thing about it. I know how long it takes. That's all I know. Somebody asked me if the flowers were out by the Forgotten Pools, and I said, what flowers?\n\n"
      "You've been up and down it as well, haven't you? You must've gone past everything. Would you go and look at it for me, and go slowly? There are three people along the road that I shout at every day, and I've never heard what they shout back.",
      [look("ROAD_THREE", "Go slowly down the road in the Central Barrens, and hear what they shout back")],
      "It'll feel wrong for the first half a mile. Keep on going.",
      "He's been asking how my mother is? For two years?\n\nI've got to go back down there. I'm going to walk. I'm going to walk the whole way, and I'm going to be so late.", "old_water"),
    q("old_water", "What the Water Kept", "cb_waterkeeper", "central_barrens", 14, 1,
      "I told you, once, that the water remembers every traveler. You were nice about it. You thought that it was only something that I say.\n\nIt's been saying your name since the new moon. It isn't angry. The pilgrims at the Forgotten Pools are up again, the ones that you laid to rest, and I think that they've heard that you were coming, and they wanted to see how it all turned out for you. They won't lie down until they've seen you. The murlocs have moved in on top of them, too, and there's no peace for anybody. "
      "Go and be looked at. It won't take very long.",
      [kill("Drowned Pilgrim", 6, "central_barrens"), kill("Murloc Flesheater", 6, "central_barrens")],
      "You might take your hat off, if you've got one.",
      "They've gone down smiling, all of them. I don't get that very often.\n\nThis came up on the bank after they'd gone, and it's bone dry. I've lived beside water for my whole life, and I've never seen it give anybody something dry.", None, POOL="barrens"),
    q("the_first_time_he_ran", "The Bounty With Your Face On It", "crossroads_bounty_reader", "crossroads", 15, 2,
      "Don't look at the board. No, don't, look at me. Act as if I'm telling you about my knee.\n\nThere's a new one up. It's got your face on it, and it's a good likeness, and it's from the centaur. They've clubbed together. It's nine kodo and a drum, and that's more than they've ever put up for anybody. There's a rider called Orrag, Who Kept Count, and he was a colt when you first came down this road, and he's written down every one of them that you ever killed. He's coming to the crossroads to collect. "
      "I'd have thought that you'd like to meet him outside.",
      [fight("the_count", "Meet Orrag, Who Kept Count, on the road outside the Crossroads")],
      "I tore the bottom off it, so nobody else can claim it. That's a crime, by the way.",
      "He'd a string of beads with him. One for each of them. I've got it here, somebody picked it up. It's as long as this table.\n\nI don't know what you do with a thing like that. I'd thought of putting it up on the board. It'd be a bounty that nobody could take.", None, POOL="count"),
    q("somebody_elses_hero", "Somebody Else Did It", "farwatch_officer", "northern_barrens", 16, 4,
      "They tell a story in the guardroom about the night that Far Watch nearly went. You'll have heard it. There's a stranger in it who holds the gate by themselves, with a broken door for a shield. I was here. I know who it was. It was you, and it wasn't a door, it was a table.\n\n"
      "They've got it that it was Kragg's own brother who did it. A tall orc, very handsome. I let it go for years. Now there's a lad here who's going to stand on that same spot tomorrow, all by himself, because of the tall orc. I want you to tell me what I ought to say to him.",
      [say("truth", "leave", "table")],
      "He's a good lad. He's got a door picked out.",
      "I'll do that, then. I'm glad that I asked you.\n\nHe'll be all right. I've put two others on with him, and I've told them that it's for the company."),
    # ------------------------------------------------------------------------------------------------ Silverpine
    q("three_times_buried", "The Same Corpse", "sp_north_cemetery_keeper", "silverpine_north", 12, 1,
      "I'll have buried him five times now. I told you about him, when you were here before, and you laughed, and I didn't mind it. He's a small man with a mustache. He gets up, and he walks to the gate, and he stands there with his hat in his hands, and he waits. Then I bury him again.\n\nI never thought to ask what he was waiting for. You'd think that I would've. "
      "There are husks all through the hill tonight, and I can't get near the gate for them. If you'd clear me a way through, then I'm going to go and stand next to him, and see what comes.",
      [kill("Risen Husk", 6, "silverpine_north"), kill("Skeletal Groundskeeper", 5, "silverpine_north")],
      "I've brought my good hat. It seemed only right.",
      "It was the coach. There used to be one to the Undercity, or to what it was before, and it stopped at the gate at a quarter past nine. He'd got a ticket.\n\nI punched it for him. I'd only got my nail punch, but he didn't seem to mind it. He got up into nothing at all, and he sat down, and he went.", "the_names_worn"),
    q("the_names_worn", "Worn Smooth", "sepulcher_gravestone_reader", "sepulcher", 13, 1,
      "I read them out loud, every evening. Half of them have worn away to nothing, and I just put my hand on those. I'd always thought that somebody ought to hear them who wasn't dead.\n\nYou've been dead, though, haven't you? A few times, from what I hear. And you've got up, and gone on with things. You're neither one of us nor one of them. I think that you'd be the right person to ask. "
      "There are three stones here that I can feel something on, and I can't make it out. My fingers have gone. Would you go round, and tell me what they say?",
      [look("SEP_THREE", "Read the three worn stones in the Sepulcher")],
      "You have to do it sideways, with the light low.",
      "'She was fond of her tea.' That's the whole of it? They could've put anything.\n\nI'm going to read that one first from now on.", "hob_again"),
    q("hob_again", "Three More Since I Died", "sp_farthing_gaffer", "silverpine_north", 14, 1,
      "You got old Hob for me, the last time. I was obliged to you. I'd had him from a pup, you know, before he went wrong, and I couldn't do it myself.\n\nWell, he'd had pups. I didn't know it. They've been coming down to the house at night, and they've got his ears, every one of them, and they sit outside the kitchen door. I put a plate out. I know I oughtn't. There's one that isn't wrong at all, she's only thin. The rest of them have gone the way that he went, and they'll have her by the end of the week. "
      "I can't do it any better than I could the last time.",
      [kill("Farthing Hound", 7, "silverpine_north"), kill("Worg Prowler", 4, "silverpine_north")],
      "She's got a white foot. For pity's sake mind the one with the white foot.",
      "She's in by the stove. She's eaten a whole chair leg.\n\nI said that I'd farmed for forty years, and three more since I died. I'd got to thinking that three was about enough. I'll have to go on for a bit now, won't I? She'll need the walking.", None, POOL="silver"),
    q("the_wall_sang", "It Sang Back", "sp_south_march_sergeant", "silverpine_south", 17, 2,
      "I've got a man on the Greymane Wall who won't come down. He says that there's somebody singing on the other side of it. I told him that there's nobody on the other side of it, that's why there's a wall. So I went up there myself, and there is.\n\nIt's a soldiers' song. It's one of ours, from before. They do a line, and then they stop, and they wait. I didn't sing back. I'm a sergeant. "
      "But they're coming over to find out why nobody's answering, and the ones who are coming over aren't the ones who are singing. There's a big one with them, and the others call him the Chorusmaster. I'd like you to be there when they land.",
      [fight("the_chorus", "Stand under the Greymane Wall when the Chorusmaster comes over it")],
      "If you know the second verse then keep it to yourself.",
      "It stopped when he went down. Then it started again, a bit further along, very quietly, and it was only the one voice.\n\nMy man sang back to it. I heard him. I've put him down for sentry duty up there every night from now on, as a punishment. He was delighted.", None, POOL="wall"),
    q("ferrymans_tally", "The Lake's Tally", "sp_ferryman", "silverpine_south", 18, 4,
      "I told you that the lake keeps a tally. You've crossed it with me a fair few times now, and you've never asked me what it's a tally of.\n\nIt's who owes who. It isn't money. There's a great deal of money down there, and the lake doesn't care about it. It's things like, he said that he'd come back for me. She told him that she'd learned to swim. I hear them through the bottom of the boat. You've got one down there as well. I wasn't going to say. "
      "It's a small one. It's from the first time that you came over. Do you want to know what it was?",
      [say("know", "guess", "keep")],
      "I'll ship the oars. It doesn't like being talked over.",
      "There we are, that's off the tally. I felt the boat come up a bit.\n\nI've got one down there too, you know. I've never told anybody. I'd like to have it wiped off one of these days, but I'd have to see her first."),
    # ------------------------------------------------------------------------------------------------ Darkshore
    q("the_horn_answers", "Three Short and One Long", "dsh_horn", "auberdine", 13, 1,
      "Hold your ears. There she goes. Four minutes, and then again. You were here when she was only a boiler and a bad idea, so you'll appreciate this.\n\nI've been getting something back. It isn't the echo. I know the echo, I'm on first-name terms with the echo. This is three short ones and a long one, and it's coming from the Long Strand, on the days when the fog's right down. It's a ship's answer. There's no ship. "
      "It's thick with shingle crawlers along there, and I'm no fighter, I'm a boilermaker. Would you go along it and listen for me? If there's somebody out there who's been answering us all this time then I want to know who I've been waking up.",
      [kill("Shingle Crawler", 9, "darkshore_north")],
      "If you hear it, then don't shout. Fog does funny things with shouting.",
      "It's a whale? You're having me on. It's a whale, and it's sitting out there past the bar, and it's been answering my boiler every four minutes for two years?\n\nI've got to tell Nan. Oh, that's ruined me. I'm going to have to put her on a proper schedule now. You can't keep a lady waiting.", "the_last_bench"),
    q("the_last_bench", "The Last Bench", "dsh_druid", "auberdine", 14, 1,
      "You've remembered it. You walked all the way along the pier, and you sat down on the second to last one. Most people forget.\n\nI've never told you who I'm waiting for, and you never asked me, and I've thought about that. I'll be honest with you, I'm not so sure any more myself. I've been coming here for a long time. I know that there was somebody, and that they liked the last bench. I can't bring back the face. "
      "There are three people in the town who'd know. I haven't the courage to ask them. Would you do it, and only tell me if it's something that I'd want?",
      [look("AUB_THREE", "Ask three people in Auberdine who used to sit on the last bench")],
      "I'll stay here, in case she comes this evening.",
      "It was me? I was the one who sat there. She'd come down in the evenings and she'd sit here, on this one, where I am, and she'd wait for me to finish work.\n\nThen I've got it the wrong way round. She wasn't late.\n\nWould you sit with me for a while? You can have the last one. I don't think that it's taken.", "the_town_that_says_good_evening"),
    q("the_town_that_says_good_evening", "Good Evening, Again", "dsh_anaya", "darkshore_south", 16, 1,
      "Good evening, and forgive me, I'd offer you a chair. You've been here before. I'm certain of it, and it's the strangest feeling, because I'm never certain of anything. Everybody who comes here is new. I say good evening, and they're new. You came in at the gate and I thought, oh, it's them.\n\nI don't want to lose it. I've been standing here holding on to it, like a cup that's too full. The others are all beginning to notice, and some of them have taken it badly. They don't like there to be a yesterday. "
      "Would you quiet them? Then come back to me quickly, and tell me your name, and I'll see if I can keep it.",
      [kill("Highborne Shade", 7, "darkshore_south"), kill("Fog Stalker", 4, "darkshore_south")],
      "I'll be saying it over to myself while you're gone. It's them, it's them.",
      "Good evening, and forgive me, I'd offer you a... No, wait, I know you.\n\nYou went to quiet the others, and you've come back, and you've got mud on the left boot, and that's new, and I noticed it.\n\nI've had two things happen to me, one after the other. I'd forgotten that they did that.", None, POOL="shore"),
    q("moss_ear_sleeps", "Moss-Ear Has a Question", "dsh_bear", "darkshore_south", 18, 4,
      "You come back. You always come back. Moss-Ear counts on his paw. You come, you go, you come, you go, and you are small again each time, like a cub. Moss-Ear thinks, this is a bear who sleeps through the winter. This is just what bears do. Go in big, come out thin.\n\nSo Moss-Ear asks. When you go in the cave to sleep, and it is dark, and you do not know if there is a spring. How do you lie down?",
      [say("tired", "friends", "dont_know")],
      "Moss-Ear is not asking for Moss-Ear. Moss-Ear is asking for a friend, who is also Moss-Ear.",
      "This is good. This is a good answer, and Moss-Ear will take it into the cave.\n\nYou will come in spring. Moss-Ear will be thin. You will say, who is this handsome cub?"),
    # ------------------------------------------------------------------------------------------------ the Canopy and the Lenswold
    q("what_grew_after", "What Grew After", "lw_oriel", "loftwood", 11, 1,
      "I keep the numbers. I expect that you'll remember that nobody liked them. The Keepers said to let it grow, and the Pruners said to cut it, and you went off down the lift, and I kept on counting, because somebody has to find out who was right.\n\nI've got it now. It's taken me all this while, and I wanted you to be the first to know. Neither of them was. There's one place in the whole of the Gold Wilds that's doing properly, and it's where you did a bit of both and then left it alone. "
      "I'd like to see if it works twice. The beetles want thinning, and the stags have gone sap-mad again. Do a bit, and then stop.",
      [kill("Bark-Chewer Beetle", 6, "gilded_canopy"), kill("Sap-Mad Stag", 5, "gilded_canopy")],
      "The stopping's the difficult part. Nobody ever does that part.",
      "You really stopped! You've no idea how rare that is.\n\nI'm going to show this to Sylvane and to Halden, on the same afternoon, in the same room. They're both going to be furious. I've been looking forward to it for a year.", "the_deserters_tree"),
    q("the_deserters_tree", "It Said Thank You", "gc_defector", "gilded_canopy", 12, 1,
      "You kept my secret. You could've had a medal for me, and you never said one word. I've thought about that a good deal, up here.\n\nI went back to it. The tree that screamed. I couldn't leave it alone. I'd only got halfway through, you see. I've been binding it up, every night for a year, with whatever I could get. It's healed now, and it's got a scar on it as wide as my arm. And last week I put my ear on it, and it said something else. "
      "They're going to fell it on Thursday. The Overseer's got it on a list. I can't go down there, they know my face. Could you make it so that there's nobody left to do it on Thursday?",
      [kill("Ascendancy Feller", 7, "gilded_canopy"), kill("Sap Tapper", 5, "gilded_canopy")],
      "It's the one with the bandages. They think that it's a joke.",
      "I sat with my back against it the whole day, and nobody came.\n\nIt was only the one word. I'm not going to tell you what it was, because I think that it was meant for the two of us, and you ought to go and hear it yourself.\n\nIt dropped this when I leaned on it. I didn't pull it off, it just came down into my lap.", None, POOL="canopy"),
    q("something_with_a_saw", "Something With a Saw", "lw_halden", "loftwood", 14, 2,
      "Sylvane and I haven't spoken civilly for eleven years, and she came to my door last night. So you can imagine.\n\nThere's a machine. You put down most of what was at the Felling Camp the last time, and one of the haulers went over the edge, and we all thought that was the end of it, and we were wrong. It landed in the Rootward, and it's been down there ever since with the saw still running, and it's had to mend itself out of whatever was lying about. It's got branches now. It's got bark on it. It thinks that it's a tree, and it thinks that all of the other trees are in its way. "
      "She'd like it to be laid down gently. I'd like it laid down.",
      [fight("the_saw", "Meet the thing that fell in the Rootward, outside Loftwood")],
      "Take it from the left. The left arm's the one that's still a saw.",
      "So it's stopped. I went to the rail, when I heard it stop. So did she.\n\nWe've agreed on something. It's the first time. We're going to leave it where it fell, and let it be whichever one it wants.", None, POOL="saw"),
    q("window_nine_again", "It's Looking Up", "lz_platform_reader", "lenswold", 16, 1,
      "All of the instruments point down. You know that, you were here the night that I found out what they were pointing at, and we agreed that we wouldn't talk about it at dinner.\n\nThere's one that's turned. It's only the one. It's on the Landing Terrace, it isn't even a good one, it's what they used to teach the first years on. It swung round about an hour ago. It's pointing at the gate. It's pointing at the exact height of a person's head. "
      "I followed the line of it. It's you, isn't it? Could you go and see if it follows you? The sweepers and the stray lenses have all got very excited, so you'll need to mind yourself.",
      [kill("Stray Lens", 6, "lenswold"), kill("Terrace Sweeper Orb", 5, "lenswold")],
      "If it does anything, then tell me what. I don't mind what it is, I only want to be told.",
      "It followed you all the way along the terrace, and it dipped, once, when you got to the end?\n\nThey're not meant to be able to do that. There's no joint for it.\n\nI think that it was saying hello. I'm going to put 'calibration drift'.", "shut_from_inside"),
    q("shut_from_inside", "The Page They Left Out", "ls_dean", "lowstair", 17, 1,
      "I was hoping to catch you by yourself. You've been into the Athenaeum. You've been in there more than once, I think, and I'm not asking you how, because I'd have to write it down.\n\nThe Provost has the record of the night that they shut the doors. It says that it was unanimous. I've got a page here which isn't in the record, and it says that it wasn't. Somebody voted against it. There's a line through the name. "
      "I'd like to know who they were. I'd like to say it out loud, one time, in this hall. There are three people here who've each got a bit of it, and none of them knows that the others do.",
      [look("LS_THREE", "Get the three pieces of a name from the Librarian, the Astronomer and the Vault-Clerk, in Lowstair")],
      "Do please be discreet. I've got a pension.",
      "Her name was Tamsin Aldery. She was nineteen, and she was the one who swept up.\n\nThey let her have a vote because they were being fair, and she said no, and they wrote down that it was unanimous.\n\nI'm going to read that into the minutes this evening. I've changed my mind about the pension.", None, POOL="lens"),
]

SPOTS = {
    "ROAD_THREE": ("central_barrens", [
        ("barrens_herder_1", "The herder doesn't get up. \"Tell him that the flowers are out,\" she says. \"I've been telling him for a week. He goes by like a thrown rock.\" They are, too. They're all along the bank, and they're blue, and you'd never seen them either."),
        ("groldom_farmer", "\"I shout, 'How's your mother?'\" says the farmer. \"She had a chest. I've been shouting it for two years. He shouts back 'Nightfall!'\" He leans on the fence. \"So I suppose I'd thought that she was poorly.\""),
        ("cb_caravan_master", "The goblin says that he doesn't shout anything, he only holds out a cup of water. He's been holding out a cup of water every morning for two years. He's got quite good at pouring it back."),
    ], None),
    "SEP_THREE": ("sepulcher", [
        ("sepulcher_tomb_keeper", "You put your cheek on the stone, and you look along it with the light behind you. There's a name, and it's gone, and there's a line under it. It says that she was fond of her tea."),
        ("sepulcher_bone_carver", "This one's been carved over twice. The name's gone, but somebody's cut a little boat into the corner, and somebody else has come along later and cut a second one next to it."),
        ("sepulcher_commander", "It isn't worn at all. It was never finished. It says HERE LIES, and there's the mark where the chisel stopped, and then there's just the stone. The Commander's standing behind you. \"I know,\" he says. \"I had to go. There was an alarm.\""),
    ], None),
    "AUB_THREE": ("auberdine", [
        ("dsh_nan", "Nan puts her spoon down. \"It was himself,\" she says. \"He'd sit on the last one, with his boots off, and she'd come down the pier to him with a lantern. Every evening, my duck. You could've set your clock.\""),
        ("dsh_smith", "The smith's got a kettle upside down over his fist. \"She used to say that she'd got the better view,\" he says. \"I asked her once what she could see from there. She said, him.\""),
        ("dsh_harbor", "The harbormistress turns the book back a long way, and she puts her finger on a line, and she turns it round for you. It's the passenger list for the Silverwake. She doesn't say anything, and she closes it very gently."),
    ], None),
    "LS_THREE": ("lowstair", [
        ("ls_librarian", "\"There's a borrower's card,\" she whispers. \"It's the only one with a thumbprint on it instead of a signature. It only says Aldery, staff. She'd had out the same book eleven times. It was a book of songs.\""),
        ("ls_astronomer", "He takes a broom down off two hooks on the wall. He says that it was in the observatory, on the inside of the door, and it'd been jammed through the handles. \"Somebody'd tried to keep it open,\" he says. The name TAMSIN's been burned into it with a lens."),
        ("rq_hesper_cardew", "She's got the list of the sealed doors, and who'd sealed each one, and the last line's in a different hand. It says that the outside door was shut by the youngest, because she was the only one who asked if there was anybody still coming. It gives her age."),
    ], None),
}

TOPICS = {
    "sr_somebody_elses_hero": {
        "truth": ("Tell him that it was a table, and that I was scared out of my wits.", "He won't like it. No, he will. It'll take him an hour or so. You can't copy a tall orc, but anybody could pick up a table."),
        "leave": ("Leave him his story. Only don't let him stand there by himself.", "That's kinder than I'd have been. They needn't be told that the story's wrong, only that it's had some people left out of it. I can do that. I'm good at rosters."),
        "table": ("Ask him what he'd do if the door broke.", "He'd have to think about that. He's never got that far, because in the story it doesn't. I'll ask him tonight. I'll bet you that by the morning he's got four different answers."),
    },
    "sr_ferrymans_tally": {
        "know": ("Go on, then. What was it?", "You leaned over the side, and you said to somebody who wasn't there that you wouldn't do this again, and that's all that it was. You've been over nine times since. I don't think that it holds it against you. It only likes to have things written down."),
        "guess": ("I said that I'd never come back here.", "You did, and you said it as if you meant it. I've heard it from a lot of people. You're the only one who ever turned up to be told about it. It's gone quiet, listen."),
        "keep": ("I don't think so. Let it keep that one.", "The old man looks at you for a while, and then he nods. \"It'll like that,\" he says. \"It doesn't often get given one.\" The water's gone very flat."),
    },
    "sr_moss_ear_sleeps": {
        "tired": ("You wait until you're tired enough, and then it isn't hard.", "This is wise. Moss-Ear was trying to be brave first and tired second. This is the wrong way round. Moss-Ear will chop wood."),
        "friends": ("You tell somebody that you're going in.", "Then there is somebody outside. Then the dark has a door in it. Moss-Ear will tell you. Moss-Ear is telling you now. Moss-Ear is going in."),
        "dont_know": ("I don't know. I've never worked it out. I just do it.", "Moss-Ear laughs until he has to sit down. All this way, and all this time! You do not know either! Oh, that's much better. Moss-Ear thought that he was the only stupid bear."),
    },
}

FIGHTS = {
    "the_count": dict(zone="Central Barrens", door="Crossroads", level=16, waves=[["Kolkar Marauder", "Kolkar Stormer"], ["Kolkar Taskmaster", "Kolkar Marauder", "Orrag, Who Kept Count"]], where="the road outside the Crossroads",
                      intro="He's stopped his riders a good way back from the gate, so that nobody'll be hurt who isn't on the list. He's got a long string of beads, and he holds it up so that you can see it.",
                      between=["\"I was going to say all of their names,\" says Orrag. \"I practiced it. It takes too long.\" He puts the beads down on a flat stone, out of the way."],
                      won="The rest of them don't run. They come up in twos and they pick him up, and one of them looks at you and touches his own chest, and he doesn't take the beads."),
    "the_chorus": dict(zone="Silverpine South", door="Silverpine North", level=19, waves=[["Feral Worgen", "Wall Wraith", "Feral Worgen"], ["Wallbreaker Worgen", "Feral Worgen", "The Chorusmaster"]], where="the foot of the wall",
                       intro="They come down off the top of it head first, without any sound at all. A long way behind them, on the other side, somebody's halfway through a line about a girl and a gate.",
                       between=["He's very big, and he's wearing half of a drum major's coat. He opens his mouth, and what comes out of it's the next line, and it's perfectly in tune."],
                       won="He's still humming when he stops moving. It takes you a while to notice that the humming's coming from over the wall."),
    "the_saw": dict(zone="The Gilded Canopy", door="Loftwood", level=15, waves=[["Gnawed Rotbark", "Gnawer Root-Borer", "Gnawer Root-Borer"], ["What the Hauler Turned Into"]], where="the roots below Loftwood",
                    intro="You can hear the saw. It runs for a bit, and it catches, and it runs again. Everything in the Rootward that can walk is walking away from it, and it's coming this way.",
                    between=["It pushes two trees apart to look at you. There's a bird's nest in its shoulder, with a bird in it, and it's holding that arm very still."],
                    won="It lowers itself down onto its knees, and it sets its good hand flat on the ground, and the saw runs down. The bird hasn't moved."),
}
BOSSES = {
    "Orrag, Who Kept Count": ("humanoid_warrior", 16, 1.8, "centaur_3", "boss", "physical", ["Counting Spear", "One for Each", "Won't Lose His Place"], "The Last Bead"),
    "The Chorusmaster": ("humanoid_rogue", 19, 1.9, "worgen_2", "boss", "physical", ["Claw on the Beat", "Second Verse", "From the Top"], "Everybody Now"),
    "What the Hauler Turned Into": ("elemental_bruiser", 15, 1.8, "cs_rotbark_treant", "boss", "nature", ["Saw Arm", "Drops a Bough", "Mends With Bark"], "Fells Whatever's Next"),
}
TUNE = {"the_count": (0.8, 0.6), "the_chorus": (0.9, 0.55), "the_saw": (0.75, 0.8)}                     # tools/sim_quest_fight.py --level
BOSS_TUNE = {"Orrag, Who Kept Count": (1.6, 0.9), "The Chorusmaster": (1.6, 0.9), "What the Hauler Turned Into": (1.7, 0.9)}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "barrens": (16, [("Dry Out of the Water", "back", "of the Prophet", _a("cloth"), H), ("Button's Old Beads", "neck", "of the Tiger", None, A), ("Pilgrim's Kept Belt", "waist", "of the Champion", _a("mail"), S)]),
    "count": (18, [("Nine Kodo and a Drum", "chest", "of the Champion", _a("mail"), S), ("Torn-Off Bottom of a Bounty", "off_hand", "of the Sorcerer", None, I), ("Orrag's Marking Knife", "main_hand", "of the Tiger", _w("dagger"), A)]),
    "silver": (17, [("White-Foot's First Collar", "neck", "of the Prophet", None, H), ("Gaffer's Walking Boots", "feet", "of the Tiger", _a("leather"), A), ("Kitchen-Door Shield", "off_hand", "of the Defender", _w("shield"), S)]),
    "wall": (21, [("Half a Drum Major's Coat", "chest", "of the Sorcerer", _a("cloth"), I), ("Mace That Keeps Time", "main_hand", "of the Champion", _w("mace_1h"), S), ("Second-Verse Wraps", "wrist", "of the Prophet", _a("cloth"), H)]),
    "shore": (19, [("Mud Off the Left Boot", "feet", "of the Tiger", _a("leather"), A), ("Good Evening's Ring", "ring", "of the Sorcerer", None, I), ("Lantern From the Second Bench", "off_hand", "of the Prophet", None, H)]),
    "canopy": (15, [("Fell in His Lap", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Bandage-Bark Vest", "chest", "of the Tiger", _a("leather"), A), ("Thursday's Gauntlets", "hands", "of the Champion", _a("mail"), S)]),
    "saw": (17, [("Bird's-Nest Pauldron", "shoulder", "of the Champion", _a("mail"), S), ("Sawtooth Off the Left Arm", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Circlet of Whichever It Wants", "head", "of the Sorcerer", _a("cloth"), I)]),
    "lens": (20, [("Tamsin's Broom", "two_hand", "of the Prophet", _w("staff"), H), ("Thumbprint Seal", "ring", "of the Tiger", None, A), ("Gloves of the One Who Said No", "hands", "of the Sorcerer", _a("cloth"), I)]),
}
