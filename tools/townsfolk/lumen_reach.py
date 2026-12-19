"""Lumen Reach's people: the White Expanse's town, where the scholar houses bring the Earthborn they find (28 Nov 2026).

Kyle: "ensure ALL towns are actually populated", and of the sky natives, "These people have lived here 1000s of years".
About half the town is Aetherian (the houses' scholars and servants, the cadets, the families who've always lived on the
wellstone) and about half Earthborn, the people the terraces gave up over the last three years. None of them gives a
quest or sells anything. Nobody up here knows what the change was, and nobody hints at the wellstone failing except the
way people talk about water.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the Reach Gate
    ("lr_tf_gate_lamplighter", "Lamplighter Edda Fenn", "aetherian", F, "The Reach Gate",
     "Twelve lamps down the gangway, lit at dusk, the way my mother lit them. The Earthborn children follow me down "
     "the line, so I've started letting them light the last one."),
    ("lr_tf_gate_porter", "Porter Alric Sand", "aetherian", M, "The Reach Gate",
     "Every Earthborn the scholars bring in comes up this gangway with nothing, and I carry the nothing up for them. It's "
     "lighter work than it sounds, and heavier than it looks."),
    ("lr_tf_gate_newcomer_earth", "Grace Mwangi", "human", F, "The Reach Gate",
     "One minute it was a maths class in Nairobi, and the next it was a stone terrace with the sky underneath me. They "
     "tell me I've been here eleven days. I keep counting them to be sure."),
    # ---- the Wellhouse Green
    ("lr_tf_green_elder", "Old Merrit Lowe", "aetherian", M, "The Wellhouse Green",
     "Sixty years I've sat on this bench of an afternoon and listened to the wellstone hum. It used to be a deeper "
     "note. Nobody believes an old man's ears, so I just sit."),
    ("lr_tf_green_mother", "Wren Callow", "aetherian", F, "The Wellhouse Green",
     "My boy wants to be a cadet and my girl wants to be Earthborn, which isn't a thing you can want. I told her so, and "
     "she's been speaking to me in their words all week."),
    ("lr_tf_green_girl", "Little Pip Callow", "aetherian", F, "The Wellhouse Green",
     "Mister Pedro gave me a sweet tea and said it was from Recife. I asked where Recife is and he laughed and said it "
     "was a long way down."),
    ("lr_tf_green_painter_earth", "Jun Watanabe", "human", M, "The Wellhouse Green",
     "Packaging design in Osaka, that was my living. Now I paint the wellhouse every morning from the same bench, and "
     "the light's never the same twice, which is more than I could say for cereal boxes."),
    # ---- the House of Open Hands
    ("lr_tf_open_hands_scribe", "Scribe Hollin Reeve", "aetherian", M, "The House of Open Hands",
     "Tutor Calla's lessons for the Earthborn get copied out by me, and so do the ones they give her back. The second "
     "pile's growing faster, and nobody tells the Lens."),
    ("lr_tf_open_hands_student_earth", "Farida Haidari", "human", F, "The House of Open Hands",
     "Twenty years a pharmacist in Herat, and here I'm learning to read again like a child, from a woman with blue skin "
     "and endless patience. My letters are getting better, and she says my accent is charming."),
    ("lr_tf_open_hands_gardener", "Gardener Bryn Ostley", "aetherian", F, "The House of Open Hands",
     "The Earthborn plant whatever they've got in their pockets, and the house lets them. Half of it never comes up, and "
     "the other half we've never seen before."),
    # ---- the House of the Quiet Lens
    ("lr_tf_quiet_lens_clerk", "Clerk Dorian Pell", "aetherian", M, "The House of the Quiet Lens",
     "Every Earthborn is entered in the Lens's register within a day of arrival: height, hands, language and temper. I "
     "do the hands, mostly. They're all quite similar, really."),
    ("lr_tf_quiet_lens_subject_earth", "Henning Aasen", "human", M, "The House of the Quiet Lens",
     "They pay me in bread to sit very still while a man measures my ears. I was an accountant in Bergen, so honestly, "
     "it's the most interesting job I've ever had."),
    ("lr_tf_quiet_lens_apprentice", "Apprentice Sera Lindqvane", "aetherian", F, "The House of the Quiet Lens",
     "The Lens-Keeper says a good observer never interferes. I gave one of the Earthborn my scarf yesterday, and I don't "
     "think I'll write that one down."),
    # ---- the Earthborn Lodge
    ("lr_tf_lodge_keeper_earth", "Ruth Abernethy", "human", F, "The Earthborn Lodge",
     "Thirty-one years teaching primary school in Dundee, so a bunkhouse full of frightened adults holds no terrors for "
     "me. Shoes off at the door, and nobody cries after the lamps go down."),
    ("lr_tf_lodge_cook_earth", "Mateo Ruiz", "human", M, "The Earthborn Lodge",
     "Back in Guadalajara it was a food truck, and up here it's two years of trying to make a decent tortilla out of "
     "sky-wheat. I'm close now, really close."),
    ("lr_tf_lodge_fixer_earth", "Dmitri Volkov", "human", M, "The Earthborn Lodge",
     "Lifts in Saint Petersburg, that was my trade. Here it's the lodge's door, which the Aetherians made beautifully "
     "and hung upside down. They hadn't noticed, apparently, for two hundred years."),
    ("lr_tf_lodge_letter_earth", "Amira Khalil", "human", F, "The Earthborn Lodge",
     "Every week there's a letter home from me in the box by the inn's fire. Nobody's ever written back, and I keep "
     "writing anyway, because if I stopped, that would mean something."),
    # ---- the Market Row
    ("lr_tf_market_baker", "Baker Tamsin Rook", "aetherian", F, "The Market Row",
     "Brightfurrow wheat makes the best bread on the north islands, and I'll fight anyone in the Reach who says "
     "different. Bede's harvest is small this year, so get your loaf early."),
    ("lr_tf_market_haggler_earth", "Kwame Owusu", "human", M, "The Market Row",
     "Phones in Kumasi, that's what I sold, and these people had never haggled in their lives. I could have made a "
     "fortune if there were anything worth buying, and if I hadn't taught them the trick last month."),
    ("lr_tf_market_smith_apprentice", "Fenwick Ambrel", "aetherian", M, "The Market Row",
     "My aunt Jory runs the crystal forge, and I run the bellows, which means I run the forge. Don't tell her I said "
     "that, she'll make me sweep."),
    # ---- the Cadet Yard
    ("lr_tf_yard_cadet_a", "Cadet Bram Holloway", "aetherian", M, "The Cadet Yard",
     "The drillmaster says I drop my left shoulder. The Earthborn girl I spar with says it too, only louder and in a "
     "word I'm not allowed to repeat."),
    ("lr_tf_yard_cadet_earth", "Sofia Marchetti", "human", F, "The Cadet Yard",
     "I fenced for my university in Bologna, and the drillmaster thinks that's adorable. She stopped thinking it the "
     "first time I touched her on the wrist."),
    ("lr_tf_yard_cadet_b", "Cadet Linnet Vale", "aetherian", F, "The Cadet Yard",
     "My family's sent a cadet to the Reach's yard every generation for five hundred years. I'm the first one who's "
     "trained beside people from another world, and I don't think I'd swap."),
    # ---- the Lantern Inn
    ("lr_tf_inn_regular", "Gaffer Hob Merriweather", "aetherian", M, "The Lantern Inn",
     "The Lantern's cider is the only thing in the Reach older than me. I tell the Earthborn stories, and they tell me "
     "ones back, and we both pretend to believe each other."),
    ("lr_tf_inn_musician_earth", "Liam Doherty", "human", M, "The Lantern Inn",
     "Twenty years of Thursdays playing fiddle in a pub in Galway. They've built me a fiddle out of sky-wood, and it's "
     "out of tune in ways I can't describe, but it's a fiddle."),
    # ---- the Terraces
    ("lr_tf_terraces_widow", "Mistress Ada Quill", "aetherian", F, "The Terraces",
     "My husband built half the cottages on this row, and I keep the window boxes on all of them. The Earthborn next "
     "door brings me tea that tastes of nothing I know, and I drink every drop."),
    ("lr_tf_terraces_husband_earth", "Tomas Ferreira", "human", M, "The Terraces",
     "My wife Beatriz and I woke up a week apart, on two different terraces. The scholars brought us both here, and "
     "that's the only miracle I need for one lifetime."),
]
