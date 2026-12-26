"""Sky roads: Caelora from the Shattered Reaches to the Fading Firmament, for somebody who's been through before. The sixth batch of the quests that only
open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. The islands were falling when you first came. Some of them still are. The people up here have started to do things about it that they
wouldn't have tried before somebody walked up out of the ground and told them that it could be done, and quite a few of those things are a bad idea.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "kr_", "climb_sky_roads", "SKY ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "lowmere_tile": ("Blue Tile From Lowmere", "It's got half a fish on it.", ["Lowmere Looter", "Salvage Thug"]),
    "good_crystal": ("Pylon Crystal, Not Cracked", "It rings if you flick it.", ["Pylon Sentinel", "Cracked Rune Golem"]),
    "bent_shears": ("Construct's Garden Shears", "They've been sharpened every day for four hundred years, and there's not much left of them.", ["Runaway Topiary", "Gilded Peafowl"]),
    "caught_thing": ("Something Out of the Net", "It's a birthday present. It's still got the paper on.", ["Net-Tangled Harpy", "Catch Gnawer"]),
    "weevil_corn": ("Sound Grain, Reclaimed", "The weevils had it in a heap, ready for the winter.", ["Grain Weevil", "Furrow Boar"]),
    "clear_glass": ("Clear Lightning Glass", "There's a branch in it, as fine as a hair, all the way through.", ["Glassborn", "Glass-Back Crawler"]),
    "warm_coal": ("Coal, Taken Back", "It's got a child's glove round it.", ["Coal Thief", "Coal Thief Firestarter"]),
    "veyr_ribbon": ("Ribbon Off a Veyr Spear", "Each of them's a different color. There's a name sewn on the back.", ["Veyr Trench-Raider", "Veyr Wall-Scaler"]),
    "true_rivet": ("Rivet With a Notch in It", "Somebody's filed a little mark on it, where you'd only find it if you knew.", ["Hull Construct", "Slip Repair Drone"]),
    "whale_song": ("Humming Pebble", "It hums one long note, and then it waits.", ["Skimming Ray", "Cloud Serpent"]),
    "banned_page": ("Page That Was Meant to Be Burned", "It's a recipe for soup.", ["Censor-Inquisitor", "Archive Warden"]),
    "green_seed": ("Seed That's Still Green", "It weighs hardly anything, and you find that you're holding it very carefully.", ["Greyfall Moth", "Pale Stag"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ the north
    q("kitchen_floor", "A Kitchen Floor", "sr_quarter_crew", "shattered_reaches", 7, 1,
      "Lowmere was my home before it was a ruin, and I've got a bee in my bonnet about a floor.\n\nThere's an old woman down at Anchorhold who won't eat. She used to have a kitchen with a blue tiled floor, and her husband laid it, and he did it badly, and there was one by the stove that rocked. She's got a roof now, and she's got a bed, and she stands there of a morning with her foot out, feeling for it. "
      "I know that kitchen. I've been in it. The looters had it up last week, and they're hawking it round the Reach at a copper a tile. I want it back, all of it, and I want the one that rocks.",
      [fetch("lowmere_tile", 8), kill("Lowmere Rubblekin", 4, "shattered_reaches")],
      "You'll know the one. It's got a chip out of the corner, and gravy in the chip.",
      "That's the whole fish. We laid it last night while she was asleep, me and Dex and that big soft sergeant, in our socks.\n\nShe came out this morning and she stepped on it, and it went clonk. She stood there for ages, going clonk, clonk. Then she asked if there was any bread.", "second_opinion"),
    q("second_opinion", "Anchors Don't Wear Out", "ah_lysander", "anchorhold", 8, 1,
      "I told you that anchors don't wear out. It was the first thing that I ever said to you, and I was very sure about it, and I've been sure about it in front of three committees.\n\nI was wrong, they do. I've got it here, and I've checked it six times. I'd got it into my head that somebody had to be doing it, because that's a thing that you can stop. Some of it was somebody. But some of it's only that they're old, and nobody went round and looked after them, for a thousand years, because we'd all agreed that they didn't wear out. "
      "So I'm going to go round and look after them. I've bought some overalls. I need sound crystal to patch with, and there isn't a pylon on the Reach that'll let me near it.",
      [fetch("good_crystal", 6), kill("Shard Drone", 5, "shattered_reaches")],
      "Give it a flick. If it rings then I want it, and if it goes 'tock' then leave it there.",
      "It's holding up. It's the ugliest job that anybody's ever done, and the Warden asked me if I'd used porridge. It's holding, though.\n\nThere are four thousand anchors. I did one on Monday, and I've done one today. I've worked it out, and I'd rather not tell you what it came to.", None, POOL="reach"),
    # ------------------------------------------------------------------------------------------------ the Crownlands and the light
    q("hedge_school", "The Hedges Have Opinions", "cl_gardener", "crownlands", 19, 1,
      "My house went off to the city and left me with the gardens. I told you I'd kept the paths open. I've gone and done something else now, and I'd like you to tell me if I'm in trouble.\n\nThere's a topiary bear in the west walk, and it kept getting out. So I stopped cutting it back into a bear. I thought, let's see what you want to be. I gave it a year. It's a boat! It's got a sail. It's been going up and down that lawn in the evenings, very slowly, and the swans have started to follow it. "
      "The others have all heard about it. There's a peacock who wants to be a staircase. They've got hold of my shears, and they're doing it to each other, and it's not going well.",
      [fetch("bent_shears", 6), kill("Honeyguard Wasp", 5, "crownlands")],
      "Don't try to reason with the hedge wyrm. He's always wanted to be a hedge wyrm.",
      "I'll take those, and I'll go round myself, and I'll ask them one at a time. There's no hurry. There's nobody coming to look.\n\nThe family wrote. They want to know if everything's as they left it. I've written back, 'Not a leaf.' It's quite true, if you think about it.", "founders_feet"),
    q("founders_feet", "They've Stopped at the Gate", "cl_monument_keeper", "crownlands", 21, 1,
      "I polished the founders for forty years, and then they got down and walked. You helped me with that. I'd got fond of them, and I didn't like to see it.\n\nThey've come back. It's not to their plinths. They're standing at the north gate, eleven of them, in a line, and they're facing the Ascendancy's garrison. They aren't doing anything. They've been there for four nights. I went along with my cloth, and I did their feet, because somebody ought to, and there's writing on the soles. I never knew. I'd never seen the bottom of them. It says, 'This is for everybody.' "
      "The garrison's sent for hammers. I can't fight a garrison. I've got a cloth.",
      [kill("North Gate Sentinel", 7, "crownlands"), kill("North Gate Warden", 5, "crownlands")],
      "Go round behind the third one. He's got a big cloak, and you'll not be seen till you're on them.",
      "They've gone back up. I heard it in the night, eleven thumps. They've each of them got it wrong, they're all on the wrong plinths.\n\nI'm not going to move them. I've turned the name plates round to match. The First Founder's now a lady with a goose.", None, POOL="crown"),
    q("ring_accounts", "What the Beacon Said Back", "cr_signaller", "coffer_ring", 20, 3,
      "I send the flashes, and I write down what they send back. I've got nineteen years of it in boxes. It's numbers, mostly. I told you once that I wasn't sure what I'd been writing down.\n\nI had a cold last month, and I couldn't sleep, so I read them. If you leave out the Ascendancy's lot, there's something left over. It's every sixth night, at the same time, and it's very faint, and it isn't coming off a skiff. It's coming off the Wrack Shore, and there's nobody there. It says, 'Your light is a little to the left tonight.' "
      "It's been saying that for nineteen years. It's been *helping*. I've gone and looked, and I couldn't get within half a mile of it for the rocs.",
      [kill("Wrack Roc", 7, "coffer_ring"), kill("Squall Wraith", 5, "coffer_ring")],
      "It's sixth night tonight. I'm going to send it something back. I've been trying to think what.",
      "I sent, 'Thank you. Who is it?' and then I had to sit down.\n\nIt was ages. Then it said, 'I used to have your job.' And then it said, 'Up a bit.'"),
    # ------------------------------------------------------------------------------------------------ the Fields and the dark under them
    q("prize_marrow", "Best in Show", "tf_furrow_miller", "tilting_fields", 24, 1,
      "The fair's back on, and I've been made a judge. It's a poisoned chalice, is judging. I did the marrows in the year that you came, and there are two sisters in Bracewell who still cross the road.\n\nI've got a scheme. It's the bread that everybody minds about. So this year, everybody's to bake with the same flour, and then there can't be any argument. It wants to be the best that there is, out of the Long Furrows, and I had nine sacks of it put by, and the weevils have had the lot. They've not eaten it. They've got it stacked up in the bottom field in a very nice pyramid. They're storing it. "
      "I respect that, but I've got forty bakers coming on Saturday.",
      [fetch("weevil_corn", 7), boss("Champion Hogsworth", "tilting_fields")],
      "Hogsworth's on the pyramid. He's not in the show this year, and he's taken it hard.",
      "It's all gone off beautifully. I gave it to both of the sisters.\n\nThey've joined forces. They're not speaking to *me* now, but they went home arm in arm, and I consider that the finest piece of judging of my career.", "the_low_side"),
    q("the_low_side", "The Low Side of the Orchard", "tf_orchard_widow", "tilting_fields", 25, 1,
      "I told you that I'd pick these trees until they slid off the edge. Well, we've had a bit of a surprise.\n\nThe low side went, in the big wind. It was nine trees, with the ground still on. I watched it go, and I waved, I don't know why. I thought that that'd be the end of it. Then Tuesday last, a pear came up. It came *up*, out of the cloud, in a basket, on a rope, and there was a note with it. It said, 'Yours, I think. There are plenty more. They're doing nicely on our side.' They landed in Lanternhang's net! "
      "He planted those. I want to go down and see them. I'm seventy-one, and I'll be going in a basket, and there are mantises all the way along the edge.",
      [kill("Orchard Mantis", 7, "tilting_fields"), kill("Pearbore Beetle", 6, "tilting_fields")],
      "I've packed a clean blouse, and I've packed his pruning knife. I shan't look down.",
      "They've put lamps in them! They've got little lamps all through the branches, because there isn't any sun. The bairns down there had never seen a tree with anything on it.\n\nI showed them how to twist. I've been asked back for the picking. I've got two orchards, now, one the right way up.", "in_the_net", to="lh_ladderwarden"),
    q("in_the_net", "Everything That Falls", "rd_catch_keeper", "rootdark", 26, 1,
      "Everything that falls through the Drop lands in my net. I sort it into piles. I've done it for thirty years, and you know what the piles are, there's carts, there's crates, there's boots. I've one that's only left boots.\n\nI've had to start a new one. It was the pears that did it. Nobody's ever wanted anything back before, you see. I'd got it into my head that once a thing had fallen, it was finished with. Now I've a heap here with string on it, and bows. I've got a doll with a note pinned to it. It's all things that somebody was just about to give to somebody. "
      "It's a good half of it that I haven't got. The harpies are lined with it, and the Gnawers like the paper.",
      [fetch("caught_thing", 7), kill("Mat Gnawer", 5, "rootdark")],
      "Don't look inside of them. I'd a peep in one, and I had to go and have a lie down.",
      "That's sixty-one parcels, and there's a name on forty-four of them. The basketmaster's taking them round. She's got a list, and a hat.\n\nSome of them are nine years late. She had a man on the Reach yesterday who opened his, and it was a wooden horse, and he's thirty. He rode it round the yard.", None, POOL="drop"),
    q("last_oath", "I, Merrit", "lh_warden_widow", "lanternhang", 29, 2,
      "My husband carried the last warden's lantern into the Hollow, and it came back up the rope by itself. I've had it on my table ever since, and it's never gone out. I've never put any oil in it.\n\nI've been to see Edric. He's the only one left who took the oath, and he said that he couldn't teach anybody to be a warden. I said, 'I'm not asking you to teach me, I'm asking you to hold the book.' I said it last night, on the root, in my good shoes, with my own name in it. I'm fifty-three, and my knees hurt. "
      "Old Halric's down there by himself, holding that hall, and he thinks that he's the last. I'm going to walk in and tell him that he isn't. I'd like you to go in front for the first bit. I'm not a fool.",
      [kill("Wardenbane Gnawer", 7, "rootdark"), kill("Hollow Echo", 5, "rootdark")],
      "It's got brighter, hasn't it? It's not just me?",
      "He was asleep, sat up, with his sword across his knees. I put the lantern down by him, and he woke, and he saw it, and he said, 'You took your time, Hollin.' He thought that I was my husband.\n\nI said, 'Yes, I'm sorry, I'm here now. You go to bed.'\n\nThis was in with the shields. Halric says that it's yours, and that he doesn't want to hear about it.", None, POOL="oath"),
    # ------------------------------------------------------------------------------------------------ the storm, the cold
    q("priyas_kettle", "One Rod, One Kettle", "rh_earthborn", "rodhaven", 30, 1,
      "I'm the only person on this rock who knows what these rods do, and I've spent five years explaining it to people, with diagrams. They nod at me, and they still leave a saucer of milk out for the lightning.\n\nSo I've given up on diagrams. I'm going to make tea. I've got a kettle, and I've got forty feet of cable, and I've got the biggest battery that anybody's ever built, or I'll have it as soon as I can get enough good glass. If I can catch one bolt, and keep it, then I can boil that kettle for eleven years. I'd like to see them leave milk out for *that*. "
      "It's got to be the clear sort. The cloudy ones go off.",
      [fetch("clear_glass", 7), kill("Charged Boar", 5, "stormbelt")],
      "When I say that they go off, I do mean my eyebrows.",
      "Stand on the rubber mat, please, there's one coming.\n\nThat's a cup of tea. That's a cup of tea, out of the sky! The whole street's come out to look.\n\nHannelore's asked me if it'd run a lamp. Then she asked me if it'd run a pump, for the terraces. I hadn't even thought of that. I only wanted a cup of tea.", "borrowed_coal"),
    q("borrowed_coal", "Coal Thieves", "kw_tentwarden", "kindlewatch", 31, 1,
      "I speak for the tents. I've shouted at that steward about coal every week for five winters, and we've got to the point where we have it over breakfast. She does me an egg.\n\nIt's the thieves. We've been hitting them for years, haven't we? You've hit a good few. One of mine followed a trail home last week, a little lad, he's nine, he thought it was his cat. They've got a hole in the ice with thirty of them in it. There are babies in there. They aren't stealing it to sell. I'd never thought to ask, and neither had you. "
      "I'm not soft. There's a gang of them that takes it off the rest and burns it for sport, and you can hit those until your arm drops off. But whatever you get back off them's going down that hole, and I'm carrying it.",
      [fetch("warm_coal", 6), kill("Coal Thief Firestarter", 6, "stonefallen")],
      "Their boss is still the same one. Don't you believe a word that she says about her back.",
      "They thought that I'd come to smoke them out. There was an old one stood up in front of the others with a spoon.\n\nI put the sack down. I said, 'It's Thursdays, and you'll queue like everybody else.' They're in the outer ring now, next to the Welshman. He's teaching them hymns.", None, POOL="cold"),
    q("sung_over", "Sung Over", "kw_kharad_elder", "kindlewatch", 34, 2,
      "I was young when they still sang over the chains. I told you that. I said that nobody'd done it for a long time, and I said it sadly, and you went away and killed a great many things for me, and I was very grateful.\n\nI had a visit from your steward's little girl. She said, 'Do you know the words?' I said that of course I did. She said, 'Then why don't you do it?' I'd an answer. I opened my mouth, and I couldn't find it. "
      "There've been Kharad standing on those Steps for three hundred years, stuck fast, and I've walked past them, and been sad. I'm going to go up there tonight and sing. I'm very out of practice. It'll wake everything else first, that's how it goes, the cold things don't like it. I shall need to get to the end of the second verse.",
      [kill("Breath Wraith", 7, "stonefallen"), kill("Rimeborn Shardling", 7, "stonefallen")],
      "I'm told that I'm flat. There's nobody left who'd know.",
      "The one with the broken hand looked at me. He only looked. The ice came off one of his eyes, and he looked at me, and he said, 'You're flat.'\n\nI've never been so happy in all my life. I'm going up again tomorrow.", None, POOL="cold"),
    # ------------------------------------------------------------------------------------------------ the war
    q("ribbons", "A Name on the Back", "wr_veyr_prisoner", "wardenrise", 37, 1,
      "You're staring at me. You did that the last time as well, but I've had the ropes off since then, and it's ruder now.\n\nI'll tell you why I'm still here. I could've gone. They've left the window open for a year. I've been sewing. It's a thing that we do, we put a ribbon on the spear, and there's a name on the back of it, and it's whoever'll cry. When one of us goes down in that trench, your people take the spear for the iron, and they throw the ribbon in the mud. So somebody's mother's up there on the cliffs, waiting to be told, and nobody's going to. "
      "The surgeon's said that he'll let me have a mail kite. I need you to bring me the ribbons. You'll be killing them anyway, I'm not a child. You could just pick them up.",
      [fetch("veyr_ribbon", 8), kill("Bone-Picker Vulture", 5, "veyrward_march")],
      "If there's one that says 'Skirra', then don't show it to me until I'm sitting down.",
      "That's eight, and I can do them tonight. I put where, and I put when, and I put 'It was quick.' I've put that on all of them.\n\nThe Commander came by. She didn't say anything. She'd got a box with her, and it was ours, the letters that come here for the ones on this side who can't get them. She put it down next to mine, and she sharpened my pen.", "notched"),
    q("notched", "Where You'd Only Find It If You Knew", "rb_riveter", "ribhold", 41, 1,
      "The flagship took my hand. I told you about it, and then you went and did something about the flagship, and I bought you a drink. We never talked about the other thing.\n\nI was the one who hung those plates. I'd put a notch in one rivet out of every fifty. It's just a little one, it's inside, you'd only find it if you knew. A plate that's hung on those is good for about three years, and then it isn't. I did it for nine hulls. I was very angry. Well, it's been about three years. They aren't all warships now. The Guild got two of them back, and they're carrying people. "
      "I've told the Skymaster, and he's got them down. But they're putting my old plates in the new hulls, over on the slips, and the machines don't know the difference. I want every one of those rivets.",
      [fetch("true_rivet", 8), kill("Slip Enforcer", 5, "drydock_reach")],
      "I did good work, that's what makes me so cross. You'll have a job seeing them.",
      "That's the lot. I kept count. I never told anybody, but I kept count.\n\nI'm going to go and tell the Guild what I did. Rosalind says that she's coming with me, and Adair says that he'd always known, he'd found one the first week. He never said a word. He'd just written the dates on his calendar.", None, POOL="yard"),
    # ------------------------------------------------------------------------------------------------ the high sky
    q("long_note", "One Long Note", "ce_whale_watcher", "celestial_expanse", 50, 1,
      "I've got eleven years of whales, now. There were the ones off Maui, and then there are these. I used to think that I was the luckiest woman in two worlds. I still think so, but I've got a problem.\n\nThey've stopped answering me. I play them the old recordings, the humpbacks. They always used to come over. Last spring they started to go quiet, and look at each other, and move off. And then I was listening to it myself, late, and I'm an idiot. It's a song from one place, from one winter. They'd *learned* it. They've had it for years. I've been playing them the same record since I got here. "
      "They've made a new one. They leave it in the stones, did you know that? The rays pick them up. I'd like to learn to say something that's this year's.",
      [fetch("whale_song", 7), kill("Rift Crawler", 5, "celestial_expanse")],
      "Hold them against your teeth if you want to hear it properly. I know that it looks silly.",
      "I've got it. It's one long note, and then a gap. That's all it is. I tried for a week to work out what the note meant.\n\nIt's the gap. You're supposed to put something in it. They've left a gap, and it's exactly as long as one of *mine*.", "burn_after"),
    q("burn_after", "Recipe for Soup", "ab_archive_clerk", "ascendant_bastions", 55, 1,
      "I copy everything before I burn it. I'm not brave. I've got four trunks full under the coal, and I've memorized where I've put them, and I still wake up every night thinking that I can smell smoke.\n\nI want to tell you what's in them. Everybody thinks that it's secrets. Some of it is. But they've had me burning everything that came out of the eastern houses, and do you know what most of it was? It was recipes. It was somebody's sums, and a child's drawing of a dog. I've got nine hundred pages about jam. They weren't frightened of what those people knew. They just wanted there not to have been any. "
      "They've started doing it themselves, without sending it to me, because I've been slow. I need you to get between those pages and the fire.",
      [fetch("banned_page", 8), kill("Cinder-Script Wisp", 5, "ascendant_bastions")],
      "If it looks as though it doesn't matter, then that's the one that I want.",
      "It's the soup. I made it. I don't cook, I made it in a coal scuttle, on my break. It wants a good deal more salt.\n\nThere was a house in the east, and it had a kitchen, and this was what it smelled of. Nobody alive knew that until about ten minutes ago. Would you like some?", None, POOL="censor"),
    q("the_unsent", "The Wrong Side of the Gangway", "wc_marcus_greer", "ascendant_bastions", 57, 3,
      "I weld warships for people who think I'm a clever monkey, and I've been doing it for a long time, and I've gotten real good at not hearing things.\n\nThere's a kid. He's a lieutenant, he's got the boots and everything, and he comes down on the night shift and sits on an oil drum. He's called Teague. He doesn't talk, he just watches me work. Last night he says, 'If somebody wanted to walk off this rock, which way would he go?' I kept my mask down. I said, 'I wouldn't know, sir, I'm just the help.' And he nodded, and he left his gloves. "
      "He's going tonight, and they know about it. There's a Provost called Isaura Venn, and she's got a squad on the causeway, and she's going to make a thing of it, with drums. I can't be there. I've got a seam to finish. But I figured that you go for walks.",
      [fight("the_drumhead", "Go for a walk on the causeway, outside Aurelion's road")],
      "I didn't say anything. I'm just the help.",
      "He made it to the soup kitchen, in the city. Mother Marsh put an apron on him. He's peeling, he's terrible at it.\n\nI've still got his gloves. They're real nice. I've been wearing them on the gun carriages, and you know something? My seams have got a whole lot worse.", None, POOL="causeway"),
    q("the_last_green", "Not the Last", "ff_gardener", "fading_firmament", 58, 1,
      "Every garden on this island went grey but the one tree. I come out every morning to see if it's still green. I've told everybody that it's the last, and they come and stand under it, and take their hats off. It's got quite a crowd, on a Sunday.\n\nI don't want it to be the last. Everybody's so *moved*. I'm a gardener! I don't want a monument, I want compost. It threw seed this year, for the first time, and I went to gather it, and there was hardly any left. The moths had been. They're drawn to it. They're as grey as everything else, and they've been carrying it off, and I found out what they're doing. "
      "They eat it, and for about an hour they go green. I can't say that I blame them. But I want it back.",
      [fetch("green_seed", 7), kill("Ash Puffball", 5, "fading_firmament")],
      "Keep them in your breast pocket, next to something warm.",
      "I've put them in every pot in Lastlight. I put them in boots. The Magistrate's got three in her filing cabinet.\n\nI don't suppose that they'll all come up. One will, though. I'm going to stand next to it, with my arms folded, and if anybody takes their hat off, I'll set the hose on them.", "eleven_children"),
    q("eleven_children", "The Test", "ff_child_minder", "lastlight", 59, 1,
      "There are eleven children in Lastlight. There are twelve, now! Sipho found her in a crate. I teach them their letters, and their sums, and how you tie yourself on.\n\nThey've set me a test. I'd told them all about the ground. I told them that it goes on for as far as you can walk, and that nobody has to tie themselves to anything. And Ruvo, he's eight, put his hand up, and he said, 'Miss, is that true, or is it like the dog that went to live on a farm?' "
      "I'd like to show them. We've got the skiff for a day, and a man with a carpet of real grass at the other end. I've got twelve children to take down that road, and there's an army on it. I'd like there not to be, just until teatime.",
      [kill("Column Legionary", 8, "fading_firmament"), kill("Column Storm Caller", 6, "fading_firmament")],
      "We'll be the ones singing. It's a very long song, and it's about a bus.",
      "They got off, and they stood on it, and not one of them moved. They wouldn't let go of the rail. Then the little new one sat down, bump, and she looked at her hand, and there was a worm.\n\nRuvo's asked if he can say sorry about the dog. I said that there *was* a dog. It's just that I'd rather not talk about him.", None, POOL="last"),
    q("what_she_taught", "What I Didn't Teach Her", "ff_orla", "lastlight", 60, 5,
      "I taught Maelis to read the anchors. You'll have heard me say so. You've put her down for me, and I asked you to, and then I sat with her until it was over. You've done that more than once, now. I don't understand how, and I don't need to. I've noticed that it hurts you less than it did. I don't like that.\n\nI've had time to go over it. I taught her everything. I taught her where each of them was weakest, and I was so proud of how fast she was. There's one lesson that I left out. I'd meant to do it the next term. I never told her that you're supposed to be afraid of it. "
      "There's a new general at the Moorage. He's never been taught at all, he's only got her notes. I want you to go through his marines, and I want you to be careful, and slow, and I'd like it if you were a bit afraid.",
      [kill("Moorage Marine", 8, "fading_firmament"), kill("Ascendant Battlemage", 6, "fading_firmament")],
      "Come back and tell me how it was. I don't want the number, I want to know how it was.",
      "Your hands are shaking. I'm sorry, but that's good. Sit down here, and I'll do the kettle.\n\nThis was to be hers, on the day that she finished. I've never known who to give it to. I think that it's for somebody who can still be frightened after all that.", None, POOL="moorage"),
    q("nine_hundred_years", "The Shortest One in the Record", "au_plaza_herald", "aurelion", 55, 10,
      "Every proclamation for nine hundred years was read out from this step, and I've got them all by heart. The one that opened the gates to the ground was the shortest. It was four words. I told you so on the day that you walked in, and I've told you so on every one of the days that you've walked in since.\n\nI keep a tally, you know. It's a herald's habit. You've come through that gate, for the first time, eleven times. I've bowed at you on each of them. And it's been put to me by the council that there ought to be something for it, in the record. They've been at it for a month, and they've got it up to nine pages. "
      "I've read it. It's got 'whereas' in it. I'm not going to do it. You tell me what it should say, and I'll read that.",
      [say("still", "nothing", "gate")],
      "I've cleared the plaza. That's to say that there's a man with a broom, and he's promised to be quiet.",
      "It's read, then, and it's in the book. It's shorter than four words, near enough, so I'm calling that the record.\n\nThe man with the broom clapped. He says that he's been sweeping under me for thirty-one years, and that's the first one that he's followed.", None, POOL="herald"),
]

SPOTS = {}

TOPICS = {
    "kr_nine_hundred_years": {
        "still": ("\"We're still here, hello.\"", "The herald draws himself up, and he fills his chest, and he says it to nine hundred years of empty plaza as if it was a crown. It comes back off the far side of the ring a moment later, quite clearly. \"Hello,\" says Aurelion."),
        "nothing": ("\"Carry on, everybody.\"", "He thinks about it, and his mouth goes crooked at the one end. Then he turns to face the city, and he tells it so. Up on the second ring a window opens, and somebody shouts down that they will."),
        "gate": ("\"Leave the gate open.\"", "He stops smiling. He turns right round, so that he's facing the gate, with his back to the council house, and he reads it out to the hinges. You hear the gatewarden put her keys down on a table."),
    },
}

FIGHTS = {
    "the_drumhead": dict(zone="The Ascendant Bastions", door="Aurelion", level=57, waves=[["Bastion Legionary", "Ascendancy Storm Caller", "Causeway Construct Hound"], ["Provost Isaura Venn", "Bastion Shield Drone"]], where="the causeway, outside the road to Aurelion",
                         intro="There are two drums, and a very young man standing between them with no gloves on. The Provost's got a paper in her hand, and she's smoothing it flat. \"We've an audience,\" says Isaura Venn. \"I'd hoped for one.\"",
                         between=["\"You'll do as well as he would,\" she says, and she hands the paper to a drummer, and she draws. Behind her the young man looks at the open road, and then he runs."],
                         won="One of the drums has rolled off the edge. It booms every time that it hits something, all the way down, for a very long time."),
}
BOSSES = {
    "Provost Isaura Venn": ("humanoid_warrior", 57, 2.1, "ae_officer", "boss", "arcane", ["By the Book", "Drumhead Verdict", "Reads You the Charge"], "Sentence to Be Carried Out"),
}
TUNE = {"the_drumhead": (1.0, 1.0)}
BOSS_TUNE = {"Provost Isaura Venn": (1.9, 1.1)}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "reach": (11, [("Tile That Rocks", "neck", "of the Bear", None, S), ("Surveyor's New Overalls", "chest", "of the Monkey", _a("leather"), A), ("Crystal That Rang", "ring", "of the Owl", None, I)]),
    "crown": (24, [("Boat-Shaped Clipping", "neck", "of the Prophet", None, H), ("Lady With a Goose", "off_hand", "of the Sorcerer", None, I), ("Polishing Cloth Bandolier", "waist", "of the Tiger", _a("leather"), A)]),
    "drop": (29, [("Left Boot, Best of Thirty Years", "feet", "of the Tiger", _a("leather"), A), ("Nine Years Late", "ring", "of the Prophet", None, H), ("Pruning Knife From Both Orchards", "main_hand", "of the Champion", _w("axe_1h"), S)]),
    "oath": (32, [("Lantern That Wanted No Oil", "off_hand", "of the Prophet", None, H), ("Good Shoes on the Root", "feet", "of the Sorcerer", _a("cloth"), I), ("Hollin's Shield Strap", "waist", "of the Champion", _a("mail"), S)]),
    "cold": (36, [("Mitten Off a Sack of Coal", "hands", "of the Prophet", _a("cloth"), H), ("Second Verse", "neck", "of the Champion", None, S), ("Queue-Like-Everybody Cloak", "back", "of the Tiger", _a("cloth"), A)]),
    "yard": (43, [("The Fiftieth Rivet", "ring", "of the Champion", None, S), ("Sharpened Pen of the Wardenrise", "ranged", "of the Sorcerer", _w("wand"), I), ("Ribbon With No Name Yet", "neck", "of the Tiger", None, A)]),
    "censor": (57, [("Coal-Scuttle Ladle", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Nine Hundred Pages About Jam", "off_hand", "of the Sorcerer", None, I), ("Soot-Sleeved Jerkin", "chest", "of the Tiger", _a("leather"), A)]),
    "causeway": (59, [("Lieutenant's Real Nice Gloves", "hands", "of the Champion", _a("plate"), S), ("Worse-Seam Torch", "ranged", "of the Sorcerer", _w("wand"), I), ("Terrible Peeler", "main_hand", "of the Tiger", _w("dagger"), A)]),
    "last": (61, [("Seed From the Filing Cabinet", "ring", "of the Prophet", None, H), ("Twelve-Child Tether", "waist", "of the Champion", _a("plate"), S), ("Song About a Bus", "neck", "of the Sorcerer", None, I)]),
    "moorage": (63, [("Ring for a Finished Student", "ring", "of the Sorcerer", None, I), ("Hands That Still Shake", "hands", "of the Tiger", _a("leather"), A), ("The Lesson She Left Out", "off_hand", "of the Prophet", None, H)]),
    "herald": (60, [("Shortest Proclamation", "neck", "of the Champion", None, S), ("Plaza Sweeper's Staff", "two_hand", "of the Sorcerer", _w("staff"), I), ("Herald's Eleventh Bow", "waist", "of the Tiger", _a("leather"), A)]),
}
