"""
Mulgore, Act 2: the Unbroken Horn (17 beats, 18 quests: the choice is two quests that exclude each other). Level 60.
Read by tools/build_mulgore_act2_quests.py, which holds them to Act 1's rules before anything is written. The plan Kyle
approved is docs/mulgore_act2_plan.md ("sure, lets build it", 5 Dec 2026); the dialogue topics are in
world/quest_dialogue_mulgore_act2.py.

THE STORY
  THE OPENING (1-4). After the Turn, Thrall's new war-captain, Grenna Splitjaw, takes the first job of the offensive:
    break the mouth of Brambleblade Ravine and kill Chieftain Hesk Thornmaw in his den.
  THE MAN AT THE GATE (5-6). A lone tauren walks out of the dark to the west gate, and the wall nearly shoots him.
    Longtread knows him: Torvah Gloomwalker, counted dead three years ago. That's all anyone learns.
  THE NEW ALLIES (7-13). Merrit's living specimen and THE CHOICE (Merrit or Danny, mq2_for_the_apothecary and
    mq2_a_clean_death exclude each other); Caelith's crystals and his quarrel with Halyna; Keiko's dream walks and the
    lookout over the chasm; Sylvorin's samples and his sit-down. None of the five Act 2 allies dies.
  THE UNBROKEN HORN (14-16). Torvah's first three jobs, the Horn's first standing.
  THE MARCH (17). The council sends the army south through Narache, and the Horn goes first. Into Act 3.

THE HORN'S CEILING (Kyle, 5 Dec 2026: "unbroken horn lore never goes past honored. Like quarter way through honored
max. This forces raids."). Quest rep stops at a quarter of the way into Honored (factions.json cap_standing), and no
quest says what the Revered or Exalted lore holds: the fourth attempt, his daughter, Cairne. Torvah in Act 2 is fury
and silence, and nobody gets a reason.

GUARDS (Kyle's): leaders say "your planet", never Earth; the Earthborn say Earth freely. Nothing hints at who caused
the Integration. What's in the chasm is never named. VOICE: Act 1's rules exactly.
"""
from tools.mulgore_quests import (Q, k, explore, story, dialogue, fight, kill, fetch, carry, boss,  # noqa: F401
                                  QG, TOWN)

# ---- Eclipsed Taurajo
SERGEANT, LONGTREAD, THRALL = "et_gate_sergeant", "et_longtread", "et_thrall"
DANNY = "et_danny"
GRENNA, MERRIT, CAELITH, KEIKO, SYLVORIN, TORVAH = (
    "et_grenna", "et_merrit", "et_caelith", "et_keiko", "et_sylvorin", "et_torvah")

HUB_GIVERS = {SERGEANT, LONGTREAD, THRALL, DANNY, GRENNA, MERRIT, CAELITH, KEIKO, SYLVORIN, TORVAH}
#: an ally pays their leader's faction; Torvah pays the Unbroken Horn
FACTIONS = {
    SERGEANT: "thunder_bluff", LONGTREAD: "thunder_bluff", THRALL: "orgrimmar", GRENNA: "orgrimmar",
    MERRIT: "the_forsaken", DANNY: "pale_flame", CAELITH: "sunreach_conclave", KEIKO: "the_wakened",
    SYLVORIN: "emerald_reclamation", TORVAH: "unbroken_horn",
}
CAPSTONES = {}

#: Act 2 opens once Act 1 has turned to the offensive
AFTER_ACT1 = ["mq_the_turn"]

# ------------------------------------------------------------------------------ places (walkable, checked)
RISING_KODO = (136, 78)          # the kodo standing up out of the plain (the landmark at 136,74)
SPLIT_TENT = (134, 44)           # the tent torn in two on the Torn Edge (134,40)
HANDPRINT = (14, 116)            # the handprint waymarker at the edge of the known, on the Narache road (14,112)
LOOKOUT = (90, 20)               # the ledge that runs furthest out over the chasm (tools: northernmost walkable tile)

