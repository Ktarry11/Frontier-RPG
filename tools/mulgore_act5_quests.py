"""
Mulgore, Act 5: the Gathering (16 quests; the choice is two of them). Level 60. Read by
tools/build_mulgore_act5_quests.py, which holds them to the earlier acts' rules before anything is written. The plan is
docs/mulgore_act5_plan.md, with Kyle's answers in (6 Dec 2026); the dialogue topics are in
world/quest_dialogue_mulgore_act5.py.

Kyle, 6 Dec 2026: "The people we rescue will be a lot of unimportant people but some important people", and "Keep in
mind bloodhoof and Eclipsed T builds up as we do it". Bloodhoof is the hub now.

THE STORY
  A TOWN AGAIN (1-2). The last demons go out of Bloodhoof's streets, and they're safe from then on (Eclipsed
    Taurajo's refugees start coming through the door). Keiko climbs to the lookouts and sees the signal fires.
  WHO COMES HOME (3-10).
    Innkeeper Kauth, under Palemane Rock: the inn opens, and Bloodhoof's stage 2 (the west side rebuilt, the first
    townsfolk).
    Narm Skychaser, holding his totem at Red Rocks: the spirit healer.
    Dr. Amara Osei, at the wrecked wagon on the march road: Eclipsed Taurajo's field hospital.
    The braves on the ridge, the families in the wagons, and Kyle the Frenzied on the lake shore.
  TWO FIRES, ONE RELIEF PARTY (THE CHOICE). The Winterhoof elders (mq5_the_well_fire) or Ottavin's bridge crew
    (mq5_the_ledge_fire). The pocket you don't reach dies (Kyle, 6 Dec 2026). Each side says up front what it brings:
    the elders a hunter's stall, the crew a hardware stall, and both an item level 68 pick of four.
  ACT 3'S LEFTOVERS. The use path holds Velanthe's door against what follows the power through (mq5_hold_the_door),
    which brings the Breach-Born rare. The seal path gets Sasha's seal-work from Halyna (mq5_sashas_seal_work).
  A TOWN STANDING (16). Thrall walks the town with you. Stage 3: the east side and the market rebuilt, more townsfolk.

VOICE: the earlier acts' rules, and no narrator tics. Kauth, Narm and Kyle the dog are classic Mulgore's; Ahab isn't
rescued (Kyle, 6 Dec 2026: "No ahab").
"""
from tools.mulgore_quests import (Q, k, explore, story, dialogue, fight, kill, fetch, carry, boss,  # noqa: F401
                                  TOWN)

BH = "bloodhoof_approach"
QGK = "quillboar_ground"
NA = "narache"

GRENNA, TORVAH, KEIKO, CAELITH, MERRIT, SYLVORIN, THRALL, HALYNA = (
    "bt_grenna", "bt_torvah", "bt_keiko", "bt_caelith", "bt_merrit", "bt_sylvorin", "bt_thrall", "bt_halyna")
KAUTH_OUT, NARM_OUT, OSEI_OUT = "qg_kauth", "qg_narm", "na_osei"
KAUTH, NARM, OSEI_CAMP = "bt_kauth", "bt_narm", "et_osei"

HUB_GIVERS = {GRENNA, TORVAH, KEIKO, CAELITH, MERRIT, SYLVORIN, THRALL, HALYNA, KAUTH, NARM}
FACTIONS = {
    GRENNA: "orgrimmar", THRALL: "orgrimmar", TORVAH: "unbroken_horn", KEIKO: "the_wakened",
    CAELITH: "sunreach_conclave", MERRIT: "the_forsaken", SYLVORIN: "emerald_reclamation",
    HALYNA: "the_liquidators", KAUTH_OUT: "thunder_bluff", NARM_OUT: "thunder_bluff", OSEI_OUT: "the_wakened",
    KAUTH: "thunder_bluff", NARM: "thunder_bluff", OSEI_CAMP: "the_wakened",
}
CAPSTONES = {}

AFTER_ACT4 = ["mq4_the_count"]

