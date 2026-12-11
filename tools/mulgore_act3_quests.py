"""
Mulgore, Act 3: the Spawning Ground (19 beats, 24 quests: each choice is two quests that exclude each other, and each
choice has a quest that only one side opens). Level 60. Read by tools/build_mulgore_act3_quests.py, which holds them to
Acts 1 and 2's rules before anything is written. The plan Kyle signed off is docs/mulgore_act3_plan.md ("this is good,
yes", 5 Dec 2026); the dialogue topics are in world/quest_dialogue_mulgore_act3.py.

THE STORY
  THE MARCH IN (1-5). The army comes up onto Red Cloud Mesa behind the Unbroken Horn and takes the ridge over Camp
    Narache. Hakan scouts the camp, Sasha reads the pits, Bertrand burns the Penitents, Danny writes page four.
  THE ENGINE (6-8). Ottavin builds the crossing on the Engine Ledge out of Stitched plate, and Grenna holds the ledge
    while the first span goes in.
  THE CAVE (9-12). Keiko's dream of footprints leads to the survivors' cave. Ruth takes the register. Dev shows you the
    edge of the world. Merrit wants to know why they come back as themselves, and doesn't find out. JOEL, THE FIRST
    CHOICE: take him (mq3_take_joel) or leave him (mq3_leave_joel). If you took him, he has a joke about Rizzik later
    (mq3_joel_at_the_pyres).
  THE PITS (13-16). Sylvorin's seed won't take, Caelith's crystals wake the Great Pit, and Grenna kills the Midwife of
    Hooks in it. USE IT OR SEAL IT, THE SECOND CHOICE: Caelith's anchor (mq3_use_it) or Sasha's seal (mq3_seal_it).
    Sealing it gives Sasha one good evening (mq3_sashas_good_day).
  THE UNBROKEN HORN (17-18). A Hookwright wearing a tauren's horn, and the longhouse Torvah won't go into.
  THE CROSSING (19). Across: the engine's done, and the army crosses the gorge. Into Act 4.

THE CANNIBALISM IS STRONGLY SUGGESTED AND NEVER SAID (Kyle, 5 Dec 2026). Nobody names it, nothing describes gore. It's
in the details: a pot that's always full with no animals anywhere near, a register in two columns, a nurse who dresses
bite-shaped wounds and knows which part comes back first, a deacon who thanks the meal by name, and a boy who says he
isn't hungry. A player who catches it should feel sick; one who doesn't should still feel something's very wrong.
THE WISH EMBARGO: the five talk about what happened to them, never why it happens. Merrit doesn't find out.

DEATHS ARE FIXED (docs/mulgore_brief.md): Hakan, Bertrand, Sasha, Danny and Ottavin die taking Bloodhoof in Act 4,
whichever way the choices went. Act 3 gives them light flags, and nothing more.

GUARDS (Kyle's): leaders say "your planet", never Earth; the Earthborn say Earth freely. The Horn's ceiling holds:
Torvah's quests never say what the fourth attempt found. What's in the gorge is never named. VOICE: Act 1's rules, and
no narrator tics anywhere (ways of working, 5 Dec 2026).
"""
from tools.mulgore_quests import (Q, k, explore, story, dialogue, fight, kill, fetch, carry, boss,  # noqa: F401
                                  TOWN, SASHA)

NA = "narache"                    # zone_key("Narache")
CAVE = "survivors_cave"           # zone_key("The Survivors' Cave")

# ---- Eclipsed Taurajo
THRALL, HAKAN, OTTAVIN, BERTRAND, DANNY = "et_thrall", "et_hakan", "et_ottavin", "et_bertrand", "et_danny"
GRENNA, MERRIT, CAELITH, KEIKO, SYLVORIN, TORVAH = (
    "et_grenna", "et_merrit", "et_caelith", "et_keiko", "et_sylvorin", "et_torvah")
JOEL_AT_CAMP = "et_joel"          # at the pyres with Bertrand, if you took him
# ---- the cave
RUTH, DEV, JOEL = "na_ruth", "na_dev", "na_joel"