#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Unrested Brave": [("mq2_bound_brave", "Bound Unrested Brave", "An unrested brave in Merrit's chains, still "
                        "walking its circle on the end of the lead. It doesn't pull, and it doesn't look at you.",
                        0.35)],
    "Bramble Horror": [("mq2_horror_heartwood", "Bramble Horror Heartwood", "The knot of dark wood a Bramble Horror "
                        "grew around itself. It's warm in the middle, and it beats once when you squeeze it.")],
    "Palemane Husk": [("mq2_broken_horn_gear", "Gear Marked With a Broken Horn", "Old tauren war gear, a bracer or a "
                       "buckle or a spear head, with a broken horn burned into it.", 0.4)],
    "Brambleblade Ravager": [("mq2_broken_horn_gear", "Gear Marked With a Broken Horn", "Old tauren war gear, a bracer "
                              "or a buckle or a spear head, with a broken horn burned into it.", 0.4)],
}
STARTER_DROPS = {}
STARTER_IDS = {}

#: scripted fights (world/quest_fights.py), written to data/quests/quest_fights.json by the builder
FIGHTS = {
    "mq2_hesk_thornmaw": {
        "zone": "The Quillboar Ground", "at": [46, 148], "radius": 3, "level": 62,
        "waves": [["Ravine Thornguard", "Brambleblade Ravager"],
                  ["Chieftain Hesk Thornmaw", "Bramble Horror"]],
        "intro": "Hesk's thornguard come out of the den to meet you, and behind them something huge is pulling itself "
                 "free of the Great Bramble.",
        "between": ["The guard falls, and Chieftain Hesk Thornmaw steps out of the bramble with a Bramble Horror "
                    "grown up around his shoulders like a cloak."],
        "won": "Hesk falls in his own den, and the bramble over him goes still for the first time since the eclipse.",
        "objective": "mq2_hesk_thornmaw", "where": "Hesk's den at the heart of Brambleblade Ravine",
    },
}

#: the lookout's cutscene (world/cutscenes.py), played the first time you step on the ledge while The Lookout is open,
#: and only once its frames exist (docs/archive/mulgore_cutscene_prompts.md)
LOOKOUT_CUTSCENE = "mulgore_lookout"
LOOKOUT_TILES = [(LOOKOUT[0] + dx, LOOKOUT[1] + dy) for dx in (-1, 0, 1) for dy in (0, 1)]


