"""City roads: Orgrimmar, the Undercity and Aurelion, for somebody who's come through the gate before. The thirteenth batch of the quests that only open with a prestige. Read by
tools/build_climb_story.py.

WHAT THEY'RE ABOUT. A city's the one place that carries on whether you're there or not. These are the people who sit in the same chair every day, so they're the ones who've noticed that you keep coming back.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "ct_", "climb_city_roads", "CITY ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


LETTERS, NPCS = [], []

ITEMS = {
    "haunch": ("Lean Haunch", "It's mostly gristle. That's the good part, if you're a wolf.", ["Durotar Prowler", "Rustfang Hyena"]),
    "coat_name": ("Name Off a Coat", "Somebody's mother stitched it into the collar, so that it'd come home.", ["Agamand Servant", "Agamand Family Ghoul"]),
    "slate": ("Doorstep Slate", "There's a dip worn in it, just where you'd put your foot.", ["Southfury Crocolisk"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ Orgrimmar
    q("other_hand", "The Other Hand", "org_tf_veteran", "orgrimmar", 8, 1,
      "You were good. I saw you go out through that gate the last time, and I thought, there's one who'll never need me. Now you're back, with none of it left in your arms, and I'm the only man in this yard who knows what that's like.\n\n"
      "I woke up at the Dark Portal, and I went to pick up my axe, and nothing happened. It took me a year to stop reaching for things. The trick isn't to get back what you had. It's to stop waiting for it. The Kolkar have been running in close to the road. They're quick, and they'll make you look slow. Go and be slow at them until it starts to work.",
      [kill("Kolkar Outrunner", 6, "durotar"), kill("Kolkar Wrangler", 4, "durotar")],
      "Don't fight them the way you used to. You'll only miss.",
      "You've got dust all down one side. You fell off your own swing, didn't you? I did that for months.\n\nThe third or fourth one was different, though. I can see it on you. You did something that you'd never have done back when you were strong.", None, POOL="yard"),
    q("seat_by_fire", "The Seat by the Fire", "org_tf_inn_regular", "orgrimmar", 9, 1,
      "Everybody thinks that I want that chair because it's warm. I'll tell you something about it, because you've been away, and you've come back, and you don't laugh at people.\n\n"
      "I was at the front when we broke the camp gates. There was a girl on the other side of the first one, nine or ten years old, and she'd got hold of the bars, and she wouldn't let go of them even when they were lying on the ground. I had to open her fingers. Then I ran on, because there were more gates. Gryshka's got a scar across her left hand, right where a bar would go. I've sat in that chair for eleven years, and I've never asked her. What would you do?",
      [say("ask", "leave", "sit")],
      "Keep your voice down. She hears everything that's said in here.",
      "I'll think about it. I've been thinking about it for eleven years, so there isn't any hurry.\n\nShe's put a cushion on it. Did you see? She didn't say anything. It was there when I came down this morning."),
    q("gray_one", "The Gray One's Gone", "org_tf_kennel_keeper", "orgrimmar", 8, 3,
      "You remember the gray pup, the one who bit the general? He's as big as a pony now, and he's chewed through a door. It wasn't a small door.\n\n"
      "I know where he's gone. He's up in the rocks, watching the prowlers and the hyenas, because he thinks that they're having a better time than he is. I can't drag him home. You can't drag a wolf like that anywhere. But if there was a heap of meat by the kennel door, and it was *their* meat, and it smelled as if somebody had gone out and won it, then I think that he'd want to know who.",
      [fetch("haunch", 6), kill("Durotar Prowler", 5, "durotar")],
      "Don't wash your hands afterwards. He'll want to smell them.",
      "He came in at supper time. He walked straight past me, and he ate the lot, and then he went and lay down where you'd been standing.\n\nI've had a word with the general. He's agreed to stay on the other side of the street.", None, POOL="kennel"),
    q("genuine", "Certified Genuine", "org_market_relics", "orgrimmar", 10, 3,
      "I sort the real from the fake. I've told people that for years, and I've mostly meant it. So I want you to hear this from me.\n\n"
      "There's a trade in you. It started after your second time round. Somebody sold a boot, and somebody else sold the other boot, and now there are nine boots. There's a man at the auction hall with your tooth. I can't stop it, but I'd like to put my mark on anything that's honest, and I've got no way of telling, and you'd know. Three people in this city paid good money, and I'd be glad if you went and had a look at what they got.",
      [look("ORG_RELICS", "See what three people in Orgrimmar have bought")],
      "Be kind about it. They saved up.",
      "None of them? Not even the bucket?\n\nAnd you told the porter that it was yours. Well, I can't very well certify that, can I? I'll put my mark on it anyway. I'll use the small stamp."),
    q("three_days", "Three Days Outside the Hall", "org_tf_hall_petitioner", "orgrimmar", 9, 5,
      "It's been three days. That's what I say to anybody who asks, because that's how it feels. You've been in and out of that gate as a stranger five times now. I've been counting, because I've got nothing else to do. You know perfectly well that it hasn't been three days.\n\n"
      "They'll see me tomorrow. They really will this time, I've got it in writing. And I've started to be frightened of it. I've never even been to look at that plot. What if it's horrible? Somebody told me that there was a house on it once, and that the river's full of teeth. Would you go and see whether there's anything left of the doorstep?",
      [kill("Southfury Crocolisk", 8, "durotar"), fetch("slate", 4)],
      "If it's horrible, then I'd like you to tell me. I think that I would, anyway.",
      "This is off the step? Somebody stood there every evening. You can feel it with your thumb. They stood there and they looked at the river.\n\nI don't think I'll wait until tomorrow. I'm going down there to put these back. If the Warchief wants me, then he can come and knock.", None, POOL="step"),
    q("news_at_well", "The News Never Is", "org_tf_well_gossip", "orgrimmar", 11, 10,
      "Water in the morning and news in the afternoon. I've had the news about you ten times now. Every time, somebody runs up here with their bucket still empty, and they say, they've come back, they've come in at the gate with nothing, just like before! And we all say, no!\n\n"
      "Only it isn't news any more. That's what I wanted to tell you. Yesterday somebody said it, and nobody put their bucket down. It's just a thing that happens here, like the wind getting up. I thought that you might be sorry about that. Go for a walk, and look at how they are with you now, and then come and tell me if you are.",
      [look("ORG_USUAL", "Walk past three people in Orgrimmar and see what they do")],
      "Don't make a face at them. Just walk by.",
      "They didn't stare, and they didn't stop talking, and one of them gave you a job to do. That isn't being forgotten, you know. That's what we do with people who live here.\n\nHere, you can carry this one back for me. It's the heavy one."),
    # ------------------------------------------------------------------------------------------------ the Undercity
    q("sergeant_twice", "Fought Them Alive, Fought Them Dead", "ucf_tf_veteran", "undercity", 10, 1,
      "Sit down here a minute. You've got the look of a recruit, and you've got the eyes of somebody who's drawn a pension. I had that myself, the first week after I woke up. I knew every drill in the book, and my knees bent the wrong way.\n\n"
      "I tell the young ones what the Scourge was like. They listen, and they nod, and then I see them practicing against straw. There's a whole company of the real thing still standing about in the east of Tirisfal, waiting for an order that's never going to come. I'd go myself. I've been told that I'm not to. Thin them out for me, and I'll bring the recruits up on to the wall to watch you do it.",
      [kill("Scourge Warrior", 6, "eastern_tirisfal"), kill("Scourge Ghoul", 6, "eastern_tirisfal")],
      "Take the ghouls first. They're faster, and nobody ever believes me.",
      "They saw it. There wasn't a word out of them, all the way back down the stairs. Then young Hull asked me whether it was always that untidy.\n\nI told him yes. I've been trying to get somebody to ask me that for nine years.", None, POOL="wall"),
    q("too_cheerful", "Too Cheerful by Half", "ucf_tf_poet", "undercity", 9, 1,
      "I've had a letter from a reader! It's four pages long, and it says that my new verses are 'relentless'. I think that it's a compliment. It's hard to be sure, down here.\n\n"
      "The trouble is that I never see their faces. I pin a new one up by the stairs, and I go away and hide, and when I come back it's gone. Somebody's taking them. I don't know whether they're being kept or burned. You've got one of those faces that people don't mind having in the room. Would you go round the quarter and find out where they've got to? I've put a mark on the back of each one, so there's no mistaking them.",
      [look("UC_VERSES", "Find out where three of Nathaniel Ashe's verses went")],
      "If they've been burned, then say that you couldn't find them.",
      "She's got it inside her *hat*?\n\nI've always written about the spring, because it's the only thing that I was ever any good at. I thought that it'd be cruel, down here. It never crossed my mind that somebody might want to carry it about with them."),
    q("from_the_inside", "Knocking From the Inside", "ucf_tf_apoth_runner", "undercity", 30, 1,
      "I told you that one of the jars knocked. I shouldn't have told anybody, but I did, and I ran, and I've been running ever since, on account of that being my job. Well, it's knocked again. It does it in threes.\n\n"
      "It isn't the jar that worries me. It's that something down in the Depths has started knocking back. I can hear it through the floor of the lift. There are things loose down there that were jars themselves once, if you see what I mean, and they're trying to get to it. I'd like there to be a few less of them before I've got to go past with the next one.",
      [kill("Failed Experiment", 5, "undercity"), kill("Plague Spore", 6, "undercity")],
      "I'll be at the top of the stairs. I'll be *right* at the top.",
      "It's gone quiet. I went by with the tray, and there wasn't so much as a scratch.\n\nI knocked on the lid, just the once, to be friendly. It waited a bit. Then it knocked back, ever so gently. I don't think that it wanted to get out at all. I think that it was frightened of them too.", None, POOL="jar"),
    q("proper_stone", "A Proper Stone", "ucf_tf_deeps_lurker", "undercity", 9, 3,
      "I've got eleven graves with nothing on them. I dug them, and I squared off the corners, and I've got the stones cut and ready, and I can't put them up. I don't know who anybody is.\n\n"
      "They came down from the Agamand place on a cart, and nobody wrote anything on the ticket. But I had a look at the coats. Somebody up at that house used to sew a name into every collar, the servants and the family alike, in the same blue thread. The ones who are still walking about up there have got theirs on. If I had enough of those, then I could work out who's missing.",
      [fetch("coat_name", 8), kill("Agamand Servant", 5, "western_tirisfal")],
      "You'll have to cut the thread. Go careful with it, it's good thread.",
      "Eight of yours, and three that I could guess at. That's all eleven.\n\nI've put 'Cook' on one of them. It's all that was on her collar. I didn't like to leave it at that, so I've carved a spoon.", None, POOL="stone"),
    q("same_sky", "Where the House Was", "ucf_tf_ruins_wanderer", "undercity", 10, 5,
      "I go up every evening to where my house was, and I look at the sky, and I come back down. I've done it for so long that I don't know what else I'd do with an evening.\n\n"
      "Last night there was a man there. He's alive, and he's got a barrow, and he was measuring. He's going to build. He was very nice about it. He asked me if I knew whose the land was, and I said that I didn't. I don't know why I said that. You're somebody who goes back to the same place over and over. When you get there and it's different, what do you do?",
      [say("tell", "help", "elsewhere")],
      "I won't mind what you say. I only want to hear somebody say it.",
      "I went up tonight, a bit earlier than I usually do. I showed him where the well is. He'd have been digging for a month.\n\nHe's going to put the bedroom on the east side. I told him that he'd want it there, for the mornings. He didn't ask me how I knew."),
    q("he_measured_you", "He's Got Your Measurements", "uc_undertaker", "undercity", 10, 10,
      "Business is slow, as I say. I'll be honest with you, though, because we've known each other for some time. I had very high hopes of you.\n\n"
      "I measured you up the first time that you came through. I do that with everybody, it's only a glance. Then you went, and I thought, there we are, and I put the wood by. And back you came! I've had that wood in the shop for ten of your lifetimes. It's *beautiful* wood. I can't sell it to anybody else, because of the shoulders. There are some people from the Cult out in the east who'll be needing a box, or who ought to be, and I've got to do something with my hands.",
      [kill("Cult Acolyte", 6, "eastern_tirisfal"), kill("Cult Fanatic", 6, "eastern_tirisfal")],
      "I'll want them reasonably flat, if you can manage it.",
      "That's twelve of them! I've had the lamps lit all night. I've not been so happy since the fever.\n\nI've made something out of yours, in the end. It's a wardrobe. It's got a very good door on it. I kept the shoulders.", None, POOL="wardrobe"),
    # ------------------------------------------------------------------------------------------------ Aurelion
    q("next_year", "The Council Keeps Saying Next Year", "au_tf_rest_mason", "aurelion", 55, 1,
      "You'd like to see the plans? Nobody's asked me that since the spring. Here's the outer street, and here's the pump, and here are the sixty-one houses that I built with my own hands. I've got the drains right this time.\n\n"
      "It's taken me two years, and I showed it to old Marta, and she looked at it for a long while. She said that it was lovely. She said it the way you'd say it about somebody else's baby. There's something wrong with it, and nobody'll tell me what. They'd tell you. You're from the ground, and they think that you don't know anything. Go round the Rest, and ask them what I've left out.",
      [look("AU_PLANS", "Ask three people in the Eighth's Rest what the plans have left out")],
      "Write it down exactly as they say it. I'll know what it means.",
      "It's a loose rail, a dog that wasn't anybody's, and a step that everybody tripped on.\n\nI fixed that step. I went back there four times to fix it, and it always worked loose again. I was ashamed of it.\n\nI'm going to need a new sheet of paper. I've got to work out how to build it wrong."),
    q("two_ports", "The Whole Route Anyway", "au_tf_dock_captain", "aurelion", 56, 3,
      "It was four ports when I started, and now it's two. We fly out over the other two regardless. I bring her down low, and I sound the horn, and we wait for as long as it'd take to unload. Then we go on.\n\n"
      "My boy's coming with me next year. He's learned every knot there is. Last night he asked me what the waiting's for, and I opened my mouth, and I couldn't tell him. The company wants to cut it. It'd save a day and a half, and there's sense in that. You've gone round and round the same road yourself, they say, and nobody's making you. What would you tell the lad?",
      [say("horn", "home", "stop")],
      "He's just over there. He's pretending to coil a rope.",
      "I had him up on the bridge with me, and I told him what you'd said. He thought about it. Then he asked if he could be the one to sound the horn.\n\nI've written to the company. I've told them that it's a matter of safety. It *is*, in a way."),
    q("what_they_think", "What the Ground Thinks of Us", "au_tf_tutor", "aurelion", 57, 3,
      "I've taught the same first year for thirty-one years, and I've got it down to the minute. I know where they'll laugh. Then three of them asked me what the ground thinks of us, and I said that it was a very good question, and I rang the bell eleven minutes early.\n\n"
      "I could ask the Embassy. They'd give me a statement. I don't want a statement, I want to know what somebody says about us when they're tired and their feet hurt. I can't go and ask them myself. I'd arrive in this robe, and they'd stand up straight. Would you go? There are three of them about the city who've been here long enough to have an opinion.",
      [look("AU_OPINIONS", "Find out what three people from the ground think of Aurelion")],
      "Don't soften it. I've been marked by experts.",
      "'They're very good at doors, and they've got no idea about soup.' Oh, that's going on the board.\n\nI read them all three out, exactly as you'd put them down. Nobody wrote a word. They were too busy arguing. I've never had an argument in that room before! I let it run on right through the bell."),
    q("he_knows_the_step", "The Evening Ships", "au_tf_dock_watcher", "aurelion", 58, 5,
      "You've seen me here every time that you've come through, haven't you? I've seen you, too. You're always in a hurry, and you always slow down when you get to me. I've noticed that. I've been grateful for it.\n\n"
      "I want to tell you something, and I don't want you to be kind about it. I've stopped looking for his ship. I couldn't say when it was. I came down one evening, the same as always, and a skiff came in with all its lamps lit, and I was looking at the *lamps*. I went home and I cried, because I'd forgotten to be sad. I still come. It's only that I come for the ships now. Is that a terrible thing?",
      [say("no", "he", "lamps")],
      "Sit down a minute, there's room. The seven o'clock's due.",
      "There it is, look. That's the seven o'clock. She always comes in a bit too fast, and he always gets away with it.\n\nI used to know the name of one ship out here. I know forty-four of them now. He'd have liked that. He was always on at me to learn them."),
]

SPOTS = {
    "ORG_RELICS": ("orgrimmar", [
        ("org_tf_goblin_bidder", "She's got your tooth on a chain. It's a boar's. She bought it in the morning and she meant to sell it on by the afternoon, and that was a year ago. \"It's an investment,\" says Nettle Quickcoin, and she tucks it back inside her collar."),
        ("org_tf_market_porter", "Porter Ugra's got your bucket. You never owned a bucket. He carries it up from the well every morning, and he's told his children about it. \"That one's been all over the world,\" he says. He's looking at you a bit too hard. You tell him that you'd wondered where it had got to."),
        ("org_tf_young_grunt", "The grunt's got a boot. It's a left one, and it's several sizes too big for you. She's got it standing by her post with a flower in it. \"I know that it isn't yours,\" says Kazka, before you can speak. \"I'd paid for it by then. I like having it there. I stand up straighter.\""),
    ], None),
    "ORG_USUAL": ("orgrimmar", [
        ("org_market_baker", "Doughmaster Fennel's got her arms in flour up to the elbow. She doesn't look up. There's a loaf on the end of the counter with nobody's name on it, still warm. It's the kind that you always buy."),
        ("org_tf_old_shaman", "Grandfather Morok's listening to something that you can't hear. He moves over on the bench to make room for you, and he goes on listening."),
        ("org_tf_stable_boy", "\"Oh good, it's you,\" says Gorkul, and he hands you a rope with a kodo on the end of it. \"Hold her for a second, will you? She only stands still for people that she knows.\" She puts her chin on your shoulder. It weighs about as much as you do."),
    ], None),
    "UC_VERSES": ("undercity", [
        ("ucf_tf_apoth_washer", "It's pasted on the wall over the vats, and it's been varnished against the steam. The corners are curling. Greta Mould can't feel her hands, so she's been following the lines along with her elbow. \"I do the washing in time to it,\" she says."),
        ("ucf_tf_deathguard_recruit", "Recruit Hull's got it folded up small inside his gauntlet. He goes as red as a dead man can. \"It's for the drill,\" he says. \"You step on the long words.\" He shows you, and it's true. He's the only one in the line who's never out of step."),
        ("ucf_tf_market_gossip", "Widow Plume takes off her hat, and she looks both ways, and she lets you see the lining. There are six of them in there. \"If you tell him,\" says the biggest gossip in the Undercity, \"I'll never speak to you again.\""),
    ], None),
    "AU_PLANS": ("aurelion", [
        ("au_tf_rest_widow", "Marta Ashlane smooths out the blanket on her knees. \"There was a step outside the baker's that was never right,\" she says. \"Everybody caught their foot on it. You'd hear it from upstairs, a trip and then a word, and you'd know who was home by the word.\""),
        ("au_tf_rest_musician", "Fiddler Ansel Moor thinks about it with his chin on the fiddle. \"The outer rail hummed,\" he says. \"One of the bolts had gone. It was a shade under a G. All the old songs are in it, that's why nobody can get them right in here.\""),
        ("au_tf_rest_scavenger", "\"There was a dog,\" says Corwin Fask. \"He wasn't anybody's. He had his dinner at a different house every night, and he had a list, and he never missed one out. You were somebody, if he'd been to yours.\" He looks at the plans. \"There's nowhere on that for him to lie down.\""),
    ], None),
    "AU_OPINIONS": ("aurelion", [
        ("au_tf_embassy_transplant", "\"They listen,\" says Daniel Okonkwo. \"I taught fourteen-year-olds in Leeds for nine years, and I'd never had anybody listen to me like that. I went home and I couldn't sleep.\" He rubs his eyes. \"They've never asked me one thing about myself, mind you. It was all about the cow.\""),
        ("au_tf_dock_orc", "\"Very good at doors,\" says Durza Ironhand. \"Every door here shuts like a kiss. They've got no idea about soup.\" She watches a ship going out. \"They're scared,\" she says, more quietly. \"They lost a street, and they're all still walking as if it might be theirs next. I'd have expected that to make them meaner.\""),
        ("au_tf_plaza_tauren", "Hulda Grainmane doesn't take her eyes off the sun. \"They're lonely,\" she says. \"They've been up here for such a long time, telling each other that they weren't. Then somebody knocked.\" She thinks about it. \"They did answer the door.\""),
    ], None),
}

TOPICS = {
    "ct_seat_by_fire": {
        "ask": ("I'd ask her. She might've been waiting for you to.", "Old Tusk Barga looks across at the bar. She's drying a cup, and she's been drying it for some time. \"What if it wasn't her?\" he asks you. A good while after that, he asks, \"What if it was?\""),
        "leave": ("I'd leave it. She'd have said, if she wanted it said.", "\"That's what I've always thought,\" says Barga. He nods, and he goes on nodding for longer than he needs to. \"She has never once charged me for the second cup. I'd put it down to bad arithmetic.\""),
        "sit": ("You're already saying it. You sit there every night.", "He opens his mouth, and then he shuts it. He looks down at the chair, and at the arms of it, where his hands have worn the varnish off. \"Eleven years,\" says the old orc. \"I'm not a subtle man. She must've thought that I'd *never* get to the point.\""),
    },
    "ct_same_sky": {
        "tell": ("I'd tell him that it was mine.", "\"And then he'd stop,\" says Annabel Grey. \"He would, too, he's that sort. He'd take his barrow away, and it'd be mine, and there'd be nothing on it.\" She turns that over for a while. \"I hadn't thought about what I'd do *next*.\""),
        "help": ("I'd find out what I could still do there.", "She looks up at you quickly. \"There's a well,\" she says. \"It's under the nettles. Nobody'd ever find it. My father dug it, and it took him a whole summer, and the water's so cold that it hurts your teeth.\" She's nearly smiling. \"He'd never find it by himself.\""),
        "elsewhere": ("I'd go and look at the sky from somewhere else.", "\"I suppose that it does go all the way across,\" says Annabel Grey. She sounds doubtful. \"I've only ever looked at the one piece. Would you believe that? Thirty years, and I've never turned round.\""),
    },
    "ct_two_ports": {
        "horn": ("Tell him that somebody might be too low down to see you, and still hear the horn.", "The rope's stopped moving. Captain Orrin Feld looks over the rail for some time, straight down, at the cloud. \"I'd never thought of them being *under* it,\" he says. \"I'll bring her down another fifty feet.\""),
        "home": ("Tell him that it's so they'll know the way hasn't closed.", "\"The way hasn't closed,\" says the captain, trying it out. \"It hasn't, has it? Not while there's a ship on it.\" Behind him, somebody small says it over again under his breath, and gets on with his knot."),
        "stop": ("Tell him that you don't know, and that you've never been able to make yourself stop.", "Captain Feld laughs, and then he wipes his face with his cap. \"That's the truth of it,\" he says. \"I'd have dressed it up a bit.\" The boy's given up pretending with the rope. He's come over, and he's standing next to his father, and he hasn't said anything."),
    },
    "ct_he_knows_the_step": {
        "no": ("I don't think that it's terrible at all.", "\"I said that you weren't to be kind,\" says Ninna Gale. She pats the back of your hand, though, and she leaves her own there. It's very light, and it's quite warm."),
        "he": ("What would he say about it?", "She laughs out loud, and a gull gets up off the bollard. \"He'd say that it was about time! He'd say, Ninna, you've had the best seat in the city for all these years, and you've been looking at the *gap*.\""),
        "lamps": ("Tell me about the lamps.", "So she does. There's a green one that goes on the side that you pass on, and a white one for the stern, and the old long-haulers have a small blue one up on the mast that isn't in any of the rules. \"I asked,\" says Ninna Gale. \"It's so that somebody'll know them from the shore.\""),
    },
}

FIGHTS, BOSSES, TUNE, BOSS_TUNE = {}, {}, {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "yard": (13, [("Throg's Spare Strap", "waist", "of the Bear", _a("mail"), S), ("Wrong-Handed Dirk", "main_hand", "of the Monkey", _w("dagger"), A), ("Dust Down One Side", "back", "of the Owl", _a("cloth"), I)]),
    "kennel": (13, [("Door With a Bite Out of It", "off_hand", "of the Bear", _w("shield"), S), ("Unwashed Gloves", "hands", "of the Monkey", _a("leather"), A), ("The General's Bandage", "wrist", "of the Prophet", _a("cloth"), H)]),
    "step": (14, [("Boots for a Riverbank", "feet", "of the Tiger", _a("leather"), A), ("Petition, Never Handed In", "off_hand", "of the Sorcerer", None, I), ("Ring for Looking at the River", "ring", "of the Champion", None, S)]),
    "wall": (15, [("Pension Medal", "neck", "of the Champion", None, S), ("Straw Man's Hood", "head", "of the Tiger", _a("leather"), A), ("Lowe's Book of Drill", "off_hand", "of the Prophet", None, H)]),
    "jar": (35, [("Lid That Knocks Back", "off_hand", "of the Sorcerer", None, I), ("Runner's Better Shoes", "feet", "of the Tiger", _a("leather"), A), ("Top-of-the-Stairs Mace", "main_hand", "of the Champion", _w("mace_1h"), S)]),
    "stone": (14, [("Spoon Cut in Slate", "neck", "of the Prophet", None, H), ("Squared-Corner Spade", "two_hand", "of the Champion", _w("polearm"), S), ("Blue-Thread Collar", "chest", "of the Sorcerer", _a("cloth"), I)]),
    "wardrobe": (15, [("Offcut of Beautiful Wood", "two_hand", "of the Sorcerer", _w("staff"), I), ("Glance-Measured Vest", "chest", "of the Tiger", _a("leather"), A), ("Very Good Door", "off_hand", "of the Champion", _w("shield"), S)]),
}
