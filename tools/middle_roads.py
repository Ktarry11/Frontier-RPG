"""Middle roads: Ashenvale, Hillsbrad, Stonetalon, the Needles, Desolace, Arathi and the Wetlands, for somebody who's been through before. The third batch of
the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. These are the places where you made your mind up about things. Somebody here's still living with it: the ones you beat, the ones you
talked round, the ones who went the other way because of something that you said and never knew that you'd said.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "mr_", "climb_middle_roads", "MIDDLE ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": lv + 4, "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


LETTERS, NPCS = [], []

QUESTS = [
    # ------------------------------------------------------------------------------------------------ Ashenvale
    q("splinter", "Slow, Like a Splinter", "splintertree_barracks_sergeant", "splintertree_post", 21, 1,
      "I send warriors north, and they come back changed. I told you that. I said it as if it was the weather. You went north three times for me, and you came back every time, and I never asked you what it was like up there. That's been bothering me.\n\n"
      "I've got eleven of them sitting in the barracks who don't talk. I don't know how to start. I'm a sergeant, I know how to shout. What I do know is that they'd rest better if they heard that the Throne was quiet, for one night. Go and make it quiet. Then I'll go in and tell them so, and I'll sit down when I've said it, and I'll see what happens.",
      [kill("Satyr Ravager", 6, "ashenvale_east"), kill("Satyr Soulstealer", 6, "ashenvale_east")],
      "I've borrowed some cards. I don't know any games. Perhaps one of them does.",
      "I said it, and I sat down. Nobody said anything for about an hour. Then Mokk said that it was the smell that he minded, and somebody else said, oh, the smell, and that was it. They were at it till the sun came up.\n\nI only listened. I've never been so tired.", "stump"),
    q("stump", "Four Hundred and Six", "warsong_foreman", "ashenvale_east", 22, 1,
      "You gave me a hard time about that stump. You'll have forgotten. You were about so high, you'd got a sword that was too big for you, and you said, 'How old was it?' I told you to get on with your work.\n\nI went back and counted. Four hundred and six. I've counted all of them since. I can't stop doing it. I've got a crew of thirty who think that I've lost my mind, because I've started leaving the ones over three hundred. "
      "Now I've got the elves shooting at me for cutting, and my own lot grumbling at me for not cutting enough, and the bears are in the camp because nobody's minding the edges. Would you see to the bears? I can manage the rest.",
      [kill("Ashenvale Grizzly", 7, "ashenvale_east"), kill("Timberling", 5, "ashenvale_east")],
      "If you go past the big one on the hill, that's six hundred and eleven. You can say good morning to it.",
      "It's quieter without them. You can hear the trees creak.\n\nOrgrimmar's written to me about the numbers. I've written back that there's been a lot of rain. How old was it? What a thing to ask a man.", "wardens_grief"),
    q("wardens_grief", "Quiet, Please", "raynewood_warden", "ashenvale_east", 23, 1,
      "You've learned to walk quietly. The last time that you were here I heard you from the road.\n\nI've a favor to ask, and it isn't a warden's favor. There's an orc who comes to the edge of the trees. He's a big man, with sawdust in his beard. He takes his hat off, and he looks at the oldest one for a while, and then he goes away again. My sisters want to put an arrow in him. I've told them that they mayn't, and I haven't been able to tell them why. "
      "There are cats and spiders along that path which won't ask my permission. I'd like him to be able to get there and back. You needn't let him know.",
      [kill("Nightsaber Stalker", 6, "ashenvale_east"), kill("Forest Spider", 6, "ashenvale_east")],
      "He's generally here at dusk. I've left a lamp in the fork of the ash, so he'll think that it's always been there.",
      "He came, and he stood under it for a quarter of an hour. He'd brought a bucket of water with him, all the way from the camp, and he poured it on the roots, and he looked round as though somebody might've seen him.\n\nI had to go and stand behind something. I've hated them for a long time, and I'd got so good at it.", None, POOL="ash"),
    q("barrow_voice", "Voices From the Barrow", "splintertree_watch_sentry", "splintertree_post", 24, 3,
      "Dey still talkin' down dere, mon. You shut dem up twice. I t'ank you for it, bot' times. But I been sittin' here a lot of nights, an' I been listenin', an' I got a t'ing to say, an' de Overseer won't hear it.\n\nIt ain't de cult. De cult come an' go. It's de ones underneat', de old dead ones. Dey ain't sayin' anyt'ing bad. I t'ink dey tryin' to tell de cult to get off dere roof. Dey been very patient about it. "
      "So I say we help. You go down an' take de weight off dem, an' I sit up here, an' I tell you if dey go quiet.",
      [kill("Twilight Acolyte", 6, "ashenvale_east"), kill("Twilight Geomancer", 6, "ashenvale_east")],
      "Knock before you go in. It costs you nothin'.",
      "Hush now an' listen, mon. I don't hear a t'ing, do you?\n\nNo, wait, dere's one of dem. He say, he say t'ank you. He say you got heavy boots."),
    q("red_gate", "The Gate That's Only a Gate", "splintertree_watch_sentry", "splintertree_post", 21, 1,
      "You been round de whole t'ing once an' you come back to de start. I can see it on you, mon. So I got a question.\n\nDere's a red gate standin' in de trees, down in de south-west. It ain't got a fence. I walk t'rough it, I'm still in Ashenvale. Urzok walk t'rough it, he's still in Ashenvale. An' den I see an old human woman in white, wit' a stick an' a little bell, an' she come *out* of it, an' she look at me, an' she say good mornin'. "
      "I t'ink it only open for somebody who already been round. Go an' see, would you? If I'm right den I want to know what's in dere. If I'm wrong den I ain't goin' to tell nobody dat I asked.",
      [{"type": "steps", "zone": "ashenvale_east", "label": "Look at the red gate in Ashenvale", "spots": [{"x": 62, "y": 176, "r": 3, "text": "It's an old red gate, and it's got moss on it. You look through it. There aren't any ash trees on the other side. There's a road, and it's going off to the left."}]}],
      "If you ain't back by mornin', I'm goin' to say dat you went fishin'.",
      "So you came in by the gate, and that means you've been round before, or it wouldn't have let you. I'm the first stamp. Did a troll send you? He's got lovely manners. He's been standing out there in the trees for a week, and he bows to it whenever he goes by.\n\nYou can tell him that it's a road, and that it goes in a circle, and that lunch is free.", to="rnd_stamps"),
    # ------------------------------------------------------------------------------------------------ Hillsbrad
    q("the_wheel_stopped", "The Day It Stopped", "tarren_mill_miller", "tarren_mill", 22, 1,
      "The wheel's turned every day for sixty years. I told you that, and I was proud of it. It stopped on Tuesday.\n\nIt was only for an hour. There was a branch in it. But I stood there in the quiet, and I could hear the whole village come out of their doors, one after another, and nobody said a word. The Forsaken came out as well, and they were all of them just standing there in the road looking at my mill. "
      "I got it going again. I'd like to know what we'd do, if it was longer. There's a dam up at the Hollow, and the gnolls have been taking the wood out of it to burn, and it won't stand another month. It doesn't matter who holds the town. Somebody's got to mind the water.",
      [kill("Mudsnout Gnoll", 7, "eastern_hillsbrad"), kill("Mudsnout Shaman", 4, "eastern_hillsbrad")],
      "Bring back whatever timber you can carry. I'll walk up and put it in myself.",
      "Do you know who turned up to mend it? The commander did, and she brought six of the dead with her, up to their waists in it. There was a man from Southshore with a mallet. Nobody'd told him to come. He said that they get the water after us.\n\nNobody talked about it. We just passed each other planks.", "marshals_daughter"),
    q("marshals_daughter", "The Marshal's Hat", "hbw_southpoint_commander", "western_hillsbrad", 23, 1,
      "You brought me Field Marshal Calder's hat, back when. I'd asked for it. I had it up on the wall. It's a good hat.\n\nThere's a girl come to the foot of the tower. She's about seventeen. She's been there since yesterday, and she's got a flag of truce that's made out of a pillowcase, and she wants her father's hat. My archers are very keen on doing something about it. I've told them that they're to wait for you. "
      "The militia followed her up, you see, and they aren't carrying pillowcases. If you were to go down there and send them home then I could take it to her, and nobody on this tower would have to have seen me do it.",
      [kill("Hillsbrad Militiaman", 7, "western_hillsbrad"), kill("Hillsbrad Farmhand", 4, "western_hillsbrad")],
      "I'll have to brush it. It's got cobwebs on.",
      "I gave it to her. She put it on. It came down over her ears.\n\nShe asked me if it was you who did it. I said that I couldn't recall. She said, 'He was going to be awful about my wedding.' And she laughed, and then she didn't. I walked her as far as the bridge.", "three_who_hold_the_wall"),
    q("three_who_hold_the_wall", "Who Holds the Middle", "tarren_mill_commander", "tarren_mill", 24, 1,
      "Alterac to the north, Southshore to the south, and we hold the middle. I must've said that to you a dozen times. I had a map on the wall with a line on it.\n\nI've taken it down. I don't know what to put up in its place. I've three people in this town who hated one another when you were last here, and I looked out of my window this morning, and I couldn't work out what I was looking at. "
      "You've got fresh eyes, or you've got very old ones, I'm not certain which. Go round and see. Then come and tell me what I'm really holding.",
      [look("TM_THREE", "Look in on three people in Tarren Mill who used to hate each other")],
      "Don't tell them that I sent you. They'd tidy up.",
      "So it's a town. That's all that it is. I'd got so used to it being a position.\n\nI've no idea how to command a town. I suppose that you begin by asking them things.", None, POOL="mill"),
    q("varths_brother", "The Man Who Bought the Keep", "hbe_mill_magistrate", "tarren_mill", 27, 2,
      "I've been the law in this town since before you first came through it, and I've had dwarves, gnolls and a dead thane in that chair. I've never had anything like this.\n\nThere's a man come out of Stromgarde with a deed. It's a real one. I've had it in my hand. His great-grandfather bought that keep, with money, from the crown, and nobody ever paid him back. His name's Edric Vaun, and he's got sixty hired men, and he's going to turn everybody out of it by the end of the day, and after that he's going to turn everybody out of the valley, because it's on the deed. "
      "I've read it twice. He's quite right. I'd like you to be there when he gets to the end of his papers.",
      [fight("the_deed", "Meet Edric Vaun and his hired men on the road outside Tarren Mill")],
      "I'd say that you should argue it with him, but I tried, and he's very good.",
      "I've still got the deed. It's perfectly legal. I've been sitting here trying to think who I ought to give it to.\n\nI'm going to put it in the mill, under the leg of the table that rocks. It'll be the most use that anybody's had out of it.", None, POOL="deed"),
    # ------------------------------------------------------------------------------------------------ Stonetalon and the Needles
    q("the_letter_that_was_answered", "What's Growing on the Blowdown", "sr_transplant_geologist", "sun_rock_retreat", 27, 1,
      "I worked on a mountain just like that one, back home, after it blew. People kept asking me how long it'd be until it was a forest again, and I'd say, about two hundred years, and they'd go away sad. Nobody ever asked me how long it'd be until there was anything.\n\nIt's three years. There's a flower. It's a silly little purple thing, a lupine, and it comes up through the ash all by itself, and it makes the ground so that something else can grow there. I went out on the Blowdown this morning, and there's one. "
      "Everything that's hungry for forty miles is going to find it. Give me a week. Keep the elk and the vultures off that slope for one week, and there'll be nine of them.",
      [kill("Grey Elk", 6, "stonetalon_east"), kill("Ash Vulture", 6, "stonetalon_east")],
      "It's by the third dead cedar. Please don't step on it. I've put a ring of stones round it, and I've apologized to it.",
      "There are eleven! There are eleven of them, and there's a bee. I don't know where the bee came from. There can't have been a flower within thirty miles of here, and there's a bee.\n\nI'm sorry, I've got ash on my face, haven't I?", "rim_watch"),
    q("rim_watch", "Somebody Waved", "sr_rim_watcher", "sun_rock_retreat", 28, 1,
      "I watch the dark over there so the people who came from it don't have to. You'll know what I'm talking about. You've been in it, and you came back out. I've never asked you about that, and I'm not going to now.\n\nI only want to tell somebody. There's one of the risen ones who comes to the edge. She was a tauren, a big woman. Every evening, she comes as far as the light goes, and she stops. I wave at her. I've always done it, I don't know why. Last night she waved. "
      "The others have noticed her. They don't like it. They've been turning round to look at her. I think that they're going to pull her back down with them, and I'd like you to be in the way.",
      [kill("Risen Tauren", 7, "stonetalon_east"), kill("Rim Carrion Bird", 5, "stonetalon_east")],
      "She's got a blue cloth tied on the left horn. If you see that, then you go round.",
      "She's sitting down. Look, there, right where the light stops. I've never seen one of them sit.\n\nI've put a cup out, on this side. I'll put another one there tomorrow. I'm not in any hurry.", None, POOL="rim"),
    q("everyone_who_was", "One Name Too Many", "fw_rememberer", "freewind_post", 31, 1,
      "I hold the names. Everyone who was in the city when the ground took it, in order. I say them through once a season, and it takes most of a night. I've been doing it since before you first came up that ramp.\n\nI said them last night. There was one more at the end than there's ever been. I didn't put it there. I opened my mouth, and it was the next one, as if it'd been there all the time, and it was yours. "
      "I don't make mistakes about this. It's the only thing that I do. So I'd like you to go about and do something, please. Go out on the mesa and knock some of the Galak off it. Make a noise. I want to be able to stand here and hear that you're alive.",
      [kill("Galak Outrider", 7, "southern_thousand_needles"), kill("Galak Windcatcher", 5, "southern_thousand_needles")],
      "Shout something, now and then. I'll be listening for it.",
      "I heard you. You're a terrible singer.\n\nI said them again while you were gone, and I stopped where I used to stop, and there wasn't anything after it. I waited for a long time to be certain.\n\nI think that it was there because you keep on putting it down. A name's a thing that you're supposed to carry. Try and keep hold of it.", "bridge_two_hours"),
    q("bridge_two_hours", "Before Anyone Crosses", "fw_bridge_keeper", "freewind_post", 32, 1,
      "I check every rope, on all three spans, each morning, before anybody crosses. It takes me two hours. I told you once that nobody'd ever asked me to do it. You said, 'Thank you.' You were just going by, and you didn't stop.\n\nI've thought about that on most mornings since. I'm not telling you so that you'll be pleased with yourself. I want to do it for somebody else, and I'm no good at it, it comes out wrong. There are three people here who do a thing that nobody sees. I've watched them for years. "
      "Would you say it to them for me? You've got the way of it.",
      [look("FW_THREE", "Thank three people at Freewind Post for something that nobody sees them do")],
      "Just say it as you're going by, and don't stop. It's better if they've got nobody to say anything back to.",
      "I could see their faces from up here. The smith walked into a post.\n\nIt's not much, is it? It's two words. You'd think that we'd have worked it out by now.", None, POOL="needles"),
    # ------------------------------------------------------------------------------------------------ Desolace
    q("which_clan", "We Don't Ask", "dm_unclaimed_elder", "desolace_middle", 34, 1,
      "Everybody who drinks at this spring left a clan to get here. We don't ask which one, and you won't either. I told you that the last time. You nodded, and you drank, and you went, and then I sat and I thought, that one's left something as well.\n\nYou've left a good deal more since then. You've got the look. So I'm not asking. "
      "But there's a thing that we do here for people who've come through twice. We take one night's watch off the others, and we give it to them, and in the morning they've got a place by the water, and it's theirs. The Magram are out tonight. It's a bad watch. That's rather the point of it.",
      [kill("Magram Scout", 6, "desolace_middle"), kill("Magram Mauler", 6, "desolace_middle")],
      "You can stop whenever you like. Nobody's counting but me.",
      "It's morning, and nobody came through.\n\nThat's your stone, there, the flat one. It'll be warm by noon. You don't have to come and sit on it. It's only that it'll be here, and nobody else will.", "foals"),
    q("foals", "With the Foals Still in It", "dm_unclaimed_scout", "desolace_middle", 35, 1,
      "I rode for the Magram until the day that they told me to burn a Gelkis camp, with the foals still in it. You know that. I tell everybody that. What I don't tell people is that I wasn't the only one who was sent.\n\nThe other one did it. He was my cousin. He's got a band of his own now, and he's never said a word about it, and I've heard that he can't sleep unless there's a fire lit. There's one foal who got out. She's grown now, and she's here. She's over by the spring, and she's just found out who he is. "
      "She's going to go after him by herself, and there are forty of them. I can't stop her. But I could see to it that there weren't forty.",
      [kill("Magram Wrangler", 7, "desolace_middle"), kill("Magram Boneshaper", 5, "desolace_middle")],
      "Leave my cousin alone. He'll be the one sitting by himself, next to a fire. That one's hers.",
      "She's back, and she's all right. She walked right up to him, and he looked at her, and he knew what she was, straight away, from the scar. He said, 'I've been keeping it lit in case any of you were cold.'\n\nShe didn't do it. She sat down. I don't know what they said, she won't tell me. He's let the fire go out.", None, POOL="spring"),
    q("herd_goes_round", "The Herd Goes Round", "dn_ghostwalker_elder", "desolace_north", 33, 4,
      "Sit down with me. You've walked the old trail with us. You've done it four times, by my count, and I've been keeping it, because I had a wager with my grandson.\n\nHe says that you're lost. I said, no, that's how a herd goes. It goes out, and it comes round, and it goes out again, and it's never the same grass. The young ones think that the trail goes somewhere. It takes a long time to see that it doesn't, and that it isn't sad. "
      "I'd like you to settle it for us. He's just there, behind the tent, he's listening. What are you doing it for?",
      [say("grass", "lost", "company")],
      "You needn't make it clever, he's only nine.",
      "He's gone off to think about it. He'll be a while.\n\nI've won a knife. It's my own knife, I'd lost it to him in the spring. That's the way with a herd, too."),
    # ------------------------------------------------------------------------------------------------ Arathi and the Wetlands
    q("shepherd_axe", "Ask Me About It", "arathi_moor_shepherd", "arathi_west", 30, 1,
      "I was an axe thrower. Ask me about it, and I'll tell you at length. Well, you did ask me, and you sat on that rock there for the whole of it, and you were the only one who ever has. I got to the end, and I didn't know what to do, because nobody'd ever let me get to the end before.\n\nI've been thinking about it since. I've been telling it all wrong. I always leave out the last one that I threw. "
      "I'm not going to tell you now. I'm going to walk up on the High Moor this evening and say it to the stags. They won't mind it. But the moor's full of ogres again, and the kites follow me about because they've got used to there being something at the end of it. Would you clear me an evening?",
      [kill("Boulderfist Ogre", 6, "arathi_west"), kill("Carrion Kite", 6, "arathi_west")],
      "If you hear somebody talking up there, then that's only me.",
      "I said it. It took hardly any time. I'd thought that it'd take all night.\n\nThey all looked up, at the end, the whole herd. Then they went on eating.\n\nI've still got the axe. It's been in the bottom of my bag. I don't want to throw it at anybody, and it's a good axe, and I thought of you.", "ninety_names"),
    q("ninety_names", "Ninety and One", "arathi_wall_warden", "arathi_west", 31, 1,
      "I stood at this gap for a year and a half before anybody came through it, and then it was you. I've told that story so often that people do my voice.\n\nI kept a list, do you remember? It had ninety names on it. They were all the people who'd gone out through that gap before I got here, and who hadn't come back. I'd given up on it. I only read it at night to keep my hand in. Well, one of them's walked in. She's about sixty. She went out when she was nineteen, to look at the sea, and she liked it. "
      "She says that there are others, on the road behind her, and that they're slow. There are Syndicate on that road.",
      [kill("Syndicate Footpad", 7, "arathi_west"), kill("Syndicate Prowler", 5, "arathi_west")],
      "I've got the kettle on, and I've got a pencil. I've never got to cross one off before.",
      "That's seven of them! It's seven, and two of them have brought children, and one of them's brought a goat.\n\nI've got eighty-three left. I'm going to stand here for as long as it takes. I used to say that as if it was a sad thing.", None, POOL="moor"),
    q("the_second_warden", "The Ring Wants a Warden", "arathi_ring_scholar", "arathi_central", 34, 2,
      "Four circles, one line. You put down the Ring Warden for me, and I wrote a very good paper about it. I'm afraid that I left something out of the paper.\n\nIt was a job, being the Warden. It wasn't a monster, it was a post, and you made a vacancy. It's been open ever since, and the Ring's been looking for somebody who'd do. It's had a stag, and it had a tinker for a while. It's just found itself an ogre. He was called Dunmog, and he was the stupidest one in the hall, and he used to carry the water. He's holding up the stones now, and he's got light coming out of his mouth. "
      "He's asked for you by name. He's very sorry about it, and he says that it hurts.",
      [fight("the_warden", "Go to Dunmog, Who Was Given the Ring, outside Hammerfall")],
      "I've worked out how to close the post. I need about as long as it'd take you to hit an ogre a good many times.",
      "It's shut, and there's nobody needed. I've written VACANCY WITHDRAWN on the big stone, in chalk, and I felt it go.\n\nHe's all right! He's sitting up. He wants to know who's been bringing the water.", None, POOL="ring"),
    q("ambrose_supper", "Supper's at Six", "mh_josette", "menethil_harbor", 33, 1,
      "You look like you've been rode hard, cher. Sit down there. I had you in this same chair, the last time, with that arm hanging off you, and you kept telling me that you were in a hurry. Everybody's in a hurry. I had a whole ward full of folks in a hurry, back in Houma, and I'll tell you what I told them. The water doesn't care.\n\n"
      "I've started doing a supper. It's Thursdays, at six o'clock, and it's for everybody. It's for the three sides that brother Brannoc's always hollering at, and anybody who's come down the road. You put your weapon in the tub by the door. But I've got nobody who'll walk home after it, with the gators as bad as they are. I need that path cleared from here to the bend.",
      [kill("Wetlands Crocolisk", 6, "wetlands_north"), kill("Mosshide Gnoll", 6, "wetlands_north")],
      "You're coming to it as well. I wasn't asking you.",
      "That was forty-one people, and there were thirty-nine chairs. That orc sat on the coal box the whole night with his plate on his knees, and he had thirds.\n\nSomebody'd left this in the tub when they went home. I've asked all of them, and none of them'll own up to it. Every one of them looked at you.", None, POOL="harbor"),
]

SPOTS = {
    "TM_THREE": ("tarren_mill", [
        ("tarren_mill_farrier", "The farrier's shoeing a horse, and there's a Forsaken deathguard holding its head for him. The deathguard's talking to it. He used to have one just like her, he says. The farrier's gone on hammering a good while after the nail's in."),
        ("hbe_garok_sapper", "The sapper's drawing a tunnel in the dirt with a stick, and a dwarf's sitting across from him, telling him that it'd fall on his head. The dwarf takes the stick. \"There,\" he says. \"Now it won't.\" Then they both look up and see you, and the dwarf rubs it out with his boot."),
        ("hbe_mill_magistrate", "The magistrate's got two farmers in front of him, and only one of them's alive, and it's about a fence. He's been listening for an hour. In the end he asks them who's going to look after the hedge. They both say that they will."),
    ], None),
    "FW_THREE": ("freewind_post", [
        ("fw_lookout", "She stays up for an hour after her watch is over, every night, in case the next one's tired. You say it on your way past. She doesn't turn round. After a bit you can see her wipe her face on her arm."),
        ("fw_caravan_master", "He puts an extra water skin on the last wagon, and he writes it down as spillage. You say it over your shoulder. \"What are you thanking me for?\" he shouts after you. \"It was spilled, that's all!\""),
        ("pt_freewind_forge", "She straightens the little ones' practice nails after they've gone home, so that they'll think they did it right. You say it, and you keep walking, and there's a noise behind you like somebody walking into a post."),
    ], None),
}

TOPICS = {
    "mr_herd_goes_round": {
        "grass": ("It's never the same grass.", "The old man slaps his knee so hard that the tent shakes. Behind it somebody says, \"That's what HE said,\" in a very disgusted voice."),
        "lost": ("I might be lost. I don't mind it.", "There's a silence from behind the tent. Then a small voice says that he gets lost as well, quite often, and that he usually finds something. The old man doesn't say a word. He's holding his breath."),
        "company": ("I like the people that I meet on it.", "\"That isn't an answer,\" says somebody behind the tent. Then he says, \"Is it?\" The old man's looking at his hands, and he's smiling at them."),
    },
}

FIGHTS = {
    "the_deed": dict(zone="Eastern Hillsbrad", door="Tarren Mill", level=27, waves=[["Syndicate Bandit", "Syndicate Bandit", "Syndicate Spellbinder"], ["Durnholde Watchman", "Syndicate Spellbinder", "Edric Vaun, Who Had the Papers"]], where="the road outside Tarren Mill",
                     intro="He's brought a folding desk. He's set it up in the middle of the road, and he's got the deed on it with a stone at each corner. \"I'd like it noted,\" he says, \"that I asked nicely.\"",
                     between=["\"You'll be hearing from me about the wages,\" says Edric Vaun, looking at the men on the ground. He takes his spectacles off, and he folds them up, and he turns out to have a mace."],
                     won="The desk's gone over. The deed blows across the road and fetches up against the wheel of a hay cart, and nobody goes after it."),
    "the_warden": dict(zone="Arathi Central", door="Hammerfall", level=35, waves=[["Bound Sentinel", "Ring Wisp", "Bound Sentinel"], ["Dunmog, Who Was Given the Ring"]], where="the stones on the road outside Hammerfall",
                       intro="He's very big, and he's holding a stone in each hand as if they were buckets. There's light coming out between his teeth. \"Dunmog sorry,\" he says. \"It make Dunmog stand up straight.\"",
                       between=["The little lights all go into him, one after another, and he makes a small noise each time. \"Is a lot,\" says Dunmog. \"Please hit Dunmog now.\""],
                       won="It goes out of him all at once, straight up, like a flock of birds. He sits down in the road with a bump. \"Oh,\" says Dunmog. \"Is quiet in there now.\""),
}
BOSSES = {
    "Edric Vaun, Who Had the Papers": ("humanoid_warrior", 27, 1.9, "bandit_human_1", "boss", "physical", ["Notary's Mace", "Clause Four", "Calls the Bailiffs"], "Notice to Quit"),
    "Dunmog, Who Was Given the Ring": ("elemental_bruiser", 35, 2.0, "ogre_1", "boss", "arcane", ["Swings a Stone", "Light Through the Teeth", "Stands Up Straighter"], "Drops Both Stones"),
}
TUNE = {"the_deed": (1.0, 1.15), "the_warden": (1.0, 1.4)}                     # tools/sim_quest_fight.py --level
BOSS_TUNE = {"Edric Vaun, Who Had the Papers": (1.8, 1.4), "Dunmog, Who Was Given the Ring": (2.0, 1.4)}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "ash": (25, [("Lamp From the Fork of the Ash", "off_hand", "of the Prophet", None, H), ("Hat Held in Both Hands", "head", "of the Champion", _a("mail"), S), ("Six Hundred and Eleven Rings", "ring", "of the Tiger", None, A)]),
    "mill": (26, [("Waders From the Mill Dam", "feet", "of the Champion", _a("mail"), S), ("Drawn Line of the Middle", "waist", "of the Sorcerer", _a("cloth"), I), ("Passed-Plank Gloves", "hands", "of the Tiger", _a("leather"), A)]),
    "deed": (29, [("Vaun's Folded Spectacles", "head", "of the Sorcerer", _a("cloth"), I), ("Mace From Behind the Desk", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Hired Man's Good Coat", "chest", "of the Tiger", _a("leather"), A)]),
    "rim": (30, [("Blue Cloth Off the Left Horn", "neck", "of the Prophet", None, H), ("Bee in Thirty Miles of Ash", "ring", "of the Sorcerer", None, I), ("Cup-Bearer's Breastplate", "chest", "of the Champion", _a("mail"), S)]),
    "needles": (34, [("Third-Span Climbing Boots", "feet", "of the Tiger", _a("leather"), A), ("Straightened-Nail Hammer", "main_hand", "of the Champion", _w("mace_1h"), S), ("Spillage", "neck", "of the Prophet", None, H)]),
    "spring": (37, [("Warm-by-Noon Stone", "ring", "of the Prophet", None, H), ("Greaves of a Bad Watch", "legs", "of the Champion", _a("mail"), S), ("Cloak From Beside His Fire", "back", "of the Tiger", _a("cloth"), A)]),
    "moor": (33, [("The Last One That He Threw", "two_hand", "of the Champion", _w("axe_2h"), S), ("Pencil for Eighty-Three", "ranged", "of the Sorcerer", _w("wand"), I), ("Goat-Bell Necklace", "neck", "of the Tiger", None, A)]),
    "ring": (36, [("Vacancy Withdrawn", "off_hand", "of the Sorcerer", None, I), ("Dunmog's Water Yoke", "shoulder", "of the Champion", _a("mail"), S), ("Quiet After the Ring", "ring", "of the Prophet", None, H)]),
    "harbor": (35, [("Left in the Tub by the Door", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Thursday Apron", "chest", "of the Prophet", _a("cloth"), H), ("Coal-Box Gauntlets", "hands", "of the Champion", _a("mail"), S)]),
}
