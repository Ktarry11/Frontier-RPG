"""
The Rootdark's quests (25-31): the two ways down, Lanternhang, the mats, the rock, the three caves and the Marrow Shaft.
Read by tools/build_rootdark_quests.py, which holds them to every rule before anything is written. The brief is the
project doc claude/caelora_24_48_brief.md; the writing bar is the giver talking, first person, five or six sentences, a
short accept beat that adds something, and a turn-in that reacts and moves the story.

Kyle, 15 Dec 2026: "People live down there", "Hangs upside down", the Hangfolk are "Forgotten Aetherians", and the
Gnawers are "a long war they're losing".

THE STORY
  THE WAYS DOWN (25). Down the Tilting Fields' hoist, where Hoist Hand Bram Coyle has never been this far down either,
    or down the rope through the Underhang's Drop into the Catch, where Catchkeeper Nim Ollery sorts whatever falls.
    Both send the player to Lanternhang.
  A LONG WAR (25-27). Root Speaker Ysolde Fennarc speaks for a town that's been hanging off one root for longer than
    Aurelion has kept records, and nobody up top has ever answered it. The Gnawers chew the Rootmat, the moths eat the
    lamp oil, the rope can't be twisted fast enough, and the caps on the Shelves are being grazed bare. Things that
    used to stay in the dark have started coming out of it.
  THE CUT-ROPES (26-28). Hangfolk who gave up on Lanternhang, cut themselves loose and pick over whatever falls. They've
    started cutting the town's own lines. Severa Cut-Rope's letter says why: the island is settling, nobody up top is
    coming, and she'd rather fall free than wait. Ysolde doesn't have an answer to that, only rope.
  TOWARD THE HEART (28-30). The scout finds the Gnawers have stopped digging out and started digging up, all of them
    the same way, toward the Crystal Heart and the marrow above it. The Marrow Shaft is the answer: the Marrowmaw has
    been eating the island the Hangfolk hang from.
  THE WARDENS (29-31). The Hangfolk's wardens fell in their own hall a generation ago. Grandmother Aster remembers the
    last warden's oath, Merrit Hollin keeps her husband's lantern lit, and the last warden, Halric Moss, is still down
    there holding the Hollow alone. The Wardens' Deep is where they fell, and Hesk the Wardenbane is what killed them.
    In the Shaft, the wardens' captain is still alive, after a fashion.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only. Earth only in speech.
The Hangfolk never say who built the islands with whom: they know roots, rope and Gnawers.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

RD = "rootdark"
TOWN = "lanternhang"
SPORE = "spore_gallery"
SOCKET = "chain_socket"
DEEP = "wardens_deep"
SHAFT = "marrow_shaft"

# ---- Lanternhang (the hub)
CORVIN, YSOLDE, TAMSIN, MERRIT = "lh_ladderwarden", "lh_root_speaker", "lh_lamplighter", "lh_warden_widow"
DOLORES, HOBB, EDRIC, ORLA = "lh_topsider", "lh_innkeeper", "lh_trainer", "lh_basketmaster"
BRIONY, PELL, ASTER, KELL, WREN = ("pt_lanternhang_herbs", "pt_lanternhang_cook", "lh_grandmother",
                                   "lh_ropewright", "lh_netmender")
# ---- out on the mats and in the rock
BRAM, NIM, SABINE, ILSE = "rd_hoist_hand", "rd_catch_keeper", "rd_mat_weaver", "rd_capfarmer"
DUNSTAN, FERRA, HALRIC = "rd_chainwatch", "rd_warren_scout", "rd_last_warden"

HUB_GIVERS = {CORVIN, YSOLDE, TAMSIN, MERRIT, DOLORES, HOBB, EDRIC, ORLA, BRIONY, PELL, ASTER, KELL, WREN}
#: the Hangfolk are Aetherians, forgotten or not; Dolores Vega is Earthborn and pays nobody
AETHERIAN_GIVERS = (HUB_GIVERS - {DOLORES}) | {BRAM, NIM, SABINE, ILSE, DUNSTAN, FERRA, HALRIC}


def k(target, n, zone=RD):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=RD, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Mat Moth": [("rdq_glow_sac", "Mat Moth Glow Sac", "A soft sac of glowing powder from under a mat moth's wing. "
                  "Pressed and strained, it burns in a lantern for a week.")],
    "Rootmat Crawler": [("rdq_root_fibre", "Hank of Root Fibre", "A hank of long, clean root fibre pulled from a "
                         "crawler's body. Twisted tight, it makes rope stronger than anything up top.")],
    "Glowcap Walker": [("rdq_glowcap_gill", "Glowcap Gills", "A handful of soft blue gills from a walking cap. They "
                        "taste of earth and smoke, and they glow faintly in the pot.")],
    "Net-Tangled Harpy": [("rdq_stolen_ladle", "Stolen Cradle Ladle", "A long-handled ladle of carved root, worn smooth "
                           "by a hundred years of stirring. A harpy carried it off for the shine.")],
}
STARTER_DROPS = {
    "Cut-Rope Hexer": [("rdq_severas_letter", "A Letter Cut Loose", "A letter on rope-paper, its edges frayed, written "
                        "in a hard, clear hand and signed with a single cut rope end. It's addressed to the Root "
                        "Speaker.", 0.15)],
}
STARTER_IDS = {"rdq_severas_letter": "rdx_nobody_comes_for_us"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=RD, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
THIN_WEST = (96, 166)          # where the Catch's road comes onto the Rootmat
THIN_EAST = (140, 170)         # where the hoist road comes onto it
THIN_NORTH = (150, 150)        # where the chain road leaves it
CRYSTAL_HEART = (108, 24)      # the Crystal Heart, at the foot of the bore
WARD_HALL = (46, 42)           # Wardens' Hollow, in the ward-hall between the pillars


def build():
    out = []
    A = out.append

    # ============================================================================== THE WAYS DOWN (25)
    A(Q("rdx_skitters_on_the_chain", "Skitters on the Chain", BRAM, 25, 25, "Bram's",
        "I work the bottom of the Fields' hoist, and I've never been this far down before today. The Underside Skitter "
        "lives on the underside of everything, and they've found the hoist chain. They climb it at night and come up "
        "over the edge of the Sinking Pasture, and the farmers up there think it's ghosts. I'd like to send one load "
        "up that doesn't have something clinging to it. Clear the skitters off the Hoist Foot.",
        [k("Underside Skitter", 6)],
        "They'll drop on you from the mat above, so look up before you look anywhere else.",
        "The chain's clean, and the last load went up with nothing on it but grain sacks.\n\nThose lights past the "
        "edge of the mat are a town, you know. I've been staring at them all morning. Nobody up top ever told me "
        "there was a town down here.",
        nxt="rdx_the_lights_below"))
    A(Q("rdx_the_lights_below", "The Lights Below", BRAM, 25, 25, "Bram's",
        "The town's down a ladder off the south edge of the big mat, the Rootmat, past the root as thick as a tower. "
        "Winchmaster Abel up in Bracewell gave me a hoist token to hand to whoever answers for the bottom of the chain. "
        "I think that's whoever keeps that ladder, and I'm not brave enough to go and find out. Take it down for me. If "
        "they ask, tell them Bracewell would like to say hello, a few hundred years late.",
        [deliver("rdq_hoist_token", "Take Bram's hoist token to the Ladderwarden in Lanternhang")],
        "Follow the planks west off the Hoist Foot. They'll take you right to the ladder.",
        "A hoist token from Bracewell. I've heard of Bracewell the way you've heard of the moon.\n\nWelcome to "
        "Lanternhang. You're either lost or brave, and either way you've climbed down to a town nobody up top "
        "remembers. Go and see the Root Speaker on the collar. She'll want to look at you.",
        grant_items=carry("rdq_hoist_token", "Bracewell Hoist Token", "A brass hoist token stamped with Bracewell's "
                          "winch, warm from Bram's pocket."),
        turn_in_npc_id=CORVIN))
    A(Q("rdx_pickers_in_the_catch", "Pickers in the Catch", NIM, 25, 25, "Nim's",
        "Everything that falls through the Drop lands in my net, and I've sorted it into piles for thirty years. Now "
        "the Cut-Rope Picker comes down the net at night and picks the piles over before I can. They're Hangfolk, or "
        "they were, until they cut themselves loose from the town and decided whatever falls belongs to them. I've no "
        "quarrel with them taking a boot. They're taking the ropes I sort for Lanternhang. Drive them out of the Catch.",
        [k("Cut-Rope Picker", 6)],
        "They've a hook in each hand, so keep out of reach of both.",
        "The piles are where I left them, and the rope's still in them.\n\nI knew some of those faces once. They "
        "used to come to the Catch with me. Now they come with knives, and I don't know which of us changed.",
        nxt="rdx_word_from_the_catch"))
    A(Q("rdx_word_from_the_catch", "Word from the Catch", NIM, 25, 25, "Nim's",
        "Lanternhang should know the Cut-Ropes are working the Catch, and the Root Speaker should hear it from somebody "
        "who's seen it. I can't leave the net, or the pickers will be back before I'm up the ladder. Take her my sorting "
        "book, with the ropes they took written down in it. The town's off the south edge of the Rootmat, east of here "
        "across the bridge. Mind the bridge, it sways.",
        [deliver("rdq_sorting_book", "Take Nim's sorting book to Root Speaker Ysolde in Lanternhang")],
        "Walk the middle of the bridge, because the rails are older than I'm willing to admit.",
        "Thirty years of everything that's fallen, in Nim's crooked hand, and the last page all ropes taken.\n\nThey "
        "cut themselves loose and now they're cutting ours. I'm Ysolde Fennarc, and I speak for Lanternhang, which "
        "mostly means talking to a root that doesn't answer. You climbed down on purpose. Nobody's done that in my "
        "lifetime.",
        grant_items=carry("rdq_sorting_book", "Nim's Sorting Book", "A fat book of rope-paper in a crooked hand, "
                          "thirty years of what fell through the Drop and where it was put."),
        turn_in_npc_id=YSOLDE))

    # ============================================================================== LANTERNHANG: A LONG WAR (25-27)
    A(Q("rdx_the_lowest_rungs", "The Lowest Rungs", CORVIN, 25, 25, "Corvin's",
        "The lowest three rungs of the ladder have been chewed, and I know who chewed them. The Mat Gnawer runs the "
        "Hoist Foot and the edge of the Rootmat, chewing anything woven, and lately it's learned the ladder's woven too. "
        "I keep the ladder, and I count who comes down it. I'd like the count to stay above zero. Go out to the Hoist "
        "Foot and thin the gnawers before they get to the fourth rung.",
        [k("Mat Gnawer", 8)],
        "They'll come up through the weave from underneath, so listen for the chewing.",
        "Not a fresh tooth mark on the ladder this evening.\n\nI'll twist new rungs tonight. Kell won't like me taking "
        "his rope, but Kell doesn't like anybody taking his rope, and he'd like a broken ladder even less.",
        zone=TOWN))
    A(Q("rdx_a_long_war", "A Long War", YSOLDE, 25, 26, "Ysolde's",
        "My grandmother's grandmother fought the Gnawers, and so did every Root Speaker before her. We've held them "
        "back for longer than anybody's counted, and lately we've stopped holding. The Weave Gnawer hangs under the "
        "Rootmat and chews the strands from below, and every strand it cuts is one more the mat-weavers can't replace. "
        "The Rootmat is the only floor most of us have ever stood on. Go out onto the Rootmat and cut them down before "
        "they cut it.",
        [k("Weave Gnawer", 8)],
        "They hang by their hooked legs. Knock them off the strand, and they're slow on the flat.",
        "The weavers say it's the first quiet night under the mat in a month.\n\nI won't pretend that wins the war, "
        "because it doesn't. But a town that's losing needs a good night now and then, so it remembers what it's fighting "
        "for.",
        zone=TOWN))
    A(Q("rdx_lights_out", "Lights Out", TAMSIN, 25, 25, "Tamsin's",
        "I light every lantern in Lanternhang each night, and lately I've been lighting them twice. The Hoist-Lantern "
        "Moth comes up from the Hoist Foot drawn by the light, settles on a lantern, and drinks the oil out of it until "
        "it goes dark. A dark lantern on a rope bridge means somebody's going to walk off it. I haven't lost anybody "
        "yet, and I'd like to keep saying that. Go out to the Hoist Foot and clear the moths away from the light.",
        [k("Hoist-Lantern Moth", 6)],
        "Carry a light and they'll come to you. That's how I'd do it, if I could fight.",
        "Every lantern burned till morning, and I only lit them the once.\n\nYou'd think something that loves the "
        "light that much would be gentler with it, but it isn't, and it just wants it for itself.",
        zone=TOWN))
    A(Q("rdx_oil_for_the_lamps", "Oil for the Lamps", TAMSIN, 25, 26, "Tamsin's",
        "We haven't had lamp oil from up top in four hundred years, so we make our own. The Mat Moth carries a sac of "
        "glowing powder under each wing, and pressed and strained, it burns cleaner than anything. The moths have been "
        "thick on the Rootmat this season, and my jars have been empty. Bring me the sacs, and I'll have every lantern "
        "full by the next dark.",
        [fetch("rdq_glow_sac", 8)],
        "The sac's under the wing, not the body. Don't crush it getting it out.",
        "That's a good season's oil, and it's glowing in the jar already.\n\nMy mother used to say the moths were the "
        "town's other lamplighters. She meant it kindly. I think she'd have changed her mind if she'd had to fill the "
        "jars herself.",
        zone=TOWN, requires_quests=["rdx_lights_out"]))
    A(Q("rdx_snuffing_the_spores", "Snuffing the Spores", TAMSIN, 26, 27, "Tamsin's",
        "The Shelf Sporeling grows on the Glowcap Shelves and breathes out glowing spores, and the wind brings them "
        "down here. They settle in my lanterns and gum up the wicks, and a gummed wick gutters out halfway through the "
        "night. I've scraped more spore off wicks this month than in my whole life before it. Go up to the Glowcap "
        "Shelves in the west and put the sporelings out.",
        [k("Shelf Sporeling", 6)],
        "Hold your breath when they puff. You don't want those spores in you either.",
        "Clean wicks all night, and not a lantern guttered.\n\nThe Capwife says the Shelves have never grown so much "
        "so fast. Something's feeding them, and I'd rather it stopped.",
        zone=TOWN, requires_quests=["rdx_oil_for_the_lamps"]))
    A(Q("rdx_two_for_one", "Two for One", KELL, 25, 26, "Kell's",
        "Every rope in this town came off my walk, and the Gnawers chew through two for every one I twist. I've stopped "
        "counting the days and started counting the rope, and I'm losing. The Rootmat Crawler grows the longest, "
        "cleanest root fibre anywhere under the island, and it's walking around on the Rootmat right now. Bring me its "
        "fibre, and I'll twist rope the Gnawers will break their teeth on.",
        [fetch("rdq_root_fibre", 8)],
        "Pull the fibre with the grain, because torn fibre twists crooked and I'll know.",
        "That's good fibre, long and clean, and there's enough for a new line on every basket.\n\nI'll be up all "
        "night on the walk, and that's fine by me. I'd rather be up all night twisting than up all night listening to a rope "
        "creak.",
        zone=TOWN))
    A(Q("rdx_who_cut_the_ropes", "Who Cut the Ropes", KELL, 27, 28, "Kell's",
        "I thought the Gnawers were taking my ropes. Then I looked at the ends. A Gnawer leaves a ragged end, chewed "
        "and wet, and these were cut clean with a blade. The Cut-Rope Chainbreaker has been coming in at night from the "
        "Chainwood and cutting the town's lines, the old Hangfolk way, a knife across the strand. They're our own "
        "people, and they're cutting us down. Go to the Chainwood and stop them.",
        [k("Cut-Rope Chainbreaker", 6)],
        "They swing a hammer made from a chain link, so get inside the swing before it's coming down.",
        "No cut lines this morning, and two of mine came back with their knives in their belts.\n\nI don't hate "
        "them. I knew them. I just don't understand how you cut a rope somebody's hanging from.",
        zone=TOWN, requires_quests=["rdx_two_for_one"]))
    A(Q("rdx_rust", "Rust", KELL, 27, 28, "Kell's",
        "The old anchor chains in the Chainwood are older than the town, and the Rustlink Crawler has been living in "
        "them so long it's the colour of rust itself. It coils round the chain and grinds, and the rust it grinds off "
        "drifts down onto my rope-walk and stains every strand. A stained strand rots. Go to the Chainwood and get "
        "those crawlers off the chains.",
        [k("Rustlink Crawler", 6)],
        "It's armoured like the chain it lives on. Hit it where the links of its body meet.",
        "The rust's stopped falling, and my strands are pale again.\n\nThe Chainwatch says the chains are moving more "
        "this year than any year he remembers. I'd tell him to stop watching them, but somebody has to.",
        zone=TOWN))
    A(Q("rdx_holes_in_the_net", "Holes in the Net", WREN, 25, 26, "Wren's",
        "The baskets hang from nets, and I mend the nets, and lately I can't mend fast enough. The Rootmat Spawn grows "
        "up through the mat and knots itself into the net strands, and when it pulls loose it takes the knots with it. "
        "I find holes in the morning I could put my head through. Don't tell anybody in the Cradle that, they sleep "
        "over those nets. Go out onto the Rootmat and clear the spawn away from the weave.",
        [k("Rootmat Spawn", 6)],
        "They're only roots with a temper. Cut them low, where they grow out of the mat.",
        "Not a fresh hole all night. I mended the old ones while the town slept, and nobody's any the wiser.\n\nI'll "
        "tell the Root Speaker. I won't tell the Cradle. Some things a town's better off not lying awake over.",
        zone=TOWN))
    A(Q("rdx_thin_places", "Thin Places", WREN, 26, 26, "Wren's",
        "The Rootmat's thick in the middle and thin at the edges, and the edges are where everyone walks, because "
        "that's where the roads are. Sabine the mat-weaver keeps it woven, but she can't be everywhere, and I need to "
        "know which edges to send her to first. Go out and look at the three places the roads come onto the mat: where "
        "the Catch's road comes in from the west, where the hoist road comes in from the east, and where the chain road "
        "leaves it northward. Tell me how thin they've got.",
        [explore(*THIN_WEST, "Look at the Rootmat where the Catch's road comes onto it"),
         explore(*THIN_EAST, "Look at the Rootmat where the hoist road comes onto it"),
         explore(*THIN_NORTH, "Look at the Rootmat where the chain road leaves it")],
        "If you can see cloud through the weave, step back off it and tell me where it's thinnest.",
        "The west's holding, the east is thin, and the north is worse than I thought.\n\nI'll send Sabine north first "
        "thing. If that edge goes, the chain road goes with it, and then the Chainwood's an island on its own.",
        zone=TOWN, requires_quests=["rdx_holes_in_the_net"]))
    A(Q("rdx_soup_by_the_hour", "Soup by the Hour", HOBB, 26, 26, "Hobb's",
        "We've no sun down here to tell the hours by, so we keep them by the soup, and the soup says I'm out of gills. "
        "The Glowcap Walker wanders the Glowcap Shelves with a cap full of the best gills under the island, and it "
        "won't stand still for picking. Glowcap gill soup is what Lanternhang eats when it's tired, and Lanternhang's "
        "very tired. Go up to the Shelves and bring me the gills, and the whole town eats tonight.",
        [fetch("rdq_glowcap_gill", 8)],
        "Take them from under the cap, where they're softest. The outside ones are tough as rope.",
        "That's a full pot's worth, and they're glowing already.\n\nSit down when it's done and eat. You'll have earned "
        "it, and nobody in this town turns down soup they didn't have to pick themselves.",
        zone=TOWN))
    A(Q("rdx_my_ladle", "My Ladle", PELL, 25, 26, "Pell's",
        "I've stirred the Cradle's pot with the same ladle for sixty years, and my mother stirred it before me. The "
        "Net-Tangled Harpy flies up from the Catch with half a net still hanging off her, and she steals anything that "
        "shines, and my ladle shines from all the stirring. Four generations have eaten off that ladle. Go down to the "
        "Catch and get it back off them.",
        [fetch("rdq_stolen_ladle", 6)],
        "They're tangled in old net, so they fly badly. Catch them when they're low.",
        "That's my ladle, and these other ones belong to half the Cradle.\n\nI'll give them all back with a bowl of "
        "something in them. Nobody in the Cradle's going to believe a topsider went down to the Catch for their "
        "spoons.",
        zone=TOWN))
    A(Q("rdx_chewing_the_cradle", "Chewing the Cradle", PELL, 25, 26, "Pell's",
        "The Catch Gnawer has started coming up the ropes from the Catch to the Cradle at night, and it chews the "
        "netting under the houses while the children sleep. I've four generations of this town sleeping in my Cradle, "
        "and I've sat up the last three nights with a pot lid to bang. I'm too old for that, and the pot lid's too "
        "dented. Go down to the Catch and deal with those gnawers.",
        [k("Catch Gnawer", 6)],
        "They dig into the piles to hide, so kick a pile and one'll come out.",
        "I slept through the night, and the pot lid's back on the pot.\n\nThe children wanted to know where the "
        "chewing went. I told them a topsider ate it. They're terrified of you now, which is the right way round.",
        zone=TOWN, requires_quests=["rdx_my_ladle"]))
    A(Q("rdx_knots", "Knots", DOLORES, 25, 26, "Dolores'",
        "I rode the Fields' hoist down two years ago thinking it went to the capital, and these people fed me before "
        "they asked my name. I learned to tie knots from a Cut-Rope, before she cut loose, and now her friends sit up "
        "in the Catch with blowpipes. The Cut-Rope Lookout shoots spore darts at anybody who comes down the rope from "
        "the Drop. In Oaxaca we'd have called them the welcome committee, and not kindly. Go to the Catch and stop "
        "them shooting.",
        [k("Cut-Rope Lookout", 6)],
        "They dart and then they whistle for help, so it's the whistle you stop first.",
        "Nobody got darted coming down the rope today. Nim says it's the first quiet day he's had since spring.\n\n"
        "The one who taught me knots wasn't up there. I'm glad of that, and I'm not sure why.",
        zone=TOWN))
    A(Q("rdx_dark_rope", "Dark Rope", DOLORES, 27, 28, "Dolores'",
        "The Cut-Rope Hexer works the Chainwood, and the curses they use are the old Hangfolk rope-magic turned "
        "inside out. Where a warden would bind a thing to keep it safe, they unbind it, so it falls. They put that "
        "on the Chainwatch's lines last week, and he nearly went over. My knot teacher's with them now, I'm sure of it. "
        "Go to the Chainwood and stop the hexers, and if one's carrying anything written, bring it to the Root "
        "Speaker.",
        [k("Cut-Rope Hexer", 6)],
        "Their curses unbind things. Keep your feet on something that can't fall.",
        "The Chainwatch's lines held all night, and he's stopped flinching every time the wind blows.\n\nI keep "
        "thinking about what she said when she left. She said she'd rather fall free than hang waiting. I still "
        "don't know what I'd have told her.",
        zone=TOWN, requires_quests=["rdx_knots"]))
    A(Q("rdx_nobody_comes_for_us", "Nobody Comes for Us", "item:rdq_severas_letter", 27, 28, "Severa's",
        "A letter on rope-paper, its edges frayed, written in a hard, clear hand and signed with a cut rope end. It's "
        "addressed to the Root Speaker, and it was in a Cut-Rope hexer's coat. It says the island is settling, that "
        "nobody up top has come in four hundred years and nobody is going to, and that the Cut-Ropes would rather fall "
        "free than hang waiting. It's signed Severa. Ysolde Fennarc should read it herself.",
        [deliver("rdq_severas_letter", "Take Severa's letter to Root Speaker Ysolde in Lanternhang")],
        "It's addressed to her by name. Whoever Severa is, she knows the Speaker well.",
        "Severa was my apprentice. She'd have been Root Speaker after me.\n\nShe's not wrong about the island, and "
        "she's not wrong that nobody came. She's wrong about what to do about it, and I've no better answer than "
        "rope and lanterns and you. Thank you for bringing it. I'd rather read it than hear about it.",
        turn_in_npc_id=YSOLDE))

    # ============================================================================== THE SHELVES AND THE CHAINWOOD
    A(Q("rdx_moths_in_the_weave", "Moths in the Weave", SABINE, 25, 26, "Sabine's",
        "The Rootmat's older than the town, and I'm the one who keeps it woven. The Mat Moth lays its eggs in the weave, "
        "and when the grubs hatch they eat their way out, strand by strand, and leave the mat like lace. Lace is pretty "
        "on a dress and deadly underfoot. Clear the moths off the Rootmat before they lay again.",
        [k("Mat Moth", 6)],
        "They rest on the thick parts in the dark. Walk the thick parts and you'll find them.",
        "No fresh eggs in the weave this evening.\n\nWren will tell you I'm too careful. Wren mends nets. Nets you "
        "can see through on purpose."))
    A(Q("rdx_grazers", "Grazers", ILSE, 26, 27, "Ilse's",
        "These shelves feed Lanternhang, every cap and every spore of them. The Cap-Grazing Gnawer never used to come "
        "out this far, and now I find its teeth marks on the stalks every morning, and whole beds grazed down to the "
        "mat. The Gnawers are hungry, and something's driven them out of the rock to feed. Clear them off the Glowcap "
        "Shelves before there's nothing left to farm.",
        [k("Cap-Grazing Gnawer", 6)],
        "They graze with their heads down. You'll have a moment before they look up.",
        "The beds are whole this evening, and I'll have caps for the town by the end of the week.\n\nThey weren't "
        "just eating. They were running. Whatever's deep in the rock, it's pushing them out ahead of it."))
    A(Q("rdx_spore_drift", "Spore Drift", BRIONY, 26, 27, "Briony's",
        "The glowcaps dry best on the Drop Basket's racks, and the Spore Drift is spoiling every batch. It drifts down "
        "off the Glowcap Shelves like weather, a cloud of loose spore, and settles on the racks, and the drying caps "
        "rot under it overnight. I've thrown out three batches this month. Go up to the Shelves and break up the "
        "drifts before they come down.",
        [k("Spore Drift", 6)],
        "Breathe out when you hit one, not in. That's the whole of my advice.",
        "The racks are clear, and the caps are drying the way they should.\n\nThe drifts are coming from deeper in "
        "than the Shelves. There's a gallery off the west end where the old spore beds were, and nobody's farmed "
        "there in a hundred years. I think it's growing on its own.",
        zone=TOWN))
    A(Q("rdx_gathering_fadeleaf", "Fadeleaf in the Dark", BRIONY, 26, 27, "Briony's",
        "Fadeleaf grows where the light's thinnest, under the mats and in the mouths of the rock, and it's what keeps "
        "a Hangfolk warden on their feet through a long night. We haven't had wardens for a generation, but the herb "
        "still matters. Edric drinks it, the Chainwatch drinks it, and so does anybody who sits up with a sick child. "
        "Bring me fadeleaf from anywhere in the Rootdark, and I'll brew for the whole town.",
        [gather("herb_fadeleaf", 6)],
        "It hides in the shadow of the bigger plants, so look where nothing else wants to grow and you'll find it.",
        "That's enough for the whole Cradle and some left over for Edric, who'll drink it all.\n\nIt's an old warden's "
        "brew, this. My grandmother made it for the last of them. I make it now for people who just can't sleep.",
        zone=TOWN))
    A(Q("rdx_the_bloom_below", "The Bloom Below", BRIONY, 27, 27, "Briony's",
        "The old spore beds off the west end of the Glowcap Shelves have gone wild, and the drift that spoils my "
        "racks is coming out of them. A warden went in there to burn it out, years ago, with a torch in one hand and "
        "his blade in the other, and he never came back. The bloom took him. The Sporebound Warden is what's left, "
        "still carrying the torch. Go into the Spore Gallery and put him to rest.",
        [boss("The Sporebound Warden", SPORE)],
        "He's still trying to burn it. At the end, he'll manage it, so stay well back when he does.",
        "The gallery's quiet, and the drift's stopped coming down.\n\nHis name was Teague. My grandmother brewed "
        "fadeleaf for him the night before he went in. I'll tell Merrit. She'll want to light a lantern for him too.",
        zone=TOWN, elite=True, requires_quests=["rdx_spore_drift"]))
    A(Q("rdx_the_loose_chains", "The Loose Chains", DUNSTAN, 27, 28, "Dunstan's",
        "Those chains used to hold the island above us steady. Half of them hang loose now, and the Tether-Chewer has "
        "been climbing the rest and chewing through the links where they meet the rock. I watch them because if they "
        "all go at once, I'd like somebody to have been looking. I'd rather they didn't go at all. Clear the chewers "
        "off the Chainwood's chains.",
        [k("Tether-Chewer", 6)],
        "They climb fast and drop faster. Don't stand under one.",
        "The chains have stopped ringing, and that's the first quiet I've had out here in a year.\n\nI'll write it "
        "in the watch book. Not that anybody reads the watch book, and not that anybody up top ever has."))
    A(Q("rdx_bats_on_the_basket", "Bats on the Basket", ORLA, 27, 28, "Orla's",
        "The lift basket goes out under the islands on the old chains, and the Link Bat roosts in the chains and "
        "comes off them in a cloud whenever the basket passes. They shriek, and the passengers panic, and somebody "
        "always tries to lean over the side and wave them off. I've lost two hats and nearly a passenger. Go to the "
        "Chainwood and clear the bats out of the chains.",
        [k("Link Bat", 6)],
        "They ring like the chains when they shriek. If your ears hurt, you're close.",
        "The basket went out and back this morning without a single bat.\n\nI'll take you anywhere the chains go, "
        "for nothing, whenever you like. Just don't lean over the side to wave.",
        zone=TOWN))
    A(Q("rdx_the_last_link", "The Last Link", ORLA, 28, 28, "Orla's",
        "The lift runs on the old anchor chains, and one of the chains is anchored in a socket bored into the rock off "
        "the Chainwood's east end. Something's been chewing that chain from the inside for a hundred years, and the "
        "basket jerks every time it passes the socket. The Gnawers call it Old Linkjaw, if Gnawers call things "
        "anything. Go into the Chain Socket and kill it before it chews through the last link.",
        [boss("Old Linkjaw", SOCKET)],
        "It wraps itself in the chain it's been chewing. When it drops the last link, get clear.",
        "The basket ran smooth past the socket this morning, and I nearly fell out of it from the surprise.\n\nThat "
        "chain holds up a corner of the island over us. I don't like to think how close it came, so I'm not going "
        "to.",
        zone=TOWN, elite=True, requires_quests=["rdx_bats_on_the_basket"]))

    # ============================================================================== TOWARD THE HEART (28-30)
    A(Q("rdx_digging_the_same_way", "Digging the Same Way", FERRA, 28, 29, "Ferra's",
        "I go into the Warrens so the town doesn't have to, and I've learned to read their tunnels. They used to dig "
        "out and down, after root and rock. This year every tunnel I've mapped goes up, and they all go the same way, "
        "toward the Crystal Heart. The Warren Drone does the digging, and there's more of them than I've ever counted. "
        "Thin them out, so I can get far enough in to see where they're going.",
        [k("Warren Drone", 8)],
        "They swarm in the tunnels. Fight them in the chambers, where there's room.",
        "I got in further than I ever have, and I wish I hadn't.\n\nThere's a bore at the top of the Heart, chewed "
        "straight up into the rock, wide enough to walk. They're not digging for food. They're digging for the "
        "island's heart."))
    A(Q("rdx_spit_and_scuttle", "Spit and Scuttle", FERRA, 28, 29, "Ferra's",
        "The Warrens have guards now, which they never used to. The Warren Spitter sits at the mouth of every chamber "
        "and spits acid at anything that comes near, and the Warren Burrower comes up through the floor behind you "
        "while you're dodging. I need the chambers clear to map them, and I'm only one scout. Go into the Warrens and "
        "break their guard.",
        [k("Warren Spitter", 6), k("Warren Burrower", 4)],
        "Kill the spitters first. You'll feel the burrowers coming, the floor goes soft.",
        "The chambers are clear enough to map, and I've mapped them.\n\nEvery chamber's a step up. They've built "
        "themselves a stair to the Heart, a chamber at a time, and they've been at it for years.",
        requires_quests=["rdx_digging_the_same_way"]))
    A(Q("rdx_the_broodguard", "The Broodguard", EDRIC, 28, 29, "Edric's",
        "The Gnawer Broodguard is new. They're bigger than any Gnawer I fought as a warden, plated in crystal they've "
        "chewed, and they stand in the Warrens' chambers like soldiers on a gate. A Gnawer that guards something has "
        "something to guard. That's the first thing a warden learns. Go into the Warrens and break their line, and "
        "we'll find out what's behind it.",
        [k("Gnawer Broodguard", 6)],
        "Their plates turn a blade, so hit them where the plates meet, under the jaw, where they're soft.",
        "Their line's broken, and Ferra's already gone past it with her map.\n\nI took the warden's oath the year "
        "before the Hollow fell. I never thought I'd use what they taught me. I'm glad somebody's using it.",
        zone=TOWN))
    A(Q("rdx_toward_the_heart", "Toward the Heart", YSOLDE, 29, 29, "Ysolde's",
        "Ferra says the Gnawers are digging toward the Crystal Heart, all of them, and she's never been wrong about "
        "the Warrens. Every island has a heart crystal at its core, the marrow, and it's what keeps the island in the "
        "sky. If the Gnawers are going for ours, they're going for the floor under Lanternhang. Go up through the "
        "Warrens to the Crystal Heart and see it for yourself, so I can tell the town something better than a scout's "
        "guess.",
        [explore(*CRYSTAL_HEART, "Go to the Crystal Heart, at the foot of the Gnawers' bore")],
        "It's at the top of the Warrens, past the last chamber. You'll know it from the glow.",
        "A bore chewed straight up through the heart crystal, wide enough to walk, and the crystal around it chewed "
        "to grit.\n\nThe islands up top have been settling for a generation. I always thought it was age, and it isn't. "
        "Something's been eating them from the inside, and it's been eating ours.",
        zone=TOWN, requires_quests=["rdx_spit_and_scuttle"]))
    A(Q("rdx_heart_chewers", "Heart-Chewers", CORVIN, 29, 30, "Corvin's",
        "The Root Speaker's told the town what's in the Heart, and the town wants something done about it before "
        "supper. The Heart-Chewer bores into the crystal round the foot of the Gnawers' shaft, and where it chews, the "
        "crystal wakes up angry, and the Chewed-Crystal Elemental comes off it in pieces. I count who comes down the "
        "ladder, and I'd like to start counting fewer Gnawers. Go to the Crystal Heart and clear its foot.",
        [k("Heart-Chewer", 8), k("Chewed-Crystal Elemental", 4)],
        "The crystal ones are only angry, and the chewers are hungry, so it's the hungry ones you kill first.",
        "The foot of the bore's clear, and the crystal's quiet.\n\nThat's the most I've ever done from the bottom of "
        "a ladder. I'll tell the Root Speaker the bore's open. You'll want to go up it.",
        zone=TOWN, requires_quests=["rdx_toward_the_heart"]))
    A(Q("rdx_the_marrow_shaft", "The Marrow Shaft", YSOLDE, 30, 30, "Ysolde's",
        "The bore at the top of the Crystal Heart is the Marrow Shaft, and at the top of the Shaft is the marrow, and "
        "something's been eating it. Ferra's heard it, a grinding so deep you feel it in your teeth. They call it The "
        "Marrowmaw, and it's the reason the islands have been settling for a generation. Go up the Marrow "
        "Shaft, past whatever they've built on the way, and kill the Marrowmaw before there's no marrow left.",
        [boss("The Marrowmaw", SHAFT)],
        "It swallows whoever's in front of it. Don't all stand in front of it.",
        "The grinding's stopped. Ferra came down the ladder this morning crying, which I've never seen, and said "
        "she couldn't hear it any more.\n\nThe marrow's half eaten, and it'll never grow back, but what's left will "
        "hold. Lanternhang will hang a long while yet. I don't know how to thank you, so I'm going to tell the root, "
        "and then I'm going to sleep.",
        zone=TOWN, elite=True, requires_quests=["rdx_heart_chewers"]))

    # ============================================================================== THE WARDENS (29-31)
    A(Q("rdx_the_oath", "The Oath", ASTER, 29, 29, "Aster's",
        "I was a girl when the last warden swore his oath on the root, and I remember every word of it. He promised to "
        "hold the Hollow till the islands came looking for us. They never did, and the Hollow fell, and the wardens with "
        "it. Lately the lantern-carriers who go near the Hollow say there's a light in the ward-hall again. I'm too old "
        "to go and look. Go to Wardens' Hollow, in the rock to the north-west, and see who's carrying it.",
        [explore(*WARD_HALL, "Go into the ward-hall in Wardens' Hollow")],
        "Go through the Shelves and up into the rock. The hall's square, people cut it, you'll know it.",
        "You found me, then. I'm Halric Moss, the last of the wardens, and I've held this hall alone since the others "
        "fell.\n\nDon't tell them in Lanternhang. They'd come for me, and the Hollow isn't safe for them yet. I'd "
        "rather they remembered me as I was than came down here to see what I've become.",
        zone=TOWN, turn_in_npc_id=HALRIC))
    A(Q("rdx_holding_alone", "Holding Alone", HALRIC, 30, 31, "Halric's",
        "I've held this hall alone for twenty years, and I'm tired. The Wardenbane Gnawer comes up through the floor "
        "of the Hollow with a head like a battering ram and warden armour still stuck in its plates, and every one I "
        "kill, two come back. They're not here for me. They're here because the Hollow's the shortest way to the town. "
        "Help me hold it, a while, and I'll sleep tonight for the first time in years.",
        [k("Wardenbane Gnawer", 6)],
        "They come through the walls, not the doors, so stand with your back to a pillar and they can't surprise you.",
        "The Hollow's quiet, and I sat down. I'd forgotten how.\n\nThat armour in their plates is ours. Every piece of "
        "it was a warden I knew."))
    A(Q("rdx_let_them_rest", "Let Them Rest", MERRIT, 30, 31, "Merrit's",
        "My husband carried the last warden's lantern into the Hollow, and the lantern came back up the rope on its "
        "own, still lit. I've kept it lit since. The lantern-carriers say the Hollow Echo walks the ward-hall with a "
        "lantern of its own, a warden's ghost going through the last order over and over. If one of them's my "
        "husband, I'd like him to stop. Go to Wardens' Hollow and let them rest.",
        [k("Hollow Echo", 6)],
        "They'll give you an order. You don't have to follow it.",
        "The hall's dark, and nobody's giving orders in it any more.\n\nI don't know if one of them was him. I've "
        "decided it was, and that he's resting. I'll keep the lantern lit anyway. It's a habit now, and I like the "
        "light.",
        zone=TOWN))
    A(Q("rdx_ward_constructs", "Ward-Constructs", EDRIC, 30, 31, "Edric's",
        "The wardens built the Ward-Construct to stand the gates of the Hollow when there weren't enough of us, carved "
        "stone bound with living root and a ward-rune to tell it who to stop. The runes have gone wrong in the years "
        "since. They stop everybody now, Hangfolk and Gnawer the same, and they've killed two lantern-carriers this "
        "year. I helped carve some of them. Go to Wardens' Hollow and put them down.",
        [k("Ward-Construct", 6)],
        "Break the rune on its chest and the root lets go. That's how we made them, and how we'd unmake them.",
        "They're stone again, and the roots have gone slack.\n\nWe made them to keep people safe. It's strange to be "
        "glad they're broken. I'm glad anyway.",
        zone=TOWN, requires_quests=["rdx_the_broodguard"]))
    A(Q("rdx_the_wardens_deep", "The Wardens' Deep", EDRIC, 31, 31, "Edric's",
        "Under the ward-hall is the wardens' deep, the processional where we swore our oaths, and past it lies the place where "
        "the floor gave way and the Gnawers came up. That's where the wardens made their last stand, all of them "
        "together, and it's where they died. The thing that broke them is still down there. We called it Hesk the "
        "Wardenbane, and it's grown fat on twenty years of nobody coming. Go down into the Wardens' Deep and finish "
        "what they started.",
        [boss("Hesk the Wardenbane", DEEP)],
        "It'll pin you the way it pinned them, so keep moving, and keep each other moving.",
        "It's dead after twenty years, and I can hardly say it out loud.\n\nI'll take the warden's oath again tonight, on the root, out loud, "
        "so the town can hear it. Somebody should be a warden. It may as well be the one who's still alive to try.",
        zone=TOWN, elite=True, requires_quests=["rdx_ward_constructs"]))
    A(Q("rdx_tell_them", "Tell Them", HALRIC, 31, 31, "Halric's",
        "Hesk is dead. I heard it go from the hall, and I sat down on the floor and wept like a boy. I told you not "
        "to tell them in Lanternhang that I'm still down here. I was wrong, and I'm too old to be stubborn about it. "
        "Take them my oath-token, the one I swore on the root with, so they know it's me. I'll come up the rope when "
        "I've said goodbye to the hall.",
        [deliver("rdq_oath_token", "Take Halric's oath-token to Root Speaker Ysolde in Lanternhang")],
        "Give it to the Speaker. She'll know what it is, even if she's never seen one.",
        "A warden's oath-token, the root knot cut in the old way, with Halric Moss's mark on it.\n\nHe's alive after all this time. Aster "
        "will cry, and then she'll scold him for twenty years of not writing. I'll light every lantern in the town "
        "myself tonight, and Tamsin can rest.",
        grant_items=carry("rdq_oath_token", "Halric's Oath-Token", "A knot of old root cut in the warden's way, "
                          "smooth from twenty years in one man's hand."),
        turn_in_npc_id=YSOLDE, requires_quests=["rdx_holding_alone", "rdx_the_wardens_deep"]))
    A(Q("rdx_his_sash", "His Sash", ASTER, 30, 30, "Aster's",
        "My son Orrin was the warden-captain when the Hollow fell. They never found him, and I've waited twenty years "
        "to bury something. Ferra came back from the Warrens with a scrap of captain's sash she found at the foot of "
        "the Marrow Shaft, and she says something up the Shaft is wearing the rest of it. She calls it Warden-Captain "
        "Orrin Vale, Broodbound, because the Gnawers took him alive and kept him. I'm asking you to go up the Shaft and "
        "let my son go.",
        [boss("Warden-Captain Orrin Vale, Broodbound", SHAFT)],
        "At the very end he'll remember his oath, so let him, because it's the last thing he has.",
        "You brought back his sash. It's torn, and it smells of the Gnawers, and it's his.\n\nI'll bury it under the "
        "root tomorrow, and the whole town will come, because that's what we do for wardens. Thank you for letting "
        "him go. I couldn't have done it, and he deserved somebody who could.",
        zone=TOWN, elite=True, requires_quests=["rdx_the_oath"]))

    # ============================================================================== ON TO THE STONEFALLEN (30-31)
    A(Q("rdx_the_cold_tunnel", "The Cold Tunnel", HOBB, 30, 31, "Hobb's",
        "A trader came down the ladder last night with frost in his beard, and I've never seen frost in Lanternhang in "
        "my life. He'd come through the old tunnel west of Wardens' Hollow, the one that climbs up out of the rock into "
        "the giants' islands, and he says it's winter at the top of it. Not a cold snap, he said, a winter that's eating "
        "the islands, with a camp of survivors round a fire. He left a sack of salt fish for whoever keeps the top of the "
        "tunnel, to pay for a warm night on his way back. Take it up the cold tunnel for him, and see what he meant.",
        [deliver("rdq_salt_fish", "Take the trader's salt fish to the lookout at the top of the cold tunnel")],
        "Wrap up before you go. I'd lend you a coat, but nobody down here owns one.",
        "Salt fish from a trader in the Rootdark? He kept his word, then, which most of them don't.\n\nYou came up the warm way, "
        "and you're going to wish you hadn't. Welcome to the Stonefallen. The fire's west, past the statues, and "
        "you'll want to be near it by nightfall.",
        grant_items=carry("rdq_salt_fish", "Sack of Salt Fish", "A sack of cloud-cured fish, salted hard, with a "
                          "trader's knot on the neck."),
        zone=TOWN, turn_in_npc_id="sf_tunnel_warden", requires_quests=["rdx_holding_alone"]))
    return out
