"""
The Lenswold's quests (15-23): the open slope, Lowstair, the Specimen Vaults, the Undercroft and the Meridian
Athenaeum. Read by tools/build_lenswold_quests.py, which holds them to every rule before anything is written. The brief
is docs/lenswold_brief.md; the writing bar is claude/quest_writing_standard.md (the giver talking, first person, five
or six sentences; a short accept beat that adds something; a turn-in that reacts and moves the story).

Kyle, 28 Nov 2026: "A sealed academy reopens", "Academy on terraces", all four enemy kinds, "Long terraced slope", and
the dungeon, "a lvl 18-23 sprawling dungeon", two layers, five bosses and four.

THE STORY
  ARRIVAL (15-16). You come down the Long Branch onto the Landing Terrace, where the Athenaeum's old lenses and lamp
    drones have started working again, and through the gatehouse into Lowstair. Provost Ilane Verrow wants the
    Athenaeum opened and studied. Dean Corvin Ashe has read the same records and wants to know why its scholars shut
    the doors from the inside before anyone opens them.
  THE ORRERY GARDENS (16-17). The garden constructs are tending beds four hundred years out of date, and the great
    orrery's arms have slipped out of true. The astronomer wants to know why every instrument turned to point down.
  THE SPECIMEN STEPS (16-18). The old specimen cases opened from the inside. The physician patches the bites, the
    keeper counts the empty cases, and the worst of them is still down in the Specimen Vaults.
  THE DRIFT PLATFORMS (17-19). The platforms' instruments all point down, and the Gnawers are climbing the undersides.
  THE WARDEN LINE (18-19). Warden-Captain Castor Thole's cordon keeps the Athenaeum shut and carts out whatever's worth
    having. A warden who's stopped believing in it helps you through.
  THE ATHENAEUM'S TERRACE (19-20). Reader Isaura Ambry has read the Athenaeum's last letters: its scholars were measuring
    something under Caelora the winter they shut the doors. The finale is the Undercroft. It shows the player the
    Athenaeum shut itself to stop what it was measuring, and the World Tree's touch has started it again. It answers
    nothing about the Gnawers, and it sends the question on to the capital.
  THE MERIDIAN ATHENAEUM (19-23), from Lowstair: the last astronomer, the Index, the last dean, and the founder.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

LZ = "lenswold"
LS = "lowstair"
VAULTS = "specimen_vaults"
UNDER = "undercroft"
ACADEMY = "the_meridian_athenaeum"
SEALED = "the_meridian_athenaeum"           # a floor of it: the whole dungeon counts (world/quest_manager.kill_counts_in)

# ---- out on the slope
PORTER, GARDENER, KEEPER, READER, DESERTER, ISAURA = "lz_landing_porter", "lz_gardener", "lz_specimen_keeper", \
    "lz_platform_reader", "lz_warden_deserter", "lz_isaura"
# ---- Lowstair
PROVOST, DEAN, ASTRONOMER, PHYSICIAN, LIBRARIAN = "ls_provost", "ls_dean", "ls_astronomer", "ls_physician", \
    "ls_librarian"

#: the refectory, the kitchen and the porters' lodge give a few too (29 Nov 2026: the Lenswold's 15-17 end was thin)
HEDDA, BERTIL, ALDOUS = "ls_innkeeper", "pt_low_hearth", "ls_porter"
DELLA, WILM, LUCIA = "ls_skiffmaster", "ls_tf_quad_groundsman", "ls_tf_refect_earth_cook"
#: the Horde envoy, who pays his own people's rep (29 Nov 2026)
ENVOY = "ls_envoy"
ENVOY_FACTIONS = {ENVOY: "the_forsaken"}
HUB_GIVERS = {ENVOY, PROVOST, DEAN, ASTRONOMER, PHYSICIAN, LIBRARIAN, HEDDA, BERTIL, ALDOUS, DELLA, WILM, LUCIA}
#: every Aetherian giver pays the Aetherians; the physician is Earthborn and pays nobody
AETHERIAN_GIVERS = {PORTER, GARDENER, KEEPER, READER, DESERTER, ISAURA, PROVOST, DEAN, ASTRONOMER, LIBRARIAN, HEDDA,
                    BERTIL, ALDOUS, DELLA, WILM}


def k(target, n, zone=LZ):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=LZ, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Terrace Sweeper Orb": [("lzq_swept_notes", "Swept-Up Lecture Notes", "A wad of lecture notes in a student's "
                             "hand, folded small by a sweeper's brushes. Some of the ink's four hundred years old.")],
    "Orrery Arm Construct": [("lzq_orrery_gear", "Out-of-True Orrery Gear", "A brass gear the size of a dinner plate. "
                              "Every tooth's worn on the same side, as if the arm had been pulled down hard.")],
    "Glass-Skinned Specimen": [("lzq_glass_scraping", "Glass-Skin Scraping", "A curl of clear skin in a stoppered "
                                "vial. Hold it to the light and you can see the veins it used to cover.")],
    "Gnawer Acid-Spitter": [("lzq_acid_sac", "Gnawer Acid Sac", "A soft, warm sac that sloshes when it's moved. The "
                             "leather it's wrapped in is already wearing through.")],
    "Warden Line Inquisitor": [("lzq_requisition_order", "Requisition Order", "A sealed order on heavy paper under "
                                "the Ascendancy's sunburst. It lists what the Athenaeum holds by room, and the rooms "
                                "are ticked off as they're emptied.", 0.6)],
}
STARTER_DROPS = {
    "Warden Line Inquisitor": [("lzq_student_notebook", "A Confiscated Notebook", "A student's notebook taken at the cordon, full of sketches of the Athenaeum and an inquisitor's notes in the margins.", 0.15)],
}
STARTER_IDS = {"lzq_student_notebook": "lzx_a_confiscated_notebook"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=LZ, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
GREAT_TELESCOPE = (132, 58)    # the great telescope at the top of the Orrery Gardens, looking up the slope
DRIFT_DECK = (184, 112)        # Drift B's instrument deck, every needle on it pointing down
UNDER_STAIR = (62, 185)        # the stair head under the Athenaeum's terrace, the Undercroft's door


def build():
    out = []
    A = out.append

    # ============================================================================== ARRIVAL (15-16)
    A(Q("lzx_glass_underfoot", "Glass Underfoot", PORTER, 15, 16, "Porter's",
        "The Athenaeum's old lenses came loose from their frames the night its lamps came on, and now they drift about "
        "the Landing Terrace on their own. A Stray Lens catches the sun and focuses it on whatever's underneath, and "
        "that's mostly my porters and the students' luggage. We've had three trunks catch fire this week. The students "
        "think it's funny until it's their trunk. Break the lenses on the Landing Terrace before somebody's hair goes "
        "up.",
        [k("Stray Lens", 8)],
        "Come at them from the sun's side. They can't focus on you if the light's behind you.",
        "No smoke on the terrace for a whole afternoon, and I've had nothing to put out.\n\nThe students are already "
        "asking for the broken glass to grind into spectacles. Take yourself through the gatehouse to Lowstair, "
        "they'll want to meet anyone who can do that.",
        zone=LZ))
    A(Q("lzx_lamps_no_one_lit", "Lamps No One Lit", PROVOST, 15, 16, "Provost's",
        "Four hundred years the Meridian Athenaeum stood dark at the top of the slope, and a month ago every lamp in "
        "it came on at once. Its lamplighters came out with them. The Lamplighter Drone still does its rounds, only "
        "now its rounds include our gardens and our students' sleeves. That academy taught half of what Caelora knows, "
        "and it's waking up, and the Ascendancy wants it locked before anyone can ask it a question. Clear the drones "
        "off the Landing Terrace, and then come and help me ask.",
        [k("Lamplighter Drone", 7)],
        "They aren't cruel, they're thorough. Don't stand still near anything that'll burn.",
        "That's one fewer thing the Warden-Captain can call a danger to the public.\n\nCastor Thole will tell you "
        "the Athenaeum's a hazard to be sealed. Dean Ashe will tell you it's a mystery to be feared. I'm telling you "
        "it's the greatest library in the world, and its doors are opening by themselves.",
        zone=LS, nxt="lzx_shut_from_the_inside"))
    A(Q("lzx_shut_from_the_inside", "Shut From the Inside", DEAN, 15, 16, "Dean's",
        "The Provost will have told you the Athenaeum is a library. It's also the only building in Caelora that was "
        "shut from the inside, by its own scholars, in one winter. Its doors have a bar that drops on the inside, and "
        "you can see the bar through the great telescope if you know where to look. The telescope stands at the top of "
        "the Orrery Gardens, on the east side. Look up the slope through it and tell me whether the bar's still down.",
        [explore(*GREAT_TELESCOPE, "Look up the slope through the great telescope in the Orrery Gardens")],
        "Mind the garden constructs on the way. They'll clip you as soon as look at you.",
        "Still down, and the lamps lit behind it.\n\nSo nobody's opened that door from outside, whatever's walking "
        "about up there. It woke up on its own. Verrow takes that as an invitation, and I take it as a warning. You'll "
        "have to decide which of us you believe.",
        zone=LS, requires_quests=["lzx_lamps_no_one_lit"]))
    A(Q("lzx_swept_away", "Swept Away", LIBRARIAN, 15, 16, "Archivist's",
        "The Terrace Sweeper Orb was built to keep the Athenaeum's steps clean, and it's decided the whole Lenswold is "
        "the Athenaeum's steps. It sweeps up everything it finds and keeps it inside, and that includes my students' "
        "lecture notes. It also includes notes that are four hundred years old, which it must have been carrying since "
        "the day the doors shut. Those are the first pages out of that building in my lifetime. Break the sweepers on "
        "the Landing Terrace and bring me every page they're holding.",
        [fetch("lzq_swept_notes", 6)],
        "Keep the pages flat and dry if you can. Whisper while you're carrying them, it's a library rule.",
        "Some of these are this term's, and some of them are older than the college.\n\nLook at the hand on this one. "
        "It's a lecture on measuring something below the ground, and the lecturer underlined the date three times. "
        "I'll copy it out for the Reader. She's been asking for anything in that hand.",
        zone=LS))

    # ============================================================================== THE ORRERY GARDENS (16-17)
    A(Q("lzx_hedges_and_whoever", "Hedges and Whoever's in Them", GARDENER, 16, 17, "Gardener's",
        "The garden constructs woke up and went straight back to work, as if it were the spring they'd stopped in. The "
        "Topiary Sentinel clips the hedges into shapes nobody's drawn in four hundred years. The Overgrown Topiary is "
        "what happens when a hedge has had four hundred years to grow and nobody clipped it, and now it walks. My "
        "students can't sketch the beds without losing a sleeve. Cut back the sentinels and the overgrown ones in the "
        "Orrery Gardens, so I can work.",
        [k("Topiary Sentinel", 6), k("Overgrown Topiary", 4)],
        "The sentinels clip anything that sticks out of a straight line, so you'd better keep your elbows in.",
        "The beds look like beds again, and nobody's lost a sleeve all day.\n\nYou know what's odd? The sentinels were "
        "clipping the hedges into arrows, every one of them, all pointing down the slope. I'll draw them for the "
        "astronomer. He collects things that point.",
        zone=LZ))
    A(Q("lzx_gears_out_of_true", "Gears Out of True", ASTRONOMER, 16, 17, "Astronomer's",
        "The great orrery in the gardens is the finest model of the heavens ever built, and for four hundred years it "
        "stood still. Now it's turning again, and it's wrong. The Orrery Arm Construct keeps the arms in true, and "
        "somebody's been pulling them down toward the ground so hard the gears have worn. Nothing in the sky moves "
        "like that. Bring me gears from the arm constructs in the Orrery Gardens, so I can see which way they've worn.",
        [fetch("lzq_orrery_gear", 5)],
        "They'll swing their arms at you the way they swing the planets. Get under the swing and you'll be fine.",
        "Every tooth's worn on the downward side, and on every gear.\n\nThe constructs aren't broken. They're keeping "
        "the orrery true to something below us, and it's pulling down. I've measured stars for forty years, and I "
        "don't like a model of the heavens that points at my feet.",
        zone=LS))
    A(Q("lzx_talon_cuts", "Talon Cuts", PHYSICIAN, 16, 17, "Physician's",
        "Six students this week with the same cut, a neat little slice across the back of the hand. It's from the "
        "Garden Clockwork Owl, which used to take notes in the lecture halls and has decided the gardens are a lecture "
        "hall. It swoops on anyone who writes in front of it and takes the pen, and the hand with it if the student "
        "holds on. Back in Lagos I stitched road rash. Here I stitch the result of a mechanical owl with opinions. "
        "Bring those owls down in the Orrery Gardens.",
        [k("Garden Clockwork Owl", 8)],
        "Don't write anything down while they're watching. They'll come for the pen.",
        "No more hands across my table, for one night.\n\nThe students say the owls only went for the ones writing down "
        "figures. Measurements, numbers off the instruments. Owls are meant to like a lecture, not hate one.",
        zone=LS))

    # ============================================================================== THE SPECIMEN STEPS (16-18)
    A(Q("lzx_the_empty_cases", "The Empty Cases", KEEPER, 16, 17, "Case-Keeper's",
        "The specimen cases on these steps opened from the inside, and the glass is broken outward. I've counted the "
        "empty ones three times and got three different numbers, because the specimens keep coming back to the cases "
        "to sleep in them. The Escaped Homunculus is the worst of them, small and quick and clever with its hands. "
        "They're picking the locks on the ones that are still shut. Drive the homunculi off the Specimen Steps before "
        "they open the rest.",
        [k("Escaped Homunculus", 8)],
        "They'll throw whatever's in reach. Most of what's in reach out here is glass.",
        "The cases that are still shut are staying shut, and that's more than I could say this morning.\n\nThe "
        "homunculi weren't picking locks at random. They went case by case, down the steps, toward the Vaults. "
        "Something down there wants company, and the Dean should know about it.",
        zone=LZ))
    A(Q("lzx_glass_skin", "Glass Skin", PHYSICIAN, 17, 18, "Glass-Skin",
        "The keeper on the Specimen Steps brought me a burn I've never seen before. One of the escaped specimens has "
        "skin like glass, and wherever it touched him, his skin's started going clear. The Glass-Skinned Specimen is "
        "what did it. I can't treat what I can't study, and I'm not studying it from a description. Scrape what you "
        "can off the specimens on the Specimen Steps and bring it back in a stoppered vial.",
        [fetch("lzq_glass_scraping", 4)],
        "You'll want gloves for this. If your fingers start going clear, come straight back and don't touch your face.",
        "Under the lens, it's skin, only the colour's been taken out of it.\n\nSomebody in the Athenaeum was trying to "
        "make a body you could see through. You'd want that if you were studying what was inside it, and that's the "
        "worst thing I've thought all year.",
        zone=LS))
    A(Q("lzx_case_twelve", "Case Twelve", DEAN, 17, 18, "Case-Twelve",
        "The Athenaeum's specimen register survives in the college library, and I've read it. Case Twelve was marked "
        "for destruction the winter the doors shut, and the entry's never closed. The keeper on the steps says Case "
        "Twelve is empty and the glass is broken outward. Exhibit Twelve is out on the Specimen Steps, and the "
        "register doesn't say what it is, only that it should've been burned. Find it and finish what the scholars "
        "meant to do.",
        [k("Exhibit Twelve", 1)],
        "It hides in the empty cases. Look in the ones nobody's counted.",
        "Then the entry can be closed, four hundred years late.\n\nThe Provost will say we've destroyed a specimen "
        "that could've taught us something. I'll say the people who caught it knew it better than we do, and they "
        "wanted it burned. Somebody has to listen to the dead before we open their doors.",
        zone=LS))
    A(Q("lzx_specimen_nine", "Specimen Nine", PHYSICIAN, 17, 18, "Vault-Breaker's",
        "Every bite I've seen this month has the same thing in it, a sort of mould that grows in the wound. The keeper "
        "says it comes from the Specimen Vaults under the steps, where the oldest cases are. Specimen Nine was the "
        "biggest thing they kept, and it's been eating everything else down there. Every specimen that escapes is "
        "running away from it, and the mould's how you can tell. Go down into the Specimen Vaults and kill Specimen "
        "Nine before it runs out of things to eat.",
        [boss("Specimen Nine", VAULTS)],
        "It feeds on the cases when it's hurt. Break the cases first if you can, so there's nothing left to feed on.",
        "It's dead, and the mould in my patients has stopped spreading.\n\nThe Vaults were built to keep things in, "
        "and they did, for four hundred years. Then the lamps came on in the Athenaeum and every lock in the Vaults "
        "opened the same night. Somebody up there needs to tell me why.",
        zone=LS, elite=True))

    # ============================================================================== THE DRIFT PLATFORMS (17-19)
    A(Q("lzx_pointing_down", "Pointing Down", READER, 17, 18, "Platform-Reader's",
        "Every instrument on the Drift Platforms was built to look up, at the stars and the weather and the sky's "
        "currents. The night the Athenaeum's lamps came on, every needle on every platform swung round and pointed "
        "down, at once. I've written it up, and nobody at the college believes me. The instrument deck on the middle "
        "platform has the biggest needles. Go and stand on the deck and look at them, and then you can tell the "
        "astronomer it isn't me.",
        [explore(*DRIFT_DECK, "Stand on the middle platform's instrument deck")],
        "The bridges are sound, whatever they look like. Don't look down unless you want to.",
        "All of them, then, and you saw it yourself.\n\nThey're not broken. They're measuring something, and it's "
        "under the slope, and it's strong enough to turn a needle built to read the sky. I'd like very much to know "
        "what's down there before something comes up the platforms to tell me.",
        zone=LZ))
    A(Q("lzx_plumb_lines", "Plumb Lines", ASTRONOMER, 17, 18, "Plumb-Line",
        "The Drift Platforms are covered in little lights that hang straight down like a weight on a string. The "
        "students call them the Plumb-Line Wisp, and they've started drifting onto the bridges and burning anyone "
        "who walks through them. Each one hangs exactly over the same spot below, and no light should know where "
        "that is. I want the platforms clear so the Reader can work. Put out the wisps on the Drift Platforms.",
        [k("Plumb-Line Wisp", 7)],
        "They don't chase. Step out of the line they're hanging on and they lose you.",
        "The bridges are clear, and the Reader can cross without singeing her hair.\n\nI had a student draw where each "
        "wisp was hanging over. She ran out of paper before she ran out of lines, and every line meets the same spot, "
        "under the top of the slope, right under the Athenaeum.",
        zone=LS))
    A(Q("lzx_under_the_platforms", "Under the Platforms", ASTRONOMER, 18, 19, "Underside",
        "The crews from the Reaches told us about the things eating their anchors, and now they're climbing up the "
        "undersides of our platforms. The Gnawer Underclimber comes up over the edge, and the Gnawer Hollower comes "
        "up behind it and eats the platform out from beneath. They've hollowed the far end of the bottom platform "
        "already, and it's starting to tilt. Nobody at the college knows what they are. Stop them coming up over the "
        "Drift Platforms' edges.",
        [k("Gnawer Underclimber", 8), k("Gnawer Hollower", 4)],
        "Fight them in the middle of the platform. They're at their worst with an edge behind them.",
        "The platforms are holding, and the bottom one's stopped tilting for now.\n\nThey climb up toward the same "
        "spot the wisps point at. Whatever's under the Athenaeum, it's drawing everything, and the Gnawers come with "
        "it. I don't know what they are. I'm beginning to think nobody does.",
        zone=LS))
    A(Q("lzx_the_mother_underneath", "The Mother Underneath", READER, 18, 19, "Underside Mother's",
        "There's something big under the bottom platform, and it's laying. The Underside Mother hangs from the "
        "platform's belly the way a wasp's nest hangs from a roof, and every Gnawer on the Drift Platforms came out of "
        "her. The crews in the Reaches never found one like this. If she's left there, the platform won't hold another "
        "season, and neither will the bridges. Go down the edge of the Drift Platforms and kill her.",
        [k("The Underside Mother", 1)],
        "She's not quick, but her brood is. Clear them before you go for her.",
        "She's gone, and the platform's lighter by a ton of her.\n\nI looked over the edge after you came back. Where she "
        "hung, the stone's been chewed in rings, very neatly, like a core sample. They're not eating the platform. "
        "They're measuring it, the same way we are.",
        zone=LZ))
    A(Q("lzx_acid_burns", "Acid Burns", PHYSICIAN, 18, 19, "Acid-Ward",
        "The Gnawers on the platforms spit, and what they spit eats through leather, wood, skin and then bone, in that "
        "order. The Gnawer Acid-Spitter is the one doing it. Salt water slows it and nothing I've got stops it, so I "
        "need a proper look at the stuff before I can make something that will. Bring me the sacs they keep it in, still "
        "sealed. Find them on the Drift Platforms.",
        [fetch("lzq_acid_sac", 5)],
        "Carry them away from your body. If one leaks, drop it and don't go back for it.",
        "Thank you, and keep your hands where I can see them while I check them.\n\nIt's not acid, not like any acid "
        "I know. It eats crystal fastest of all. Whatever these things are, they were made to chew through this "
        "world's crystal, and the islands are full of it.",
        zone=LS))

    # ============================================================================== THE WARDEN LINE (18-19)
    A(Q("lzx_what_theyre_carrying", "What They're Carrying Out", DESERTER, 18, 19, "Deserter's",
        "My orders say I'm here to keep people away from a dangerous building. Then why are the Crate-Hauler Construct "
        "carts going in empty and coming out full? They're carrying books, instruments and specimen cases down to the "
        "skiffs, and all of it's going to the capital. It's not safekeeping if nobody ever gets it back. Break the "
        "haulers on the Warden Line, and whatever's in the carts can stay on the slope.",
        [k("Crate-Hauler Construct", 6)],
        "They don't fight back much, but the legionaries guarding them will. Take the carts when the guard's turned.",
        "There's a cart on its side up there with four hundred years of star charts spilling out of it.\n\nI'll be "
        "flogged if the Captain finds out I helped you. I don't much care. I joined to protect people, and I can't "
        "see who's being protected by emptying a library.",
        zone=LZ))
    A(Q("lzx_by_whose_authority", "By Whose Authority", DEAN, 18, 19, "Authority",
        "The Warden-Captain says he has orders to seal the Athenaeum and remove anything dangerous, and he's very "
        "careful about what he calls dangerous. The Warden Line Inquisitor carries the requisition orders, and I want "
        "to read one. If it lists what's dangerous, I'll be satisfied. If it lists what's valuable, then the Provost "
        "and I finally agree on something. Take one of their orders and bring it to me.",
        [fetch("lzq_requisition_order", 1)],
        "They keep the orders sealed on their belts. They won't hand them to you, so you'll have to take one.",
        "There it is, room by room, with a tick against every room they've emptied.\n\nNot one entry says dangerous. "
        "They're taking the instruments that measured whatever's under us, and every note about what they measured. "
        "Somebody in the capital wants to know what the Athenaeum found, and doesn't want us to.",
        zone=LS))
    A(Q("lzx_through_the_line", "Through the Line", PROVOST, 18, 19, "Line-Breaker's",
        "The Warden Line stands between my college and the Athenaeum's door, and Captain Thole won't let a single "
        "scholar through. The Warden Line Legionary holds the checkpoints, and the Warden Line Lancer rides down "
        "anyone who goes round them. I'm not asking you to start a war with the Ascendancy. I'm asking you to make "
        "enough of a hole that Reader Ambry can get up to the Athenaeum's terrace. Break through the Warden Line.",
        [k("Warden Line Legionary", 8), k("Warden Line Lancer", 4)],
        "The lancers charge in straight lines, so stand by a wall and make them turn. They're slow to come round.",
        "There's a gap in the line wide enough for one reader with a satchel, and she's already through it.\n\nThole "
        "will complain to the capital, and the capital will complain to me, and I'll write back on my best paper. Go up "
        "and find the Reader. She's at the foot of the Athenaeum, reading.",
        zone=LS))
    A(Q("lzx_daces_inventory", "Dace's Inventory", LIBRARIAN, 19, 20, "Inventory",
        "Requisitioner Dace runs the carts on the Warden Line, and he's a careful man with a careful list. Every book "
        "he takes off the slope, he enters, and then it goes to the capital and nobody sees it again. He's taken "
        "eleven of the Athenaeum's own catalogues already. A library without its catalogue is a room full of paper. "
        "Find Requisitioner Dace on the Warden Line and stop him adding to his list.",
        [k("Requisitioner Dace", 1)],
        "He keeps the legionaries close. Pull him away from them if you can, he's nothing on his own.",
        "His list stops halfway down a page, and the last entry's a catalogue we haven't lost yet.\n\nThat's one "
        "catalogue I can shelve. Speak quietly in here, you're in a library. And thank you, more than I can say at "
        "this volume.",
        zone=LS))

    # ============================================================================== THE ATHENAEUM'S TERRACE (19-20)
    A(Q("lzx_the_last_letters", "The Last Letters", ISAURA, 19, 20, "Reader's",
        "The Athenaeum's last letters were written the week the doors shut, and I've read every one. They say the "
        "scholars were measuring something under Caelora, and that it measured them back. The Starchart Spectre walks "
        "the terrace reading the same charts it read that winter, and the Waking Rune Golem keeps the terrace the way "
        "it was told to. Neither will let me near the door. Clear them off the Athenaeum's terrace so I can read what's "
        "carved round it.",
        [k("Starchart Spectre", 7), k("Waking Rune Golem", 4)],
        "The spectres won't notice you unless you stand in their light. The golems notice everything.",
        "The terrace is quiet, and I can read the carving round the door.\n\nIt's not a dedication, it's a warning. "
        "It says the doors were shut to keep the measurement still, and that nobody should open them until the needle "
        "stops. The needle hasn't stopped. It's been turning since the night the lamps came on.",
        zone=LZ, nxt="lzx_where_they_were_measuring"))
    A(Q("lzx_where_they_were_measuring", "Where They Were Measuring", ISAURA, 19, 20, "Undercroft",
        "The letters name a stair under the Athenaeum's terrace, down to the Undercroft, where the scholars kept the "
        "instrument they built to take their measurement. The last letter says they shut it off and walked up the stair "
        "and barred the doors behind them. Somebody turned it back on, and I don't think it was a somebody. Go and find "
        "the stair head under the terrace and tell me whether it's open. I'll tell the Provost what you find.",
        [explore(*UNDER_STAIR, "Find the stair head under the Athenaeum's terrace")],
        "It's on the west side of the terrace, under the scholar's statue. You'll hear it before you see it.",
        "Open, then, and humming.\n\nWhatever woke the Athenaeum is down there, and it's still taking the "
        "measurement. Take this back to the Provost. She'll want to go down herself, and somebody has to go first.",
        zone=LZ, nxt="lzx_the_undercroft", requires_quests=["lzx_the_last_letters"]))
    A(Q("lzx_the_undercroft", "The Undercroft", PROVOST, 19, 20, "Meridian",
        "The Reader's told me what you found. The Athenaeum built an engine under its own foundations to measure "
        "something below Caelora, and it shut itself off for four hundred years. The Meridian Engine is running again, "
        "and every construct on this slope is working to its rhythm. I wanted the Athenaeum opened, and I still do, "
        "but I won't open it with that thing running underneath. Go down into the Undercroft and stop the Meridian "
        "Engine.",
        [boss("The Meridian Engine", UNDER)],
        "It'll hold you still to take your measure. Keep moving between its readings.",
        "It's stopped, and the lamps up the slope have dimmed, though they haven't gone out.\n\nThe scholars didn't "
        "shut the Athenaeum because of what was inside it. They shut it to stop what it was measuring, and the World "
        "Tree's touch started it again. What was it measuring? The Reader doesn't know and nor do I, and I'm writing to "
        "the capital, and this time I'm not asking permission.",
        zone=LS, requires_quests=["lzx_where_they_were_measuring"], elite=True))

    # ============================================================================== THE MERIDIAN ATHENAEUM (19-23)
    A(Q("lzx_the_last_astronomer", "The Last Astronomer", ASTRONOMER, 19, 20, "Venn's",
        "The Athenaeum's last astronomer was a woman called Venn, and her star charts are the foundation of everything "
        "I've ever taught. Her last chart was drawn the week the doors shut, and it's a chart of the ground. Something "
        "of her is still in the Observatory Dome, reading a sky that's fallen. Astronomer Venn's Echo calls the stars "
        "down onto anyone who comes in. Go into the Meridian Athenaeum and let her rest, and bring me her last reading.",
        [boss("Astronomer Venn's Echo", ACADEMY)],
        "The stars she calls down don't leave the dome. Put them out before they gather.",
        "Then she's at rest, and her last chart is in my hands.\n\nShe was mapping the ground the way she mapped the "
        "sky, by fixed points, and every point is under the slope. Four hundred years ago she found the same thing my "
        "needles found last month. She didn't write down what it was either.",
        zone=LS, elite=True))
    A(Q("lzx_the_index", "The Index", LIBRARIAN, 20, 21, "Index",
        "The Athenaeum's catalogue isn't a book, it's a construct. The Keeper of the Index was built out of every "
        "catalogue card the library ever wrote, and it knows where every book is shelved. It's woken up, and it's "
        "decided the books belong on the floor. It throws them off the shelves at anyone who comes into the Great "
        "Library. Go into the Meridian Athenaeum and stop the Keeper before it empties every shelf in the building.",
        [boss("The Keeper of the Index", ACADEMY)],
        "It'll file you away if it gets hold of you. Stand together so somebody can pull you out.",
        "The shelves have stopped emptying, and the Keeper's cards are all over the floor.\n\nI'll be sorting them "
        "for a year, and I've never been happier. Every card has a shelf mark. With these, we'll know what the "
        "Athenaeum held, and what the Ascendancy's taken from it.",
        zone=LS, elite=True))
    A(Q("lzx_my_predecessor", "My Predecessor", DEAN, 20, 21, "Dean's Court",
        "The last Dean of the Athenaeum was Aurelian Vey, and he's the man who ordered the doors barred. The register "
        "says he stayed inside with the fellows who wouldn't leave. If anything's walking in the Dean's Court now, it's "
        "him, and he'll be defending the decision he made. Dean Aurelian Vey had the best reason anyone ever had for "
        "shutting a door, and I'd like to know it. Go into the Meridian Athenaeum and face him in the Dean's Court.",
        [boss("Dean Aurelian Vey", ACADEMY)],
        "He'll call the fellows who stayed with him. Deal with them, or he'll keep you busy while he talks.",
        "Then he's at peace, and his court's quiet.\n\nYou say he spoke before the end? That he said the doors were "
        "never meant to keep us out, they were meant to keep the measurement still. I've been a dean for twenty "
        "years, and I've never made a decision that brave.",
        zone=LS, elite=True))
    A(Q("lzx_the_founder", "The Founder", PROVOST, 22, 23, "Founder's",
        "Under the Dean's Court there's a stair to the Sealed Wing, the part of the Athenaeum its scholars closed "
        "first. The founder, Archmagister Solenne, went down there the winter the doors shut and sealed it behind "
        "her, with herself inside. The letters say she was holding something still. Whatever she was holding, she's "
        "been holding it for four hundred years, and the seal's slipping. Go down into the Sealed Wing and find "
        "Archmagister Solenne.",
        [boss("Archmagister Solenne", SEALED)],
        "She'll call her wardens and hold you in her seal. When she lets go at the end, everything she's holding "
        "comes out with it.",
        "She's gone, and the Sealed Wing is quiet.\n\nI wanted the Athenaeum opened, and now it is, all the way "
        "down. What she was holding is loose, or it's gone back where it came from, and I can't tell you which. I'm "
        "going to the capital myself, and I want you there when I ask them what they already know.",
        zone=LS, elite=True))
    # ---- on to the Crownlands (29 Nov 2026): the Crown Stair off the top of the slope, and the one open house there
    A(Q("lzx_a_copy_for_ardenhall", "A Copy for Ardenhall", LIBRARIAN, 20, 21, "Courier's",
        "With the Keeper's cards I can tell what the Athenaeum held and what the Ascendancy carried off, and there's one "
        "person who'll want a copy more than anyone. Archivist Lucan Merriweather keeps House Ardenne's records at "
        "Ardenhall, in the Crownlands, and we've written to each other for thirty years without ever meeting. I've "
        "copied the list for him. Take the Crown Stair down off the top of the slope, follow the Sun Road south, and "
        "cross to the house's island from the Middle Plaza.",
        [deliver("lzq_list_for_lucan", "Take Ottoline's copy to Archivist Lucan Merriweather in Ardenhall")],
        "The Ascendancy holds the road down there. If they ask, it's a reading list, and it's dull.",
        "Ottoline's hand, after thirty years of letters. She writes exactly the way she talks.\n\nThis is everything "
        "the Ascendancy took out of the Athenaeum, and half of it went through the Bastide on this road. Stay a while. "
        "The Matriarch can use you, and so can I.",
        grant_items=carry("lzq_list_for_lucan", "Ottoline's Copy", "A thick fold of pages in the librarian's small, "
                          "even hand: every shelf mark the Keeper of the Index held, with a note beside each that's "
                          "gone missing."),
        turn_in_npc_id="ad_archivist", zone=LS, requires_quests=["lzx_the_index"]))
    # ---- more at the Lenswold's lower end (Kyle, 29 Nov 2026, after the XP audit): four from Lowstair, 15-18
    A(Q("lzx_sweepers_on_the_terrace", "Sweepers on the Terrace", HEDDA, 15, 16, "Steward's",
        "The refectory's deliveries come up the Landing Terrace every morning, flour and fruit and four hundred "
        "students' worth of everything. The Terrace Sweeper Orb was built to keep the terrace clean, and since it woke "
        "up, it's decided the deliveries are rubbish and sweeps them off the edge into the cloud. I lost a week of "
        "bread to it on Monday. Shut the sweepers down on the Landing Terrace.",
        [k("Terrace Sweeper Orb", 7)],
        "They spin up before they sweep. Get underneath them while they're turning.",
        "The flour came in this morning, every sack, and not one went over the edge.\n\nFour hundred years those "
        "orbs swept the terrace and never touched a delivery. Now everything up here's waking with its own ideas, and "
        "none of them are helpful.",
        zone=LS))
    A(Q("lzx_hounds_at_the_kitchen_door", "Hounds at the Kitchen Door", HEDDA, 17, 18, "Steward's",
        "The Loose Lab Hound got out of the old labs on the Specimen Steps when the Athenaeum woke, and they've "
        "learned that the refectory throws its scraps out the back door. They're not dogs, whatever they look like. "
        "Last night one took a kitchen boy by the arm. Hunt them down on the Specimen Steps, west of the climb, before "
        "they come to the door for something that isn't scraps.",
        [k("Loose Lab Hound", 6)],
        "They were bred to follow a scent. Don't bleed if you can help it.",
        "No hounds at the kitchen door last night, and the kitchen boy's arm will mend, the physician says.\n\nThe "
        "labs bred those things for something, four hundred years ago. Nobody's told me what, and I've stopped asking. "
        "I've a refectory to run.",
        requires_quests=["lzx_sweepers_on_the_terrace"], zone=LS))
    A(Q("lzx_familiar_thieves", "Familiar Thieves", BERTIL, 16, 17, "Cook's",
        "Four hundred students and every one of them hungry, and now something's stealing from my pantry. The Feral "
        "Familiar belonged to the old lab scholars, little clever beasts that fetched and carried, and they've gone "
        "wild out on the Specimen Steps. They come in through the pantry window at night and fetch and carry my "
        "cheeses. Clear them off the Specimen Steps, and I'll feed you like a fellow.",
        [k("Feral Familiar", 6)],
        "They're clever, and they'll try to lead you somewhere. Don't follow them round corners.",
        "Not a cheese missing this morning, and I've counted twice.\n\nLucia says I should set a trap, the way they "
        "do in Bologna. I told her a trap's no good against something that was trained to open boxes. She said that "
        "was why I needed you.",
        zone=LS))
    A(Q("lzx_arms_in_the_gardens", "Arms in the Gardens", ALDOUS, 16, 17, "Head Porter's",
        "Every visitor to Lowstair carries their luggage through the Orrery Gardens, and my porters carry it for them. "
        "The Orrery Arm Construct swings its great brass arms at anything that crosses the gardens' paths, and it's "
        "knocked two of my porters flat and a trunk into a fountain. My porters won't go near the gardens now. Stop "
        "the arm constructs in the Orrery Gardens, and let us carry again.",
        [k("Orrery Arm Construct", 5)],
        "They swing on a pattern, so watch two swings and step in on the third. It's always the same.",
        "My porters carried six trunks through the gardens this afternoon and didn't drop one.\n\nThe astronomer "
        "says the constructs are trying to keep the orrery turning, the way they were built to. I've told him they "
        "can turn it without knocking my porters into the fountain.",
        zone=LS))
    # ---- plain jobs and found items (Kyle, 29 Nov 2026: "Not everything is a story driven quest", "don't forget
    #      items that drop and start quests"): short asks from the townsfolk, and things you pick up that start
    #      something
    A(Q("lzx_specimens_on_the_lawn", "Specimens on the Lawn", WILM, 17, 18, "Groundsman's",
        "Keep off the lawns, I tell the students, and they do. The Glass-Skinned Specimen doesn't. They crawl down "
        "off the Specimen Steps at night and leave glass scratches all over my grass. Clear them off the Specimen "
        "Steps, and let my lawns grow back.",
        [k("Glass-Skinned Specimen", 5)],
        "Their skin cuts like a broken window. Don't grab them, whatever you do.",
        "Not a scratch on the lawns this morning.\n\nFour hundred years of students walked round that grass. I'm "
        "not having anything walk across it now, glass or not.",
        zone=LS))
    A(Q("lzx_a_proper_sauce", "A Proper Sauce", LUCIA, 16, 17, "Cook's",
        "I cooked in Bologna, and I'm teaching four hundred scholars what a sauce is. The Botched Experiment keeps "
        "getting into the kitchen gardens off the Specimen Steps and eating my tomatoes, or whatever these are. Get "
        "rid of a few for me, and you'll eat the first proper ragu this college has ever seen.",
        [k("Botched Experiment", 5)],
        "They're made wrong, so they move wrong. Watch them for a moment before you swing.",
        "My tomatoes are safe, and the ragu's on tonight.\n\nBertil says it needs more salt. Bertil says that "
        "about everything, and he's wrong about everything.",
        zone=LS))
    A(Q("lzx_spitters_under_the_dock", "Spitters under the Dock", DELLA, 18, 19, "Skiffmaster's",
        "The skiffs leave from the observatory's dock, and the Gnawer Acid-Spitter has started coming up the Drift "
        "Platforms' undersides and spitting at them as they pass. Two of my hulls are pitted through. Clear the "
        "spitters off the Drift Platforms, and keep my skiffs flying.",
        [k("Gnawer Acid-Spitter", 6)],
        "They spit from below. Stay away from the edges, and they'll have to come up to reach you.",
        "Not a pit on the hulls all week.\n\nThe astronomer says the Gnawers are climbing higher every month. I "
        "fly them over it every day, and I'd rather they stayed down there.",
        zone=LS))
    A(Q("lzx_a_confiscated_notebook", "A Confiscated Notebook", "item:lzq_student_notebook", 18, 19, "Notebook",
        "Property of Arlo Penhale, first year. Sketches of the Athenaeum's doors, the lamps, the windows lit at night. "
        "In the margins, in a different hand: subject seen at the cordon three times, recommend detention. Librarian "
        "Ottoline Grey in Lowstair would want to know the cordon's watching students.",
        [deliver("lzq_student_notebook", "Take the notebook to Librarian Ottoline Grey in Lowstair")],
        "Read the margins. Somebody's keeping a list.",
        "That's Arlo's notebook. He's been drawing the Athenaeum since the day he arrived.\n\nAnd the inquisitors have "
        "been drawing him. I'll give this back to him quietly, and I'll have a word with the Provost about who the "
        "cordon thinks it's guarding.",
        zone=LZ, turn_in_npc_id=LIBRARIAN))
    A(Q("lzx_a_specimen_of_my_own", "A Specimen of My Own", ENVOY, 16, 17, "Apothecary's",
        "The scholars here make homunculi, and the Escaped Homunculus is running wild on the Specimen Steps. I'd like a few of them put down before they hurt somebody. The Royal Apothecary Society would also like to know how they were made, and I won't pretend it doesn't.",
        [k("Escaped Homunculus", 6)],
        "Try not to damage the heads. I'd like to see how they're put together.",
        "It was made of clay, glass and something that was alive once. That's not so different from me, when you think about it.\n\nOne of the scholars asked whether I found that upsetting. I told him I find very little upsetting these days, and he wrote that down too.",
        zone=LS))
    A(Q("lzx_dead_who_read_the_stars", "Dead Who Read the Stars", ENVOY, 19, 20, "Apothecary's",
        "The Starchart Spectre haunts the Meridian Athenaeum, and the scholars call them ghosts. I'd call them colleagues. They're the dead astronomers who never stopped working, and the cordon's got them trapped in there with it. Free a few of them for me, because I know what it's like to be held by people who think they own you.",
        [k("Starchart Spectre", 6)],
        "They'll be busy with their charts. Get close while they're looking up.",
        "They've gone, and I hope they've gone somewhere with a clear sky.\n\nThe Banshee Queen would say I'm getting soft. I'd tell her I'm getting curious, and she'd like that even less.",
        zone=LS))
    return out
