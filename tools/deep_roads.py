"""Deep roads: the eastern sea and the Unwound Hours, for somebody who's got back up to sixty again. The seventh batch of the quests that only open with a
prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. Both of these places keep their own sort of time. The Oaren have been doing the same patient things for a thousand years, and behind the
Lodge's doors it's always the same evening. Somebody who's been through more than once is the only one there who isn't odd.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "xr_", "climb_deep_roads", "DEEP ROADS"


def q(qid, title, giver, zone, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": 60, "level_max": 60, "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "ship_cutlery": ("Fork Off the Leeward Star", "It's got LS on the handle, and a barnacle's been using it as a house.", ["Clambed Crab", "Pearlthief Murloc"]),
    "bent_glaive": ("Warden's Practice Glaive", "It's blunt on purpose. Somebody's sharpened it.", ["Brine Court Myrmidon", "Brine Court Tidehunter"]),
    "glow_letter": ("Bead With a Light in It", "It goes long, long, short, long. That's somebody's name.", ["Abyssal Lanternfish", "Darklight Siphonophore"]),
    "unnamed_thing": ("Something That Isn't Called Anything", "It's round, and it's warm, and you don't know the word for it, because there isn't one.", ["Tidepool Clatter", "Lesser Thrumble"]),
    "first_try": ("A Maker's First Try", "It's a hand. It's got six fingers, and somebody's crossed one out.", ["Rough Cut", "Chisel-Hand"]),
    "wish_slip": ("Wish Off a Lantern", "'For Nana's knee.'", ["Lamp-Drunk Moth", "Canal Serpent"]),
    "hinge": ("One of Kurzul's Hinges", "It's a very good hinge.", ["Unarrived Watchman", "Unarrived Builder"]),
    "green_wick": ("Green Lamp Wick", "If you hold it next to your own hand, then your hand looks dead.", ["Cadet of the Ninth", "Toll Collector"]),
    "shop_sign": ("Letter Off a Shop Sign", "It's a gold G. It came off the front of somewhere.", ["Rust Walker", "Ivy Guard"]),
    "stolen_lamp": ("Lamp Off the Low Street", "It's still lit. Whoever had it was keeping it that way.", ["Lamp Thief", "Fevered Digger"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ the sea
    q("table_for_sixty", "Table for Sixty", "pw_castaway_cook", "pearlwatch", 1,
      "I've cooked for sixty castaways on a beach with one pot and no salt, and I never complained, except to everybody.\n\nIt's the anniversary on Saturday. It's four years since the Star went on the rocks. We're all still here. We've lost nobody, d'you know that? There's not one of us gone, and there's two extra. So I'm doing it properly. I want a tablecloth, I want three courses, and I'm not having my captain eat a pudding with her fingers. "
      "We had four hundred pieces of cutlery on that ship. I've got one spoon. The crabs have had the rest, and I've seen a murloc with a cake slice.",
      [fetch("ship_cutlery", 10), kill("Murloc Brinecaller", 5, "pearl_lagoon")],
      "I don't mind about matching. I do mind about fish forks, but I'll keep it to myself.",
      "Sixty-two places laid, and there's one at the end that's yours, so sit down! I've done a trifle.\n\nThe captain made a speech. She said, 'I promised you Cairns by Tuesday.' And they all shouted, 'Which Tuesday?' They do it every year.", "careless"),
    q("careless", "Five Minutes and One Second", "pw_young_diver", "pearlwatch", 1,
      "I can hold my breath for five minutes. You've heard about it. Everybody's heard about it, I tell them. I've been stuck on five minutes for four years, and Nenek did seven when she was my age, and she never says so, she only looks at the sky and hums.\n\nI know what it is. It's when I get to the edge of the reef, and I see the wall go down, and I think about what's looking up at me. My chest goes. It's got nothing to do with air. "
      "I want to go out to the drop tomorrow, all the way, without a pearl. I'd like it if there was a bit less looking up at me. Just the once, just so that I know if it's me or the sharks.",
      [kill("Reef Shark", 7, "reef_wall"), kill("Banded Sea Krait", 6, "reef_wall")],
      "Don't tell Nenek. She'll know, but don't you be the one who told her.",
      "Six minutes and forty! I'd have done seven, but I started laughing. I was sitting on the edge with my feet hanging over, and it was so *blue*, and there was nobody there but me.\n\nNenek was on the jetty with a towel. She'd counted it as well. She only said, 'Your grandfather used to laugh.' I never knew that.", None, POOL="lagoon"),
    q("blunt_on_purpose", "Slowly", "td_warden_captain", "tidelight", 1,
      "You've come back to us. You were away for a long time. It was nearly a year, so I've only just noticed.\n\nI drill my wardens slowly. You laughed at it, the first time, but you did it into your hand, so I thought well of you. We've got glaives for it that don't cut. They were made blunt, a thousand years ago, by somebody who'd lost a friend to an accident. There are thirty-one of them. There were thirty-one of them. The Brine Court's taken the rack, and they've put an edge on them. "
      "I've got other glaives, and they're better ones. But I've been trying to teach my people that you can learn to fight without anybody being hurt, and I need the thing that I was pointing at.",
      [fetch("bent_glaive", 8), kill("Brine Court Siren", 5, "holdfasts")],
      "Please don't hurry. I've told the class that it'll be about a week.",
      "They're all here. The young ones are filing the edges off again. It'll take them until the spring, and they've asked if they can sing.\n\nYou were quick. I'm not criticizing. I timed it, against how long I'd have taken, and I believe that you've given me back about four months. I shan't know what to do with them.", "good_morning"),
    q("good_morning", "How They Say Good Morning", "cw_light_reader", "reef_wall", 1,
      "I need you to tell me honestly if I've lost my mind. I've been learning to read these people for four years, and I've got good. I can do jokes. I can do the subjunctive.\n\nWell, there's a fish. It's a lanternfish, it's a horrible little thing with teeth, there are a million of them down on the Plains, and they flash. Everybody says that it's to catch things. And I was sitting there on Tuesday with my notebook, being bored, and one went past me and said 'left a bit'. It's terrible grammar. It's about nine hundred years out of date. But that's what it said. "
      "I think that somebody taught them. I think that it was for the ones who used to walk down there in the dark. I want a good handful of the lights, and I'll sit up with a lamp, and I'll see how much of it's still sense.",
      [fetch("glow_letter", 8), kill("Gulper Eel", 5, "glow_plains")],
      "If one of them says anything to you, then write it down. I don't care how silly it is.",
      "'Mind the edge.' 'Not far now.' 'Your mother has made the soup.' It goes on, there's hours of it. They've been saying it to nobody for nine hundred years, and they've been teaching it to their children.\n\nI told the Light-Speaker. All of his lights went out, and then they came back up one at a time. He's gone down there by himself. He said that he wanted to be told to mind the edge.", None, POOL="lights"),
    q("vigil_shift", "The Night Off", "lg_vigil_warden", "lastglow", 2,
      "My breastplate's been cracked four times, and mended four times, and I've stood this watch for a hundred and sixty years. I've never had a night off. It isn't that nobody offered. I'd say to them, 'Who'd do it?' and that would be the end of it.\n\nMy sister's child is going to have his light named, up in the city, tomorrow. I missed hers. I missed her wedding. I've got a very good record. "
      "You stood next to me once, for most of a night, and you didn't talk. I've thought about that. The horrors come up at about the middle of the dark, and there's always one that waits until you think that they've finished. It's no harder than that. I've written it on a stone for you.",
      [kill("Trench Horror", 8, "lantern_trench"), kill("Whisperspawn", 8, "lantern_trench")],
      "I'll go, then. I'm going now. I've left you my stool.",
      "He's a green. He's a little bright green, and he's got no idea how to turn it down. They put him in my arms, and he lit up the whole of my front, all of the mends. You could see every one.\n\nIt was quiet, was it? There was one that waited? There always is. Thank you. You can have your night back whenever you want it, I've got a taste for them now.", None, POOL="vigil"),
    q("my_grandmothers_knife", "One Breath and a Knife", "db_ama_hana", "glow_plains", 4,
      "My grandmother was an ama, and she'd have laughed at this pearl that I've got in my mouth. I dream about her down here. It's the pressure, Ines says. It isn't the whisper, I've checked, I asked her something that only she'd know, and she told me off for it.\n\nLast night she said, 'You're not looking after that floor.' The ama don't just take, you see. You turn the stones back over. You move the little ones to where they'll do better, and you leave the oldest one. I've been diving this Plain for four years, and I've only ever gone through it. "
      "There are vent crawlers on the south beds so thick that nothing else can get its foot in. I'd like to put it back how it should be. It's only gardening. It's just very dark, and the weeds have got claws.",
      [kill("Vent Crawler", 9, "glow_plains"), kill("Smoker Elemental", 6, "glow_plains")],
      "Leave the oldest one, if you can work out which it is. She'll have a face like mine.",
      "I went round after you, and I turned all the stones back. There were babies under every one, no bigger than rice.\n\nShe came last night, and she didn't say anything, she just walked up and down it with her hands behind her back. Then she nodded. In my family that's a parade."),
    # ------------------------------------------------------------------------------------------------ the Unwound Hours
    q("dont_name", "Don't Name Anything", "cvl_door_first", "long_lodge", 1,
      "I told you not to name anything while you were through there, because it sticks. I say it to everybody. Then I found out that we'd got a gnome in there with a *notebook*.\n\nHe's been at it for months. He's got through nearly all of it, and he's a decent lad, but he's started to run out. He called a fish 'Fish Again'. And the thing is that it's worked. There's a whole sort of animal now that's only half there, because he wasn't trying. They bump into things. "
      "So I've had a word with him, and he's going to go back over the bad ones. But there's a lot down by the tide pools that he missed altogether, and I'd like them brought back here, where I can keep them in a box with the lid on until somebody's thought of something good.",
      [fetch("unnamed_thing", 8), kill("Fevered Thrumble", 5, "unnamed_shore")],
      "If you catch yourself thinking 'it looks like a', then stop thinking.",
      "There, put it in with the others. No, don't tell me what it reminds you of!\n\nI had a peep last night. I've been a Doorwarden for sixty years, and I've got nine children, and I've never had any trouble at all with names. I looked at one of them, and I thought, well, you're a pebble. And d'you know what, that's where they came from.", "rough_hand"),
    q("rough_hand", "Six Fingers, One Crossed Out", "cvh_lost_maker", "unfinished_hills", 1,
      "THE OTHERS ARE LATE. I've kept the dust off. I've been told that I may ask for help, and that it isn't a failing.\n\nThere's a yard, and it's where the first tries are kept. I was instructed to tidy it. I don't think that it's untidy. I think that they were thrown away. I've been looking at them. There's a hand, and it's got six fingers, and one of them's been crossed out, very small, with a chisel. Somebody stood there, and they thought about it. I wasn't told that they thought about it. "
      "Some of it has got up and is walking about with the good stone. I'd like the tries back. I'm going to put them on a shelf, in the order that they were made, and I'm going to write on the shelf, 'LEARNING'.",
      [fetch("first_try", 8), kill("Block-Hauler", 6, "unfinished_hills")],
      "It isn't in my instructions. I've looked, and it doesn't say that I can't.",
      "THE SHELF IS FULL. It's the best thing in the yard.\n\nThe one at the end's me. I found it at the back. I've got it the wrong way round, and there's a note on it that says, 'Nearly.' I've read it a number of times. I thought that you ought to have one of them. It's a try at a gift.", None, POOL="yard"),
    q("wishes", "What You Want for Next Year", "cvn_hostess", "lantern_provinces", 1,
      "You've come for the festival! You must have a lantern, everybody has a lantern. You write what you want for next year on it, and you put it on the water.\n\nThere's a nuisance with them tonight. They go down as far as the lake, and then the moths get them, or the serpents pull them under for the candle, and people have been fishing them out and trying again, and there are children crying. It's such a small thing, isn't it? I'd let it go. But I don't know what's the matter with me this evening. I keep thinking that they've really got to get there. "
      "Would you bring me the ones that have come down? I've got the ferryman's boat. I'll take them out past the lake myself.",
      [fetch("wish_slip", 8), kill("Fever-Bright Footman", 5, "lantern_provinces")],
      "You mustn't read them. Well, you can read them, everybody does.",
      "I've let them all go. There's a proper current, out there, I'd never been so far. I couldn't see where it goes to.\n\nThere was one for a cat, and it was written twice, and there was one that said, 'The same again, please.' That one's mine. I write it every year. Look, there's a blank one over. Don't tell me what you put.", "stand_here_with_me"),
    q("stand_here_with_me", "For a Minute", "cvm_soldier", "moon_road", 1,
      "It's nothing, it's for the festival, you've no need to worry, it's nothing. I've said it to nine hundred people, and I can feel my face doing it.\n\nYou don't look worried, and you don't look as if you believe me either. You're the first one all night. Would you stand here with me again? You did it before. No, you can't have done, I only came on at six. I just thought that you had. "
      "There's something in the trees on the wrong side of the wall. I've reported it, and I've had a note back, and it says that I'm to smile. I'm only nineteen. I'm going to stand in this road until somebody tells me that I can go home. I'd just like for the next ones who come along it to be festival people.",
      [kill("Cracklight Scout", 7, "moon_road"), kill("Eclipse Shade", 7, "moon_road")],
      "I'm not really allowed to leave the post. I'll keep my eye on you from here.",
      "There was a family came by while you were gone. They'd got a baby in a sort of a sling, with a paper star. I said, 'Good evening, mind the step,' and they said, 'Good evening.' And that was all. It was lovely.\n\nI've written to my father, and I didn't know what to put, so I put that.", None, POOL="moon"),
    q("good_hinges", "They're Good Hinges", "cvq_smith", "quiet_azeroth", 1,
      "All I've ever made is hinges. I'm not complaining. A bad hinge'll drive a man out of his house, and nobody's ever been driven out by one of mine.\n\nI'll tell you what's odd, though. There's the builders, the grey ones, you can see the wall through them. They never finish anything. I'd got used to them. And I went past last week, and they're hanging a door. It isn't on anything, it's just stood up in a field. They'd got one of my hinges on it, and I never sold it them. It's a hinge that I haven't made yet. I've got the drawing of it on my bench. "
      "They've got a whole box of them. I want to see them. I want to know if I get any better.",
      [fetch("hinge", 8), kill("Unarrived Traveller", 5, "quiet_azeroth")],
      "If the door's open, I wouldn't go through it. Just as a rule.",
      "Hold that one up to the light. That's thirty years from now, that is, and there's a curl on the end of it, like a fern. I'd never have thought of that. I've gone and got *fancy*.\n\nSo there's nothing in it but me, and hinges, and time. I'll be honest, I was worried that I'd see a sword.", "somebody_left"),
    q("somebody_left", "Somebody I Left Somewhere", "cvq_sergra", "quiet_azeroth", 3,
      "De plains been still a long time, mon. Good huntin', an' nobody hungry. An' I still wake up every night, t'inkin' dat I left somebody somewhere.\n\nSo I went to look. I don't know who it is, so I look for everybody. I go out wit' a lamp, an' I call. I don't know what name to call, so I just call. An' de last few nights, dere's been a lot of dem comin' to it. Dey fevered, dey got no eyes in dem, dey not de one. Dey come right up to de lamp. "
      "I can't put it out. If I put it out, an' she's out dere, den dat's twice. You keep dem off me, an' I'll keep callin'.",
      [kill("Fever-Struck Prowler", 8, "quiet_azeroth"), kill("Fever-Struck Boar", 7, "quiet_azeroth")],
      "If you see somebody, an' you don't know dem, an' dey look like dey been waitin', you bring dem to me.",
      "Nobody come to me. But I tell you somet'in'. About de middle of de night I hear anot'er one, a long way off, on de ot'er side of de river. She's got a lamp, an' she's callin' too.\n\nWe called back an' forth till it got light. I don't know her. I slept all de day, like a baby.", None, POOL="plains"),
    q("one_star", "Sixth From the Left", "cvt_painter", "stopped_sea", 1,
      "I've done eleven hundred of them. It's always the same sunset, and it holds perfectly still for me, and I've never got it right. People say to me, 'Lisette, you've painted it, stop.' But there's a green in it, just above the water, and I can't get the green.\n\nI've worked out why, and it's that it moves! Everything else has stopped, and that one bit moves, it goes very slightly to the left, and it takes about a year. I've put all eleven hundred of them along the beach in a row, and I ran past them, and you can see it. It's a sail. "
      "Somebody's coming in. There's one boat out there that didn't stop. I've been painting it for all this time, and I thought that it was a mistake. The hermits will have it before it gets to the shore. They've had every other one.",
      [kill("Boat Hermit", 8, "stopped_sea"), kill("Stopped Swordfish", 6, "stopped_sea")],
      "I can't look away. I'll be right here. I've got a flask.",
      "I've got the green. I just had to know what it was.\n\nI've done the sums. It'll be in, at this rate, in about four hundred years. Netta's asked if she can have the picture. She thinks that she knows the boat. I said, 'Netta, you'd have to wait for four hundred years,' and she said, 'Well, I've got my chair.'", None, POOL="stopped"),
    q("lamps_other_color", "There's Another Color", "cvb_lampman", "long_burning", 1,
      "I do the lamps on this side. They're the green ones, everybody's got the green ones. My gran used to say that there was another color. She'd say it very quietly. She said that it was like the inside of your eyelids when you look at something bright, and that it was *warm*.\n\nI'm a quiet man. I've never done anything. But I found a wick, in the bottom of her sewing box, wrapped up in cloth, and it isn't one of ours. I'm going to light it, on the last lamp in the row, where nobody goes. "
      "I'll need to put the others out first, or you'd not see it. The cadets carry spares on them, and if one lamp goes dark then they've got it lit again inside of a minute. I want an hour. I want every green wick that they've got.",
      [fetch("green_wick", 8), kill("Toll Collector", 6, "long_burning")],
      "If I'm caught, I'm going to say that I thought it was a regulation.",
      "So that's *yellow*. Is that the word? The old man in the square told me. He was crying.\n\nThey all came out. There were forty of them in the end, in their nightgowns, and nobody said anything, they held out their hands to it. Then we heard boots, and I pinched it out, and everybody went in.\n\nThere's a bit of the wick left. You'd better have this off me. It's got a trace of it on.", None, POOL="burning"),
    q("letters_off_the_front", "The Last Open Shop", "cvo_granddaughter", "grown-over_city", 1,
      "He opens up at sunrise, and he sweeps the step. There are eleven people a year. I've told him. He says, 'And what if today's one of them?'\n\nIt was his birthday yesterday, and I asked what he'd like, and he said that he'd like to know what the shop was called, and I laughed! I thought that he was joking. He's never known. His grandfather might have known. The sign came down when the big tree went through the Drag, and there's only the marks on the wall, where the letters were. There are nine of them. "
      "The rust things have got them. They like gold, they stick it on themselves. I've counted seven, going about up there in the ivy, looking lovely.",
      [fetch("shop_sign", 9), kill("Moss-Back Wolf", 5, "grown-over_city")],
      "Don't let on. I've told him that you're buying rope.",
      "They fit, every one of them fits the marks. It says G, O, O, D, S. And then there's a gap, and it says, O, P, E, N.\n\nSo it hadn't got a name. It's just what he says to people anyway. He's been stood under it since dinner time with his hands in his apron. He's had three people in, and two of them bought something.", "hundred_and_forty"),
    q("hundred_and_forty", "A Hundred and Forty Lamps", "cvu_lamplighter", "under_the_drag", 1,
      "There's a hundred and forty lamps on this street. I counted a hundred and twelve this morning. It isn't the rats. A rat doesn't carry a lamp by the handle.\n\nI sat up for them. I took a flask and a stick. It was a whole line of them, coming up out of that new door that wasn't there when Yarrok was a boy, and they each took one, and they went back down. They didn't break any. One of them trimmed a wick for me. I'd got my stick up, and I put it down again. "
      "Something down there's making them dig. They've got the fever, and they can't stop, and they're doing it in the pitch dark. They're not stealing. I think that they're frightened. I need my lamps back, mind, I've got children on this street. But whatever's got them digging, I'd want it hit.",
      [fetch("stolen_lamp", 7), boss("The Foreman Who Dug Down", "under_the_drag")],
      "If there's one with a blue shade on, that's my wife's. I'm not cross. I'd only like it back.",
      "That's the lot, and hers is with them. They'd kept it going. They'd *polished* it.\n\nI've put it to the vote. It carried, hands up, the whole street. There's to be a lamp left on the top step every night, by that door, with a loaf. If there's any of them left down there who can still find their way up, then they'll see it.", None, POOL="drag"),
    q("coat", "Sir Anselm's Coat", "cvr_guest", "red_court", 2,
      "I came for the victory ball, and I haven't been able to find my coat. You can't just leave, you know. One has to say good night to the hostess. And there's always somebody ahead of you in the line, and he's been there for a long time too, and he's got very thin.\n\nI've thought of something. It's quite wicked. I believe that if one had one's coat, and one were seen to be *carrying* somebody else's, then everybody would suppose that one had been sent. I've watched the stewards do it. Nobody stops a man with an armful of coats. "
      "They're through there, in the long room, and there are hounds on it, made out of glass, and there are the stewards themselves. I'd go myself. My knees aren't what they were, and I can hear her laughing.",
      [kill("Silver-Fingered Steward", 7, "red_court"), kill("Red Glass Hound", 7, "red_court")],
      "It's a grey one. It's got a train ticket in the pocket, to Bristol, for the Thursday.",
      "You've got it. It's still got my wife's handkerchief in it. I say, there are eleven others here. Would you mind? If I carried the lot, there are some people that I've been talking to. There's Madame Odile. There's the girl who does the sheets.\n\nGood night, then. That's all that one has to say, isn't it? One doesn't have to say it *to* anybody.", None, POOL="court"),
    q("before_the_door", "Your Better Spelling", "cvl_reader", "long_lodge", 10,
      "Everybody gets a letter from themselves in the end, and I collect them. I told you that yours had better spelling than most.\n\nI've got eleven of yours, now. I don't usually let on. They're all in the same drawer. I've never read them in a row before, it seemed like prying, but it was a wet afternoon. The first one's four pages long. It's all instructions! It says mind this, and don't trust him, and there's a map. The next one's three pages. They get shorter. The last one came on Tuesday, and I don't know if you've written it yet, so I oughtn't to show you. "
      "I'll tell you what I'll do. You tell me what you'd put, if you had one line. If it's the same, I'll give you what was in the envelope with it.",
      [say("bread", "slow", "enough")],
      "Don't look at the drawer. You looked at the drawer.",
      "Well, I never. It's not the same at all.\n\nIt's a better one! That's the first time that that's ever happened. I'm going to put this one in on top. Here, you'd better have what was in the envelope anyway, I think that it's been waiting for you to stop doing as you're told.", None, POOL="letter"),
    q("late_for_supper", "He's Late for Supper", "cvl_cook", "long_lodge", 5,
      "That stew's been on that fire since before there were spoons. I've never let it go out, and I've never let it burn, and I've never had nobody to give it to.\n\nThere's a fellow who's meant to be here. He sits there, by the door, every night. He's called Tam Harrow, he's a door hunter, he's from about eighty years after you, he likes a lot of pepper. He went through to the Hills on Monday after a red thread, and he's not back. I've kept his bowl hot. It's the only one that I've ever kept hot for four days, and the stew doesn't like it. "
      "The Pathfinder says that there's a thing in the yard that's got his hat on. She says that it's telling the others that it's Tam. It's as big as a barn. I'd like you to go and ask it to give him back.",
      [fight("the_hat", "Go and see what's got Tam Harrow's hat on, in the Unfinished Hills, where the path comes in from the Shore")],
      "Take a bowl with you. If he's hungry then he'll come out.",
      "He came in on his own two feet, and he sat down by the door, and he looked at the bowl, and he said, 'You've put pepper in it.' That was all. He's had four.\n\nHe'd been in its pocket. He says that it was only lonely, and that it did a very good impression of him, and that he's a bit hurt by it.", None, POOL="stew"),
]

SPOTS = {}

TOPICS = {
    "xr_before_the_door": {
        "bread": ("\"There's a baker in every town, so go in.\"", "He writes it down. Then he goes on looking at it, with the pen in his mouth. \"The first one told you where all the swords were,\" says Archivist Pell Quickly. \"It was a very good list. It didn't mention bread at all.\""),
        "slow": ("\"You can walk. It'll still be there.\"", "His ears have gone pink. \"The first one had a timetable in it,\" he says, \"and it was in quarter hours.\" He blots the page, and he blows on it, and for once he doesn't hurry."),
        "enough": ("\"Say hello to them for me.\"", "He doesn't write that one down straight away. He takes his spectacles off, and he gives them a wipe. \"To which of them?\" he asks you, and then he shakes his head. \"No, it wouldn't need to say, would it?\""),
    },
}

FIGHTS = {
    "the_hat": dict(zone="The Unfinished Hills", door="The Unnamed Shore", level=61, waves=[["Rough Cut", "Chisel-Hand", "Rough Cut"], ["The One With Tam's Hat On", "Fevered Clay"]], where="the path in from the Shore, in the Unfinished Hills",
                    intro="It's got a very small hat on, right on the top. It bends down, and down, until its face is level with yours, and it's got a thumbprint where the nose should be. \"EVENING,\" it says. \"I'M TAM, IS THERE ANY PEPPER?\"",
                    between=["\"TAM DOES THIS,\" it tells you, and it cracks its knuckles, and bits come off. Somebody shouts, from inside its coat pocket, that he's never done that in his life."],
                    won="It sits down with a thump, and it takes the hat off, and it holds it out to you in two fingers. A cross man with no hat climbs out of its pocket, and he pats it on the knee, and he says that it was the voice that needed work."),
}
BOSSES = {
    "The One With Tam's Hat On": ("elemental_bruiser", 61, 2.1, "cv_makers_helper", "boss", "physical", ["Cracks Its Knuckles", "Does Tam's Walk", "Thumbprint"], "Asks for the Pepper"),
}
TUNE = {"the_hat": (1.0, 1.5)}
BOSS_TUNE = {"The One With Tam's Hat On": (1.9, 1.6)}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "lagoon": (66, [("Fish Fork of the Leeward Star", "main_hand", "of the Tiger", _w("dagger"), A), ("Six Minutes Forty", "neck", "of the Prophet", None, H), ("Jetty Towel", "back", "of the Champion", _a("cloth"), S)]),
    "lights": (66, [("Told to Mind the Edge", "ring", "of the Sorcerer", None, I), ("Glaive With the Edge Filed Off", "two_hand", "of the Champion", _w("polearm"), S), ("Four Months, Given Back", "waist", "of the Prophet", _a("mail"), H)]),
    "vigil": (66, [("Vigil Warden's Stool Leg", "main_hand", "of the Champion", _w("mace_1h"), S), ("Bright Little Green", "off_hand", "of the Prophet", None, H), ("Fourth Mend", "chest", "of the Tiger", _a("leather"), A)]),
    "yard": (66, [("A Try at a Gift", "ring", "of the Champion", None, S), ("Box With the Lid On", "off_hand", "of the Sorcerer", None, I), ("Nearly", "neck", "of the Tiger", None, A)]),
    "moon": (66, [("The Same Again, Please", "neck", "of the Sorcerer", None, I), ("Paper Star Off the Moon Road", "ring", "of the Prophet", None, H), ("Boots for Standing in a Road", "feet", "of the Champion", _a("plate"), S)]),
    "plains": (66, [("Fern-Curled Hinge", "waist", "of the Champion", _a("plate"), S), ("Lamp That Called Back", "off_hand", "of the Prophet", None, H), ("Hunter's Night Wraps", "hands", "of the Tiger", _a("leather"), A)]),
    "stopped": (66, [("The Green Above the Water", "ranged", "of the Sorcerer", _w("wand"), I), ("Netta's Chair Cushion", "chest", "of the Prophet", _a("cloth"), H), ("Four Hundred Years Out", "ring", "of the Tiger", None, A)]),
    "burning": (66, [("Trace of Yellow", "neck", "of the Prophet", None, H), ("Lampman's Long Pole", "two_hand", "of the Sorcerer", _w("staff"), I), ("Nightgown Under a Coat", "chest", "of the Champion", _a("mail"), S)]),
    "drag": (66, [("The Blue Shade", "head", "of the Sorcerer", _a("cloth"), I), ("Goods, Open", "neck", "of the Champion", None, S), ("Show-of-Hands Gauntlets", "hands", "of the Tiger", _a("leather"), A)]),
    "court": (66, [("Somebody Else's Grey Coat", "back", "of the Prophet", _a("cloth"), H), ("Ticket to Bristol", "ring", "of the Sorcerer", None, I), ("Steward's Silver Fingers", "hands", "of the Champion", _a("plate"), S)]),
    "stew": (66, [("Bowl Kept Hot Four Days", "off_hand", "of the Prophet", None, H), ("Very Small Hat", "head", "of the Tiger", _a("leather"), A), ("Pocket Lint of the Hills", "ring", "of the Champion", None, S)]),
    "letter": (69, [("What Was in the Envelope", "ring", "of the Champion", None, S), ("Eleventh Envelope", "off_hand", "of the Sorcerer", None, I), ("Drawer Key of Pell Quickly", "neck", "of the Prophet", None, H)]),
}
