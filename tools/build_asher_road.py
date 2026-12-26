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
EC = "Eclipsed Taurajo"
DN, SF, WS, DS = "Desolace North", "South Felwood", "Winterspring South", "Desolace South"

#: name: (template, level, multiplier, sprite, shape, school, [its abilities, the last a boss's rage], its heavy blow)
BOSSES = {
    "Gorrakh, Who Was Promised": ("elemental_bruiser", 16, 1.9, "demon_brute_1", "boss", "shadow", ["Claws", "Burning Spit", "Still Hungry"], "Takes What's Owed"),
    "Velkoris the Buyer": ("humanoid_caster", 27, 2.1, "fw_satyr_lord", "boss", "shadow", ["Fel Bolt", "Small Print", "Raises the Price"], "Calls It In"),
    "Questioner Tull": ("humanoid_caster", 38, 1.7, "sc_tp_inquisitor", "boss", "holy", ["Holy Smite", "Asks It Again", "Doesn't Like the Answer"], "The Last Question"),
    "Captain Aldous Frey": ("humanoid_warrior", 38, 1.7, "scarlet_crusader", "boss", "physical", ["Longsword", "Deep Cut", "Rallies the Post"], "Shield to the Teeth"),
    "Zanjali, Who Holds the Bowl": ("humanoid_caster", 51, 2.2, "troll_witchdoctor", "boss", "shadow", ["Shadow Bolt", "Bled Thin", "Drinks"], "Tips the Bowl"),
    "Karnuth the Eight-Chained": ("elemental_bruiser", 38, 2.0, "fw_boss_doom_lord", "boss", "fire", ["Chain Lash", "Fel Breath", "Pulls the Chains Tight"], "Swings All Eight"),
    "Karnuth, Who Doesn't Know You": ("elemental_bruiser", 54, 2.2, "fw_boss_doom_lord", "boss", "fire", ["Heavy Claw", "Felfire Breath", "Comes Back Harder"], "Swings What's Left"),
    "Ostren Vale, Who Liked the Light": ("humanoid_caster", 61, 2.2, "cultist_robed_4", "boss", "shadow", ["Shadow Bolt", "Chalk Line", "Opens It Wider"], "Lets It All In"),
    "Karnuth, Come Back Again": ("elemental_bruiser", 62, 2.4, "fw_boss_doom_lord", "boss", "fire", ["Ruinous Claw", "Gout of Felfire", "Won't Stay Down"], "Brings the Whole Beach With Him"),
    "Azgoroth of the Crater": ("elemental_bruiser", 59, 2.4, "as_crater_lord", "boss", "fire", ["Burning Fist", "Fel Fire", "Comes All the Way Through"], "Brings It Down"),
}

#: the level the letter comes at: (camp zone, where he stands, where the fire is)
CAMPS = {
    "asher_peak": (CB, (84, 40), (86, 41)),
    "asher_wastes": (AE, (150, 158), (152, 159)),
    "asher_gate": (ET, (54, 46), (56, 45)),
    "asher_altar": (HE, (74, 112), (76, 113)),
    "asher_crater": (NF, (72, 88), (74, 89)),
    "asher_taurajo": (EC, (81, 52), (83, 53)),
    "asher_road_north": (DN, (100, 83), (102, 84)),
    "asher_trees": (SF, (88, 96), (90, 97)),
    "asher_snow": (WS, (86, 124), (88, 125)),
    "asher_porch": (DS, (17, 154), (17, 151)),
    "asher_foot": (FB, (114, 56), (116, 57)),
}
#: which of his looks (world/asher.look) he has at each
LOOKS = {"asher_peak": 2, "asher_wastes": 2, "asher_gate": 2, "asher_altar": 2, "asher_crater": 2, "asher_taurajo": 3, "asher_foot": 3, "asher_road_north": 3, "asher_trees": 3, "asher_snow": 3, "asher_porch": 4}
GREET = {
    "asher_peak": "Good morning to you. Mind the pot, it's hot. It's not good, but it's hot.",
    "asher_wastes": "Come and get warm. It's a cold sort of place, for somewhere that's on fire.",
    "asher_gate": "Keep your voice down, friend, they've got a fellow with a bow up there and he's bored.",
    "asher_altar": "Pull up a root. I've been here long enough that I've got a favorite.",
    "asher_crater": "Well, look who it is. I've saved you a cup.",
    "asher_taurajo": "Don't say a word about the armor.",
    "asher_road_north": "Isn't it a good morning? I think it's a very good morning.",
    "asher_trees": "I'm glad that you came. Pull up a log.",
    "asher_snow": "Come in by the fire. I don't seem to feel it, but you will.",
    "asher_porch": "You found it.",
    "asher_foot": "I've got the bottom of the hill. You go on and see about the top.",
}
FIRES = {"asher_peak": "There's a pot on, and it's been on for some time.", "asher_wastes": "It's been built up high on the one side, where there's a blanket.", "asher_gate": "It's a very small fire, and there's a wall of stones around it so that it can't be seen from the gate.",
         "asher_altar": "It's gone out. Whoever lit it has been up a tree.", "asher_crater": "The same pot's hanging over it, with a patch on the side.", "asher_taurajo": "Somebody else has built this one, and it's a good deal tidier than his.", "asher_foot": "There are two cups beside it.", "asher_road_north": "He's been splitting logs for it with his hands. There are far more of them than he could need.", "asher_trees": "There are pages of drawings laid out beside it, with a stone on each.", "asher_snow": "There's a pot by it, and it hasn't been used.", "asher_porch": "There's a porch, and it's very well made. The house behind it is only a frame so far."}
