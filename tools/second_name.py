"""Somebody with Your Name: the story that runs across the climbs (tools/build_climb_story.py). Kyle, 26 Dec 2026: "you can add about 10-15% more
quests for prestige. And maybe have some additional ones for prestige 5 and prestige 10 and 20 etc."

One chapter each at prestige 1, 2, 3, 5, 10 and 20. A man called Wendel Croft uses your name to get out of a bill, and then to get a farm full of people to
listen to him, and then he dies doing what somebody with that name would do. After that other people start to use it, for the same reason.
Nobody in it says why you keep starting again, and nobody asks. They only notice that you look young for it.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": "sn_" + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 3), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": "sn_" + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def letter(n, prestige, level, quest, sender, subject, body, item, look, after=None):
    return {"id": f"second_name_{n}", "quest_id": "sn_" + quest, "trigger": {"prestige": prestige, "level": level, **({"quest_done": "sn_" + after} if after else {})}, "sender": sender, "subject": subject, "body": body,
            "item": {"id": f"snq_letter_{n}", "name": item, "description": look, "icon": "qi_letter"}, "delay_hours": 2}


def take(n, label):
    return [{"type": "deliver", "target": f"snq_letter_{n}", "count": 1, "label": label}]


def kill(name, count, zone):
    return {"type": "kill", "target": name, "count": count, "zone": zone}


def fight(fid, label):
    return {"type": "fight", "target": "sn_" + fid, "count": 1, "label": label}


def look(spots, label):
    return {"type": "steps", "spots": spots, "label": label}


LETTERS = [
    letter(1, 1, 12, "eleven_nights", "Delia Thorne", "About your bill",
           "You don't know me, and until this spring I'd have said the same about you. Somebody with your name took my back room in Ratchet for eleven nights. He told everybody about the things that you've done, and he told it well, and then he went out through the window and he left the bill on the pillow. "
           "I've met two people since who say that they've really met you, and neither of them said anything about a mustache. I'd like to have a look at your face. I'm by the south end of the harbor, and I'm not angry any more, or not with you. Delia Thorne.",
           "Bill for Eleven Nights", "It's a long bill, and somebody's drawn a small mustache in the margin."),
    letter(2, 2, 28, "the_man_himself", "Wendel Croft", "I owe you a window",
           "I'm the one who used your name in Ratchet. I'm sorry about it, and I'm sorry about the window, and I've got nine silver put by for Miss Thorne. I wouldn't write to you if it was only that. I've done it again, and this time there are people in it. "
           "I told a farm full of families that I was you, and that I'd see them safe, and they believed me. There are a great many Syndicate between here and there and I'm one man with a borrowed sword. I'm in Tarren Mill. I've shaved it off, if that helps. Wendel Croft.",
           "Wendel Croft's Letter", "He started to sign it with your name, and he's crossed that out and signed his own.", after="your_good_name"),
    letter(3, 3, 42, "we_have_buried_you", "Hesper Dunn", "A matter of a stone",
           "I keep the tally at Steamwheedle Port, and I like things to add up. In the autumn we buried you at the end of the quay. I've got it written down, with the date and what the stone cost. "
           "Yesterday a sailor told me that he'd bought you a drink in Everlook this month, and he was sober when he said it. So I've got one of you too many, and I don't know which column to put you in. Would you come and stand in front of me, please? Hesper Dunn, Tally-Clerk.",
           "Page From a Tally Book", "Your name's on it, with a line through it, and the line's been drawn with a ruler.", after="the_farm_road"),
    letter(4, 5, 53, "nine_of_you", "Gravewarden Osric Vey", "There are nine of you",
           "I write down everybody who comes to Light's Hope to fight, so that I know what to put over them afterward. This month I've written your name down nine times. One of them's a girl of about nineteen. One of them's a tauren. "
           "I asked them, and they all looked me in the eye and said that yes, that was their name, and what of it? I don't mind a lie, but I'll have to carve it. You'd better come and tell me what's going on. Osric Vey.",
           "The Gravewarden's List", "It's nine lines long, and they're all the same.", after="whose_name"),
    letter(5, 10, 60, "four_hundred_letters", "Postmaster Quill Sparkfeather", "You've got post",
           "I've got four hundred and twelve letters here with your name on them, and I've run out of shelf. I sent the first few on to you, and they came back, because they aren't for you. They're for the one who dug out the well at Bloodvenom, and the one who sat up with the sick at Brill, and the one who found the dog. "
           "Every one of them says thank you, and not one of them says it to the right person. You're the only one with that name whose address I've got. Please come to Everlook, and bring a bag. Quill Sparkfeather, Postmaster.",
           "Notice of Held Post", "It says that you have ten days, and somebody's gone over the ten and made it forever.", after="hold_the_wall"),
    letter(6, 20, 60, "the_wrong_sort", "Sergeant Marisol Reyes", "Somebody's using it badly",
           "You told us once that it was all right, and we've been careful with it. There are more than two hundred of us now. I thought that you should hear this from one of us before you hear it from anybody else. "
           "There's a crew on the road south of the chapel who stop carts in your name. They say it's a toll for everything that you've done, and people pay it, because they think that they owe you. An old man gave them his horse. We'd like to go and see them, and we'd like it if you were there. We're at Light's Hope, and we've all got our boots on. Marisol.",
           "Folded Note From Light's Hope", "There are two hundred and eleven names on the back, and they're all their own.", after="what_they_said"),
]

NPCS = [{"npc_id": "sn_wendel", "name": "Wendel Croft", "zone": "tarren_mill", "near": "tarren_mill_farrier", "race": "human", "gender": "male", "appearance_variant": 3, "prestige": 2, "until": "sn_whose_name",
         "greeting": "I've been practicing what I'd say to you, and I've forgotten all of it. My name's Wendel."}]

QUESTS = [
    # ------------------------------------------------------------------------------------------------ prestige 1: Ratchet, 12
    q("eleven_nights", "Eleven Nights", "item:snq_letter_1", "ratchet", 12, 1, LETTERS[0]["body"], take(1, "The bill taken back to Delia Thorne in Ratchet"),
      "Ratchet's on the coast of the Barrens, and she's by the south end of the harbor.",
      "Well, you haven't got a mustache, and you haven't got the voice either. He had a lovely voice.\n\nI don't want your money. I've been thinking about it, and what bothers me isn't the bill. He fixed my stove on the third night. He never said anything about it, I only found it working. "
      "People who are going to rob you don't generally fix the stove, and I'd like to know what I had in my back room.", "what_you_did", to="ratchet_human_expat"),
    q("what_you_did", "What You Did in the Spring", "ratchet_human_expat", "ratchet", 12, 1,
      "He was here for eleven nights and he wasn't in my room for most of it. I asked about after he'd gone, and I got three different stories, and I didn't believe any of them, so I went and looked. There's his table at the tavern, because Bill won't let anybody wipe it. There's something down on the dock that Zulraka won't talk about. "
      "And there's the wall behind Fizzle's shop, where somebody painted your name as high as my shoulder. I went round all three and I came home and sat down for a while. I'd like you to do the same, and then I'd like you to tell me what you think of him.",
      [look("WHAT_YOU_DID", "Look at the tavern table, the mended mooring on the dock, and the painted wall")],
      "Go to the table first. It makes more sense in that order.",
      "That's what I thought as well.\n\nHe lied to all of them. He sat there and said that he was you, and he drank on it, and then a rope went on the dock at midnight and there was a boy in the water, and he was the one who went in. He could have stopped lying right then. They'd have bought him a drink under any name he liked.\n\n"
      "I think that he didn't believe it'd count. There's something else, and you won't like it as much. He borrowed money.", "your_good_name"),
    q("your_good_name", "Your Good Name", "ratchet_human_expat", "central_barrens", 14, 1,
      "It was forty gold, and he borrowed it in your name from a man called Haddo, who buys what people owe and then goes and gets it. He gave most of it to the boy's mother, as far as I can find out, and I don't suppose that Haddo will care. He's on the road outside the town with some of his friends. "
      "He's asking for you, by name, and he's got a description, and it's got a mustache in it. You could walk round him. But he's asking everybody who comes through the gate, and he isn't asking nicely, and a girl from the tannery came in this morning with a cut lip.",
      [fight("the_debt", "Talk to Haddo the Collector about the debt, on the road outside Ratchet")],
      "He's got a stick with a silver top. Watch the stick.",
      "I heard it from here. I expect they heard it at the Crossroads.\n\nI'm going to write it off. The room, I mean, and the window. You can tell him so if you ever run into him. You can tell him that the stove's still going, too.\n\nYou look very young for it all, if you don't mind my saying so. I'd have thought that you'd be older by now.", POOL="debt"),
    # ------------------------------------------------------------------------------------------------ prestige 2: Tarren Mill, 28
    q("the_man_himself", "The Man Himself", "item:snq_letter_2", "tarren_mill", 28, 2, LETTERS[1]["body"], take(2, "Wendel Croft's letter answered, in Tarren Mill"),
      "Tarren Mill's in the hills above Hillsbrad. He says that he's shaved it off.",
      "You came yourself. I thought that you might send somebody to hit me.\n\nI'm not going to tell you that I meant well, because I didn't, the first time. I wanted a bed. When I say my own name, people look over my shoulder to see if there's anybody better coming. I said yours and they pulled out a chair.\n\n"
      "Then I said it to the Harrow farm, on the east road, because the Syndicate had told them to be gone by the end of the week, and I couldn't get any of them to listen to Wendel Croft. They listened to you. They unpacked, because you'd told them that they'd be all right.", "somebody_better", to="sn_wendel"),
    q("somebody_better", "Somebody Better Coming", "sn_wendel", "eastern_hillsbrad", 28, 2,
      "There are six families on it, and eleven of them are children, and I counted because I was trying to work out how many I could carry. The Syndicate are all along the road below the farm, and they've got a couple who do magic, and those are the ones who worry me. I've been out twice at night with this sword. I got one, and I was sick afterward, and he wasn't even the big one. "
      "If you could clear the road, then I could walk the little ones down it to the mill while you've got them looking the other way. I'm good at walking people places. It turns out that they'll follow you if you sound as if you know where you're going.",
      [kill("Syndicate Bandit", 8, "eastern_hillsbrad"), kill("Syndicate Spellbinder", 5, "eastern_hillsbrad")],
      "I'll be behind you, and I'll be talking the whole time. It keeps them from crying.",
      "All eleven are down, and nobody's lost a shoe. One of them told me that I'm not as tall as you're supposed to be.\n\nI said no, I'm not, am I? And I told her my name. It just came out. She thought about it, and she said that it was a good name for a horse.\n\nThe grown-ups won't leave. It's their farm. So there's still the rest of it to do.", "the_farm_road"),
    q("the_farm_road", "The Farm on the East Road", "sn_wendel", "eastern_hillsbrad", 30, 2,
      "The man who gave them until the end of the week is called Rhosk, and it's the end of the week. He'll come up the road himself, because he said that he would in front of his men. I'm going to be there. I know that I'm not any use, but I'm the one who told them to unpack, and I'm not going to be the one who's somewhere else. "
      "I'd take it very kindly if you were there too. If it goes wrong then I want you to get them out, and not me. I've thought about that a good deal and I'm quite sure about it.",
      [fight("the_farm", "Stand at the Harrow farm with Wendel Croft when Captain Rhosk comes up the road")],
      "They've made soup. I told them that we'd have it after.",
      "It's very good soup.\n\nHe came straight at me, did you see? He asked which one of us was you, and I said that I was. I don't know why I did it. I thought that it'd give you a clear run at him, and it did, so that's one time that it was good for something.\n\n"
      "That's the nine silver, for Miss Thorne. I've written her a letter to go with it. I'm not going to use your name again. I've got an idea that I might see how I get on with mine.", POOL="farm"),
    # ------------------------------------------------------------------------------------------------ prestige 3: Steamwheedle Port, 42
    q("we_have_buried_you", "We've Buried You", "item:snq_letter_3", "steamwheedle_port", 42, 3, LETTERS[2]["body"], take(3, "The page taken back to Tally-Clerk Hesper Dunn at Steamwheedle Port"),
      "Steamwheedle Port's on the coast in the north of Tanaris. She'll be at her desk.",
      "I see that it's you. You're quite certain?\n\nThen I've got a man in the ground that I don't have a name for, and I don't like that at all. He came through in the autumn, on foot, and he was helping at the ferry for his keep. He didn't tell anybody what he was called. We only had it from the last thing that he said.\n\n"
      "I wrote down what I was told. I'd like you to go and look at it all with your own eyes, and I'll get a clean page.", "what_the_rope_did", to="stw_tally_clerk"),
    q("what_the_rope_did", "What the Rope Did", "stw_tally_clerk", "steamwheedle_port", 42, 3,
      "It was the night that the Drownbell came in close and put two shots into the ferry. There were thirty-one people on it, and it was going down by the front, forty yards out, in the dark. Somebody ran the length of the quay with a line round his waist and jumped. The line's still on the post, because nobody's wanted to take it off. The ferry's pulled up on the stones, what's left of it. "
      "The grave's at the end, where you can see the water from. I'd like you to look at them in that order, please, because that's the order that it happened in, and I've got it wrong once already.",
      [look("ROPE", "Look at the line on the post, then the ferry, then the grave at the end of the quay")],
      "The post is by the crane. You'll see where the wood's been cut.",
      "Thirty-one went into the water and thirty-one came out along the rope. He'd wedged himself in the front of her so that it'd hold, and she went down with him in it.\n\nThe last one along was a boy, and he asked him who he was, and he told him your name. The boy said that he laughed when he said it.\n\n"
      "You know who it is, don't you? I can see that you do. Then you'll want to do something about the Drownbell, and so do I, and I've got the figures.", "the_drownbells_guns"),
    q("the_drownbells_guns", "The Drownbell's Guns", "stw_tally_clerk", "northern_tanaris", 43, 3,
      "They put into the beach west of here for water, and they bring the guns ashore to dry the powder out. I've had somebody count them every night for a month. There are always deckhands with them, and there's a gunner called Marl Oxley, and he's the one who laid the shot. He tells people about it. He says that it was the best shooting he's ever done, at that range and in that light, and he does the noise. "
      "I'm not a violent person. I've never so much as thrown a pen at anybody. I'd like you to take the gun off him, and I'd like it if he understood why.",
      [kill("Drownbell Deckhand", 8, "northern_tanaris"), fight("the_gunner", "Find Marl Oxley and his gun on the beach")],
      "I've put a mark on the map. It's accurate to about ten yards.",
      "Thank you. I've written it down. I pressed so hard that it's gone through to the next page.\n\nThere's only the stone left, now. The mason's here until tomorrow. I can have him cut the right name on it, or I can have him leave it as it is. I've thought about it all day, and I can make it come out right either way, and I've never been able to say that about anything before. "
      "I think that it ought to be up to you.", POOL="gunner"),
    q("whose_name", "Whose Name It Is", "stw_tally_clerk", "steamwheedle_port", 43, 3,
      "I'll tell you what I've got on both sides. If we cut his own name on it, then it's true, and anybody who knew him can find him, and the boy will know what to call him. If we leave it, then it says what he chose to say, with nobody making him, when it was the last thing that he was going to say to anybody. I've got a line for each of them and they're the same length. "
      "I'd be glad if you'd go and stand there for a minute before you tell me. It's what I did. It didn't help, but I was glad that I'd done it.",
      [{"type": "dialogue", "target": "stw_tally_clerk", "count": 1, "topics": ["his", "yours", "both"], "need_any": True, "label": "Tell Hesper Dunn what should be on the stone"}],
      "Take as long as you like. I've told the mason that he's staying for supper.",
      "Then that's what it'll say, and I'll see to it myself.\n\nI've closed the page. I've put him under Paid.", None),
    # ------------------------------------------------------------------------------------------------ prestige 5: Light's Hope, 53
    q("nine_of_you", "Nine of You", "item:snq_letter_4", "lights_hope_chapel", 53, 5, LETTERS[3]["body"], take(4, "The list taken back to Gravewarden Osric Vey at Light's Hope Chapel"),
      "Light's Hope is in the east of the Plaguelands. He'll be out by the graves.",
      "That makes ten of you.\n\nI've put crowns over kings and I've put sticks over people that nobody could tell me a thing about, and I've never had this before. I asked the tauren if he knew the girl, and he said that he'd never seen her in his life. They came separately. They've each got a bunk in a different tent. "
      "They'll talk to you, I should think. Somebody ought to find out what they want before the next time that the bell goes.", "ask_them", to="epl_cg_gravewarden"),
    q("ask_them", "What They're Called", "epl_cg_gravewarden", "lights_hope_chapel", 53, 5,
      "There's the girl, by the mess fire, and she won't sit with her back to a door. The tauren's mending harness along by the stables, and he's been at the same strap for two days. And there's an old fellow who sits by the well with his eyes shut and he isn't asleep. Those are the three who've been here longest. "
      "I'm not asking you to take their names off them. I've buried a good many people under names that weren't theirs, and most of them looked comfortable enough. I'd only like to be able to say that somebody asked.",
      [look("NINE", "Speak to the girl by the mess fire, the tauren by the stables, and the old man at the well")],
      "Go gently with the old one. He laughs, and then he stops.",
      "So they were on that ferry, and she'd met somebody who was on that ferry, and he'd had it from a carter in Hammerfall who'd never been near the sea.\n\nWhen you do something for somebody and they ask you who you are, you say that name, and you go. Is that all it is? It's so nobody can thank them.\n\n"
      "I've been doing this for thirty years and I'll tell you, that's as good a use for a name as I've ever come across. I'm still going to have trouble with the carving.", "hold_the_wall"),
    q("hold_the_wall", "Hold the Wall", "epl_cg_gravewarden", "eastern_plaguelands_east", 54, 5,
      "That's the bell. There's a column of them coming up out of the south, and there's something walking in the middle of it that the others make room for. The commander's got every sword she has on the gate, and that leaves the low place in the wall, where the stones came down in the spring. There's nobody for it. "
      "I went to tell her so, and I walked past the low place on the way, and they were already standing in it. All nine of them. Nobody'd told them to. The girl was tying her hair back. I thought that they might like to have ten.",
      [fight("the_wall", "Stand in the low place in the wall with the nine who use your name")],
      "I've brought a shovel. It's what I know how to hold.",
      "I didn't need the shovel.\n\nThat's nine that I wrote down and nine that walked back in, and I don't get to say that very often. The tauren's asleep against the wall, and the girl's put her coat over him, and it comes down as far as his elbow.\n\n"
      "I'm going to leave the list as it is. I've put a mark by yours, so that I'll know which one's you, but between ourselves I don't think that it matters.", POOL="wall"),
    # ------------------------------------------------------------------------------------------------ prestige 10: Everlook and round the world, 60
    q("four_hundred_letters", "Four Hundred and Twelve Letters", "item:snq_letter_5", "everlook", 60, 10, LETTERS[4]["body"], take(5, "The notice taken to Postmaster Quill Sparkfeather in Everlook"),
      "Everlook's in the middle of Winterspring. He's in the post office, behind the letters.",
      "There you are! Mind the pile. Mind that one as well.\n\nI've read a few of them. I'm not supposed to, and I'd do it again. I've got it down to three that I can't leave on a shelf, because I know who they ought to go to, or who'd know. Everybody else gets a card from me to say that it was received. I've written two hundred of those so far, and I've had to buy a new hand. It's all right, that was a joke, it's only a glove.", "for_the_window", to="ev_postmaster"),
    q("for_the_window", "For the One Who Mended the Stove", "ev_postmaster", "ratchet", 60, 10,
      "This one's from a boy in Ratchet, and he isn't a boy any more, because he's signed it from the deck of his own boat. A man pulled him out of the harbor when he was seven, and then the man was gone out of a window before anybody could shake his hand. He's named the boat after him. He's used your name for it, naturally, because that's the only one that he was ever given. "
      "I think that there's somebody in Ratchet who could put him right, if she wanted to. I looked in my book for who'd sent you a bill from there.",
      [{"type": "deliver", "target": "snq_boat_letter", "count": 1, "label": "The sailor's letter taken to Delia Thorne in Ratchet"}],
      "It smells of fish. That's how I know it's genuine.",
      "He called the boat after him?\n\nI'll go down and tell him. No, I'll write it down, or I'll only cry on him, and he's got customers. It was Wendel. I had a letter from him once, with nine silver in it, and the spelling was terrible.\n\n"
      "I never did fix that window. I put a curtain over it. People ask me about it, and it's the best story that I've got.", "for_the_farm", to="ratchet_human_expat", grant_items={"on_accept": [{"item_id": "snq_boat_letter", "name": "Letter From a Boat", "category": "quest", "description": "It's been wet and it's been dried out, more than once.", "icon_id": "qi_letter"}]}),
    q("for_the_farm", "For the One Who Wasn't Tall", "ratchet_human_expat", "tarren_mill", 60, 10,
      "The postmaster's sent this one on to me, with a note to say that you'd be along. It's from a girl who grew up on a farm in Hillsbrad. She says that somebody walked her down a road in the dark when she was little, with ten other children, and he talked the whole way so that they wouldn't hear what was happening behind them. She's got a horse now, and she's called it Wendel, and she'd like him to know. "
      "She doesn't know that it was him. She says it's only the name of a nice man that she met once. Commander Thorne at the mill will know where to find her.",
      [{"type": "deliver", "target": "snq_farm_letter", "count": 1, "label": "The girl's letter taken to Commander Vellis Thorne in Tarren Mill"}],
      "He's no relation of mine, and I did ask.",
      "I know her. She brings the milk down.\n\nI was on the wall the night that the Harrow farm held, and I saw a man walk up to Rhosk with his hands empty and say that he was you. I've never told anybody, because I had orders not to go up there, and I didn't, and he did.\n\n"
      "I'll take it to her myself, and I'll tell her who the horse is.", "for_the_boy", to="tarren_mill_commander", grant_items={"on_accept": [{"item_id": "snq_farm_letter", "name": "Letter With a Hoofprint On It", "category": "quest", "description": "She's drawn round the horse's foot, and then she's run out of paper.", "icon_id": "qi_letter"}]}),
    q("for_the_boy", "For the One on the Rope", "tarren_mill_commander", "steamwheedle_port", 60, 10,
      "There's a third one, and it came up with the first two in the same bag. It hasn't got an address on it. It's from the last one who came along that rope at Steamwheedle, and there's hardly anything in it. He's counted up the thirty-one, and who they've married, and how many children they've had since, and he's put the number at the bottom and drawn a line under it. "
      "I'm not good at this sort of thing. I should think that the person you want is the one down there who likes it when things add up.",
      [{"type": "deliver", "target": "snq_rope_letter", "count": 1, "label": "The sum taken to Tally-Clerk Hesper Dunn at Steamwheedle Port"}],
      "It's eighty-eight, if you were wondering, because I had a look.",
      "It's eighty-eight people, and all of them off the one rope.\n\nI've checked it, and he's forgotten the Bolts' twins, so it's ninety. Would you hold this for a moment? I've got something in my eye, and it's ink.\n\nI put him under Paid, and that was wrong. I'm going to have to open the page again. It isn't finished, is it? It's still going up.", "what_they_said", to="stw_tally_clerk",
      grant_items={"on_accept": [{"item_id": "snq_rope_letter", "name": "A Sum, With a Line Under It", "category": "quest", "description": "He's shown his working.", "icon_id": "qi_papers"}]}),
    q("what_they_said", "What They All Said", "stw_tally_clerk", "everlook", 60, 10,
      "The postmaster will want to know what to do with the other four hundred and nine. I've had a thought about it, and I've worked out what it'd cost, and it isn't much. He should put them up. There's a long wall in that post office, and people have to stand there and wait, and it'd give them something to read. If somebody comes in who dug out a well at Bloodvenom, then they'll find it, and they needn't say a word to anybody. "
      "Would you take him this? It's the measurements. I had to guess at the height of the ceiling, and it's been bothering me.",
      [{"type": "deliver", "target": "snq_measurements", "count": 1, "label": "Hesper Dunn's measurements taken to Postmaster Quill Sparkfeather"}],
      "Tell him to use the small nails.",
      "She's guessed it to the inch. Who is this woman, and does she want a job?\n\nI've put the first row up already. There was a tauren in here just now with a pair of very small gloves in his belt, and he stood in front of the third one along for a long time. Then he bought a stamp and he went out. He didn't have a letter with him.\n\n"
      "I've kept one back for you. It isn't from anybody. I wrote it, and it says thank you for the name.", POOL="letters", to="ev_postmaster", grant_items={"on_accept": [{"item_id": "snq_measurements", "name": "Measurements for a Wall", "category": "quest", "description": "There's a drawing of a nail, with its length.", "icon_id": "qi_papers"}]}),
    # ------------------------------------------------------------------------------------------------ prestige 20: Light's Hope, 60
    q("the_wrong_sort", "The Wrong Sort of You", "item:snq_letter_6", "lights_hope_chapel", 60, 20, LETTERS[5]["body"], take(6, "Marisol Reyes's note answered, at Light's Hope Chapel"),
      "She's at Light's Hope, and so's everybody else, by the sound of it.",
      "I told them that you'd come. I've had two hundred people ask me if I was sure, and I said yes every time, and I was very nearly telling the truth.\n\nIt's a man called Garrick Sloane. He heard about it in a tavern, the same as anybody. He heard that there was a name that opens doors, and he didn't stay for the rest.", "give_it_back", to="epl_lh_volunteer"),
    q("give_it_back", "Give It Back", "epl_lh_volunteer", "eastern_plaguelands_east", 60, 20,
      "I went down there on my own, first, without a sword. I thought that he might not know. So I told him about the ferry, and the wall, and the well at Bloodvenom, and he listened to all of it, and he never yawned. Then he said that it sounded as if a great many people owed him money. "
      "There are thirty of them, and they've got a chain across the road, and they've hung your name on it on a board. We talked about it last night, all of us, and we don't want him hurt because he's a thief. The country's full of thieves. We want it back. I think that he'll only give it to you.",
      [fight("the_toll", "Go to the chain across the south road, and take your name back from Garrick Sloane")],
      "We're all coming. We'll stand where he can count us.",
      "Did you see his face when they started to tell him their names? It was their own ones that they gave him. All two hundred and eleven, one after another, and the old man from the well went last and he had to be reminded.\n\nI don't believe that we're going to need yours as much, after today. I think it was a place to stand until we'd got the hang of it. But I'd like to keep it for the new ones, if that's all right with you.\n\n"
      "The old man's got his horse back. He says that it's thinner, and that he forgives everybody.", POOL="toll"),
]

SPOTS = {
    "WHAT_YOU_DID": ("ratchet", [
        ("ratchet_drunk_sailor", "There's a map of the whole world on this table, and it's been drawn in beer and then gone round with a knife so that it'd stay. There are crosses on it, at places that you've been. He's got most of them right. In the corner, very small, somebody's carved W.C., and tried to scratch it out again."),
        ("ratchet_troll_dockhand", "The mooring's been mended with a knot that you don't see much this far from Hillsbrad. There are marks on the edge of the boards where somebody pulled himself up with one hand. Zulraka watches you looking. \"He had da boy in da other one,\" she says."),
        ("ratchet_merchant", "Your name's on the wall in blue paint, and a child did it, because the letters get smaller as they run out of room. Underneath there's a drawing of a person with a mustache standing on a big wave."),
    ], "Delia said to go to the tavern table first, and then the dock, and then the wall."),
    "ROPE": ("steamwheedle_port", [
        ("swp_tf_crane_hand", "It's good line, and it's cut into the post as deep as your thumb. It's held something a lot heavier than a man. Somebody's tied a strip of blue cloth round it, and somebody else has tied another one, and there are thirty-one of them."),
        ("swp_tf_sailor_orc", "There isn't much of the ferry left but the front of her. There's a beam there that's been jammed crossways between the ribs, and there's a place beside it where a person could get his back against the one side and his boots against the other. It must have been very dark."),
        ("swp_tf_quay_kid", "It's a plain stone, and it's your name, with the year. There's a heel of bread on top, and a toy boat, and a bar of shaving soap. There's a boy sitting on the wall behind it. \"I told him that he didn't look like you,\" he says. \"He said, no, I know, everybody says that.\""),
    ], "Hesper said the post first, and then the ferry, and then the grave."),
    "NINE": ("lights_hope_chapel", [
        ("epl_lh_volunteer", "\"I was on the ferry,\" the girl says. \"I was in the front. I was the one who asked him if the rope would hold, and he said that it would if he had anything to do with it.\" She pokes the fire. \"Then I pulled a man out of a cart at the Bulwark, and he asked me who I was. And I thought, well, I know what you say.\""),
        ("epl_lh_flight", "The tauren doesn't look up from the strap. \"A girl dug me out of a snowdrift,\" he says. \"She gave me her gloves. They didn't fit. I asked her for her name so that I could bring them back.\" He's got a pair of very small gloves tucked into his belt. \"I've been bringing them back for a year,\" he says, \"and I keep being needed.\""),
        ("epl_lh_innkeeper", "\"I'm a carter,\" says the old man, and he doesn't open his eyes. \"I heard it off a fellow, who heard it off a fellow. I thought, that's a good one, I'll use that.\" He laughs, and then he stops. \"I hadn't done anything yet,\" he says. \"I'd got the name, so I thought that I'd better go and find something.\""),
    ], None),
}
TOPICS = {"sn_whose_name": {
    "his": ("Put his own name on it.", "It's Wendel Croft, then, and I've got it down. I'm glad, I think. The boy's been wanting to know what to shout when he goes past in the boat."),
    "yours": ("Leave it as it is. He can keep it.", "Then it stays. You're quite right, you've still got the use of it. It'll confuse whoever does the tally after me, and I find that I don't mind."),
    "both": ("Is there room for both?", "I measured, and there is, if he cuts it small. I didn't like to suggest it. His own on the top, then, and what he said underneath. That's the longest entry I've ever made."),
}}
#: fight: zone, near what, level, waves, words
FIGHTS = {
    "the_debt": dict(zone="Central Barrens", door="Ratchet", level=14, waves=[["Road Bandit", "Bandit Cutthroat"], ["Road Bandit", "Bandit Cutthroat", "Haddo the Collector"]], where="the road outside Ratchet",
                     intro="\"You haven't got the mustache,\" says Haddo. He looks at his piece of paper, and he looks at you. \"But you answered to the name, so I expect you'll do.\"",
                     between=["\"That's extra,\" says Haddo, looking at the two on the ground, and he twists the top of the stick. It comes off, and there's a blade in it."], won="His paper's blown out of his hand. It says forty gold, and under that somebody's written \"for the boy's mother\", and it's been crossed out as if it didn't matter."),
    "the_farm": dict(zone="Eastern Hillsbrad", door="Tarren Mill", level=30, waves=[["Syndicate Bandit", "Syndicate Bandit", "Syndicate Spellbinder"], ["Syndicate Bandit", "Syndicate Spellbinder", "Syndicate Bandit"], ["Captain Rhosk"]], where="the gate of the Harrow farm",
                     intro="They stop at the gate. \"Which one of you is it?\" Rhosk calls out. \"Me,\" says Wendel, and he walks straight out toward them with his hands empty.",
                     between=["Wendel's still talking. He's telling Rhosk about a siege, and it's one of yours, and he's got the ending wrong. Nobody's looking at you at all.", "\"That's not him,\" says Rhosk, and he turns round, and he sees you."],
                     won="It's quiet, and a door opens in the farmhouse, and you can smell onions."),
    "the_gunner": dict(zone="Northern Tanaris", door="Steamwheedle Port", level=43, waves=[["Drownbell Deckhand", "Drownbell Powdermonkey", "Drownbell Deckhand"], ["Marl Oxley, Gunner of the Drownbell"]], where="the beach where the guns are drying",
                       intro="He's telling it again. He holds his arms out for the range, and he shuts one eye, and he does the noise, and somebody laughs. Then he sees who they're not laughing at.",
                       between=["\"You're dead,\" says Oxley. He's backed up against the gun. \"I put you down myself. I saw the light go out.\""], won="The gun goes over on its side in the sand, and the next wave comes up and fills it."),
    "the_wall": dict(zone="Eastern Plaguelands East", door="Light's Hope Chapel", level=55, waves=[["Darrowshire Ghoul", "Darrowshire Ghoul", "Scar Bone Construct"], ["Scar Bone Construct", "Darrowshire Ghoul", "Darrowshire Ghoul", "Darrowshire Ghoul"], ["Old Hungry, Who Walks in the Middle"]], where="the low place in the wall",
                     intro="They come up the bank without any noise. The girl looks along the line, and she counts. \"Ten,\" she says, as if that settles it.",
                     between=["Somebody asks if that was all of them, and the tauren says that it wasn't.", "The rest of them have stopped, and they're moving apart to let it through. The old man from the well opens his eyes. \"Oh, that's ugly,\" he says, quite cheerfully."],
                     won="There's nothing left coming up the bank. All along the low place people are looking to the left and the right of them, and counting."),
    "the_toll": dict(zone="Eastern Plaguelands East", door="Light's Hope Chapel", level=60, waves=[["Tyr's Hand Marksman", "Tyr's Hand Houndmaster", "Tyr's Hand Crusader"], ["Tyr's Hand Crusader", "Tyr's Hand Marksman", "Tyr's Hand Crusader", "Tyr's Hand Houndmaster"], ["Garrick Sloane, Who Wasn't"]], where="the chain across the south road",
                     intro="\"There's a toll,\" says the man at the chain, and he points up at the board. Then he reads it, and he looks at you, and he looks at the two hundred people on the hill behind you.",
                     between=["\"It's only a name!\" Sloane shouts, from the back of them. \"Anybody can have it!\" \"Yes,\" says Marisol. \"That's what it's for.\"", "He's run out of people to stand behind. He takes his coat off, and he folds it, and he picks up a very large sword."],
                     won="He sits down in the road. The first of them's coming down the hill, and she stops in front of him, and she tells him who she is."),
}
BOSSES = {
    "Haddo the Collector": ("humanoid_rogue", 14, 1.7, "bandit_human_3", "boss", "physical", ["Silver-Topped Stick", "Adds It Up", "Calls In a Favor"], "Final Notice"),
    "Captain Rhosk": ("humanoid_warrior", 30, 1.9, "syndicate_rogue_2", "boss", "physical", ["Farm-Burner's Axe", "Boot to the Gate", "End of the Week"], "Clears the Yard"),
    "Marl Oxley, Gunner of the Drownbell": ("humanoid_ranged", 43, 2.0, "pirate_bosun", "boss", "fire", ["Swivel Shot", "Powder in the Eyes", "Lights the Short Fuse"], "Best Shooting He's Ever Done"),
    "Old Hungry, Who Walks in the Middle": ("undead_beast", 55, 2.2, "dw_fused_abomination", "boss", "shadow", ["Hook and Drag", "Breathes Out", "Wants the Middle One"], "Falls On You"),
    "Garrick Sloane, Who Wasn't": ("humanoid_warrior", 60, 2.4, "bandit_human_6", "boss", "physical", ["Borrowed Sword", "Says It's Yours", "Takes the Toll"], "Everything You're Owed"),
}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "debt": (15, [("Haddo's Other Glove", "hands", "of the Tiger", _a("leather"), A), ("Stick With a Silver Top", "main_hand", "of the Champion", _w("mace_1h"), S), ("Delia's Spare Shawl", "back", "of the Prophet", _a("cloth"), H), ("Blue-Painted Charm", "neck", "of the Sorcerer", None, I)]),
    "farm": (31, [("Harrow Farm Boots", "feet", "of the Tiger", _a("leather"), A), ("Rhosk's Dented Breastplate", "chest", "of the Champion", _a("plate"), S), ("Soup Ladle, Two-Handed", "two_hand", "of the Prophet", _w("staff"), H), ("Hood for a Night Road", "head", "of the Sorcerer", _a("cloth"), I)]),
    "gunner": (44, [("Oxley's Shooting Gloves", "hands", "of the Hunt", _a("mail"), A), ("Belt of Thirty-One Ribbons", "waist", "of the Prophet", _a("cloth"), H), ("Ferry-Rib Shield", "off_hand", "of the Defender", _w("shield"), S), ("Ring Off a Gun Carriage", "ring", "of the Sorcerer", None, I)]),
    "wall": (56, [("Coat as Far as His Elbow", "back", "of the Tiger", _a("cloth"), A), ("Very Small Gloves, Let Out", "hands", "of the Prophet", _a("cloth"), H), ("Low-Wall Greaves", "legs", "of the Champion", _a("plate"), S), ("The Tenth Name", "neck", "of the Sorcerer", None, I)]),
    "letters": (63, [("Postmaster's New Hand", "hands", "of the Sorcerer", _a("cloth"), I), ("Signet of the Long Wall", "ring", "of the Tiger", None, A), ("Letter Opener From Everlook", "main_hand", "of the Prophet", _w("dagger"), H), ("Belt of Small Nails", "waist", "of the Champion", _a("plate"), S)]),
    "toll": (66, [("Your Name, Off a Board", "neck", "of the Champion", None, S), ("Cloak of Two Hundred and Eleven", "back", "of the Tiger", _a("cloth"), A), ("Ring the Old Man Gave Back", "ring", "of the Prophet", None, H), ("The Sword Sloane Folded His Coat For", "two_hand", "of the Champion", _w("sword_2h"), S), ("Sash From the Hill", "waist", "of the Sorcerer", _a("cloth"), I)]),
}
