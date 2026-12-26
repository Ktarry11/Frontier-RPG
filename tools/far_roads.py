"""Far roads: the Badlands, Stranglethorn, Tanaris, Feralas, the Great Settlement, the Gorge, the Hinterlands and Un'Goro, for somebody who's been through
before. The fourth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. People out here have had time to make something of what you did: a chart, a song, a rumour, a joke at your expense. Some of it's true.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "fr_", "climb_far_roads", "FAR ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": lv + 4, "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "drill_core": ("Core of Two Rocks", "It's red at one end and grey at the other, and there's a green line between them that wasn't there last year.", ["Flash-Flood Dust Devil", "Canyon Cougar"]),
    "paid_slip": ("Dark Iron Pay Slip", "It's made out for guarding a wall. It doesn't say which wall.", ["Shadowforge Warrior", "Shadowforge Ambusher"]),
    "ration_tin": ("Grom'gol Ration Tin", "Something's opened it neatly, eaten the lot, and put the lid back on.", ["Thornback Ape", "Zul'Marosh Stonehand"]),
    "the_door": ("Old Mazzic's Door", "It's half a door. There's a number nine on it, and there's a dent the shape of a goblin.", ["Gadgetzan Scrapjaw"]),
    "sun_cell": ("Warm Sunstone Cell", "You can see the bones in your hand through it.", ["Sunstone Elemental"]),
    "ogre_picture": ("Ogre's Picture of You", "It's done in charcoal and gravy. You've got enormous arms, and you're on fire.", ["Gordunni Brute", "Gordunni Ogre Mage"]),
    "hive_note": ("Chewed Resin Tablet", "There are scratches on it in rows, and the rows all end in the same place.", ["Zukk'ash Tunneler", "Zukk'ash Swarmer"]),
    "sky_gear": ("Bronze Tooth Off a Gear", "It's warm, and it's still trying to turn.", ["Scuttling Gear-Drone", "Twitching Scout"]),
    "slave_tally": ("Slaver's Tally Stick", "There's a notch for each of them. Nobody's written a name on it.", ["Dark Iron Slaver", "Dark Iron Taskmaster"]),
    "dropped_line": ("Dropped Anchor Line", "It'd hold up a cow, and you can hardly see it.", ["Shadra's Broodling"]),
    "true_fuzz": ("Tuft of Quetzalcoatlus Fuzz", "It's a dark blue, and it goes green when you turn it.", ["Rookery Quetzalcoatlus"]),
    "true_scale": ("Shed Duckbill Skin", "There are orange stripes on it, as wide as your thumb.", ["Hell Creek Duckbill"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ the Badlands
    q("contact_zone", "Somewhere Between the Two", "kg_dr_ayer", "kargath", 37, 1,
      "You've got a good eye for rock. You brought me back a clean line, twice, and I told you that it shouldn't be possible. There was my sandstone, sitting on top of your world's stone like a book on a table, and nothing in between.\n\nWell, there's something in between now. Priya sent me a core from the slot canyons last week, and she'd put it in a sock, and she'd written WHAT on the sock. There's a green line. It's a new mineral, and I don't have a name for it, and neither do the dwarves. "
      "I need half a dozen more before I'll let myself believe it. The dust devils pick them up off the canyon floor, and the cougars like to sit on the good outcrops.",
      [fetch("drill_core", 6), kill("Slot Canyon Rattler", 5, "badlands_north")],
      "Label them if you can. If you can't, I've got plenty of socks.",
      "It's in every one of them. It isn't a line, it's a weld. Rock doesn't do that in three years. It takes a hundred thousand, and it takes a mountain sitting on it.\n\nThey aren't sitting on each other any more. They're growing together. I'm going to go and tell Priya, and then I'm going to have a very large drink.", "narrow_ground"),
    q("narrow_ground", "Something With Small Feet", "kg_kodo_master", "kargath", 38, 1,
      "A kodo that can't turn around panics. I've told you that already. What I hadn't thought of is that it could learn to walk backwards.\n\nOld Dutha's done it. She got herself wedged in a slot canyon on Monday, and she stood there for an hour and thought about it, and then she backed out a quarter of a mile. Now she's teaching the calves. I've been at this for twenty-two years, and I'm learning my trade from a cow. "
      "I want to take the whole herd through and see if they can do it. That's forty animals going backwards. If one of those cougars drops on the last one in the line, then I've got forty animals going forwards.",
      [kill("Canyon Cougar", 7, "badlands_north"), kill("Butte Scorpid", 5, "badlands_north")],
      "Don't stand behind them. I know how that sounds, but I mean the other behind.",
      "They all got through! It took them all day, and it looked like the stupidest thing that you've ever seen.\n\nThe scout-master's put it on his map. He's written 'kodos, reversing' and an arrow.", None, POOL="canyon"),
    q("the_wall", "Whose Wall?", "bs_fortress_spy", "badlands_south", 44, 1,
      "Keep your head down. I counted carts for the Warlord for a whole season, the last time that you were through here. You'll remember, the count kept getting too long.\n\nIt's stopped getting longer. There hasn't been a cart out of Angor in eleven days, but the smoke's still going up, and they've doubled the watch. They've been putting up a wall, and here's what's bothering me. It's on the inside. "
      "The Shadowforge get paid by the job, and they're particular about their paperwork. Get me their pay slips, and we'll find out what they think that they're guarding.",
      [fetch("paid_slip", 6), kill("Angor Warden", 4, "badlands_south")],
      "They fold them up and keep them in their left boots. Don't ask me how I know that.",
      "'For the building of one wall, and for standing with your back to it.' So they've been told not to look.\n\nThey aren't keeping us out. The Warlord's going to love this. She's always telling me that I never bring her anything new.", "rent_day"),
    q("rent_day", "Rent Day", "kg_warlord", "kargath", 45, 1,
      "So something's in there with them, and they've bricked it up, and they've started to run out of food. That makes it my business, because the nearest food's in Kargath.\n\nThere's a Dark Iron quartermaster on my road with a paper. Her name's Skarn Emberledger. She says that this canyon was theirs before it was ours, and that we owe them for the use of it. She's worked it out to the copper, for every year. She's brought some people to help her carry it. "
      "I could send thirty grunts, and there'd be thirty funerals. I'd rather send the one who's done it before.",
      [fight("the_rent", "Meet Quartermaster Skarn Emberledger on the road outside Kargath")],
      "If she offers you a discount, then she's worried.",
      "She'd added it up correctly, you know. I had Zazik go through it. We really did owe them for the first four years.\n\nI've sent four years' worth of flour over to Angor on a cart, and nobody's to say a word about it. A thing like that behind a wall, you want the people standing in front of it to have had their breakfast.", None, POOL="angor"),
    q("the_long_list", "A New Heading", "bs_bone_reader", "badlands_south", 45, 5,
      "Come here and look at this, and please don't touch it. You know about the Catalogue Keepers. They wrote down every animal in this desert, theirs and ours. I've read as many of the tablets as I could get, and it's always the same. They put a name, and a number, and a place.\n\nThis one's got a new heading. I've had three people check the word. It says 'Returned'. There's only the one entry under it, and there's a number next to it, and the number's been rubbed out and written in again, one higher, over and over. "
      "It's you, isn't it? They're working out what you are. When they've worked it out, they're going to want to put you on a shelf. I'd break a few pens, if I were you.",
      [kill("Catalogue Keeper", 6, "badlands_south"), kill("Cataloguing Construct", 6, "badlands_south")],
      "They write with the left hand. I don't know if that helps.",
      "They've scratched it out. Look, the whole heading's gone, and there's a note. I'll have to do it word for word. 'It doesn't stay where it's put.'\n\nI've spent my life with things that stayed where they were put. I think that's the nicest thing I've ever read about anybody.", None, POOL="angor"),
    # ------------------------------------------------------------------------------------------------ Stranglethorn
    q("in_between", "What the Jungle Puts Back", "gromgol_storesman", "gromgol", 31, 1,
      "I count it in, and I count it out, and the jungle takes what it wants in between. You've heard me say it. I've been saying it for three years, and I've been writing it down as well, in the column at the end.\n\nI added that column up last night. It's the wrong way round. We've got more than we started with. There are tins on that back shelf that I never signed for. Something's been bringing our own rations back to us, and it's been washing them first. "
      "I don't like to be in debt to a jungle. The apes have the tins, and the trolls on the stair have some of them as well. Bring me a few back, and we'll see who's been keeping my books.",
      [fetch("ration_tin", 6), kill("Greenpelt Panther", 6, "northern_stranglethorn")],
      "If there's a list in with them, then I want it. I'll need to check it against mine.",
      "They've scratched a count on the bottom. That's one tin for a melon, two for a fish, and three for a night when we didn't shoot.\n\nIt's been trading with us. Nobody told us! We've been running a shop here for three years, and I've been putting it down as theft.", "wrong_with"),
    q("wrong_with", "Somebody to Be Wrong With", "stvc_basin_herbalist", "central_stranglethorn", 34, 1,
      "Sit down, sit down. The water's still lit. I do it myself now, most evenings. I'm bad at it.\n\nI've been having an argument with a man who's dead, and I'm losing. He thought that nobody ought to be standing up here. I thought that he was a fool. But I've had a good while to think about it, and I've started to put his side of it better than he did. That isn't healthy. I need somebody else to say it, so that I can go back to being on mine. "
      "So you be him, and I'll be me. Should I be here?",
      [say("stay", "go", "both")],
      "Don't go easy on me. He never did.",
      "Well, that's a better argument than the two of us ever had. He'd have hated you.\n\nI'm going to put a second stool out. I'm not saying who it's for. It's only that you can't have a proper quarrel with somebody who's got nowhere to sit.", None, POOL="basin"),
    q("shelf_king", "The Whole Post", "stvc_shelf_watcher", "central_stranglethorn", 35, 2,
      "One road up, and I'm sitting on it. You wrote that down, the last time. I saw you do it. Nobody ever writes it down.\n\nHere's something for you to put under it. There's a second road up. There's been one the entire time. I found it on Sunday, and it comes out four yards behind my chair, and there's a flat place next to it where something very large has been sitting down of an evening. It's been watching me watch the road. "
      "So I'd like to know what the Mosh'Ogg know about me. More than that, I'd like for there to be fewer of them who know it.",
      [kill("Mosh'Ogg Brute", 7, "central_stranglethorn"), kill("Mosh'Ogg Spellgorger", 5, "central_stranglethorn")],
      "I've turned my chair around. Now I can't see the road.",
      "I've been up there. It's quite comfortable. There's a view.\n\nThere was a mango on the flat place, and it was fresh, and it'd been cut in half. I've been thinking about that, and I don't believe that I'll be putting it in the report."),
    q("reviewing_you", "The Baron Is Reviewing You", "bootybay_baron_aide", "booty_bay", 38, 1,
      "The Baron's reviewing it. He really is, this time. He's got your name on a piece of paper in front of him, and he's been looking at it since breakfast.\n\nIt's an assessment. He does it for ships. He wants to know what you'd fetch. I'm to go round and ask people what they think that you're worth, and write it down, and I'm not supposed to tell you. I've got a great deal on this week. If you were to walk past three of them, and listen, then you could tell me, and it'd still be true that I hadn't told you.",
      [look("BB_THREE", "Overhear what three people in Booty Bay think that you're worth")],
      "Try to look as though you aren't for sale. It drives the price up.",
      "So that's a good dinner, a lost bet, and a boat. I'll put it in that order.\n\nHe's had it back already. He's written 'Overpriced' at the bottom, and he's underlined it, and then he's put it in the drawer where he keeps the things that he doesn't let anybody else buy.", "the_crane"),
    q("the_crane", "Stand Under It Twice", "bootybay_crane_hand", "booty_bay", 39, 1,
      "I told you that you wouldn't stand under it twice. You've been under it twice today. You've either got no sense, or you've been hit on the head already.\n\nIt doesn't matter, I could use somebody like that. The Bloodsail have found out that you can shoot a crane. It hasn't got anywhere to go, has it? They've been at it for three nights with a cannon off the shallows, and they're getting better. If that arm comes down when it's loaded then it takes the middle pier with it, and everybody on it. "
      "I've got forty-one people on that pier. They all think that the bangs are fireworks.",
      [kill("Bloodsail Cannoneer", 6, "southern_stranglethorn"), kill("Bloodsail Swab", 7, "southern_stranglethorn")],
      "Mind the hook on your way out. That's three times.",
      "It's a quiet night. Sprocket's just asked me why there aren't any fireworks.\n\nI told him that they'd run out. You know, I've been working that crane for nineteen years, and I've dropped one thing, and it was a piano, and it's all that anybody talks about.", None, POOL="bay"),
    q("shanty", "Eleven Verses and a Chorus", "bb_tf_inn_bard", "booty_bay", 40, 3,
      "There you are! I've been doing one about you. It's got eleven verses, and it goes down very well after ten o'clock. It's mostly about the time with the ogre.\n\nI've got the start of it, and I've got a middle that'd make a sailor blush. I haven't got an end. I can't have somebody just going round and round, the crowd won't stand for it. They want to know why you keep going back. A goblin threw a bottle at me about it. "
      "So go on, why d'you do it? I'll make it rhyme. You needn't tell me the truth, nobody else in here does.",
      [say("fun", "missed", "arms")],
      "Take your time. I'm on a break until somebody notices.",
      "Oh, that'll do it. They'll be crying into their rum, and then I'll hit them with the ogre again.\n\nHere, that's your cut. It's half of what they threw. The other half was a shoe."),
    q("somebody_taller", "Somebody Taller", "bootybay_smuggler", "booty_bay", 41, 4,
      "I'm not here, you didn't see me, and if you did then you saw somebody taller. You've heard that one.\n\nWell, there's somebody taller. She's going up and down this coast telling everybody that she's you. She's good at it! She's got the walk. She's had free drinks in every port from here to Ratchet, she's sold your autograph, and she's borrowed eleven hundred gold on the strength of your good name. I know, because some of it was mine. She'll be coming up the cape road about now, with a few of the lads who think that they're your companions. "
      "I'm not telling you to do anything about it. I wasn't here.",
      [fight("the_likeness", "Meet the woman who says that she's you, on the road outside Booty Bay")],
      "Ask her what happened with the ogre. She tells it better than you do.",
      "She's gone off to Ratchet to be somebody else. She says that she'd no idea it was such hard work, and she doesn't know how you stand it.\n\nShe gave me this for you. She'd had it made, for the act. It's a good deal better than the one that you've got.", None, POOL="likeness"),
    # ------------------------------------------------------------------------------------------------ Tanaris
    q("the_door", "The Door", "stw_old_gadgetzan", "steamwheedle_port", 41, 1,
      "I was carried out of Gadgetzan on a door, by two people whose names I never got. You've heard me say so. Everybody's heard me say so, they've started doing it along with me.\n\nI've found one of them. He mends nets on the second pier. He's been forty yards from me for three years. He says that he's heard me telling it every single night, and he never liked to say anything, because he dropped me. It was only the once. I said, 'Which end were you?' and he said, 'The feet.' "
      "He wants to see the door again. I can't tell you why, and neither can he. It's still out there in the ruins, and I know which house it came off, because it was my house. There'll be a scrapjaw wearing it by now.",
      [fetch("the_door", 1), kill("Sandfury Scavenger", 6, "northern_tanaris")],
      "It's got a nine on it. I was always going to paint it.",
      "That's her, all right. She's lost her bottom half, but haven't we all.\n\nThe two of us are going to hang it up again. We haven't got a house to go with it. We're just going to stand it up on the pier, and he'll go through it first, and then I'll walk through it myself.", "bigger_lamp"),
    q("bigger_lamp", "It's Only Exploded Once", "swp_tf_lighthouse_keeper", "steamwheedle_port", 43, 1,
      "It's exploded twice now, and I'd like it noted that the second one was on purpose.\n\nThere were eleven boats out in that fog, and the lamp wasn't reaching them. So I thought, what was it that they could see from five leagues out, the last time? I got everybody out of the building first. All eleven of them came in. The Harbourmaster's not speaking to me, and nor is my left ear. "
      "I'd like to make one that does that every night and leaves the roof on. I need sunstone, and I need it while it's still hot. You'll find it walking about on the Drownbell Shore.",
      [fetch("sun_cell", 5), kill("Drownbell Powdermonkey", 6, "northern_tanaris")],
      "Don't let them touch each other in the bag. I'll be under the table until you get back.",
      "Stand there, put these on, and don't look at it.\n\nWell, that's lit up the inside of my head, and I had my eyes shut! They'll see that in Ratchet. They'll see that in the Undercity, and they'll complain.", None, POOL="lamp"),
    # ------------------------------------------------------------------------------------------------ Feralas
    q("the_likeness", "Watching Back", "moj_krueg", "camp_mojache", 45, 1,
      "I told you that the ogres at the gate had been watching us back. I didn't tell you how. I wasn't sure that I should.\n\nThey've been drawing you. It's all over the inside of their wall, twenty feet high. My scouts brought me one, and I had to go for a walk. You've got arms like tree trunks, you've got a goat under one of them, and you're on fire. There's an ogre standing next to it with a stick, and he's pointing at the bits, and the little ones are sitting down in rows. They're giving lessons. "
      "I don't want a whole generation of ogres growing up knowing where to hit you. Get me those pictures.",
      [fetch("ogre_picture", 6), kill("Gordunni Mauler", 5, "high_wilderness")],
      "I'll need to keep one of them, for the file. It's the one with the goat.",
      "I had Hania's boy read out the writing. It says, 'IF YOU SEE THIS ONE, GO IN AND SHUT DOOR.' That's all of it. That's the lesson.\n\nI've been a soldier for thirty years, and nobody's ever drawn me.", "grizzlegut"),
    q("grizzlegut", "An Honest Bear", "moj_hadoken", "camp_mojache", 46, 1,
      "I've got a complaint about you. It's a hunter's complaint, so don't take it badly.\n\nYou're too good for the game. I've watched it. You go through the Lower Wilds, and there's nothing left for a month but beetles. Then you went away and you came back smaller, and I thought, now that's more like it, now it'd be a fair thing. There's a bear up there called Old Grizzlegut. He's come back as well, or there's another one with the same scar, my grandfather would've said that there's no difference. He's never lost to anybody he respected. "
      "I'd like to see the two of you do it properly. Go up there and let him see you coming.",
      [boss("Old Grizzlegut", "high_wilderness"), kill("Ironfur Bear", 6, "high_wilderness")],
      "Eat something first. He'll have eaten.",
      "I was up on the ridge. I heard it, and I took my hat off.\n\nYou gave him a long look before you started, and he gave you one. That's what I'd wanted. I'll do the hide myself, and I'll do it well, and I'll tell the children that it was close.", None, POOL="wilds"),
    q("resin_post", "The Post Office Under the Hill", "moj_orwin", "camp_mojache", 47, 2,
      "I don't sell resin any more, and I'll tell you what did it. It was you, in a way. You killed their queen, and you killed the digger, and everybody said, well, that's that. I went down to have a look for my own peace of mind.\n\nThey hadn't stopped. There wasn't anybody telling them to dig, and they were digging. They've gone a different way now, straight down, and they've been leaving bits of resin at every corner with scratches on. I thought that it was tallies, but they're addresses. Somebody's sending them letters. "
      "Bring me as many as you can. I've got a cousin who can read anything, if you tell her that there's money in it.",
      [fetch("hive_note", 7), kill("Zukk'ash Swarmer", 6, "high_wilderness")],
      "Go gently with them. One's already gone soft in my pocket, and it's ruined a good waistcoat.",
      "It's all one word, Fixxa says. She's never seen a language with only the one word in it. She thinks that it's 'come'.\n\nI've written to that town under the desert again. I've put 'urgent' on it, and I've not tried to be friendly this time."),
    q("second_list", "The Second List", "fm_latronicus", "feathermoon_stronghold", 47, 1,
      "I keep two lists of this coast. There's what's still standing, and there's what's been taken. I told you once that the second list was growing faster than I could write it.\n\nI've had to rule a third. I don't quite know what to call it. Last month somebody put a column back up at Isildien. It'd been down for ten thousand years. They'd done it well, with the proper pins, and they'd swept. I sat up two nights to see who it was. It's one of the diggers. It's an ogre. He does it by himself, after the others have gone to bed, and he hums. "
      "The rest of them have found out, and they're going to break his hands. I'd like you to get in the way of it, and I'd like you not to ask me how I feel.",
      [kill("Isildien Brute", 7, "forgotten_coast"), kill("Isildien Digger", 6, "forgotten_coast")],
      "He's the one with the broom. For pity's sake, don't hit the one with the broom.",
      "He's done the second column. He came and fetched me, by the sleeve, to look at it. He'd put a flower on the top.\n\nI've ten thousand years of notes on what that dome used to look like, and I'm the only one alive who's read them. I think that I'm going to have to teach an ogre to read.", None, POOL="isildien"),
    # ------------------------------------------------------------------------------------------------ the tree, the gorge, the mountain
    q("bronze_teeth", "Losing a Great Deal of Something", "gs_scholar", "great_settlement", 45, 1,
      "You'll remember my wall. Every piece on it fell out of the clouds, and I used to say that somebody up there was losing a great deal of something.\n\nThey aren't losing it. I've been a fool. I put them all in the order that they fell in, instead of putting the pretty ones at the top, and they fit. It's one machine. They're sending it down to us, a tooth at a time, and we've been hanging it up as an ornament. I'm missing eight. "
      "The little bronze ones that scuttle about on the Lichen Reach have been picking them up. I think that they're trying to build it as well. I'd like to get there first.",
      [fetch("sky_gear", 8), kill("Lichenwing Moth", 5, "middle_boughs")],
      "Don't put them next to each other in your bag. They start to go round.",
      "There, that's the last of them. Stand back, I'm going to let go of it.\n\nIt's a clock! It's only a clock. It's got the wrong number of hours on it, and it's just struck something.\n\nThe Envoy says that it's very restful. He's asked if he can come and wait in here.", None, POOL="clock"),
    q("somebodys_name", "Not a Number", "tp_deserter", "thorium_point", 46, 1,
      "You'll not know me with my hair grown. I carried slag for the loyalists, and then I carried it for the Thane. I don't carry it for anybody now. I've got a bed, and I've got a key. I lock the door, and then I unlock it again, because I can.\n\nThere are two hundred still down in those pits. The slavers keep them on sticks. You get a notch when you come in, and they cut across it when you're done. I was a notch for six years. "
      "I want the sticks. I don't care about the slavers one way or the other, though I don't suppose that they'll hand them over.",
      [fetch("slave_tally", 6), kill("Dark Iron Slaver", 6, "gorge_rim")],
      "Mine's got a burn on the end of it. If you find it, then I'd like to be the one who breaks it.",
      "That one's me, there, the ninth along. It's such a small thing, isn't it? You could lose it down the back of a chair.\n\nThe Thane's going to read them out at the pit gate, with a hundred hammers behind him. We haven't got the names, so he's just going to say, 'You,' and, 'You,' until they've all come out.", None, POOL="tally"),
    q("wedding", "The Gate's Open", "hin_brewer", "hinterlands_west", 48, 1,
      "She's getting married! They're getting married! The wind's come back up, you'll have noticed, and there's a gate that's been shut for three years, and my girl's walked out of it, and she's holding his hand.\n\nIt's to be at the Peak, on Saturday, and there are four hundred coming, and I've only the one barrel. That's all right. They'll each get a thimbleful, and they'll remember it. But I've got to get it up that road. I've sat by it for three years, and there's not a bear or a wolf in these hills who doesn't know what's in it. "
      "I'll push it. You go in front.",
      [kill("Granite Bear", 7, "hinterlands_west"), kill("Silvermane Howler", 6, "hinterlands_west")],
      "If it starts to roll, let it go past, and shout.",
      "It's up there. It's in the hall, with a ribbon on it, and I never spilled a drop.\n\nI'm to make a speech. I've had three years to think of one, and I've got as far as 'Well'. I think that I might just leave it at that and pour.", "the_line"),
    q("the_line", "Four Notes Back", "hin_spider", "hinterlands_west", 49, 1,
      "I finished the hundred and forty pages. It's the best thing that I've ever written, and there's a hole in the middle of it, because I wrote down what the last one was playing, and I never wrote down who it was for.\n\nI felt it stop, when you were in there. I was holding the string. I've still got hold of it, if you must know, I've got it tied to the bed. It started again last night. It's the same four notes, but it's slower, and it's very light. It's the little ones. They've got it wrong, they've got the last two the wrong way round. She must've been teaching them. "
      "I want to string a line of my own, and play it to them the right way. I'll need their silk to do it, or they won't trust it.",
      [fetch("dropped_line", 6), kill("Ravine Shrieker", 5, "hinterlands_west")],
      "Take it from the ones who come at you. There'll be a few who don't. Let those be.",
      "Hold that end, and don't breathe. I'm going to do it now.\n\nThey've all stopped, the whole hollow. Oh, they're doing it back to me, and they've got it right! I'm sorry, I'm holding your hand, aren't I? I'm just going to go on doing that for a minute.", None, POOL="web"),
    # ------------------------------------------------------------------------------------------------ Un'Goro
    q("what_color", "What Color Were They?", "rfg_priddy", "marshals_refuge", 50, 1,
      "I'm sixty-four now. I told you that I'd been waiting for somebody to ask me what color they were, and you did, you asked me straight out, and I said, well, I don't know, do I? I only ever had the bones.\n\nThen I looked over your shoulder, and there were two hundred of them walking past. I felt such an idiot. I'd been out there for years with my head down, looking at the ground. "
      "I'm going to paint the lot, life size, all the way along the cave wall. Karna says that I can. But I'm going to do it right, so I want to have the real thing in my hand when I mix it.",
      [fetch("true_fuzz", 4), fetch("true_scale", 4)],
      "Look at them for a bit before you do anything. I always wish that I had.",
      "It's blue, look! The biggest thing that ever flew, and it was *blue*, and I had it hung up in a museum for eleven years like a wet umbrella.\n\nI've done the first one. Dr. Falk came to look at it, and she stood there for ages, and then she asked it if it wouldn't mind not sneezing.", "new_column"),
    q("new_column", "The Fourth Column", "rfg_pylon_reader", "marshals_refuge", 51, 2,
      "It started a new column on the day that you first came here. I told you that I didn't like what was in it, and I didn't tell you what it was, and you were kind enough not to ask me twice.\n\nIt was us. It had all of the Refuge down, one after another, with little drawings. I've watched it for years. It's never done anything with it. It just likes to keep us up to date. When Huln's knee went, it changed the drawing. But last night it crossed everybody out, and it began again from the top, and it's written us under 'plants'. "
      "I think that it's gone wrong. The drones have started turning up at the gate with little pots. I'd like you to go and make them think again.",
      [kill("Basin Sorting Drone", 6, "lakkari_basin"), boss("Drone Forty", "lakkari_basin")],
      "If one of them tries to water you, then just walk away from it.",
      "It's putting us back. There's Williden, and there's Hanno, and it's given him a bigger stomach.\n\nThere's one on the end that I don't recognize. It hasn't got a drawing next to it. It's only written the word, and it's the one that they use for weather.", None, POOL="pylon"),
]

SPOTS = {
    "BB_THREE": ("booty_bay", [
        ("bootybay_quay_bookie", "\"I had forty gold on that one being dead by the spring,\" says Lucky Fen, to nobody. \"I've had it every spring for years. It's the worst bet that I ever made, and I'm not going to stop now, I'm due.\""),
        ("bootybay_shipwright", "Shipwright Vella's talking to the hull that she's working on. \"You're sound where it matters,\" she's telling it. \"You're ugly, you've been holed in nine places, and somebody's patched you up with whatever they had. I'd still go to sea in you.\" She looks up, and she sees you. \"I meant the boat,\" she says."),
        ("bootybay_street_kid", "\"That one gave me a silver once,\" Scrip's telling a smaller goblin. \"I hadn't even carried anything. I went and got a dinner. I got two, and I sat there and ate them both.\" He thinks about it. \"You can't buy that one,\" he says. \"I looked into it.\""),
    ], None),
}

TOPICS = {
    "fr_wrong_with": {
        "stay": ("You kept the lamps lit. That's reason enough to stay.", "He opens his mouth, and he shuts it. \"That's my side,\" he says. \"You were meant to be him.\" Then he says, \"He'd have told me that I trimmed them badly, and he'd have been right, and then what would I've said?\""),
        "go": ("It wasn't yours. Nobody asked you up here.", "He's quiet for a bit. \"No, they didn't,\" he says. \"Nobody asked me anywhere, that's the trouble with having come from Orgrimmar.\" He's leaning forward, though, and his eyes have lit up. \"But then who'd have done the lamps?\""),
        "both": ("You were both right, and it got one of you killed.", "The water goes on coming down, and it doesn't care. \"That's a rotten thing to say,\" says Ordek Fenn. He rubs his face. \"It's a rotten thing, and I'd been walking round it for years, like a hole in the floor. Say it again.\""),
    },
    "fr_shanty": {
        "fun": ("It's the most fun that I've ever had.", "\"Well, that's honest,\" says Meg, and she writes it down. \"Nobody's going to believe it. They'll want you to have a dead sweetheart. I'll give you a dead sweetheart, and you can have your bit in the chorus.\""),
        "missed": ("I kept thinking that I'd missed something.", "She stops with the pencil in the air, and she asks you if you had. Then she looks round at the room, the smoke, and the goblins, and the man who's asleep in the herring. \"Yes, I expect that you had,\" says Meg. \"I'd better put them all in.\""),
        "arms": ("I miss having big arms.", "She laughs so much that she has to hold on to the bar. \"That's the last line!\" says Meg, when she can. \"It's been staring at me for a month, and it even rhymes with 'charms'!\""),
    },
}

FIGHTS = {
    "the_rent": dict(zone="Badlands South", door="Kargath", level=46, waves=[["Shadowforge Warrior", "Shadowforge Flame Keeper", "Shadowforge Ambusher"], ["Quartermaster Skarn Emberledger", "Shadowforge Flame Keeper"]], where="the road outside Kargath",
                     intro="She's got a pencil behind each ear, and she's brought a set of scales with her on a trolley. \"With the interest,\" says Skarn Emberledger, \"it comes to one canyon.\"",
                     between=["\"I'm adding that on,\" she says. She licks the pencil, she writes three names down, and then she takes a hammer off the trolley."],
                     won="The scales have tipped over. She picks up one of the little weights and looks at it, and then she puts it in her pocket and goes home."),
    "the_likeness": dict(zone="Southern Stranglethorn", door="Booty Bay", level=42, waves=[["Bloodsail Bosun", "Bloodsail Cannoneer", "Bloodsail Swab"], ["Corrie Vance, Who's You"]], where="the cape road, outside Booty Bay",
                         intro="She's halfway through telling them about the ogre when she sees you. She's wearing your old armor, or something very like it. \"Oh, bother,\" she says. \"Lads, there's an impostor.\"",
                         between=["\"I've been practicing this bit,\" says the woman who says that she's you, and she does the thing with her sword that you do. It's quite good. She's a bit slow on the turn."],
                         won="\"All right, all right, you do it better!\" She's sitting in the road with her hands up, laughing. \"You drop your shoulder. I'd never have got that from the stories.\""),
}
BOSSES = {
    "Quartermaster Skarn Emberledger": ("humanoid_warrior", 46, 2.0, "dark_iron_warlord", "boss", "fire", ["Hammer Off the Trolley", "Compound Interest", "Throws the Weights"], "Final Demand"),
    "Corrie Vance, Who's You": ("humanoid_warrior", 42, 2.0, "bandit_human_4", "boss", "physical", ["Drops a Shoulder", "Does the Thing With the Sword", "Tells the One About the Ogre"], "Your Best Move"),
}
TUNE = {"the_rent": (0.95, 0.95), "the_likeness": (1.1, 1.25)}
BOSS_TUNE = {"Quartermaster Skarn Emberledger": (1.8, 1.15), "Corrie Vance, Who's You": (2.0, 1.4)}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "canyon": (40, [("Reversing Harness", "waist", "of the Champion", _a("mail"), S), ("Boots for Going Backwards", "feet", "of the Tiger", _a("leather"), A), ("Green Line Ring", "ring", "of the Prophet", None, H)]),
    "angor": (47, [("Weight From the Scales", "neck", "of the Champion", None, S), ("Broken Keeper's Pen", "ranged", "of the Sorcerer", _w("wand"), I), ("Back-to-the-Wall Vest", "chest", "of the Tiger", _a("leather"), A)]),
    "basin": (36, [("Wick-Trimmer's Hood", "head", "of the Prophet", _a("cloth"), H), ("Second Stool's Leg", "main_hand", "of the Champion", _w("mace_1h"), S), ("Waterfall Moss Wraps", "wrist", "of the Tiger", _a("leather"), A)]),
    "bay": (41, [("Piano Wire Garrote", "neck", "of the Tiger", None, A), ("Crane-Hand's Hook", "main_hand", "of the Champion", _w("axe_1h"), S), ("The Baron's Appraisal", "off_hand", "of the Sorcerer", None, I)]),
    "likeness": (43, [("Better One Than Yours", "two_hand", "of the Champion", _w("sword_2h"), S), ("Stage Paint Mask", "head", "of the Tiger", _a("leather"), A), ("Understudy's Robe", "chest", "of the Sorcerer", _a("cloth"), I)]),
    "lamp": (45, [("Keeper's Smoked Lenses", "head", "of the Sorcerer", _a("cloth"), I), ("Five-League Lantern", "off_hand", "of the Prophet", None, H), ("Second Explosion Gloves", "hands", "of the Champion", _a("mail"), S)]),
    "wilds": (48, [("Grizzlegut's Long Look", "neck", "of the Champion", None, S), ("Fairly Won Hide", "back", "of the Tiger", _a("cloth"), A), ("Hat That Came Off", "head", "of the Prophet", _a("leather"), H)]),
    "isildien": (49, [("Broom From the Dome", "two_hand", "of the Sorcerer", _w("staff"), I), ("Column-Setter's Pauldrons", "shoulder", "of the Champion", _a("mail"), S), ("Flower Off the Top", "ring", "of the Prophet", None, H)]),
    "clock": (47, [("Hand of the Wrong Hour", "main_hand", "of the Tiger", _w("dagger"), A), ("Struck-Something Bell", "off_hand", "of the Prophet", None, H), ("Clockcase Leggings", "legs", "of the Champion", _a("mail"), S)]),
    "tally": (48, [("The Ninth Along", "ranged", "of the Sorcerer", _w("wand"), I), ("Key to Your Own Door", "neck", "of the Tiger", None, A), ("Pit Gate Hammer", "main_hand", "of the Champion", _w("mace_1h"), S)]),
    "web": (51, [("Four-Note Cord", "waist", "of the Prophet", _a("cloth"), H), ("Gloves for Holding On", "hands", "of the Tiger", _a("leather"), A), ("Thimble From the Wedding", "ring", "of the Champion", None, S)]),
    "pylon": (53, [("Potting Trowel of the First Pylon", "main_hand", "of the Tiger", _w("dagger"), A), ("Robe With the Blue Mixed In", "chest", "of the Sorcerer", _a("cloth"), I), ("The Word for Weather", "neck", "of the Prophet", None, H)]),
}
