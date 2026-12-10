"""Bellmoor's people: the Kelp Forest's town, an Oaren town of woven kelp mats on top of the forest (10 Dec 2026,
claude/underwater_zone_brief.md, the finishing list's step 3).

Kyle, 10 Dec 2026: "underwater towns are mostly all Oaren people. Some surface dwellers are allowed down there but very
few". So the crowd is Oaren, with a handful of Deepcallers who moored their bells here as guests: a goblin riveter in
Fizzik's workshop, an Earthborn welder, and two of the Leeward Star's castaways in their hull. The Oaren speak in light,
so what they say is what their light says, the way the surface folk have learned to read it. None of them gives a
quest, sells or trains. The Earthborn carry "_earth" in the id.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the Mooring: where the surface folk's bells are moored, and the Oaren who watch them
    ("bm_tf_oaren_bell_watcher", "Bell-Watcher", "oaren", F, "The Mooring",
     "The surface folk breathe out of metal bells, and I've never seen anything so strange. I come and watch them "
     "every evening, and they've started waving."),
    ("bm_tf_oaren_mat_keeper", "Mat-Keeper", "oaren", M, "The Mooring",
     "This mat's older than the Air-Bell by six hundred years, and it'll be here when the bell's rusted through. Tell "
     "the goblins to mind where they drop their bolts."),
    ("bm_tf_oaren_child", "Little Glimmer", "oaren", F, "The Mooring",
     "My light's still too bright to say anything quietly, so everyone knows what I'm thinking. The goblin cook gives "
     "me bladder cake when I flash at her."),
    # ---- Fizzik's Workshop: two of the surface folk, and an Oaren who can't keep away
    ("bm_tf_goblin_riveter", "Riveter Pocket", "goblin", F, "Fizzik's Workshop",
     "A bell's only as good as its rivets, and every rivet in Bellmoor went in by my hand. The Oaren come and watch me "
     "work, and they glow when the sparks fly."),
    ("bm_tf_earth_welder", "Diego Ferraz", "human", M, "Fizzik's Workshop",
     "I welded oil platforms off Brazil for twenty years, and now I weld diving bells in a town full of glowing "
     "people. My mother wouldn't believe a word of it."),
    ("bm_tf_oaren_curious_one", "Curious One", "oaren", M, "Fizzik's Workshop",
     "Fizzik says the bell holds air because of something called pressure. My people have lived under this water "
     "for ten thousand years, and none of us has heard of pressure."),
    # ---- the Weavers' Mat
    ("bm_tf_oaren_kelp_weaver", "Kelp-Weaver", "oaren", F, "The Weavers' Mat",
     "Every mat in Bellmoor is woven by hand, a frond at a time. I've woven this one since before the surface had "
     "ships, and it still needs mending every morning."),
    ("bm_tf_oaren_frond_gatherer", "Frond-Gatherer", "oaren", M, "The Weavers' Mat",
     "The best fronds grow at the canopy's edge, where the light's strongest. I gather them slowly, because the kelp "
     "remembers who cuts it."),
    ("bm_tf_oaren_pattern_keeper", "Pattern-Keeper", "oaren", F, "The Weavers' Mat",
     "Every weave has a pattern, and every pattern is a story in light. This one's about the first Oaren who swam up "
     "to see the sun and came back blinking."),
    # ---- the Light Market
    ("bm_tf_oaren_light_trader", "Light-Trader", "oaren", M, "The Light Market",
     "We trade in light here, a glow for a pearl, a pearl for a story. The goblin trades in rope, and he's never "
     "once understood why we laugh at his prices."),
    ("bm_tf_oaren_pearl_seller", "Pearl-Seller", "oaren", F, "The Light Market",
     "These pearls come from the deep beds, and every one has its own light. Hold one up to your eye, and you'll see "
     "the colour it was born in."),
    ("bm_tf_oaren_haggler", "Old Haggler", "oaren", M, "The Light Market",
     "My light's gone slow with age, so by the time I've finished naming a price, the buyer's forgotten what they "
     "wanted. It's a very good way to sell things."),
    # ---- the Lightwell
    ("bm_tf_oaren_well_keeper", "Well-Keeper", "oaren", F, "The Lightwell",
     "The Lightwell holds the town's oldest light, the one every other lantern in Bellmoor was lit from. I've kept it "
     "burning for three hundred years, and I'll keep it burning for three hundred more."),
    ("bm_tf_oaren_light_singer", "Light-Singer", "oaren", M, "The Lightwell",
     "At night we sing in light round the well, and the whole town glows with it. The surface folk say it looks like "
     "the sky they left behind."),
    ("bm_tf_oaren_mourner", "Quiet One", "oaren", F, "The Lightwell",
     "My light's dim because I'm mourning, and we mourn for a long time. Someone I loved went down past the coral and "
     "didn't come back, so please don't ask me where."),
    # ---- the Castaways' Raft
    ("bm_tf_earth_navigator", "Erin Callaghan", "human", F, "The Castaways' Raft",
     "I was the Leeward Star's navigator, and I've plotted a course to everywhere in this sea except home. The Oaren "
     "taught me to read their light, and it's easier than a sextant."),
    ("bm_tf_earth_chef", "Lachie Bird", "human", M, "The Castaways' Raft",
     "Ship's cook, still cooking, just with stranger fish. The Oaren won't eat anything I've cooked, but they love "
     "watching the fire, so I've got an audience every night, mate."),
    ("bm_tf_oaren_hull_watcher", "Hull-Watcher", "oaren", M, "The Castaways' Raft",
     "The surface folk sleep in that broken ship like it's a shell. I sit with them sometimes, because they cry in "
     "their sleep, and light helps."),
    # ---- the Landing Strand
    ("bm_tf_oaren_strand_warden", "Strand-Warden", "oaren", F, "The Landing Strand",
     "I watch the strand down to the canopy, so nobody falls off it into the deep. Mostly I glow very brightly at "
     "the goblins, and mostly they slow down."),
    ("bm_tf_oaren_greeter", "Greeter at the Strand", "oaren", M, "The Landing Strand",
     "Everyone who comes up the strand gets greeted, whatever they are. It's an old rule, older than the town, and "
     "it's kept us company for a very long time."),
]
