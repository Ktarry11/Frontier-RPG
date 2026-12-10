"""Pearlwatch's people: the Deepcallers' stilt village on the atoll in the eastern sea (9 Dec 2026,
claude/underwater_zone_brief.md).

All four of the brief's peoples, living together: Earthborn pearl divers from the Indo-Pacific who came through with a
stretch of reef, goblin salvagers working the old wrecks, coastal trolls who fished this sea before anyone, and the
castaways off the Leeward Star, out of Cairns. None of them gives a quest, sells or trains. The Earthborn carry
"_earth" in the id.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the Salvage Pier
    ("pw_tf_goblin_deckhand", "Deckhand Fizzle", "goblin", F, "The Salvage Pier",
     "Every crossing from Booty Bay, I'm seasick, and the captain says I'll get used to it. He's been saying that for a year, and I haven't."),
    ("pw_tf_goblin_porter", "Porter Gristle", "goblin", M, "The Salvage Pier",
     "Everything off the boat goes up the pier on my back, crates of pepper and barrels of brass alike. The divers carry more than me, and they're half my size."),
    # ---- the Driftwood
    ("pw_tf_earth_fiddler", "Seamus Rourke", "human", M, "The Driftwood",
     "The Leeward Star had me for entertainment before she ran aground, and now the Driftwood does. The trolls have taught me three drum rhythms, and I've taught them a reel."),
    ("pw_tf_earth_backpacker", "Jess Whitlock", "human", F, "The Driftwood",
     "Gap year, they said, see the world before uni. Then the sky opened, and I'm still on it. Some gap, right? I've stopped checking my phone for signal, but I still carry it."),
    ("pw_tf_troll_regular", "Old Mabu", "troll", M, "The Driftwood",
     "I sit here every evenin' and watch da sun go down over da lagoon. Fifty years I been watchin' it, and it ain't done da same t'ing twice."),
    # ---- the Salvage Yard
    ("pw_tf_goblin_cutter", "Cutter Snazz", "goblin", F, "The Salvage Yard",
     "The brass off these old wrecks doesn't look like anybody's work I know, and it's harder than ours. Boss Grindla says to stop asking who made it and keep cutting."),
    ("pw_tf_goblin_welder", "Welder Krekk", "goblin", M, "The Salvage Yard",
     "This boat's getting a motor that runs underwater. It runs, and it goes underwater. The two haven't happened at the same time yet, but they will."),
    # ---- the Roost
    ("pw_tf_goblin_handler", "Bird-Handler Zippa", "goblin", F, "The Roost",
     "The birds won't fly out over the deep water past the reef, and nobody can make them. They circle, they squawk and they come home, every single time."),
    # ---- the Stilt Village
    ("pw_tf_earth_diver_mother", "Aminah Jaji", "human", F, "The Stilt Village",
     "My children learned to swim before they could walk, the same as I did and my mother did. This lagoon's the first one they've had that sings back at them."),
    ("pw_tf_earth_diver_boy", "Little Udin", "human", M, "The Stilt Village",
     "Nenek won't let me dive past the clam beds until I'm older. I've been down to the edge of the reef twice already, but don't tell her."),
    ("pw_tf_earth_boatbuilder", "Pak Harun", "human", M, "The Stilt Village",
     "A lepa is carved from a single tree and painted like a dream. Here the trees are wrong, so I'm learning palm, and it fights the adze."),
    ("pw_tf_earth_weaver", "Siti Rahmah", "human", F, "The Stilt Village",
     "These mats are pandanus from the north shore, woven in the same pattern my grandmother used. The trolls want them for their huts, and the goblins want them for their floors."),
    # ---- the Troll Quarter
    ("pw_tf_troll_netcaster", "Netcaster Imani", "troll", F, "The Troll Quarter",
     "My nets come up full every mornin', and dat's not right for dis many mouths. Somet'ing down dere is pushin' da fish up toward us, and I don't know what."),
    ("pw_tf_troll_carver", "Carver Ozumba", "troll", M, "The Troll Quarter",
     "Da tide-totems dat keep da huts standin', I carve dem all. Da reef folk say dere's no spirits in da posts, and I say dey don't listen hard enough."),
    # ---- the Castaways' Wreck
    ("pw_tf_earth_marine_biologist", "Dr. Priya Raman", "human", F, "The Castaways' Wreck",
     "The Leeward Star took me out to count coral bleaching on the Great Barrier Reef. This reef isn't bleached at all, and half the species on it don't exist."),
    ("pw_tf_earth_deckhand", "Tommo Nguyen", "human", M, "The Castaways' Wreck",
     "The captain still runs a watch rota on a ship that'll never sail again. I stand mine every night, and I don't mind it, because somebody should."),
]