HUB_GIVERS = {THRALL, HAKAN, OTTAVIN, BERTRAND, DANNY, GRENNA, MERRIT, CAELITH, KEIKO, SYLVORIN, TORVAH, JOEL_AT_CAMP}
#: an ally pays their leader's faction; Torvah pays the Unbroken Horn; the survivors are Earthborn, and pay the Wakened,
#: except Joel, who goes with the Pale Flame
FACTIONS = {
    THRALL: "orgrimmar", GRENNA: "orgrimmar", HAKAN: "thunder_bluff", OTTAVIN: "aetherians",
    BERTRAND: "argent_dawn", DANNY: "pale_flame", MERRIT: "the_forsaken", CAELITH: "sunreach_conclave",
    KEIKO: "the_wakened", SYLVORIN: "emerald_reclamation", TORVAH: "unbroken_horn", SASHA: "the_liquidators",
    RUTH: "the_wakened", DEV: "the_wakened", JOEL: "pale_flame", JOEL_AT_CAMP: "pale_flame",
}
CAPSTONES = {}

#: Act 3 opens once the council has sent the army south
AFTER_ACT2 = ["mq2_the_road_south"]
FIRST = ["mq3_the_horn_goes_first"]

# ------------------------------------------------------------------------------ places (walkable, checked)
RISE = (118, 112)                 # the rise on the march road where Camp Narache comes into view
LONGHOUSES = (78, 104)            # the burnt longhouses on the camp's west side
PRACTICE = (108, 121)             # the practice ground, south-east of the well
OLD_WELL = (104, 101)             # the Old Well in the middle of the camp (the landmark stands at 105,96)
GREAT_PIT = (150, 92)             # the Great Pit's floor, down its ramp from the west
SMALL_PIT = (132, 141)            # the southern pit's floor, under the march road
LEDGE_YARD = (100, 40)            # Ottavin's yard behind the engine
LEDGE_END = (101, 28)             # as far out on the Engine Ledge as you can walk
CAVE_MOUTH = (66, 160)            # the cave's mouth on the Southern Shelf
HEARTH = (45, 48)                 # inside the cave, at the fire
EDGE_END = (84, 6)                # the far end of Dev's tunnel
LONGHOUSE_DOOR = (84, 99)         # the chained door of Torvah's longhouse (the landmark stands at 84,88)
PYRES = (16, 46)                  # Eclipsed Taurajo's pyres inside the west gate

#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Stitched Brute": [
        ("mq3_stitched_plate", "Stitched Plate", "A plate of something harder than bone, sewn into a Stitched with "
         "iron wire. It's still warm on the inside face."),
        ("mq3_stitched_heart", "Stitched Heart", "One of the hearts out of a Stitched, and there's always more than "
         "one. It doesn't beat, and it hasn't started to spoil.", 0.4)],
    "Stitched Pair": [
        ("mq3_stitched_plate", "Stitched Plate", "A plate of something harder than bone, sewn into a Stitched with "
         "iron wire. It's still warm on the inside face."),
        ("mq3_stitched_heart", "Stitched Heart", "One of the hearts out of a Stitched, and there's always more than "
         "one. It doesn't beat, and it hasn't started to spoil.", 0.4)],
    "Pitborn Crawler": [("mq3_pit_bloom", "Pit Bloom", "A pale flower that grew out of a crawler's back instead of "
                         "Sylvorin's seed. It turns toward the nearest warm thing.")],
    "The Horned Hookwright": [("mq3_tauren_horn", "A Tauren's Horn", "A single tauren horn, old and long, hung with "
                               "a hook through the root. Somebody carved a line of small marks round its base, years "
                               "ago.", 1.0)],
}
STARTER_DROPS = {}
STARTER_IDS = {}

#: scripted fights (world/quest_fights.py), written to data/quests/quest_fights.json by the builder (sized with
#: tools/sim_endgame like Acts 1 and 2: an item level 66 party wins about four in five at under two deaths)
FIGHTS = {
    "mq3_hold_the_ledge": {
        "zone": "Narache", "at": list(LEDGE_YARD), "radius": 3, "level": 61,
        "waves": [["Stitched Brute", "Seam Hound"],
                  ["Stitched Pair", "Seam Hound"],
                  ["Patchwork Kodo", "Stitched Brute"]],
        "intro": "Ottavin's crew lower the first span out over the gorge, and the Stitched come up the ledge toward the "
                 "noise.",
        "between": ["The first of them go down, and the crew cheer and get back to the winch. More are already coming "
                    "up the ledge.",
                    "A Patchwork Kodo comes up the ledge at a run, with a Stitched Brute right behind it."],
        "won": "The last of them falls at the engine's foot, and the first span locks into place over the gorge.",
        "objective": "mq3_hold_the_ledge", "where": "Ottavin's yard on the Engine Ledge",
    },
    "mq3_the_rifts_tap": {
        "zone": "Narache", "at": [139, 91], "radius": 3, "level": 61,
        "waves": [["Pitborn Wretch", "Pitborn Crawler"],
                  ["Unfinished Hulk", "Pitborn Crawler"]],
        "intro": "Caelith's crystals light up along the Great Pit's lip, and the pit answers. Things start climbing "
                 "out of it toward the light.",
        "between": ["The crystals flare again, brighter, and something bigger drags itself up the ramp."],
        "won": "The pit goes quiet, and Caelith's crystals have drunk everything it gave off.",
        "objective": "mq3_the_rifts_tap", "where": "the Great Pit's lip, by Caelith's crystals",
    },
    "mq3_the_midwife_of_hooks": {
        "zone": "Narache", "at": list(GREAT_PIT), "radius": 3, "level": 62,
        "waves": [["Pitborn Wretch", "Pitborn Crawler"],
                  ["The Midwife of Hooks"]],
        "intro": "The floor of the Great Pit is warm and soft underfoot, and the newest of the pit-born turn round "
                 "to look at you.",
        "between": ["The Midwife of Hooks comes up through the floor of the pit with her hooks already out, and the "
                    "pit-born crawl away from her."],
        "won": "The Midwife of Hooks falls in her own pit, and for the first time since the eclipse nothing new climbs "
               "out of it.",
        "objective": "mq3_the_midwife_of_hooks", "where": "the floor of the Great Pit",
    },
}