# ------------------------------------------------------------------------------ places (walkable, checked)
LOOKOUT_EAST, LOOKOUT_WEST, LOOKOUT_NORTH = (122, 60), (30, 86), (80, 4)
INN = (64, 56)                    # the west longhouse, Kauth's inn
ROAD = (80, 90)                   # the approach road, where the wagons come in
RIDGE = (36, 96)                  # the rocks on the west plain
WELL_FIRE = (128, 72)             # the Winterhoof well, east across the plain
LEDGE_FIRE = (36, 108)            # the ledge under the gorge's lip, west of the bridge
DOOR_PAD = (72, 58)               # Velanthe's door
PALEMANE_CAVE = (112, 54)         # the Quillboar Ground: the cave under Palemane Rock
RED_ROCKS = (172, 48)             # the Quillboar Ground: the stones at Red Rocks
WAGON = (172, 128)                # Narache: the wrecked supply wagon on the march road
WOUNDED = [(160, 128), (168, 134), (176, 124)]

#: creature -> [(item_id, name, description[, chance])]
FETCH_DROPS = {}
STARTER_DROPS = {}
STARTER_IDS = {}

FIGHTS = {
    "mq5_let_go": {
        "zone": "The Quillboar Ground", "at": [172, 50], "radius": 3, "level": 61,
        "waves": [["Unrested Brave", "Wrapped Seer"],
                  ["Boneknit Kodo", "Unrested Brave"],
                  ["Palemane Husk", "Palemane Husk"]],
        "intro": "Narm lifts his hands off the totem for the first time in three years, and the graves at Red Rocks "
                 "open all at once.",
        "between": ["The first of the dead fall back, and Narm starts to sing them down, one name at a time.",
                    "The last of the graves give up what's left in them, and Narm's voice is cracking."],
        "won": "The dead lie down, and stay down, and Narm sits on the stones and cries.",
        "objective": "mq5_let_go", "where": "the stones at Red Rocks",
    },
    "mq5_the_well_fire": {
        "zone": "The Bloodhoof Approach", "at": list(WELL_FIRE), "radius": 3, "level": 61,
        "waves": [["Seam Hound", "Seam Hound"],
                  ["Stitched Brute", "Patchwork Kodo"],
                  ["Hookwright", "Kennel-Keeper"]],
        "intro": "The well's signal fire is burning low, and the hounds are already circling it.",
        "between": ["The hounds go down, and something heavier comes out of the dark toward the elders.",
                    "The Hookwrights come last, with their leashes, the way they always do."],
        "won": "The well's clear, and the elders come up out of it one by one, into the light of the relief party's "
               "torches. Far away to the west, the other fire goes out.",
        "objective": "mq5_the_well_fire", "where": "the Winterhoof well",
    },
    "mq5_the_ledge_fire": {
        "zone": "The Bloodhoof Approach", "at": list(LEDGE_FIRE), "radius": 3, "level": 61,
        "waves": [["Pitborn Wretch", "Pitborn Crawler"],
                  ["Stitched Pair", "Seam Hound"],
                  ["Unfinished Hulk", "Pitborn Wretch"]],
        "intro": "The crew's fire is on a ledge under the gorge's lip, and the things in the gorge are climbing up to "
                 "it.",
        "between": ["The first of them fall back into the gorge, and the crew start lowering a rope.",
                    "Something big hauls itself up over the lip, and the rope stops moving."],
        "won": "The ledge is clear, and the crew climb up the rope one by one. Far away to the east, the other fire "
               "goes out.",
        "objective": "mq5_the_ledge_fire", "where": "the ledge under the gorge's lip",
    },
    "mq5_hold_the_door": {
        "zone": "The Bloodhoof Approach", "at": list(DOOR_PAD), "radius": 3, "level": 61,
        "waves": [["Pitborn Wretch", "Pitborn Crawler"],
                  ["Unfinished Hulk", "Pitborn Crawler"]],
        "intro": "Velanthe's door flickers, and something on the far side of the Great Pit's anchor follows the power "
                 "through.",
        "between": ["The door flares again, brighter, and a bigger shape steps out of it."],
        "won": "The door settles, and nothing else comes through tonight.",
        "objective": "mq5_hold_the_door", "where": "Velanthe's door in Bloodhoof",
    },
}


