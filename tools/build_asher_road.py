#!/usr/bin/env python3
"""Asher on the road: five letters, five camps, and what there is to do at each (world/asher.py says how he comes and goes).

    PYTHONPATH=.:tools python3 tools/build_asher_road.py            check, then write
    PYTHONPATH=.:tools python3 tools/build_asher_road.py --check    check only

Writes data/quests/asher_road.json (the quests, and which of them he comes along for), his letters (data/quests/mail_starters.json), his camps
(data/npcs/ambient_npcs.json), the fights (data/quests/quest_fights.json), the creatures and their kits, and what's dropped for the quests.

HOW HE'S WRITTEN. Warm, plain, a little dry, never in a hurry. He asks, and he says thank you. He says what's been happening on the road and who's been
hurt by it, and that's all the reason that anybody's given or asked for.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
CB, AE, ET, HE, NF, FB = "Central Barrens", "Ashenvale East", "Eastern Tirisfal", "Hinterlands East", "North Felwood", "The Fallen Bluff Approach"

#: name: (template, level, multiplier, sprite, shape, school, [its abilities, the last a boss's rage], its heavy blow)
BOSSES = {
    "Gorrakh, Who Was Promised": ("elemental_bruiser", 16, 1.9, "demon_brute_1", "boss", "shadow", ["Claws", "Burning Spit", "Still Hungry"], "Takes What's Owed"),
    "Velkoris the Buyer": ("humanoid_caster", 27, 2.1, "fw_satyr_lord", "boss", "shadow", ["Fel Bolt", "Small Print", "Raises the Price"], "Calls It In"),
    "Questioner Tull": ("humanoid_caster", 38, 1.7, "sc_tp_inquisitor", "boss", "holy", ["Holy Smite", "Asks It Again", "Doesn't Like the Answer"], "The Last Question"),
    "Captain Aldous Frey": ("humanoid_warrior", 38, 1.7, "scarlet_crusader", "boss", "physical", ["Longsword", "Deep Cut", "Rallies the Post"], "Shield to the Teeth"),
    "Zanjali, Who Holds the Bowl": ("humanoid_caster", 51, 2.2, "troll_witchdoctor", "boss", "shadow", ["Shadow Bolt", "Bled Thin", "Drinks"], "Tips the Bowl"),
    "Azgoroth of the Crater": ("elemental_bruiser", 59, 2.4, "as_crater_lord", "boss", "fire", ["Burning Fist", "Fel Fire", "Comes All the Way Through"], "Brings It Down"),
}

#: the level the letter comes at: (camp zone, where he stands, where the fire is)
CAMPS = {
    "asher_peak": (CB, (84, 40), (86, 41)),
    "asher_wastes": (AE, (150, 158), (152, 159)),
    "asher_gate": (ET, (54, 46), (56, 45)),
    "asher_altar": (HE, (74, 112), (76, 113)),
    "asher_crater": (NF, (72, 88), (74, 89)),
    "asher_foot": (FB, (114, 56), (116, 57)),
}
GREET = {
    "asher_peak": "Good morning to you. Mind the pot, it's hot. It's not good, but it's hot.",
    "asher_wastes": "Come and get warm. It's a cold sort of place, for somewhere that's on fire.",
    "asher_gate": "Keep your voice down, friend, they've got a fellow with a bow up there and he's bored.",
    "asher_altar": "Pull up a root. I've been here long enough that I've got a favorite.",
    "asher_crater": "Well, look who it is. I've saved you a cup.",
    "asher_foot": "I've got the bottom of the hill. You go on and see about the top.",
}
FIRES = {"asher_peak": "There's a pot on, and it's been on for some time.", "asher_wastes": "It's been built up high on the one side, where there's a blanket.", "asher_gate": "It's a very small fire, and there's a wall of stones around it so that it can't be seen from the gate.",
         "asher_altar": "It's gone out. Whoever lit it has been up a tree.", "asher_crater": "The same pot's hanging over it, with a patch on the side.", "asher_foot": "There are two cups beside it."}
MOBS = {"Dreadmist Cultist": CB, "Dreadmist Imp": CB, "Demonspawn Grunt": AE, "Fel Imp": AE, "Vilebranch Headhunter": HE, "Vilebranch Soul-Drummer": HE, "Felbrand Felguard": NF, "Felbrand Hellhound": NF}


def _letter(i, level, quest, subject, body, item, look, stranger=None):
    return {"id": f"asher_{i}", "quest_id": quest, "trigger": {"level": level}, "sender": "Asher", "subject": subject, "body": body,
            **({"unless_quest": "vot_yarrog_baneshadow", "body_unless": stranger} if stranger else {}),
            "item": {"id": f"ashq_letter_{i}", "name": item, "description": look, "icon": "qi_letter"}, "delay_hours": 3}


LETTERS = [
    _letter(1, 15, "ash_foot_of_the_peak", "Asking a favor",
            "Friend, it's Asher, from that cave in the Valley. I said that I'd go looking for more of them, and I've found some. A few of that same crowd got out the back way. They've gone up on Dreadmist Peak, in the west of the Barrens, and they've started on the wagons that use the road underneath it. I make it about thirty of them. There's one of me, and I've done that sum a few different ways now. If you've got a couple of days to spare then I'd be glad of you. I'm camped at the foot of the peak, on the east side, and there's coffee. I won't lie to you about the coffee. Asher",
            "Asher's First Letter", "It's written in pencil, on the back of a feed bill, in a neat, square hand.",
            "You don't know me. My name's Asher, and a wagon driver told me that you're good in a fight and that you don't mind being asked. There's a crowd up on Dreadmist Peak, in the west of the Barrens, that calls up demons, and they've started on the wagons that use the road underneath it. I make it about thirty of them. There's one of me, and I've done that sum a few different ways now. If you've got a couple of days to spare then I'd be glad to meet you. I'm camped at the foot of the peak, on the east side, and there's coffee. I won't lie to you about the coffee. Asher"),
    _letter(2, 25, "ash_the_cold_trapper", "There's something here that's buying",
            "Friend, I hope that this finds you well, and dry, which is more than I am. I'm in Ashenvale, in the south-east corner, by a place that they call the Demon Wastes. There's something in there that buys things from people. A trapper came through my camp last week. He'd sold it his next ten winters for one good one, and he thought he'd been clever, and now he can't get warm. I walked in to have a word with it, and there were a good many more of them than I'd been told. I walked out again pretty quick. I'd like to go back with a friend. Asher",
            "Asher's Second Letter", "It's been wet at some point, and it's been dried flat under something heavy."),
    _letter(3, 36, "ash_three_wagons", "Can you come soon",
            "Friend, this one won't keep, so I'll be short. There's a road in the north of Tirisfal, up by the Monastery, and there are men in red stopping people on it. They say they're looking for the plague. If you've got a cough, then you don't get to go home. They've got three wagons outside the gate with folks locked inside, and I can hear them from where I'm sitting. I can open a lock. I can't open three and keep a whole watch post busy while I do it. I'm just south of the gate. Come as soon as you can. Asher",
            "Asher's Third Letter", "The pencil's gone through the paper in two places."),
    _letter(4, 47, "ash_up_a_tree", "I'm up a tree",
            "Friend, I'm writing this up a tree, so you'll have to forgive the hand. I'm in the Hinterlands, on the east side, and there's an altar in the south-west of it that the trolls here climb up to at night. They've been taking people off the beach road. They carry them up there, and then they come down again and they aren't carrying anybody. I've sat here for three nights to see how many there are and which way they walk. I know that now, and I'd be obliged if you'd come and help me do something about it. I'd also be obliged for a sandwich. Asher",
            "Asher's Fourth Letter", "There's a bit of bark stuck to it."),
    _letter(5, 57, "ash_company", "No hurry on this one",
            "Friend, I believe I've found where a good few of them have been getting in. It's in the north of Felwood. Something came down out of the sky there a long time ago, and it left a hole, and the hole doesn't stop where it ought to. I've been here about a month. I've made a start, and you'll see it on your way in. I won't tell you that I can't manage, because I expect I would. I'd just like the company for the last of it. You've been good company. I'll keep the fire going. Asher",
            "Asher's Fifth Letter", "It's the same pencil. It must be about an inch long by now."),
]


def _q(qid, title, giver, zone, lv, desc, objs, accept, done, nxt=None, turn=None, **kw):
    q = {"quest_id": qid, "title": title, "giver_npc_id": giver, "zone": zone.lower().replace(" ", "_").replace("'", ""), "level_min": lv, "level_max": min(60, lv + 2), "description": desc, "objectives": objs,
         "accept_text": accept, "turn_in_text": done, "next_quest_id": nxt, "reward_exp": 60 * lv + 20, "reward_gold": max(60, 250 * lv - 400)}
    if turn:
        q["turn_in_npc_id"] = turn
    q.update(kw)
    return q


def _arrive(i, qid, title, camp, zone, lv, accept, done, nxt):
    L = LETTERS[i - 1]
    return _q(qid, title, f"item:ashq_letter_{i}", zone, lv, FIRST if i == 1 else L["body"].removesuffix(" Asher"), [{"type": "deliver", "target": f"ashq_letter_{i}", "count": 1, "label": f"Asher's letter, brought to him {WHERE[camp]}"}], accept, done, nxt, camp)


#: what the journal says of the first one, which has to do for people who know him and people who don't
FIRST = ("There's a crowd up on Dreadmist Peak, in the west of the Barrens, that calls up demons, and they've started on the wagons that use the road underneath it. I make it about thirty of them. There's one of me, and I've done that sum a few "
         "different ways now. If you've got a couple of days to spare then I'd be glad of you. I'm camped at the foot of the peak, on the east side, and there's coffee. I won't lie to you about the coffee.")
WHERE = {"asher_peak": "at the foot of Dreadmist Peak, in the Central Barrens", "asher_wastes": "at the edge of the Demon Wastes, in Ashenvale East", "asher_gate": "south of the Monastery's gate, in Eastern Tirisfal",
         "asher_altar": "near the Altar of Zul, in Hinterlands East", "asher_crater": "beside the Felbrand Crater, in North Felwood"}


def _kill(n, c):
    return {"type": "kill", "target": n, "count": c, "zone": MOBS[n].lower().replace(" ", "_")}


def _fight(fid, label):
    return {"type": "fight", "target": fid, "count": 1, "label": label}


QUESTS = [
    # ---------------------------------------------------------------- 15, Dreadmist Peak
    _arrive(1, "ash_foot_of_the_peak", "The Foot of the Peak", "asher_peak", CB, 15,
            "Dreadmist Peak's in the west of the Central Barrens, and you can see it from the road. He said the east side.",
            "There you are. Sit down a minute, you've had a walk. That's coffee, and I'm sorry about it.\n\nHere's how it stands. They call themselves the Burning Blade, and they call things up, and they aren't any good at it. I don't find that a comfort. A man who's bad at it gets people hurt just as quick.\n\nThey've been taking the water off the wagons. Then on Tuesday they took a driver. His name's Hob, and he's got a bad knee, and I'd like to go up there and get him. I'd like it a whole lot better with two.", "ash_every_skin"),
    _q("ash_every_skin", "Every Skin They Took", "asher_peak", CB, 15,
       "I don't want to go straight in after him. If we do that then there's thirty of them behind us and one way down. So what I'd like to do is take the sides of the hill first, nice and steady, and thin them out. They've got the water with them, and I'd be obliged if we picked that up on the way. There's a family at the bottom of the road that's been boiling mud. You take the one on the left and I'll take the one on the right, and if there's one in the middle then we'll share.",
       [_kill("Dreadmist Cultist", 7), _kill("Dreadmist Imp", 5), {"type": "fetch", "target": "ashq_water_skin", "count": 5}],
       "Give me a second to get my boots on, and then it's after you.",
       "That's every skin they took, near enough. I'll run them down to the road before we go back up.\n\nI found his hat. It was just inside the mouth of the den, up at the top, and somebody'd put it on a rock, so I believe he did it himself, so that anybody who came looking would know. That's a smart man. And he was singing. He can't sing at all. I don't think I've heard anything better all week.", "ash_what_they_promised"),
    _q("ash_what_they_promised", "What They Promised It", "asher_peak", CB, 16,
       "I had a word with one of them. He was in a hurry to tell somebody. They called something up in the spring, and it asked them what they'd give it, and they told it that they'd give it anybody who came along the road. Well, nobody's come along the road for a week. It's still up there, and it's still waiting, and the only things that they've got left to give it are Hob and each other. I'd like to be there before they work out which. It's the den at the top. They'll come at us in bunches, and then it'll come.",
       [_fight("ash_dreadmist_den", "Go up to the den on Dreadmist Peak with Asher, and get Hob out")],
       "Stay close going in, and if I tell you to get down then I'd take it kindly if you got down.",
       "He's all right. He's thirsty, and he's mad about the hat, and he's all right.\n\nI'm going to walk him down to the road, because I think he's had enough of hills. After that I expect I'll keep on going. There's always a next one, and somebody's got to be first to it.\n\nYou're handy, you know that? If I run into something that's bigger than I am, would you mind if I wrote to you? I don't like to be a bother.", None, POOL="peak"),
    # ---------------------------------------------------------------- 25, the Demon Wastes
    _arrive(2, "ash_the_cold_trapper", "The Cold Trapper", "asher_wastes", AE, 25,
            "The Demon Wastes are in the south-east of Ashenvale East. The trees stop before you get there.",
            "It's good to see you. You look well. Have you eaten? I've got eggs. I've always got eggs, it's the one thing I can do.\n\nThat's the trapper, under all the blankets, over the other side of the fire. He hasn't said much today. I've had him that close to it that his coat's scorched, and his teeth are still going.\n\nHe signed something. They all sign something, that's how it works, and it keeps every one of them. I think if there wasn't any paper then there wouldn't be any bargain. I might be wrong about that. I'd sure like to find out.", "ash_all_that_paper"),
    _q("ash_all_that_paper", "All That Paper", "asher_wastes", AE, 25,
       "I've been watching how they do it. The big gray ones stand around and look like trouble, and it's the imps that carry the paper. They run it back and forth all day long. So if we go through the imps, then we get the contracts, and if we go through the imps then we've also got to go through the big ones, because they don't like it. I counted five bundles go past yesterday. I don't know whose they all are. I'd like for them to be nobody's.",
       [_kill("Demonspawn Grunt", 6), _kill("Fel Imp", 6), {"type": "fetch", "target": "ashq_contract", "count": 5}],
       "I've been practicing, by the way. There isn't a lot to do of an evening out here. You can tell me if you see a difference.",
       "Would you look at all this. There's a woman here who sold it the color blue.\n\nThere's a boy who sold it his turn. It doesn't say his turn at what.\n\nThe trapper's isn't in here. I went through it all twice. So the one who does the buying's still got it, and I'd guess he keeps the good ones on him.", "ash_nothing_for_sale"),
    _q("ash_nothing_for_sale", "Nothing for Sale", "asher_wastes", AE, 26,
       "He's called Velkoris, and he's down at the bottom end of the Wastes, and he'll be nice to you. That's all he does, is be nice to people. He offered me something, when I was in there. I told him that I didn't need anything. He asked me if I was sure, and I said yes sir, I was, and he looked real put out about it. He'll have the rest of them with him. Don't sign anything, and don't shake his hand. I'd as soon you didn't tell him your name.",
       [_fight("ash_the_buyer", "Find Velkoris the Buyer at the bottom of the Demon Wastes, with Asher")],
       "Let's go and see a man about a coat.",
       "I burned them. I burned all of them, in the one go, and it went up green, and then it was only a fire.\n\nThe trapper stood up about halfway through. He said that he was too hot. He took his coat off, and he stood there in the rain, laughing, and I thought that I might have to go and lie down.\n\nHe's gone off home. I'll be going on too, I think. There's talk of something further north. You take care of yourself, friend, and I'll write to you.", None, POOL="wastes"),
    # ---------------------------------------------------------------- 36, the Monastery's gate
    _arrive(3, "ash_three_wagons", "Three Wagons", "asher_gate", ET, 36,
            "The gate's in the north of Eastern Tirisfal. There's a watch post on the west side of it, and it's best if you come up from the south.",
            "You came quick. Thank you. Get down here behind the wall.\n\nThat's the three of them. I've got a file, and I've got a good pair of cutters, and there's nothing on those doors that'd stop me for longer than a minute. It's what happens in the minute.\n\nThere's people in there who've been in there for four days. Somebody's got a cough, and it's only a cough. I had the same one in the spring.", "ash_open_the_doors"),
    _q("ash_open_the_doors", "Open the Doors", "asher_gate", ET, 36,
       "Here's what I'd like to do, and you tell me if you see something wrong with it. We go up quiet and we do the wagons one at a time, starting from the west, because that one's furthest from the lamp. Send them down the wall and tell them to keep their heads low. By the third one somebody's going to notice. That's all right. When they do, we'll go and stand in the road, the both of us, and nobody gets past us until the last of those folks is over the hill.",
       [{"type": "steps", "zone": "eastern_tirisfal", "label": "Open the three wagons by the Monastery's gate, from the west to the east", "spots": "GATE_SPOTS"},
        _fight("ash_the_road", "Stand in the road below the wagons with Asher until everybody's away")],
       "I'll do the locks, and you do the talking. People like your face.",
       "I make it nineteen. I counted them past the wall. There's an old fellow with a goat, and he wasn't leaving without the goat, so it's nineteen and a goat.\n\nThere's a farm on the south road that's taken them in, and the lady there's got soup on. Not one of them's got the plague. I'd have been surprised.\n\nThe man who asks the questions wasn't there. He's still up at the watch post. He's got more wagons, and it'll be light in a few hours, and there'll be people on the road.", "ash_no_more_questions"),
    _q("ash_no_more_questions", "No More Questions", "asher_gate", ET, 37,
       "There's two of them who matter. One's a captain, and his name's Frey, and he does the stopping. Then there's Questioner Tull, and he does the asking. One of those people told me what he asks. He asks them if they're sick, and if they say no then he writes down that they're lying. I looked for a good answer to that, the whole time I was filing, and I haven't found one yet. They're both up at the post tonight. If we wait until tomorrow then there'll be somebody else in a wagon.",
       [_fight("ash_the_watch_post", "Go up to the Scarlet watch post with Asher, for Captain Frey and Questioner Tull")],
       "I've got the captain, if it's all the same to you. He's got the bigger shield.",
       "Well, that's that. Nobody's getting put in a wagon tonight.\n\nI took the wheels off the other two. It seemed simplest. I gave them to the lady with the soup, because she's got a cart that wants them.\n\nYou should sleep. You look about done in, and I'm up anyway. I'll wake you when there's coffee. If I'm gone when you get up, then it's only because I got an early start. It's a long road out east.", None, POOL="gate"),
    # ---------------------------------------------------------------- 47, the Altar of Zul
    _arrive(4, "ash_up_a_tree", "Up a Tree", "asher_altar", HE, 48,
            "The Altar of Zul's in the south-west of Hinterlands East. He's in a tree somewhere north-east of it. You'd better bring him a sandwich.",
            "Is that ham? You brought ham. I take back everything I ever said about you.\n\nHold on, I'm coming down. My leg's asleep.\n\nThey go up at moonrise, eight or ten of them, with a drum. There's always one carrying rope. They'd two people last night, a couple of sisters who mend nets on the beach. I couldn't get to them, there were too many between us. They haven't been brought down, and there hasn't been any drumming since, so I believe that we've got until tonight.", "ash_good_rope"),
    _q("ash_good_rope", "Good Rope", "asher_altar", HE, 49,
       "You can't carry somebody up a hill if they don't want to go, not without tying them first. It's good rope that they use. It came off a ship. I don't think they've got a lot of it, because I watched one of them go back a quarter mile for a piece that he'd dropped. So that's where I'd start. Let's take the rope off them, every bit that we can find, and stop those drums while we're at it. The drums are how the ones on the hill know that the others are coming.",
       [_kill("Vilebranch Headhunter", 7), _kill("Vilebranch Soul-Drummer", 5), {"type": "fetch", "target": "ashq_good_rope", "count": 6}],
       "I'll go in front this time. No, you did the last one. Go on, finish your sandwich.",
       "That's all of it, I'd say, or it's so near that it doesn't matter.\n\nDo you hear that? I don't hear anything either. There's no drum. They don't know that nobody's coming, and they'll be standing about up there wondering, and it's a good while till moonrise.\n\nI'll bring the rope. You never know, somebody might want it for something ordinary.", "ash_the_bowl"),
    _q("ash_the_bowl", "The Bowl", "asher_altar", HE, 50,
       "I've seen the top of it from the tree. There's a flat stone, and there's a bowl cut in it that you could sit down in. There's a priest who doesn't come down with the others. I think he's called Zanjali, that's what they shout. The two sisters are tied up behind him, on the far side, and they're both sitting up, which is what I've been looking at for most of the afternoon. He'll have the best of them around him. I want to go straight up the front, and I want to make a good deal of noise about it, so that everybody's looking at us.",
       [_fight("ash_the_altar", "Go up the front of the Altar of Zul with Asher, before moonrise")],
       "You remember that hymn I was humming? You're going to hear a whole lot of it.",
       "They walked down on their own feet. The little one gave me a piece of her mind for taking so long, and she was right.\n\nI went back up after. I took the hammer to the bowl. I was at it for a while, and it's in a good many pieces now, and I threw the pieces off the back. I don't believe anybody's going to put that together again.\n\nThey mended my shirt. They wouldn't let me go until they'd mended it. Look at that, you can't even see where it was.", None, POOL="altar"),
    # ---------------------------------------------------------------- 57, the Felbrand Crater
    _arrive(5, "ash_company", "Company", "asher_crater", NF, 57,
            "The Felbrand Crater's in the west of North Felwood. You'll smell the fire before you see it, and you'll have to work out which fire's his.",
            "I heard you coming a mile off. You've got a way of walking. I'm glad you're here.\n\nIt's the same pot. I had a tinker look at it, and she told me that I ought to let it go. I couldn't do it.\n\nSo that's the hole. They come up out of it in the evenings, mostly, and I've been going down to meet them. It's a job of work, but it's honest, and I sleep like a stone. There's only the one now that I haven't been able to get at. He's a big fellow, and he doesn't come all the way up. I've an idea about that.", "ash_he_made_a_start"),
    _q("ash_he_made_a_start", "He Made a Start", "asher_crater", NF, 57,
       "The big one won't come up while he's got others that he can send. I figure that he's lazy, or he's careful. So the idea's just to run him out of others. I've been at it for a month, and I believe that there's only about an evening's worth left. Come and walk round it with me first, so that you know where the bad ground is. I've left some of it in a bit of a state. Then we'll do the last of them, and then he'll have to come and see about it himself.",
       [{"type": "steps", "zone": "north_felwood", "label": "Walk round the crater with Asher, from the north side to the south", "spots": "CRATER_SPOTS"}, _kill("Felbrand Felguard", 7), _kill("Felbrand Hellhound", 5)],
       "Mind your feet over there on the left. That one's still warm.",
       "That's the last of them. It's gone quiet, hasn't it? I haven't heard it quiet since I got here. There's a bird. I didn't know that there was a bird.\n\nHe'll come up now. He's got nobody else to send. I'd guess that it'll be tonight, when the fires get low.\n\nSit down and eat. I made eggs. I did something different to them, and I'm not going to tell you what it was, and I'd like you to be honest.", "ash_come_and_see"),
    _q("ash_come_and_see", "Come and See About It", "asher_crater", NF, 58,
       "It'll be tonight. You can feel it in the ground if you put your hand flat. He's called Azgoroth, and he's been standing at the bottom of that hole for longer than there's been a forest here, sending other folks up it to do his work for him. I don't think that anybody's ever made him climb. When he's out, he's out, and there's nothing holding that hole open but him. So if we can put him down then I believe it'll shut. That's all of them, for good and all, out of this one. I'd like that. I'd like to go to sleep tonight and know that.",
       [_fight("ash_the_crater", "Stand at the edge of the Felbrand Crater with Asher, and wait for Azgoroth to come up")],
       "I'm glad that it's you. I'd have come and done it by myself, but I'm glad that it's you.",
       "Did you see it? It just closed up, like a hand. There's going to be grass on that in the spring.\n\nI don't know what to do with my evenings now.\n\nI hear that there's a crowd getting together down in Mulgore, to take the bluffs back. That's a whole city, sitting up there on the rock, that nobody can go home to. I expect they'll want somebody at the bottom of it who knows how to hold on to a piece of ground. I believe I'll walk down that way.\n\nYou come along when you're ready. You'll see me. Bring a cup.", None, POOL="crater"),
    # ---------------------------------------------------------------- 60, the foot of the Bluffs
    _q("ash_the_bottom_of_the_hill", "The Bottom of the Hill", "asher_foot", FB, 60,
       "I told you that you'd see me. Did you bring a cup? It doesn't matter, I've got two. I've been here about three weeks, and they're good people, and they've let me have this bit in front. Sit down for a minute before you go up. I don't suppose that you'll want to when you come down again. Ask me anything you like. I've got nowhere to be.",
       [{"type": "dialogue", "topics": ["holding", "climb", "after"]}],
       "Go on, I'm listening. I've only got to keep one eye on them.",
       "I've been saving these for you. I don't get through a lot of them, and you're going to be a good deal busier than I am.\n\nYou go on up. You don't need to look behind you. I'll be right here.", None,
       requires_quests=["ash_come_and_see"], reward_exp=0, reward_gold=0),
]
WITH = {"ash_every_skin": [CB, "Dreadmist Den"], "ash_what_they_promised": [CB, "Dreadmist Den"], "ash_all_that_paper": [AE], "ash_nothing_for_sale": [AE], "ash_open_the_doors": [ET], "ash_no_more_questions": [ET],
        "ash_good_rope": [HE], "ash_the_bowl": [HE], "ash_he_made_a_start": [NF], "ash_come_and_see": [NF]}
THERE = {"asher_peak": ["ash_foot_of_the_peak", "ash_every_skin", "ash_what_they_promised"], "asher_wastes": ["ash_the_cold_trapper", "ash_all_that_paper", "ash_nothing_for_sale"],
         "asher_gate": ["ash_three_wagons", "ash_open_the_doors", "ash_no_more_questions"], "asher_altar": ["ash_up_a_tree", "ash_good_rope", "ash_the_bowl"],
         "asher_crater": ["ash_company", "ash_he_made_a_start", "ash_come_and_see"]}

SPOTS = {
    "GATE_SPOTS": [
        {"x": 60, "y": 33, "r": 3, "text": "Asher gets the first lock off, and he catches it before it hits the ground. It's dark in there, and then it's full of faces. \"Evening,\" he says. \"Watch the step, ma'am.\" You send them down along the wall."},
        {"x": 70, "y": 33, "r": 3, "text": "There's an old man in the second one with a goat in his lap, and he's got his hand around its nose to keep it quiet. He's been doing that for four days. Asher lifts the pair of them down together."},
        {"x": 78, "y": 32, "r": 3, "text": "The third lock's a good one, and it takes him two minutes, and somebody up at the post shouts. \"That's us,\" says Asher. He's already got the door open. \"Go on, folks, down the hill, and don't stop to thank anybody.\""}],
    "CRATER_SPOTS": [
        {"x": 52, "y": 80, "r": 4, "text": "There's a felguard lying across the path, and it's twice the size of any that you've met. There's one dent in it. \"He was in a rush,\" says Asher."},
        {"x": 38, "y": 88, "r": 4, "text": "They've piled up here. There must be forty of them, and some have been here for weeks. There's one line of boot prints going out to the middle of it, and one line coming back. \"That was a Thursday,\" he says."},
        {"x": 50, "y": 92, "r": 4, "text": "You can look right down it from here. A long way under you there's something moving, and it's looking up. Asher waves at it."}],
}

#: fight: (zone, where, radius, level, waves, what's said as it starts, what's said between, what's said after, tune)
FIGHTS = {
    "ash_dreadmist_den": dict(zone=CB, at=(50, 44), radius=4, level=16, waves=[["Dreadmist Cultist", "Dreadmist Cultist", "Dreadmist Warlock"], ["Dreadmist Imp", "Dreadmist Imp", "Dreadmist Warlock"], ["Gorrakh, Who Was Promised"]], where="the den on Dreadmist Peak",
                              intro="Somebody's singing, inside, and he's flat. \"Keep on with that, Hob!\" Asher shouts back at him. The whole den turns round to look at you.",
                              between=["\"There's more in the back,\" Asher says. \"There's always more in the back.\"", "The last of them has stopped looking at you, and he's looking behind him. It's got tired of waiting."],
                              won="It goes down like a wall, and it's quiet, and then somebody in the back starts on the second verse."),
    "ash_the_buyer": dict(zone=AE, at=(168, 184), radius=4, level=27, waves=[["Demonspawn Grunt", "Demonspawn Grunt", "Fel Imp"], ["Fel Imp", "Fel Imp", "Demonspawn Grunt", "Voidwalker Remnant"], ["Velkoris the Buyer"]], where="the bottom of the Demon Wastes",
                          intro="\"You've come back!\" says a voice, and it's a lovely voice. \"And you've brought somebody. Do sit down. These gentlemen will see to you.\"",
                          between=["\"I really could do something about that temper,\" says the voice. \"I could give you a very good price on it.\"", "\"Is that a no?\" He's come out into the light, and he's smiling, and he's holding a pen. \"Then I'll have to ask you to settle up.\""],
                          won="All the paper that he had on him comes loose at once. Asher's already picking it up, and he's got a match in his teeth."),
    "ash_the_road": dict(zone=ET, at=(70, 40), radius=4, level=36, waves=[["Scarlet Zealot", "Scarlet Zealot", "Scarlet Bowman"], ["Scarlet Zealot", "Scarlet Preacher", "Scarlet Bowman", "Scarlet Zealot"]], where="the road below the wagons",
                         intro="The bell's going up at the post. Asher walks out to the middle of the road, and he puts the head of the mace down on the stones, and he leans on it. \"This'll do,\" he says.",
                         between=["There's another lot coming down from the gate, and these ones have had time to get their boots on. \"Couple more minutes,\" Asher says. \"They're nearly at the hill.\""],
                         won="There's nobody else coming. You look back, and there's a lantern going over the top of the hill, and then there isn't."),
    "ash_the_watch_post": dict(zone=ET, at=(54, 28), radius=4, level=37, waves=[["Scarlet Zealot", "Scarlet Preacher", "Scarlet Bowman"], ["Captain Aldous Frey", "Questioner Tull"]], where="the Scarlet watch post",
                               intro="There's a light on in the post, and somebody's reading a list of names out loud, and then he stops. \"We're closed,\" he says.",
                               between=["The captain takes his helmet down off the hook, and he's in no hurry. The other one licks his pencil. \"Do you feel at all unwell?\" he asks you."],
                               won="The list's on the floor. Asher picks it up and he looks at it for as long as it takes to read, and then he puts it in the stove."),
    "ash_the_altar": dict(zone=HE, at=(46, 122), radius=4, level=50, waves=[["Vilebranch Headhunter", "Vilebranch Headhunter", "Vilebranch Soul-Drummer"], ["Vilebranch Headhunter", "Vilebranch Soul-Drummer", "Vilebranch Headhunter", "Vilebranch Soul-Drummer"], ["Zanjali, Who Holds the Bowl"]], where="the Altar of Zul",
                          intro="Asher goes up the front of it with the mace on his shoulder, singing at the top of his voice. Every head on the hill comes round.",
                          between=["\"That was only the first verse,\" Asher tells them.", "The priest hasn't moved. He's been filling the bowl from a jug, and he sets the jug down, very carefully, and he turns round."],
                          won="On the far side of the stone there are two women sitting back to back, and one of them says, \"Well, it's about time.\""),
    "ash_the_crater": dict(zone=NF, at=(46, 90), radius=4, level=59, waves=[["Felbrand Felguard", "Felbrand Felguard", "Felbrand Hellhound"], ["Felbrand Infernal", "Felbrand Felguard", "Felbrand Infernal"], ["Azgoroth of the Crater"]], where="the edge of the Felbrand Crater",
                           intro="The fires go low, all of them at once. \"There's a few that he was keeping back,\" Asher says. He gets up, and he puts his cup down where it won't be stepped on.",
                           between=["The ground jumps. Something's got hold of the edge, and it's pulling. \"That's him,\" says Asher. \"Told you he'd come.\"", "It takes a long time for all of him to get here. He stands up, and he goes on standing up. \"Evening,\" says Asher."],
                           won="The hole pulls itself shut behind him with a sound like a big door, a long way down. Then you can hear the frogs."),
}
TOPICS = {"ash_the_bottom_of_the_hill": {
    "holding": ("What are you doing here, exactly?", "I'm standing here, mostly. That's the way out, behind me, and the only other thing that's behind me is the tents. If something comes down off that hill in the night then it's got to come by me, and so far nothing's managed it. There were eleven came on Sunday. The boys moved them, they're round the back. It lets everybody else get some sleep."),
    "climb": ("Will you come up with us?", "I thought about it. I thought about it a good deal. If I go up then there's nobody here, and you'd be up there wondering about it, and you'd be right to. You've got good people with you. You're better than you were when I met you, too, and you were pretty good then. I'll do the bottom, and you do the top."),
    "after": ("What'll you do when it's over?", "I'll walk until I find the next one, I guess. I'm not ready to sit down yet. I do think about that porch, though. I'd have it facing west. When I've got it built I'll write and tell you where it is, and you can come and tell me that the coffee hasn't gotten any better."),
}}
DROPS = {"Dreadmist Cultist": ("ashq_water_skin", "Stolen Water Skin", "It's full, and it's got somebody's name burned into the strap.", 0.55, "qi_flask"),
         "Fel Imp": ("ashq_contract", "Bundle of Contracts", "They're all signed, and it's all very good handwriting except for the names.", 0.55, "qi_papers"),
         "Vilebranch Headhunter": ("ashq_good_rope", "Length of Good Rope", "It's ship's rope, and it's been looked after. One end's been cut and whipped by somebody who knew how.", 0.6, "qi_trophy_cord")}
FIRE = "assets/buildings/tm_bonfire_pit.png"

#: what he gives you when a meeting's over: he's picked it up on the road, and one of these will fit
def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "peak": (16, [("Hob's Other Hat", "head", "of the Sorcerer", _a("cloth"), I), ("Wagon Driver's Gloves", "hands", "of the Tiger", _a("leather"), A), ("Axle-Iron Mace", "main_hand", "of the Champion", _w("mace_1h"), S), ("Road-Blessed Beads", "neck", "of the Prophet", None, H)]),
    "wastes": (27, [("Coat the Trapper Took Off", "chest", "of the Monkey", _a("leather"), A), ("The Buyer's Good Pen", "ranged", "of the Sorcerer", _w("wand"), I), ("Signet Nobody Signed For", "ring", "of the Prophet", None, H), ("Paid-Up Greaves", "legs", "of the Champion", _a("plate"), S)]),
    "gate": (38, [("Lock-Filer's Bracers", "wrist", "of the Tiger", _a("leather"), A), ("Captain Frey's Bigger Shield", "off_hand", "of the Defender", _w("shield"), S), ("Lantern Over the Hill", "off_hand", "of the Restorer", None, H), ("Mantle of the Wrong Answer", "shoulder", "of the Invoker", _a("cloth"), I)]),
    "altar": (50, [("Shirt You Can't See the Mend In", "chest", "of the Prophet", _a("cloth"), H), ("Belt of Good Rope", "waist", "of the Hunt", _a("mail"), A), ("Piece of the Bowl", "off_hand", "of the Sorcerer", None, I), ("Second-Verse Gauntlets", "hands", "of the Champion", _a("plate"), S)]),
    "crater": (59, [("Boots From Beside the Fire", "feet", "of the Tiger", _a("leather"), A), ("Hammer With One Dent", "two_hand", "of the Champion", _w("mace_2h"), S), ("Cloak That Smells of Coffee", "back", "of the Prophet", _a("cloth"), H), ("Last Light of the Crater", "neck", "of the Sorcerer", None, I)]),
}


def problems():
    """Everything that's wrong with it. Nothing's written while there's anything here."""
    from tools.build_tempest_quests import voice_problems
    from world.zone_manager import ZoneManager
    from world.zone_keys import zone_key
    import contextlib
    import io
    bad = []
    said = [(L["id"], t) for L in LETTERS for t in (L["body"], L.get("body_unless") or "", L["item"]["description"])]
    said += [(q["quest_id"], q[k]) for q in QUESTS for k in ("description", "accept_text", "turn_in_text")]
    said += [(k, s["text"]) for k, v in SPOTS.items() for s in v] + [(k, t) for k, f in FIGHTS.items() for t in (f["intro"], f["won"], *f["between"])]
    said += [(q, x) for q, ts in TOPICS.items() for t in ts.values() for x in t] + list(GREET.items()) + [(k, v[2]) for k, v in DROPS.items()]
    for who, t in said:
        bad += [f"{who}: {p}" for p in voice_problems(t.replace("\n\n", " ").removesuffix(" Asher"))]
        if "cole" + "man" in t.lower():
            bad.append(f"{who}: he only goes by the one name")
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
    spots = [(CAMPS[c][0], CAMPS[c][1], c) for c in CAMPS] + [(CAMPS[c][0], CAMPS[c][2], c + "'s fire") for c in CAMPS] + [(f["zone"], f["at"], k) for k, f in FIGHTS.items()]
    spots += [(ET, (s["x"], s["y"]), "the gate") for s in SPOTS["GATE_SPOTS"]] + [(NF, (s["x"], s["y"]), "the crater") for s in SPOTS["CRATER_SPOTS"]]
    from collections import deque
    for z in sorted({s[0] for s in spots}):
        with contextlib.redirect_stdout(io.StringIO()):
            zm.transition_to_zone(z)
        t = zm.current_zone
        want = [s for s in spots if s[0] == z]
        start = next((s[1] for s in want if s[2] in CAMPS and t.is_walkable(*s[1])), None)
        if start is None:
            bad.append(f"{z}: nobody can stand at the camp")
            continue
        seen, todo = {start}, deque([start])
        while todo:
            x, y = todo.popleft()
            for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if n not in seen and 0 <= n[0] < t.width and 0 <= n[1] < t.height and t.is_walkable(*n):
                    seen.add(n)
                    todo.append(n)
        bad += [f"{z}: you can't get from the camp to {s[1]} ({s[2]})" for s in want if s[1] not in seen]
        if len(seen) < 400:
            bad.append(f"{z}: the camp's cut off")
    return bad