MOBS = {"Dreadmist Cultist": CB, "Dreadmist Imp": CB, "Demonspawn Grunt": AE, "Fel Imp": AE, "Vilebranch Headhunter": HE, "Vilebranch Soul-Drummer": HE, "Felbrand Felguard": NF, "Felbrand Hellhound": NF,
        "Burning Blade Summoner": DN, "Burning Blade Reaver": DN, "Border Felhound": SF, "Felguard Sentry": SF, "Darkwhisper Imp": WS, "Darkwhisper Felguard": WS}


def _letter(i, level, quest, subject, body, item, look, stranger=None, climb=0, after=None):
    return {"id": f"asher_{i}", "quest_id": quest, "trigger": {"level": level, **({"prestige": climb} if climb else {}), **({"quest_done": after} if after else {})}, "sender": "Asher", "subject": subject, "body": body,
            **({"unless_quest": ["vot_yarrog_baneshadow"] + (["ash_foot_of_the_peak", "ash_the_cold_trapper", "ash_three_wagons", "ash_up_a_tree", "ash_company"] if i > 1 else []), "body_unless": stranger} if stranger else {}),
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
    _letter(6, 60, "ash_before_you_go_up", "Before you go up",
            "Friend, they're getting a crowd together in Mulgore to take the bluffs back, and I hear that you're going up with it. So am I, if they'll have me. I've come down to help. I've been in Eclipsed Taurajo for two days now, listening to people sharpen things, and I'd very much like to get started. Will you come and find me before you go anywhere near that hill? I'm just inside the east gate. I've got some new armor, and you'll laugh when you see it. There's also something that I ought to tell you about, and I'd sooner do that to your face. Asher",
            "Asher's Sixth Letter", "It's in ink this time, and he's pressed hard.",
            "You don't know me. My name's Asher, and I keep on hearing about you. They're getting a crowd together in Mulgore to take the bluffs back, and people say that you're going up with it. So am I, if they'll have me. I've been in Eclipsed Taurajo for two days now, listening to people sharpen things, and I'd very much like to get started. Will you come and find me before you go anywhere near that hill? I'm just inside the east gate, in more armor than I know what to do with. There's something that I ought to tell you about, in case you run into it too, and I'd sooner do that to your face. Asher"),
    # ---- the ones that only come once you've begun again
    _letter(7, 35, "ash_left_handed", "You as well",
            "Friend, so you've done it too. I heard about it, and I'll admit that I was pleased, because I'd started to think that I was the only one fool enough. I'm in Desolace, on the road below that old fortress in the north. There's a crowd of the Burning Blade here, calling things up as fast as they can talk. You wouldn't believe how much stronger I am. I put one down yesterday with my left hand, just to see if I could. I don't need any help with it. I'd only like to have somebody there to show. Asher",
            "Asher's Letter From Desolace", "The pencil's been pressed so hard that it's come through as a drawing on the back.", climb=1),
    _letter(8, 51, "ash_a_notch_in_the_horn", "I know this one",
            "Friend, this is going to sound strange, so I'd sooner say it to you than to anybody else. I'm in the south of Felwood, out past the sanctuary. One of those things came out of the trees last night, and it had a notch out of its left horn. I've killed that one. You were there with me. I stood and I looked at it for so long that it nearly got me. Will you come and tell me if I'm seeing things? Asher",
            "Asher's Letter From Felwood", "There's a horn drawn in the corner, and it's been rubbed out and drawn again.", climb=4, after="ash_all_eight_chains"),
    _letter(9, 60, "ash_somebody_on_our_side", "I've been asking the wrong thing",
            "Friend, I kept on asking how you stop them, and I ought to have asked who lets them in. They can't open a door from their side of it. There's always somebody on ours. I've been looking into that, and I've found a few. I'm in the south of Winterspring, by the top of the Darkwhisper, and there's a man in there who's opened the same door four times because he liked the light. Come when you can. I've made a start. Asher",
            "Asher's Letter From Winterspring", "It's in very neat ink, and there isn't one word crossed out.", climb=7, after="ash_he_didnt_know_me"),
    _letter(10, 60, "ash_the_porch", "The porch",
            "I've built it. It faces west, as I said that it would. It's on the Grey Strand, on the coast in the south of Desolace, where nobody comes. I've stopped hunting them. It doesn't do anything. You can kill every one of them twice a year until you're old, and they'll be back again by supper. It was never them. There's something wrong with the place itself, and it'll have to be put right from the bottom up. I'd like you to do something for me. Asher",
            "Asher's Letter About the Porch", "The paper's very white. He's written it without a single mistake.", climb=10, after="ash_the_same_door"),
]