def build():
    out = []
    A = out.append

    # ============================================================================== THE OPENING
    A(Q("mq2_the_war_captain", "The War-Captain", THRALL,
        "Orgrimmar sent down fresh grunts in the night, and a war-captain I asked for by name. Grenna Splitjaw held the "
        "Barrens road for three years with fewer warriors than she wanted and more raiders than anyone believed. She "
        "doesn't like waiting, which is exactly why she's here, because the waiting is over. Every road south runs past "
        "Brambleblade Ravine, and the quillboar in it have to be broken before an army can pass. Go and find her at the "
        "Horde's tents, and tell her I said you're the one she'll be working with. Expect her to judge you before she "
        "says hello.",
        [story("Report to War-Captain Grenna Splitjaw at the Horde camp")],
        "Grenna doesn't salute and she doesn't flatter anyone. If she gives you a job straight away, take it as the "
        "compliment it is.",
        "So you're the one Thrall keeps talking about.\n\nMy own mind gets made up by me, if it's all the same to you. "
        "Three years I held a road with half the grunts it needed, and I didn't do it by trusting people on someone "
        "else's word. Sit with me a moment before we go anywhere. Whoever stands next to me in that ravine, I'd like "
        "to know them first.",
        nxt="mq2_sit_with_grenna", turn_in_npc_id=GRENNA, requires_quests=AFTER_ACT1))
    A(Q("mq2_sit_with_grenna", "Sit with Grenna", GRENNA,
        "Most people in this camp have been here for months, and I've been here since yesterday, so you'll forgive me if "
        "I skip the pleasantries. The Warchief says you held the west gate. That's a good start, and it's the only thing "
        "I know about you so far. Ask me what you want to know about me, and I'll answer it straight. Then I'll know "
        "whether you ask good questions, and that tells me more than any story about a gate.",
        [dialogue("the_road", "why_volunteer", "the_ravine")],
        "Sit wherever you like. The grunts won't mind, since they've all decided you're lucky and they're hoping it rubs "
        "off.",
        "You'll do, and I don't say that often.\n\nThe ravine first, then its chieftain, and then the road south is ours "
        "to take. Most of my grunts have never fought anything like what's in there. Neither have I, but I've never let "
        "that stop me, and I'm not going to start now."))
    A(Q("mq2_the_ravines_teeth", "The Ravine's Teeth", GRENNA,
        "Brambleblade Ravine is a canyon with one way in, and the quillboar have grown that way shut with thorn and with "
        "bodies. The Ravine Thornguards stand in the mouth, armoured in bark they've grown themselves, and the "
        "Brambleblade Ravagers run the slopes above them and drop on anyone who looks up. On the Barrens road we broke "
        "raiders by killing whoever held the gate, and this is no different. Thin the thornguards and the ravagers until "
        "the mouth stands open. After that I'll know how many of them we're facing, and so will they.",
        [k("Ravine Thornguard", 6), k("Brambleblade Ravager", 6)],
        "Watch the slopes, not the gate. The ravagers wait till you've committed to the thornguards, and then they "
        "come down screaming.",
        "The mouth's open, and my scouts walked in and out again without a scratch on them.\n\nThey saw the den at the "
        "bottom of the ravine, and the chieftain in it, and the bramble he's grown over himself. Hesk Thornmaw has held "
        "that ravine since before the eclipse. Now he's grown into something that won't fit back out through the mouth, "
        "which suits me fine.",
        nxt="mq2_hesk_thornmaw", requires_quests=["mq2_sit_with_grenna"]))
    A(Q("mq2_hesk_thornmaw", "Hesk Thornmaw", GRENNA,
        "Chieftain Hesk Thornmaw sits in his den at the bottom of the ravine, under a bramble so old the quillboar pray "
        "to it. Every warband on these plains answers to him, and when Trask fell it was Hesk who sent the rest of them "
        "against our wall. He won't come out, so you'll go in, and my grunts will hold the mouth behind you. His guard "
        "will meet you first, and then he'll come out of that bramble himself with something grown on his back. Kill "
        "him in his den. When the plains hear he's dead, the road south goes quiet for the first time in three years.",
        [fight("mq2_hesk_thornmaw", "Kill Chieftain Hesk Thornmaw in his den")],
        "Kill whatever's grown on his back before you turn to him. It feeds him while it lives, and you'll be swinging "
        "at a wall.",
        "Hesk is dead, and the ravine's quiet, and my grunts are carving his tusks into something ugly.\n\nI'll tell "
        "the Warchief myself, because I'd like to see his face when I do. Get some rest if you can. The sergeant at the "
        "west gate sent a runner a moment ago, and the runner looked like he'd seen a ghost, so I doubt you'll get it."))

    # ============================================================================== THE MAN AT THE GATE
    A(Q("mq2_the_man_at_the_gate", "The Man at the Gate", SERGEANT,
        "Something walked out of the dark toward the west gate tonight, alone, and every bow on the wall was drawn on it. "
        "It was a tauren, gaunt as a winter wolf, with a great horn slung across his back and a spear he never raised. "
        "My braves came a breath away from loosing, and he stood there and let them. He won't give his name, and he won't "
        "speak to me at all. He asked for Elder Longtread, once, in a voice like gravel, and then he sat down in the "
        "dirt outside the gate to wait. Go and bring the elder, because I'm not opening that gate on my own judgement.",
        [story("Bring Elder Longtread to the stranger at the west gate")],
        "Don't go out to him yourself. He hasn't threatened anyone, but I've seen dead things sit and wait like that, "
        "and some of them were patient.",
        "A stranger at the gate asking for me by name, and the sergeant won't open it.\n\nWalk with me, and keep your "
        "hand off your weapon. Few tauren are left who'd come to this camp out of the dark, and fewer still who know my "
        "name. If it's who I think it is, I'll need someone beside me who wasn't there three years ago.",
        nxt="mq2_torvah_gloomwalker", turn_in_npc_id=LONGTREAD, requires_quests=["mq2_hesk_thornmaw"]))
    A(Q("mq2_torvah_gloomwalker", "Torvah Gloomwalker", LONGTREAD,
        "His name is Torvah Gloomwalker, and three years ago I sang him into the earth with the rest of the dead, "
        "because nobody had seen him since the bluffs fell. He's let us bring him in, and he's sitting by the gate with "
        "his back to the wall, and he's said perhaps twenty words since. He carries a war horn on his back that I've "
        "never seen before, and he won't say where he got it. Ask me what you want to know about him, and I'll tell you everything I can. Be "
        "warned that it isn't much, and none of it explains the man sitting by that gate.",
        [dialogue("who_he_was", "the_silence", "the_horn")],
        "Don't stare at him while we talk. He knows we're talking about him, and he hasn't decided yet whether he minds.",
        "That's all I have, and I've told it to nobody else.\n\nHe's asked to speak with you, which surprised me more "
        "than his coming back. He calls himself the Unbroken Horn, as though he were a whole war band, and I think he means "
        "to become one. Whatever he wants from you, he'll ask plainly, and I doubt he'll tell you why. Go gently with him, and go carefully too.",
        requires_quests=["mq2_the_man_at_the_gate"]))

    # ============================================================================== SYLVANAS: MERRIT, AND THE CHOICE
    A(Q("mq2_a_living_specimen", "A Living Specimen", MERRIT,
        "The Dark Lady's samples from Red Rocks were very informative, and I thank you for them. Ash and linen only "
        "tell you what something was, though, and never what it's doing now. An Unrested Brave still walks its circle, "
        "and if I could watch one walking, I could learn what calls it. Take these chains out to the burial ground and "
        "bind one, gently if you can. Most of them will fall apart before you've finished, so keep trying until one "
        "holds. Please don't tell the young man from the Pale Flame where you're going, because he'll want to come.",
        [fetch("mq2_bound_brave", 1)],
        "The chains are blessed, by a priest of the Light, which amuses me more than it should. They'll hold an "
        "unrested where rope won't.",
        "Oh, look at it, still walking, even on the lead.\n\nI'll need a cage, and a quiet corner, and a great deal of "
        "time. The trouble is that Danny Whitlock saw you bring it in, and he's on his way over here now with a look "
        "on his face. He'll ask you for it, and so will I, and only one of us can have it.",
        requires_quests=AFTER_ACT1,
        grant_items=carry("mq2_merrits_chains", "Merrit's Blessed Chains", "Fine iron chains, blessed by a priest of "
                          "the Light at the request of a Forsaken apothecary. The links are cold, and they hum faintly "
                          "near the dead.")))
    A(Q("mq2_for_the_apothecary", "For the Apothecary", MERRIT,
        "Danny means well, and he's right that the brave was a person once, and I won't insult you by pretending "
        "otherwise. What walks in that cage now isn't the brave. Every unrested on these plains is a question, and this "
        "is the only one we've ever been able to sit down and ask. If I learn what calls them, the Dark Lady's people can "
        "learn to answer it, and the next brave who dies out there might be allowed to stay dead. By the time this army "
        "has a roof over it past the chasm, I expect to be brewing something that hurts them, and you'd have the "
        "recipe before anyone. Give it to me, and I'll treat it more carefully than anything I've ever studied.",
        [story("Give the bound brave to Apothecary Merrit")],
        "Danny won't thank you for this. He'll forgive you, though, sooner than he'll forgive me, so don't worry too "
        "much about it.",
        "Thank you, truly.\n\nI'll keep notes on everything it does, and when I understand it, I'll tell you before "
        "I tell anyone, even the Dark Lady. She'll forgive me that. Go and find Danny when you can. He shouldn't be on "
        "his own tonight, and I'm the last person in this camp he'd want comforting him.",
        requires_quests=["mq2_a_living_specimen"], excludes_quests=["mq2_a_clean_death"]))
    A(Q("mq2_a_clean_death", "A Clean Death", DANNY,
        "Please hear me out before you give that thing to the apothecary. That was somebody's son, or somebody's "
        "father, and the people at Red Rocks buried him with every rite they had, and he still can't rest. The Order "
        "puts down what can't think, quickly and kindly, and that's the whole reason I walked out of the Crusade. "
        "Putting him in a cage so somebody can watch him walk in circles isn't kind, whatever Merrit learns from it. "
        "Let me do it, here, with the prayer said properly. The Order looks after people who help it keep its word, and "
        "once we've got a real camp on the far side, Rory will have oils and whetstones blessed for exactly this. You "
        "brought him back, so it's your call, and I'll stand by whatever you decide.",
        [story("Let Danny give the bound brave a clean death")],
        "Thank you for even asking me. Back home nobody ever asked, they'd just do whatever they thought was best and "
        "tell me afterwards.",
        "He's still now, and he's facing west, toward Red Rocks, where he walked all those circles.\n\nThe prayer got "
        "said twice, once for him and once for whoever buried him. Merrit's angry, but he was polite about it, which "
        "almost made it worse. Tonight this goes in the letter. My mom would have done the same, and I'd like her to "
        "know I did too.",
        requires_quests=["mq2_a_living_specimen"], excludes_quests=["mq2_for_the_apothecary"]))

    # ============================================================================== VELANTHE: CAELITH
    A(Q("mq2_anchors_again", "Anchors, Again", CAELITH,
        "The Grand Magister's door needs a second anchor, and the second anchor needs twice the crystal the first did, "
        "because the far side is further than anyone measured. Chief Liquidator Bondar will tell you that's the chasm "
        "warning us, and she's told the council so twice this week. A coward measures a door and calls it a wound, and "
        "a magister walks through it. The Riftlit Scavengers on the Torn Edge are still chewing the best stone this "
        "camp will ever see. Bring me their crystal, and wrap it well, because the hum gets worse the more of it you "
        "carry together.",
        [fetch("mq_rift_crystal", 8)],
        "Bondar will try to stop you on the way back. Be polite, keep walking, and she'll shout at me instead.",
        "Good, these are better than the last batch, and warmer.\n\nAnd here she comes, of course, straight across "
        "the camp with her readings in her fist. Stand there a moment, would you? She shouts less when there's a "
        "witness, and I'd like to finish this sentence before she starts. The door will open, Halyna, whatever your "
        "needles say.",
        requires_quests=AFTER_ACT1))

    # ============================================================================== INGRID: KEIKO
    A(Q("mq2_paths_in_the_dark", "Paths in the Dark", KEIKO,
        "Back on Earth I spent nine years finding hikers who'd walked off the trail in the Japanese Alps, and I've "
        "never once been lost myself. Here I'm the only person in camp who still sleeps through the night, and every "
        "night I walk these plains in my dreams. Dr. Sandvik thinks I'm mapping something, and she's asked me to check. "
        "Three places keep coming back: a kodo standing up out of the ground, a tent torn clean in two near the edge, "
        "and a handprint on a stone where the road goes west into nothing. If they're real, I'd like to know before I "
        "go to sleep again tonight.",
        [explore(RISING_KODO, "Find the kodo standing up out of the ground"),
         explore(SPLIT_TENT, "Find the tent torn in two near the Torn Edge"),
         explore(HANDPRINT, "Find the handprint on the stone where the road goes west")],
        "Don't touch anything you find out there. In the dreams I never do, and I'd like to keep it that way.",
        "All three, exactly where I walked them.\n\nThat's either very good news or very bad news, and Dr. Sandvik "
        "can't decide which. The map in my head is right, which means I can find a way through these plains nobody "
        "else can. It also means something's showing it to me, and I'd love to know why. There's one more place, and "
        "I'd like you with me when I see it.",
        nxt="mq2_the_lookout", requires_quests=AFTER_ACT1))
    A(Q("mq2_the_lookout", "The Lookout", KEIKO,
        "Every dream ends in the same spot, on a ledge out over the chasm, and every time I wake up before I can see "
        "what's across it. It's the furthest point north along the Torn Edge, where the ground runs out over nothing. "
        "Rescue work teaches you that the best view of a valley is the one from the ridge across from it. Go out to the "
        "ledge and look, properly, at everything on the far side. Then come back and tell me whether the view matches "
        "the one I keep almost seeing.",
        [explore(LOOKOUT, "Look out over the chasm from the ledge on the Torn Edge", radius=2)],
        "Stay back from the lip. The ground's thinner than it looks out there, and nobody's come back from that "
        "fall to say how deep it goes.",
        "Fires, across the chasm, in Bloodhoof, and the bluffs behind them black against the black sun.\n\nThat's what "
        "I almost see, every night. Nothing crosses that chasm, not from here, and not anywhere along the edge that I've "
        "walked in my sleep. The only way round is south, through Narache, and I can lead people through the plains to "
        "get there. Tell the Warchief, because I don't think he'll believe it from me.",
        requires_quests=["mq2_paths_in_the_dark"]))

    # ============================================================================== AELYRA: SYLVORIN
    A(Q("mq2_what_answers_the_bear", "What Answers the Bear", SYLVORIN,
        "Forty years I've worn the bear in Felwood, and I've never once been afraid of it until I came here. When I "
        "reach for that shape on these plains, something in the red growth reaches back, and it's glad to see me. The "
        "Arch Druid's cuttings told her what the growth is, and now I need to know what it wants. The Bramblesows carry "
        "it raw on their backs, and the Bramble Horrors grow a heart of dark wood when it takes them over completely. "
        "Bring me cuttings off the sows and the heartwood out of the horrors. When I hold the two side by side, I'll "
        "know whether what answers me is hungry or only lonely.",
        [fetch("mq_growth_cutting", 6), fetch("mq2_horror_heartwood", 4)],
        "Kill the horrors before they kneel. When they kneel, they're rooting, and the heartwood goes down into the "
        "ground with them.",
        "It's hungry, and it's lonely too, and it knows my name.\n\nNot the name the Arch Druid calls me, the one the "
        "bear has, which nobody alive has ever said out loud. I'm going to sit by the fire for a while, and I'd be "
        "glad of company. You don't have to say anything at all.",
        nxt="mq2_sit_with_sylvorin", requires_quests=AFTER_ACT1))
    A(Q("mq2_sit_with_sylvorin", "Sit with Sylvorin", SYLVORIN,
        "The Arch Druid thinks I should talk about what the growth said to me, and she's usually right about such "
        "things. Felwood taught me to keep my fears to myself, because a warden who's afraid makes the whole grove "
        "afraid. Most of my life I've spent among trees, and they never once asked me how I felt. You seem the sort "
        "who'll listen without making a fuss of it. Sit down, ask me what you like, and I'll tell you what I can.",
        [dialogue("felwood", "the_bear", "what_the_growth_said")],
        "The tea's bitter on purpose. It keeps you awake, and out here that's a kindness, whatever Ingrid says.",
        "Thank you for sitting with an old warden.\n\nI'll keep the bear shut away for as long as we're on these "
        "plains, and I'll fight in this old skin instead. It's slower, but it's mine. Keep an eye on me out there, if "
        "you would, and if I ever reach for the bear without meaning to, stop me."))

    # ============================================================================== THE UNBROKEN HORN
    A(Q("mq2_stand_or_go_home", "Stand or Go Home", TORVAH,
        "You're the one Longtread sent, and you held the wall, and you killed Hesk in his den. Those were all good "
        "things to do, but none of them were mine. Out at Red Rocks something walks among the dead that the other dead "
        "step aside for, an elder wrapped in grave linen with a crown of bone. They call it The Torn Elder. Find it and kill it, and "
        "don't come back to me until it's done. If you can stand in front of that, you can stand beside the Horn. If "
        "you can't, go home, and nobody here will think less of you, least of all me.",
        [boss("The Torn Elder", QG)],
        "It walks at the heart of the burial ground when it walks at all. Hunt it, and it'll come out to meet you.",
        "It's dead, then, and you're still standing.\n\nYou'll want to know why that one, and I won't tell you, so "
        "don't ask. The Horn takes anyone who'll stand. You'll stand, so you're the Horn's now, for as long as you want "
        "to be.",
        nxt="mq2_marked_with_a_broken_horn", requires_quests=["mq2_torvah_gloomwalker"]))
    A(Q("mq2_marked_with_a_broken_horn", "Marked With a Broken Horn", TORVAH,
        "There's gear out on these plains with a broken horn burned into it, bracers and buckles and spear heads, and "
        "the quillboar have taken most of it for their own. The Palemane Husks wear it for luck, and the Brambleblade "
        "Ravagers wear it because it's hard and it fits. Every piece belongs to the Horn, and the Horn wants it back. "
        "Cut it off them and bring it to me. Don't clean it, and don't ask me whose it was.",
        [fetch("mq2_broken_horn_gear", 6)],
        "Some of it's been worn so long the quillboar have grown round it. Cut wide, and don't worry about the boar.",
        "That's enough of it.\n\nI'll keep this one, the bracer with the notch in it. The rest goes in the fire by "
        "the gate, where it can't be taken again. Don't look at me like that, there's nothing to say about it.",
        nxt="mq2_the_old_wolf", requires_quests=["mq2_stand_or_go_home"]))
    A(Q("mq2_the_old_wolf", "The Old Wolf", TORVAH,
        "On Palemane Rock there's a wolf older than the quillboar who live there, grey to the muzzle and the size of a "
        "kodo calf. The Palemane call it Old Palemane and leave it meat, and it's never once been hunted down. It "
        "should have died years ago, and the eclipse won't let it. Kill it, and bring me its pelt. It won't come out "
        "for anyone who's afraid of it, so don't be.",
        [boss("Old Palemane", QG)],
        "It always knows where you are before you know where it is. Walk in like you belong there, and it'll show "
        "itself.",
        "The pelt's thick, even now.\n\nI'll keep half of it and burn the other half on the pyre by the gate, and "
        "you won't ask me why, and I won't tell you. The Horn's taking you south with the rest of them. Go and hear "
        "what the Warchief has to say, because he's sent for every leader in camp, and for me."))

    # ============================================================================== THE MARCH
    A(Q("mq2_the_road_south", "The Road South", THRALL,
        "Keiko's maps, the ledge on the Torn Edge and Hesk's empty den have settled the argument the council's been "
        "having for a month. Nothing crosses the chasm from this side. Velanthe's door can carry a handful of us when "
        "it opens, but never an army, and an army is what Bloodhoof will need. So we go south through Narache, all of "
        "us, with Keiko leading the way through the plains, and the Unbroken Horn walking in front. Sit down and ask me "
        "what you need to. When you stand up, we march.",
        [dialogue("the_door_wont_carry_us", "keikos_road", "the_horn_goes_first")],
        "Ask me plainly, the way you always have. The other leaders are listening from the door, and they'd like to "
        "hear the answers too.",
        "Then it's decided, and the camp knows it.\n\nThe road to Bloodhoof goes through Narache, and Narache is full "
        "of demons. We'll go anyway, and we'll go together, and we'll go soon. Rest while you can, because the next "
        "time you sleep, it'll be under Narache's sky, if you sleep at all.",
        requires_quests=["mq2_the_lookout", "mq2_the_old_wolf", "mq2_sit_with_sylvorin", "mq2_anchors_again"]))
    return out