def main():
    bad = problems()
    if bad:
        print("\n".join("  - " + b for b in bad))
        print(f"Asher's road: {len(bad)} things to put right, nothing written")
        return 1
    if "--check" in sys.argv:
        print("Asher's road: OK")
        return 0
    write()
    print(f"Asher's road: {len(QUESTS)} quests, {len(LETTERS)} letters, {len(FIGHTS)} fights")
    return 0


def _merge(path, change, indent=2):
    from tools.build_return_voyage_content import _detect_format
    raw = path.read_text(encoding="utf-8")
    d = json.loads(raw)
    change(d)
    ind, _nl = _detect_format(json.loads(raw), raw)
    path.write_text(json.dumps(d, indent=ind, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")


def write():
    import copy
    import levelling_zone as LZ
    from tools import build_silithus_content as SI, build_white_expanse_content as WX

    class D:
        ROSTER = {n: (b[0], b[1], b[1], b[2], b[3], b[4], b[5], b[6], None) for n, b in BOSSES.items()}
        HEAVY = {n: b[7] for n, b in BOSSES.items()}
    picture()
    SI.SPRITE_HEAD, SI.SPRITE_FOOT = "    # ASHER'S ROAD (generated by tools/build_asher_road.py; do not edit by hand)\n", "    # end of asher's road\n"
    SI.write_sprite_rules(D.ROSTER)
    kit = LZ._shapes(D)
    LZ.merge_json(LZ.CREATURES, "creatures", {n: {"template": b[0], "level_range": [b[1], b[1]], "is_boss": True, "ability_kit": LZ.kit_slug(n), "boss_multiplier": b[2], "tune": {"health": BOSS_TUNE[n][0], "damage": BOSS_TUNE[n][1]}} for n, b in BOSSES.items()}, "creatures.json")
    LZ.merge_json(LZ.KITS, "kits", {LZ.kit_slug(n): kit(n) for n in BOSSES}, "ability_kits.json")
    gifts = {}
    for key, (lv, pool) in POOLS.items():
        loot, _rows = WX.build_loot({key: pool}, {key: ("humanoid_warrior", lv, lv, 2.0)}, 3, "ash_")
        gifts[key] = [{k: v for k, v in i.items() if k not in ("item_id", "spread_role")} for i in loot[key]]
    qs = copy.deepcopy(QUESTS)
    for q in qs:
        pool = q.pop("POOL", None)
        if pool:
            q["unique_item_defs"] = gifts[pool]
            q["gear_reward_gear_level"], q["gear_reward_rarity"] = gifts[pool][0]["item_level"], "rare"
        for o in q["objectives"]:
            if o["type"] == "steps":
                o["spots"] = SPOTS[o["spots"]]
    old = ROOT / "data/quests/asher_road.json"
    old.write_text(json.dumps({"_notes": "Written by tools/build_asher_road.py. `with`: the quests that Asher comes along for, and the zones. `there`: his camps, and the quests that he's at each one for.",
                               "with": WITH, "there": THERE, "quests": qs}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    Q = ROOT / "data/quests"
    _merge(Q / "mail_starters.json", lambda d: d.update(starters=[s for s in d["starters"] if not s["id"].startswith("asher_")] + LETTERS))
    _merge(Q / "quest_fights.json", lambda d: d.update(fights={**{k: v for k, v in d["fights"].items() if not k.startswith("ash_")},
                                                              **{k: dict(f, at=list(f["at"]), objective=k, scales=True, rescale_kits=True, tune=TUNE[k]) for k, f in FIGHTS.items()}}))
    _merge(Q / "homebrew_topics.json", lambda d: d["topics"].update({q: {t: {"label": a, "response": b} for t, (a, b) in ts.items()} for q, ts in TOPICS.items()}))

    def drops(d):
        for n, rows in list(d["drops"].items()):
            d["drops"][n] = [r for r in rows if not r["item_id"].startswith("ashq_")]
        for n, (i, name, desc, chance, icon) in DROPS.items():
            d["drops"].setdefault(n, []).append({"item_id": i, "name": name, "category": "quest", "description": desc, "chance": chance, "icon_id": icon})
        d["drops"] = {n: r for n, r in d["drops"].items() if r}
    _merge(ROOT / "data/creatures/quest_drops.json", drops)

    def camps(d):
        d["npcs"] = [n for n in d["npcs"] if not n["npc_id"].startswith("asher_")]
        for c, (z, at, fire) in CAMPS.items():
            base = {"zone": z, "gender": "male", "race": "human"}
            d["npcs"].append({"npc_id": c, "name": "Asher", "x": at[0], "y": at[1], **base, "greeting": GREET[c], "art_dir": "assets/npcs/recruits/asher", "sprite_scale": 1.05,
                              **({"appears_after": ["ash_come_and_see"], "greeting_after_raid": {"fallen_bluff": "I saw the smoke change up there, and I knew. Sit down. No, sit down, you've earned it. It's the same coffee."}} if c == "asher_foot" else {})})
            d["npcs"].append({"npc_id": c + "_fire", "name": "Campfire", "x": fire[0], "y": fire[1], **base, "greeting": FIRES[c], "prop": FIRE, "sprite_scale": 0.9, "hidden": True,
                              **({"appears_after": ["ash_come_and_see"]} if c == "asher_foot" else {})})
    _merge(ROOT / "data/npcs/ambient_npcs.json", camps)
    import subprocess
    for args in (["vary_clones.py", "--write"], ["curve_pass.py"]):
        subprocess.run([sys.executable, str(ROOT / "tools" / args[0]), *args[1:]], check=True, stdout=subprocess.DEVNULL, cwd=ROOT)


#: how each fight's sized (tools/sim_asher.py --fights): he does a lot of the work, so there's a lot of it
TUNE = {"ash_dreadmist_den": {"health": 1.0, "damage": 1.1}, "ash_the_buyer": {"health": 1.6, "damage": 1.4}, "ash_the_road": {"health": 1.4, "damage": 1.4}, "ash_the_watch_post": {"health": 1.7, "damage": 1.4},
        "ash_the_altar": {"health": 1.8, "damage": 1.4}, "ash_the_crater": {"health": 2.2, "damage": 1.6}}
BOSS_TUNE = {"Gorrakh, Who Was Promised": (2.0, 1.2), "Velkoris the Buyer": (4.4, 0.42), "Questioner Tull": (2.0, 0.62), "Captain Aldous Frey": (2.0, 0.62), "Zanjali, Who Holds the Bowl": (6.0, 0.7),
             "Azgoroth of the Crater": (2.4, 2.0)}


def picture():
    """Azgoroth: the demon lord from Felwood's deep end, in a colder fire."""
    import numpy as np
    from PIL import Image
    out = ROOT / "assets/creatures/as_crater_lord.png"
    if out.exists():
        return
    im = Image.open(ROOT / "assets/creatures/fw_boss_demon_lord.png").convert("RGBA")
    h = np.asarray(im.convert("RGB").convert("HSV")).astype(float)
    green = (h[..., 0] > 40) & (h[..., 0] < 110)
    h[..., 0] = np.where(green, (h[..., 0] + 75) % 255, (h[..., 0] + 205) % 255)
    h[..., 1] *= 0.9
    rgb = np.asarray(Image.fromarray(h.clip(0, 255).astype("uint8"), "HSV").convert("RGB"))
    a = np.asarray(im).copy()
    a[..., :3] = rgb
    Image.fromarray(a).save(out)


if __name__ == "__main__":
    sys.exit(main())