def _q(qid, title, giver, zone, lv, desc, objs, accept, done, nxt=None, turn=None, **kw):
    q = {"quest_id": qid, "title": title, "giver_npc_id": giver, "zone": zone.lower().replace(" ", "_").replace("'", ""), "level_min": lv, "level_max": min(60, lv + 2), "description": desc, "objectives": objs,
         "accept_text": accept, "turn_in_text": done, "next_quest_id": nxt, "reward_exp": 60 * lv + 20, "reward_gold": max(60, 250 * lv - 400)}
    if turn:
        q["turn_in_npc_id"] = turn
    q.update(kw)
    return q


def _arrive(i, qid, title, camp, zone, lv, accept, done, nxt, **kw):
    L = LETTERS[i - 1]
    return _q(qid, title, f"item:ashq_letter_{i}", zone, lv, FIRST if i == 1 else L["body"].removesuffix(" Asher"), [{"type": "deliver", "target": f"ashq_letter_{i}", "count": 1, "label": f"Asher's letter, brought to him {WHERE[camp]}"}], accept, done, nxt, camp, **kw)


#: what the journal says of the first one, which has to do for people who know him and people who don't
FIRST = ("There's a crowd up on Dreadmist Peak, in the west of the Barrens, that calls up demons, and they've started on the wagons that use the road underneath it. I make it about thirty of them. There's one of me, and I've done that sum a few "
         "different ways now. If you've got a couple of days to spare then I'd be glad of you. I'm camped at the foot of the peak, on the east side, and there's coffee. I won't lie to you about the coffee.")
