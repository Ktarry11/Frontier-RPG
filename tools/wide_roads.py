"""Wide roads: the plaguelands, the pass, the steppes, the boughs, and the other places that had nothing new to say to somebody who's come round again. The fifteenth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. The first time, everybody out here was asking you to help them hold on. They've held on. Now they've got the harder question, which is what you do the morning after that, and a fair few of them have been putting it off until somebody they know walks up the road.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "wr_", "climb_wide_roads", "WIDE ROADS"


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
    "saw_file": ("Scarlet Saw File", "It's worn smooth in the middle, where a thumb goes.", ["Scarlet Sawyer", "Scarlet Lumberjack"]),
    "seed_wheat": ("Handful of Clean Seed", "You wouldn't think it, looking at who was carrying it.", ["Felstone Ghoul", "Dalson's Ghoul", "Dalson's Skeleton"]),
    "farm_gate": ("Hinge Off a Farm Gate", "It's been oiled, and lately.", ["Marris Farmhand", "Stead Crow"]),
    "manor_spoon": ("Ashbury's Teaspoon", "It's got his crest on it, and somebody's tooth marks.", ["Ashbury's Footman", "Cursed Noble"]),
    "clan_verse": ("Knotted Cord", "Each knot's a word. The end of it's been chewed off.", ["Grosh'gok Brute", "Grosh'gok Two-Face"]),
    "same_button": ("The Same Button", "You've picked up four of these, and they've all got the same scratch.", ["Three-Age Wolf", "Many Moments", "Flicker Hound"]),
    "wind_bone": ("Whistling Bone", "It only plays the one note, and it's a bit flat.", ["Winterfall Shaman", "Winterfall Ursa"]),
    "blue_scarf": ("Blue Scarf, Scorched", "There was a knot in it once, and somebody meant it.", ["Kurgan Archer", "Kurgan Wight"]),
    "lost_mail": ("Washed-Up Letter", "The ink's run, but you can still tell that it starts with 'Dear'.", ["Salvage Cutthroat", "Rimwater Makrura"]),
    "gull_ring": ("Ring Off a Crab", "It was wearing it.", ["Gull-Eater Crab", "Rim Eel"]),
    "silk_rung": ("Coil of Stalker Silk", "It sticks to everything but itself.", ["Silkwood Weaver", "Silkwood Stalker"]),
    "salt_news": ("Knot of News", "It's a bit of cord that's been tied by somebody in a hurry.", ["Post Digger", "Post Scuttler"]),
    "madder_root": ("Root That Bites Back", "It's red all the way through. You can't get it off your hands.", ["Madder Root, Dug Up", "Picker With Red Hands"]),
    "stone_scale": ("Scale of Serpentine", "It's green, and it's cold, and it's still got a bit of a wriggle in it.", ["Serpentine Eel", "Malachite Ray"]),
    "pipe_reed": ("Pipe Reed", "The dead cut them better than anybody.", ["Barrow Shade", "Arathor Revenant"]),
    "burl_chip": ("Chip of Living Burl", "It's warm on the one side, where the sun was.", ["Redwood Ancient", "Bark Beetle"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ the far north
    q("stand_in_the_room", "Standing in the Room", "wpln_pf_sister", "pale_watch", 56, 1,
      "I've got two hundred names in the chapel book now. People bring me them. They've heard that there's a woman who used to stand in the room, and that she'll write down whoever you tell her.\n\n"
      "On Sunday a boy came in out of the trees, and he'd got a red coat on. He's only nineteen. He's been standing in the room himself since the spring, holding the lamp, and he'd like to know how I walked out of it. I told him that I put one foot in front of the other, and that wasn't any use to him, because he'd already done that part. He's asleep in the back pew. There'll be Inquisitors out looking for him by tonight, and I'd like them not to get as far as the chapel door.",
      [kill("Hearthglen Inquisitor", 6, "western_plaguelands_north"), kill("Scarlet Sentry", 5, "western_plaguelands_north")],
      "If he wakes up, I'll tell him that you've gone for a walk.",
      "He slept right through it. He's had some soup, and he asked if he could see the book.\n\nHe read it standing up. Then he asked me for the pen, and he wrote for an hour and a half, and he never had to stop to think. He'd remembered all of them.", "bernat_file"),
    q("bernat_file", "A Trade That Isn't That One", "wpln_pf_watch_captain", "pale_watch", 56, 1,
      "Sister Amalie wants me to find work for a deserter. I said that I've got a wall to mend and a stove that wants wood, and does he know which end of a saw to hold? He does, as it happens. He was four years in the lumber camp before they gave him the coat, and he liked it there. It's the only thing that I've heard him say without looking at the floor.\n\n"
      "He says that you can't do anything with the saws that we've got. They've been sharpened by somebody who hated them. The camp's got good files. They won't be missed, seeing that nobody up there's cutting anything that needs cutting. Mind the foreman, too. He's the one who picked out the boys for the Inquisitors, and he used to choose the ones who worked well.",
      [fetch("saw_file", 7), boss("Foreman Harrow", "western_plaguelands_north")],
      "I'm told that you blow on it, and then you listen to it. I don't know. I was a clerk.",
      "Do you hear that? He's had the big saw singing since breakfast. My whole watch has come out to have a look.\n\nHe asked me what he should write down for his name, for the wages. He'd got it wrong the first time. He'd put his number.", None, POOL="sawdust"),
    q("clean_seed", "Something That Grows", "wpl_bulwark_apothecary", "bulwark", 53, 1,
      "I've made a mistake, and I'd like it kept quiet. I was after a poison that would only take the plague and leave the soil. I had it in a dish on the window sill, and I forgot about it, because there was a letter from my sister. It's come up. It's *wheat*, it's a whole ear of it.\n\n"
      "I don't know what to do with it. I've been in this trade for thirty years, and I've never had anything come up before. I want to put in a proper bed of it behind the tents, where the Executor won't see. For that I'll need seed that was in the ground before the cauldrons were, and there isn't a barn standing. The dead on those two farms have still got it in their pockets, though. They were sowing when it took them.",
      [fetch("seed_wheat", 8), kill("Felstone Cauldron Lord", 3, "western_plaguelands_south")],
      "If anybody asks you, then it's a weapon.",
      "There's a row of it! It's this high. I go out in the night and I look at it with a lamp.\n\nThe Executor found it. She stood there for some time, and I'd got a speech all ready. She told me that I'd planted it too close together. Her people were farmers.", None, POOL="seedbed"),
    q("cannot_unstitch", "Same as Usual", "wpl_bulwark_surgeon", "bulwark", 57, 3,
      "I've had the same arm on my table four times. It's Private Coyle's. It comes off at the elbow, I put it back, he thanks me, and he goes out there and he gets it pulled off again. Last week he brought it in under the other one, and he said, 'Same as usual, sir.'\n\n"
      "I didn't care for that. I'm a good surgeon. I don't want there to be a usual. It's the big ones in the fields that do it, they take hold and they don't let go, and there's a thing at the Writhing Haunt that they call the Mother that sends out more of them. Would you see to that? In the meantime I'm going to do the job properly, with the good thread, and it'll take me all night, and he can sit still for once in his death.",
      [kill("Haunt Banshee", 6, "western_plaguelands_south"), boss("Mother of the Haunt", "western_plaguelands_south")],
      "I'd been saving the good thread. I can't think what for.",
      "I put forty stitches to the inch in that. You couldn't get a hair through it. He held it up to the lamp and he bent all of the fingers, one after another.\n\nHe came by this morning with nothing wrong with him. I didn't know what to do with my hands. He'd brought a pack of cards.", None, POOL="coyle"),
    q("west_and_back", "West to the River and Back", "epl_cg_outrider", "lights_hope_chapel", 57, 1,
      "The horse has worked it out before I did. We've been riding west to the river and back since before you first came through here, and on Monday we got to the river and she didn't stop. She walked straight in up to her knees and she stood looking at the other side.\n\n"
      "I got to thinking that I've never been told *not* to cross it. I only ever turned round because the fellow before me turned round. There's a farm road over there, on the old map. It runs right up past the Marris place, and there's gates on it. If I could get them hanging straight, then somebody could take a cart down there. I don't know who. You've got to have the road first, and then they come.",
      [fetch("farm_gate", 7), kill("Plague Hound", 6, "eastern_plaguelands_west")],
      "She'll be all right. She's braver than I am, she's just never said.",
      "I've hung five of them, and they all shut. I went through and I shut every one of them behind me, like my father taught me.\n\nThere was a cart on it this morning. It was only the one, and it was only old Greta, going to see if there were any onions. She'd left all the gates open.", None, POOL="gates"),
    q("greta_onions", "Onions", "epl_cg_innkeeper", "lights_hope_chapel", 58, 2,
      "It's true, I left the gates open. I'd got my arms full. There *are* onions! They've been there the whole time. That field's been going to seed every year since the bells stopped, and nobody's been down there to look, because of what's sitting in it.\n\n"
      "They're terrible little things. They're about the size of a marble and they'd make a stone cry. I had one raw, standing up, in the road, and I thought about my mother's kitchen so hard that I had to hold on to the cart. I want the rest of them. There's the crows to get past, and there's spiders come down out of the wood, and there's old Marris. He was always funny about people in his field. I'd ask him, but he's not been himself.",
      [kill("Stead Crow", 5, "eastern_plaguelands_west"), kill("Plaguewood Spider", 5, "eastern_plaguelands_west"), boss("Old Marris", "eastern_plaguelands_west")],
      "Tell him that it's Greta, and that I'll leave some in for next year.",
      "Come in, and shut that door. Do you smell it? That's butter, and that's onions, and I'm not putting anything else in it, I don't care who asks.\n\nThere's grown men crying all down that table, and they're blaming it on the chopping. I did the chopping two hours ago.", None, POOL="onions"),
    # ------------------------------------------------------------------------------------------------ Tirisfal, and the lake
    q("pell_gate", "A House Wants People in It", "wt_coldhearth_watcher", "brill", 8, 1,
      "I told you that the hall was a house now, instead of a household. I was quite pleased with that. I thought about it for the rest of the week, and then it started to bother me, because a house wants people in it.\n\n"
      "I've asked about. There's a family in Brill, there's six of them, and they've only been dead since the summer. They're in the one room, and the youngest's got a cough that he won't put down. I've aired the beds. I've got a fire going in the kitchen, for the look of it. Now it's only the garden. There's still some of the old ones wandering about in it, they come up to the windows, and I don't want the first thing that those children see to be somebody's face.",
      [kill("Rattlecage Skeleton", 6, "western_tirisfal"), kill("Rotting Dead", 6, "western_tirisfal")],
      "Go round by the pump. I've just done the steps.",
      "They're in, all six of them! They've been up and down those stairs all day long, and it sounds like horses. The mother stood in the hall, and she said that it was too big, and then she took off her hat.\n\nThey've asked me who sits at the head of the table. I said that I only watched the gate. They'd set a place for me anyhow.", None, POOL="coldhall"),
    q("quillon_net", "Three in the Bucket", "wt_shore_fisher", "western_tirisfal", 9, 2,
      "I caught one! It was a week ago today. It was a perch, about as long as your hand, and it had both of its eyes. I put it straight back. I've been fishing off this shore for nineteen years, and I hadn't got the first idea what you do next.\n\n"
      "I went and told Harl's widow. She's a hard woman to make laugh. She said, 'You bring me three of them, Quillon, and I'll cook them, and you can stop bringing me that rock.' So I need three. They've come back because the water's cleaner, but the Vile Fins have noticed it as well, and they're out there with nets now, and they aren't putting any of them back.",
      [kill("Vile Fin Puddlejumper", 6, "western_tirisfal"), kill("Vile Fin Minor Oracle", 4, "western_tirisfal"), kill("Stillwater Lurker", 3, "western_tirisfal")],
      "I've borrowed a clean shirt. Don't say anything about it.",
      "There were three of them in the bucket by noon, and I walked up to Brill with a cloth over it, and I was that nervous that I went past the door.\n\nNeither of us can taste a thing, you know. We ate every scrap. She got out the good plates.", None),
    q("ysolde_ends", "What Comes After Counting", "et_cult_warden", "undercity", 11, 1,
      "I was sent up that hill to watch, and then I counted, and I counted them for so long that I got to know them. There's one who's late every morning. There's one who hums. I knew which of them had a bad knee.\n\n"
      "Last night there were thirty-one lamps up there, and I found that I'd been hoping for thirty-two, because the one with the knee was missing. I'd been worried about him. I put my pencil down after that. I've come back down here to the city, and I'm no good for this any more. You'd better do it, and I'm going to find somewhere to sit where I can't see that hill.",
      [kill("Scarlet Zealot", 5, "eastern_tirisfal"), kill("Scarlet Bowman", 5, "eastern_tirisfal"), boss("Cult Overseer Thaddeus", "eastern_tirisfal")],
      "If there's one of them who's running the other way, and he's limping, then I'd let him run.",
      "There weren't any lamps. I went up there last night and I looked, and it was only a hill. I'd forgotten that it had such a nice shape to it.\n\nThere's an odd thing, though. There was a fellow went by down on the lake road at about four in the morning. He'd got no coat, and he was humming. I didn't write it down.", None, POOL="lamps31"),
    q("linnea_right", "Ghosts Directly Overhead", "et_deathguard_linnea", "eastern_tirisfal", 9, 3,
      "It's passengers to the left and ropes to the right. I've said that so many times that I said it in my sleep, and I don't sleep. Then somebody came back off the zeppelin yesterday, and he told me that he'd never been so glad to hear anything in his life. He'd been away for two years. He said that he used to lie there at night on the other side of the world and say it over to himself.\n\n"
      "I hadn't thought that anybody listened. I'd like to do it properly, now that I know. The ropes are chewed, and the lamp's out on the stair, and there are bats in the roof that come down on people's hats. It's not much of a welcome. Would you give me a hand to clear it?",
      [kill("Mangy Duskbat", 6, "eastern_tirisfal"), kill("Young Nightcrawler", 5, "eastern_tirisfal")],
      "I've got a new sign as well. I did the letters myself, so be kind.",
      "There's one coming in now. You stand there, you'll see. Look, they've all got their faces over the rail.\n\nPassengers to the left! Ropes to the right! And you mind your heads, my darlings, you're *home*.", None, POOL="gangway"),
    q("hask_pockets", "The Whole Way Round", "fenris_pier_warden", "fenris_isle", 19, 1,
      "I go to the hut with my hands in my pockets now. I've done it every morning since you were last here. And yesterday I got to the hut and I thought, well, what about past the hut?\n\n"
      "There's a path that goes round the whole island. My wife and I used to do it on a Sunday. It took us two hours, and it took us three if she'd brought the cake. I'd like to do it the once, all of it, from the pier to the pier. I'd not ask you to come with me. I only want the last of them off it, so that I'm not listening. I'd forgotten that you can walk and *not* listen.",
      [kill("Feral Worgen Stalker", 6, "fenris_isle"), kill("Rabid Wolf", 5, "fenris_isle"), kill("Tidewrack Crawler", 4, "fenris_isle")],
      "I've got the cake. I don't make it as well as she did, there's a knack.",
      "It was two hours and forty minutes. I sat down on the flat rock and I had the cake, and I told her all about it.\n\nThe tide was out. There's a bench at the north end that I'd clean forgotten. I made that bench.", None, POOL="island"),
    q("ashbury_table", "The Baron's Teaspoons", "bloodmoon_elder", "bloodmoon_village", 21, 2,
      "There's going to be a wedding. It's the miller's girl and Corwell's youngest, and it's the first one that we've had on this island since the moon went wrong. I've been asked to say a few words. I haven't said anything at a wedding in thirty years, and I keep on writing it out, and it keeps on coming out as a funeral.\n\n"
      "They want to do it properly, with a table. We haven't got one spoon that matches another. The Baron had four dozen, up at the house. He used to count them in front of us, at the harvest supper, in case we'd put one up our sleeve. I'd dearly love to see that girl stir her tea with one. Go and get them, and if he should come out to see who's in the drawer, then you can count *him*.",
      [fetch("manor_spoon", 8), boss("Baron Ashbury", "fenris_isle")],
      "Bring the sugar tongs, if you see them. I've always wanted to know what it felt like.",
      "She looked lovely. He'd got his boots on the wrong feet, he was that frightened.\n\nI stood up, and I'd got my bit of paper, and I looked at the pair of them, and I put it away. I said, 'Well, here we all are.' It went down very well. There were people who cried.", None, POOL="wedding"),
    # ------------------------------------------------------------------------------------------------ the pass
    q("hanna_seeds", "Baba Hanna's Beans", "dw_hanna", "deadwind_west", 57, 1,
      "I had my potatoes. I had them all winter, boiled, with a bit of salt, and I'm not dead, and the Corporal has stopped holding his box over my supper. So now I'm putting in beans.\n\n"
      "I don't need beans. I'll tell you something, I don't even like them. But my sister did the beans and I did the potatoes, for thirty years, and we never mixed up the rows. I've got her seeds. They were in the lining of my coat. I've had them since the day that I buried her, and I've been waiting for a good enough place, and I'm eighty-eight, and this is the place that I've got. The wolves are lying in it. They've got lumps on them, poor things, and they won't be told.",
      [kill("Tumour Wolf", 6, "deadwind_west"), kill("Fused Bat", 5, "deadwind_west")],
      "Take Kashtan with you, he likes to feel useful. Don't let him eat anything.",
      "They've come up, all of them but two. She always said that you put in two for the crow.\n\nThe Corporal came to look. He took his cap off. He told me that his grandmother had a garden as well, and then he went and he got a stick, and he put it in for them to climb.", None, POOL="potato", requires_quests=["dw_hannas_potatoes"]),
    q("grull_song", "What Comes After the Second Verse", "dw_grull", "deadwind_west", 57, 2,
      "The little one in me's remembered some of it. It came to him while we were washing. He sang it straight out, two whole verses, and I'd got soap in both of my eyes, and I stood there and I cried like a calf. The big one didn't say a word. He only wanted to know what comes next.\n\n"
      "We don't know. The clan kept its songs on cords, you tie a knot for every word. After the singing stopped, they used them to hold up their trousers. I've seen them, they're all still wearing it, and not a one of them can read it. I want to put it back together. It's got a third verse, I'm *sure* that it has.",
      [fetch("clan_verse", 8), kill("Chained Mauler", 5, "deadwind_west")],
      "It's in two parts. You'd need the two heads.",
      "It isn't sad! We'd thought that it'd be sad. It's about a goat. The third verse is about where the goat's got to, and the fourth one's about what the goat's *eaten*.\n\nThe big one's laughing. I've had him all my life, and I didn't know that he did that.", None, POOL="goatsong"),
    q("vessa_again", "The Same Four Buttons", "dw_vessa", "deadwind_east", 58, 1,
      "I've filed the same report nine times. I don't mean that it's a similar one. I go out to the middle of the pass, I see what I see, I come back and I write it up, and when I go to put it in the case, it's already there. It's in my hand. It's got the same blot.\n\n"
      "I've started leaving things out there, so that I'll know. I cut the button off my cuff, and I set it down on a rock. The next evening, I'd got my button back, and there was one on the rock as well. I've had four now. I don't mind the ghosts, and I don't mind the crows. I'd very much like to know which one of us been doing all this work, because if it isn't me, then she ought to be getting paid.",
      [fetch("same_button", 9), kill("Many Moments", 4, "deadwind_east")],
      "If you meet me out there, be civil. I've had a long week.",
      "That's thirteen of them, and there's the one scratch on every one. I've lined them up.\n\nI've written to the Dark Lady, and I've told her that I'd like to request some leave. There was a reply in the case already. It says that I've had it, and that I enjoyed it very much.", None, POOL="button"),
    q("ariden_morning", "What You Do in the Morning", "dw_ariden", "deadwind_east", 58, 2,
      "I slept the whole night through. I hadn't done that for forty years, and I'd forgotten how you stop. It was light when I woke up, and it was a different light, and I lay there and I thought, now what do I do?\n\n"
      "I never had a plan for the morning. I'd only ever thought as far as the lamp going out. So I had a wash. I swept the step. There's a stable down there below the tower, and there were forty horses in it, and I used to know all of their names. The lads are still in there, brushing away at nothing, and it's evening for them yet. I know what that's like. I'd like to go down and tell them that it's tomorrow, but there's a deal of things in the way that don't want it to be.",
      [kill("Spectral Stablehand", 6, "deadwind_east"), kill("Shard Wraith", 5, "deadwind_east")],
      "Tell them, 'That'll do, lads.' That's what the old groom used to say, and then they'd all go in for their tea.",
      "I heard it from up here. It went quiet, and then somebody laughed, and then a door shut.\n\nI've had my breakfast twice, I enjoyed it so much. What day would this be? Is it Thursday? I've always wanted to see a Thursday.", None, POOL="thursday"),
    # ------------------------------------------------------------------------------------------------ Felwood, Winterspring, Azshara
    q("clean_circle", "One Stake Further Out", "fn_talonbranch_druid", "north_felwood", 55, 1,
      "You'll see that I've moved the stakes. Go on, have a look, it's one pace on every side. I cleaned the same bit of ground every morning for eleven years, and every night it crept back in, and I'd got it into my head that this was the job. Then after you'd been, I got up one morning and there wasn't anything to clean.\n\n"
      "I didn't know what to do with myself. I stood there with my rake. So I moved the stakes. I'm going to do it again tomorrow, and the day after that, and I've worked it out, it'll take two thousand years to get to the edge of the forest. I've *got* two thousand years. Only there's ooze lying just where I'd like to put the next one.",
      [kill("Seepage Ooze", 6, "north_felwood"), kill("Jadefire Rogue", 5, "north_felwood")],
      "Wipe your feet when you come back in. I'm sorry, but I do have to say it.",
      "Come and look at this. That's two paces, and there's a fern on it. It put itself there. I haven't touched it, I'm scared to breathe.\n\nMarcus says that where he comes from, they'd have called this a lawn. He didn't make it sound like a very good thing.", None, POOL="stakes"),
    q("marcus_shift", "Handover", "fn_talonbranch_medic", "north_felwood", 55, 2,
      "I did nights in Toronto for nine years, and there's a thing you do at the end, it's called handover. You sit down with whoever's coming on, and you tell them who's in the beds, and what they need, and what you're worried about. Then you go home. I've been on shift here since the day I landed. There's never been anybody to hand over to.\n\n"
      "There is now. She's called Ilsera, she's an acolyte who walked away from the Council in the spring, and she's got better hands than I have. I want to give her a proper quiet night for her first one. You know that you can't ever say the word out loud. So would you go and make sure of it? They come through the trees at about two in the morning, as a rule.",
      [kill("Shadow Council Warlock", 5, "north_felwood"), kill("Jaedenar Hound Handler", 5, "north_felwood")],
      "Don't say it. Don't even think it. It's bad luck in every hospital there is.",
      "I slept for eleven hours. I woke up in a panic and I ran over there with one boot on, and she was sitting with her feet up, eating toast.\n\nShe'd written it all down for me. She'd put, 'All of them are breathing, one of them's rude.' That's as good a handover as I ever had.", None, POOL="handover"),
    q("burr_note", "The Old Way of Singing It", "ws_e_tm_burr", "winterspring_east", 58, 1,
      "I sang for Ursol'tak the old way, and I got to the end, and somebody down there in the village was singing it too. They were a line behind me. They'd got the words wrong.\n\n"
      "I've been back to the same rock every night since. There's five or six of them now. They don't come up, and I don't go down, but they've stopped throwing things. The trouble's with the shamans. They've got these whistles that they cut out of bone, and they blow them to drown it out, and then all the rest go wild again and I've got to start over from the top. Get me those whistles. I don't want the young ones hurt if you can help it. There's a bear or two that's past helping, and they'll know it.",
      [fetch("wind_bone", 7), kill("Rot-Fed Bear", 5, "winterspring_east")],
      "Hum it on the way down. You'll be surprised at who lets you by.",
      "There were *nine* of them last night. We got the whole way through, and at the end nobody knew what to do, so we did it again.\n\nThere was a little one who called out. She wanted to know if I was Ashpelt's boy. It's been forty years since anybody called me that. I said that I was.", None, POOL="oldsong"),
    q("nettle_lamp", "The Second Lamp", "ev_east_guard", "everlook", 57, 2,
      "I ordered a new lamp. I told you that. They sent me two. It's goblins, they'd got the order twice, and they wouldn't take the other one back. So I've got this spare lamp, and I've been walking about with it for a month, and it came to me. I'm going to put it out there.\n\n"
      "There's a bend in the east road, about a mile down, and that's where we find them. We always find them at the bend. They've come all that way, and they can't see the gate from there, so they sit down. If there was a light at the bend, then you'd keep going, wouldn't you? I know that I would. I'll need to dig in a post, and the frostmaul with the bad temper has been using that bend to scratch his back.",
      [kill("Ice Thistle Ravager", 6, "winterspring_east"), boss("Ragecrag the Frostmaul", "winterspring_east")],
      "I've got the oil and I've got the post. I haven't got anybody to hold it while I hammer.",
      "She came in last night at ten past three. She'd got ice in her eyelashes. She said that she'd been about to sit down for a minute, and then she'd seen that there was a lamp.\n\nI put her by the stove. I went out and I stood at the gate for a bit. I've ordered six more, and I hope that they get it wrong.", None, POOL="lamp2"),
    q("zarga_shell", "The Coast's Too Quiet", "az_stormwatch_captain", "east_azshara", 59, 1,
      "I don't like it. I've been looking at that sea for a good while now, and it's stopped doing anything. There's no lights, and there's no singing. My scouts are sleeping through till morning and they're putting on *weight*.\n\n"
      "Thessaly says that this is what winning looks like. I've never seen it, so I couldn't tell you. But I had a grandmother who used to say that when the children go quiet, you should go and see what they've got in their mouths. Take a walk along the reef for me. If I'm wrong, then I'll buy the drinks, and I'll be *delighted* to do it.",
      [kill("Bitter Reaches Wavecaller", 5, "east_azshara"), kill("Bitter Reaches Brute", 5, "east_azshara"), boss("Captain Ssarith", "east_azshara")],
      "I hope I'm wrong. Don't tell anybody that I said that.",
      "Hah, I had them! There was a whole company of them, lying on their bellies in the pools with reeds in their mouths! I *knew* it. I've not felt this well in months.\n\nI'm still buying. I've told the scouts, and they're all sitting up very straight.", None, POOL="reeds"),
    q("thessaly_street", "Her Grandmother's Street", "az_stormwatch_ranger", "east_azshara", 59, 3,
      "I found the house. I'd only got a drawing to go by, it's my grandmother's grandmother's, and she'd done it from memory when she was very old. There's a blue door, and there's a cat on the wall. I'd always thought that she'd made up the cat.\n\n"
      "It's carved there. It's part of the wall. It's got an ear missing, and she'd drawn it with the ear missing. I sat on that step until the tide came in over my boots, and nobody troubled me, but there are people still walking up and down that street in their best clothes, and they haven't got any faces, and I don't think that they know that they're dead. Somebody ought to see them home. I tried to do it myself. One of them stopped and looked at me, and I think that she'd got my nose.",
      [kill("Promenade Noble", 6, "east_azshara"), kill("Promenade Handmaiden", 6, "east_azshara"), boss("The Weeping Duchess", "east_azshara")],
      "Mind your manners with them. They were always very particular about that.",
      "There's nobody left on it. It's only a street now, with weed on it, and there's a crab living in the baker's.\n\nI painted the door. I brought the paint all the way down from home. It won't last the winter, in that water, but I'll be back in the spring. I've done the cat as well.", None, POOL="bluedoor"),
    # ------------------------------------------------------------------------------------------------ grass, stone and salt
    q("aigerim_fire", "Grass After Fire", "ws_aigerim", "west_steppes", 56, 1,
      "Come and look at this, quickly, before the horses get at it. Do you see? It's as *green* as anything. That was all black the last time that you rode through here. My father used to tell me that the best grass comes up after a burning, and I'd always thought that it was only the kind of thing that you say to people.\n\n"
      "So we'll bring the mares down. There's eleven foals due, and this is the first year that I've not been afraid of it. There's only a few whelps left over on the old line, they come and sit on the ash because it's warm, and there's elementals in the long grass who haven't been told that it's finished. My eagle's got her eye on them. She'd like some company.",
      [kill("Burn Line Whelp", 6, "west_steppes"), kill("Burning Grass Elemental", 6, "west_steppes")],
      "Ride wide of the mares. They'll come over and say hello, and then you'll never get away.",
      "There's twelve of them! There was one who was hiding behind the other one. She was up on her legs before I'd got the straw down.\n\nMy little brother wanted to name her after you, but I'd already told him about your seat on a horse. We've called her Smoke.", None, POOL="foals"),
    q("enkhjin_scarves", "Three Hundred Blue Scarves", "ws_banners_shaman", "west_steppes", 57, 2,
      "I've tied one to the cairn every morning. There ought to be three hundred of them by now, and there's nine. I'd thought that it was the wind. Well, I sat up with a blanket round me and I watched, and it's the old riders. They come down out of the mounds just before it gets light, and they take them.\n\n"
      "They aren't doing it any harm. They tie them on. I saw one who'd got them all the way up his arm. I think that they're cold, or else I think that they've forgotten what they're supposed to have on. But a scarf's got a prayer in it, and if it's on the arm of a dead man then it isn't going anywhere. I need them back on the stones, where the sky can read them. Then I'll weave some more, and I'll leave those ones at the mounds.",
      [fetch("blue_scarf", 8), boss("Unegen the Grave-Shaman", "west_steppes")],
      "Ask for them first. You'll have to fight him anyway, but you'll have asked.",
      "Listen to them all go. When there's enough of them, it sounds like somebody shaking out a sheet.\n\nI left a dozen at the big mound, folded up. This morning they'd gone, and there was a gold stag sitting there in the grass. I've put it back. I think that we're going to be doing this for some time.", None, POOL="scarves"),
    q("zhanar_door", "Shutting the Door After", "ws_kurgan_keeper", "west_steppes", 57, 3,
      "I've remembered what my grandmother would've done. It came to me while I was plucking a goose. You don't fight them. They've got up because somebody left the door open, and there's a draft. You put them back in, and you shut it, and you say something nice through the wood.\n\n"
      "I've had the door made. It's felt, with the birch behind it, and I've sewn the sun on it, on the inside, so that they've got something to look at. I'm ninety-one and I can't be running about after archers. If you'd see the last of them in, I'll come along behind you with the needle.",
      [kill("Kurgan Archer", 6, "west_steppes"), kill("Kurgan Barrow-Shade", 6, "west_steppes")],
      "Mind your head on the way in. They were small people, for all that gold.",
      "It's shut, and it's a good fit. I sat there with my back against it for a bit, and I told them about the grass, and about the twelve foals.\n\nSomebody knocked, from the other side. It was only the twice. That's how you say thank you, in my country, when you've got your hands full.", None, POOL="feltdoor"),
    q("moussa_news", "The Price of Water", "sie_well_keeper", "salt_road", 56, 1,
      "You drink, then your animal drinks, and then you tell me your news. That's the price. I've had some very good news out of you, over the years. But there's a thing that I've been keeping back from people, and I don't think that it's honest, so I'll tell you. I haven't had any news of my own to give them since my husband's.\n\n"
      "Yesterday there was a caravan, and a little girl asked me, 'What's *yours*?' Nobody's ever asked. I told her that the well had been full, and she said that that wasn't news. She's quite right about that! The road's got messages all along it, people tie them in cords and they leave them under the stones, and the scorpids have been dragging them down their holes. Bring me those. I'd like to have something to say to her on the way back.",
      [fetch("salt_news", 9), kill("Saltback Scorpid", 5, "salt_road")],
      "Have a drink first. You can't carry anybody's news on a dry throat.",
      "There's a birth in this one. There's a debt that's been forgiven. This is a man asking a woman to wait for him, and it's thirty years old, and I know her, and she did.\n\nThis one's for me. It's in his knots. He says that the road's fine, and that he'll be home by the new moon, and that I shouldn't let the fire go out. Well, I never did.", None, POOL="knots"),
    # ------------------------------------------------------------------------------------------------ the boughs, and the Crown
    q("ozzu_ladder", "A Rope for Going Up", "lb_ropemaster", "mossroof", 45, 1,
      "I've tied every rope on this tree, and I've only ever tied them so that people don't fall *down*. That's bridges for you. Then that Aroha came to me and she wanted one for going up. I asked her, up to where? She said, 'Just up.' She'd got chalk on her nose.\n\n"
      "I've been thinking about it ever since. I've lived here for fifty-one years, and I've never been higher than the shop. I'm going to make her the best rope that there's ever been, and then I'm going to go up it behind her, and you aren't to tell my wife. It'll want silk, the good stuff, off the big weavers. They've still not forgiven me for the bridge.",
      [fetch("silk_rung", 9), kill("Bloodscalp Ropecutter", 5, "lower_boughs")],
      "Have a look at it for me while you're there. Look *up*, I mean. Is it a long way?",
      "It's a long way! I had my eyes shut for most of it. She talked to me the whole time, she said, 'Left hand, Ozzu, now the right one,' like you'd talk to a horse.\n\nYou can see the sea from up there. Did you know that? You can see it on both sides. I'm fifty-one, and I thought that it was a big tree in the middle of the world, and it's an *island*.", None, POOL="upward"),
    q("ganjo_hum", "It's Trying to Remember the Tune", "mb_loa_speaker", "heartwatch", 47, 1,
      "Put your ear here, on the bark, and hold your breath. You've got to wait for it. There it goes. It isn't a groan, is it? It goes up at the end.\n\n"
      "It started after you'd been. I've listened to this tree every night of my life, and my mother listened to it before me, and she taught me the song that it used to sing, so that somebody'd have it. I never thought I'd need it. I hummed it last night, very quietly, because I felt silly, and it *stopped*. It was listening to me! I think that it's lost its place. If I can sit here and sing it the beginning, then it might find the rest. But I can't hear myself think for the rot chewing away on the terrace.",
      [kill("Blightgrub", 7, "middle_boughs"), kill("Rotheart Treant", 4, "middle_boughs"), boss("Old Barkrot", "middle_boughs")],
      "Go softly while you're about it, because it's shy.",
      "It got as far as the second line. All the leaves went, every one of them on this side, and there wasn't any wind.\n\nThe flowers on the shrine are three days old. I haven't touched them. I'm not going to say it out loud, but you can count, can't you?", None, POOL="heartsong"),
    q("vokra_watch", "Heartwatch Looks the Other Way", "mb_shadowhunter", "heartwatch", 47, 3,
      "Heartwatch watches one thing, and that's the split behind me. We've been doing it for so long that we've all got a crick in the neck. I had a boy come up to me yesterday, he's my sister's son, he's been on the watch since he was old enough to hold a spear, and he asked me what the view was like.\n\n"
      "He'd never turned round. He'd had his back to it for six years. You can see the whole world from here, and I'd told him not to look. I gave him the afternoon off, and I'm going to do the same for all of them, one at a time. That leaves me short. There's things that'll have a go at a thin line, and that harpy's always known how to count.",
      [kill("Blighted Harpy", 6, "middle_boughs"), kill("Hollow Screecher", 5, "middle_boughs"), boss("Old Raggedwing", "middle_boughs")],
      "I'll keep my eyes on the split. You can tell me what's behind me when you get back.",
      "He was gone until dark. He came back and he couldn't stop talking, there'd been a cloud, and the sun had come through it. He'd drawn it on his shield.\n\nThey sent me off in the end, they said that it was my turn. I'd forgotten that it was so *big*.", None, POOL="theview"),
    q("tazkal_scared", "Flying Lessons", "sc_wyvern_rider", "spearhold", 49, 1,
      "She went across! It was my old girl, Kisu. Last week I had her saddled up and she walked over to the edge, and she looked across at those islets where she's been too scared to go since the day that we got here, and she just went. I wasn't on her! I was doing up the strap.\n\n"
      "She was gone for an hour. I aged about ten years. She came back in with a fish, and she dropped it on my foot. So the others have seen it now, and they're all shuffling about at the edge and pushing each other. I want to take them over in a string, with me out in front. I'd want the lancers out of the air first. They think that it's very funny to come down out of the sun at a young one.",
      [kill("Ascendancy Sky Lancer", 6, "sunward_crown"), kill("Ascendancy Storm-Caller", 5, "sunward_crown")],
      "If you hear screaming, it's all right, that'll be me. They're very good at it.",
      "All *nine* of them! They went over that gap like a string of washing. The little one shut his eyes, I saw him, and he got there anyhow.\n\nI've got nine fish. I don't even like fish. I ate every one of them.", None, POOL="ninefish"),
    q("ilaren_sentence", "The Second Half of the Sentence", "sc_parley_scholar", "lenswatch", 49, 2,
      "I was halfway through my first sentence when they shot at me. I've had a long time to think about how it would've ended. I've got eleven versions. I wrote them all out, and I read them to the goats.\n\n"
      "Then one of theirs came down here on foot. He's a legionary, he's hardly shaving, and he'd left his spear up on the ridge. He said, 'You were going to say something.' He'd been on that ship! He'd been wondering about it. I got so flustered that I couldn't remember any of them, and I asked him if he'd like some cheese. He's coming back on Friday, and he thinks that there's others. There's a Centurion who's sworn to put a stop to it. I'd like to get to the end of my sentence this time.",
      [kill("Ascendancy Legionary", 6, "sunward_crown"), boss("Centurion Valeth Krane", "sunward_crown")],
      "There may be one or two sitting down with their helmets off. Those ones are mine.",
      "There were four of them. I stood up, and I'd got the best version in my hand, and I said, 'We're the same people as you, and we've been here all along, and...' and that was as far as I'd ever got.\n\nSo I said, '...and I'd like to hear what it's like up there now.' I don't know where it came from. They talked until it got dark.", None, POOL="halfway"),
    # ------------------------------------------------------------------------------------------------ the south, and the coast
    q("iyana_burl", "Something at His Feet", "mw_camp_leader", "stonetalon_west", 32, 1,
      "You'll remember the old one, how he picked out his spot in the sun, and put his roots down, and stopped. I go up there most evenings. I tell him who's been born. Well, I was up there last night, and I put my hand down in the moss, and there was something there about as tall as my thumb.\n\n"
      "It's got two leaves. It's got his ridiculous nose. I've told Tamsin, and I haven't told anybody else, because they'd all want to come and look at it, and it's *very* small. The beetles have found it already. They like them young. I need them kept off for one season, that's all, and then he'll be big enough to step on them himself.",
      [kill("Bark Beetle", 7, "stonetalon_west"), kill("Fog Cougar", 4, "stonetalon_west")],
      "If you go up to look at it, then hum. He likes that.",
      "It's got four leaves now, and it's turned right round to face the morning.\n\nI told the old one. I said, 'You've got company.' There wasn't any wind, but he dropped a cone on my head, and I'm going to take that as an answer.", "tamsin_burl"),
    q("tamsin_burl", "Tamsin's Tape Measure", "mw_arborist", "stonetalon_west", 32, 1,
      "She told you about the sprout? Good, because I've been about to burst. I did redwoods for eleven years, back in Humboldt County, and nobody ever got to see the start of one. You turn up, and it's already two thousand years old, and you're the least interesting thing that's ever happened to it.\n\n"
      "I'm going to write it all down, every week, how tall it's got and how many leaves. It'll be the longest study that anybody's ever done. I'll be dead for nearly all of it, but Iyana says that she'll see that the book gets passed on. I need something to make the covers out of. It's got to last. There's burl on the big sleepers that's been alive for longer than writing has, and it flakes off if you ask, or else if you hit it.",
      [fetch("burl_chip", 7), kill("Sap Ooze", 5, "stonetalon_west")],
      "Do ask them first. I asked one, and it leaned over and let me have a bit.",
      "Look at that! That's page one. 'Two and a quarter inches, four leaves, facing east, seems pleased.'\n\nI've left the last page blank. I put a note on it, for whoever gets there. I said that I hope it's a nice day.", None, POOL="pageone"),
    q("yelza_after", "What Aldric Left", "arathi_barrow_warden", "arathi_east", 40, 1,
      "You told dat man in de barrow dat he could go home, an' he went. I been sittin' up here ever since, lookin' at a hill wit' nobody in it. I thought it would be restful.\n\n"
      "De rest of dem didn't go. Dey was followin' him for t'ree t'ousand years, an' now he's gone off an' left dem, an' dey don't know which way is de front. Dey been wanderin' about on de beach in deir good armor. One of dem asked me for his orders. He asked *me*! I'm a troll, mon, I would've been de reason dat he was standin' dere. So I told him to sit down an' have some stew. He can't eat it, but he held de bowl. You send de rest along after deir captain. I'll see to dis one.",
      [kill("Arathor Revenant", 6, "arathi_east"), kill("Barrow Shade", 5, "arathi_east")],
      "You go easy on dem. Dey only want somebody to tell dem dat dey did it right.",
      "Dat's all of dem. He stood up when de last one went, an' he folded his cloak, an' he gave it to me. Den he saluted. I didn't know what you do wit' your hand, so I waved.\n\nIt's a good cloak. It's t'ree t'ousand years old, an' it still keeps de wind out.", None, POOL="aldric"),
    q("morag_tune", "A Tune for No Occasion", "wc_morag_macinnes", "arathi_east", 40, 2,
      "I've done four hundred weddings and I've done a good many more funerals, and I can tell you that they're the same tune, you only change how fast you walk. I've been playing the dead to sleep out here for years. I'm good at it. I got up this morning and I thought, Morag, when did you last play anything for the fun of it?\n\n"
      "I couldn't remember, so I had a go. It was awful! My reed's split. It's been split for months, and nobody'd told me, because the dead are very well mannered. The old Arathor pipers cut a lovely reed, and they're still carrying them about in their belts. Get me a few of those, would you? And see off that wrecker's bosun, he's got a whistle, and he thinks that he can play it.",
      [fetch("pipe_reed", 6), kill("Wrackline Bosun", 5, "arathi_east")],
      "I warn you, when I've got it mended, you're going to have to dance.",
      "There, now, wasn't that something! That was 'The Reel of the Drunken Heron'. I made it up just now. It's about a heron.\n\nDid you see them? There were six of them came up out of the ground to see what was the matter. They stood there. And then the big one at the end, he started tapping his foot.", None, POOL="reel"),
    q("tobin_harbor", "The Acting Harbormaster's Hat", "dwm_harbor", "where_theramore_was", 43, 1,
      "I've had the hat taken in. I was going to wait for somebody to come and tell me that I'd got the job, and I'd been waiting for a good while. Then I thought, who? So I took it to the sailmaker, and she put a tuck in the back of it, and it doesn't come down over my ears any more.\n\n"
      "I've got forty-four boats, and they're all tied on to one another, and it's not a harbor, it's a *knot*. I'm going to put in a jetty. It'll only be a small one. There's posts out there already, off the old fish dock, they're standing up out of the water as good as new. But there's crabs on every one of them, and there's cutthroats going round at night and sawing them off for firewood.",
      [kill("Salvage Cutthroat", 6, "where_theramore_was"), kill("Gull-Eater Crab", 6, "where_theramore_was")],
      "Say that the Harbormaster sent you. Don't say 'acting'. I'm trying it out.",
      "It's twenty-two feet long, and it goes straight out, and it's got a ring on the end of it.\n\nThe first one in was old Mrs. Pell, with her cabbages. She threw me the rope and she said, 'There you are, Harbormaster.' She didn't even look up. I had to go and stand behind the shed for a minute.", None, POOL="jetty"),
    q("margery_post", "Letters by Street", "dwm_list", "where_theramore_was", 43, 2,
      "I used to do the list by street. Now it's the letters. They come up on the tide, you know, there was a whole post office down there. I've been drying them out on a line. I don't read them. I read the front of them, and that's all, and I look on my list, and I see who it was for.\n\n"
      "I'd thought that they'd all be for people who were gone, and so they are. But it came to me on Tuesday that somebody *sent* them. There's a return address on the back! There's a sister in Ratchet, and there's a man who's got a farm. They'll be out there wondering whether it ever arrived. I can't tell them that. I can tell them that somebody kept it dry. Bring me whatever you can find, and there's a ring or two that I'd like to match up as well.",
      [fetch("lost_mail", 8), fetch("gull_ring", 4)],
      "If you've got to put one in your pocket, then put it face down. It's only manners.",
      "That makes sixty-one that I can send back. I've been writing a bit on the bottom of each one, it's only a line or two. I say what street it was, and what they had in the window boxes.\n\nI've had an answer. She thanked me for the window boxes. She'd forgotten, and she'd like to know if they were red.", None, POOL="windowbox"),
    q("walt_plant", "Ten Thousand, Less One", "fe_settler_walt", "forgotten_coast", 47, 1,
      "I worked it out, one night when I couldn't sleep. It was about ten thousand trees, give or take. So I figured, okay, Walt, you've got two hands, and you're not dead. I've been putting them back in. I do a dozen a day if my knee's good. I got the seed off the ground, I didn't take any that weren't already down.\n\n"
      "I'm at six hundred and forty. The elk come along behind me and they eat the tops off. I don't blame an elk for that. I'd do it, if I was an elk. But there's ogres digging up the whole hillside looking for old crockery, and there's bears that got a taste for the root balls, and I lost a whole week's worth on Sunday. I sat down in the mud and I said some words that my wife wouldn't have liked.",
      [kill("Isildien Digger", 6, "forgotten_coast"), kill("Fog Grove Ironfur", 5, "forgotten_coast")],
      "There's a thermos on the stump. It's not coffee, but it's trying.",
      "I'm back up to six-fifty. I'm sixty-eight years old, I'm going to need to be a hundred and one. Rosa says that's fine, she says that it'll keep me out of the clinic.\n\nThat one's yours. I put a stick by it. I'd come by and see it once in a while, if I was you.", None, POOL="sixforty"),
    q("rosa_creek", "Whatever Grows by the Creek", "fe_settler_rosa", "forgotten_coast", 47, 2,
      "Somebody had a baby in here last night, and I did the whole thing with willow bark and a flashlight that's been dead for a year. I held it up out of habit. She's fine, they're both fine, it's a girl. She's got a set of lungs on her that you could hear in Tacoma.\n\n"
      "Then I went outside and I got the shakes. I'm *one* nurse. I went down to the creek to wash up, and there was a naga in it, up to her waist, picking the same plant that I pick. She had a basket. We looked at each other. I think that she's one too, I think that she's the one that they've got. She pointed at my hands, and she held up some of that weed, and she showed me that you're supposed to chew it first. Then a patrol came round the rocks and she was gone. I don't want her getting in trouble because of me. Can you clear off that patrol?",
      [kill("Hatecrest Raider", 6, "forgotten_coast"), kill("Hatecrest Makrura", 5, "forgotten_coast")],
      "If you see one with a basket, you didn't see one with a basket.",
      "There was a bundle on the flat rock this morning, tied up with kelp. It's all sorted. It's *labeled*, she's done little pictures. There's a stomach, there's a fever, and there's one that I think is a hangover.\n\nI left her some gauze, and I drew her a baby.", None, POOL="basket"),
    q("bertil_song", "Forty Looms", "clr_tailor", "madderfell", 46, 1,
      "There were forty of us, and we'd sing. I told you that. Well, I've had eleven of them come back! They heard that the fires were out. They've been turning up at the back door with their hats in their hands, saying, 'Is there any work, Bertil?' I've got one loom and a stool.\n\n"
      "So we're going to make it all over again. We'll do it the slow way this time, out of the ground, and nobody's going to be boiled for it. You want madder for your red. It grows all over Madderfell, and it's got up and it's walking about, because of what she did to it. It'll come quiet if you dig it over. I want enough for one good red. Then we'll see who remembers the words.",
      [fetch("madder_root", 8), kill("Weld Bee", 5, "madderfell")],
      "It'll come off on your hands, and it won't come off *of* them. You'll be one of us then.",
      "There it is, and that's *red*! It isn't as loud as hers was. It's got a bit of brown in it, and it's a bit uneven on the left, where old Pim fell asleep.\n\nWe got through the first verse before anybody noticed that we were singing. I'd got nine thumbs, and I didn't drop a stitch.", None, POOL="madder"),
    q("perpetua_log", "'No Wind, and the Sea's Rough'", "pts_mayor", "malachar", 53, 2,
      "I went to write up the log last night, and I'd put, 'No wind, and,' and I stopped. I'd heard something. It was a drip.\n\n"
      "You'll not think that's very much. I was born on this harbor, and I'm fifty-three, and I've never in my life heard a drip. It was off the bow of the *Constance*. I put a cup under it, and I sat there all night, and by the morning there was a quarter of an inch in it, and it was *salt*. I don't know what it means, and I'm not going to have anybody frightened. The Brother says that things loosen up in the deep places first. Go down and have a look round Malachar for me. If the stone's gone soft, then it'll be in their scales.",
      [fetch("stone_scale", 8), kill("Hermit in a Cannon", 4, "malachar")],
      "Don't tell them why. If anybody asks, it's to do with the tax.",
      "They've got a bend in them. Look, you can bend it with your thumb! That's only the very edge of it, mind. It'll not be in my time.\n\nI've written it in. 'No wind, the sea's rough, and there's a quarter of an inch in the cup.' I've put the cup where nobody'll knock it.", None, POOL="drip"),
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
    "sawdust": _three(56, ("Coat Turned Inside Out", "chest", T, _a("leather"), A), ("The Saw That Sings", "two_hand", C, _w("axe_2h"), S), ("Two Hundred and First Name", "off_hand", P, None, H)),
    "seedbed": _three(53, ("Vesk's Gardening Gloves", "hands", V, _a("cloth"), I), ("Dish off the Window Sill", "off_hand", P, None, H), ("Row Marker", "main_hand", T, _w("dagger"), A)),
    "coyle": _three(57, ("Forty Stitches to the Inch", "wrist", C, _a("plate"), S), ("The Good Thread", "neck", P, None, H), ("Pack of Cards, One Short", "ring", T, None, A)),
    "gates": _three(57, ("Boots Up to the Knees", "feet", C, _a("mail"), S), ("Five Gates, All Shut", "legs", T, _a("leather"), A), ("The Mare's Opinion", "neck", V, None, I)),
    "onions": _three(58, ("Greta's Chopping Knife", "main_hand", T, _w("dagger"), A), ("Apron That Smells of Butter", "waist", P, _a("cloth"), H), ("Pan Lid", "off_hand", C, _w("shield"), S)),
    "coldhall": _three(8, ("Youngest One's Scarf", "neck", P, None, H), ("Chair at the Head of the Table", "off_hand", C, _w("shield"), S), ("Aired Sheet", "back", V, _a("cloth"), I)),
    "lamps31": _three(11, ("Pencil, Put Down", "main_hand", V, _w("wand"), I), ("Thirty-Second Lamp", "off_hand", P, None, H), ("Boots for a Bad Knee", "feet", T, _a("leather"), A)),
    "gangway": _three(9, ("Linnea's Clean Rope", "waist", T, _a("leather"), A), ("Hat With No Bats On It", "head", V, _a("cloth"), I), ("Ropes to the Right", "hands", C, _a("mail"), S)),
    "island": _three(19, ("Sunday Boots", "feet", P, _a("cloth"), H), ("Knife Left at Home", "main_hand", T, _w("dagger"), A), ("Slat From the North Bench", "two_hand", C, _w("mace_2h"), S)),
    "wedding": _three(21, ("Baron's Sugar Tongs", "main_hand", V, _w("wand"), I), ("Here We All Are", "ring", P, None, H), ("Boots on the Wrong Feet", "feet", C, _a("mail"), S)),
    "potato": _three(57, ("Two for the Crow", "neck", P, None, H), ("Hanna's Spade", "two_hand", C, _w("axe_2h"), S), ("Kashtan's Old Collar", "waist", T, _a("leather"), A)),
    "goatsong": _three(57, ("Fourth Verse", "off_hand", V, None, I), ("Belt You Can Sing", "waist", C, _a("plate"), S), ("What the Goat Ate", "head", T, _a("leather"), A)),
    "button": _three(58, ("Thirteenth Button", "ring", T, None, A), ("Vessa's Other Coat", "chest", V, _a("cloth"), I), ("Cuff With Nothing Missing", "wrist", C, _a("mail"), S)),
    "thursday": _three(58, ("The First Thursday", "neck", V, None, I), ("Groom's Curry Comb", "main_hand", C, _w("mace_1h"), S), ("Second Breakfast", "waist", P, _a("cloth"), H)),
    "stakes": _three(55, ("Stake, Moved Twice", "two_hand", V, _w("staff"), I), ("Fern That Put Itself There", "off_hand", P, None, H), ("Wiped Boots", "feet", T, _a("leather"), A)),
    "handover": _three(55, ("The Q Word", "ring", P, None, H), ("One Boot On", "feet", C, _a("plate"), S), ("Night Shift Hood", "head", V, _a("cloth"), I)),
    "oldsong": _three(58, ("A Line Behind", "neck", P, None, H), ("Ashpelt's Boy", "shoulder", C, _a("mail"), S), ("Whistle, Plugged With Wax", "main_hand", T, _w("dagger"), A)),
    "lamp2": _three(57, ("Lamp at the Bend", "off_hand", P, None, H), ("Hammer That Drove the Post", "main_hand", C, _w("mace_1h"), S), ("Ten Past Three", "ring", V, None, I)),
    "reeds": _three(59, ("Breathing Reed", "main_hand", V, _w("wand"), I), ("Zarga's Good Mood", "chest", C, _a("plate"), S), ("Belly-Crawler's Leggings", "legs", T, _a("leather"), A)),
    "bluedoor": _three(59, ("Cat With One Ear", "neck", T, None, A), ("Paint That Won't Last", "hands", P, _a("cloth"), H), ("Knocker Off a Blue Door", "off_hand", C, _w("shield"), S)),
    "foals": _three(56, ("Twelfth Halter", "waist", T, _a("leather"), A), ("Straw in Your Collar", "neck", P, None, H), ("Stirrup That Fits", "feet", C, _a("mail"), S)),
    "scarves": _three(57, ("The Sky Can Read It", "back", V, _a("cloth"), I), ("Dozen, Folded", "hands", P, _a("cloth"), H), ("Rider's Bare Arm", "wrist", C, _a("mail"), S)),
    "feltdoor": _three(57, ("Two Knocks", "ring", P, None, H), ("Sun on the Inside", "off_hand", C, _w("shield"), S), ("Grandmother's Bent Needle", "main_hand", T, _w("dagger"), A)),
    "knots": _three(56, ("Home by the New Moon", "neck", P, None, H), ("Fire That Never Went Out", "off_hand", V, None, I), ("Well Rope", "waist", T, _a("leather"), A)),
    "upward": _three(45, ("Chalk on Your Nose", "hands", T, _a("leather"), A), ("Left Hand, Then the Right", "ring", C, None, S), ("The Sea on Both Sides", "neck", V, None, I)),
    "heartsong": _three(47, ("Second Line of the Song", "off_hand", P, None, H), ("Ear to the Bark", "head", V, _a("cloth"), I), ("Branch That Goes Up at the End", "two_hand", C, _w("mace_2h"), S)),
    "theview": _three(47, ("Shield With a Cloud on It", "off_hand", C, _w("shield"), S), ("Crick in the Neck", "neck", T, None, A), ("Afternoon Off", "back", P, _a("cloth"), H)),
    "ninefish": _three(49, ("Kisu's Spare Strap", "wrist", T, _a("leather"), A), ("Ninth Fish", "main_hand", C, _w("mace_1h"), S), ("Ten Years Older", "head", V, _a("cloth"), I)),
    "halfway": _three(49, ("Twelfth Version", "off_hand", V, None, I), ("Helmet, Taken Off", "head", C, _a("plate"), S), ("Cheese Knife", "main_hand", T, _w("dagger"), A)),
    "pageone": _three(32, ("Page One", "off_hand", V, None, I), ("Tamsin's Climbing Gloves", "hands", T, _a("leather"), A), ("Cone, Dropped on Purpose", "neck", P, None, H)),
    "aldric": _three(40, ("Cloak, Folded", "back", C, _a("cloth"), S), ("Bowl He Held", "off_hand", P, None, H), ("Yelza's Wave", "hands", T, _a("leather"), A)),
    "reel": _three(40, ("Tapping Foot", "feet", T, _a("leather"), A), ("The Drunken Heron", "neck", P, None, H), ("Bosun's Whistle, Confiscated", "main_hand", V, _w("wand"), I)),
    "jetty": _three(43, ("The Hat, Taken In", "head", C, _a("mail"), S), ("Ring on the End of It", "ring", T, None, A), ("Behind the Shed", "back", P, _a("cloth"), H)),
    "windowbox": _three(43, ("They Were Red", "neck", P, None, H), ("Letter, Face Down", "off_hand", V, None, I), ("Margery's Clothes Pegs", "waist", C, _a("mail"), S)),
    "sixforty": _three(47, ("Stick by a Small Tree", "two_hand", V, _w("staff"), I), ("Mud to the Knee", "legs", C, _a("mail"), S), ("It's Not Coffee", "neck", T, None, A)),
    "basket": _three(47, ("Little Picture of a Fever", "off_hand", P, None, H), ("Kelp Twine", "wrist", T, _a("leather"), A), ("Dead Flashlight", "main_hand", V, _w("wand"), I)),
    "madder": _three(46, ("Red Up to the Wrists", "hands", V, _a("cloth"), I), ("Uneven on the Left", "chest", P, _a("cloth"), H), ("Pim's Shuttle", "main_hand", T, _w("dagger"), A)),
    "drip": _three(53, ("Quarter of an Inch", "neck", P, None, H), ("Scale That Bends", "chest", C, _a("mail"), S), ("To Do With the Tax", "ring", V, None, I)),
}
