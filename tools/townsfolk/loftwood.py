"""Loftwood's people: the Gilded Canopy's hanging village in the boughs of the Sunmother (28 Nov 2026).

Kyle: "ensure ALL towns are actually populated", and of the Canopy, "A hanging village", "Tree-keepers", "split". Most
of Loftwood is Aetherian, keepers' families who've lived in the Sunmother for generations, and the village is split
down the middle over the surge the way the order is: some think the forest is the sky healing, some think it'll choke
everything. A few Earthborn have come up the lift too. None of them gives a quest or sells anything.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the Ring
    ("lw_tf_ring_lamplighter", "Lamplighter Edda Fern", "aetherian", F, "The Ring",
     "Forty lanterns round the ring, that's what I used to light every dusk. Now it's fifty-two, because the ring's "
     "grown and nobody asked it to."),
    ("lw_tf_ring_carver", "Old Tamsin Reed", "aetherian", M, "The Ring",
     "My grandfather carved his name in the Sunmother's bark right here. Last year it was at my eye. This year I need "
     "a ladder to read it."),
    ("lw_tf_ring_children", "Pell and Lio Garrow", "aetherian", M, "The Ring",
     "We're racing round the ring. It takes longer every week, and Pell says that's because he's getting slower, but "
     "it's not, it's the tree."),
    ("lw_tf_ring_earth_painter", "Ingrid Solberg", "human", F, "The Ring",
     "I painted landscapes in Bergen, and I'm painting this one, but it won't hold still. I start a tree on Monday "
     "and by Friday it's grown out of the frame."),
    # ---- the Keepers' Hall
    ("lw_tf_hall_bloom_novice", "Novice Ilsa Dawe", "aetherian", F, "The Keepers' Hall",
     "I took my vows as a Bloomwarden in the spring. The Elder-Keeper says we're the first keepers in a thousand years "
     "to see the forest grow like it did in the old songs."),
    ("lw_tf_hall_pruner_novice", "Novice Cal Brenner", "aetherian", M, "The Keepers' Hall",
     "Ilsa and I took our vows the same day, her as a Bloomwarden and me as a Pruner. We were friends. Now we sit on opposite sides of the "
     "hall and pretend we don't see each other."),
    ("lw_tf_hall_scribe", "Scribe Wenna Holt", "aetherian", F, "The Keepers' Hall",
     "The Archivist's numbers go out to both sides in my hand. Each side reads the same pages and comes back certain it's "
     "won the argument."),
    # ---- the Treehouse Inn
    ("lw_tf_inn_regular", "Gaffer Moss", "aetherian", M, "The Treehouse Inn",
     "Best seat in the Canopy, this. You can watch the Pruners and the Bloomwardens drink at opposite ends of the room "
     "and never once look at each other."),
    ("lw_tf_inn_singer", "Rhosyn Tell", "aetherian", F, "The Treehouse Inn",
     "The old canopy songs are mine to sing on the inn's porch. Half the verses are about the trees growing tall enough to touch "
     "the sun, and lately nobody's sure if that's a blessing or a warning."),
    ("lw_tf_inn_earth_trucker", "Dale Kowalski", "human", M, "The Treehouse Inn",
     "I drove trucks across Ohio for twenty years, and now I'm scared of a rope bridge. My wife's going to laugh "
     "herself silly when I tell her."),
    # ---- the Canopy Market
    ("lw_tf_market_fruiterer", "Fruiterer Bel Annory", "aetherian", F, "The Canopy Market",
     "Golden pears the size of your head, and they're all coming ripe at once. I've never had so much to sell and so "
     "few people with room in their bags."),
    ("lw_tf_market_ropemaker", "Ropemaker Ivo Strand", "aetherian", M, "The Canopy Market",
     "Every bridge in Loftwood's my rope. I've had to lengthen half of them this year, because the boughs keep "
     "growing apart."),
    ("lw_tf_market_earth_baker", "Amara Okafor", "human", F, "The Canopy Market",
     "I had a bakery in Abuja with a queue round the corner every morning. Here the queue's half Aetherian and they "
     "argue about my bread like it's scripture."),
    # ---- the Bloomwarden Gardens
    ("lw_tf_garden_tender", "Tender Lissa Mar", "aetherian", F, "The Bloomwarden Gardens",
     "Can you smell that? Those flowers hadn't bloomed in Loftwood since before my great-grandmother was born. The Elder-Keeper "
     "cried when the first one opened."),
    ("lw_tf_garden_beekeeper", "Beekeeper Hobb Larch", "aetherian", M, "The Bloomwarden Gardens",
     "My bees have never been happier, and the honey's never been better. The honeywings out in the forest are another "
     "matter. Don't go near the big ones."),
    # ---- the Lift Landing
    ("lw_tf_landing_hauler", "Hauler Nessa Rowe", "aetherian", F, "The Lift Landing",
     "Everything comes up on the lift, the bread, the post, the patients and the visitors. The rope's been lengthened "
     "three times this year, because the ground's getting further away."),
    ("lw_tf_landing_earth_climber", "Tomasz Wierzbicki", "human", M, "The Lift Landing",
     "Back home I climbed in the Tatras. Everybody here takes the lift, and I keep telling them the bark's got "
     "wonderful holds, and they keep looking at me like I'm mad."),
    # ---- the Pruners' Lodge
    ("lw_tf_lodge_sharpener", "Sharpener Dunn Cale", "aetherian", M, "The Pruners' Lodge",
     "Shears are my trade. A blade used to last a season. Now the wood's so hard and grows so fast I'm "
     "sharpening every one of them twice a week."),
    ("lw_tf_lodge_widow", "Merrow Ashby", "aetherian", F, "The Pruners' Lodge",
     "My husband was a Pruner. A bough grew through his hut while he slept, and that's not a figure of speech. Don't "
     "tell me the forest is healing."),
    # ---- the Infirmary
    ("lw_tf_infirm_patient", "Feller Aric Dunmore", "aetherian", M, "The Infirmary",
     "I cut wood for the Felling Camp. The sap took the skin off both my hands, and the camp sent me up here and hired "
     "another man the same day."),
    ("lw_tf_infirm_orderly", "Orderly Juno Pace", "aetherian", F, "The Infirmary",
     "Fetching and carrying for the mender is my job. She talks while she works, about a city called Cork with a river through it. "
     "She says she'll take me there one day."),
    # ---- the Skiff Bough
    ("lw_tf_skiff_rigger", "Rigger Pim Hallow", "aetherian", M, "The Skiff Bough",
     "This is the highest bough in the Sunmother, and the windiest. The skiffs used to tie up a bough lower. That "
     "bough's below the canopy now."),
    ("lw_tf_skiff_watcher", "Sky-Watcher Elowen Grey", "aetherian", F, "The Skiff Bough",
     "From up here you can see the whole Canopy, gold to the edge of every island. It's beautiful, and it's twice "
     "the size it was, and I can't decide which of those I feel."),
]
