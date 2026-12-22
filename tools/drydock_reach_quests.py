"""
The Drydock Reach's quests (40-47): the March road in, Ribhold, the Felling and the Hollow Bole, the Long Slips, the
Breakers' Yard and the Ballast Hold, the Foundry and the Slag Run, the Admiralty Academy, and the Great Slip, where the
Rootcutter sits in her cradle over the Admiralty Yards. Read by tools/build_drydock_reach_quests.py, which holds them to
every rule before anything is written. The brief is the project doc claude/caelora_24_48_brief.md; the writing bar is
the giver talking, first person, five or six sentences, a short accept beat that adds something, and a turn-in that
reacts and moves the story.

Kyle, 15 Dec 2026: "Hulls in the sky", "The yard workers", "Two wings". The town belongs to the shipwrights who build
the Admiralty's warships, and they're starting to ask what the ships are for.

THE STORY
  THE ROAD IN (40). The March's road ends at the Timberyards, where Tally Clerk Prudence Holt counts every log down to
    the slips and the Gnawers steal half of them. Her tally takes you to Ribhold.
  RIBHOLD (40-41). The town inside the hull that never launched. Steward Wynn Farrow speaks for the Keel Guild; the
    tallyman knows the wages are short; the old man who laid the town's keel knows why it was never finished. The
    Admiralty keeps one man in town behind the only gold door, and he pays the wages.
  THE FELLING (40-42). The last windwood on the Reach, ordered down for keels. The forest isn't going quietly, and the
    biggest tree of all fell on its own, hollow, with something living in its root ball.
  THE LONG SLIPS (41-43). Eight hulls on eight slips, more than any war the crews remember ever needed, and the
    Admiralty has ordered eight more.
  THE BREAKERS' YARD (42-44). The breakers cut up old hulls for their fittings. The salvagers in the yard aren't the
    breakers, and the hulls they're stripping aren't old: they're the merchant houses' ships, seized by Admiralty order.
    Their salvage-master holds a condemned hull's ballast hold, and his ledger says who pays him.
  THE FOUNDRY (43-44). Where the plate's poured and the Thunderwell's charged crystal comes in. The slag's got up and
    walked, and at the bottom of the drains something's grown in the casting pit.
  THE ACADEMY (44-45). The officers who'll sail what Ribhold builds. The porter hears what's taught through the gate,
    and the cadets' charts say what the fleet's for: the World Tree.
  THE GREAT SLIP (45-47). The flagship, the Rootcutter, her engine already burning the Tilting Fields' anchors. The
    Keel Guild decides she mustn't sail, and someone has to go into the Admiralty Yards under her. Word goes to Halcyon
    Rest, to the lancer who walked off the parley, whose brother keeps the Rootcutter's cradle.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only. Earth only in speech.
Nobody here says who built the islands with whom.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

DR = "drydock_reach"
TOWN = "ribhold"
BOLE = "hollow_bole"
HOLD = "ballast_hold"
SLAG = "slag_run"

# ---- Ribhold (the hub)
WYNN, ELIAS, JOSIAH, ADAIR = "rb_guild_steward", "rb_old_wright", "rb_tallyman", "rb_wright"
LUCAN, SABINE, MAUDIE, AMBROSE = "rb_overseer", "rb_riveter", "rb_innkeeper", "pt_ribhold_cook"
LINNET, ROSALIND, MATEO, IONE = "pt_ribhold_herbs", "rb_bunkmother", "rb_earthborn", "rb_sailmaker"
CORIN, OTTILIE, BRAM = "rb_trainer", "rb_bow_warden", "rb_skymaster"
# ---- out in the yards
PRUDENCE, GARTH, ODETTE, SILAS = "yd_tally_clerk", "yd_feller_boss", "yd_slipmaster", "yd_breaker_foreman"
AGNES, NELL, ULRIC = "yd_founder", "yd_academy_porter", "yd_dockwarden"
# ---- on the Celestial Expanse, where the word goes at the end
DACE = "ce_deserter"

HUB_GIVERS = {WYNN, ELIAS, JOSIAH, ADAIR, LUCAN, SABINE, MAUDIE, AMBROSE, LINNET, ROSALIND, MATEO, IONE, CORIN,
              OTTILIE, BRAM}
#: the Aetherians pay the Aetherians; the Earthborn pay nobody
AETHERIAN_GIVERS = HUB_GIVERS - {MATEO} | {PRUDENCE, GARTH, ODETTE, SILAS, AGNES, NELL}


def k(target, n, zone=DR):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=DR, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Lumber Bark-Chewer": [("ddq_chewer_meat", "Bark-Chewer Meat", "A pale slab of beetle meat that smells of "
                            "sawdust and sap. Fried in butter, the crews swear it tastes of crab.")],
    "Breakyard Salvager": [("ddq_sailcloth", "Stolen Sailcloth", "A folded length of sailcloth with the Keel Guild's "
                            "stitch along one edge, taken from the loft and never paid for.")],
    "Slip Enforcer": [("ddq_drawing_tube", "A Sealed Drawing Tube", "A leather tube under the Admiralty's seal, "
                       "holding a fitting drawing that the Guild was never meant to read.")],
    "Academy Cadet": [("ddq_lesson_notes", "A Cadet's Lesson Notes", "A few pages of notes in a careful young hand: "
                       "landing troops on a broad branch, holding a bridge of living wood, burning a canopy from "
                       "above.")],
}
STARTER_DROPS = {
    "Academy Storm-Caller": [("ddq_cadets_chart", "A Cadet's Chart", "A chart of something enormous drawn in "
                              "rings, like a cross-section of a tree, with a settlement marked on its middle tier and "
                              "the words FIRST OBJECTIVE underlined twice.", 0.15)],
}
STARTER_IDS = {"ddq_cadets_chart": "ddx_the_cadets_chart"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=DR, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
SPINE_MIDDLE = (115, 100)       # the middle of the Long Slips, where you can see every hull at once
CONDEMNED = (132, 38)           # beside the merchant hull in the Breakers' Yard
KEEL_NAME = (140, 192)          # the Great Slip, under the flagship's stern
STERN_POST = (20, 42)           # Ribhold's stern, where the keel was first laid


def build():
    out = []
    A = out.append

    # ============================================================================== THE ROAD IN (40)
    A(Q("ddx_lumber_thieves", "Lumber-Thieves", PRUDENCE, 40, 40, "Prudence's",
        "Every log that comes off the Felling gets counted here before it goes down to the slips, and every night the "
        "count comes up short. The Gnawer Lumber-Thief comes up out of the stacks after dark and carries the planks "
        "off whole, and I don't know where they take them. The Admiralty blames the crews for the shortfall, and the "
        "crews get docked for it. I'd like the count to be right for once. Clear the lumber-thieves out of the "
        "Timberyards.",
        [k("Gnawer Lumber-Thief", 8)],
        "They nest under the oldest stacks, so start with the ones that haven't moved in a month.",
        "The count was right this morning, to the plank, for the first time this season.\n\nYou'll want a bed, and "
        "the Guild will want to know who you are. Let me write you into the tally before you go.",
        nxt="ddx_counted_in"))
    A(Q("ddx_counted_in", "Counted In", PRUDENCE, 40, 40, "Prudence's",
        "Everyone who works the Reach is in a tally somewhere, and the Keel Guild keeps the one that matters. I've "
        "written you into mine, and I'd like Steward Wynn Farrow to see it, because she'll want to know who's been "
        "doing the Guild's work for nothing. Ribhold's at the root of the Long Slips, east along the spine, up the "
        "gangway into the old hull. Take her my tally. She'll find you a bunk.",
        [deliver("ddq_prudences_tally", "Take Prudence's tally to Steward Wynn Farrow in Ribhold")],
        "If the bow-warden asks, tell her Prudence sent you, and she'll let you up.",
        "Prudence's hand, and she's written a line about you at the bottom that I don't see her write often.\n\n"
        "Welcome to Ribhold. You're standing inside the biggest hull the Reach ever laid, and the only one that never "
        "went down the slip. I'll explain that, and a good deal else, if you stay.",
        grant_items=carry("ddq_prudences_tally", "Prudence's Tally", "A page torn from the Timberyards' tally book, "
                          "every log of the day counted, with a line about you at the bottom."),
        turn_in_npc_id=WYNN))
    A(Q("ddx_runaway_haulers", "Runaway Haulers", OTTILIE, 40, 41, "Ottilie's",
        "The Runaway Log-Hauler is a construct the Admiralty sent to haul timber, and some of them stopped answering "
        "their crews and kept hauling. They drag whole stacks off the Timberyards and drop them wherever they stop, "
        "and two of them have tried to come up my gangway. I've watched this bow for twenty years and I've never had "
        "to hold it against a machine. Go down to the Timberyards and break the runaway haulers.",
        [k("Runaway Log-Hauler", 6)],
        "Hit them in the haul arm. Without it, they'll just stand there and hum.",
        "Nothing came up the gangway last night, and I slept the whole watch through, which I'm not supposed to "
        "admit.\n\nThank you. The Admiralty would've sent more haulers to fetch the broken ones. You saved us that, "
        "too.",
        zone=TOWN))

    # ============================================================================== RIBHOLD (40-41)
    A(Q("ddx_eight_hulls", "Eight Hulls", WYNN, 40, 41, "Wynn's",
        "I speak for the Keel Guild, and the Guild builds what the Admiralty orders. We always have, and we've always "
        "been proud of it. This year they've ordered more hulls than the Reach has ever laid at once, and they won't "
        "say why, and the crews have started to ask me. I'd like someone who isn't Guild to see it with fresh eyes. "
        "Go out to the middle of the Long Slips, where you can see every cradle, and count what's on them.",
        [explore(*SPINE_MIDDLE, "Stand in the middle of the Long Slips and count the hulls in their cradles")],
        "Count the ones that are only ribs as well. They're hulls too, or they will be.",
        "There are eight, and every one of them is a warship. You've counted what I've been counting.\n\nAnd the Admiralty's "
        "ordered eight more for the spring. There hasn't been a war in the sky in a hundred years. You don't build "
        "sixteen warships for a war you aren't planning.",
        zone=TOWN))
    A(Q("ddx_docked_pay", "Docked Pay", JOSIAH, 40, 41, "Josiah's",
        "I keep the Guild's tallies, which means I know what every crew's earned and what they've been paid, and the "
        "difference is getting larger. The Admiralty's Slip Enforcer walks the spine with an iron cosh, and every time "
        "a crew falls behind, the enforcer docks a day's pay on the spot. Nobody's allowed to argue. The crews can't "
        "fight them, because the Guild would lose its charter. You're not Guild. Go out on the Long Slips and deal "
        "with the slip enforcers.",
        [k("Slip Enforcer", 6)],
        "They work in pairs, and the second one's always waiting behind the gantry posts.",
        "No pay was docked on the spine today, not a copper, and three crews came to my table to ask why.\n\nI told "
        "them the enforcers had a bad day. The numbers don't lie, but I've learned when to round them.",
        zone=TOWN))
    A(Q("ddx_gulls_in_the_frames", "Gulls in the Frames", ROSALIND, 40, 41, "Rosalind's",
        "There are six hundred bunks between these frames, and the hull's open to the sky, so the gulls come straight "
        "in. The Timberyard Gull nests on the log stacks and comes up here to steal, and it'll take bread out of a "
        "sleeping man's hand. Last night one took a riveter's spectacles, and he can't work without them. I can't "
        "keep the gulls out of a hull with no sides. Go down to the Timberyards and thin the timberyard gulls.",
        [k("Timberyard Gull", 8)],
        "They nest on top of the stacks, so look for the ones with something shiny in the nest. That's a gull that's been in the bunks.",
        "There wasn't a gull in the bunks last night, and the riveter's spectacles came back, found in a nest on the "
        "Timberyards.\n\nHe asked me to thank whoever it was. I told him it was you, and he's going to buy you a "
        "drink, so let him.",
        zone=TOWN))
    A(Q("ddx_bark_chewer_stew", "Bark-Chewer Stew", AMBROSE, 40, 41, "Ambrose's",
        "I feed three shifts a day out of one kitchen, and the Admiralty's sent us salt pork for a month, which is "
        "about as much as anybody can stand. The Lumber Bark-Chewer is a beetle the size of a dog that lives in the "
        "timber stacks, and the crews swear its meat tastes of crab when it's fried. I'd like to find out if they're "
        "right. Go down to the Timberyards and bring me bark-chewer meat.",
        [fetch("ddq_chewer_meat", 6)],
        "Cut it from the tail. The front end tastes of whatever it ate last, and that's usually varnish.",
        "It does taste of crab. I don't know how, and I've decided not to ask.\n\nThe crews will eat well tonight. "
        "If you're in the Dry Berth at the second bell, there'll be a bowl with your name on it.",
        zone=TOWN))
    A(Q("ddx_the_keel_i_laid", "The Keel I Laid", ELIAS, 40, 41, "Elias's",
        "I laid this keel forty years ago, when I was younger than most of the crews out there now. The Admiralty "
        "wanted the biggest ship the sky had ever seen, and we gave them her frames, and then one morning the work "
        "stopped and nobody would tell us why. The crews moved in because the hull was there and the bunks weren't. "
        "I've never been back to the stern post where I drove the first spike. Go and stand there for me, and tell me "
        "if my mark's still on it.",
        [explore(*STERN_POST, "Find the old wright's mark on Ribhold's stern post", zone=TOWN, radius=3)],
        "It's an E and an M, cut deep, about knee height. I was kneeling when I did it.",
        "It's still there, after forty years. I thought the crews would have carved over it by now.\n\nI'll tell you what "
        "nobody told us. The money went to the Academy that year, to train officers for ships we hadn't built. I "
        "think they knew then what they're doing now, and they've just been waiting.",
        zone=TOWN))
    A(Q("ddx_the_pay_chest", "The Pay Chest", LUCAN, 40, 41, "Lucan's",
        "I'm the Admiralty's representative in Ribhold, and part of that's paying the Timberyards their wages. I'd "
        "carry it down myself, but the crews have taken to standing round me when I go out, and it slows the work. "
        "You're not one of them, and you're not one of us, so nobody will mind you. Take the pay chest to Tally Clerk "
        "Prudence Holt on the Timberyards. It's sealed, so there's no need to count it.",
        [deliver("ddq_pay_chest", "Take the Admiralty's pay chest to Tally Clerk Prudence Holt on the Timberyards")],
        "Don't open it. The seal's the Admiralty's, and breaking it would be very hard to explain.",
        "It's sealed, and it's heavy enough, and it's short by a third. I don't need to count it, I can tell by the weight.\n\nHe "
        "sends it with you so there's nobody for me to argue with. That's clever of him. Tell the tallyman in Ribhold "
        "what I said, because he'll want it in his book.",
        grant_items=carry("ddq_pay_chest", "The Admiralty's Pay Chest", "A small iron chest under the Admiralty's "
                          "anchor seal. It's lighter than a month's wages for a whole yard ought to be."),
        zone=TOWN, turn_in_npc_id=PRUDENCE))

    # ============================================================================== THE FELLING (40-42)
    A(Q("ddx_the_last_windwood", "The Last Windwood", GARTH, 41, 41, "Garth's",
        "This is the last windwood on the Reach, and the Admiralty wants every tree of it for keels. My grandfather "
        "planted half of these, so I'm slow with the saw, and I'm not ashamed of it. The forest knows what we're "
        "doing. The Windwood Treant comes up out of the stumps at night and pulls the camp's saws apart, and two of "
        "my fellers are in the herbalist's care. I hate it, and it's still my crew. Drive the windwood treants back "
        "from the camp.",
        [k("Windwood Treant", 6)],
        "They don't like fire, but the Admiralty doesn't like us burning the timber, so you'll have to use a blade.",
        "The saws were whole this morning, and my fellers went back to work.\n\nI don't feel good about it. The "
        "trees were only doing what I'd do, if somebody came for my family with a saw."))
    A(Q("ddx_sap_wraiths", "Sap-Wraiths", GARTH, 41, 42, "Garth's",
        "When a windwood's cut, the sap runs out of the stump for a day and a night, and some of it gets up and walks. "
        "The Felling Sap-Wraith is what my grandfather called the tree's anger, and it's scalding hot, and it sticks. "
        "One of them caught a feller across the back yesterday, and he'll carry the burn for the rest of his life. "
        "They come out of the fresh stumps. Go into the Felling and put the sap-wraiths down before they find someone "
        "else.",
        [k("Felling Sap-Wraith", 6)],
        "Stay out of the sap on the ground. It's the same stuff, and it'll hold your boots like glue.",
        "There were no burns today, and the herbalist sent up a jar of salve in case.\n\nThere's something else I need to tell "
        "you. The biggest windwood on the Reach fell on its own last spring, before we ever got a saw to it, and it's "
        "hollow, and the wraiths are coming out of it. Tell the herbalist in Ribhold, would you? The burns all "
        "come from it, and she ought to know."))
    A(Q("ddx_grandfather_pith", "Grandfather Pith", LINNET, 42, 42, "Linnet's",
        "Garth says the biggest windwood on the Reach came down at the Felling's foot before anyone could cut it, and "
        "it's hollow from end to end. The fellers call what lives in its root ball Grandfather Pith, and every "
        "sap-wraith that's burned one of them crawled out of that trunk. The rot's spreading into the trees round it, "
        "and the salve I make can only cool what's already burning. I'd rather nobody got burned at all. Go into the "
        "Hollow Bole at the Felling's foot and kill Grandfather Pith.",
        [boss("Grandfather Pith", BOLE)],
        "When it breathes out, the whole root ball fills with spores, so get clear of the tangle before you're breathing them.",
        "Garth sent word that it's quiet in there now, quiet like a forest ought to be.\n\nHe's taking what's left "
        "of that tree for the Guild's hall, not for a keel. I think some of it ought to stay on the Reach, and so "
        "does he.",
        zone=TOWN, elite=True, requires_quests=["ddx_sap_wraiths"]))
    A(Q("ddx_gale_hawks", "Gale-Hawks", CORIN, 40, 41, "Corin's",
        "I train the crews to look after themselves, because nobody else out here will. The Felling Gale-Hawk hunts "
        "the open ground the fellers have cleared, and it's learned that a man up a ladder can't fight back. It "
        "doesn't eat them, it just knocks them off, which is somehow worse. I've lost two good fellers to broken legs "
        "this month. Go into the Felling and thin out the gale-hawks.",
        [k("Felling Gale-Hawk", 8)],
        "Watch the sky, not the trees. They stoop from straight above, and you'll only see the shadow.",
        "The fellers went up their ladders today without looking over their shoulders, and nobody fell.\n\nI'll "
        "tell the crews you did it. They'll ask you to teach them how, and you'll say no, because that's my job.",
        zone=TOWN))
    A(Q("ddx_burn_salve", "Burn Salve", LINNET, 40, 41, "Linnet's",
        "Every bunkhouse roof in Ribhold has a box of herbs on it, and I tend them all, and none of them are enough "
        "for the burns coming in from the Felling. The sap-wraiths' sap sticks to the skin and keeps burning, and "
        "the only cure is more of the same sap, once the anger's gone out of it. I need it from a "
        "Felling Sap-Wraith that's been put down. Go into the Felling and bring me sap, and I'll make a salve the "
        "fellers can carry.",
        [k("Felling Sap-Wraith", 5)],
        "Let it cool before you touch it. A minute is enough, and a minute's a long time when you're burning.",
        "That's enough for a jar for every feller on the Felling, and one for Garth, who won't use it.\n\nI'll "
        "send them up tonight. Thank you. Burns are the worst thing I treat, because they hurt the whole time they "
        "heal.",
        zone=TOWN))

    # ============================================================================== THE LONG SLIPS (41-43)
    A(Q("ddx_constructs_on_the_slips", "Constructs on the Slips", ADAIR, 41, 42, "Adair's",
        "Every hull on the Long Slips came off my drawing board, and for thirty years they were built by Guild crews. "
        "This year the Admiralty sent the Hull Construct, and they work through the night, and they don't ask "
        "questions, which I think is the point. They've started shoving the crews off the scaffolds when they get in "
        "the way. I won't have my people hurt by a machine that's taking their work. Go out on the Long Slips and "
        "break the hull constructs.",
        [k("Hull Construct", 6)],
        "Their joints are the weak point. A construct that can't bend can't lift a frame.",
        "The crews worked the slips today with nobody shoving them, and they finished a frame ahead of the "
        "constructs.\n\nThat's the Guild's pride, and it matters more than I can explain. There's something I'd "
        "like you to look at, though, now the constructs aren't watching.",
        zone=TOWN, nxt="ddx_the_drawings"))
    A(Q("ddx_the_drawings", "The Drawings", ADAIR, 42, 42, "Adair's",
        "I draw the hulls, but I don't draw the fittings any more. The Admiralty sends those already drawn, and the "
        "Slip Enforcer carries them out to the cradles under seal. Last week one of the crews saw a drawing for a "
        "fitting that wasn't a gun and wasn't a sail, and the enforcer took it off him before he could read it. I'd "
        "like to read it. Go out on the Long Slips, take the drawings off the slip enforcers, and bring them to me.",
        [fetch("ddq_drawing_tube", 4)],
        "They keep the drawings in a leather tube on the belt. Bring me the tube, and don't open it in the open.",
        "They're troop decks, with hammocks for two hundred, racks for pikes, and a drop-door under the keel.\n\nThose aren't "
        "warships, they're troop carriers. You don't land troops on a sky island. You land them on something big "
        "enough to walk on, and I can't think of anything big enough but one.",
        zone=TOWN, requires_quests=["ddx_eight_hulls"]))
    A(Q("ddx_repair_drones", "Repair Drones", ODETTE, 41, 42, "Odette's",
        "Eight slips, eight hulls, and every one of them due before the season turns. The Slip Repair Drone was sent "
        "to weld the seams, and it does, and then it goes back and welds the scaffolds to the hulls as well, so the "
        "crews can't get them down. I've lost a day on every slip this week cutting scaffolds loose. Go out on the "
        "spine and bring the slip repair drones down.",
        [k("Slip Repair Drone", 6)],
        "They fly low over the cradles. Throw something at one and the rest'll come to see what happened.",
        "The scaffolds came down this morning, every one of them, and I got my day back.\n\nI shouldn't be glad. "
        "Every day I get back is a day sooner those hulls are finished, and I'm starting to wish they never were."))
    A(Q("ddx_storm_hawks_in_the_rigging", "Storm-Hawks in the Rigging", IONE, 42, 43, "Ione's",
        "The sails on a ship that flies on crystal aren't really sails, but they steer, and every one of them is "
        "stitched in this hull. The Slip Storm-Hawk nests in the rigging on the finished hulls, and it shreds the "
        "sails to line the nest. I've stitched the same mainsail three times this month. I'd rather stitch it once "
        "and have it stay stitched. Go out on the Long Slips and clear the storm-hawks out of the rigging.",
        [k("Slip Storm-Hawk", 6)],
        "They come down out of the rigging when they hear a needle, so you'll hear them before you see them.",
        "The mainsail held all day, and the hawks are gone from the rigging.\n\nI'll be honest with you. I've "
        "started stitching slower. Every sail I finish takes one of those hulls closer to wherever they're going.",
        zone=TOWN))
    A(Q("ddx_a_riveters_hammer", "A Riveter's Hammer", SABINE, 42, 42, "Sabine's",
        "The flagship took my hand when a plate came loose off the gantry, and the Admiralty sent me a letter and a "
        "month's pay. I've still got my old riveting hammer, the one I used with both hands. Master Founder Agnes "
        "Coldridge on the Foundry poured the plate that fell, and she wrote to me when it happened, which the Admiralty "
        "never did. I'd like her to have the hammer. Take it to her on the Foundry, east along the spine.",
        [deliver("ddq_riveting_hammer", "Take Sabine's riveting hammer to Master Founder Agnes Coldridge on the Foundry")],
        "Tell her I don't blame her. She'll know what I mean.",
        "That's Sabine's hammer. I'd know the grip anywhere.\n\nThat plate was poured right, I'd stake my life on it, and "
        "somebody loosened it on the gantry to make the deadline. I'll hang this over my furnace, and every time I "
        "look at it, I'll remember who's paying for the hurry.",
        grant_items=carry("ddq_riveting_hammer", "Sabine's Riveting Hammer", "A heavy riveting hammer worn smooth by "
                          "two hands, the grip wrapped in leather and the head nicked from twenty years of plate."),
        zone=TOWN, turn_in_npc_id=AGNES))

    # ============================================================================== THE BREAKERS' YARD (42-44)
    A(Q("ddx_not_our_breakers", "Not Our Breakers", SILAS, 42, 43, "Silas's",
        "We take the old hulls apart for their fittings, and every breaker in this yard is Guild. The Breakyard "
        "Salvager isn't. They came over the north end a month ago with cutting hooks, and they strip a hull in a "
        "night and carry the fittings off somewhere we never see. Nobody hired them that I know of, and nobody's "
        "stopped them either, which is what bothers me. Clear the breakyard salvagers out of my yard.",
        [k("Breakyard Salvager", 8)],
        "They work at night and sleep inside the hulls by day, so you'll want to check the holds before the deck.",
        "The yard's ours again, for now, and my breakers went back to work.\n\nThe hulls they were stripping, "
        "though. Go and look at the big one at the east end, and tell me what's painted on her bow."))
    A(Q("ddx_the_names_on_the_bows", "The Names on the Bows", SILAS, 43, 43, "Silas's",
        "The breakers get the old hulls, the ones that are too tired to fly. The salvagers have been stripping a "
        "different kind. The big hull at the east end of my yard came in last month under an Admiralty seal, "
        "condemned, and she isn't old. She's barely been flown. Go and stand beside her, and read the name and the "
        "house mark on her bow, because I'd like to be told I'm wrong.",
        [explore(*CONDEMNED, "Read the name and the house mark on the condemned hull's bow")],
        "The paint's scraped, but the carving under it isn't. Run your hand over it if you have to.",
        "She's a merchant house's ship. She isn't a warship, not even an old one. She's a working ship that somebody owned.\n\nThe "
        "Admiralty's seizing ships, then, and condemning them so they can strip them. The salvage-master who runs "
        "that crew holds a hull in the north of the yard. Tell the steward in Ribhold. She'll want to know before "
        "anyone else does.",
        requires_quests=["ddx_not_our_breakers"]))
    A(Q("ddx_scrap_brutes", "Scrap Brutes", LUCAN, 42, 43, "Lucan's",
        "The Breakers' Yard is the Guild's business, and the Guild's managing it badly. The Scrap Brute carries off "
        "fittings the Admiralty has already paid for, and every one that goes missing comes out of the Reach's "
        "budget, which means it comes out of the wages. I'd rather it didn't. I'm told you're good at this sort of "
        "thing. Go to the Breakers' Yard and deal with the scrap brutes.",
        [k("Scrap Brute", 6)],
        "I don't need to know how you do it, and I'd prefer not to.",
        "The fittings are back on the inventory, and the budget balances, which is all I've ever asked of "
        "anyone.\n\nThe Guild thinks I'm the enemy, you know, and I'm not. I'm the one who makes sure there's a budget "
        "at all.",
        zone=TOWN))
    A(Q("ddx_lookouts", "Lookouts", MATEO, 42, 43, "Mateo's",
        "I ran cranes in the port at Valparaiso before I woke up on a sky island, so the Guild sends me up the "
        "Breakers' cranes when they need rigging. The Breakyard Lookout sits on top of the hulls with a crossbow, "
        "and every time I go up a crane, he takes a shot at me. In Valparaiso, the worst I had to worry about was "
        "the wind. Go to the Breakers' Yard and get the lookouts off the hulls.",
        [k("Breakyard Lookout", 6)],
        "They whistle before they shoot, and when you hear it, you'll want something made of metal between you.",
        "I went up the big crane this morning and nobody shot at me.\n\nI sat at the top for an hour afterwards, "
        "just looking at the sky. It's not the sea, but from up there it's close enough.",
        zone=TOWN))
    A(Q("ddx_the_ballast_hold", "The Ballast Hold", WYNN, 44, 44, "Wynn's",
        "Silas told me what's painted on that bow, and I believe him, and I wish I didn't. The salvagers work for "
        "someone, and the someone runs them out of a condemned hull in the north of the Breakers' Yard, down in her "
        "ballast hold. The crews call him Salvage-Master Idris Kade, and they say he keeps a ledger of every hull he's "
        "stripped and who paid him for it. I need that ledger. Go into the Ballast Hold, kill Salvage-Master Idris "
        "Kade, and bring me whatever he's written down.",
        [boss("Salvage-Master Idris Kade", HOLD)],
        "He'll try to chain you to the keel. If he does, cut the chain before you cut him.",
        "That's his ledger. It lists every merchant house in Caelora and every ship they owned, seized and stripped, and "
        "the money paid out for it under the Admiralty's anchor seal.\n\nThey're not building a fleet from scratch. They're "
        "taking everything that flies. I'm going to call the Guild together, and I'd like you there when I do.",
        zone=TOWN, elite=True, requires_quests=["ddx_the_names_on_the_bows"]))
    A(Q("ddx_scrap_divers", "Scrap-Divers", JOSIAH, 42, 43, "Josiah's",
        "The Gnawer Scrap-Diver comes up through the Breakers' Yard and chews through the old hulls from the inside, "
        "and they've started on the keels of the new ones too. The breakers have found tooth marks on three of the "
        "Long Slips' keels this week. A keel that's been chewed won't hold a full crew, and nobody would know until "
        "it gave way. I don't care much for the Admiralty's ships, but I care about the crews who'll fly them. Clear "
        "the scrap-divers out of the Breakers' Yard.",
        [k("Gnawer Scrap-Diver", 8)],
        "They come up wherever the ground's softest, so look under the scrap heaps first.",
        "There were no new tooth marks this morning, and the three keels are being mended.\n\nThe Gnawers are everywhere on "
        "these islands, aren't they. The breakers say they're coming up from further down every year.",
        zone=TOWN))

    # ============================================================================== THE FOUNDRY (43-44)
    A(Q("ddx_slag_up_and_walking", "Slag Up and Walking", AGNES, 43, 43, "Agnes's",
        "Every plate and every rivet on the Long Slips was poured here, and the furnaces haven't gone cold in two "
        "years. The slag's been piling up faster than we can cart it off, and some of it's got up and started "
        "walking. The Foundry Slag-Crawler drags itself out of the heaps at night and crawls into the casting floor, "
        "and anything it touches comes out scrap. I can't pour plate on a floor full of molten crabs. Clear the "
        "foundry slag-crawlers off the Foundry.",
        [k("Foundry Slag-Crawler", 8)],
        "They cool as they die, so don't stand on one till it's gone grey.",
        "We had a clean pour this morning, the first all week, and every plate came out true.\n\nThe slag's getting "
        "worse, though, and it's coming up out of the drains under the Foundry. There's something down there "
        "that's feeding it."))
    A(Q("ddx_spatter", "Spatter", LINNET, 43, 44, "Linnet's",
        "Half the burns I see now come off the Foundry, not the Felling. The Foundry Spatter is a gobbet of molten "
        "metal that's thrown itself out of a crucible and kept going, and it bursts when it's struck, and it burns "
        "whoever's nearest. The founders can't wear enough leather to stop it. I've run out of salve twice this week. "
        "Go to the Foundry and put the spatter out before it reaches anyone else.",
        [k("Foundry Spatter", 6)],
        "Strike it from as far away as you can. If it bursts on you, come straight to me and don't wait.",
        "Nobody came in burned from the Foundry today, which hasn't happened since the summer.\n\nAgnes sent a "
        "note to say thank you, and a bar of copper for the herb boxes. I don't know what to do with a bar of copper, "
        "but I'll find something.",
        zone=TOWN))
    A(Q("ddx_clinkerhide", "Clinkerhide", ROSALIND, 44, 45, "Rosalind's",
        "Two of my bunks have been empty for a week. They were drain-keepers on the Foundry, and they went down the "
        "Slag Run to see what's feeding the slag, and they didn't come up. Agnes says the drains all run together "
        "into the old casting pit at the bottom, where the slag never cools, and the founders call what's grown in "
        "it Clinkerhide. Every slag-crawler on the Foundry comes up the drains from where it lies. Go down the Slag "
        "Run and kill Clinkerhide, and if you find my two, bring me something of theirs.",
        [boss("Clinkerhide", SLAG)],
        "It'll try to encase you in cooling slag. Keep moving, and don't let it set round your feet.",
        "A drain-keeper's whistle, and a tally token with a bunk number on it. That's enough for me to tell their "
        "families something true.\n\nAgnes sent word that the drains ran cool this morning. She says the "
        "Thunderwell's crystal is poured into the plate down there, and every bit of it goes to one ship on the Great "
        "Slip. I'll leave their bunks empty a while longer, I think.",
        zone=TOWN, elite=True, requires_quests=["ddx_slag_up_and_walking"]))
    A(Q("ddx_forge_golems", "Forge Golems", CORIN, 43, 44, "Corin's",
        "The Admiralty put the Forge Golem on the Foundry to stoke the furnaces through the night. Somebody forgot to "
        "tell them when to stop. They stoke till the furnaces crack, and when a founder tries to bank the fire, the "
        "golem knocks him away from it. I've trained the founders to fight, but you can't fight a furnace that's "
        "trying to burst. Go to the Foundry and put the forge golems down.",
        [k("Forge Golem", 6)],
        "They're slow, and the heat makes them slower. Let them chase you away from the furnaces.",
        "The furnaces were banked last night for the first time in a month, and nobody got hurt doing it.\n\nThe "
        "founders want to know if you'll come and teach them how you did it. I told them no, because that's my job.",
        zone=TOWN))
    A(Q("ddx_taskmasters", "Taskmasters", JOSIAH, 43, 44, "Josiah's",
        "The founders have their own enforcers now. The Foundry Taskmaster carries a searing rod, and when a founder "
        "slows down, the taskmaster brands him, and then docks his pay for the time he spends at the herbalist. I've "
        "got the numbers in my book, and I've got the burns in Linnet's. Neither of us can make it stop. Go to the "
        "Foundry and deal with the taskmasters.",
        [k("Foundry Taskmaster", 6)],
        "They stay near the furnaces where it's warm. Founders say they're always cold, and I believe it.",
        "There were no brands today. Linnet's book has a blank page, and so has mine, for the first time this season.\n\nI "
        "didn't think I'd ever be glad to see a blank page. That's the job, I suppose.",
        zone=TOWN))

    # ============================================================================== THE ACADEMY (44-45)
    A(Q("ddx_lesson_notes", "Lesson Notes", NELL, 44, 44, "Nell's",
        "The Admiralty Academy trains the officers who'll sail what Ribhold builds, and I keep the gate. I hear "
        "everything that's said through it, and the lessons have changed this year. They used to teach the cadets "
        "about storms and stars, and now they teach them how to land troops and hold a bridge. The Academy Cadet "
        "carries the lesson notes everywhere, and drops them when he's frightened. Bring me some of their notes, and "
        "I'll show the steward what they're being taught.",
        [fetch("ddq_lesson_notes", 5)],
        "They drill on the yards to the north of the gate. Wait till they've finished drilling, and they'll be tired.",
        "They're learning to land troops on a broad branch, hold a bridge of living wood, and burn a canopy from above.\n\nThat "
        "isn't a sky island, is it. Islands don't have branches. I'm going to take these to the steward myself, "
        "tonight, after the gate's shut."))
    A(Q("ddx_drill_walkers", "Drill Walkers", BRAM, 44, 45, "Bram's",
        "The skiffs come up the side of my tower and go wherever the Admiralty isn't looking, and lately that's been "
        "harder. The Drill Walker is a construct the Academy uses for gunnery practice, and the cadets have started "
        "practising on my skiffs. Nobody's been killed yet. I'd like it to stay that way. Go up to the Academy and "
        "break the drill walkers.",
        [k("Drill Walker", 6)],
        "They'll only fire when a cadet tells them to, so if you see a cadet, take him first.",
        "A skiff came in last night with no holes in her, and the pilot bought me a drink for it.\n\nI've been "
        "flying round the Academy for years. I never thought I'd have to fly round it this carefully.",
        zone=TOWN))
    A(Q("ddx_duelists", "Duelists", MAUDIE, 44, 45, "Maudie's",
        "The Dry Berth is the only inn in the Reach, so the cadets come down from the Academy to drink. The Academy "
        "Duelist is the worst of them. He picks a fight with the biggest riveter in the room, and then draws a "
        "sword on him, and the riveter can't draw back without losing the Guild its charter. Last week one of my "
        "regulars went home with his ear in his hand. Go up to the Academy and teach the duelists some manners.",
        [k("Academy Duelist", 6)],
        "Don't let them choose the ground. They're trained to fight on a parade ground, and they're worse anywhere "
        "else.",
        "There were no cadets in the Dry Berth last night, and the crews sang till the third bell.\n\nThe cadets will be back, "
        "I'm sure, but maybe they'll wipe their feet when they come. Your drink's on the house, every night you're in "
        "Ribhold.",
        zone=TOWN))
    A(Q("ddx_storm_callers", "Storm-Callers", BRAM, 44, 45, "Bram's",
        "The Academy Storm-Caller practises calling weather out over the drop, and when they get it wrong, the storm "
        "comes straight for my tower. I lost a skiff to one of their mistakes last week, and the pilot was lucky to "
        "jump. They're supposed to be learning to steer storms at an enemy, they say. I'd like to know which enemy. "
        "Go up to the Academy and put a stop to the storm-callers.",
        [k("Academy Storm-Caller", 6)],
        "When the air starts to taste of copper, one of them's calling. Find them before it breaks.",
        "The skies were clear over the tower all day, and the pilots flew without looking over their shoulders.\n\nOne of "
        "them dropped something, by the way. If you find a chart on a storm-caller, take it to the steward. The "
        "cadets don't draw maps of nothing.",
        zone=TOWN, requires_quests=["ddx_drill_walkers"]))
    A(Q("ddx_the_cadets_chart", "The Cadet's Chart", "item:ddq_cadets_chart", 45, 45, "Wynn's",
        "It's a chart of something enormous, drawn in rings like a cross-section of a tree. There's a settlement marked "
        "on its middle tier, and beside it someone's written FIRST OBJECTIVE and underlined it twice. A cadet drew "
        "this in a lesson, carefully, the way you draw something you've been told to learn. The Guild's steward in "
        "Ribhold is gathering everything the crews have found about what the fleet's for. Take her the chart.",
        [deliver("ddq_cadets_chart", "Take the cadet's chart to Steward Wynn Farrow in Ribhold")],
        "Fold it carefully. Somebody's going to want to look at it very closely.",
        "That's the World Tree, and that's the Great Settlement on its middle bough, and they've "
        "written FIRST on it.\n\nSixteen hulls full of troops, the merchant houses' ships, the Fields' anchors and "
        "the Thunderwell's crystal, all of it for this. We built it. The Guild built every plank of it.",
        zone=TOWN, turn_in_npc_id=WYNN))

    # ============================================================================== THE GREAT SLIP (45-47)
    A(Q("ddx_marines_at_the_bow", "Marines at the Bow", OTTILIE, 45, 46, "Ottilie's",
        "The Great Slip Marine came up my gangway last night, four of them, asking after the steward. They said "
        "they wanted a word, and they had irons on their belts. I told them she was asleep, and they said they'd come "
        "back. They come from the Great Slip, where the flagship sits, and they guard her day and night. Go down to "
        "the Great Slip and make sure the marines are too busy to come back.",
        [k("Great Slip Marine", 8)],
        "They fight in a shield line. Break one end and the whole line's got to turn.",
        "They didn't come back last night, and the steward slept, which she hasn't done in a week.\n\nI'll keep "
        "the bow. Whatever the Guild decides, nobody's taking the steward out of this hull while I'm on the gangway.",
        zone=TOWN))
    A(Q("ddx_bombardiers", "Bombardiers", CORIN, 45, 46, "Corin's",
        "The Slip Bombardier stands on the Great Slip's edge with a hand bombard, and he's been told to fire on "
        "anything that comes too close to the flagship. A Guild crew carrying timber came too close yesterday, by "
        "a yard or two, and one of them won't walk again. I train the crews to defend themselves, and there's no "
        "defending against a bombard from fifty paces. Go to the Great Slip and silence the bombardiers.",
        [k("Slip Bombardier", 6)],
        "They need a moment to reload. Close the distance while the smoke's still in the air.",
        "The crews carried timber past the Great Slip this morning, and nobody fired on them.\n\nThat's the third "
        "one of these you've done for me. If the Guild ever needs a drillmaster, I'm going to tell them it's you.",
        zone=TOWN))
    A(Q("ddx_sentinels", "Sentinels", SABINE, 45, 46, "Sabine's",
        "The Great Slip Sentinel stands round the flagship's cradle, and it's made of the same crystal as the plate I "
        "used to rivet. It doesn't sleep, it doesn't eat, and it doesn't let anyone near her who isn't on the "
        "Admiralty's rolls. I'd like to see her one more time, the ship that took my hand. I can't, with the "
        "sentinels there. Go to the Great Slip and break the sentinels round her cradle.",
        [k("Great Slip Sentinel", 6)],
        "Crystal cracks along the grain. Hit it where you can see the grain change, and it'll split.",
        "I went down last night and stood under her, where the plate fell.\n\nShe's beautiful, and I'd hoped she "
        "wouldn't be. It would be easier if she were ugly, given what she's for.",
        zone=TOWN))
    A(Q("ddx_flagship_hounds", "Flagship Hounds", MATEO, 46, 46, "Mateo's",
        "The Flagship Hound is a construct the Admiralty lets loose on the Great Slip at night, and it hunts anyone "
        "who isn't wearing an Admiralty badge. I went down to rig a crane on the Great Slip's edge, because the Guild "
        "asked me to, and one of them chased me up it and sat at the bottom till morning. I'm not going down there "
        "again with those things loose. Go to the Great Slip and put the flagship hounds down.",
        [k("Flagship Hound", 6)],
        "They track by smell. Stand downwind of the cradle and they won't know you're there till you're on them.",
        "I rigged the crane this morning and came back down it by the ladder, like a normal person.\n\nIn Chile, "
        "the dogs at the port were friendly. I miss that more than I thought I would.",
        zone=TOWN))
    A(Q("ddx_the_name_on_her_keel", "The Name on Her Keel", ELIAS, 46, 46, "Elias's",
        "I laid a keel forty years ago, and the Admiralty stopped the work before she was named. They've named this "
        "one already. The crews say it's carved on the flagship's stern, under the windows, and nobody who's read it "
        "will say it out loud in Ribhold. I'm too old to get past the sentinels. Go down to the Great Slip, stand "
        "under her stern, and read me her name.",
        [explore(*KEEL_NAME, "Stand under the flagship's stern on the Great Slip and read her name", radius=4)],
        "It'll be in gold. The Admiralty always puts the names in gold.",
        "They've named her the Rootcutter.\n\nThey named her for what she's for before they'd "
        "finished building her. Forty years ago they waited. This time, they aren't waiting.",
        zone=TOWN, requires_quests=["ddx_the_cadets_chart"]))
    A(Q("ddx_the_guild_decides", "The Guild Decides", WYNN, 46, 47, "Wynn's",
        "I called the Keel Guild together last night, in the hall at the stern, every crew on the Reach. I showed them "
        "Kade's ledger, and the cadet's chart, and I told them her name. They voted, and it wasn't close. No Guild hand will drive another "
        "rivet into the Rootcutter, and if the Admiralty finishes her with constructs and press-gangs, somebody has to "
        "go into the Admiralty Yards under the Great Slip and stop her ever leaving the cradle. Take the Guild's word "
        "to Slipmaster Odette Fairley on the spine. She knows the doors.",
        [deliver("ddq_guilds_word", "Take the Keel Guild's word to Slipmaster Odette Fairley on the Long Slips")],
        "It's signed by every crew boss on the Reach. Don't let the overseer see it before she does.",
        "Every crew boss on the Reach has signed it, with Wynn's name at the top. They really did it.\n\nThere are two doors under "
        "the Great Slip. The furnace hall on the west end goes down into the Admiralty's own slips, and the gangway "
        "at the flagship's foot goes up into the Rootcutter. Take a group, because the Admiralty won't let her go "
        "without a fight, and neither will her crew.",
        grant_items=carry("ddq_guilds_word", "The Keel Guild's Word", "A single sheet signed by every crew boss on "
                          "the Reach, under the Guild's old stamp: no Guild hand will finish the Rootcutter."),
        zone=TOWN, turn_in_npc_id=ODETTE,
        requires_quests=["ddx_the_ballast_hold", "ddx_the_name_on_her_keel"]))
    A(Q("ddx_word_to_the_rest", "Word to the Rest", WYNN, 47, 47, "Wynn's",
        "The Guild's done what it can, and now the rest of the sky needs to know. The road east off the Foundry comes "
        "out at the Silent Forge on the Celestial Expanse, and Halcyon Rest is the waystation on the river beyond it. "
        "There's a man there who walked off the Ascendancy's line rather than fire on a parley. Dace Morrow, his name is. His brother keeps the Rootcutter's cradle, and he's the "
        "only Admiralty man I know of who said no. Take him the Guild's letter, and tell him what his brother's "
        "guarding.",
        [deliver("ddq_letter_to_dace", "Take the Keel Guild's letter to Dace Morrow at Halcyon Rest")],
        "Go east off the Foundry, onto the Expanse. He'll be the one who won't look at the Ascendancy's banners.",
        "So it's Sefton keeping her cradle. Of course it is.\n\nHe always did what he was told, my brother, even "
        "when we were boys. I'll take the Guild's letter to the keeper, and the keeper will take it to the houses. "
        "And then, if I can find a way, I'll go and talk to Sefton before somebody has to kill him.",
        grant_items=carry("ddq_letter_to_dace", "The Keel Guild's Letter", "A letter in Wynn Farrow's hand, sealed "
                          "with the Keel Guild's stamp, addressed to Dace Morrow at Halcyon Rest."),
        zone=TOWN, turn_in_npc_id=DACE, requires_quests=["ddx_the_guild_decides"]))
    return out
