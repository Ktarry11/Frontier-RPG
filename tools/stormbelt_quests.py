"""
The Stormbelt's quests (29-33): the Breakwater, Rodhaven, the Glass Fields and Strikeglass Hollow, the Press Yards and
the Flooded Adit, the Drowned Terraces, the Rod Forest, the Eyewall and the Eye. Read by tools/build_stormbelt_quests.py,
which holds them to every rule before anything is written. The brief is the project doc claude/caelora_24_48_brief.md;
the writing bar is the giver talking, first person, five or six sentences, a short accept beat that adds something,
and a turn-in that reacts and moves the story.

Kyle, 15 Dec 2026: "Endless thunderstorm", crystal mines run by Ascendancy press-gangs.

THE STORY
  INTO THE STORM (29). Stormwarden Hale Brennick meets whoever comes in off the span at the Breakwater, wet from the
    first step, and points them at Rodhaven's rods.
  RODHAVEN (29-30). The one roof in the Stormbelt the lightning respects. Rodmaster Elin Harrowgate keeps the rods,
    the Dry Bed keeps people fed, and everybody in town has lost someone to the press-gangs or the rain.
  THE GLASS FIELDS (30-31). Where the bolts land the sand turns to glass. Odette Lark picks it, Priya Raman wants to
    know why the bolts keep landing in the same places, and under the biggest crater the bolt that made it has woken
    up as the Fulgurite.
  THE PRESS YARDS (31-33). The Ascendancy's crystal mines, worked by people taken off the skiffs and out of Rodhaven.
    Hannelore Brisk got her husband's boots back. Kasimir Doyle got out through a flooded shaft, and Overseer Kalla
    Venn is still at the pump at the bottom of it.
  THE TERRACES (31-32). Ansel Drummond's family has farmed the terraces for nine generations, and the rain is drowning
    them out.
  THE ROD FOREST AND THE EYEWALL (32-33). Rodkeeper Ghorvald's people raised the towers to keep the storms off their
    islands. Something is pulling the storm down on purpose, and the rods are all that's stopping it.
  THE EYE (33). Calm, dry and humming. Watcher Lysa Corran has worked out that the engine under the Eye is what's
    making the storm, and the Ascendancy's guarding the door to it.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only. Earth only in speech.
Nobody here says who built the islands with whom: Ghorvald knows his towers, and the rest know the rain.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

SB = "stormbelt"
TOWN = "rodhaven"
GLASS = "strikeglass_hollow"
ADIT = "flooded_adit"

# ---- Rodhaven (the hub)
ELIN, TEODOR, KASIMIR, MARTA = "rh_rodmaster", "rh_gatewarden", "rh_runaway", "rh_innkeeper"
AMBROSE, HANNELORE, RHYS, WREN = "pt_rodhaven_cook", "rh_widow", "rh_trainer", "pt_rodhaven_herbs"
DORAN, PRIYA = "rh_skiffwright", "rh_earthborn"
# ---- out in the storm
BRENNICK, ODETTE, ANSEL, GIDEON = "sb_stormwarden", "sb_glass_picker", "sb_terrace_keeper", "sb_escaped_miner"
GHORVALD, LYSA = "sb_rodkeeper", "sb_eye_watcher"

HUB_GIVERS = {ELIN, TEODOR, KASIMIR, MARTA, AMBROSE, HANNELORE, RHYS, WREN, DORAN, PRIYA}
#: the Aetherians pay the Aetherians; the Kharad and the Earthborn pay nobody (the Kharad have no standing yet)
AETHERIAN_GIVERS = {ELIN, TEODOR, MARTA, AMBROSE, HANNELORE, RHYS, WREN, DORAN, BRENNICK, ODETTE, ANSEL, LYSA}


def k(target, n, zone=SB):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=SB, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Breakwater Eel": [("sbq_eel_fillet", "Breakwater Eel Fillet", "A long, grey fillet that still twitches when the "
                        "lightning's close. Ambrose swears it stops once it's in the pan.")],
    "Charged Boar": [("sbq_boar_haunch", "Charged Boar Haunch", "A heavy haunch with the bristles singed off. The meat "
                      "has a faint prickle to it that stays on the tongue for an hour.")],
    "Glassborn": [("sbq_clear_glass", "Clear Fulgurite", "A branching tube of glass the lightning fused out of the sand, "
                   "clear right through. It's warm to hold, and it hums very quietly.")],
    "Glass-Back Crawler": [("sbq_crawler_gland", "Crawler Venom Gland", "A small, hard sac from behind a crawler's "
                            "mandibles. Wren says it cleans a wound better than anything she can brew.")],
    "Pool Squall": [("sbq_charged_rainwater", "Flask of Charged Rainwater", "Rainwater from the heart of a squall, "
                     "sealed in a flask. The surface never quite settles, and it fizzes against the glass.")],
    "Rod Forest Thunderbird": [("sbq_thunder_feather", "Thunderbird Flight Feather", "A long, stiff feather that "
                                "crackles when it's stroked the wrong way. Skiffwrights lace them into the rudders.")],
}
STARTER_DROPS = {
    "Press Yard Overseer": [("sbq_press_roster", "The Press Roster", "A waxed page of names in a clerk's hand, each with "
                             "a shift and a tally beside it. Some of the names have been crossed out, and next to "
                             "those it just says boots returned.", 0.15)],
}
STARTER_IDS = {"sbq_press_roster": "sbx_the_press_roster"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=SB, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
ADIT_MOUTH = (37, 50)          # the Press Yards: the drowned shaft's mouth, where Kasimir came out
CABLE_ROOT = (162, 77)          # the Rod Forest: under the middle tower, where the old cables go into the rock


def build():
    out = []
    A = out.append

    # ============================================================================== INTO THE STORM (29)
    A(Q("sbx_gulls_on_the_breakwater", "Gulls on the Breakwater", BRENNICK, 29, 29, "Brennick's",
        "Everyone who comes in off the span walks along the Breakwater, and the Breakwater Gull has learned that most of "
        "them are too wet and too tired to fight back. They come out of the rain in a pack, hook at your eyes, and go "
        "for whatever you're carrying. A girl came through last week with her face cut to ribbons over a loaf of "
        "bread. I've got a post to keep and a lamp to keep lit, so I can't chase them myself. Clear them off the "
        "Breakwater so the next lot in arrive with their eyes.",
        [k("Breakwater Gull", 6)],
        "Keep your hood up and your back to the rocks, because they'll always come out of the rain at your face.",
        "The Breakwater's quiet, apart from the rain, which is never quiet.\n\nYou'll do nicely, I think. Most people who come "
        "in off that span want to know where the dry is, not how they can help. Stay a moment, and I'll write you "
        "a line for Rodhaven.",
        nxt="sbx_under_the_rods"))
    A(Q("sbx_under_the_rods", "Under the Rods", BRENNICK, 29, 29, "Brennick's",
        "Rodhaven is the town at the end of the Breakwater, behind the gate with the rods on it, and it's the only place "
        "in the Stormbelt you can sleep without the lightning finding you. Rodmaster Elin Harrowgate keeps the rods, and "
        "she keeps a tally of who comes in and what they can do. I write her a line for everyone who's worth a bed. "
        "Take her mine, and tell her the Breakwater's clear for once. She won't believe it, so you'll have to.",
        [deliver("sbq_stormwarden_line", "Take the stormwarden's line to Rodmaster Elin Harrowgate in Rodhaven")],
        "Walk under the rods, not between them, and don't touch the cables, whatever they look like.",
        "Hale's writing, and Hale doesn't write for just anybody.\n\nHe says you cleared the gulls off the "
        "Breakwater, which I've been asking someone to do for a year. You've got a bed at the Dry Bed, and you'll "
        "want it, because this storm doesn't stop, and nobody can stay out in it forever.",
        grant_items=carry("sbq_stormwarden_line", "The Stormwarden's Line", "A strip of oilcloth with three lines on it "
                          "in grease pencil, rolled tight and tied with wire."),
        turn_in_npc_id=ELIN))

    # ============================================================================== RODHAVEN (29-30)
    A(Q("sbx_rain_at_the_gate", "Rain at the Gate", TEODOR, 29, 30, "Teodor's",
        "I keep Rodhaven's gate, and lately the rain's been trying to come through it with everybody else. The "
        "Breakwater Squall is the storm with a shape to it, a knot of rain and wind that walks up the Breakwater and "
        "throws itself at the gate. The rods take its lightning, but they can't take its weight, and it's bent two of "
        "the gate's bars already. I'd rather not explain a bent gate to the rodmaster. Go out on the Breakwater and break "
        "them up before they reach me.",
        [k("Breakwater Squall", 6)],
        "Hit them while they're gathering themselves, because that's when there's the least wind in them.",
        "The gate's dry, or as dry as anything is out here, and the bars are where they're meant to be.\n\nIf you "
        "ever find your own name on an Ascendancy list, let me know. I've got a very bad memory for lists.",
        zone=TOWN))
    A(Q("sbx_eels_under_the_gate", "Eels Under the Gate", TEODOR, 29, 30, "Teodor's",
        "The canal runs out under Rodhaven's gate to the sea, and at high water the Breakwater Eel swims straight up "
        "it. They wait in the channel under the gatehouse, and when one of my guards puts a foot in the water, they "
        "shock him off it. I've had a guard fall in twice this week, and the second one nearly didn't come back out. "
        "The rods keep the lightning off us, but they can't do anything about eels. Go out on the Breakwater where "
        "they breed and thin them out.",
        [k("Breakwater Eel", 6)],
        "Keep your feet out of the water while you're doing it, or you'll be the third one I've had to fish out.",
        "Nobody fell in today, and the guard who nearly drowned has stopped shaking.\n\nAmbrose is going to "
        "complain that you've thinned out his supper. Ignore him, because he'll complain about anything.",
        zone=TOWN))
    A(Q("sbx_forty_ways_with_an_eel", "Forty Ways with an Eel", AMBROSE, 29, 30, "Ambrose's",
        "The canals bring the eels in with the rain, but the fat ones stay out on the Breakwater, where the waves throw "
        "the fish up onto the rocks. The Breakwater Eel bites, and it bites with a shock, so most of the town won't "
        "go near them. I've got a pot on the stove for the Dry Bed and nothing to put in it but rain-bread. Bring me "
        "eel fillets from the Breakwater. I'll cook them one of the two good ways, and you can have the first bowl.",
        [fetch("sbq_eel_fillet", 6)],
        "They'll twitch for a while after you take them. Don't drop them, and don't let them touch bare skin.",
        "Look at the size of those, and they're still twitching, which means they're fresh.\n\nThis is "
        "number seventeen of my forty ways, which is one of the good ones. Sit down, and don't tell Marta I gave you "
        "the first bowl before the paying guests.",
        zone=TOWN))
    A(Q("sbx_haunch_for_the_pot", "A Haunch for the Pot", AMBROSE, 30, 31, "Ambrose's",
        "Eel's fine for a week, and after that people start looking at me the way they look at the rain. The Charged "
        "Boar roots in the Glass Fields, eating whatever the lightning's cooked in the sand. Its meat's got a prickle "
        "to it, but it's meat, and nobody in Rodhaven's had any since the skiffs stopped bringing pork. Bring me "
        "haunches from the Glass Fields, south of the Breakwater. I'll roast them, and the whole town will eat on "
        "the same night for once.",
        [fetch("sbq_boar_haunch", 6)],
        "The bristles spark when they charge, so you'd better stand to one side and let them run past you.",
        "That's a roast for every table in the Dry Bed, and a few for the miners' widows on the East Bank.\n\nThe "
        "prickle goes away if you cook it long enough. I didn't cook it long enough the first time, and I couldn't "
        "feel my tongue for a day.",
        zone=TOWN))
    A(Q("sbx_harpies_on_the_lines", "Harpies on the Lines", MARTA, 31, 32, "Marta's",
        "I hang the Dry Bed's linen on the terraces to the north, because it's the only place the wind's strong enough "
        "to dry anything between showers. The Drowned-Feather Harpy has started nesting up there. They tear the sheets "
        "off the lines for their nests, and when Ansel's boy went up to get them back, they cut him so badly he's "
        "still in bed. A dry bed is all this inn has. Go up to the Drowned Terraces and drive the harpies off my "
        "lines.",
        [k("Drowned-Feather Harpy", 6)],
        "They shriek before they dive. When you hear it, duck, because there's nothing else to do.",
        "The lines are clear, and I've got sheets that are actually white again.\n\nAnsel's boy is going to be fine. "
        "He's asked to meet whoever cleared the terraces, and I said you'd come by when you can. Don't make a liar "
        "of me.",
        zone=TOWN))
    A(Q("sbx_supper_for_the_terraces", "Supper for the Terraces", MARTA, 31, 31, "Marta's",
        "The Drummonds are the last family on the terraces, and Ansel won't come down into town, however bad it gets. "
        "He's too proud to ask for food, and I'm too stubborn to let him starve, so every week I send a basket up. "
        "This week I haven't got anyone to carry it, because the harpies have frightened off the boys who usually go. "
        "It's eel pie, a loaf and a jar of plum preserve for the little ones. Take it up to Ansel Drummond on the "
        "Drowned Terraces.",
        [deliver("sbq_terrace_basket", "Take Marta's basket to Ansel Drummond on the Drowned Terraces")],
        "Tell him it's leftovers. He knows it isn't, but he'll take it if you say it is.",
        "That's Marta's basket. She knows I can't pay her for this.\n\nTell her the preserve is the first sweet thing the "
        "little ones have had since spring. I'll pay her back when the terraces dry out, and she can laugh at me for "
        "saying so.",
        grant_items=carry("sbq_terrace_basket", "Marta's Basket", "A covered basket wrapped in oilcloth, warm in the "
                          "middle. It smells of eel pie and plums."),
        zone=TOWN, turn_in_npc_id=ANSEL))
    A(Q("sbx_bread_for_the_spoil_heap", "Bread for the Spoil Heap", MARTA, 31, 31, "Marta's",
        "There's a man hiding in the spoil heaps at the edge of the Press Yards. He got out of the mines, and he's "
        "been waiting for the press-gang to move on so he can make a run for town. Kasimir heard about him from a "
        "skiff captain, and Kasimir hasn't slept since, because he knows exactly what it's like in there. I can't send "
        "a boy into the yards. Take this bundle to Gideon Marsh in the spoil heap, and tell him there's a bed waiting "
        "here.",
        [deliver("sbq_spoil_bundle", "Take Marta's bundle to Gideon Marsh in the Press Yards")],
        "Keep low and keep quiet, and if the press-gang sees you, they'll wonder why you're carrying bread.",
        "Bread, and it's dry. You don't know what that means, and I hope you never do.\n\nTell her I'll come once "
        "the gang moves its shift. If I don't, tell her I tried, and that I'm grateful anyway. Rodhaven's the "
        "first place in two years that's done anything for me.",
        grant_items=carry("sbq_spoil_bundle", "Marta's Bundle", "A tight bundle in waxed cloth with a loaf, a twist of "
                          "salt and a dry pair of socks inside."),
        zone=TOWN, turn_in_npc_id=GIDEON, requires_quests=["sbx_enforcers_in_the_yards"]))

    # ============================================================================== THE GLASS FIELDS (30-31)
    A(Q("sbx_crawlers_under_the_glass", "Crawlers Under the Glass", ODETTE, 30, 30, "Odette's",
        "I pick the glass the lightning makes out of the sand here, and it's the best living in the Stormbelt if you "
        "don't mind being struck at. The Glass-Back Crawler has started living under the glass, and it comes up "
        "through the crust when it feels my footsteps. One took a bite out of my boot yesterday, and the boot was "
        "my last good one. I can't pick glass if I can't walk on it. Clear the crawlers out of the Glass Fields.",
        [k("Glass-Back Crawler", 6)],
        "Listen for the crust cracking, because you'll hear them a moment before you see them.",
        "I walked from one end of the fields to the other this morning, and nothing bit me at all.\n\nI've "
        "already found three clear pieces. That's a month's rent in Aurelion, if I ever get there.",
        nxt="sbx_boars_in_the_glass"))
    A(Q("sbx_boars_in_the_glass", "Boars in the Glass", ODETTE, 30, 31, "Odette's",
        "The Charged Boar roots through the glass beds for whatever the lightning's cooked in the sand, and it "
        "smashes every good piece it treads on. They've learned that the freshest strikes have the most to eat, so "
        "they come running every time a bolt lands. That's exactly where the clear glass is. I've lost the best "
        "piece I ever saw to a boar's hoof. Thin them out on the Glass Fields, and I'll have something left to pick.",
        [k("Charged Boar", 6)],
        "They charge in a straight line and can't turn, so step aside and hit them as they pass.",
        "That's the best week I've had in the fields since the storm started.\n\nIf you're heading to Rodhaven, "
        "tell the engineer from your world that I've got some glass for her. She keeps asking about it, and she "
        "keeps not coming out in the rain to fetch it."))
    A(Q("sbx_where_the_bolts_land", "Where the Bolts Land", PRIYA, 30, 31, "Priya's",
        "In Chennai I worked on substations, and I know what a field looks like when something's pulling current "
        "through it. The lightning out here doesn't land at random. It lands in the same places in the Glass Fields "
        "again and again, and the glass in those places is clearer than anywhere else, as if it's been fused a hundred times. "
        "The Glassborn are the fused glass that's stood up and started walking. Bring me clear pieces off them, and "
        "I'll find out what's pulling the bolts down.",
        [fetch("sbq_clear_glass", 5)],
        "The glass will be warm and humming. That's normal, or at least it's normal here.",
        "Look at the branching in that. It's a Lichtenberg figure, frozen in glass, and it's pointing straight at "
        "the middle of the storm.\n\nWhatever is under the Eye, it isn't just attracting lightning. It's pulling it "
        "down, the way a ground pulls current, and the pull's strong enough to bend the bolts on the way.",
        zone=TOWN, requires_quests=["sbx_boars_in_the_glass"]))
    A(Q("sbx_the_crater", "The Crater", PRIYA, 31, 31, "Priya's",
        "Odette says there's a hole in the Glass Fields where the biggest bolt anyone's seen came down, and that the "
        "glass under it goes on for a long way. She went down once and came back out without a word, and she won't go "
        "down again. She says the bolt is still down there, and that it moves. The Fulgurite is what she calls it. Go down into "
        "Strikeglass Hollow and find it, and if it's what I think it is, stop it before it walks out.",
        [boss("The Fulgurite", GLASS)],
        "If it's made of charge, it'll want to discharge, so don't let it catch you standing near the others.",
        "A bolt that landed and didn't stop. I thought I'd seen everything a current can do.\n\nThe glass at the "
        "bottom of the crater is the clearest I've ever seen. It's all pointing toward the Eye, like every bolt in "
        "the storm is trying to get there.",
        zone=TOWN, elite=True, requires_quests=["sbx_where_the_bolts_land"]))

    # ============================================================================== THE PRESS YARDS (31-33)
    A(Q("sbx_enforcers_in_the_yards", "Enforcers in the Yards", HANNELORE, 31, 32, "Hannelore's",
        "My husband went down the Ascendancy's mine with a press-gang's hand on his collar, and they sent his boots "
        "back. The Press Yard Enforcer is the one with the hand on the collar. They walk the skiff landings and the "
        "canals at night, and anyone who's alone and doesn't look important goes into the yards. I can't bring him "
        "back, and I've stopped asking anyone to try. I'm asking you to go to the Press Yards and make the gang smaller.",
        [k("Press Yard Enforcer", 6)],
        "Their batons carry a shock, so take it on your shield and don't take it on your head.",
        "There are fewer of them on the canals tonight. People on the East Bank noticed, and somebody left a "
        "candle in my window.\n\nIt doesn't bring him back. I knew it wouldn't. It helps more than I thought it would.",
        zone=TOWN))
    A(Q("sbx_haulers", "The Haulers", HANNELORE, 31, 32, "Hannelore's",
        "Kasimir says the mines can only run as fast as the ore comes out, and the ore comes out on the Ascendancy's "
        "constructs. The Ore-Hauler Construct carries a full cart up the incline every few minutes, all day and all "
        "night, and the miners have to keep it full. If the haulers stop, the shifts stop, and if the shifts stop, "
        "people get to sleep. Go to the Press Yards and break the haulers. I'd like the men in there to have one night's "
        "rest.",
        [k("Ore-Hauler Construct", 6)],
        "Go for the joints in the arms, because the plate on the front is too thick for anything you're carrying.",
        "Kasimir heard the yard bell stop ringing for the shift change last night. It's never stopped before.\n\n"
        "One night of sleep for every man down there. I'll take that, and I'll thank you for it.",
        zone=TOWN, requires_quests=["sbx_enforcers_in_the_yards"]))
    A(Q("sbx_the_press_roster", "The Press Roster", "item:sbq_press_roster", 32, 32, "Hannelore's",
        "Shift roster, the yards, second incline. Workers on the list are to be kept to the shift and tallied on "
        "the hour. Workers who fail the tally twice are to be put on the flooded galleries. Workers lost in the flooded "
        "galleries are to be struck off, and their effects returned to their families as a courtesy of the "
        "Ascendancy. The fourth name crossed out on this page is Matthias Brisk, with a line beside it that says boots "
        "returned.",
        [deliver("sbq_press_roster", "Take the roster to Hannelore Brisk in Rodhaven")],
        "Hannelore Brisk on the East Bank is the one person in Rodhaven who'll want to read this.",
        "That's Matthias, his name in their hand, with a line through it.\n\nThe flooded galleries. He hated "
        "water, and he couldn't swim. They knew that, because it'd be on some other list. I'm going to keep this, "
        "and when the Ascendancy comes to Rodhaven, I'll read every crossed-out name on it to their faces.",
        turn_in_npc_id=HANNELORE))
    A(Q("sbx_overseers", "Overseers", KASIMIR, 31, 32, "Kasimir's",
        "I woke up on these islands two years ago, and by the end of the week I was down a mine with a tally next to "
        "my name. The Press Yard Overseer is the one who keeps the tally. They don't carry a baton, they carry a lash "
        "that's charged off the rods, and they decide who goes down to the flooded galleries. I've seen them do it "
        "with a nod. Go to the Press Yards, find the overseers, and make sure they don't nod at anyone else.",
        [k("Press Yard Overseer", 5)],
        "They'll stay behind the enforcers if they can, so go through the line to get at them.",
        "No more overseers on the yard floor. The shifts will be chaos for days, and I hope it's longer.\n\n"
        "I didn't think I'd ever be glad to hear that place mentioned. You've managed it, and I'd like you to know "
        "that.",
        zone=TOWN))
    A(Q("sbx_the_way_i_got_out", "The Way I Got Out", KASIMIR, 32, 32, "Kasimir's",
        "I got out through a flooded shaft on the west side of the Press Yards, with two others, and only I came up "
        "the other end. The Ascendancy call it the Flooded Adit. They say it's played out, and they put the miners who "
        "fail the tally on its galleries anyway. I've told everyone in Rodhaven where it is, and nobody believes me "
        "that people are still down there. Go and look at the shaft mouth on the west of the yards, and tell me if "
        "the pumps are running.",
        [explore(*ADIT_MOUTH, "Find the mouth of the Flooded Adit in the Press Yards", radius=3)],
        "You'll hear the pumps before you see the mouth. If they're running, somebody's keeping it dry for a reason.",
        "The pumps are running. Of course they are.\n\nThey don't pump a played-out mine. They pump one with "
        "people in it, people they've written off and still want the ore from. I'm going to have to ask you to go "
        "down there, and I'm sorry, because I know exactly what it's like.",
        zone=TOWN, requires_quests=["sbx_overseers"], nxt="sbx_the_pump"))
    A(Q("sbx_the_pump", "The Pump", KASIMIR, 33, 33, "Kasimir's",
        "Overseer Kalla Venn runs the Flooded Adit, and she's the one who signs the line that says the galleries are "
        "played out. She keeps the pumps at the bottom running, and when a shift fails the tally, she opens the sluice "
        "and lets the water have them. That's what happened to the two who came out with me. She's still down there "
        "at the pump, because she won't leave it to anybody else. Go down the Flooded Adit and stop her for good.",
        [boss("Overseer Kalla Venn", ADIT)],
        "She'll open the sluice when she's losing. Get off the floor if you can, and don't stay under the water.",
        "Venn's gone, and the pump's quiet. The galleries will drain out on their own now, slowly.\n\nA skiff "
        "came in this morning with eleven people off the adit's lower shifts, and every one of them asked who'd "
        "done it. I told them. You've got friends in Rodhaven now, whatever you do next.",
        zone=TOWN, elite=True))

    # ============================================================================== THE TERRACES (31-32)
    A(Q("sbx_eels_in_the_spillways", "Eels in the Spillways", ANSEL, 31, 31, "Ansel's",
        "My family's farmed these terraces for nine generations, and the rain's drowned every one of them in three "
        "years. The spillways used to carry the water off, and now they're full of the Terrace Eel. They nest in the "
        "channels, they block them with their bodies, and the water backs up over the beds. My daughter put her hand "
        "in a spillway to clear it, and the shock knocked her flat. Clear the eels out of the Drowned Terraces, and "
        "let the water run.",
        [k("Terrace Eel", 6)],
        "Stand on the walls, not in the channels, because the water carries the shock further than you'd think.",
        "I can hear the spillways running for the first time this year.\n\nThe bottom terrace might even dry out "
        "before planting. That's the first time I've said that out loud in a long while.",
        nxt="sbx_pool_squalls"))
    A(Q("sbx_pool_squalls", "Pool Squalls", ANSEL, 31, 32, "Ansel's",
        "Where the water stands too long on the terraces, the storm gets into it, and something gets up out of the "
        "pool. The Pool Squall is a downpour that's decided to stay, and every time one bursts, it floods the next "
        "terrace down. I've rebuilt the same wall four times this month. I'm out of stone, and I'm out of temper. Go "
        "across the Drowned Terraces and break them before they burst on their own.",
        [k("Pool Squall", 6)],
        "When the pool under them starts to rise, they're about to burst, so hit them before then or step back.",
        "The walls are standing, and the pools are just pools again.\n\nTell Marta the terraces will grow plums "
        "next year if the rain ever lets up. She'll laugh at me, and I'll have earned it."))
    A(Q("sbx_charged_rainwater", "Charged Rainwater", WREN, 31, 32, "Wren's",
        "Things grow in the wet up here that won't grow anywhere else, and the best of them only grow when they're "
        "watered from the storm itself. The Pool Squall on the Drowned Terraces holds rain that's been through the "
        "lightning, and it does something to a seedling that I can't explain and don't need to. I've got trays of "
        "stormroot that won't take in canal water. Bring me charged rainwater from the squalls on the terraces, and "
        "I'll have a crop by the next moon.",
        [fetch("sbq_charged_rainwater", 5)],
        "Seal the flask the moment you've filled it, because it'll go flat in a few minutes in the open.",
        "These are fizzing nicely. The stormroot will drink it tonight, and it'll be a hand high by morning.\n\n"
        "It's good for burns, and it's good for anyone who's been in the mines and can't stop shaking. I'll be "
        "using a lot of it, I think.",
        zone=TOWN))
    A(Q("sbx_crawler_glands", "Crawler Glands", WREN, 30, 31, "Wren's",
        "Every cut that comes in from the mines goes bad in a day, because there's nothing clean in the Stormbelt "
        "except the rain, and the rain isn't clean. The Glass-Back Crawler carries a gland behind its mandibles that "
        "kills whatever's festering in a wound, and it doesn't hurt more than the wound does. I learned that from a "
        "miner who'd learned it the hard way. Bring me glands from the crawlers in the Glass Fields.",
        [fetch("sbq_crawler_gland", 6)],
        "Cut the gland out whole. If it bursts, it'll burn your fingers, and then I'll have two patients.",
        "Those'll treat every cut on the East Bank for a month.\n\nIf you ever get cut down there, come straight "
        "to me, and don't let anyone stitch you without one of these on it first.",
        zone=TOWN))

    # ============================================================================== THE ROD FOREST (32)
    A(Q("sbx_the_rod_struck", "The Rod-Struck", GHORVALD, 32, 32, "Ghorvald's",
        "My people raised these towers to keep the storms off our islands, and they did for longer than anyone "
        "remembers. Now the old well under the Eye pulls the storm down instead, and every bolt that misses it lands "
        "on my towers. The Rod-Struck Elemental is a bolt that's landed and stayed. They walk between the towers and "
        "ground themselves on the cables, and every one of them cracks a little more of the old stone. Break them in "
        "the Rod Forest before they bring my towers down.",
        [k("Rod-Struck Elemental", 6)],
        "Don't fight one under a tower, because it'll pull the next bolt straight down on both of you.",
        "The towers held through the night, and not one of them cracked further.\n\nYou're small, but you hit "
        "like you mean it. My grandfathers would have liked you, and they didn't like anyone.",
        ))
    A(Q("sbx_sprites_on_the_cables", "Sprites on the Cables", ELIN, 32, 33, "Elin's",
        "Ghorvald's towers in the Rod Forest carry the lightning down old bronze cables into the rock, and while they "
        "carry, the bolts stay off my roofs. The Rod Sprite is a spark that's learned to eat. They leap from tower to "
        "tower along the cables, and they chew the bronze to get at the charge inside. A cable they've chewed through "
        "can't carry a bolt, and the bolt comes looking for a roof instead. Clear the sprites off the towers in the Rod "
        "Forest.",
        [k("Rod Sprite", 6)],
        "Wait for them to jump between towers, because they're slow in the air and quick everywhere else.",
        "The towers are carrying again. I counted the strikes on my rods this morning, and there were half as "
        "many.\n\nGhorvald won't thank you, because he doesn't thank anyone. He sent word that you can come back to "
        "his towers whenever you like, and from him that's a medal.",
        zone=TOWN, requires_quests=["sbx_the_rod_struck"]))
    A(Q("sbx_the_cable_roots", "The Cable Roots", PRIYA, 32, 32, "Priya's",
        "The rods on Rodhaven's roofs all run into the rock, and Elin knows where every one of them goes. What she "
        "doesn't know is where the old towers in the Rod Forest go, and neither do I. If I'm right, they don't just "
        "ground into the rock. They're connected to something, and it's the same thing that's pulling the bolts. Go "
        "to the Rod Forest and find where the oldest cables go down into the stone. Tell me which way they point.",
        [explore(*CABLE_ROOT, "Find where the old towers' cables go into the rock in the Rod Forest", radius=3)],
        "The Kharad rodkeeper won't like you poking at his cables. Ask him nicely, and don't touch anything.",
        "Toward the Eye. All of them, every cable, bending the same way under the stone.\n\nThe towers weren't "
        "built to keep the storm off. They were built to carry it to whatever is under the Eye. Somebody's turned "
        "that thing round, and now it's pulling the storm in instead of drawing it off.",
        zone=TOWN, requires_quests=["sbx_the_crater"]))
    A(Q("sbx_birds_on_the_rods", "Birds on the Rods", ELIN, 32, 32, "Elin's",
        "Every rod on every roof in Rodhaven runs into the rock, and I check each one of them every morning. The Rod "
        "Forest Thunderbird has started roosting on the towers to the north-east, and when it flies it drags a bolt "
        "behind it. Twice this month one's come down over town with the lightning on its tail, and the bolt went "
        "into a roof instead of a rod. Nobody was killed, but that was luck. Go to the Rod Forest and bring the birds "
        "down before my luck runs out.",
        [k("Rod Forest Thunderbird", 6)],
        "When the feathers start to crackle, it's about to dive, so get under something that isn't a rod.",
        "No birds over the town this week, and every bolt went down a rod where it belonged.\n\nTen years without "
        "anybody killed by the lightning. I'd like to make it eleven, and you've helped.",
        zone=TOWN))
    A(Q("sbx_feathers_for_the_rudders", "Feathers for the Rudders", DORAN, 32, 32, "Doran's",
        "The skiffs launch off the spillway with the falls and climb out of the storm before the lightning finds them, "
        "mostly. A Rod Forest Thunderbird feather laced into a rudder takes the charge off the skiff and throws it "
        "back into the air, and the bolt goes round you instead of through you. I've got three skiffs on the slip "
        "without them, and three crews waiting. Bring me flight feathers from the thunderbirds in the Rod Forest.",
        [fetch("sbq_thunder_feather", 6)],
        "Only the long flight feathers will do. The little ones crackle, but they don't carry.",
        "That's three rudders laced, and three crews who'll come home tonight.\n\nIf you ever need a skiff out of "
        "here in a hurry, you've got one. I don't say that to many.",
        zone=TOWN))

    # ============================================================================== THE EYEWALL (32-33)
    A(Q("sbx_harpies_over_the_eyewall", "Harpies over the Eyewall", DORAN, 32, 33, "Doran's",
        "The fastest way out of the Stormbelt is straight up from the Eyewall, where the storm's so bad the lightning "
        "can't pick a target. The Eyewall Harpy rides the gusts up there, and it's learned to wait for skiffs. They tear "
        "the sail, the skiff drops, and the harpies take whatever falls out. I lost a skiff and two crew to them last "
        "month. Go to the Eyewall and clear the sky above it.",
        [k("Eyewall Harpy", 6)],
        "They ride the wind, so fight with it at your back, and they'll have to come at you the hard way.",
        "The skiffs went up through the Eyewall this morning without a scratch on the sails.\n\nI'll name the next "
        "skiff off the slip after you, if you like. It's unlucky, but I'm not superstitious.",
        zone=TOWN))
    A(Q("sbx_rocs_of_the_eyewall", "Rocs of the Eyewall", RHYS, 32, 33, "Rhys's",
        "I flew escort for the skiffs before the storm closed in, and the Eyewall Roc is the reason I stopped. They're "
        "big enough to take a skiff in their claws and patient enough to follow one for an hour. They nest in the "
        "worst of the storm, on the south side of the Eye, where nothing else can fly. I've taught every fighter in "
        "Rodhaven to stay away from them. You're not from Rodhaven, so go to the Eyewall and bring them down.",
        [k("Eyewall Roc", 5)],
        "When it spreads its wings, it's going to buffet you flat, so brace yourself or get behind something.",
        "The rocs are down, and nobody got fed to the birds.\n\nI'll stop telling my students to stay away from the "
        "Eyewall. I'll tell them to watch you instead, if you'll let them.",
        zone=TOWN))
    A(Q("sbx_gale_furies", "Gale Furies", RHYS, 32, 33, "Rhys's",
        "The wind round the Eye never stops, and in the worst of it the storm has started to stand up and fight. The "
        "Gale Fury is a gust with a temper, and it knocks anybody walking the Eyewall clean off the island. Two of my "
        "students went out to the Eyewall to prove they could, and only one came back. I'd like no more of them to "
        "try. Go to the Eyewall and put the furies down.",
        [k("Gale Fury", 6)],
        "Keep your feet wide and your weight low. They're trying to knock you off balance, and after that they'll try to knock you off the edge.",
        "The Eyewall's only a hurricane again, and nobody's being thrown off it.\n\nThe student who came back "
        "wants to know how you did it. I told him you didn't fall off, which is most of the trick.",
        zone=TOWN))

    # ============================================================================== THE EYE (33)
    A(Q("sbx_sentinels_of_the_eye", "Sentinels of the Eye", LYSA, 33, 33, "Lysa's",
        "In here it's quiet and the sun's out, and I hate it, because the quiet is the engine drawing everything in. "
        "The Ascendancy's guarding the middle of the Eye, and I want to know what they're guarding. The Eye Sentinel "
        "stands in a ring round the hole in the middle, and nobody walks past them who isn't wearing their colours. I've "
        "watched them change the guard every hour for a month. Break the ring, and let me get close enough to see.",
        [k("Eye Sentinel", 6)],
        "They'll hold their ground and wait for you to come to them, so make them come to you instead.",
        "The ring's broken, and I walked right up to the edge of the hole.\n\nThere's a stair going down, and "
        "the humming's coming up it. Whatever's at the bottom of that stair is what's making the storm.",
        ))
    A(Q("sbx_storm_callers", "Storm-Callers", PRIYA, 33, 33, "Priya's",
        "Lysa's sent word from the Eye that the Ascendancy have people standing in the calm with their staves up, and "
        "every time they call, the clouds turn and come in toward the middle. That's what a current does when "
        "something gives it a path to ground. The Storm-Caller of the Eye is the path, or part of it, and the engine "
        "under the Eye is the ground. If I'm right, taking the callers away should slow the storm down. Go to the Eye, "
        "put the storm-callers down, and I'll watch the clouds from here.",
        [k("Storm-Caller of the Eye", 5)],
        "When they raise their staves, they're about to call a bolt on you, so break their stance before they finish.",
        "The clouds slowed. Only a little, and only for an hour, but I watched them slow.\n\nThat's enough to prove "
        "it. The storm isn't weather. It's being pulled, and the pull comes from whatever's at the bottom of Lysa's "
        "stair.",
        zone=TOWN, requires_quests=["sbx_sentinels_of_the_eye"]))
    A(Q("sbx_where_the_storm_comes_from", "Where the Storm Comes From", ELIN, 33, 33, "Elin's",
        "Priya says the cables all bend toward the Eye, Ghorvald says the old well under it pulls the storm down, and "
        "the watcher in the Eye has sent word that there's a stair. I've kept Rodhaven alive for ten years by sending "
        "the lightning somewhere else, and I can't do it forever. If the storm's being pulled, somebody can stop "
        "whatever's pulling it. Take my word to Watcher Lysa Corran in the Eye, and tell her Rodhaven is behind "
        "whoever goes down.",
        [deliver("sbq_rodmasters_word", "Take the rodmaster's word to Watcher Lysa Corran in the Eye")],
        "Tell her I'd go myself if the rods could spare me. They can't, and she knows it.",
        "Elin's word, in her own hand, and she's put the town's seal on it.\n\nThen it's decided. The stair goes "
        "down to a place the Kharad called the Thunderwell, and the Ascendancy has it running. When you're ready, "
        "the door's in the middle of the Eye. Take a group, because you'll need one.",
        grant_items=carry("sbq_rodmasters_word", "The Rodmaster's Word", "A short letter on oilcloth in Elin "
                          "Harrowgate's hand, sealed with a twist of copper wire and Rodhaven's mark."),
        zone=TOWN, turn_in_npc_id=LYSA,
        requires_quests=["sbx_the_cable_roots", "sbx_storm_callers"]))
    A(Q("sbx_west_to_the_wall", "West to the Wall", TEODOR, 34, 34, "Teodor's",
        "There's a road off the Stormbelt's outer arm that runs west to the Veyrward March, where Aurelion's wall faces "
        "the Veyr across the open sky. The garrison there sends a cart this way once a month for rope and copper, and "
        "this month the cart didn't come. Their road warden, Ilse Marrow, wrote to ask whether we'd seen it. We "
        "haven't, and I'd like to tell her so in person, but I've a gate to keep. Take her my answer, and see the "
        "wall for yourself while you're there.",
        [deliver("sbq_gate_answer", "Take Teodor's answer to Road Warden Ilse Marrow on the Veyrward March")],
        "Go west off the outer arm and keep going. You'll know the March by the smoke over the wall.",
        "No cart through Rodhaven either? Then the war-birds got it, same as the last two.\n\nThank Teodor for "
        "me. You've come at a bad time for the March, and a good time for anyone who can fight. Welcome to the "
        "wall.",
        grant_items=carry("sbq_gate_answer", "Teodor's Answer", "A short note in the gatewarden's hand, folded into "
                          "oilcloth against the rain."),
        zone=TOWN, turn_in_npc_id="vm_road_warden", requires_quests=["sbx_where_the_storm_comes_from"]))
    return out
