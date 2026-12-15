"""
The Tilting Fields' quests (24-29): the West Gate, the seven islands, Bracewell and the three caves. Read by
tools/build_tilting_fields_quests.py, which holds them to every rule before anything is written. The brief is the project
doc claude/caelora_24_48_brief.md; the writing bar is claude/quest_writing_standard.md (the giver talking, first
person, five or six sentences; a short accept beat that adds something; a turn-in that reacts and moves the story).

Kyle, 14 Dec 2026: "Who's tipping them", "A town on a tilt", "Have some fun bro! Branch out".

THE STORY
  ARRIVAL (24). Through Aurelion's West Gate and over the span to the Gatefield. The toll sergeant sends travellers on
    to Bracewell, where Reeve Hester Dunmore is trying to bring in a harvest off islands that have started to lean.
  WHO'S TIPPING THEM (24-27). Everyone blames the Gnawers, and there are Gnawers. But the Plumbwarden's readings say the
    islands only lean where the crown's surveyors have been, a scarecrow walks because crystal dust is blowing off
    something being cut, and in Slip Hollow, the crack the Leaning Acre tore open, the walls are marked by tools, not
    teeth. Sapper-Sergeant Rook Hallam is cutting there, and he has a survey slip in his pocket.
  THE CLEARANCE (26-29). The survey ledgers mark islands for clearance a season before they tipped. Land Assessor
    Calloway Brisk, who has been offering every leaning family a house in the city, reads his own papers' dates and
    can't make them come out honest. The Anchor Yards' "salvage works" are cutting the fallen farm's anchor out whole,
    because an abandoned farm reverts to the crown and anchor crystal floats warships. The finale is the Anchor Pit and
    Master Sapper Venna Crale. Her orders carry the Admiralty's seal, which is where the road goes next.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only. Earth only in speech.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

TF = "tilting_fields"
TOWN = "bracewell"
SEED = "seedvault"
SLIP = "slip_hollow"
PIT = "anchor_pit"

# ---- Bracewell (the hub)
REEVE, PLUMB, ROPE, KWAME = "bw_reeve", "bw_plumbwarden", "bw_ropewright", "bw_earthborn"
CORRA, GIDEON, AGNES, DELE = "bw_innkeeper", "pt_bracewell_cook", "pt_bracewell_herbs", "bw_trainer"
ABEL, CALLOWAY, TOBIN = "bw_winchmaster", "bw_assessor", "bw_gate_ward"
# ---- out on the islands
LIRRA, EDDA, BARNABAS, SORREL = "tf_gate_sergeant", "tf_wheat_farmer", "tf_furrow_miller", "tf_orchard_widow"
ILSE, GARROW = "tf_surveyor", "tf_shepherd"

HUB_GIVERS = {REEVE, PLUMB, ROPE, KWAME, CORRA, GIDEON, AGNES, DELE, ABEL, CALLOWAY, TOBIN}
#: every Aetherian giver pays the Aetherians; Kwame and the sergeant are Earthborn and pay nobody
AETHERIAN_GIVERS = (HUB_GIVERS - {KWAME, DELE}) | {LIRRA, EDDA, BARNABAS, SORREL, ILSE, GARROW}


def k(target, n, zone=TF):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=TF, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Bulb-Robbing Hare": [("tfq_stolen_bulb", "Stolen Tulip Bulb", "A fat red tulip bulb with a hare's toothmarks in "
                           "its skin. It's still good, and the capital pays for every one.")],
    "Furrow Boar": [("tfq_boar_haunch", "Furrow Boar Haunch", "A haunch off a boar that grew fat on the Long Furrows' "
                     "grain. The smokehouse will make it last the winter.")],
    "Pearbore Beetle": [("tfq_bored_pear", "Bored Pear", "A golden pear with a neat round hole through the middle. The "
                         "rest of it is sound, and the cider press doesn't mind holes.")],
    "Lavender Drone": [("tfq_lavender_pollen", "Lavender Pollen Sac", "A drone's pollen sac, packed tight and purple. "
                        "It smells strongly enough to make your eyes water.")],
    "Cloudwool Ram": [("tfq_cloudwool", "Hank of Cloudwool", "A hank of wool so light it tries to float out of your "
                       "hand. It's warm enough to sleep in on a cloud.")],
    "Ascendancy Survey-Engineer": [("tfq_survey_ledger", "Crown Survey Ledger", "A survey ledger bound in the crown's "
                                    "blue, every island of the Fields measured to the chain. Some of the islands have a "
                                    "red mark beside them.", 0.5)],
    "Post Sapper": [("tfq_cut_crystal", "Clean-Cut Crystal Chip", "A chip of anchor crystal with one face as flat as a "
                     "tabletop. Nothing with teeth ever cut a face like that.", 0.75)],
}
STARTER_DROPS = {
    "Yard Sapper": [("tfq_survey_slip", "A Crumpled Survey Slip", "A survey slip in the crown's blue, crumpled into a "
                     "ball and stained with grit. It lists three islands of the Fields and a date beside each, and it's "
                     "signed by Surveyor Ilse Varrick.", 0.15)],
}
STARTER_IDS = {"tfq_survey_slip": "tfx_a_crumpled_slip"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=TF, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
GATE_ANCHOR = (174, 102)       # the Gatefield's anchor, by the farm road
FURROW_ANCHOR = (176, 26)      # the Long Furrows' anchor column, at the island's north-east
ACRE_ANCHOR = (206, 168)       # the Leaning Acre's snapped anchor, on its low edge
MAZE_MIDDLE = (140, 52)        # the middle of the harvest fair's hedge maze
THE_HOIST = (30, 154)          # the Sinking Pasture's hoist, over the edge
FALLEN_ACRE = (52, 30)         # Slip Hollow's Fallen Acre


def build():
    out = []
    A = out.append

    # ============================================================================== ARRIVAL (24)
    A(Q("tfx_carts_under_attack", "Carts Under Attack", LIRRA, 24, 24, "Sergeant's",
        "Toll's paid at the West Gate, and lately more carts go out than come in, because the families on the leaning "
        "islands are leaving. The Gatefield Kestrel has learned that a frightened carter drops things. They stoop on "
        "the carts as they come off the span, and the horses bolt, and somebody's whole life ends up in a ditch. I'm "
        "here to collect tolls, not to fight birds, but nobody else is going to do it. Clear the kestrels off the "
        "Gatefield.",
        [k("Gatefield Kestrel", 6)],
        "They hover before they stoop. If one's hanging still above you, it's chosen you.",
        "That's a quieter road than I've seen all season.\n\nYou'll want to see the Reeve in Bracewell, the town on "
        "the slope in the middle of the Fields. She's the one trying to keep these people here. Take her my toll book "
        "for the week, and she'll know you came from me.",
        nxt="tfx_the_reeves_town"))
    A(Q("tfx_the_reeves_town", "The Reeve's Town", LIRRA, 24, 24, "Sergeant's",
        "Bracewell's been growing the capital's grain for a thousand years, and Reeve Hester Dunmore keeps its books "
        "the way her family always has. She asks me every week how many carts went out, and every week I wish the "
        "number were smaller. This is the toll book. Cross the bridge west from the Gatefield to the island in the "
        "middle, and go in through the gatehouse. The town's built down a slope, so watch your footing once you're "
        "inside.",
        [deliver("tfq_toll_book", "Take Lirra's toll book to Reeve Hester Dunmore in Bracewell")],
        "The stair road goes down through every wall. Don't cut across the grass, it's steeper than it looks.",
        "Forty-one carts out this week and six in, in Lirra's hand. She writes the numbers small, as if that helps.\n\n"
        "Welcome to Bracewell. My family's kept this town's grain books for six hundred years, and we've never missed "
        "a harvest. If the islands keep leaning, this'll be the first year we do, and I'd be glad of your help to "
        "stop it.",
        grant_items=carry("tfq_toll_book", "Lirra's Toll Book", "A thin toll book in a soldier's small, tidy hand, "
                          "counting the carts through the West Gate this week."),
        turn_in_npc_id=REEVE))

    # ============================================================================== THE GATEFIELD (24-25)
    A(Q("tfx_bulbs_in_the_rows", "Bulbs in the Rows", EDDA, 24, 25, "Flower-Farmer's",
        "The tulips go up to the capital's markets every morning, and they pay for all the grain we can't sell. The "
        "Bulb-Robbing Hare has worked that out too. They dig up the bulbs at night and carry them off in their cheeks "
        "to bury somewhere else, as if they're planning a farm of their own. A bulb in a hare's burrow doesn't flower "
        "for anybody. Get my bulbs back off them.",
        [fetch("tfq_stolen_bulb", 8)],
        "They're slower with their cheeks full. That's the only time you'll catch one.",
        "That's my reds back, and a few yellows I didn't know I'd lost.\n\nThey'll go back in the ground tonight. My "
        "mother planted these strips, and her mother before her, and they've never once missed a market. I don't "
        "intend to be the one who breaks that."))
    A(Q("tfx_wasps_in_the_tulips", "Wasps in the Tulips", EDDA, 24, 25, "Flower-Farmer's",
        "The Tulip Wasp nests in the hedges at the end of the strips, and it's never been a trouble before. This year "
        "they've gone strange. They sting the flowers, the pickers and the cart horses, and they've driven my pickers "
        "off the rows twice this week. Nobody can tell me why, and I can't afford to lose another morning's cut. Clear "
        "the wasps out of the Gatefield.",
        [k("Tulip Wasp", 6)],
        "They're drunk on something. Watch them weave before they come at you.",
        "My pickers are back on the rows, and nobody's been stung since noon.\n\nThe nests you broke were full of "
        "grit, fine and blue, the way crystal goes when it's cut. I don't know where it's coming from, but the wind's "
        "been blowing it in off the west for a month.",
        requires_quests=["tfx_bulbs_in_the_rows"]))
    A(Q("tfx_the_scarecrow_that_walked", "The Scarecrow That Walked", EDDA, 24, 25, "Flower-Farmer's",
        "My husband stuffed that scarecrow when our daughter was born, and it stood in the same row for twenty years. "
        "Last week it got down off its pole and walked into the barn. Now there's more of them, every scarecrow on the "
        "Gatefield up and wandering, and the Bolted Scarecrow doesn't know its own farm from anybody else's. They "
        "knock down the strips and frighten the horses. Put them down, and bring me back whatever's in their straw.",
        [k("Bolted Scarecrow", 5)],
        "They're only straw and old coats, so don't feel badly about it.",
        "I opened one up on the table, and look at this. There's crystal dust packed all through the straw, blue and "
        "fine, the same as in the wasps' nests.\n\nSomebody's cutting anchor crystal upwind of us, a lot of it, and "
        "the dust is blowing across the whole Gatefield. Take this to the Reeve. She'll want to know before the "
        "Plumbwarden does.",
        requires_quests=["tfx_wasps_in_the_tulips"]))
    A(Q("tfx_goats_at_the_gate", "Goats at the Gate", TOBIN, 24, 24, "Gate-Ward's",
        "The harvest fair's on in the Long Furrows, and somebody left the goat pens open, and now the Fairground Goat "
        "has the run of the whole island. They've eaten a prize marrow, two straw hats and most of a banner. Barnabas "
        "the miller says they're lovely animals. Barnabas doesn't have to stand at a gate while they butt it. Go up "
        "the stair road and over the bridge north to the Furrows, and round them up the hard way.",
        [k("Fairground Goat", 5)],
        "Don't turn your back on one. They wait for that.",
        "No goats at my gate this afternoon, and I've still got both my hats.\n\nBarnabas will tell you they were only "
        "playing. You tell him a goat that plays like that would have my job off me in a week.",
        zone=TOWN))

    # ============================================================================== BRACEWELL: THE LEAN (24-25)
    A(Q("tfx_the_lean", "The Lean", REEVE, 24, 24, "Reeve's",
        "Every dawn Plumbwarden Ossian Tell reads the Plumb in the square, the great weight on its frame, and chalks "
        "the lean on the board beside it. My family's grain book has his family's readings in it for six hundred "
        "years, and the line never moved. This year it's moving every week. Take him the grain book, so he can put "
        "this year's readings beside the old ones. He'll want to show you what the numbers say, and I think you should "
        "see it.",
        [deliver("tfq_grain_book", "Take the grain book to Plumbwarden Ossian Tell at the Plumb")],
        "Carry it flat. The binding's older than the town hall.",
        "Six hundred years of my grandfathers' chalk, and not one reading out of true.\n\nNow look at this year's, "
        "and look where they're leaning. The Gatefield's level. The Long Furrows are level. The islands that lean are "
        "the ones the crown's surveyors measured last spring, and I don't think the Gnawers read survey reports.",
        grant_items=carry("tfq_grain_book", "The Grain Book of Bracewell", "A heavy grain book bound in old leather, "
                          "six hundred years of harvests and plumb readings in two families' hands."),
        turn_in_npc_id=PLUMB, zone=TOWN, requires_quests=["tfx_the_reeves_town"]))
    A(Q("tfx_reading_the_islands", "Reading the Islands", PLUMB, 24, 25, "Plumbwarden's",
        "Every island in the Fields was set on its anchor a thousand years ago, and the old wardens cut a mark into "
        "each anchor's stone to read it by. If I'm going to stand in front of the council and say the islands are being "
        "tipped on purpose, I need more than my own board. Go and read the anchor stones on the three nearest islands "
        "for me: the Gatefield's by the farm road, the Long Furrows' at the island's north-east corner, and the "
        "Leaning Acre's on its low edge. Tell me what the marks say.",
        [explore(*GATE_ANCHOR, "Read the Gatefield's anchor stone"),
         explore(*FURROW_ANCHOR, "Read the Long Furrows' anchor stone"),
         explore(*ACRE_ANCHOR, "Read the Leaning Acre's anchor stone")],
        "Look for the warden's line cut in the stone. If it's still level with the horizon, the anchor's sound.",
        "The Gatefield and the Furrows true to a hair, and the Acre's line tipped past anything I've got a word for.\n\n"
        "And you say the Acre's anchor is snapped clean, with no tooth marks on it. The Acre tore a crack in itself "
        "as it went, down by the low edge. I want to know what's in that crack.",
        zone=TOWN, requires_quests=["tfx_the_lean"]))
    A(Q("tfx_teeth_in_the_furrows", "Teeth in the Furrows", REEVE, 24, 25, "Reeve's",
        "The whole Fields says it's the Gnawers, and I won't pretend there aren't any. The Furrow Gnawer has started "
        "coming up through the soil in the Long Furrows, right under the wheat, and the reapers won't go into a field "
        "that might open under them. Whatever's tipping the islands, the harvest has to come in. Go up the stair road "
        "and over the bridge north, and clear the Gnawers out of the Furrows so my reapers can work.",
        [k("Furrow Gnawer", 6)],
        "They come up where the ground's soft. Stand on a cart track, and they'll have to come to you.",
        "The reapers are back in the wheat, and the first carts are coming down the bridge.\n\nI've had four families "
        "tell me this morning they're staying another week because of you. Another week's all I'm asking for, every "
        "week, until we know what's happening.",
        zone=TOWN, requires_quests=["tfx_the_reeves_town"]))
    A(Q("tfx_weevils_in_the_sheaves", "Weevils in the Sheaves", BARNABAS, 24, 25, "Miller's",
        "The Long Furrows have never leaned a hair, and the mills are turning, and the fair's on, and I'd call it a "
        "good year if it weren't for the Grain Weevil. They've got into the stooks, and every sheaf they've touched "
        "goes to dust in the stones. A mill can grind through anything but an empty sack. Clear the weevils out of the "
        "Furrows before the whole harvest's hollow.",
        [k("Grain Weevil", 8)],
        "Stamp, don't swat. They come back from a swat.",
        "The stooks are clean, and the stones are grinding flour instead of dust.\n\nThe fair's still on tonight, if "
        "you've a mind. There's cider, and a pig the size of a cart that's won every ribbon for six years, though I "
        "haven't seen him since the pens came open."))
    A(Q("tfx_the_middle_of_the_maze", "The Middle of the Maze", BARNABAS, 24, 25, "Miller's",
        "Every harvest fair has a hedge maze, and every year somebody bets they can't be beaten by it. This year the "
        "maze has had three children and a goat, and the children came out by supper but the goat's still in there "
        "somewhere. My daughter dared me to find the middle, and I'm too old to be lost in a hedge. Go into the maze at "
        "the fair, east of the bridge, and find the middle for me. Then I can tell her somebody did.",
        [explore(*MAZE_MIDDLE, "Find the middle of the hedge maze")],
        "Keep your right hand on the hedge. It's slower, but you won't go in circles.",
        "You found it, and you came out with all your fingers, which is more than the goat managed.\n\nMy daughter's "
        "going to say you cheated. I'm going to say you're a better man than her father, and she'll have to agree "
        "with one of us.",
        requires_quests=["tfx_weevils_in_the_sheaves"]))

    # ============================================================================== THE SEEDVAULT (24-25)
    A(Q("tfx_smokehouse_stock", "Smokehouse Stock", GIDEON, 24, 25, "Smokemaster's",
        "The smokehouse feeds the whole terrace through the winter, and this winter there'll be more mouths than usual, "
        "because the families off the leaning islands are sleeping on our floors. The Furrow Boar has grown fat on "
        "the Long Furrows' grain, and a boar that eats our wheat can pay for it. Hunt them on the Furrows and bring me "
        "the haunches. I'll have them hanging over the fire by tonight.",
        [fetch("tfq_boar_haunch", 6)],
        "Go for the fat ones. The thin ones are too fast, and they taste of nothing anyway, so they're not worth the chase.",
        "That's a good week's smoking, and the families on the Stilts will eat well this winter.\n\nMy sister keeps "
        "the Seedvault under the Furrows, the old seed bank. She was meant to send up the planting seed a week ago, "
        "and she hasn't, and she isn't answering the hatch.",
        zone=TOWN, nxt="tfx_the_seedvault_gone_quiet"))
    A(Q("tfx_the_seedvault_gone_quiet", "The Seedvault Gone Quiet", GIDEON, 24, 25, "Smokemaster's",
        "The Seedvault holds a thousand years of seed, every grain the Fields has ever planted, in drawers under the "
        "Long Furrows. My sister's kept it for twenty years, and she's never once missed the planting. The hatch is "
        "by the granary on the Furrows. Go down and find out what's happened. If the Seedgrub and the Seedvault "
        "Borer have got into the drawers, clear them out.",
        [k("Seedgrub", 6, zone=SEED), k("Seedvault Borer", 4, zone=SEED)],
        "It's dark down there and it's cold at the back. Take a lamp and a coat.",
        "She's alive, thank the light. She hid in the cold store when the drawers broke, and she's frozen half to "
        "death, and she's fine.\n\nShe says one of the old drawers spilled in the far room, and the seed grew in the "
        "dark. She says it's still growing, and it moved.",
        zone=TOWN))
    A(Q("tfx_the_pale_shoot", "The Pale Shoot", GIDEON, 25, 25, "Seedvault",
        "My sister says a drawer split in the Sprouting Room at the Seedvault's north-west corner, and the seed went "
        "everywhere. Seed that's waited a thousand years for the light doesn't care whose light it gets. It's grown "
        "into something pale and enormous, and it's feeding on the rest of the vault, drawer by drawer. If it gets "
        "into the stacks, it'll eat every grain the Fields has ever kept. Go down and kill the Pale Shoot.",
        [boss("The Pale Shoot", SEED)],
        "It roots you where you stand. Keep moving, and don't fight it in its own soil.",
        "It's dead, and the drawers are safe, every one.\n\nMy sister's sent up the planting seed this morning, with a "
        "note for you in the top of the sack. It says the Fields will plant again next year because of you. She "
        "underlines things when she means them, and she's underlined that twice.",
        zone=TOWN, elite=True, requires_quests=["tfx_the_seedvault_gone_quiet"]))

    # ============================================================================== THE LEANING ACRE (25-26)
    A(Q("tfx_pears_falling_sideways", "Pears Falling Sideways", SORREL, 25, 26, "Orchard-Keeper's",
        "My husband planted these trees, and I'll pick them until they slide off the edge, which might be next week. "
        "The Pearbore Beetle has found them too. They bore straight through the fruit and leave it hanging, and then "
        "the lean shakes it loose. The pears on the low side have started falling sideways, which isn't how pears "
        "fall. Bring me the bored ones, and I'll press them before they rot.",
        [fetch("tfq_bored_pear", 8)],
        "The beetles hide in the fruit. Shake a branch, and they'll drop with it.",
        "That's a press full, and it'll make cider for half of Bracewell.\n\nThe Reeve says we might keep the Acre "
        "if someone finds out what's pulling it. I've lived here forty years, and I've never heard of an island "
        "being pulled. I'd like to know who thinks they can."))
    A(Q("tfx_the_mantis_in_the_branches", "The Mantis in the Branches", SORREL, 25, 26, "Orchard-Keeper's",
        "The Orchard Mantis has always lived in the trees, and it's always kept the beetles down, and I've never once "
        "minded it. This year they're as big as the pickers and twice as hungry. They hang in the branches, still as "
        "a twig, and take whatever comes under them, and they've taken my dog. Go into the orchard on the Acre's high "
        "side and clear them out of the trees.",
        [k("Orchard Mantis", 6)],
        "Watch the branches, not the ground. If a branch moves when there's no wind, that's one.",
        "The orchard's quiet, and I can walk under my own trees again.\n\nI found the dog's collar in a fork of the "
        "big pear. I'll hang it on the gate. He liked the gate.",
        requires_quests=["tfx_pears_falling_sideways"]))
    A(Q("tfx_burrowers_under_the_stakes", "Burrowers Under the Stakes", ROPE, 25, 26, "Ropewright's",
        "Every rope that ties this town to its anchors came through my hands, and I've doubled them twice this season. "
        "The Leaning Acre's tied to Bracewell by the same ropes, staked into its high side, and the Acre Burrower has "
        "started digging under the stakes. A stake with nothing under it holds as well as a promise. Go to the "
        "Leaning Acre, over the bridge south of the Gatefield, and clear the burrowers off my stakes.",
        [k("Acre Burrower", 6)],
        "They come up under you, so feel for the ground going soft and step off it before it's gone.",
        "The stakes are holding, and I've driven new ones where the old ones went.\n\nI'll tell you something I "
        "haven't told the Reeve. The ropes that let go this summer weren't chewed. They were cut, clean, and I've "
        "spent forty years telling the one from the other.",
        zone=TOWN))
    A(Q("tfx_roots_that_let_go", "Roots That Let Go", KWAME, 25, 26, "Earthborn",
        "Back home in Ghana my family grew cocoa on a hillside, and the first thing my grandfather taught me was that "
        "roots hold a slope together. On the Leaning Acre the roots are letting go. The Slipped Root tears itself out "
        "of the tear on the low side and crawls up the slope looking for somewhere to grow, and it strangles whatever "
        "it finds. The Acre's losing its trees from the bottom up. Clear the slipped roots off the Acre.",
        [k("Slipped Root", 6)],
        "They're slow, and they don't let go once they've got you, so don't let them get you.",
        "The orchard's safe for now, and the widow says you've saved her the best trees.\n\nRoots don't tear out of "
        "the ground by themselves, not on any hillside I've farmed. Something's pulling the ground out from under "
        "them, and I'd want to see the bottom of that tear before I planted anything there again.",
        zone=TOWN))

    # ============================================================================== SLIP HOLLOW (26)
    A(Q("tfx_into_the_tear", "Into the Tear", PLUMB, 26, 26, "Plumbwarden's",
        "When an island tips, it tears, and the Leaning Acre tore open a crack down its low edge as long as a street. "
        "The farmers call it Slip Hollow and won't go near it. The anchor's down there, and so is whatever pulled it, "
        "and I want to know which. Go down into Slip Hollow, and follow the tear to the Fallen Acre, the slab of orchard "
        "that dropped into the crack. Tell me what you see from there.",
        [explore(*FALLEN_ACRE, "Reach the Fallen Acre in Slip Hollow", zone=SLIP)],
        "There's a ledge above the tear. If the crack's too narrow, go up and round.",
        "A whole slab of orchard still standing upright in a crack, and the anchor's crystal showing in the walls "
        "below it.\n\nAnd you say the crack ends in a room with square walls. Cracks don't end in square rooms. "
        "Somebody cut that room, and I'd like to know what they're cutting it for.",
        zone=TOWN, requires_quests=["tfx_reading_the_islands"]))
    A(Q("tfx_not_teeth", "Not Teeth", PLUMB, 26, 26, "Plumbwarden's",
        "The council will believe a Plumbwarden's chalk about as far as they can throw the Plumb, which isn't far. I "
        "need something I can put on their table. The Post Sapper is working at the far end of Slip Hollow in that "
        "square room, cutting the anchor's crystal out in clean chips. A Gnawer's bite leaves a curve, and a saw "
        "leaves a face. Go back down into the Hollow and bring me chips with a cut face on them.",
        [fetch("tfq_cut_crystal", 3)],
        "They'll say they're salvage crews. Salvage crews don't work in the dark at the bottom of a crack.",
        "Flat as a tabletop, every one, and not a tooth mark on any of them.\n\nThat's the proof, or the start of it. "
        "The man in charge of that room is a sergeant of sappers, and the Earthborn farmer on the Stilts says he's seen "
        "him before, out by the Acre's ropes, at night.",
        zone=TOWN, requires_quests=["tfx_into_the_tear"]))
    A(Q("tfx_sapper_sergeant", "Sapper-Sergeant", KWAME, 26, 26, "Slip Hollow",
        "I've seen him twice by the Acre's ropes, at night, a big man in a sapper's apron with a lamp he kept low. I "
        "thought he was a ropeman doing his rounds. Sapper-Sergeant Rook Hallam is running the cutting at the end of "
        "Slip Hollow, in that square room he calls his post, and every chip he takes out of the anchor tips the Acre "
        "further. On my grandfather's hill, a man who cut the roots out of a neighbour's slope would answer for it. "
        "Go down to the Sapper's Post and make him answer.",
        [boss("Sapper-Sergeant Rook Hallam", SLIP)],
        "He'll bring the roof down rather than lose. Stay away from the walls he's cut.",
        "There was a survey slip in his apron, in the crown's blue, with the Acre's name on it and a date in the "
        "spring.\n\nHe didn't cut that anchor because of Gnawers or salvage or anything else. He cut it because "
        "somebody wrote the Acre down, months ago, and sent him to do it. The Reeve needs to see this tonight.",
        zone=TOWN, elite=True, requires_quests=["tfx_not_teeth"]))

    # ============================================================================== THE MILLWATER ISLES (26-27)
    A(Q("tfx_instruments_in_the_spray", "Instruments in the Spray", ILSE, 26, 27, "Surveyor's",
        "I measure the islands for the crown, every chain and every degree of lean, and I'm not permitted to tell you "
        "any of the numbers. I can tell you the Millrace Wisp keeps blowing spray off the mill ponds into my "
        "instruments, and a wet level reads crooked. A crooked reading puts a crooked line in a crown survey, and "
        "somebody somewhere acts on it. Clear the wisps off the Millwater Isles, so my readings are honest.",
        [k("Millrace Wisp", 6)],
        "They're mostly water. Don't stand downwind of one.",
        "My instruments are dry, and the readings are true again.\n\nI'd like you to know that I take my measurements "
        "honestly. What the crown does with them afterwards isn't something they tell surveyors, and I've stopped "
        "asking, because the last surveyor who asked was posted to the Fading Firmament."))
    A(Q("tfx_measuring_my_ropes", "Measuring My Ropes", ROPE, 26, 27, "Ropewright's",
        "The Crown Survey Construct walks the Millwater Isles measuring everything, the islands, the bridges, the "
        "mills, and lately my ropes. It measures a rope by pulling on it until it knows how strong it is, and then it "
        "writes the number down and walks off. Two of my ropes didn't survive being measured. Go out to the Millwater "
        "Isles and stop those constructs measuring my work.",
        [k("Crown Survey Construct", 6)],
        "They stop to take a reading. That's when you hit them.",
        "My ropes are safe, and I've found what one of them wrote down, a tag on a broken rope.\n\nIt says breaking "
        "strain, and then it says enough. Enough for what, I'd like to know. A rope's never had to be strong enough "
        "for anything but holding an island up.",
        zone=TOWN, requires_quests=["tfx_burrowers_under_the_stakes"]))
    A(Q("tfx_my_brothers_mill", "My Brother's Mill", CORRA, 26, 27, "Innkeeper's",
        "My brother runs the watermill on the Millwater Isles, and he grinds the barley for every loaf I serve. The "
        "Sluice Construct used to open the mill races once a day and shut them again, and now it opens them whenever "
        "it likes. My brother's mill floods, and his stones stop, and I've been buying flour off a cart from the city "
        "at twice the price. Go out to the mills and put the sluice constructs down.",
        [k("Sluice Construct", 5)],
        "They're built to hold back a millrace. Don't let one hold you instead.",
        "The races are shut, the wheel's turning, and my brother's sent up a sack to say thank you.\n\nHe says the "
        "sluices started opening the same week the surveyors set up their camp by his pond. He says he isn't saying "
        "anything, and then he says it again.",
        zone=TOWN))
    A(Q("tfx_pollen_off_the_drones", "Pollen off the Drones", AGNES, 26, 27, "Herbwife's",
        "The drying racks on the Lip catch the best wind in the Fields, and the best thing I dry on them is lavender "
        "from the Millwater Isles. The hives out there have gone sour, and the Lavender Drone stings anything that "
        "comes near the rows, so my pickers won't go. A drone's pollen sac is worth more than the lavender, if you "
        "know what to do with it, and I do. Bring me the pollen sacs off the drones.",
        [fetch("tfq_lavender_pollen", 6)],
        "Take them on the wing. A drone on the ground's angrier than one in the air.",
        "That's a winter's worth of salve, and the whole Lip will smell of lavender for a week.\n\nThe hives went "
        "sour when the Millwater pond turned cloudy, and the pond turned cloudy when the survey camp started washing "
        "its saws in it. I'm only a herbwife, but I can count.",
        zone=TOWN))
    A(Q("tfx_what_the_survey_measures", "What the Survey Measures", REEVE, 26, 27, "Reeve's",
        "Kwame showed me the slip from the sergeant's apron, with the Acre's name and a date in the spring, months "
        "before it leaned. If the crown's survey wrote down which islands to tip, then the survey camp on the Millwater "
        "Isles has the whole list. The Ascendancy Survey-Engineer carries the ledgers. I've never asked anybody to steal "
        "from the crown, and I'm asking you now. Bring me a survey ledger off the engineers at the Millwater camp.",
        [fetch("tfq_survey_ledger", 1)],
        "They keep the ledgers close. You'll have to take it off one of them.",
        "Every island in the Fields, measured to the chain, and beside six of them a red mark and a date.\n\nThe "
        "Acre's marked, and the Pasture, and the farm that fell where the Anchor Yards are now. All three were "
        "marked before they leaned. Calloway Brisk has been offering those very families houses in the city all "
        "summer, and I'd like to see his face when he reads this.",
        zone=TOWN, requires_quests=["tfx_sapper_sergeant"]))

    # ============================================================================== THE SINKING PASTURE (27-28)
    A(Q("tfx_the_flock_that_stayed", "The Flock That Stayed", GARROW, 27, 28, "Shepherd's",
        "The flock went down with the east side of the pasture, and the cold came up to meet it. The ones that didn't "
        "go over the edge are still out there on the low side, frozen into their own wool. The Rime-Matted Ram can't "
        "lie down, can't eat and can't die, and it walks the frost all night calling for the rest. I raised every one "
        "of them from a lamb. Go down to the cold side of the Sinking Pasture and put them out of it.",
        [k("Rime-Matted Ram", 6)],
        "They'll charge you. It's the only thing they've got left that's theirs.",
        "They're quiet now, and the cold side's only cold.\n\nI've been a shepherd for sixty years, and I've never "
        "seen the ground get colder as it goes down. The Plumbwarden says it's because we're sinking toward the cloud, "
        "and under the cloud it's always winter. I'd as soon not find out."))
    A(Q("tfx_wool_before_winter", "Wool Before Winter", KWAME, 27, 28, "Earthborn",
        "The families sleeping on our floors came off the leaning islands with what they could carry, and nobody "
        "carries blankets when the ground's moving. The Cloudwool Ram still grazes the Sinking Pasture's warm side, "
        "gone half wild since old Garrow's flock broke up. Their wool's so light it floats, and so warm you can sleep "
        "in it on a cloud. In Kumasi we'd say a good neighbour brings a blanket before you ask. Bring me cloudwool off "
        "the rams, and the Stilts will sleep warm.",
        [fetch("tfq_cloudwool", 8)],
        "Hold it tight once you've got it. It'll blow away if you let it.",
        "That's enough for every family on the Stilts, and some over for the inn.\n\nThe Herbwife's already spinning "
        "it. She says it's the best wool she's touched in forty years, and she says it like it annoys her.",
        zone=TOWN))
    A(Q("tfx_the_cold_coming_up", "The Cold Coming Up", AGNES, 27, 28, "Herbwife's",
        "The cold's coming up the Sinking Pasture from the low side, and the Rime Wisp is riding it. They drift up the "
        "slope at night and settle on anything growing, and by morning it's black and dead. The best herbs in the "
        "Fields grow on that pasture's high side, and I've lost half the beds this month. Go out to the Sinking Pasture "
        "and break up the wisps before they reach the flowers.",
        [k("Rime Wisp", 6)],
        "They're cold enough to burn. Don't let one touch your bare skin.",
        "The beds are safe for now, and the poppies on the high side came through.\n\nIt'll keep coming, though, as "
        "long as the pasture keeps going down. I've moved my best roots up to the Lip, where the only thing they "
        "have to fear is me.",
        zone=TOWN))
    A(Q("tfx_gnawers_on_the_slide", "Gnawers on the Slide", ROPE, 27, 28, "Ropewright's",
        "The Sinking Pasture tipped further than any island in the Fields, and the slide down its middle is the "
        "worst tear I've ever seen. The Slide Gnawer climbs up out of it with hooked legs and drags things back down, "
        "fence posts, sheep, my ropes. These ones are real Gnawers, whatever else is going on, and they've learned that "
        "a torn island is an open door. Go out to the Sinking Pasture and clear them off the slide.",
        [k("Slide Gnawer", 6)],
        "They hang under the edge of the slide, so look down before you step off it, because they'll be waiting.",
        "The slide's quiet, and my ropes are where I left them.\n\nI'll grant the Reeve this much: the Gnawers are "
        "here. But they came up because the island tore, not the other way round. Something cut the door, and "
        "they walked through it.",
        zone=TOWN, requires_quests=["tfx_measuring_my_ropes"]))
    A(Q("tfx_whats_under_the_hoist", "What's Under the Hoist", ABEL, 27, 28, "Winchmaster's",
        "There's an old hoist on the Sinking Pasture's south-west edge, a winch and a chain going over the side into "
        "the cloud. Nobody in Bracewell remembers who built it, and nobody's ever been down it. Lately the chain's been "
        "moving by itself at night, as if something at the bottom were pulling it. I work the winches for a living, "
        "and I don't like a winch with somebody else's hand on it. Go out to the hoist and see where it goes.",
        [explore(*THE_HOIST, "Look over the edge at the Sinking Pasture's hoist")],
        "Don't lean too far. The edge has been going all summer.",
        "Roots and rock all the way down, and the chain going into them, and lights down there where no lights "
        "should be.\n\nThat's the underside of the Fields, the part nobody ever sees. The old stories say there's a "
        "whole country down there, upside down, and the Gnawers came up out of it. I always thought the old stories "
        "were for children.",
        zone=TOWN))

    # ============================================================================== THE ANCHOR YARDS (28-29)
    A(Q("tfx_the_clearance_order", "The Clearance Order", CALLOWAY, 28, 28, "Assessor's",
        "I've offered every family on a leaning island a house in the city and a fair price for their land, all "
        "summer, and I've meant it every time. The Reeve showed me the survey ledger. The dates on my resettlement "
        "papers are the same as the dates beside the red marks, and they were written before any of those islands "
        "leaned. I can't make that come out honest, and I've tried all night. Take this clearance order to the Reeve, "
        "and tell her I'll say where it came from to anyone who asks.",
        [deliver("tfq_clearance_order", "Take Calloway's clearance order to Reeve Hester Dunmore")],
        "I won't be popular at the Admiralty, but I've never much liked the Admiralty.",
        "A clearance order under the Admiralty's seal, naming the farm that fell, the Acre and the Pasture, with the "
        "anchor crystal from each to be delivered to the yards.\n\nThey aren't clearing land. They're harvesting "
        "anchors, and they needed the families gone first, because an abandoned farm reverts to the crown. Calloway "
        "brought me this himself, and I'll not forget it.",
        grant_items=carry("tfq_clearance_order", "The Clearance Order", "A clearance order in the crown's blue under "
                          "the Admiralty's anchor seal, naming three islands of the Fields."),
        turn_in_npc_id=REEVE, zone=TOWN, requires_quests=["tfx_what_the_survey_measures"]))
    A(Q("tfx_salvage_by_order", "Salvage by Order", DELE, 28, 29, "Sergeant's",
        "The Anchor Yards call themselves salvage works, by order of the crown, and the Yard Sapper says so to anyone "
        "who comes near. They've stripped the farm that fell down to its bones, and now they're cutting down round its "
        "anchor, and the dust from the cutting is blowing across the whole Fields. In Lagos we had a word for men who "
        "start fires and then sell water. Go out to the Anchor Yards in the north-west, and break up the sappers before "
        "they finish.",
        [k("Yard Sapper", 8)],
        "They work in crews. Take the one with the lamp first, and the rest won't know where to dig.",
        "The yards have stopped cutting, for today at least, and half the crews have run for the pit.\n\nThey're "
        "not salvaging anything. They're digging down round that anchor in a spiral, and whatever they want is at the "
        "bottom. The Reeve has the order now. I think she'll send you down there.",
        zone=TOWN))
    A(Q("tfx_fire_drill", "Fire Drill", DELE, 28, 29, "Sergeant's",
        "I fought fires in Lagos for twelve years before I woke up on a cloud, and I know a fire risk when I see one. "
        "The Anchor Cutter works the yards with a cutting torch, scoring the crystal, and the yards are full of dry "
        "wood, oil and grit. One spark in the wrong wind, and the Pasture goes up, and then Bracewell. The drill's the "
        "same here as anywhere: you take the fire away before it starts. Go out to the Anchor Yards and put out the "
        "cutters.",
        [k("Anchor Cutter", 6)],
        "Stay calm, stay low, and know which way you'll run. That's the whole drill.",
        "No torches in the yards tonight, and the wind's blowing the right way for once.\n\nI've started a bucket "
        "line on the Lip, every family on the Stilts takes a turn. Nobody here's ever had to think about fire on "
        "a cloud. They're thinking about it now.",
        zone=TOWN))
    A(Q("tfx_saws_on_the_anchor", "Saws on the Anchor", ROPE, 28, 29, "Ropewright's",
        "I followed the cut ropes back to where they went, and they went to the Anchor Yards. The Sawblade Cutter "
        "is a construct with a blade where its hands should be, and it's what cut my ropes on the Acre, and on the "
        "Pasture. I've seen the marks, and I know the blade. Go out to the Anchor Yards and break those saws, every "
        "one you can find. I've forty years of rope in this town, and I'd like it to stay tied.",
        [k("Sawblade Cutter", 5)],
        "The blade spins up before it bites, so when you hear it, step back. It won't wait for you to be ready.",
        "Broken, and I've got one of the blades on my bench, and it fits the cut on my ropes to the hair.\n\nI'll "
        "take that blade to the council myself if the Reeve lets me. I'd like to see a lord-warden tell me it was "
        "Gnawers.",
        zone=TOWN, requires_quests=["tfx_gnawers_on_the_slide"]))
    A(Q("tfx_grit_in_the_beer", "Grit in the Beer", CORRA, 28, 29, "Innkeeper's",
        "The wind off the Anchor Yards has been blowing grit into my beer all month, and now it's blowing the Yard "
        "Dust Devil all the way to the Pasture. The farm that fell lost its topsoil when they stripped it, and the "
        "wind took the soil and made weather out of it. My customers say it's a Bracewell speciality. My customers are "
        "very kind. Go out to the Anchor Yards and break up those dust devils before they reach my door.",
        [k("Yard Dust Devil", 6)],
        "Get inside the spin. It's calm in the middle, my mother always said.",
        "The beer's clear, and the last customer to complain about it was my husband.\n\nThat farm was green once, "
        "you know. I bought eggs there as a girl, and now it's a desert on a cloud. I don't think the crown meant to "
        "make a desert. I don't think the crown thought about it at all.",
        zone=TOWN, requires_quests=["tfx_my_brothers_mill"]))
    A(Q("tfx_vultures_on_the_lines", "Vultures on the Lines", ABEL, 28, 29, "Winchmaster's",
        "The Yard Vulture circles the Anchor Yards waiting for whatever the sappers leave, and lately it's started "
        "perching on my winch lines on its way home. A vulture on a line puts a kink in it, and a kink in a winch line "
        "is how a skiff ends up in the cloud. I've grounded the skiff twice this week, and the capital's starting to "
        "ask why. Go out to the Anchor Yards and thin the vultures out.",
        [k("Yard Vulture", 6)],
        "They'll wait for you to be busy with something else. Don't give them the chance.",
        "The lines are clear, and the skiff flew this morning without a bird on it.\n\nI'll fly you anywhere the "
        "wind allows, any time, for nothing. You've kept my skiff in the air, and that's my whole trade.",
        zone=TOWN))
    A(Q("tfx_a_crumpled_slip", "A Crumpled Survey Slip", "item:tfq_survey_slip", 28, 29, "Slip",
        "A survey slip in the crown's blue, crumpled into a ball and stained with grit from the Anchor Yards. It lists "
        "three islands of the Fields with a date beside each, and every date is in the spring. It's signed by "
        "Surveyor Ilse Varrick, who keeps her camp on the Millwater Isles. Somebody in the yards was carrying it as a "
        "work order. She might want to know what her survey's being used for.",
        [deliver("tfq_survey_slip", "Take the slip to Surveyor Ilse Varrick at the Millwater camp")],
        "It's her own hand on it. She'll know it the moment she sees it.",
        "That's my survey, my hand and my readings, and somebody's used it as a list of what to cut.\n\nI measured "
        "those islands honestly, and I wrote down which anchors were weakest because I thought someone would shore "
        "them up. I'll write to the council tonight, and I'll sign it, and they can post me to the Firmament if they "
        "like."))
    A(Q("tfx_the_anchor_pit", "The Anchor Pit", REEVE, 29, 29, "Anchor",
        "The clearance order says the anchor crystal from each of those farms is to be delivered to the yards, and the "
        "yards are cutting down round the fallen farm's anchor in a spiral, and at the bottom is the Anchor Root. "
        "Master Sapper Venna Crale runs the works, and she's cutting that root out whole. If it comes out, everything "
        "tied to it goes, and Bracewell's tied to it. Go down the works under the Anchor Yards into the Anchor Pit, and "
        "stop her before she cuts it through.",
        [boss("Master Sapper Venna Crale", PIT)],
        "She'll cut the root through sooner than give it up. Don't let the fight run long.",
        "The saws are stopped, and the root's still holding, and the Plumbwarden says the chalk didn't move this "
        "morning for the first time in a year.\n\nShe had her orders on her, under the Admiralty's anchor seal, and "
        "they say where the crystal was going: the drydocks, for the keels of the new fleet. Bracewell's safe for "
        "now. The Admiralty isn't going to stop, and someday somebody will have to go and ask them why.",
        zone=TOWN, elite=True, requires_quests=["tfx_the_clearance_order", "tfx_salvage_by_order"]))
    A(Q("tfx_the_chalk_holds", "The Chalk Holds", PLUMB, 29, 29, "Plumbwarden's",
        "I read the Plumb at dawn this morning, the way my family's read it every morning for six hundred years, and "
        "the line hadn't moved. It's the first morning in a year it hasn't. I chalked it on the board, and then I "
        "chalked it again to be sure, and then I sat down on the step and laughed like a fool. The Reeve should hear "
        "it from me, not from the board. Take her this morning's reading.",
        [deliver("tfq_dawn_reading", "Take the dawn reading to Reeve Hester Dunmore")],
        "Tell her it's in my hand, and I didn't round it.",
        "The line held, in Ossian's hand, and he's underlined it twice.\n\nWe'll bring in the harvest this year. The "
        "families on the Stilts are talking about going home to the Pasture in the spring, cold side and all. If "
        "you're ever in the Fields again, there's a bed at the Level Best, and there always will be.",
        grant_items=carry("tfq_dawn_reading", "The Dawn Reading", "A slate with this morning's plumb reading chalked "
                          "on it, underlined twice in the Plumbwarden's hand."),
        turn_in_npc_id=REEVE, zone=TOWN, requires_quests=["tfx_the_anchor_pit"]))
    A(Q("tfx_west_into_the_storm", "West into the Storm", TOBIN, 29, 29, "Tobin's",
        "There's a span off the west edge of the Fields that nobody from Bracewell has crossed in three years, because "
        "the storm on the far side of it never lifts. A man came over it yesterday, soaked to the bone and singed down "
        "one sleeve, and he said there's a town out there called Rodhaven that lives under lightning rods. He left "
        "a coil of good Bracewell rope for the stormwarden who pulled him off the Breakwater, because he'd promised "
        "him one. I can't leave the gate, and he's gone on down the stair. Take the rope over the west span to the "
        "stormwarden for him.",
        [deliver("tfq_coil_of_rope", "Take the coil of rope over the west span to the stormwarden on the Breakwater")],
        "You'll be wet from the first step, so keep the rope under your coat if you'd like it to arrive dry.",
        "Is that Bracewell rope? He remembered, then, and he sent it with you.\n\nYou've walked into the Stormbelt, and "
        "it's going to rain on you every minute you're here. Rodhaven's along the Breakwater, under the rods, and "
        "it's the only dry roof for a long way.",
        grant_items=carry("tfq_coil_of_rope", "Coil of Bracewell Rope", "A tight coil of tarred rope with the "
                          "ropewright's knot on the end. It's the best rope anyone's seen out here in years."),
        zone=TOWN, turn_in_npc_id="sb_stormwarden", requires_quests=["tfx_vultures_on_the_lines"]))
    return out