def build():
    out = []
    A = out.append

    # ============================================================================== A TOWN AGAIN
    A(Q("mq5_a_town_again", "A Town Again", GRENNA,
        "There are still demons in Bloodhoof's streets, Hookwrights and Chainwardens holed up in the lodges we "
        "haven't searched yet. Every night one of them comes out and drags somebody off. We can't bring people home "
        "to a town where that happens. Go through the town lodge by lodge, and finish the ones who stayed. When the "
        "streets are clear, I'll tell Velanthe to open the door to anyone who needs a bed.",
        [k("Hookwright", 6, zone=BH), k("Chainwarden", 3, zone=BH)],
        "Check the lodges with the doors still shut, because they've always liked the dark ones best.",
        "That's the last of them, and the streets are ours from tonight.\n\nI've sent word through the door. Eclipsed "
        "Taurajo's already full of people walking in off the plains, and now they've got somewhere to go next. Keiko "
        "wants you. She's been up on the lookouts all day, and she's seen something.",
        requires_quests=AFTER_ACT4))
    A(Q("mq5_signal_fires", "Signal Fires", KEIKO,
        "Last night I dreamt about fires, a dozen of them across Mulgore, and when I woke up I climbed the east "
        "lookout and they were really there. Little signal fires, the kind people light when they've seen a town come "
        "back to life and want it to know they're still alive. I can't count them all from one place. Climb the "
        "lookouts for me, east, west and the north bridge, and mark every fire you can see. Each one's somebody "
        "waiting for us.",
        [explore(LOOKOUT_EAST, "Look east from the plain's rise", zone=BH),
         explore(LOOKOUT_WEST, "Look west from the rocks on the west plain", zone=BH),
         explore(LOOKOUT_NORTH, "Look north from beyond the lake bridge", zone=BH)],
        "Count every fire, even the small ones, because they're usually families.",
        "Palemane Rock, Red Rocks, the Narache march road, and a lot of little ones on the plains.\n\nThat's more "
        "people than I dared hope for. Torvah, Sylvorin and Merrit are already arguing over who goes where. There "
        "are two more fires I'm worried about, and I'll tell you about those when the others are home.",
        requires_quests=["mq5_a_town_again"]))

    # ============================================================================== WHO COMES HOME
    A(Q("mq5_the_innkeeper", "The Innkeeper", TORVAH,
        "One of Keiko's fires is under Palemane Rock, and I know who lit it. Kauth kept Bloodhoof's inn in the west "
        "longhouse for thirty years, and he fed half the braves in this town on credit. If anyone's been keeping "
        "people alive out there, it's him. The Palemane dead walk the rock, and they'll have smelled his cookfire by "
        "now. Clear the Palemane Husks off the rock, and find the cave under it.",
        [explore(PALEMANE_CAVE, "Find the cave under Palemane Rock", zone=QGK), k("Palemane Husk", 6, zone=QGK)],
        "He'll throw a pot at you before he asks your name. Duck, and then tell him the Horn sent you.",
        "You're not a demon. Good, because I've only got the one pot left.\n\nThere are a dozen families in this "
        "cave, and I've fed them on plainstrider and roots for three years. The young ones don't remember what "
        "bread is. You say Bloodhoof's standing? Then I'd like to see it with my own eyes before I believe it.",
        turn_in_npc_id=KAUTH_OUT, requires_quests=["mq5_signal_fires"]))
    A(Q("mq5_the_long_walk_home", "The Long Walk Home", KAUTH_OUT,
        "Twelve families, and nine of the children have never seen Bloodhoof. Every night for three years they've "
        "heard about it from me, the lake and the lodges and the smell of bread from my ovens. Whether any of it's "
        "still true, nobody knows. Walk us home, all of us, the long way round the rock, and keep the dead off the little ones. "
        "When we get there, I'm going to light the inn's fire, and nobody's going to stop me.",
        [explore(INN, "Walk Kauth and the families home to the west longhouse", zone=BH)],
        "The children will ask you a hundred questions. Answer them, please, because it's what keeps them walking.",
        "The fire's lit, and the bread's in, and the children are asleep on the floor of the inn.\n\nThe west side "
        "of town has people in it again. Torvah's braves have already started rebuilding the lodges round us. You'll "
        "always have a bed here, and you'll never pay for it.",
        turn_in_npc_id=KAUTH, requires_quests=["mq5_the_innkeeper"]))
    A(Q("mq5_the_totem_at_red_rocks", "The Totem at Red Rocks", SYLVORIN,
        "There's something strange about Red Rocks, and I've felt it every time we've passed. The dead there rise "
        "weaker than anywhere else in Mulgore, as if something's holding them down. Keiko's fire at Red Rocks is "
        "burning right in the middle of the burial stones. I think somebody's been holding them down, for a very long "
        "time. Clear the Unrested Braves off the stones, and find whoever it is.",
        [explore(RED_ROCKS, "Find the fire among Red Rocks' stones", zone=QGK), k("Unrested Brave", 6, zone=QGK)],
        "If you see a totem, don't touch it. Whatever it's doing, it's doing it on purpose.",
        "Don't touch the totem, please. I'm Narm, and I was Bloodhoof's shaman, before all this.\n\nWhen the eclipse "
        "came, the dead at Red Rocks started to rise, and I put my hands on this totem and I haven't taken them off "
        "since, three years ago. If you're here, then maybe I can finally let go.",
        turn_in_npc_id=NARM_OUT, requires_quests=["mq5_signal_fires"]))
    A(Q("mq5_let_go", "Let Go", NARM_OUT,
        "When I take my hands off this totem, every grave at Red Rocks opens at once, all the dead I've held down for "
        "three years. They can be sung back to rest, one name at a time, but nobody can sing and fight. I knew most of "
        "them, braves and elders and two of my own cousins. Stand with me while I let go, and keep them off me while "
        "I sing. Then I'd like to go home.",
        [fight("mq5_let_go", "Stand with Narm while he lets go of the totem")],
        "They'll come at me, not you. They know whose voice it is.",
        "They're resting, all of them, and I sang every name.\n\nI've set up in the east tent, where the old shaman's "
        "lodge used to be. If you fall out there in Mulgore, the spirits will bring you back here to me, and I'll "
        "put you back on your feet. It's the least I owe the town for three years away.",
        turn_in_npc_id=NARM, requires_quests=["mq5_the_totem_at_red_rocks"]))
    A(Q("mq5_the_doctor", "The Doctor", MERRIT,
        "One of Keiko's fires is on the Narache march road, by a wrecked supply wagon, and the scouts who went to "
        "look say there's a woman there, operating. Operating, on the road, out of a wagon, under the eclipse. Her "
        "patients are alive, which is more than most of mine can say. I'd very much like to meet her. The Seam Hounds "
        "on the road have been circling the wagon, so clear them first.",
        [explore(WAGON, "Find the wrecked wagon on the Narache march road", zone=NA), k("Seam Hound", 5, zone=NA)],
        "She'll be busy. Hand her whatever she asks for, and don't let her see what I'm like until she's finished.",
        "Hold this, and press, harder than that. Thank you.\n\nMy name's Dr. Amara Osei, and I was an emergency doctor "
        "in Accra before I woke up in a field in Mulgore. There are seven people in this wagon who'll die if they "
        "stay here, and they can't be moved by one doctor on her own.",
        turn_in_npc_id=OSEI_OUT, requires_quests=["mq5_signal_fires"]))
    A(Q("mq5_triage", "Triage", OSEI_OUT,
        "Seven patients, and three of them are lying out on the road because there wasn't room in the wagon. Get "
        "the ones on the road onto stretchers and back to the wagon, and then we're moving all of them. There's a "
        "camp through the door with real tents and clean water, and that's where they're going. Your undead friend "
        "can carry the heavy end. Mind their heads on the wagon's tailboard, because it's caught two of them "
        "already.",
        [explore(WOUNDED[0], "Get the first patient off the road", zone=NA),
         explore(WOUNDED[1], "Get the second patient off the road", zone=NA),
         explore(WOUNDED[2], "Get the last patient off the road", zone=NA)],
        "Lift from the legs, not the back, and keep their heads up. I don't need you as a patient too.",
        "Seven patients brought in, and all seven still breathing.\n\nThey've given me the big tent by the "
        "quartermaster and called it a field hospital, and it's already full. There's a nurse from Gothenburg who "
        "came through the door this morning, and I've hired her. If you're ever hurt, come here, not to the priests.",
        turn_in_npc_id=OSEI_CAMP, requires_quests=["mq5_the_doctor"]))
    A(Q("mq5_braves_on_the_ridge", "Braves on the Ridge", TORVAH,
        "There are braves still holding the rocks on the west plain, four or five of them, from Bloodhoof's own guard. "
        "They've held that ridge for three years with nothing behind them, because nobody told them the town had "
        "fallen. The Penitent Braves have them surrounded now. Break the ring, and tell them the town's ours again. Tell them "
        "the Horn would be honoured to have them.",
        [explore(RIDGE, "Reach the braves on the west plain's rocks", zone=BH), k("Penitent Brave", 6, zone=BH)],
        "They'll be proud, and starving. Let them walk in on their own feet.",
        "Five braves walked in through the gate on their own feet, and the whole town came out to see them.\n\nThey've "
        "asked to stand with the Horn, every one of them. I said yes before they'd finished asking.",
        requires_quests=["mq5_signal_fires"]))
    A(Q("mq5_wagonloads", "Wagonloads", GRENNA,
        "Families are walking in off the plains every day now, by the wagonload, and the Seam Hounds and the Stitched "
        "have worked out where they're going. The Stitched Brutes are the worst of them. Yesterday we lost a wagon at the edge of the approach, and I won't lose "
        "another. My grunts are spread thin between the walls and the door, and there aren't enough of them to walk "
        "every wagon in. Clear the road in, and meet the next wagon where the approach starts.",
        [k("Seam Hound", 6, zone=BH), k("Stitched Brute", 3, zone=BH),
         explore(ROAD, "Meet the next wagon on the approach road", zone=BH)],
        "Walk beside the wagon, not in front of it. The kodo don't like strangers.",
        "That's three wagons in today, and every one of them full.\n\nThere are children in the market square again, "
        "and somebody's already teaching them their letters in the old council lodge. I didn't think I'd ever say "
        "this, but the town's getting loud.",
        requires_quests=["mq5_a_town_again"]))
    A(Q("mq5_kyle_the_frenzied", "Kyle the Frenzied", GRENNA,
        "There's a dog on the lake shore. That's what the scouts said, and then they said it's the size of a kodo, "
        "and then they stopped talking. Kauth says it was old Ahab Wheathoof's, a little thing called Kyle that "
        "chased swoops round the lake. Ahab didn't make it, and Kyle's been waiting by his hat for three years, and "
        "the eclipse has made him into something else. Put him down quickly and cleanly. He's waited long enough.",
        [boss("Kyle the Frenzied", BH)],
        "He's guarding the hat. Don't go near the hat, and he might not see you coming.",
        "He's at rest, and Kauth buried him with Ahab's hat.\n\nThe children in the inn heard the story and cried "
        "all evening. Now they want a dog. I've told them to ask Torvah, because I'm not dealing with that.",
        requires_quests=["mq5_signal_fires"]))

    # ============================================================================== TWO FIRES (THE CHOICE)
    A(Q("mq5_the_well_fire", "The Well Fire", TORVAH,
        "Two fires went up tonight, and there's one relief party, and by the time it gets back out to the second, it "
        "won't be burning anymore. East of the town there's the Winterhoof well, and in it there are tauren elders and "
        "children who've lived down a well for three years. If we reach them, they'll bring the young ones' hunting "
        "and the kodo herds back to Bloodhoof, and a stall that sells what they hunt. The other fire matters too, and "
        "nobody's going to pretend it doesn't. The Horn is asking you to go east.",
        [fight("mq5_the_well_fire", "Reach the Winterhoof well before its fire goes out")],
        "Go fast and don't look west. You'll see the other fire from the plain, and you mustn't stop.",
        "Twenty-three of them, the youngest four, the oldest a hundred and six.\n\nElder Winterhoof's set up by the "
        "market already, with the young ones' kodo and whatever they hunted on the way in. The crew's fire went out "
        "before dawn. Keiko's taking it hard, and she's right to.",
        requires_quests=["mq5_signal_fires", "mq5_the_long_walk_home"], excludes_quests=["mq5_the_ledge_fire"]))
    A(Q("mq5_the_ledge_fire", "The Ledge Fire", KEIKO,
        "Two fires, one relief party, and I dreamt about both of them. West of the bridge, on a ledge under the "
        "gorge's lip, there's the crew who helped Ottavin build his bridge. They went down to fix an anchor and "
        "couldn't climb back up. They're Earthborn, all of them, builders and welders and a plumber from Lagos, and "
        "if we reach them, Bloodhoof gets a hardware stall and somebody who can actually build. The well's fire is east. "
        "I'm asking you to go west.",
        [fight("mq5_the_ledge_fire", "Reach the bridge crew's ledge before its fire goes out")],
        "There's a rope down to them already. Keep the things off it, and they'll do the rest.",
        "Eleven of them, and every one of them climbed that rope with their tools on their backs.\n\nDale's already "
        "opened a hardware stall in the market, and he's charging less than the goblins ever did. The well's fire went "
        "out before dawn. Torvah won't talk to anybody, and I don't blame him.",
        requires_quests=["mq5_signal_fires", "mq5_the_long_walk_home"], excludes_quests=["mq5_the_well_fire"]))

    # ============================================================================== ACT 3'S LEFTOVERS
    A(Q("mq5_hold_the_door", "Hold the Door", CAELITH,
        "You remember the anchor you set in the Great Pit for me. It's feeding the Grand Magister's door beautifully, "
        "and it's also feeding whatever's on the far side of the pit, which I did warn you about. Every few nights "
        "something follows the power through and steps out of the door here in town. The Conclave pays well for "
        "anyone who'll stand at the door when it does. Tonight it's going to happen again, so stand with me.",
        [fight("mq5_hold_the_door", "Hold Velanthe's door when something follows the power through")],
        "When the door flickers, step back. Whatever comes through can't see for a breath.",
        "Nothing else is coming through tonight, and the Conclave's very grateful.\n\nThe bigger things will keep "
        "coming, I'm afraid, out on the approach, where the door's power runs thinnest. The scouts have already seen "
        "one they're calling the Breach-Born. Every one of them is something the Conclave will pay you to put down.",
        requires_quests=["mq3_use_it", "mq5_a_town_again"]))
    A(Q("mq5_sashas_seal_work", "Sasha's Seal-Work", HALYNA,
        "Sasha kept a notebook, did you know? Every seal he ever drove, how many spikes, what the ground was like, "
        "and what he'd do differently next time. His crew brought it to me after Bloodhoof, and I've been reading it "
        "every night. Most of it's numbers, and some of it's about his daughter. There's a page at the back he wrote "
        "for whoever came after him, about warding, and I think he meant you. Sit with me while I read it.",
        [dialogue("the_notebook", "his_crew", "the_last_page")],
        "Mykola made the tea. It's terrible, and you'll drink it anyway.",
        "That's the page, copied out fair, and it's yours.\n\nIt's a ward for a shield, the way he'd have sealed a "
        "rift if the rift were coming at you. Put it to use, because he'd be furious if you framed it.",
        requires_quests=["mq3_seal_it", "mq5_a_town_again"]))

    # ============================================================================== A TOWN STANDING
    A(Q("mq5_a_town_standing", "A Town Standing", THRALL,
        "Walk the town with me, if you've the time. I came through the door this morning and I didn't recognise the "
        "place, because there are people in it. Kauth's inn is full, Narm's tent is lit, and the market's selling "
        "things. Every army that came this way before us marched straight past. Sit with me in the square for a while, "
        "and tell me what you've seen out there.",
        [dialogue("the_town", "the_fire_that_went_out", "the_west")],
        "Sit on the bench by the totem. Grenna made it out of the Hearth-Taker's chair, which I find very satisfying.",
        "Then that's the south done, every fire we could reach.\n\nThe east side's rebuilt, and Torvah's braves are "
        "patching the palisade. The west is next, the wells and the old Venture mine and the ridges, and there are "
        "more people out there than we've found so far. Rest first, because you've earned it.",
        requires_quests=["mq5_the_long_walk_home", "mq5_let_go", "mq5_triage", "mq5_braves_on_the_ridge",
                         "mq5_wagonloads"]))
    return out
