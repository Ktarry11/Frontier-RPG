"""First steps, again: what the four places that people start in, and the towns just after them, have to say to somebody who's begun again. The first batch of
the quests that only open with a prestige (Kyle, 26 Dec 2026: "about 10-15% more quests for prestige"). Read by tools/build_climb_story.py, which puts them
in the game.

WHAT THEY'RE ABOUT. You've come back to where you began, on purpose, weaker than you were and knowing how it all goes. Some of them remember you, some
only think that they do, and the ones who are new here look at you as if you might be able to tell them something. Three a place for the first time back, one
more at the third and one more at the fifth, so there's something that wasn't there before on each of those climbs.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"

PRE, FILE, HEAD = "fs_", "climb_first_steps", "FIRST STEPS, AGAIN"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": lv + 4, "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def kill(name, count, zone):
    return {"type": "kill", "target": name, "count": count, "zone": zone}


def look(spots, label):
    return {"type": "steps", "spots": spots, "label": label}


def say(*topics):
    return {"type": "dialogue", "topics": list(topics)}


LETTERS, NPCS, FIGHTS, BOSSES, TUNE, BOSS_TUNE = [], [], {}, {}, {}, {}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ the Valley of Trials
    q("vot_back_down", "Back Down the Road", "vot_greeter", "valley_of_trials", 1, 1,
      "I've sent a great many out of this valley, and I can count on one hand the ones who've walked back into it on purpose. I knew you by how you stand. You stand like somebody who's had an axe in their hand for thirty years, and you haven't got the arms for it any more. That must be a strange thing to live in. "
      "Well, it's a good place to find out what's left. There are jackals up in the Windrift Dunes, and there are vultures waiting on the jackals. You'll know what to do. I'm curious to see whether you can still do it.",
      [kill("Dustwind Jackal", 6, "valley_of_trials"), kill("Carrion Vulture", 4, "valley_of_trials")],
      "Take your time over it. Nobody's going to laugh, and I'll see to it if they do.",
      "I watched you from up here. You went for where it was going to be, every time, and every time you were half a step late getting there. It annoyed you, didn't it?\n\nI'm glad to see it. The ones who aren't annoyed don't get any better.", "vot_one_thing_each"),
    q("vot_one_thing_each", "One Thing Each", "vot_greeter", "valley_of_trials", 2, 1,
      "I tell the young ones things all day long, and they nod, and then they go up the ridge and do whatever they were going to do. They'd listen to you. You've got a look about you. There's Grosk, who wants to be gone tomorrow. There's Torgak, who's got a bad leg and thinks that he's finished. And there's Rhaka, who isn't young, and who worries. "
      "Give them one thing each. It needn't be long. Think of what you'd have wanted somebody to tell you.",
      [look("VOT_THREE", "Say one thing each to Grosk, Torgak and Rhaka, in the Valley of Trials")],
      "Try to keep off the glory. They get plenty of that from the grunts.",
      "Grosk's sharpening his knife the right way round. I've been telling him that for a month.\n\nWhat did you say to Rhaka? No, don't tell me. She's gone in and she's singing.", "vot_the_nest_again"),
    q("vot_the_nest_again", "What You'd Have Wanted to Know", "vot_elder", "valley_of_trials", 3, 1,
      "The Farseer thinks that you've come back to be tested. I don't believe it. I think that you came back because nobody remembers the beginning of anything properly, and you wanted another look at it. I'd like one myself. I'm too old to go down the hill. "
      "So go down for me. The Scorpid Nest's as bad as it was when I was a boy. Clear the big ones out of it, and pay attention this time, and then come and tell me what it was like.",
      [kill("Venomtail Scorpid", 5, "valley_of_trials"), kill("Sandpincer Crawler", 5, "valley_of_trials")],
      "I want to hear all of it. I want to know what the light was doing.",
      "So the rocks are warm underfoot, and you can hear them before you can see them, and it smells of iron. That's just how it was. I'd forgotten the smell.\n\nThank you. I had this from my own elder when I came back up that hill. I was saving it for somebody who'd notice things.", None, POOL="valley"),
    q("vot_grosk_goes", "Grosk Goes Tomorrow", "vot_young_orc", "valley_of_trials", 4, 3,
      "I'm going tomorrow. I mean it this time. I've got my boots on and everything. I've been on the edge of the valley four mornings running, and I look at the road, and then I find that there's something I've got to do back here. You've done it three times over. What's wrong with me? "
      "I thought that if I did the Cinderjaw Wastes first, all of it, from one end to the other, then I'd be ready. Only I don't want to go in there by myself either. Would you go first? I'll come along behind you, and I'll do the ones that you miss.",
      [kill("Cinderjaw Skitterling", 7, "valley_of_trials"), kill("Ashback Basilisk", 5, "valley_of_trials")],
      "You won't tell the Farseer that I asked, will you?",
      "I did two! Did you see? One of them was already limping, but I did it.\n\nYou didn't look ready either, you know. I was watching you before you went in. You only went.\n\nThat's the whole of it, isn't it?"),
    q("vot_it_moved", "It Moved", "vot_skeleton_curiosity", "valley_of_trials", 5, 5,
      "You've walked past this a good many times now. It's never done anything. It doesn't move, and it doesn't speak, and somebody ought to have buried it years ago.\n\nIts hand's different. It had both of them at its sides. One finger's out now, and it's pointing across the valley, and there's fresh dust on the ground where the arm's swung round. "
      "You could follow it. There isn't anybody to ask, but then there wouldn't be.",
      [look("VOT_BONES", "Follow where the finger points, across the Valley of Trials")],
      "The jaw's a little bit open. You're nearly sure that it wasn't, a moment ago.",
      "Both of its hands are at its sides again.\n\nThere's something in the left one. You have to bend back the fingers to get at it, and they let you."),
    # ------------------------------------------------------------------------------------------------ Deathknell
    q("dk_kept_it_open", "I Kept It Open", "dk_sexton_marrow", "deathknell", 1, 1,
      "Oh, it's you! I did wonder. I've kept yours open. People said, Marrow, fill it in, they've gone, they've made something of themselves. I said that you never know. It's a nice one, too, it's got the view. "
      "You'll be wanting to stretch, I expect. The Graves are lively this week. There's a good many up who've no business being up, and the rats have been at the ones who are still lying down. If you'd settle some of them for me, then I can get on with the edges. I like a clean edge on a grave.",
      [kill("Restless Grave-Dweller", 6, "deathknell"), kill("Grave Rat", 4, "deathknell")],
      "I'll put a plank over yours, so that nothing gets in it.",
      "They've all gone back in, as neat as you like.\n\nI don't suppose that you'll be needing yours today? Then I'll leave the plank on.", "dk_somebody_new"),
    q("dk_somebody_new", "Somebody New", "dk_risen", "deathknell", 2, 1,
      "You came out of one of these as well, didn't you? They told me that you did, and that you've been to all sorts of places since, and that you came back. Why did you come back? No, that's rude, I don't need to know that. "
      "I only want to ask you something. They all say that I'll remember my name. The Instructor says it, and Marrow says it, and they say it very kindly, and then they look at something else. I've been here for eleven days. Did you remember yours?",
      [say("yes", "chose", "wait")],
      "You can take a minute. I don't mind waiting, I haven't got anything on.",
      "Thank you for not looking at something else.\n\nI think that I'd like to go down to the Shadow Grave. I've been frightened of it since I got here, and I'm a bit tired of it.", "dk_down_there"),
    q("dk_down_there", "Down There", "dk_risen", "deathknell", 3, 1,
      "It's only over there. It's where the worst of them are, the wights, and the ones that rattle. I can hear them at night. I've worked it out, and I think that what bothers me is that I might've been one. It could've gone the other way. Somebody turned over a card. "
      "Would you go in first? I'll be on the top step. I want to see somebody go down there who came out of the same sort of hole as I did.",
      [kill("Shadow Grave Wight", 5, "deathknell"), kill("Rattlecage Skeleton", 5, "deathknell")],
      "I've got a rock. I don't know what I think I'm going to do with it.",
      "I came down three steps. Did you see me? I was going to come down four, but one of them looked at me.\n\nIt didn't know me. I was afraid that it might.\n\nI found this in my pocket when I woke up. It isn't any use to me, and I'd like you to have it. It'd be nice if something of mine went somewhere.", None, POOL="grave"),
    q("dk_something_came_up", "Something Came Up", "dk_gardener_orrel", "deathknell", 4, 3,
      "Come here, and walk on the boards, please, don't walk on the soil. Look at that. No, there, beside the stick, there's something green.\n\nI've planted in this ground every spring since I died, and I've had mold, and I've had teeth, and I had something once that asked for its mother. I've never had a leaf. "
      "They'll smell it, you know, out at the burned farm. The scarecrows always come for whatever's growing. It's all that they remember how to do. Would you keep them off it, just until it's got its roots down? I don't ask for much.",
      [kill("Blighted Scarecrow", 7, "deathknell"), kill("Burned Farmhand", 5, "deathknell")],
      "I'm going to sit with it. I've brought a chair.",
      "It's a turnip. I'd thought that it might be, from the shape of the leaf. It's a perfectly ordinary turnip.\n\nI'm not crying, by the way, I haven't got the parts for it. I'm only so pleased."),
    q("dk_the_speech", "The Speech", "dk_elder", "deathknell", 5, 5,
      "You wake in a graveyard with no memory of dying. Welcome to the Forsaken. It gets easier. I've said that nine thousand times. I wrote it on the first night, on the back of somebody's will, and I've never changed a word, and I've begun to notice that nobody hears it. They look at their hands. "
      "There'll be another lot up before the morning. You've climbed out of that dirt more times than anybody I know of. You say it. Say whatever you like. I'll stand at the back.",
      [say("easier", "hands", "sit")],
      "Speak up a bit. A good many of them have still got earth in their ears.",
      "They listened to all of it. There was one at the front who laughed, and I've never had a laugh.\n\nI've written it down. I'm going to have to learn a new one, at my age."),
    # ------------------------------------------------------------------------------------------------ Caelora
    q("lr_page_one", "Page One, Again", "lr_pell", "lumen_reach", 1, 1,
      "I'm so sorry, would you say that again, and more slowly? You came in at the gate, and not off the terraces. Nobody found you, because you walked here. I've got a page for everybody who's ever woken up on those stones, and I've already got one for you, and I don't have a column for coming back. "
      "I'll have to do it properly. Would you go out to the White Expanse, and stand in the three places where you stood on that first day, and tell me what's different? I know that it's silly. It's only that nobody's ever been able to do it before.",
      [look("WE_THREE", "Go back to where you were found, where you were spoken to, and the first field you walked through, on the White Expanse")],
      "Don't hurry it. I'd like to know if your hands shake.",
      "They didn't shake. I thought that they might not, and I left the space for it anyway.\n\nI'm going to put you down as a second volume.", "lr_the_reading"),
    q("lr_the_reading", "The Number's Different", "lr_ilsabet", "lumen_reach", 2, 1,
      "Would you mind standing over there for a moment? And now back here? And over there again?\n\nI measure the wellstone every morning. It's been the same number for six years, give or take what the wind does. It's just gone up, and when you walked away it went down again, and I haven't written that anywhere and I'd be glad if you didn't mention it. "
      "I'd like to try the Glasswater Terraces, where the stone's loose in the ground. If you're near it for a while and it does the same, then it's you. It'll wake things up, I'm afraid. It always does.",
      [kill("Crystal-Mite", 6, "white_expanse"), kill("Waking Shard", 5, "white_expanse")],
      "I'll be watching the needle from here. Wave if you feel anything.",
      "It does it for you, and it's very slight. It's about as much as a candle does to a room.\n\nI don't know what it means, and I'm not going to tell anybody until I do, because I know what they'd do with you if they found out. They'd put you on a shelf. You go on and have your life. Have another one, by all means.", "lr_a_word_for_it"),
    q("lr_a_word_for_it", "A Word for It", "lr_calla", "lumen_reach", 3, 1,
      "I collect words. The Earthborn bring me theirs, and I write them down in the back of a book about drainage, where nobody'll look. I've got one from Lisbon for missing somebody, and one from Seoul for a grudge that's gone sad, and I've got eleven different ones for bread. "
      "I haven't got one for you. I've looked, in ours and in theirs, and there isn't a word for a person who gets to the top of the hill, and looks round, and walks all the way back down so that they can do it again. What do you call it?",
      [say("stubborn", "home", "again")],
      "It doesn't have to be a good one. The good ones are generally accidents.",
      "Oh, I like that. I'm going to put it between the bread and the grudge.\n\nHere, please take this. One of my students made it, and she said that it was for somebody who was going a long way. I'd say that you qualify.", None, POOL="reach"),
    q("lr_the_edge_again", "The Edge, Again", "lr_hesper", "lumen_reach", 4, 3,
      "I remember you. You were in the third rank, you dropped your sword, and you apologized to it. Now you're standing there with your weight on the right foot, and you've checked both doors since you came in. I don't know what you've been doing, and I don't ask questions. "
      "I've got nine cadets who think that the Mistrim's a view. There are crawlers coming up over the lip of it every night, and skitters behind them. I'd like the cadets to see it done by somebody who isn't showing off. Will you do it slowly?",
      [kill("Cloud Crawler", 7, "white_expanse"), kill("Chasm Skitter", 5, "white_expanse")],
      "They'll be on the wall. Don't look up at them, it only makes them wave.",
      "Not one of them said a word, the whole time. Then when you'd finished, the smallest one asked me how long it takes to get like that.\n\nI said that it takes about three goes."),
    q("lr_volume_five", "Volume Five", "lr_pell", "lumen_reach", 5, 5,
      "I've had to get a bigger shelf. Yours is the only name on it. I was reading them in order last night, all five, and I noticed something, and I don't know if I ought to say it to you. I think that you'd want me to.\n\nIn the first one I'd written that you were frightened, and I'd underlined it. In the second I'd written that you were quick. The third says that you were kind to the porter. The fourth says that you stopped to look at the sky for nine minutes. "
      "I've got the pen here. What shall I put for the fifth?",
      [say("tired", "happy", "blank")],
      "I'll write down whatever you tell me. I always have.",
      "There, it's dry. I've put the date on it.\n\nI always leave a few pages at the end. I hope that you don't mind. I've got rather used to it."),
    # ------------------------------------------------------------------------------------------------ Dawnhaven
    q("dh_the_wrong_way", "The Wrong Way Round", "dh_saelis", "amberleaf_glade", 1, 1,
      "Everybody comes to this shore from the water, and they come up it on their hands and knees. I've watched it every morning for years. You came down to it from the road, on your feet, and you stood there with your boots in the surf. I nearly shot you. I thought that you were somebody walking back in. "
      "I don't need to know why. If you want something to do with your hands, the crabs have got bold again, and there'll be people waking up down there tomorrow who can't stand yet. I'd like the sand to be clear for them. Somebody did it for you.",
      [kill("Tideshell Crab", 9, "amberleaf_glade")],
      "It was me, if you were wondering. You were out cold for an hour, and one of them had your shoe.",
      "That's a good clean beach. There'll be three or four tomorrow, if it's like most days.\n\nWould you stay for it? You needn't say anything to them. I think that it'd help them to see somebody standing up.", "dh_still_standing"),
    q("dh_still_standing", "Still Standing", "dh_rosa", "amberleaf_glade", 2, 1,
      "I know you! You held the ladder. You held it very badly. Come here and look at this roof, go on, look at it. It's had four winters on it and it hasn't let in one drop.\n\nYou know what nobody tells you, when you build things? You hardly ever get to see them afterward. You go on to the next one. I'd have given a lot, back in Valparaiso, to walk down a street that I'd put up and just look at it. So you do that. "
      "There are three things here that you had a hand in. Go round and see them. I don't want you to fix anything. I only want you to look.",
      [look("DH_THREE", "Go and look at the three things that you had a hand in, around Amberwatch")],
      "If you see a loose tile then you can come and tell me. But you won't.",
      "You've got something in your eye. It's the sawdust. It gets everybody.\n\nWe do all right, don't we? We turn up, and we've got nothing, and then there's a street.", "dh_they_ask_for_you"),
    q("dh_they_ask_for_you", "They Ask for You", "dh_aldaria", "amberleaf_glade", 3, 1,
      "I didn't like to say it in front of Rosa. You laid some of our dead down at the Silent Barrow, when you were here before, and they lay quiet for a long while. They've been up again since the night that you came back, and they're asking for somebody, and I've listened to it, and I believe that it's you. "
      "I don't think that they're angry. I think that you were the last person to be kind to them, and they've noticed that you're in the neighborhood. Will you go up and put them to bed?",
      [kill("Restless Sentinel", 6, "amberleaf_glade"), kill("Forlorn Spirit", 5, "amberleaf_glade")],
      "Say their names if you can. I've written them out for you, with how they're pronounced.",
      "It's gone quiet up there. I can hear the sea, and I haven't been able to hear the sea from here for days.\n\nThere was one of them who left this on the stone. It wasn't there this morning. I should think that it's meant for you.", None, POOL="shore"),
    q("dh_low_tide", "What the Tide Left Out", "dh_kaelen", "amberleaf_glade", 4, 3,
      "They've changed how they do it. The Brinecoil used to come in on the high water, all at once, making a lot of noise, and we'd be waiting. They've been coming in at low tide for the last month, along the bottom, two or three together. They walk past our posts while we're looking at the waves. Somebody's been teaching them. "
      "You fought them the old way. I'd like to know what it looks like to you now. Go down to the cove, and thin them out while you're at it, and don't trust anything flat.",
      [kill("Brinecoil Scout", 7, "amberleaf_glade"), kill("Brinecoil Siren", 5, "amberleaf_glade")],
      "I lost a good spyglass down there. If you see one of them wearing it, I'd take that personally.",
      "So the sirens go first, and they don't sing. They hum, and the scouts follow it along the bottom in the dark. I'd never have got that from up here.\n\nI'm moving the posts tonight. You've saved me somebody. I'll never know who it was, and that's the best kind."),
    q("dh_the_night_bus", "The Night Bus", "dh_shore_newcomer_a", "amberleaf_glade", 5, 5,
      "They say that you've been here longer than anybody. They say that you've gone all the way round, and come back, five times. I don't care about any of that, I'm sorry, I'm sure that it's very impressive. I only want to know one thing, and everybody goes quiet when I ask them.\n\n"
      "I was on a night bus. I'd got a bag of shopping on my knees. My sister was going to meet me at the stop. Has anybody ever gone back?",
      [say("honest", "sister", "stay")],
      "You can say it. I think that I know already, I've been watching people's faces.",
      "Thank you for saying it. I've been walking about for weeks with this big thing that nobody'd say.\n\nI had oranges in the bag. They came through with me, did I tell you? I've still got one. I was saving it, and I don't know what for. Here, we'll have half each."),
    # ------------------------------------------------------------------------------------------------ the towns just after
    q("rh_worse", "Worse Than I Remember", "razorhill_trainer", "razor_hill", 7, 1,
      "I trained you. I'd know that grip anywhere, because I spent a week trying to get you out of it. You left here fit to hold a gate, and the stories that came back up the road were better than that, and now you've walked in here with arms like a goblin accountant. What happened to you? No, don't tell me, I'll only want to do it myself. "
      "There are centaur at Kolkar Crag, and they're quicker than you now, and stronger. You can't beat them the way that you'd like to. So do it the other way. You must've learned some other ways by this time.",
      [kill("Kolkar Warrider", 5, "durotar"), kill("Kolkar Outrunner", 5, "durotar")],
      "I'll be interested to see it. I've got a bet on with the smith.",
      "I went up on the wall to watch. You let that big one run himself into the rocks, and you hardly moved. You never got that from me.\n\nThe smith owes me nine silver. I'd put it on you.", "rh_grandmothers_list"),
    q("rh_grandmothers_list", "Grandmother's List", "razorhill_elder_orc", "razor_hill", 8, 1,
      "Sit where I can see you. You've been old, and you've been young, and you've been old again, and you've got it all still in there. I can hear it rattling.\n\nI've been trying to do that for eighty years. I'm good at it now, and it's only the pots that I remember where I've put. So we'll trade. I've got a list here. There are three people in this town who've each got a thing that they'll never say out loud. You've got the look of somebody that people tell things to. "
      "Go and stand beside them for a bit. You don't have to ask. Then come and tell me if they're all right.",
      [look("RH_THREE", "Stand for a while beside Kagra, Corlan Ashe and Aendel Duskrunner, in Razor Hill")],
      "Try not to fidget. People can't talk to somebody who's fidgeting.",
      "That's about what I thought, and I'll send some soup to the elf.\n\nYou'd make a fair grandmother. It's nearly all standing next to people.", None, POOL="hill"),
    q("br_count_them", "Count Them In", "brill_gravedigger", "brill", 7, 1,
      "There's always been a book. Everybody who goes into the ground goes into the book, and if they get up again then I put a line through it. Yours has got two lines through it. I've had to turn the page sideways.\n\nIt's put me behind, that has. I'm meant to go round Cold Hearth Manor once a month, and count what's walking, and see who I've lost. I've not been. There are reapers up there now, and I'm a digger, I'm not a fighter. "
      "Would you do it for me? Every one that you put down, I'd like to know that it stayed down. I'll sort out who they were.",
      [kill("Manor Reaper", 6, "western_tirisfal"), kill("Wretched Zombie", 5, "western_tirisfal")],
      "If one of them says a name to you, then try to remember it. It doesn't happen often.",
      "That's eleven, and I've got nine of them here in the book. The other two aren't mine, so somebody else is looking for them.\n\nI'll write to Southshore. I always do. They never write back, but they've never sent the letters back, either.", "br_the_same_wolf"),
    q("br_the_same_wolf", "The Same Wolf", "brill_deathguard", "brill", 8, 1,
      "You're the one who went into Nightmare Vale for us, back at the start. You'll remember it, then. I was on the gate that night, and I heard them stop.\n\nThey've started again. It's the same howl, and it goes up at the end like a question. I know that it isn't the same wolves, because you brought me the ears. It must be the pups. They'd have been in the den, and I don't suppose that you looked, and I never thought to ask you. "
      "I'm not blaming anybody. But they're grown now, and they've come down as far as the fence.",
      [kill("Bleak Worg", 8, "western_tirisfal")],
      "Have a look in the den, this time. I'd sooner know.",
      "It was empty, then. I'm glad about that, and it's a queer thing to be glad about.\n\nIt does come round again, doesn't it? You think that you've done a thing, and it's only that you've done it for a while. I expect you know more about that than I do. I'd like you to have this, it was the captain's.", None, POOL="brill"),
    q("ah_the_same_chain", "The Same Chain", "ah_lysander", "anchorhold", 7, 1,
      "I've got your name in my survey. It says that you walked the Chainwalk in a storm, and that you gave me nine readings, and that you were sick over the side after the fourth. I was very grateful. They were good readings.\n\nI've been over them again, and there's one link that's worn thinner than it was, and I can't tell if it's the wind or if something's been chewing at it. I need the same person to stand in the same place. That's just how you do it. You change one thing at a time. "
      "The gnawers have been at it again, so you'll have to clear them off before you can stand anywhere.",
      [kill("Gnawer Scout", 6, "shattered_reaches"), kill("Chain Crawler", 5, "shattered_reaches")],
      "I'll put you down for nine readings. You can be sick after the fourth if it helps with the comparison.",
      "It isn't the wind, it's teeth. Do you know, I'm so relieved? You can do something about teeth.\n\nAnd you weren't sick. I'm going to have to make a note about that. It's thrown out the whole table.", "ah_names_said"),
    q("ah_names_said", "The Names, Out Loud", "ah_mabryn", "anchorhold", 8, 1,
      "We read the names every year, everybody who went down with Lowmere. It takes most of an evening. I've done it since the first one, and my voice isn't what it was, and I've been looking for somebody to share it with.\n\nPeople always say no. They think that they haven't got the right, if they weren't here for it. You weren't here for it either. But you've come back to us when you'd every reason to be somewhere else, and I should think that it counts for more. "
      "There's one thing to do first. There are spectres on the Boneshelf, and they'll come when they hear it, and they won't be able to bear it. It'd be kinder if they were asleep by then.",
      [kill("Mourning Spectre", 7, "shattered_reaches"), kill("Vapour Haunt", 4, "shattered_reaches")],
      "I'll keep you a place on the bench.",
      "You did from Allwen to Fenn, and I did the rest. You got every one of them right.\n\nThere's a name near the end that's got nobody left to listen for it. I saw you wait after it. I thought that I was the only one who did that.", None, POOL="anchor"),
    q("dr_nobody_lights_it", "Who's Been Lighting It", "dr_tf_lamplighter", "dawnrest", 7, 1,
      "Excuse me, are you the one who went up to the Lightwell Court for the Lightwarden, before my time? I thought so. I've got a question about it, and she says not to bother you.\n\nThere's a lamp up there. It isn't one of mine. It's been dark ever since the Court fell, and it's been lit for the last six nights, and I can see it from the wall. The Magisters up there are withered right through, they couldn't light a pipe. I'd go myself. I'm not brave enough, and I don't mind saying so. "
      "Would you clear a way to it, and tell me who's doing it? If it's somebody who needs oil, then I've got oil.",
      [kill("Withered Magister", 6, "duskfall_woods"), kill("Unresting Guardian", 5, "duskfall_woods")],
      "It's on the left-hand side as you go in. It's got a chip out of the glass.",
      "There wasn't anybody? It was only burning, by itself, and there was a clean cloth folded up beside it.\n\nI'm going to leave some oil at the bottom of the steps. I'll do it every week. I don't need to know who it is.", "dr_what_they_kept"),
    q("dr_what_they_kept", "What They Kept", "dr_innkeeper", "dawnrest", 8, 1,
      "You had the room at the back, over the stable. You left in a hurry, and you left some things behind you, and I've had them in the cupboard ever since. I don't throw anything away. My mother was the same.\n\nThe trouble is that people here heard you were a somebody. They kept asking if they could see. So I've been lending them out, a bit at a time, and I'm ashamed to say that I've lost track. There are three of them still have something of yours. "
      "They're good people. I think they only wanted to hold it. Go round and see them, and get back what you want, and leave what you don't.",
      [look("DR_THREE", "Go and see Scribe Annalis, Old Venthas and Fletcher Ilmara about your things, in Dawnrest")],
      "Be nice to Venthas about it. He's been telling people that you gave it to him.",
      "You left all three of them where they were? I did wonder if you might.\n\nThere was one more thing in the cupboard, right at the back, and I never lent it to anybody, because I didn't like the look on it. I think that it's been waiting. You'd better take that one.", None, POOL="rest"),
]

#: zone, [(beside whom, what happens there)], what's said if you go to the wrong one first
SPOTS = {
    "VOT_THREE": ("valley_of_trials", [
        ("vot_young_orc", "You tell Grosk that the road's going to be there on the next day as well, and that he should drink before he's thirsty. He opens his mouth to argue about it. Then he looks at your hands, and he shuts it again."),
        ("vot_wounded_grunt", "You show Torgak how to stand so that the bad leg's behind him, and nobody can see that it's bad until it's too late. He tries it. He tries it again, with the axe. \"Oh,\" he says."),
        ("vot_orc_mother", "You don't tell Rhaka that he'll be all right. You tell her that he checks his straps, that you've seen him do it, and that it's the ones who check who come home. She doesn't say anything for a while. \"I taught him that,\" she says."),
    ], None),
    "VOT_BONES": ("valley_of_trials", [
        ("vot_goblin_tinkerer", "It's pointing at the tinker's bench, or it was, before he moved the bench. There's a boot print pressed into the clay underneath, very old, and it's the same length as yours."),
        ("pt_vot_wood", "There's a mark cut into the post here, at about shoulder height. It's a tally. It goes up to five, and the last cut's still pale."),
        ("ct_vot", "The line stops at the training yard, at the place where you stood on your first day. Nobody's standing in it. They've all left a gap there, and you don't think that they know they've done it."),
    ], "The finger was pointing at the tinker's end of the camp first."),
    "WE_THREE": ("white_expanse", [
        ("we_anselm", "These are the stones that you woke up on. They're smaller than you remember. There's a blanket folded on the end of one, for the next person, and it's a much better blanket than you got."),
        ("we_joryn", "This is where somebody first told you that you were safe. The cadet's here, with the bags. \"I know,\" he says, \"I'm to tell you what I told you. I said that you hadn't hit me, and you laughed.\""),
        ("we_bede", "It's the first field that you walked through. You'd thought that it went on forever. It takes you about four minutes. The farmer lifts his hat to you as if you'd been away for a weekend."),
    ], "Pell wants it in the order that it happened: the stones first."),
    "DH_THREE": ("amberleaf_glade", [
        ("dh_rosa_helper", "It's a house. You carried the beams for it, two at a time, and you complained the whole way. There's washing out, and there's a cat on the sill, and somebody inside's having an argument about soup."),
        ("dh_thaelen", "It's a jar on the apothecary's shelf. It says GOLDMANE on the label, in your writing, because his hands were full. He's down to the last inch of it. \"Forty-one people,\" says Thaelen. \"I keep count.\""),
        ("dh_amberwatch_sentry", "It's a wardstone, and you're the one who stood it up again. There's a bench beside it now. The sentry says that people come and sit here when they can't sleep, and she's never told them that it hums."),
    ], None),
    "RH_THREE": ("razor_hill", [
        ("razorhill_orc_farmer", "Kagra goes on sorting seed. After a while she says that it was a good field, the one at the crag, and that she'd have liked her boy to have it. Then she says that these are coming up nicely. You say that they are."),
        ("razorhill_human_defector", "Corlan mends a strap, and undoes it, and mends it again. \"I had a friend on that ship,\" he says, to the strap. \"He'd have been on the wall, when you went in.\" He doesn't ask you. You're both quiet, and you stay there for some time."),
        ("razorhill_beltelf_scribe", "The scribe's writing a letter. He gets as far as the name at the top. He's got eleven sheets here, and they've all got the same name at the top. He moves his bag off the other chair."),
    ], None),
    "DR_THREE": ("dawnrest", [
        ("dr_tf_scribe", "She's got the map that you drew on your first night, when you didn't know where anything was. It's got the sea on the wrong side. She's had it framed. \"It's how it feels, though,\" she says, \"isn't it?\""),
        ("dr_tf_inn_regular", "Venthas has got your old knife. It isn't a good knife. He's got it on the table in front of him, and he's telling a boy about the day that you gave it to him, and it's a lovely story, and he sees you, and he stops. You ask him to go on."),
        ("dr_tf_fletcher", "Ilmara's got one of your arrows, or half of one. She's worked out what you were doing wrong from how it broke, and she's been showing it to the apprentices for two years. She says that none of them has done it since."),
    ], None),
}

TOPICS = {
    "fs_dk_somebody_new": {
        "yes": ("Yes, and it came back when I wasn't looking for it.", "When you weren't looking. I've been looking very hard. I've been lying there with my eyes shut going through the alphabet. I'll try not looking, then. I'll try to think about something else, like that bird."),
        "chose": ("No, so I picked one, and it's mine now.", "You can do that? Nobody said that you could do that! I'd be able to have a good one. I'll need to think about it. I don't want to rush it and end up as a Kevin."),
        "wait": ("I don't know. People call me something, and I answer.", "That's actually better. I mean, that's all that anybody's doing, isn't it? You called me Somebody New, just now, when you came over. I looked round."),
    },
    "fs_dk_the_speech": {
        "easier": ("Tell them that it doesn't get easier. They'll get better at it.", "There's a silence, and then you can see them thinking about it. One of them stands up a bit straighter. The Instructor's writing that down."),
        "hands": ("Tell them to look at their hands for as long as they like.", "They'd stopped looking, when you started talking, and now they all look again. \"They still work,\" somebody says. \"So do mine,\" says somebody else. It goes along the row like a cough."),
        "sit": ("Don't say anything. Sit down in the dirt next to them.", "It takes a long time. One of them asks you if it's always this cold, and you say that you stop minding. Another one laughs. By the time that the sun's up they've all moved in closer."),
    },
    "fs_lr_a_word_for_it": {
        "stubborn": ("I'd call it being stubborn.", "We've got a word for that already, and it's my mother's name. But I see what you mean by it. You don't mean it as an insult, do you? You say it as if it's what's holding the roof up."),
        "home": ("I'd call it going home.", "But it's the walking down that you call that, and not the getting there. I'd never have put it that way round. I'm going to have to sit down. That's a whole lesson."),
        "again": ("It's just \"again\". There isn't any more to it.", "It's what a child says, on a swing. That's it, that's exactly the right one, and it was sitting there the whole time. I've been looking in the big books."),
    },
    "fs_lr_volume_five": {
        "tired": ("Put down that I'm tired, and that I came anyway.", "\"Came anyway,\" he says, while he writes it. He looks at it for a moment, and he goes back and underlines it, and he hasn't underlined anything since the first volume."),
        "happy": ("Put down that I'm happy.", "He stops writing. He's got a column for bruises, and for appetite, and for whether people sleep. \"I haven't ever been asked to write that,\" says Pell. \"I'll have to rule a new line.\" He does it very carefully."),
        "blank": ("Leave it blank for now, and we'll see.", "He holds the pen over the page for a bit, and then he puts it back in the stand. \"It's the first one that I haven't been able to finish,\" he says. He doesn't look sorry about it."),
    },
    "fs_dh_the_night_bus": {
        "honest": ("Nobody's ever gone back.", "She nods, a good many times. She doesn't cry. \"Then I ought to stop sitting on this beach,\" she says. She doesn't get up yet."),
        "sister": ("Tell me about your sister.", "She does, for most of an hour. She's called Ingrid, and she can't sing, and she sings. Somewhere in the middle of it you both know that you've answered her."),
        "stay": ("Not that I've heard of. I'll sit here with you for a bit.", "The two of you sit there, and the tide goes a long way out. \"She'd have waited,\" says Maren. \"She'd have waited for three buses.\" You say that she sounds like a good sister. \"She was awful,\" says Maren, and she laughs, and it takes her by surprise."),
    },
}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "valley": (6, [("Elder Kuraw's First Bracers", "wrist", "of the Bear", _a("mail"), S), ("Warm-Rock Sandals", "feet", "of the Monkey", _a("leather"), A), ("Bead That Smells of Iron", "neck", "of the Eagle", None, I)]),
    "grave": (6, [("Whatever Was in His Pocket", "ring", "of the Owl", None, H), ("Third-Step Boots", "feet", "of the Bear", _a("mail"), S), ("Gloves From the Top Step", "hands", "of the Eagle", _a("cloth"), I)]),
    "reach": (6, [("Scarf for Somebody Going a Long Way", "back", "of the Monkey", _a("cloth"), A), ("Book About Drainage", "off_hand", "of the Eagle", None, I), ("Student's Knotted Belt", "waist", "of the Owl", _a("cloth"), H)]),
    "shore": (6, [("Left on the Stone", "neck", "of the Owl", None, H), ("Barrow-Quiet Leggings", "legs", "of the Monkey", _a("leather"), A), ("Sentinel's Borrowed Shield", "off_hand", "of the Bear", _w("shield"), S)]),
    "hill": (11, [("Grandmother's Spare Shawl", "back", "of the Prophet", _a("cloth"), H), ("Belt With the Pots Written on It", "waist", "of the Champion", _a("mail"), S), ("Soup-Pot Lid", "off_hand", "of the Defender", _w("shield"), S)]),
    "brill": (11, [("The Captain's Gate-Watch Ring", "ring", "of the Tiger", None, A), ("Wolf-Fence Gauntlets", "hands", "of the Champion", _a("mail"), S), ("Hood for a Long Night on the Gate", "head", "of the Sorcerer", _a("cloth"), I)]),
    "anchor": (11, [("From Allwen to Fenn", "neck", "of the Prophet", None, H), ("Ninth-Reading Boots", "feet", "of the Tiger", _a("leather"), A), ("Chainwalk Tether", "waist", "of the Sorcerer", _a("cloth"), I)]),
    "rest": (11, [("Mask at the Back of the Cupboard", "head", "of the Tiger", _a("leather"), A), ("Coat From Over the Stable", "chest", "of the Prophet", _a("cloth"), H), ("Blade You'd Forgotten About", "main_hand", "of the Champion", _w("sword_1h"), S)]),
}