#: Across (world/cutscenes.py, shots "mulgore_across"): played the first time you walk out to the end of the Engine
#: Ledge while the quest's open
ACROSS_CUTSCENE = "mulgore_across"
ACROSS_TILES = [(LEDGE_END[0] + dx, LEDGE_END[1] + dy) for dx in (-2, -1, 0, 1, 2) for dy in (-1, 0, 1)]


def build():
    out = []
    A = out.append

    # ============================================================================== THE MARCH IN
    A(Q("mq3_the_horn_goes_first", "The Horn Goes First", TORVAH,
        "The council's sent the army up onto the mesa, and the Horn walks in first, because I asked. Camp Narache is "
        "over the next rise, where the young braves used to come for their first hunt, and the demons have kept the "
        "tauren who died there. They stand on the rise like sentries now, and the scouts call them Penitent Braves. "
        "The army can't come up the road until they're gone. Walk up the march road with me, and clear the Penitents "
        "off the rise so the army can see where it's going.",
        [explore(RISE, "Reach the rise over Camp Narache", zone=NA), k("Penitent Brave", 6, zone=NA)],
        "Don't look away from the Penitents because they were tauren once. They're not anymore, and they'll use the "
        "second you give them.",
        "The army's coming up behind you now, and they can see the camp from the rise.\n\nYou don't go up without "
        "somewhere to come back to. Don't ask me how I know it. Just remember it when the others start talking about "
        "the bluffs, because they will.",
        nxt="mq3_the_horned_hookwright", requires_quests=AFTER_ACT2))
    A(Q("mq3_what_the_mesa_holds", "What the Mesa Holds", HAKAN,
        "When I was a calf, the elders told us about Camp Narache every night until we were old enough to be sent "
        "there. It's where the young braves learned the spear and the hunt, and every one of them drank from the Old "
        "Well before they went home grown. Elder Longtread trained there, and so did his father. The council needs to "
        "know what's still standing before we put an army in it, and I'd like to know for myself. Walk the burnt "
        "longhouses, the practice ground and the well, and tell me what the eclipse has done to it.",
        [explore(LONGHOUSES, "Walk the burnt longhouses", zone=NA),
         explore(PRACTICE, "Walk the practice ground", zone=NA),
         explore(OLD_WELL, "Look down the Old Well", zone=NA)],
        "If anything answers when you look down the well, keep walking. Longtread says it used to sing back, and it "
        "hasn't for years.",
        "So the longhouses are burnt and the practice ground's full of hooks.\n\nI'd hoped the well would at least be "
        "clean, and it sounds like it isn't. Something down there answered you, and I'll tell Longtread myself, because "
        "it should come from a tauren. When this is over I'm going to drink from that well myself, the way my sister "
        "and I did, whatever it takes to clean it.",
        requires_quests=FIRST))
    A(Q("mq3_readings_in_the_dark", "Readings in the Dark", SASHA,
        "Chief Bondar's had me reading the chasm for two months, and I'd got used to how it behaves. Then the army "
        "went up onto the mesa, and every needle I own swung south toward Narache and stayed there. The Spawning Pits "
        "are pulling harder than the chasm does, and that shouldn't be possible. I've got two instruments left that "
        "work, and I need them set on the floor of two pits, the big one and one of the small ones. In Kharkiv we "
        "measured things before we believed them, and I'd like to keep doing that, even here.",
        [explore(GREAT_PIT, "Set an instrument on the Great Pit's floor", zone=NA),
         explore(SMALL_PIT, "Set an instrument in the southern pit", zone=NA)],
        "They walk down by the ramps. Don't try climbing down the sides, because the sides are softer than they look.",
        "Both needles are pinned past the last mark, and they're still climbing.\n\nThese pits aren't holes in the "
        "ground. Something on the far side is breathing through them, and the numbers say it's getting stronger. I'll "
        "write it up for Bondar tonight. She'll want it sealed, and so do I, and Magister Duskwane is going to hate the "
        "pair of us.",
        requires_quests=FIRST))
    A(Q("mq3_those_who_wont_lie_down", "Those Who Won't Lie Down", BERTRAND,
        "The demons have kept the tauren who died at Narache, and they keep them the way a farmer keeps dogs, on "
        "leashes and chains, with Kennel-Keepers to whip them on. Commander Eligor asked me to see they get the rites "
        "they never had, and I've been praying over it since we came up the road. A prayer won't do it on its own, and "
        "I'm sorry to ask you for the rest. Put down the Leashed Penitents in the camp, and the Kennel-Keepers who hold "
        "their chains. When it's done, I'll walk through the camp and say the words over every one of them.",
        [k("Leashed Penitent", 6, zone=NA), k("Kennel-Keeper", 3, zone=NA)],
        "The keepers slip the leashes the moment they see you coming, so it's best to deal with the keepers first.",
        "Then they're free of the leash, and I'll go up tonight with the oil and the book.\n\nDanny's asked to come "
        "with me, and I've said yes. He says it helps him to do something for the dead instead of just being afraid "
        "of them. It helps me too, if I'm honest, though I'd never say so in front of the Commander.",
        requires_quests=FIRST))
    A(Q("mq3_letter_page_four", "Letter, Page Four", DANNY,
        "Remember the letter to my mom? It's up to page four now, and page four's the hard one, because it's about "
        "Narache. I can't tell her what's up here, she'd never sleep again. So I keep writing about you and Brother "
        "Bertrand and the funny things the grunts say, and then I cross it all out because it sounds like I'm hiding "
        "something. Will you sit with me while I try again? It'd come out better, I think, if I was talking to "
        "somebody instead of the paper.",
        [dialogue("page_four", "the_kids", "if_she_never_reads_it")],
        "I've got the ink and a dry rock to sit on. You don't have to say anything clever, just let me talk.",
        "That's page four done, and it doesn't sound like I'm hiding anything anymore.\n\nI'm folding it in with the "
        "rest. Rory says the Order sends letters home with anyone who gets close to a portal, so maybe when the Grand "
        "Magister's door opens, it'll go through. Either way it's written now, and she'd want it written.",
        requires_quests=FIRST))

    # ============================================================================== THE ENGINE
    A(Q("mq3_steel_for_the_ledge", "Steel for the Ledge", OTTAVIN,
        "The gorge is narrowest at the ledge north of the camp, and narrowest is still a hundred and forty paces of "
        "nothing. The engine can carry a span that far if the span's light enough and strong enough, and nothing we "
        "brought is both. The Stitched round the ledge are sewn together with plates harder than kodo bone and lighter "
        "than steel, and I've no idea where they came from, and I don't care. Bring me their plates, as many as you can "
        "carry. Lord Aldren has promised the council a crossing, and he promised it in my name.",
        [fetch("mq3_stitched_plate", 8)],
        "Cut round the wire, not through it. The plates crack if you pry them, and a cracked one's no use to me.",
        "These will do, better than I hoped.\n\nThe first span will be framed by tomorrow night if the crew don't "
        "sleep, and they won't, because I won't. Grenna's already asking when she can stand on it. She'll be the "
        "second, after me, and she's not happy about that.",
        nxt="mq3_hold_the_ledge", requires_quests=FIRST))
    A(Q("mq3_hold_the_ledge", "Hold the Ledge", GRENNA,
        "Ottavin's ready to swing the first span out over the gorge, and that winch makes more noise than a war drum. "
        "Every Stitched on the ledge is going to come to see what it is. The crew can't fight and lower a span at the "
        "same time, and if they let go of those ropes, we lose the span and probably the crew. You and I stand in front "
        "of the engine until that span locks in. Walk up to Ottavin's yard behind the engine when you're ready.",
        [fight("mq3_hold_the_ledge", "Hold the Engine Ledge while the first span goes in")],
        "They'll come in threes and fours. Don't chase them down the ledge, just keep them off the crew.",
        "The span's in, and it held when Ottavin jumped on it, which he did, the idiot.\n\nThat's a third of the way "
        "across. He wants to sit down with you before he starts the second, and I'd let him. He won't say it, but "
        "he's been scared for days.",
        requires_quests=["mq3_steel_for_the_ledge"]))
    A(Q("mq3_sit_with_ottavin", "Sit with Ottavin", OTTAVIN,
        "Grenna says I should talk to someone, and since you were on the ledge too, it's going to be you. We're a third "
        "of the way across a gorge my people would never have tried to cross on foot. Where I come from, nobody builds "
        "down here, on the ground, and certainly not over a hole like that one. My hands won't stop shaking unless "
        "they've got something in them. Sit here and ask me whatever you like, and I'll answer while I work.",
        [dialogue("the_engine", "hakan", "the_ground")],
        "Pass me that spanner when I ask for it. It's the only one we've got that fits the bolts.",
        "My hands have stopped, thank you.\n\nI'll start the second span at first light. When this engine's done, it "
        "carries the army over in a day, and then I'd like a very long sleep somewhere that isn't ground. Hakan says "
        "he'll show me Bloodhoof when we get there, so I'll have to stay awake for that.",
        requires_quests=["mq3_hold_the_ledge"]))

    # ============================================================================== THE CAVE
    A(Q("mq3_footprints_in_the_south", "Footprints in the South", KEIKO,
        "For three nights I've dreamt the same thing, and on Earth I'd have called it nerves. Here my dreams have "
        "been right every time. There are human footprints in the mountains south of the mesa, bare feet, going in and "
        "out of a cave, and they're fresh. Nobody from this army has been down there. Follow them for me, would you? "
        "If somebody's been alive out here all this time, Ingrid needs to know, and so do I.",
        [explore(CAVE_MOUTH, "Follow the footprints to the cave on the Southern Shelf", zone=NA),
         explore(HEARTH, "Go in to the fire", zone=CAVE)],
        "In the dream they always stop at the cave mouth and go round in circles. I don't know what that means.",
        "Oh, there you are. We've been expecting you for three years.\n\nCome in and get warm by the fire. I'm Ruth, "
        "and I keep the register, so you'll have to give me your name before you do anything else. The others will "
        "want to meet you. Mind the pot, it's hot.",
        turn_in_npc_id=RUTH, requires_quests=FIRST))
    A(Q("mq3_the_count", "The Count", RUTH,
        "There, you're on the register now, in the first column, where you belong. We've five of us here, and I've "
        "kept the count for all five since the first day, every morning, because somebody has to. I taught "
        "eleven-year-olds in Uppsala for thirty years, and you don't let the register slip just because the school's "
        "gone. Sit by the fire and ask me whatever you like, and then go and say hello to the others. They don't get "
        "visitors, and they're terribly excited.",
        [dialogue("the_register", "the_second_column", "the_others")],
        "Don't mind Joel if he stares. He's the youngest, and he gets ideas about visitors.",
        "There, now you know all of us.\n\nYou're marked present for today, and I'll mark you again tomorrow if you're "
        "still here. Everyone's present every morning, you see, sooner or later. You'll stay for supper, won't you? "
        "Augie says grace, and it's very moving.",
        requires_quests=["mq3_footprints_in_the_south"]))
    A(Q("mq3_the_edge", "The Edge", DEV,
        "You're new, and you haven't been reset yet, so I'll tell you what I've worked out. This is a "
        "simulation, a big one, and a badly made one. You die and you come back where you last slept, the hunger meter "
        "resets when you respawn, and none of the monsters ever run out. I've been digging toward the edge of the map "
        "for two years, and I'm close. Go to the end of my tunnel and tell me what you see, because my eyes have stopped "
        "being reliable.",
        [explore(EDGE_END, "Go to the end of Dev's tunnel", zone=CAVE)],
        "If the walls look wrong at the end, that's the edge. Don't touch it, it might kick you back to the start.",
        "Rock, you say, and more rock behind it.\n\nThat's what it looks like from inside, of course, so it's a good "
        "sign. I'll keep going. When I find the edge, I'll come and get you first, before the others, because you "
        "listened. Ruth says I'm not to go too far, so don't tell her I said any of this.",
        requires_quests=["mq3_the_count"]))
    A(Q("mq3_what_doesnt_stay_dead", "What Doesn't Stay Dead", MERRIT,
        "Keiko told me about the cave, and I went down there myself last night, and I've been sitting here since. "
        "Everything that dies under this eclipse gets up again as something else, and I've spent two acts of this war "
        "cataloguing what. Those five die and get up as themselves, every time, for three years. It's the most "
        "important thing I've ever seen, and I don't understand it at all. Bring me the hearts out of the Stitched round "
        "the ledge, so I've got something that came back wrong to set beside them.",
        [fetch("mq3_stitched_heart", 3)],
        "Don't ask the survivors what they eat. Trust me on that, and don't ask them.",
        "Thank you.\n\nThey've been on the bench all evening, and they tell me everything about the Stitched and "
        "nothing at all about the five. Whatever brings them back isn't in the meat. The looking will go on, because "
        "it's my job, but I don't expect to find anything. For now, that may be the right answer.",
        requires_quests=["mq3_the_count"]))
    A(Q("mq3_take_joel", "Take Me With You", JOEL,
        "Please, while they're all at the fire, don't look round. I'm Joel, I'm from Budapest, I was backpacking, and "
        "I'm the only one in here who still knows this is wrong. They're going to start supper soon, and I can't sit "
        "through another supper. Take me back to your camp, I'll do anything. My hands are good, I used to fix "
        "up market stalls and sell things for my uncle, so I could be useful. The Pale Flame helps people who can still "
        "walk, the brother said so, and I can still walk.",
        [explore(PYRES, "Walk Joel back to the pyres at Eclipsed Taurajo", zone=TOWN)],
        "Don't say goodbye to them, they'll ask why. Just walk, and I'll catch up at the mouth.",
        "You've brought someone out of that cave, and he walked all the way here on his own feet.\n\nHe can sleep by "
        "our fire, and the Order will feed him, though he says he isn't hungry. He keeps looking at the tents like "
        "he's counting them. Give him time, and he'll stop.",
        turn_in_npc_id=BERTRAND, requires_quests=["mq3_the_count"], excludes_quests=["mq3_leave_joel"]))
    A(Q("mq3_leave_joel", "He's on the Register", RUTH,
        "Joel's been at you, hasn't he? I saw him whispering. He does it to every visitor, and every visitor's been "
        "you, so far. He's one of ours, dear, and he's on the register, and you don't take a child off the register "
        "because he's homesick. He'd only be back by morning, crying at the mouth, and you'd have walked him all "
        "that way for nothing. Tell him he's staying, gently, and then come and sit with me, and I'll have something "
        "for you.",
        [story("Tell Joel he's staying in the cave")],
        "Be gentle with him, mind. He's a good boy, and he'll understand by morning. They always come round in the end.",
        "Thank you, dear. He'll sulk for a day and then he'll be himself again.\n\nThere, that's for you, for "
        "being sensible. I'll put him down as present tomorrow, the same as always. If you come back, he'll be here, "
        "and so will we. We're always here.",
        requires_quests=["mq3_the_count"], excludes_quests=["mq3_take_joel"]))
    A(Q("mq3_joel_at_the_pyres", "Joel at the Pyres", JOEL_AT_CAMP,
        "Hey, can I talk to you? Brother Bertrand's lovely, and I sleep by the fire every night now, mostly. I've been "
        "watching the camp, though, because I can't stop watching things, and there's that goblin by the supply "
        "wagons. Rizzik, they call him. He charges three times what anything's worth, and nobody here likes him. Sit "
        "with me a minute, I've had an idea.",
        [dialogue("rizzik", "sleeping", "the_idea")],
        "Bertrand thinks I'm doing better. I am, I think. Sit down, I'll tell you.",
        "That was a joke, of course, I'm joking. Honestly, you should see your face, it was only a joke.\n\n"
        "Bertrand's waiting for me at the pyres, and he likes having someone to talk to while he works. Rizzik's "
        "stall's still open if you need anything, though I wouldn't buy from him, at those prices.",
        requires_quests=["mq3_take_joel", "mq3_the_midwife_of_hooks"]))

    # ============================================================================== THE PITS
    A(Q("mq3_what_sylvorin_cant_heal", "What Sylvorin Can't Heal", SYLVORIN,
        "I've planted a seed in every place this eclipse has hurt, all the way from Red Rocks, and every one of them "
        "has taken. Something green comes up, small and stubborn, and it means the ground still remembers what it was. "
        "So I took one down into the southern pit last night, and it didn't take. Something else came up, out of the "
        "crawlers that live down there, and it looked like a flower. Plant this one for me, on the pit's floor, and "
        "then bring back what the crawlers grow instead.",
        [explore(SMALL_PIT, "Plant Sylvorin's seed in the southern pit", zone=NA), fetch("mq3_pit_bloom", 5)],
        "Hold the seed in your fist on the way down. It'll know it's going somewhere bad, and it's better warm.",
        "These are nearly flowers, and that's the worst part.\n\nThe ground in those pits isn't sick, it's been "
        "taught. Sick ground can be healed, and I've done it all my life, but I don't know how to unteach it. The Arch "
        "Druid will hear about it tonight. If she doesn't know, nobody does.",
        requires_quests=FIRST))
    A(Q("mq3_the_rifts_tap", "The Rift's Tap", CAELITH,
        "The Liquidators' needles all point at the Great Pit, and for once Bondar's boy and I agree on what that means. "
        "There's power in that pit, more than the chasm gives off, and it's sitting there going to waste. The Grand "
        "Magister's door could drink it, and a door that drinks it would reach much further than the one we've got. Set "
        "my crystals on the pit's lip, and stand by them while they fill, because the pit doesn't like being tapped. "
        "If it works, I'll have something to show the council, and Sasha will have something to shout about.",
        [fight("mq3_the_rifts_tap", "Guard Caelith's crystals on the Great Pit's lip")],
        "They glow when they're drinking. If they go dark, the pit's stopped giving, and you can walk away.",
        "Look at them, full to the core, and that was one pit for an afternoon.\n\nThe door would reach the ledge, "
        "if it were fed like this. It might reach further than that. I'm taking these to the Grand Magister now, and "
        "I'll thank you to keep it from Sasha until I've finished telling her.",
        requires_quests=["mq3_readings_in_the_dark"]))
    A(Q("mq3_the_midwife_of_hooks", "The Midwife of Hooks", GRENNA,
        "Every demon on this mesa comes out of the Great Pit, and Sasha's readings and Caelith's crystals agree on one "
        "thing, which is that something's down there doing the delivering. Hakan's scouts call it the Midwife of "
        "Hooks. They've seen it from the lip, pulling the new ones up out of the floor on its hooks, and two of the "
        "scouts didn't come back. Nothing gets built on this mesa while it's breeding an army under our feet. We go "
        "down the ramp together and kill it, and we do it before Ottavin finishes the engine.",
        [fight("mq3_the_midwife_of_hooks", "Kill the Midwife of Hooks on the Great Pit's floor")],
        "The floor's soft and it gives underfoot. Keep your stance wide, and don't let her hooks drag you off it.",
        "It's dead, and the pit's quiet, and my grunts can sleep tonight, some of them.\n\nNow Caelith and Sasha can "
        "finish the argument they've been having over my head for a week. Both of them want that pit, for different "
        "reasons, and the council's left it to you. Go and hear them both before you decide.",
        requires_quests=["mq3_the_rifts_tap", "mq3_hold_the_ledge"]))
    A(Q("mq3_use_it", "Use It", CAELITH,
        "The Midwife's dead and the pit's still full, which is exactly what we needed. If I anchor the Grand "
        "Magister's door on the Great Pit, the door won't stop at Bloodhoof. It'll reach the Engine Ledge and this camp "
        "as well, and the army will be one step from anywhere it needs to be. Something might follow the power "
        "through now and then, I won't lie to you, and you'd have to hold the door when it does. The Conclave pays well "
        "for people who'll do that, and you'd get first pick of what comes through. Set my anchor on the pit's floor, "
        "and let Sasha shout.",
        [explore(GREAT_PIT, "Set Caelith's anchor on the Great Pit's floor", zone=NA)],
        "Push it in until it stops humming. If it's humming, it's not deep enough, whatever the boy says.",
        "There, I can feel it from here, and so can the door.\n\nThe Grand Magister will be pleased, and Bondar won't, "
        "and I'll live with that. When the door lights at Bloodhoof, it'll reach this ledge too. Whatever follows it "
        "through, we'll be ready, and we'll be well paid for it.",
        requires_quests=["mq3_the_midwife_of_hooks"], excludes_quests=["mq3_seal_it"]))
    A(Q("mq3_seal_it", "Seal It", SASHA,
        "The Midwife's dead, and the pit's still open, and while it's open it's still pulling. If we seal it now, "
        "Narache goes quiet, properly quiet, and the pit-born stop coming up everywhere you walk. The Magister's door "
        "would be smaller, just Bloodhoof and the camp, the way it was always meant to be. Bondar says the Liquidators "
        "pay their debts, and she means it, there'll be something for you at Bloodhoof when we get there. Set my seal "
        "on the pit's floor, please, before Duskwane gets his anchor down.",
        [explore(GREAT_PIT, "Drive Sasha's seal into the Great Pit's floor", zone=NA)],
        "Drive every spike all the way in, because a seal with a gap in it won't hold anything back.",
        "It's holding, the needles are falling, and they're still falling.\n\nYou'll hear it tonight, or you won't, "
        "because the mesa's going to be quiet for the first time in three years. Something will come scratching at the "
        "seal, it always does, and we'll deal with it. Duskwane's furious, and I'm trying very hard not to enjoy it.",
        requires_quests=["mq3_the_midwife_of_hooks"], excludes_quests=["mq3_use_it"]))
    A(Q("mq3_sashas_good_day", "Sasha's Good Day", SASHA,
        "The pit's sealed, the needles are flat, and Chief Bondar's given my crew the night off for the first time "
        "since we came west. We're having a party at the pyres, if you can call it that, with whatever the cook will "
        "spare and a bottle Mykola Hrytsenko's been hiding since the summer. The watch keeps Kharkiv time tonight, which means "
        "we're an hour ahead of everybody and we don't care. Come and sit with us. You're the reason we've got anything "
        "to celebrate.",
        [dialogue("half_past_three", "the_party", "after_bloodhoof")],
        "Jess sings when she's had a drink. She's terrible, and we'll make her sing anyway.",
        "That's the best night I've had since the Integration, and I mean that.\n\nThe crew are asleep in a pile by "
        "the fire, and Jess is still humming. When we get to Bloodhoof I'll seal whatever's waiting for us there too, "
        "and then I'm going to sleep for a week. Thank you for tonight.",
        requires_quests=["mq3_seal_it"]))

    # ============================================================================== THE UNBROKEN HORN
    A(Q("mq3_the_horned_hookwright", "The Horned Hookwright", TORVAH,
        "There's a Hookwright in the Orchard that the others step aside for, and it's wearing a tauren's horn on a "
        "hook at its shoulder. The scouts call it The Horned Hookwright. I've seen it from the ridge, and I knew the "
        "horn before I knew the demon. Kill it, and bring the horn back to me. Don't clean it, and don't ask me whose "
        "it was.",
        [boss("The Horned Hookwright", NA), fetch("mq3_tauren_horn", 1)],
        "It drags people by the horns, if they've got horns. If you haven't, it'll find something else to hook.",
        "That's the horn.\n\nI'll bury it by the gate tonight, the old way, facing the bluffs. You can stand with me "
        "if you want, but you won't hear me say a name, so don't wait for one.",
        nxt="mq3_the_longhouse", requires_quests=FIRST))
    A(Q("mq3_the_longhouse", "The Longhouse", TORVAH,
        "On the north side of Camp Narache there's one longhouse the fire didn't take, with a chain across the door. "
        "Young braves slept in it once, the ones who came up for their first hunt. I've stood in front of that door "
        "every night since we took the rise, and I can't go in. Go in for me, and bring out whatever's still in there. "
        "Don't tell me what you've found when you find it, just bring it.",
        [explore(LONGHOUSE_DOOR, "Go into the longhouse Torvah won't enter", zone=NA)],
        "The chain's rusted through. It's been holding the door shut out of habit, so just lift it off.",
        "You found a training staff in there, a short one, cut for a calf.\n\nGive it here. That's all, you can go now. "
        "The Horn marches with the army when the engine's done, and you'll march at the front, where the Horn walks.",
        requires_quests=["mq3_the_horned_hookwright"]))

    # ============================================================================== THE CROSSING
    A(Q("mq3_across", "Across", THRALL,
        "Ottavin's last span went in at dawn, and he's been standing on the end of it ever since, looking north. Three "
        "armies came for the bluffs before this one, and every one of them marched straight through Mulgore with no "
        "rest and nowhere to fall back to, and died on the rises. This one stopped and took the mesa, and now it has "
        "somewhere behind it. The army crosses today, every one of us, and the Horn goes first. Walk out to the end of "
        "the Engine Ledge, and look at what's waiting on the far side.",
        [explore(LEDGE_END, "Cross the gorge at the Engine Ledge", zone=NA)],
        "Don't run on the span. Ottavin's very proud of it, and it moves more than he says it does.",
        "Then you've seen it, and so has the army.\n\nBloodhoof's walls are still standing, and the demons have "
        "done something to them that I won't describe in front of the council. We take it, we hold it, and we build "
        "on it, the way we built here. Rest tonight, all of you, because tomorrow we go in.",
        requires_quests=["mq3_sit_with_ottavin", "mq3_the_midwife_of_hooks", "mq3_the_longhouse",
                         "mq3_what_the_mesa_holds"]))
    return out