WHERE = {"asher_peak": "at the foot of Dreadmist Peak, in the Central Barrens", "asher_wastes": "at the edge of the Demon Wastes, in Ashenvale East", "asher_gate": "south of the Monastery's gate, in Eastern Tirisfal",
         "asher_altar": "near the Altar of Zul, in Hinterlands East", "asher_crater": "beside the Felbrand Crater, in North Felwood", "asher_taurajo": "inside the east gate of Eclipsed Taurajo, in Mulgore",
         "asher_road_north": "on the Burning Road, in Desolace North", "asher_trees": "in the middle of South Felwood, west of the Emerald Sanctuary", "asher_snow": "above the Darkwhisper Approach, in Winterspring South", "asher_porch": "on the Grey Strand, in Desolace South"}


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
    # ---------------------------------------------------------------- 60, Eclipsed Taurajo
    _arrive(6, "ash_before_you_go_up", "Before You Go Up", "asher_taurajo", EC, 60,
            "Eclipsed Taurajo's in Mulgore, through Camp Taurajo in the south of the Barrens. He said that he's just inside the east gate.",
            "Go on, laugh. It's all right, I did. The smith here had a try at the old plate, bless him, and then I found a fellow from Ohio who knew what he was doing. You can always tell when it's one of ours.\n\nSit down, will you? The coffee's better today, because somebody else made it.\n\nSo I've come to help. They've got a map over there, and one of the locals was good enough to explain it to me, twice. They do love a talk. I don't need the map. Point me at that hill, and I'll go through whatever's on it until there isn't any more. I've been looking forward to it all week, if you want to know the truth. Is that a bad thing to say?", "ash_in_case_you_meet_her"),
    _q("ash_in_case_you_meet_her", "In Case You Meet Her", "asher_taurajo", EC, 60,
       "You're looking at my face. You can ask me about it, I don't mind. I'd rather that you heard it from me, anyhow. Ask me whatever you like, and then I'll let you get on.",
       [{"type": "dialogue", "topics": ["face", "helping", "folks"]}],
       "Go on, then. I'm not going anywhere.",
       "I feel better for that. Thank you.\n\nThey want me at the bottom of the hill, so that nothing gets round behind you. I told them that I'd sooner be at the top, and they said that they could see that. So that's where I'll be. You'll walk right past me on your way in, so stop when you do.", "ash_the_bottom_of_the_hill", reward_exp=0),
    # ---------------------------------------------------------------- 60, the foot of the Bluffs
    _q("ash_the_bottom_of_the_hill", "The Bottom of the Hill", "asher_foot", FB, 60,
       "I told you that you'd see me. Did you bring a cup? It doesn't matter, I've got two. I've been here about three weeks, and they're good people, and they've let me have this bit in front. Sit down for a minute before you go up. I don't suppose that you'll want to when you come down again. Ask me anything you like. I've got nowhere to be.",
       [{"type": "dialogue", "topics": ["holding", "climb", "after"]}],
       "Go on, I'm listening. I've only got to keep one eye on them.",
       "I've been saving these for you. I don't get through a lot of them, and you're going to be a good deal busier than I am.\n\nYou go on up. You don't need to look behind you. I'll be right here.", None,
       requires_quests=["ash_in_case_you_meet_her"], reward_exp=0, reward_gold=0),
    # ---------------------------------------------------------------- the first time you've begun again: 35, Desolace
    _arrive(7, "ash_left_handed", "Left-Handed", "asher_road_north", DN, 35,
            "He's on the road that comes up through the middle of Desolace North, on the way to Thunder Axe Fortress. It sounds as if you'll hear him.",
            "Watch this, will you? Do you see that boulder? Hold my cup for a second.\n\nThere you are! That used to take me a whole morning, and I'd be no use to anybody the next day. I'm not even breathing hard.\n\nNobody tells you how good it feels, do they? You get to the top of it, and you put it all down, and when you pick it up again it doesn't weigh anything. I've been going round lifting things. I must look like a fool, and I don't care.\n\nThere's a crowd of them up the road. I thought that we'd make a morning of it.", "ash_a_morning_of_it", prestige=1),
    _q("ash_a_morning_of_it", "A Morning of It", "asher_road_north", DN, 35,
       "I've been timing myself. I know that I shouldn't. There's a bunch of them out on the ground below the fortress, some with big swords and some who do the calling, and yesterday I got through one lot of them in the time that it takes to boil a pot. I believe that I could get it down to an egg. You take that side and I'll take this one, and I'll try to leave you a few.",
       [_kill("Burning Blade Reaver", 7), _kill("Burning Blade Summoner", 6)],
       "Are you ready? I've already started counting.",
       "Look at that, it's still boiling. You're quick, you know. I'm quicker, but you're quick.\n\nI remember when one of those would've kept me awake at night. I'd lie there and think about what I ought to have done differently. Now I lie there and I think about tomorrow.", "ash_all_eight_chains", prestige=1),
    _q("ash_all_eight_chains", "All Eight Chains", "asher_road_north", DN, 37,
       "They've got one in front of the fortress that they're proud of. His name's Karnuth, and he's got a notch out of his left horn where somebody had a go at him once, and they've got eight chains on him because seven didn't hold. I haven't met one yet, this time round, that I had to hit twice. I've got hopes for this one.",
       [_fight("ash_the_chains", "Go up to the gate of Thunder Axe Fortress with Asher, and meet Karnuth")],
       "If he goes down in one then I'm going to be disappointed.",
       "I had to hit him three times! Did you see that? He got a hand on me and everything.\n\nI could do this every day. I believe that I will. There's no top to it, is there? You just keep on getting better, and one day there won't be one of them anywhere who can stand up in front of you, and then it's finished. That's what I'm going to do. I'm going to finish it.\n\nThanks for coming to watch. It isn't the same with nobody there.", None, POOL="chains", prestige=1),
    # ---------------------------------------------------------------- the fourth: 51, Felwood
    _arrive(8, "ash_a_notch_in_the_horn", "A Notch in the Horn", "asher_trees", SF, 51,
            "Emerald Sanctuary's in the middle of South Felwood. He's in the open ground to the west of it.",
            "It's good to see you. There's coffee, it's just there.\n\nI've been drawing them. I'm no hand at it, but have a look. This is the one with the short arm, and I put him down in Ashenvale. This one laughs. That's Karnuth, with the horn. I've seen all of these dead, and they're walking about up there by the border as if nothing had ever happened to them, and they looked at me as if they'd never seen me before in their lives.\n\nI thought that I was getting somewhere.", "ash_a_line_on_the_hand", prestige=4),
    _q("ash_a_line_on_the_hand", "A Line on the Hand", "asher_trees", SF, 51,
       "I'd like to try something, and it's not very nice. We'll go up to the Fel Line, in the north of here, and when they go down I'll put a cut across the left hand, in the same place on every one of them. Then I'll wait, and I'll see what comes back with a line on it. You needn't watch that part. You do the first bit, and I'll do the cutting.",
       [_kill("Felguard Sentry", 7), _kill("Border Felhound", 6)],
       "I've sharpened it. It'll be quick.",
       "That's all of them, and they've all got a line.\n\nI sat up with the ones from Tuesday. They go, did you know that? It takes a few hours. There isn't even a mark on the grass after. I've buried a few things in my life, and I never had one get up and leave before.\n\nThere's something big moving about up there now. I don't need to look at his horn. I know his walk.", "ash_he_didnt_know_me", prestige=4),
    _q("ash_he_didnt_know_me", "He Didn't Know Me", "asher_trees", SF, 53,
       "He's got no chains on this time. I don't know who called him, and I don't suppose that he does either. I'd like to talk to him first, if he'll let me. I want to ask him if he remembers it. If he does then I've got some other questions. If he doesn't, well, then we'll do what we did the last time.",
       [_fight("ash_the_same_one", "Find Karnuth on the Fel Line, with Asher")],
       "I'll do the talking. It won't take very long.",
       "I said his name to him, and I told him where we'd met, and he only looked at me.\n\nSo I've killed him twice now, and he'll be up again in the spring. What's it for? I don't mean that it isn't worth doing. If he'd come down on a farm then somebody would've been hurt. I just always thought that there'd be fewer of them.\n\nDon't mind me, I'm tired. No, I'm not. That's the trouble. I'm never tired any more.", None, POOL="notch", prestige=4),
    # ---------------------------------------------------------------- the seventh: 60, Winterspring
    _arrive(9, "ash_somebody_on_our_side", "Somebody on Our Side", "asher_snow", WS, 60,
            "The Darkwhisper Approach is in the south-east of Winterspring South, and he's on the high ground to the west of it.",
            "You made good time. There's a pot there, if you'd like some. I've gone off it.\n\nThere were nine of them camped here on Monday, chalking on the ice. They weren't demons, they were only people. There was an old woman, and a fellow with a lute. I asked them to stop. I asked them twice, and then she picked up the chalk again.\n\nSo you won't have any bother on this side. I put them all together under the snow over there, and I said a few words, because somebody ought to.", "ash_chalk_on_the_ice", prestige=7),
    _q("ash_chalk_on_the_ice", "Chalk on the Ice", "asher_snow", WS, 60,
       "They've left circles all the way down the Approach, and there's one of those things sitting by each of them like a dog by a door. I'd like to go down and rub them out, one at a time, from the top. It's only chalk. You'd think that it'd take more than that, wouldn't you? It's a stick of chalk, and somebody with nothing better to do, and then there's a farm that isn't there any more.",
       [{"type": "steps", "zone": "winterspring_south", "label": "Rub out the three circles on the Darkwhisper Approach with Asher, from the top to the bottom", "spots": "CHALK_SPOTS"}, _kill("Darkwhisper Felguard", 6), _kill("Darkwhisper Imp", 6)],
       "Mind that you don't step in the middle of one.",
       "That's the last of the chalk. It's all over my gloves.\n\nI keep on thinking about it. I've spent all this time on the ones that come through, and I never gave a thought to the ones who hold the door for them. They all look so ordinary. That one had a lute.", "ash_the_same_door", prestige=7),
    _q("ash_the_same_door", "The Same Door", "asher_snow", WS, 60,
       "His name's Ostren Vale. He's opened it four times. He doesn't want anything from them, and he's never asked them for anything, he only likes to look at it. I had a talk with him on Tuesday. He was very pleasant. I told him what comes out of it, and where it goes, and he said that he was sorry to hear it, and then he asked me if I'd ever seen the color that it goes at the edges.",
       [_fight("ash_the_light", "Go down to the mouth of Darkwhisper Gorge with Asher, for Ostren Vale")],
       "I've had my talk with him. I don't have anything else to say.",
       "There, that's one door that'll stay shut.\n\nHe wasn't even sorry, did you notice? He looked at me as if I'd broken his fishing pole. They aren't wicked, most of them. They were never taught any better, and I don't believe that you can teach them. You can tell a man that he's going to burn his own house down, and he'll tell you that he likes the light.\n\nWell, it's late. You should get some sleep. I'm going to sit here for a while. I've got something that I want to think about.", None, POOL="light", prestige=7),
    # ---------------------------------------------------------------- the tenth: 60, the Grey Strand
    _arrive(10, "ash_the_porch", "The Porch", "asher_porch", DS, 60,
            "The Grey Strand's the whole west coast of Desolace South. He's near the bottom end of it.",
            "You found it. There's a chair.\n\nI don't keep coffee now. It turned out that I didn't need it.\n\nThe one with the notch in his horn was on the road when I came down here. I killed him again, and I didn't feel anything about it, one way or the other. It used to feel so good. So I put the hammer down, and I sat here, and I listened, and I believe that I've understood what's the matter with this place. Nobody's looking after it. It's got a hundred different names to pray to, and nobody's got a hand on the wheel.", "ash_three_doors", prestige=10),
    _q("ash_three_doors", "Three Doors", "asher_porch", DS, 60,
       "I want to be certain about it, so I'd like you to check my work. There's the moonwell in Ashenvale, in the west. There's that altar in the Hinterlands, where we were. There's the chapel at Light's Hope. People go to all three of them, and they ask for things. I went to each one, and I asked what they mean to do about all this, and nobody told me. So I want you to go. Stand there and ask, and listen for as long as you like. Then come back and tell me exactly what you heard.",
       [{"type": "steps", "zone": "ashenvale_west", "label": "Ask at the moonwell in Ashenvale West", "spots": "POOL_SPOTS"}, {"type": "steps", "zone": "hinterlands_east", "label": "Ask at the Altar of Zul in Hinterlands East", "spots": "ALTAR_SPOTS"},
        {"type": "steps", "zone": "lights_hope_chapel", "label": "Ask at Light's Hope Chapel", "spots": "CHAPEL_SPOTS"}],
       "Take as long as you need. I'll be here.",
       "So it was some leaves, and some flowers, and a man who moved up on a bench.\n\nNo, you did it right. It's what I expected. They've had all this time, and that's what they've got to show for it.\n\nThen it'll have to be me. I don't mind. I've done harder things.", "ash_company_on_the_beach", prestige=10),
    _q("ash_company_on_the_beach", "Company on the Beach", "asher_porch", DS, 60,
       "There's something coming along the beach. I heard it an hour ago. You can see to it, if you'd like to. I'll come down with you. It doesn't make any difference to me.",
       [_fight("ash_the_strand", "Go down to the water with Asher")],
       "Mind the third step. I've left it loose, because it's supposed to creak.",
       "Thank you for coming.\n\nI'm going away for a while. I'm going to build something, and it'll be better than this. I've got all of it in my head, every board of it, and I know just how it goes, because I had it right once before.\n\nI'll write to you when it's finished. You'll be very welcome there. You can leave the chair where it is.", None, POOL="strand", prestige=10),
]
WITH = {"ash_every_skin": [CB, "Dreadmist Den"], "ash_what_they_promised": [CB, "Dreadmist Den"], "ash_all_that_paper": [AE], "ash_nothing_for_sale": [AE], "ash_open_the_doors": [ET], "ash_no_more_questions": [ET],
        "ash_good_rope": [HE], "ash_the_bowl": [HE], "ash_he_made_a_start": [NF], "ash_come_and_see": [NF],
        "ash_a_morning_of_it": [DN], "ash_all_eight_chains": [DN], "ash_a_line_on_the_hand": [SF], "ash_he_didnt_know_me": [SF], "ash_chalk_on_the_ice": [WS], "ash_the_same_door": [WS], "ash_company_on_the_beach": [DS]}
