"""
The Shardcut's quests (9-17): the North Shardcut and its Cutters' Post, Low Hoist, the South Shardcut, the Old Workings
and the Seam Heart. Read by tools/build_shardcut_quests.py, which holds them to every rule before anything is written.
The brief is docs/shardcut_brief.md; the writing bar is claude/quest_writing_standard.md (the giver talking, first
person, five or six sentences; a short accept beat that adds something; a turn-in that reacts and moves the story).

Kyle, 29 Nov 2026: "Crystal quarries", "Mining camp", "The Gnawers, Bandits, Elementals", "Deep gorge"; "closer to 55
to 60 quests", "lower level in the north and higher level in the south"; and quests that send players to the town so
nobody arrives without knowing where it is.

THE STORY
  ARRIVAL (9-11). Over the Cutters' Span from the Reaches to the Cutters' Post at the top of the North Shardcut, a few
    huts and a winch. Post Foreman Hilde Varley's first chain ends by sending you down the haul road to Low Hoist.
  THE NORTH (10-13). The cutting has woken the stone: shardlings off the faces, woken cuttings on the ledges, the spoil
    heaps getting up. Half the crews have walked off as the Splitstone crews and strip the seam to sell it, robbing the
    carts on the Haul Road. Their boss holds the Old Workings: "Crowbar" Dunn.
  LOW HOIST. Quarrymaster Imogen Stirrat has half the crews she had, an anchor-warden from Anchorhold chasing a quota,
    and an assayer passing four blocks in ten. The crystal's going grey from inside, and nobody can say why.
  THE SOUTH (13-17). The crews' lookouts on the South Rim and their camp in the old cutting sheds; the Brightvein, where
    the Gnawers have broken into the richest walls and are eating the light out of the seam; Hoistfall, where loose
    anchor-stone falls off the gorge's mouth. The finale is the Seam Heart: the Seam-Eater, eating the Brightvein before
    it's ever cut. It answers nothing about what the Gnawers are, and it sends the question on to the Lenswold.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

NORTH = "north_shardcut"
TOWN = "low_hoist"
SOUTH = "south_shardcut"
WORKINGS = "old_workings"
HEART = "seam_heart"
LAPIDARY = "lapidary"        # the dungeon under the Splitstone Camp (tools/handbuilt_lapidary.py, 17 Dec 2026)

# ---- the Cutters' Post, at the top of the North Shardcut
HILDE, BRAM, MABLI = "sn_post_foreman", "sn_lift_keeper", "sn_post_cook"
# ---- Low Hoist
IMOGEN, LOMAX, COBB, ANNIS, NELL = "sc_quarrymaster", "sc_foreman", "sc_liftmaster", "sc_seam_reader", "sc_turncoat"
PHILIPPA, OSWIN, OSRIC, RODRIGO, ARNO = "sc_assayer", "sc_tally_clerk", "sc_anchor_warden", "sc_mender", \
    "sc_innkeeper"
# ---- out on the ledges and rims
ANSEL, PETRA, LEW = "sn_ledge_cutter", "sn_spoil_warden", "sn_haul_driver"
KASIA, HAMISH, LIESL, SILAS = "ss_rim_scout", "ss_shed_keeper", "ss_seam_warden", "ss_bridge_keeper"

#: the camp and the post both count as hubs (the post is a settlement too: nothing spawns inside it)
HUB_GIVERS = {HILDE, BRAM, MABLI, IMOGEN, LOMAX, COBB, ANNIS, NELL, PHILIPPA, OSWIN, OSRIC, RODRIGO, ARNO}
#: every Aetherian giver pays the Aetherians; the mender is Earthborn and pays nobody
AETHERIAN_GIVERS = (HUB_GIVERS - {RODRIGO}) | {ANSEL, PETRA, LEW, KASIA, HAMISH, LIESL, SILAS}


def k(target, n, zone=NORTH):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=NORTH, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Loose Shardling": [("scq_ringing_shard", "Ringing Shard", "A splinter of blue crystal the length of a finger. "
                         "Tap it and it rings, and it keeps on ringing long after it should have stopped.")],
    "Splitstone Scab": [("scq_stolen_offcut", "Stolen Offcut", "A neatly sawn offcut of seam crystal, wrapped in a "
                         "rag to keep it from ringing in a pocket. Somebody cut it well and stole it badly.", 0.6)],
    "Spoil Elemental": [("scq_spoil_core", "Spoil Core", "A lump of old crystal from deep in a spoil heap, cut and "
                         "thrown away centuries ago. It's brighter than anything coming out of the walls today.")],
    "Splitstone Cart-Robber": [("scq_waybill", "Stolen Waybill", "A camp waybill for a cart of cut blocks, signed at "
                                "the Cutters' Post and never signed at Low Hoist. The robber's added a price in "
                                "pencil.", 0.6)],
    "Abandoned Saw Construct": [("scq_saw_teeth", "Crystal Saw Teeth", "A row of hard crystal teeth off a cutting "
                                 "saw, set in a brass bar. There's a maker's mark on the bar, worn nearly smooth.")],
    "Splitstone Fence": [("scq_buyers_book", "The Fence's Book", "A small book of buyers, every one of them an island "
                          "steward who couldn't wait for the quota, and what each paid for stolen crystal.", 0.5)],
    "Brightvein Gnawer": [("scq_gnawed_crystal", "Gnawed Crystal", "A fist of seam crystal with the shine eaten out "
                           "of it. Where the teeth went in, it's gone the colour of old dishwater.")],
    "Dulled Crystal Elemental": [("scq_grey_heart", "Grey Heart", "The core that kept a crystal elemental standing, "
                                  "gone grey and cold. Hold it up to the light and no light comes through.")],
    "Fallen Anchor-Stone": [("scq_anchor_chip", "Anchor-Stone Chip", "A chip off a fallen anchor-stone, still faintly "
                             "warm, with a cutter's mark from centuries ago on one face.")],
}
STARTER_DROPS = {
    "Splitstone Lookout": [("scq_signal_mirror", "A Lookout's Signal Mirror", "A polished crystal mirror on a cord, the kind the Splitstone lookouts flash to each other. Scratched into the back is a list of signals.", 0.15)],
}
STARTER_IDS = {"scq_signal_mirror": "scx_a_lookouts_mirror"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=NORTH, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
SNAPPED_BRIDGE = (66, 99)      # the bridge that came down across the North Shardcut's gorge
HEAVED_SLAB = (52, 90)         # the slab the spoil heaps heaved up on the west rim
OVERTURNED_CART = (53, 174)    # a robbed cart on the Haul Road
CREW_TENT = (104, 166)         # the Splitstone crews' tarp on the Haul Road
LOOKOUT_TOWER = (42, 104)      # the crews' lookout tower on the South Rim
BURROWS = (176, 88)            # the Gnawers' burrows in the Brightvein's wall


def build():
    out = []
    A = out.append

    # ============================================================================== THE CUTTERS' POST (9-11)
    A(Q("scx_off_the_span", "Off the Span", HILDE, 9, 10, "Post-Hand's",
        "Welcome to the Shardcut, and mind the edge, because the gorge goes all the way down. You came over the "
        "Cutters' Span, so you'll have seen the Rim Gnawer Scout nosing round the bridgehead. They've never come this "
        "far up the gorge before, and they've started chewing the span's anchor posts. I've cut stone at this post "
        "since I was fifteen, and I'm not losing the only bridge home to a pack of crystal-eaters. Drive them off the "
        "North Rim.",
        [k("Rim Gnawer Scout", 6)],
        "They're testing the rock, not you. Hit them before they've had a taste.",
        "That's the first quiet hour on the span all week.\n\nThose scouts were never this far north. Something down "
        "the gorge is drawing them, and I've a feeling it's the same thing that's got the stone getting up and "
        "walking. Stay a bit, and I'll show you.",
        nxt="scx_ringing_in_the_night"))
    A(Q("scx_ringing_in_the_night", "Ringing in the Night", HILDE, 9, 10, "Post-Hand's",
        "When a face is cut, the shards that fly off are supposed to stay where they land. This year they don't. The "
        "Loose Shardling gathers itself out of the splinters round the rim and drifts about ringing all night, and "
        "none of my cutters have slept properly in a month. Break them up along the North Rim, between the post and "
        "the lift heads. If they're as hard to kill as they are to ignore, you'll earn your supper.",
        [k("Loose Shardling", 7)],
        "Hit them where the light's brightest. That's where they hold together.",
        "Silence at last, and I can hear the winch again.\n\nIt isn't just here, you know. The camp at Low Hoist has "
        "the same trouble and worse, and the quarrymaster wants word of everything we see up here. I've a report for "
        "her, if you'll carry it.",
        requires_quests=["scx_off_the_span"], nxt="scx_down_to_low_hoist"))
    A(Q("scx_down_to_low_hoist", "Down to Low Hoist", HILDE, 10, 11, "Post-Hand's",
        "The real camp's Low Hoist, down where the gorge turns, and everything you'll want is there: beds, a mender, "
        "the skiffs and Quarrymaster Imogen Stirrat. This report says what we've seen up here, the scouts and the "
        "shards and the rest, and I'd like it in her hand today. Follow the Haul Road south down the west rim, past "
        "the Spoil Heaps, all the way to the bottom of the long arm. Low Hoist's through the lantern posts at the end. "
        "Watch for the Splitstone crews on the road, and don't stop for anyone waving.",
        [deliver("scq_post_report", "Take Hilde's report to Quarrymaster Imogen Stirrat in Low Hoist")],
        "If a crew waves you down on the road, keep walking. The honest carters don't wave.",
        "Hilde's hand, and Hilde's worries, same as last month's.\n\nI'm Imogen Stirrat, and I run this quarry on half "
        "the crews I had a year ago. The other half walked off to strip the seam and sell it. Every island in the sky "
        "wants a new anchor, and the crystal I've got left is going dull. If you're staying, I'll keep you busy.",
        grant_items=carry("scq_post_report", "Hilde's Report", "A page of the post foreman's square, careful hand: "
                          "Gnawer scouts at the span, shardlings on the rim, and a note underlined twice that the "
                          "ledges have started cracking."),
        turn_in_npc_id=IMOGEN, requires_quests=["scx_ringing_in_the_night"]))
    A(Q("scx_shard_stew", "Shard Stew", MABLI, 9, 10, "Cook's",
        "The post eats what the haul road brings up from Low Hoist, and the haul road's been slow since the robberies "
        "started. My stew's mostly water and good intentions this week. There's earthroot growing in the cracks all "
        "over the North Rim, where the old cutting left the ground broken, and it thickens a pot like nothing else. "
        "Dig me some, and the cutters will eat something with a bit of body to it tonight.",
        [gather("herb_earthroot", 5)],
        "Pull it from the crack, not the top. The root's the part that's any good.",
        "Now that's a stew. They'll stop complaining for one night, anyway.\n\nI put a bowl by for you. Eat it while "
        "it's hot, because the wind off the gorge gets into everything up here, the food included."))
    A(Q("scx_a_bowl_down_the_ledge", "A Bowl down the Ledge", MABLI, 10, 11, "Cook's",
        "There's one cutter who won't come up for his supper, Ansel Wick, and he's been working the east ledge for "
        "eleven years. He says the face will walk off if he turns his back on it. He's probably right, these days. "
        "Take him this pot, and make him eat it while it's warm. The ledge path goes down from the lift heads on the "
        "east side of the gorge.",
        [deliver("scq_stew_pot", "Take Mabli's pot down to Cutter Ansel Wick on the east ledge")],
        "Don't let him tell you he's eaten. He hasn't, and he'll say it every time.",
        "Mabli's sent her stew down again, has she? She knows I'll not come up for it.\n\nSit a minute, if you like. Watch "
        "the face. You'll see it move, if you look long enough, and once you've seen it, you'll not sleep easy up "
        "here again.",
        grant_items=carry("scq_stew_pot", "Mabli's Stew Pot", "A lidded tin pot of earthroot stew, wrapped in a cloth "
                          "and still hot enough to warm your hands."),
        turn_in_npc_id=ANSEL, requires_quests=["scx_shard_stew"]))
    A(Q("scx_cutting_for_the_cook", "Cutting for the Cook", MABLI, 10, 11, "Cook's",
        "My sister cuts on the ledges below the post, and she's been coming up at night with her hands cut to ribbons. "
        "It isn't the work. The Woken Cutting lifts itself off the faces where the blocks came out, and it slices at "
        "anyone who goes near, like it's angry about being cut in the first place. Clear them off the Cutting Ledges "
        "on the east wall. I'll keep a plate warm for her, and for you.",
        [k("Woken Cutting", 7, zone=NORTH)],
        "They're sharp all over. Keep your hands up, and don't grab them.",
        "She came up with both hands whole tonight, and she's eating with them.\n\nShe says the faces are quieter. "
        "She also says they look greyer than they used to, and she's never said anything like that before. Tell the "
        "assayer at Low Hoist, if you go down."))
    A(Q("scx_mites_in_the_winch", "Mites in the Winch", BRAM, 9, 10, "Winch-Hand's",
        "This winch drops cutters down to the ledges and pulls the blocks back up, and the Seam Mite has got into its "
        "gears. They eat the crystal dust that settles in the works, and when they've had enough, they start on the "
        "brass. Twice this week the cage has stuck halfway down with a crew in it. Clear the mites off the North Rim "
        "round the lift heads, and I'll have the gears greased again before dark.",
        [k("Seam Mite", 8)],
        "Step on the little ones. They pop, and they'd rather you didn't know that.",
        "The cage ran top to bottom three times without a shudder.\n\nThe mites were never this thick before. My "
        "father ran this winch, and he said you'd see a dozen in a season. I've swept up more than that this morning, "
        "and they all came up from below."))
    A(Q("scx_cages_over_the_ledges", "Cages over the Ledges", BRAM, 10, 11, "Winch-Hand's",
        "The Ledge Shard Elemental climbs up the cable when the cage goes down, and it rides the cage like a passenger "
        "who doesn't want to pay. Last week one rode all the way to the top and knocked my second hand off the "
        "platform. He'll walk again, the mender says, but not soon. Go down to the Cutting Ledges on the east wall and "
        "smash them before they find the cable.",
        [k("Ledge Shard Elemental", 7)],
        "Go for the cracks. They'll come apart along the lines the cutters left in them.",
        "Not one climbed the cable today, and the cage came up empty for once.\n\nThey break along the old cutting "
        "lines, did you notice? Like the stone remembers being cut. I don't know what to make of that, but the reader "
        "at Low Hoist might."))
    A(Q("scx_the_snapped_bridge", "The Snapped Bridge", BRAM, 10, 11, "Winch-Hand's",
        "The middle bridge across the gorge came down three nights ago, all at once, with a sound like a bell. There "
        "were carters on it, I think, but nobody's been down to see. I can't leave the winch, and the post can't spare "
        "a cutter. Go and look at the snapped bridge, halfway down the long arm on the west side of the gorge, and "
        "tell me what you find there.",
        [explore(*SNAPPED_BRIDGE, "Find the snapped bridge halfway down the gorge's west side")],
        "If there's anyone still clinging on, shout first. Don't climb down to them.",
        "Nobody on it, thank the stone, and nobody under it either.\n\nBut it didn't snap, did it? You said the "
        "anchor stone just crumbled where it held the cable. Crystal doesn't crumble. Something's wrong with it, all "
        "the way through."))
    A(Q("scx_scouts_on_the_ledges", "Scouts on the Ledges", HILDE, 10, 11, "Post-Hand's",
        "The Splitstone crews walked off the job last spring, half of them men I trained, and now they come back to "
        "strip the faces we spent years opening. The Splitstone Scab works the ledges at night with a pick and a sack, "
        "taking the best of the seam and leaving the rest cracked. They're worse than thieves. A thief doesn't ruin "
        "the face for the next cutter. Run them off the Cutting Ledges on the east wall.",
        [k("Splitstone Scab", 7)],
        "They'll run if they're losing. Let them, as long as they drop the sack.",
        "Run off, and the ledges are ours again for a night.\n\nSome of those faces I knew, and they knew me. One of "
        "them called me by name before he ran. I'd sooner not think about that too long.",
        requires_quests=["scx_off_the_span"]))

    # ============================================================================== OUT ON THE NORTH (10-13)
    A(Q("scx_stripped_faces", "Stripped Faces", ANSEL, 10, 11, "Ledge-Cutter's",
        "I've cut this face for eleven years, and the Splitstone crews strip it in a night. The Splitstone Scab saws "
        "the best offcuts out and leaves the face cracked so badly nobody can cut it again. If I can show the "
        "quarrymaster what they're taking, she might send a crew up to guard the ledges. Bring me the offcuts they've "
        "stolen, from the scabs on the Cutting Ledges.",
        [fetch("scq_stolen_offcut", 5)],
        "They wrap the offcuts in rags so they don't ring. Listen for the ones that don't.",
        "That's my cutting, every piece, and that's my mark on that one there.\n\nLook at the colour, though. These "
        "came off the face a week ago, and they're already greying at the edges. The old crystal never did that, "
        "not in eleven years.",
        requires_quests=["scx_a_bowl_down_the_ledge"]))
    A(Q("scx_the_face_walks", "The Face Walks", ANSEL, 10, 11, "Ledge-Cutter's",
        "You've seen it now, so you'll believe me. The Woken Cutting tears itself loose from the face where I've been "
        "working and stands up, sharp all over, and it doesn't like me. I've a family in Low Hoist, and a quota I'll "
        "never make if I spend the day ducking. Smash every one you find on the Cutting Ledges, and give me a quiet "
        "afternoon at the face.",
        [k("Woken Cutting", 6)],
        "They're slow to turn. Get round the side of them and they're half as dangerous.",
        "I cut a whole block this afternoon without anything getting up.\n\nIt's the cutting that wakes them, I'm "
        "sure of it now. The deeper we go, the more of them stand up. And the deeper we go, the greyer the stone. "
        "Those two things are the same thing, I'd bet my pick on it.",
        requires_quests=["scx_a_bowl_down_the_ledge"]))
    A(Q("scx_the_heaps_get_up", "The Heaps Get Up", PETRA, 11, 12, "Heap-Warden's",
        "Nine hundred years of waste rock is piled on the west rim, and the cutting's woken it. The Spoil Elemental "
        "pulls itself together out of the heaps and lumbers toward the Haul Road, and if it reaches the road, the "
        "carts don't get past. My grandmother watched these heaps, and her mother before her, and nothing ever moved "
        "but the dust. Knock them back down into the Spoil Heaps before they reach the road.",
        [k("Spoil Elemental", 7)],
        "They're heavy and slow. Make them chase you, and they'll fall apart trying.",
        "They're heaps again, and they're staying heaps for now.\n\nWhen they came apart, did you see what was "
        "inside? Old crystal, cut centuries ago and thrown away as waste. It's brighter than anything coming off the "
        "faces today. That's not how it's supposed to be."))
    A(Q("scx_the_heaved_slab", "The Heaved Slab", PETRA, 11, 12, "Heap-Warden's",
        "Something heaved a slab up out of the ground on the west rim last night, a slab bigger than a bunkhouse. I "
        "heard it from my hut, a groan like a ship's timbers, and then a crack. I'm not going near it alone. Go and "
        "look at the heaved slab in the Spoil Heaps, on the west side of the gorge, and tell me whether anything came "
        "up out of the hole.",
        [explore(*HEAVED_SLAB, "Find the heaved slab on the west rim in the Spoil Heaps")],
        "If the ground's humming when you get there, back away. It hummed before it heaved.",
        "Nothing came out? Then it was the heap itself, standing up all at once.\n\nI've written to Low Hoist about "
        "it. They'll say the cutting's to blame. They always say that, and I've started to think they're right.",
        requires_quests=["scx_the_heaps_get_up"]))
    A(Q("scx_robbed_on_the_road", "Robbed on the Road", LEW, 12, 13, "Carter's",
        "I drive the cut blocks down to Low Hoist, or I did, till the Splitstone crews started taking the carts. The "
        "Splitstone Cart-Robber waits where the Haul Road narrows above the lantern posts and cuts the traces before "
        "you've seen him. I've lost two loads and a good mule this month. Clear them off the Haul Road, and I'll take "
        "a full cart down tomorrow.",
        [k("Splitstone Cart-Robber", 7)],
        "They'll go for the traces first. If you hear a knife on leather, turn round.",
        "I drove a load all the way down to the posts and back without a knife in sight.\n\nThe robbers aren't "
        "selling to anyone in Low Hoist, you know. The blocks go somewhere else, on skiffs nobody signs for. Ask the "
        "tally clerk who's buying.",
        nxt="scx_the_overturned_cart"))
    A(Q("scx_the_overturned_cart", "The Overturned Cart", LEW, 12, 13, "Carter's",
        "My cousin's cart went over on the Haul Road two days ago, and he hasn't come home. The crews tipped it to get "
        "the load off, I'd guess, and he'd have run for it. Or he'd have tried. Go and find the overturned cart, low "
        "on the Haul Road's west side, and see if he left any sign of where he went.",
        [explore(*OVERTURNED_CART, "Find the overturned cart low on the Haul Road's west side")],
        "He'd have left his hat. He always leaves his hat, my cousin.",
        "His hat, under the wheel. He'll have gone up the gully toward the Old Workings, the fool.\n\nIf the crews "
        "have him, they've got him in there. The foreman at Low Hoist has been wanting someone to go in after them, "
        "and now so do I.",
        requires_quests=["scx_robbed_on_the_road"]))

    # ============================================================================== LOW HOIST: THE NORTH'S WORK
    A(Q("scx_half_the_crews", "Half the Crews", IMOGEN, 10, 11, "Quarrymaster's",
        "I had sixty cutters a year ago, and I've thirty now. The rest walked off to strip the seam and sell what they "
        "take, and they call themselves the Splitstone crews. The Splitstone Scab still works my Cutting Ledges at "
        "night, up the long arm, ruining faces I'll need in ten years' time. I can't spare a crew to guard every "
        "ledge. Go up there and teach them the ledges aren't free any more.",
        [k("Splitstone Scab", 6)],
        "Some of them were good cutters once. That doesn't mean you have to be gentle.",
        "That'll keep them off for a week, maybe two.\n\nYou'll hear people in this camp call them traitors. Some of "
        "them are. Some of them walked off because I worked them double and paid them the same, and I'd be lying if "
        "I said I didn't know it.",
        requires_quests=["scx_down_to_low_hoist"], zone=TOWN))
    A(Q("scx_samples_from_the_rim", "Samples from the Rim", PHILIPPA, 10, 11, "Assayer's",
        "I test every block before it goes up the lift, and a year ago I passed nine in ten. This month I'm passing "
        "four. The rest ring dull when I strike them, and I can't tell you why. I'd like to know whether it's only "
        "the faces, or the loose crystal as well. The Loose Shardling on the North Rim is made of fresh splinters, so "
        "bring me the ringing shards out of them, and I'll test them against the old ones.",
        [fetch("scq_ringing_shard", 5)],
        "Wrap them separately. If they touch, they ring each other and I can't hear a thing.",
        "Fresh shards, and they still ring, but they ring flat, a half-note under where they should.\n\nIt's "
        "everywhere, then. Not one bad face, or one bad seam. The whole Brightvein's going off-key, and I've never "
        "heard of such a thing.",
        zone=TOWN))
    A(Q("scx_grey_from_inside", "Grey from Inside", ANNIS, 11, 12, "Reader's",
        "The Lenswold sent me to read the pit's walls, and I can't make the readings agree. The new crystal is greying "
        "from the inside out, but I've nothing old enough to compare it to. The Spoil Elemental on the west rim is "
        "built from waste rock thrown out centuries ago, and the cores inside them should be the old crystal, cut "
        "before any of this began. Bring me their spoil cores from the Spoil Heaps.",
        [fetch("scq_spoil_core", 5)],
        "Mind the dust when they come apart. It's bad for the lungs, the mender says.",
        "Look at that. Thrown away as waste, and brighter than the best block in the yard.\n\nThe crystal used to be "
        "like this, all the way through. Something's taking the light out of it, slowly, and it's been happening for "
        "longer than anyone noticed. I'll write to the Lenswold tonight.",
        zone=TOWN))
    A(Q("scx_slag_on_the_heaps", "Slag on the Heaps", PHILIPPA, 11, 12, "Assayer's",
        "When a block fails the assay, we throw it on the heaps, and it used to lie there and stay thrown. Now the "
        "failed blocks are fusing together into the Slagged Crystal Golem, and they come down off the Spoil Heaps "
        "looking for the yard. I failed most of those blocks myself, which makes it feel personal. Break them up on "
        "the west rim before they find their way down the haul road to me.",
        [k("Slagged Crystal Golem", 6)],
        "They're full of flaws, the same ones I failed them for. Hit the flaws.",
        "Broken, and they won't fuse again in a hurry.\n\nThey came looking for the yard, the warden said, as if they "
        "knew where they'd been thrown out from. Stone shouldn't know anything. I keep saying that, and it keeps "
        "being less true.",
        requires_quests=["scx_samples_from_the_rim"], zone=TOWN))
    A(Q("scx_dust_in_the_lungs", "Dust in the Lungs", RODRIGO, 11, 12, "Mender's",
        "Twenty years I worked the copper at Chuquicamata, and the dust nearly killed me there too. The crews here "
        "cough the same cough, deep and dry, and it's getting worse since the crystal started going grey. Mageroyal "
        "grows along the rims of the North Shardcut, and boiled down it opens the chest. Bring me enough for a few "
        "pots of it, and I'll keep these people breathing a while longer.",
        [gather("herb_mageroyal", 6)],
        "Pick the flowers with the stems. They're what does the work in the pot.",
        "That's good, a week of breathing for the worst of them.\n\nAt home we'd have had masks, and a doctor, and a "
        "union. Here we've got me and a pot. It's not nothing, but it's not much either, and the dust keeps coming.",
        zone=TOWN))
    A(Q("scx_dust_devils", "Dust Devils", OSWIN, 11, 12, "Tally-Clerk's",
        "Every block that leaves for an anchor goes in my book, with the island it's for and the day it went. The "
        "blocks are counted at the top of the haul road with tally sticks, and the Heap Dust Devil keeps spinning up "
        "off the Spoil Heaps and scattering them all over the west rim. I've three days of blocks I can't account "
        "for. Break up the dust devils, and let the counting carry on.",
        [k("Heap Dust Devil", 7)],
        "They spin faster when they're angry. Wait for them to slow, then hit.",
        "The sticks are where they should be, and the count's begun again.\n\nIt doesn't add up, though. It never "
        "adds up any more. More blocks leave the Cutters' Post than arrive at Low Hoist, every week, and the "
        "difference isn't dust.",
        zone=TOWN))
    A(Q("scx_missing_from_the_book", "Missing from the Book", OSWIN, 12, 13, "Tally-Clerk's",
        "Every cart gets a waybill at the Cutters' Post and gets it signed again here, and the ones the Splitstone "
        "crews take never get the second signature. The Splitstone Cart-Robber keeps the waybills, as far as I can "
        "tell, because they're worth something to whoever's buying. Bring me the stolen waybills off the robbers on "
        "the Haul Road. If I can see the loads, I can see who's paying for them.",
        [fetch("scq_waybill", 5)],
        "They'll have scribbled prices on them. Don't rub anything out, I want every mark.",
        "Prices in pencil, and good ones too. Better than I'd pay.\n\nThat's a buyer with deep pockets, and a buyer in "
        "a hurry. An island that can't wait for its quota, I'd say, buying stolen crystal off the crews rather than "
        "wait its turn. I'll find out which.",
        requires_quests=["scx_dust_devils"], zone=TOWN))
    A(Q("scx_carts_up_the_haul_road", "Carts up the Haul Road", LOMAX, 12, 13, "Foreman's",
        "I've lost two crews to the Splitstone gangs and one to the Old Workings, and I'm not losing my carts as "
        "well. The Splitstone Bruiser rides the carts up the Haul Road and the Splitstone Lookout whistles them in "
        "from the rocks, and between them, nothing gets through. Clear the road from the lantern posts up the long "
        "arm. I'll send the next load up behind you.",
        [k("Splitstone Bruiser", 5), k("Splitstone Lookout", 5)],
        "Get the lookouts first. A bruiser on his own doesn't know where you are.",
        "The cart got through, top to bottom, and the carter's buying the mess a round.\n\nThe gang that's left on "
        "the road answers to one man, Dunn, and they call him the Crowbar. He's holed up in the Old Workings with the "
        "rest of them, and sooner or later somebody's going in after him.",
        zone=TOWN))
    A(Q("scx_runaway_golems", "Runaway Golems", COBB, 12, 13, "Liftmaster's",
        "The hauling golems pull the carts up the steep stretches of the Haul Road, and they've always done as they're "
        "told. This month the Runaway Hauling Golem walks off with a full cart behind it, and it doesn't stop at the "
        "edge. I've lost three carts and a golem over the side already. Bring them down on the Haul Road before any "
        "more of my carts go into the gorge.",
        [k("Runaway Hauling Golem", 6)],
        "Cut them off from the edge first. They'll walk straight off if you let them.",
        "Down, every one, and the carts are still on the road.\n\nThose golems are cut from the same crystal as "
        "everything else, and they're going wrong the same way. My lifts are crystal too, at the joints. I've started "
        "checking them twice a day.",
        zone=TOWN))
    A(Q("scx_where_the_crews_sleep", "Where the Crews Sleep", NELL, 12, 13, "Turncoat's",
        "I walked off with the Splitstone crews, and I walked back three months later. Nobody here's forgiven me, "
        "and I don't blame them, but I know where the crews sleep. They keep a tarp on the Haul Road, east of the "
        "road near the bottom of the long arm, where they rest between robberies. Go and look at it for me. If it's "
        "still there, I know what they're planning next.",
        [explore(*CREW_TENT, "Find the Splitstone crews' tarp on the Haul Road")],
        "If anyone's under it, don't fight them there. Just come back and tell me.",
        "Still there, and still full of offcuts. Then they haven't moved yet.\n\nThey're waiting on Dunn. He sends "
        "word out of the Old Workings when there's a load worth taking, and they go. If he stopped sending word, half "
        "of them would wander home.",
        zone=TOWN))
    A(Q("scx_tunnellers", "Tunnellers", LOMAX, 12, 13, "Foreman's",
        "The Old Workings were the first workings in the Brightvein, abandoned when the seam ran out up there, and the "
        "Splitstone crews have dug them out again. The Splitstone Tunneler cuts new stalls off the old drifts, looking "
        "for any crystal we missed, and every stall weakens the rock under the Haul Road. I lost a crew in there when "
        "it flooded. Go in off the Haul Road and stop the tunnelling.",
        [k("Splitstone Tunneler", 6, zone=WORKINGS)],
        "The drifts loop round. If you're cornered, keep going and you'll come out behind them.",
        "They'll not be cutting any more stalls for a while.\n\nYou saw the flooded level, then, down the winze at the "
        "far end. That's where my crew drowned, when the pumps stopped. Dunn's down there now, I'd guess, with his "
        "feet dry and his crowbar handy.",
        rewards=[("main_hand", "weapon", "staff", "agility"), ("chest", "armor", "leather", "agility"),
                 ("legs", "armor", "mail", "strength")],
        requires_quests=["scx_carts_up_the_haul_road"], zone=TOWN))
    A(Q("scx_the_crowbar", "The Crowbar", IMOGEN, 12, 13, "Workings",
        "The Splitstone crews answer to one man, and he's sitting in the Old Workings. \"Crowbar\" Dunn was my best "
        "foreman once, and the first to walk off, and he took half my crews with him. He's down in the flooded level "
        "past the winze, where the pumps stopped, and everything the crews steal goes through his hands. Take him out "
        "of the Workings, and the crews on the road will fall apart on their own.",
        [boss('"Crowbar" Dunn', WORKINGS)],
        "He'll try to lever you off your feet. Stand somewhere with something solid behind you.",
        "Dunn's gone, then. I keep waiting to feel glad about it.\n\nHe was a good foreman, and I worked him into "
        "the ground, and he walked. I'm not saying he was right. I'm saying I'll pay the crews that are left a "
        "fairer wage, starting this week, and I don't want to have to do this again.",
        requires_quests=["scx_tunnellers"], zone=TOWN, elite=True))

    # ============================================================================== LOW HOIST: THE SOUTH'S WORK
    A(Q("scx_lookouts_on_the_south_rim", "Lookouts on the South Rim", LOMAX, 13, 14, "Foreman's",
        "With Dunn gone, what's left of the crews has pulled back south to the old cutting sheds, and they've put "
        "lookouts all along the South Rim. The Splitstone Sentry stands on the rim paths and turns back anyone coming "
        "east out of Low Hoist, my cutters included. I've faces on that side I haven't seen in two months. Go out the "
        "east gate and clear the South Rim.",
        [k("Splitstone Sentry", 7, zone=SOUTH)],
        "They signal each other with mirrors. If you see a flash, there's another one close.",
        "The rim path's open, and my cutters walked out to the old faces this morning.\n\nThe crews' camp is further "
        "on, in the sheds east along the rim. That's their last ground. When they lose that, they'll have nowhere "
        "left to go but home, or over the edge.",
        requires_quests=["scx_the_crowbar"], zone=TOWN))
    A(Q("scx_cages_over_the_gorge", "Saws on the Loose", COBB, 13, 14, "Liftmaster's",
        "The old cutting saws on the South Rim were left where they stood when the crews walked off, and something's "
        "woken them. The Abandoned Saw Construct runs its blade at anything that moves, and it's cut through two of "
        "my lift cables on that side already. I can't run a cage across the gorge with saws on the loose. Shut them "
        "down along the South Rim.",
        [k("Abandoned Saw Construct", 6, zone=SOUTH)],
        "The blade kicks back when it bites, so step aside when it's caught.",
        "Shut down, and my cables are whole again.\n\nOld Hamish out at the sheds will want to know. Those were his "
        "saws, and his father's before him, and he hasn't forgiven anyone for leaving them out there.",
        zone=TOWN))
    A(Q("scx_gnawers_on_the_rim", "Gnawers on the Rim", OSRIC, 13, 14, "Anchor-Warden's",
        "Anchorhold sent me for crystal, and I'm not leaving without it. I've seen the Gnawers before, on the Tether in "
        "the Reaches, chewing at the anchor chains, and now the Rim Gnawer Climber is coming up the walls of the South "
        "Rim. If they're at the source, they'll be at every anchor in the sky soon enough. Drive them back down off "
        "the South Rim.",
        [k("Rim Gnawer Climber", 7, zone=SOUTH)],
        "They come up the wall with hooks. Hit them at the lip, before they're over.",
        "Off the rim, and back down where they came from.\n\nThey're not here for the cutting, you know, or for us. "
        "They're here for the crystal, the same as on the Tether. I'd like very much to know what they do with it.",
        zone=TOWN))
    A(Q("scx_whats_left_at_the_sheds", "What's Left at the Sheds", IMOGEN, 14, 15, "Quarrymaster's",
        "The crews' last ground is the old cutting sheds on the South Rim, east of here, and that's where the stolen "
        "crystal is. The Splitstone Cutter works the sheds' saws on stolen blocks day and night, cutting them small "
        "enough to sell. Every block they cut is one that never reaches an anchor. Go into the Splitstone Camp and "
        "stop the cutting.",
        [k("Splitstone Cutter", 7, zone=SOUTH)],
        "They're cutters first, and fighters second. Get in close, where the saws can't reach.",
        "The saws are quiet, and the blocks are coming back to the yard.\n\nI'm told some of the cutters you fought "
        "asked after their families in the camp. I've told the mess to feed anyone who walks back in without a "
        "weapon. We'll see how many do.",
        requires_quests=["scx_lookouts_on_the_south_rim"], zone=TOWN))
    A(Q("scx_the_chained_golems", "The Chained Golems", NELL, 14, 15, "Turncoat's",
        "When I was with the crews, they caught the crystal golems that woke on the rim and chained them to the "
        "sheds to haul for them. The Bound Crystal Golem pulls against its chains day and night, and when it breaks "
        "loose, it kills whoever's nearest. I've seen it happen. Break the golems in the Splitstone Camp, and let them "
        "stop hauling for anyone.",
        [k("Bound Crystal Golem", 5, zone=SOUTH)],
        "Don't break the chain first. The chain's the only thing keeping it from you.",
        "They're still, at last. It's kinder than what the crews did to them.\n\nI hauled beside one of those for a "
        "week. It looked at me, I swear it did, every time the whip came down. I couldn't stand it, and that's why I "
        "came back.",
        zone=TOWN))
    A(Q("scx_the_enforcers", "The Enforcers", NELL, 14, 15, "Turncoat's",
        "The Splitstone Enforcer keeps the crews in line, and the crews in line keep cutting. Half the cutters out at "
        "the sheds would walk home tomorrow if they weren't more scared of the enforcers than of the quarrymaster. I "
        "was, for three months, and I only got out because one of them was drunk. Go into the Splitstone Camp and "
        "deal with the enforcers.",
        [k("Splitstone Enforcer", 6, zone=SOUTH)],
        "They make an example of someone in every fight. Don't let it be you.",
        "A handful of cutters walked in through the east gate this afternoon with their hands open.\n\nNobody's spat at them "
        "yet. The quarrymaster said to feed them, and the messkeeper did, and Arno doesn't do anything he doesn't "
        "mean. Maybe there's room for me here too.",
        requires_quests=["scx_where_the_crews_sleep"], zone=TOWN))
    A(Q("scx_the_fences_book", "The Fence's Book", NELL, 14, 15, "Turncoat's",
        "The crews don't sell the crystal themselves. The Splitstone Fence does, and he keeps a book of every buyer "
        "and every price. The tally clerk's been trying to work out who's buying, and that book would tell him in an "
        "afternoon. The fences sit in the sheds at the Splitstone Camp with the stolen blocks round them. Bring me the "
        "book.",
        [fetch("scq_buyers_book", 1)],
        "There's only ever one book. If you find it, don't stop to read it there.",
        "That's the book, and look at the seals on the buyers. Island stewards, every one, from all over the sky.\n\n"
        "They couldn't wait for the quota, so they bought from the crews. They're not villains, any of them. They're "
        "just frightened of falling. Give it to Oswin, he'll know what to do with it.",
        requires_quests=["scx_the_enforcers"], zone=TOWN))
    A(Q("scx_turned_cutters", "Turned Cutters", OSWIN, 13, 14, "Tally-Clerk's",
        "The Turned Cutter worked my ledgers for years, coming in at dusk with his count, and now he lurks on the "
        "South Rim cutting blocks to sell. I know his face, and he knows how I count, which is exactly why he's so "
        "good at stealing from me. I've never asked anyone to fight on my behalf before. Run the turned cutters off "
        "the South Rim for me.",
        [k("Turned Cutter", 6, zone=SOUTH)],
        "They know the rim paths better than anyone. Don't follow them round a blind corner.",
        "Gone, and my count's a little closer to true tonight.\n\nI've been doing this thirty years, and I've never "
        "seen the book go wrong like this. Every week we send fewer blocks, and every week the islands need more. "
        "Something has to give, and I've a feeling it'll be an anchor.",
        zone=TOWN))
    A(Q("scx_down_the_brightvein", "Down the Brightvein", ANNIS, 15, 16, "Reader's",
        "The Brightvein's richest walls are east along the South Rim, and that's where the greying's worst. The Dulled "
        "Crystal Elemental walks the seam there, grey right through, and the cores inside them are as dark as the "
        "crystal I've been finding in the yard. I'd like to see what's at the bottom of it. Bring me their grey hearts "
        "from the Brightvein.",
        [fetch("scq_grey_heart", 4)],
        "They hit harder than they look. Something's left in them, even grey.",
        "Grey right to the centre, and cold. A heart like this should hum in your hand.\n\nIt isn't that the crystal's "
        "being worn away. Something's drinking the light out of it, as if the light itself were food. I've never read "
        "of anything that eats light. I'm not sure I want to.",
        requires_quests=["scx_grey_from_inside"], zone=TOWN))
    A(Q("scx_gnawed_not_cut", "Gnawed, Not Cut", ANNIS, 15, 16, "Reader's",
        "If something's eating the light, I want to see the teeth marks. The Brightvein Gnawer has broken into the "
        "seam's richest walls from below, and the warden there says they swarm the faces at night. The crystal they "
        "chew should show me how they eat it. Bring me gnawed crystal out of the Brightvein, east along the South Rim.",
        [fetch("scq_gnawed_crystal", 6)],
        "They'll go for the crystal before they go for you, and you can use that.",
        "There it is. The shine's gone wherever the teeth went in, and nowhere else.\n\nThey aren't eating the stone. "
        "They're eating the light in it, and leaving the stone behind. Whatever they are, that's what they're for. "
        "And they're getting more of it every year.",
        requires_quests=["scx_down_the_brightvein"], zone=TOWN))
    A(Q("scx_listen_at_the_wall", "Listen at the Wall", ANNIS, 15, 16, "Reader's",
        "The seam-warden says you can hear something in the Brightvein's wall at night if you put your ear to it. I "
        "want to know whether it's the Gnawers or something bigger. Their burrows open low in the wall, east along the "
        "Brightvein past the amethyst pillars. Go and listen at the burrows, and tell me exactly what you hear. Don't "
        "go in, whatever it sounds like.",
        [explore(*BURROWS, "Listen at the Gnawers' burrows in the Brightvein's wall", zone=SOUTH)],
        "Keep your ear to the stone, not the hole. You'll hear more, and nothing will bite it.",
        "Grinding, slow and huge, deep below. And something breathing in time with it.\n\nThat's not a swarm. That's "
        "one thing, very big, at the heart of the seam. The quarrymaster needs to hear this, today.",
        requires_quests=["scx_gnawed_not_cut"], zone=TOWN))
    A(Q("scx_burrowers_in_the_wall", "Burrowers in the Wall", OSRIC, 15, 16, "Anchor-Warden's",
        "The Brightvein Burrower is undermining the seam's best walls, tunnelling through them from below until whole "
        "faces fall into the gorge. Every face that falls is an anchor that'll never be cut, and Anchorhold can't wait "
        "another season. The seam-warden's holding the Brightvein almost alone. Go east along the South Rim and kill "
        "the burrowers before they bring the whole wall down.",
        [k("Brightvein Burrower", 5, zone=SOUTH)],
        "They come out of the wall without warning, so don't stand right against it.",
        "Dead, and the wall's holding.\n\nI'll take what blocks the quarrymaster can spare back to Anchorhold, even if "
        "they ring a little flat. A flat anchor's better than none, and the Holdfast doesn't have long. I'll tell "
        "Odile you did your part, and more.",
        requires_quests=["scx_gnawers_on_the_rim"], zone=TOWN))
    A(Q("scx_the_spitters", "The Spitters", OSRIC, 15, 16, "Anchor-Warden's",
        "The Vein Spitter clings to the Brightvein's walls and spits acid at anyone cutting, and the acid eats through "
        "a cutter's leathers in a breath. The seam-warden's lost her last pair of cutters to it. I've watched these things "
        "on the Tether eat through anchor chain. Go into the Brightvein and put an end to the spitters.",
        [k("Vein Spitter", 6, zone=SOUTH)],
        "They spit from above. Watch the wall, it's where they'll be.",
        "That's the spitters dealt with, and the warden's got her cutters back at the face.\n\nThe Gnawers here are "
        "the same as the ones in the Reaches, every kind. They came from somewhere together, and they're everywhere "
        "the crystal is. I'll put that in my report, for all the good it'll do.",
        zone=TOWN))
    A(Q("scx_bad_air_in_the_brightvein", "Bad Air in the Brightvein", RODRIGO, 15, 16, "Mender's",
        "The cutters coming back from the Brightvein have a new cough, worse than the dust. They say the air down "
        "there tastes like old coins since the Gnawers broke in. At home we'd call that a gas, and we'd clear the "
        "mine. Here there's no clearing anything. Bruiseweed grows on the South Shardcut's rims, and it eases the "
        "chest. Bring me some, and I'll make a draught for anyone going down.",
        [gather("herb_bruiseweed", 6)],
        "Breathe through your sleeve when you're near the burrows. That much I'm sure of.",
        "That'll do for a draught or two.\n\nI asked the reader what the air was, and she didn't know. Nobody here "
        "knows what anything is any more. At least at home, when the mine was killing us, we knew why.",
        requires_quests=["scx_dust_in_the_lungs"], zone=TOWN))
    A(Q("scx_supper_for_the_last_warden", "Supper for the Last Warden", ARNO, 15, 16, "Messkeeper's",
        "Seam-Warden Liesl Faro hasn't left the Brightvein in a month, and she's living on whatever the cutters "
        "carry out to her. She sat at my table every night for twenty years before that. I've packed her a proper "
        "supper, bread and cheese and a flask of something warming. Take it out east along the South Rim to the "
        "Brightvein, and tell her there's a seat kept for her.",
        [deliver("scq_warden_supper", "Take Arno's supper to Seam-Warden Liesl Faro in the Brightvein")],
        "Tell her the flask is from the mess, not from me. She'll drink it then.",
        "Arno's bread, still soft. He'll have baked it this morning.\n\nTell him I'll come back when the wall stops "
        "talking. You've heard it, haven't you, the grinding at night? Something's eating the heart of this seam, and "
        "I'm not leaving it alone with it.",
        grant_items=carry("scq_warden_supper", "Arno's Supper", "A cloth bundle of fresh bread and hard cheese, and a "
                          "stoppered flask that smells of honey and something stronger."),
        turn_in_npc_id=LIESL, zone=TOWN))
    A(Q("scx_the_mess_runs_short", "The Mess Runs Short", ARNO, 12, 13, "Messkeeper's",
        "The mess feeds the crews at dawn and dusk, and the bread comes down the Haul Road on the same carts as the "
        "crystal goes up. The Splitstone Lookout sits on the rocks above the road and whistles the robbers in "
        "whenever a cart passes, bread and all. I had a mess full of hungry cutters and no supper last night. Clear "
        "the lookouts off the Haul Road for me.",
        [k("Splitstone Lookout", 6)],
        "They'll whistle before they throw, so duck when you hear it.",
        "The bread came in this morning, all of it, and warm.\n\nThe cutters ate like they hadn't in a week, because "
        "they hadn't. You'll find a bowl waiting at the end of the bench whenever you come in, for as long as I run "
        "this mess.",
        zone=TOWN))
    A(Q("scx_dead_weight", "Dead Weight", COBB, 16, 17, "Liftmaster's",
        "At Hoistfall, where the gorge opens out, the old anchor-stones are coming loose from the mouth and falling. "
        "The Fallen Anchor-Stone doesn't stay fallen, though. It gets up and walks, and it's heavy enough to crush a "
        "cage flat. The bridge to the Lenswold runs right past them. Go down to Hoistfall, at the bottom of the South "
        "Shardcut, and break them up.",
        [k("Fallen Anchor-Stone", 6, zone=SOUTH)],
        "They're slow to start and hard to stop. Don't stand in the way when they get going.",
        "Broken, and the bridge keeper sent word that the path's clear.\n\nThose stones held the mouth of the gorge "
        "open for nine hundred years. If they're failing now, the whole Shardcut's failing, slowly, from the bottom "
        "up. I'd rather not be standing on it when it goes.",
        zone=TOWN))
    A(Q("scx_anchor_stone", "Anchor-Stone", PHILIPPA, 16, 17, "Assayer's",
        "The oldest crystal in the Shardcut is in the anchor-stones at Hoistfall, cut when the quarry first opened. "
        "If anything's kept its ring, it'll be them. The Fallen Anchor-Stone is coming loose off the gorge's mouth, "
        "and I'd like chips off them before they fall all the way. Bring me anchor-stone chips from Hoistfall, and "
        "I'll know how far the greying's gone.",
        [fetch("scq_anchor_chip", 4)],
        "Strike a chip before you pocket it. If it still rings true, it's a good one.",
        "Flat, every one, even the oldest stone in the quarry.\n\nNine hundred years they rang true, and now they "
        "don't. It isn't the cutting, and it isn't the age. Something's reached all the way down to the bottom of the "
        "Brightvein, and it's eating its way back up.",
        requires_quests=["scx_slag_on_the_heaps"], zone=TOWN))
    A(Q("scx_wreckers_at_the_mouth", "Wreckers at the Mouth", LOMAX, 16, 17, "Foreman's",
        "The last of the Splitstone crews have gone down to Hoistfall, and they've stopped stealing and started "
        "wrecking. The Splitstone Wrecker cuts the bridge ropes and topples the cranes, as if they've decided that if "
        "they can't have the Shardcut, nobody can. One of them was my brother-in-law. Go down to Hoistfall and stop "
        "them before they bring the Lenswold bridge down.",
        [k("Splitstone Wrecker", 7, zone=SOUTH)],
        "They'll go for the ropes before they go for you. Keep them off the bridge.",
        "Stopped, and the bridge is still standing.\n\nMy brother-in-law wasn't among them, I made sure to ask. He walked back "
        "in through the east gate last week with his hands open, and I'll be eating supper with him tonight. I'm not "
        "sure yet what I'll say.",
        requires_quests=["scx_lookouts_on_the_south_rim"], zone=TOWN))
    A(Q("scx_the_seam_heart", "The Seam Heart", IMOGEN, 16, 17, "Seam-Heart",
        "The reader's told me what you heard in the wall, and the warden says it's louder every night. The Seam-Eater, "
        "the warden calls it, sits at the heart of the Brightvein, and it's been eating the light out of my crystal "
        "from below for longer than any of us knew. Every grey block, every flat anchor, every face that walked off, "
        "it all comes back to that. The way down is through the burrows at the Brightvein, along the vein itself. Go "
        "down into the Seam Heart and kill it.",
        [boss("The Seam-Eater", HEART)],
        "It feeds on the seam's light to heal. Fight it where the walls are already grey.",
        "The Seam-Eater's dead, and the warden says the wall's gone quiet for the first time in a year.\n\nThe crystal won't come "
        "back, the reader says, not what's already grey. But what's left will stay bright now, and we can cut again. "
        "As for what that thing was, and what the Gnawers are, nobody here can tell you. The scholars in the Lenswold "
        "might, if anybody can.",
        requires_quests=["scx_listen_at_the_wall"], zone=TOWN, elite=True))

    # ============================================================================== OUT ON THE SOUTH (13-17)
    A(Q("scx_the_lookout_tower", "The Lookout Tower", KASIA, 13, 14, "Scout's",
        "The Splitstone crews keep a lookout tower on the South Rim, and from the top of it you can see every path "
        "out of Low Hoist. I keep a list of their lookouts, and I can't add to it without knowing who's in that tower. "
        "It's south along the rim, on the high ground over the gorge. Go up to it and look, and come back and tell me "
        "how many they've got.",
        [explore(*LOOKOUT_TOWER, "Find the crews' lookout tower on the South Rim", zone=SOUTH)],
        "Stay low on the approach. The mirrors'll catch anything moving on the skyline.",
        "Empty, and the mirrors gone. They've pulled back to the sheds.\n\nThat's the first time in months they've "
        "given up ground without being pushed. Something's frightened them, and I don't think it's us.",
        zone=SOUTH, nxt="scx_a_shorter_list"))
    A(Q("scx_a_shorter_list", "Thin Out the Sentries", KASIA, 13, 14, "Scout's",
        "The tower's empty, but the Splitstone Sentry still holds the paths below it, and they've doubled up since "
        "the crews pulled back. My list's longer than it was a week ago. I'd be glad of anyone who'd like to shorten "
        "it. Clear the sentries off the South Rim, from the tower down to the bend.",
        [k("Splitstone Sentry", 6, zone=SOUTH)],
        "They're nervous now. A nervous sentry shouts before he fights, so listen.",
        "That's a shorter list, and a quieter rim.\n\nI've been scouting these crews a year, and I knew most of them "
        "before that. It's an odd thing, crossing names off a list of people you used to drink with. I'll be glad "
        "when it's done.",
        zone=SOUTH, requires_quests=["scx_the_lookout_tower"]))
    A(Q("scx_my_fathers_saws", "My Father's Saws", HAMISH, 14, 15, "Shed-Keeper's",
        "Those sheds were mine, and my father's before me, and the saws in them were his. The crews left them out on "
        "the rim when they took the sheds, and something's woken them. The Abandoned Saw Construct runs his blades at "
        "anyone who goes near. I'd like his saw teeth back, at least, the crystal teeth with his mark on the bar. "
        "Bring them to me from the South Rim.",
        [fetch("scq_saw_teeth", 5)],
        "Mind the blade when it stops. It's not done until the teeth are off it.",
        "His mark, worn nearly smooth. Fifty years of cutting on that bar.\n\nI'll fit them to a new saw when the "
        "sheds are mine again. He'd like that, I think. He never liked anything going to waste, least of all good "
        "crystal.",
        zone=SOUTH))
    A(Q("scx_selling_my_seam", "Selling My Seam", HAMISH, 14, 15, "Shed-Keeper's",
        "They're cutting my seam with my saws and selling it to anyone with coin. The Splitstone Fence sits in my "
        "own sheds counting money that should be mine, and the camp's. I'm too old to throw anyone out of anywhere, "
        "but you aren't. Go into the Splitstone Camp and put the fences out of business.",
        [k("Splitstone Fence", 5, zone=SOUTH)],
        "They throw charged shards when they're cornered. Get close fast.",
        "Out of business, and my sheds a little quieter for it.\n\nThe quarrymaster says I'll have them back when the "
        "crews are gone. I'll believe it when I'm standing in them. But I'll believe it a little more today than I "
        "did yesterday.",
        zone=SOUTH))
    A(Q("scx_eating_the_light", "Eating the Light", LIESL, 15, 16, "Warden's",
        "I'm the last warden still on the Brightvein, and every night the Gnawers swarm the faces and eat the shine "
        "out of them. The Brightvein Gnawer comes up out of the burrows by the dozen and leaves the walls grey behind "
        "it. My cutters won't work the face after dark any more, and I can't blame them. Clear the Gnawers off the "
        "Brightvein's walls.",
        [k("Brightvein Gnawer", 8, zone=SOUTH)],
        "They swarm what's brightest. Stand by something dull and let them come to you.",
        "Cleared, for tonight at least.\n\nThey'll be back. They always come back, more every week. Whatever's below "
        "is calling them up, or sending them, and until it stops, I'll keep standing here.",
        zone=SOUTH))
    A(Q("scx_grey_walls", "Grey Walls", LIESL, 15, 16, "Warden's",
        "The walls the Gnawers have eaten go grey and stand up. The Dulled Crystal Elemental walks out of the faces "
        "where the shine used to be and drains the light from anything bright, lanterns and cutters' tools alike. My "
        "last lantern went out this week. Break them up along the Brightvein, and let me have some light to work by.",
        [k("Dulled Crystal Elemental", 6, zone=SOUTH)],
        "Douse your own light before you fight them. It's what they're after.",
        "Broken, and my lantern's lit again.\n\nI've watched the walls go grey for a year. I used to think it was "
        "age. Now I know it's hunger, and hunger doesn't stop on its own.",
        zone=SOUTH, requires_quests=["scx_eating_the_light"]))
    A(Q("scx_wind_off_the_mouth", "Wind off the Mouth", SILAS, 16, 17, "Bridge-Keeper's",
        "This is Hoistfall, where the gorge opens out, and the wind comes up off the mouth cold enough to freeze the "
        "bridge ropes stiff. The Hoistfall Shard Wraith rides that wind, all ice and facets, and it chills anyone "
        "crossing to the bone. I lost a traveller over the side last week when his hands froze on the rope. Clear the "
        "wraiths off Hoistfall.",
        [k("Hoistfall Shard Wraith", 7, zone=SOUTH)],
        "They're colder close up. Get your blows in fast, and step back to warm your hands.",
        "Cleared, and the ropes are only cold now, not frozen.\n\nThe bridge goes over to the Lenswold, and the "
        "scholars there send word every week asking what's happening to the crystal. Somebody ought to go and tell "
        "them in person.",
        zone=SOUTH, nxt="scx_word_to_the_lenswold"))
    A(Q("scx_word_to_the_lenswold", "Word to the Lenswold", SILAS, 16, 17, "Bridge-Keeper's",
        "The scholars at Lowstair have been asking about the greying crystal for months, and all they've had back is "
        "my scrawl on the bottom of a supply list. The quarrymaster's written them a proper letter, and it's been "
        "sitting on my table a week waiting for someone going over. Take it across the Hoist Bridge onto the "
        "Lenswold's Landing Terrace, and up the gatehouse to Lowstair. The Librarian there will know who should read "
        "it.",
        [deliver("scq_quarry_letter", "Take Imogen's letter to the Librarian at Lowstair")],
        "The bridge sways in the middle, so walk with it, don't fight it.",
        "A letter from the Shardcut, about the crystal? We've been begging for one.\n\nGreying from inside, and "
        "something eating the light. There are books here that might say what that means, though nobody's opened "
        "them in a long time. Leave it with me, and I'll find out who should read this first.",
        grant_items=carry("scq_quarry_letter", "Imogen's Letter", "A thick letter sealed with the quarry's pick-and-"
                          "hoist, addressed to whoever at Lowstair reads about crystal."),
        turn_in_npc_id="ls_librarian", zone=SOUTH, requires_quests=["scx_wind_off_the_mouth"]))
    # ---- plain jobs and found items (Kyle, 29 Nov 2026: "Not everything is a story driven quest", "don't forget
    #      items that drop and start quests"): short asks from the townsfolk, and things you pick up that start
    #      something
    A(Q("scx_a_lookouts_mirror", "A Lookout's Mirror", "item:scq_signal_mirror", 13, 14, "Signal",
        "Two flashes, carts on the road. Three, crew coming. One long, run. The signals are scratched into the back "
        "of a Splitstone lookout's mirror. Scout Kasia Ostrow keeps the list of the crews' lookouts on the South Rim, "
        "and she'd want to read the other side of their talk.",
        [deliver("scq_signal_mirror", "Take the mirror to Scout Kasia Ostrow on the South Rim")],
        "Don't flash it at anyone on the way. You don't know what you'd be saying.",
        "Their whole code, scratched on the back. I've been guessing at it for a year.\n\nI'll flash one long at "
        "the next lookout I see, and watch him run. It's a small thing, but I've earned a small thing.",
        zone=NORTH, turn_in_npc_id=KASIA))

    # ============================================================================== THE LAPIDARY (13-16, 17 Dec 2026)
    A(Q("scx_down_the_blast_hole", "Down the Blast Hole", PHILIPPA, 15, 16, "Assayer's",
        "The crews didn't scatter when the camp fell. Maud Varrow took the rest of them down a blast hole in the gorge "
        "wall, right under the sheds, and the hole goes into cutting halls nobody's walked since the Aetherians "
        "sealed them. I've assayed the dust that blew out of it, and it's anchor crystal, cut, older than anything "
        "on this island. If she carries that out and sells it, there's no telling which island it'll hold up. Go down "
        "the blast hole and stop Crew-Boss Maud Varrow.",
        [boss("Crew-Boss Maud Varrow", LAPIDARY)],
        "She'll go for whoever's keeping you on your feet. Don't let her keep hold of them.",
        "She's done, then, and the crews are done with her.\n\nThe stone she was after is still down there under "
        "the lens, uncut. I'll write to Anchorhold tonight. They'll want to know there's a whole hall of their "
        "history under our feet.",
        requires_quests=["scx_whats_left_at_the_sheds"], zone=TOWN, elite=True))
    A(Q("scx_the_engine_that_never_stopped", "The Engine That Never Stopped", COBB, 15, 16, "Liftmaster's",
        "Ever since the crews blasted into the old halls, my cages have been humming. It comes up through the gorge "
        "wall and into the cables, a grinding note that never stops, and the cables don't like it. Philippa says "
        "there's a cutting engine down there the Aetherians built, still turning after nine hundred years. I'd like "
        "it stopped before it shakes a cage off the line. Go down into the Lapidary and stop The Old Faceter.",
        [boss("The Old Faceter", LAPIDARY)],
        "If its wheel gets up to speed, jam it. Anything that'd knock a man senseless will knock it out of gear.",
        "The cables went quiet at noon. I stood under the main cage and listened to nothing at all.\n\nNine "
        "hundred years, and it was still cutting. You have to admire that, even if you're glad it's stopped.",
        requires_quests=["scx_whats_left_at_the_sheds"], zone=TOWN, elite=True))
    A(Q("scx_the_note_under_the_seam", "The Note Under the Seam", OSRIC, 15, 16, "Anchor-Warden's",
        "Anchorhold sent me to find out why the crystal's going dull, and I think I've found a piece of it. The crews' "
        "finder, Ilsa Moor, hears seams by ear, and since she went down into the old halls she's been singing back "
        "to it. The crystal up here dims a little every time she does. Annis swears she can hear it from the yard. "
        "Go down into the Lapidary and stop Glass-Singer Ilsa Moor.",
        [boss("Glass-Singer Ilsa Moor", LAPIDARY)],
        "Her note builds in whoever she sings at. Clear it off them before it peaks, or they'll shatter.",
        "The seam stopped dimming the hour she fell silent. Annis heard it too.\n\nShe didn't make the crystal "
        "go dull, I don't think. She heard what was doing it and sang along. That's what frightens me.",
        requires_quests=["scx_whats_left_at_the_sheds"], zone=TOWN, elite=True))
    return out