THERE = {"asher_peak": ["ash_foot_of_the_peak", "ash_every_skin", "ash_what_they_promised"], "asher_wastes": ["ash_the_cold_trapper", "ash_all_that_paper", "ash_nothing_for_sale"],
         "asher_gate": ["ash_three_wagons", "ash_open_the_doors", "ash_no_more_questions"], "asher_altar": ["ash_up_a_tree", "ash_good_rope", "ash_the_bowl"],
         "asher_crater": ["ash_company", "ash_he_made_a_start", "ash_come_and_see"], "asher_taurajo": ["ash_before_you_go_up", "ash_in_case_you_meet_her"],
         "asher_road_north": ["ash_left_handed", "ash_a_morning_of_it", "ash_all_eight_chains"], "asher_trees": ["ash_a_notch_in_the_horn", "ash_a_line_on_the_hand", "ash_he_didnt_know_me"],
         "asher_snow": ["ash_somebody_on_our_side", "ash_chalk_on_the_ice", "ash_the_same_door"], "asher_porch": ["ash_the_porch", "ash_three_doors", "ash_company_on_the_beach"]}

SPOTS = {
    "CHALK_SPOTS": [
        {"x": 118, "y": 128, "r": 3, "text": "It's a neat circle, with a candle stub at each corner. Asher puts his boot across it, twice, and the thing that was sitting beside it puts its head up and looks lost."},
        {"x": 126, "y": 136, "r": 3, "text": "This one's been done by somebody who was learning. It's been rubbed out and started again, and there's a small tidy note beside it that says WELL DONE. Asher rubs out the note as well."},
        {"x": 120, "y": 143, "r": 3, "text": "The last one's still warm, and the ice has gone soft underneath it. It takes him a while. \"There,\" he says. \"Nothing to it.\""}],
    "POOL_SPOTS": [{"x": 110, "y": 92, "r": 4, "text": "You ask the water. It's very clear and very quiet, and you can see your own face in it, and a few leaves going round."}],
    "ALTAR_SPOTS": [{"x": 46, "y": 122, "r": 4, "text": "The bowl's still in pieces, and somebody's put flowers on it. You ask, and the wind gets up a little, and then it drops."}],
    "CHAPEL_SPOTS": [{"x": 47, "y": 40, "r": 4, "text": "There are candles lit, and somebody's singing under their breath. It's warm in here. You ask, and an old soldier looks round at you, and he moves up along the bench to make some room, and that's all that happens."}],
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
    "ash_the_chains": dict(zone=DN, at=(100, 34), radius=4, level=37, waves=[["Burning Blade Reaver", "Burning Blade Summoner", "Burning Blade Reaver"], ["Burning Blade Summoner", "Blade-Bound Imp", "Blade-Bound Imp", "Burning Blade Reaver"], ["Karnuth the Eight-Chained"]], where="the gate of Thunder Axe Fortress",
                           intro="\"Good morning to you all!\" Asher shouts, from a long way off. \"We've come to see the big one!\"",
                           between=["\"That was very nice,\" says Asher. \"Is there any more?\"", "They've stopped trying to hold him. They've let go of all eight chains at once, and they're running."],
                           won="He goes down on his face with the chains all round him. Asher stands there with his hands on his hips, grinning like a boy."),
    "ash_the_same_one": dict(zone=SF, at=(88, 26), radius=4, level=53, waves=[["Felguard Sentry", "Border Felhound", "Felguard Sentry"], ["Karnuth, Who Doesn't Know You"]], where="the Fel Line",
                             intro="\"Excuse me,\" says Asher. He sounds as if he's asking the way. They don't let him finish.",
                             between=["He comes out between the trees, and there's the notch. Asher puts the hammer down. \"Karnuth,\" he says, \"it's only me.\" You can see him waiting for it, and it doesn't come."],
                             won="Asher sits down beside him on the grass, and he stays there until there's nothing left to sit beside."),
    "ash_the_light": dict(zone=WS, at=(122, 150), radius=4, level=60, waves=[["Darkwhisper Felguard", "Darkwhisper Felguard", "Darkwhisper Imp", "Darkwhisper Imp"], ["Darkwhisper Doomguard", "Darkwhisper Felguard", "Darkwhisper Imp"], ["Ostren Vale, Who Liked the Light"]], where="the mouth of Darkwhisper Gorge",
                          intro="There's a green light on the snow, and a man's sitting in front of it on a folding chair. \"Oh, you came back!\" he says to Asher. \"Do you want to see it?\"",
                          between=["\"They don't mean anything by it,\" says the man on the chair. \"They only come because it's open.\"", "He folds up the chair, and he leans it against a rock where it won't get broken. \"I do wish that you wouldn't,\" he says."],
                          won="He asks if he can see it one more time. Asher says no, quite gently, and he puts it out."),
    "ash_the_strand": dict(zone=DS, at=(14, 140), radius=4, level=60, waves=[["Coven Felguard", "Coven Felhound", "Coven Felguard"], ["Coven Doomguard", "Coven Infernal", "Coven Felguard"], ["Karnuth, Come Back Again"]], where="the water's edge on the Grey Strand",
                           intro="They're coming along the wet sand in a long line. Asher's looking over the tops of their heads, at the sun going down.",
                           between=["Asher says that it's a pretty color. He isn't talking to you.", "There's a notch in the left horn. Asher looks at it in the way that you'd look at a gate that you'd meant to mend."],
                           won="It's very quiet. The tide's already taking them. There isn't a mark on Asher, and he's gone back to looking at the sun."),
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
TOPICS = {"ash_in_case_you_meet_her": {
    "face": ("What happened to your face?", "I'd as soon not. No, you ought to know, in case you meet her.\n\nThere's a place down south where you can walk into years that aren't this one. I went into one that had gone wrong, because I thought that there might be somebody in it I could help. There was a woman sitting there, all by herself, and she told me that her name was Morrigan, as if I ought to stand up for it.\n\nI hit her with everything that I've got. She let me. She sat there and she let me, and when I'd worn myself out she did this with one fingernail, slowly, and she laughed. Then she patted me on the cheek and told me to run along.\n\nI don't use that kind of language, and I'll use it for her. She's a psycho bitch. I've been knocked down before, and I don't mind it. I won't be played with. Nobody gets to do that to me.\n\nI beg your pardon. That's cold, let me get you another."),
    "helping": ("What do you mean by helping?", "I mean killing, mostly. I've gotten good at it, and I won't tell you that I don't enjoy it. There's a minute in the middle of it when there's nothing in your head but the next one, and then the one after that, and it's the most peaceful that I ever get. I expect you know the minute I mean."),
    "folks": ("They aren't all demons up there.", "No, I know it. Some of them used to live there. There's one of them on the gate who told me about his brother. He'd a name for him and everything. The trouble is that they'll all be coming down the hill at the same speed. If you stop to sort out which is which then somebody behind you gets hurt, and I'd sooner it was them than you. So I don't look. If it's on the hill, then it's on the hill, and it all comes out the same at the bottom."),
}, "ash_the_bottom_of_the_hill": {
    "holding": ("What are you doing here, exactly?", "I'm standing here, mostly. That's the way out, behind me, and the only other thing that's behind me is the tents. If something comes down off that hill in the night then it's got to come by me, and so far nothing's managed it. There were eleven came on Sunday. The boys moved them, they're round the back. It lets everybody else get some sleep."),
    "climb": ("Will you come up with us?", "I thought about it. I thought about it a good deal. If I go up then there's nobody here, and you'd be up there wondering about it, and you'd be right to. You've got good people with you. You're better than you think you are, too. I'll do the bottom, and you do the top."),
    "after": ("What'll you do when it's over?", "I'll walk until I find the next one, I guess. I'm not ready to sit down yet. I do think about that porch, though. I'd have it facing west. When I've got it built I'll write and tell you where it is, and you can come and tell me that the coffee hasn't gotten any better."),
}}
DROPS = {"Dreadmist Cultist": ("ashq_water_skin", "Stolen Water Skin", "It's full, and it's got somebody's name burned into the strap.", 0.55, "qi_flask"),
         "Fel Imp": ("ashq_contract", "Bundle of Contracts", "They're all signed, and it's all very good handwriting except for the names.", 0.55, "qi_papers"),
         "Vilebranch Headhunter": ("ashq_good_rope", "Length of Good Rope", "It's ship's rope, and it's been looked after. One end's been cut and whipped by somebody who knew how.", 0.6, "qi_trophy_cord")}
FIRE = "assets/buildings/tm_bonfire_pit.png"
PORCH = "assets/buildings/tb_scaffold_small.png"

#: what he gives you when a meeting's over: he's picked it up on the road, and one of these will fit
def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "chains": (38, [("Ninth Chain", "waist", "of the Champion", _a("plate"), S), ("Egg-Timer Loop", "ring", "of the Tiger", None, A), ("Cup You Were Holding", "off_hand", "of the Prophet", None, H), ("Wraps for Lifting Boulders", "wrist", "of the Sorcerer", _a("cloth"), I)]),
    "notch": (54, [("Hood of the Second Look", "head", "of the Hunt", _a("leather"), A), ("Pencil Worn to a Stub", "ranged", "of the Sorcerer", _w("wand"), I), ("Notched-Horn Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Drawing Under a Stone", "off_hand", "of the Prophet", None, H)]),
    "light": (63, [("Chalk-Dusted Gloves", "hands", "of the Sorcerer", _a("cloth"), I), ("Folding Chair Leg", "main_hand", "of the Champion", _w("mace_1h"), S), ("The Color at the Edges", "neck", "of the Prophet", None, H), ("Boots From the Far Side of the Fire", "feet", "of the Tiger", _a("leather"), A)]),
    "strand": (66, [("Third-Step Greaves", "legs", "of the Champion", _a("plate"), S), ("Cloak From the Back of the Chair", "back", "of the Tiger", _a("cloth"), A), ("West-Facing Lantern", "off_hand", "of the Prophet", None, H), ("Hammer He Put Down", "two_hand", "of the Champion", _w("mace_2h"), S), ("Ring Left on the Rail", "ring", "of the Sorcerer", None, I)]),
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
    spots += [(ET, (s["x"], s["y"]), "the gate") for s in SPOTS["GATE_SPOTS"]] + [(NF, (s["x"], s["y"]), "the crater") for s in SPOTS["CRATER_SPOTS"]] + [(WS, (s["x"], s["y"]), "the chalk") for s in SPOTS["CHALK_SPOTS"]]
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
                                                              **{k: dict(f, at=list(f["at"]), objective=k, scales=True, rescale_kits=True, tune=TUNE[k], **({"stars": True} if k in CLIMBING else {})) for k, f in FIGHTS.items()}}))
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
            d["npcs"].append({"npc_id": c, "name": "Asher", "x": at[0], "y": at[1], **base, "greeting": GREET[c], "art_dir": f"assets/npcs/recruits/asher_{LOOKS[c]}", "sprite_scale": 1.05,
                              **({"appears_after": ["ash_in_case_you_meet_her"], "greeting_after_raid": {"fallen_bluff": "I saw the smoke change up there, and I knew. Sit down. No, sit down, you've earned it. It's the same coffee."}} if c == "asher_foot" else {})})
            d["npcs"].append({"npc_id": c + "_fire", "name": "Campfire", "x": fire[0], "y": fire[1], **base, "greeting": FIRES[c], "prop": PORCH if c == "asher_porch" else FIRE, "sprite_scale": 3.2 if c == "asher_porch" else 0.9, **({"prestige": 10} if c == "asher_porch" else {}), "hidden": True,
                              **({"appears_after": ["ash_in_case_you_meet_her"]} if c == "asher_foot" else {})})
    _merge(ROOT / "data/npcs/ambient_npcs.json", camps)
    import subprocess
    for args in (["vary_clones.py", "--write"], ["curve_pass.py"]):
        subprocess.run([sys.executable, str(ROOT / "tools" / args[0]), *args[1:]], check=True, stdout=subprocess.DEVNULL, cwd=ROOT)


#: how each fight's sized (tools/sim_asher.py --fights): he does a lot of the work, so there's a lot of it
CLIMBING = ("ash_the_chains", "ash_the_same_one", "ash_the_light", "ash_the_strand")
TUNE = {"ash_the_chains": {"health": 1.5, "damage": 1.3}, "ash_the_same_one": {"health": 2.0, "damage": 1.9}, "ash_the_light": {"health": 2.2, "damage": 2.2}, "ash_the_strand": {"health": 2.4, "damage": 2.4},
        "ash_dreadmist_den": {"health": 1.0, "damage": 1.1}, "ash_the_buyer": {"health": 1.6, "damage": 1.4}, "ash_the_road": {"health": 1.4, "damage": 1.4}, "ash_the_watch_post": {"health": 1.7, "damage": 1.4},
        "ash_the_altar": {"health": 1.8, "damage": 1.4}, "ash_the_crater": {"health": 2.2, "damage": 1.6}}
BOSS_TUNE = {"Karnuth the Eight-Chained": (3.0, 0.9), "Karnuth, Who Doesn't Know You": (3.4, 1.0), "Ostren Vale, Who Liked the Light": (4.0, 0.7), "Karnuth, Come Back Again": (3.4, 1.6), "Gorrakh, Who Was Promised": (2.0, 1.2), "Velkoris the Buyer": (4.4, 0.42), "Questioner Tull": (2.0, 0.62), "Captain Aldous Frey": (2.0, 0.62), "Zanjali, Who Holds the Bowl": (6.0, 0.7),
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
