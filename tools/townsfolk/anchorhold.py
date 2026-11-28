"""Anchorhold's people: the Shattered Reaches' refugee camp round Fort Tamsin (28 Nov 2026).

Kyle: "ensure ALL towns are actually populated", and of the camp, "it still is a refuge camp in a broken zone". Most of
the camp is Aetherian, the people of the fallen islands (Lowmere, Veyl, the farms on the little islands that went
first) and the rescue crews; the rest are Earthborn volunteers and the Earthborn the crews brought out with everyone
else. None of them gives a quest or sells anything. Nobody up here knows what the change was. They talk about the
Breaking the way people talk about weather that won't stop.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the Breach
    ("ah_tf_breach_rampwatch", "Rampwatch Elsin Corr", "aetherian", F, "The Breach",
     "Every family that comes up this ramp gets a number and a blanket. The numbers go in the book, and the blankets "
     "ran out on Thursday."),
    ("ah_tf_breach_porter", "Haul-Hand Dorran Pike", "aetherian", M, "The Breach",
     "My job is carrying what people saved up the ramp for them. You'd be surprised what they save. Last week it was a "
     "clock, a goat and a door."),
    # ---- the Rows
    ("ah_tf_rows_mother", "Tilda Varn", "aetherian", F, "The Rows",
     "We had a house on Hollin's Rock with a blue door and a fig tree. Now we've got a tent in the third row, and the "
     "children think it's an adventure, so I let them."),
    ("ah_tf_rows_boy", "Little Fen Varn", "aetherian", M, "The Rows",
     "The big man with the gloves taught me to catch a ball. He says I'm a natural keeper. I don't know what a keeper "
     "is, but I'm the best one in the third row."),
    ("ah_tf_rows_old_farmer", "Old Hesk Morrow", "aetherian", M, "The Rows",
     "Sixty years I farmed the little island east of Lowmere. It went in the night, quiet as you like. My bees were on "
     "it, and I keep listening for them."),
    ("ah_tf_rows_weaver", "Prisca Allwen", "aetherian", F, "The Rows",
     "Everybody here carried out one thing that mattered. Mine was my loom, which was a stupid thing to carry, and "
     "it's kept half this row in blankets since."),
    ("ah_tf_rows_earth_teacher", "Marguerite Diallo", "human", F, "The Rows",
     "I taught primary school in Lyon, and now I teach it in a tent. The children here learn their letters in two "
     "alphabets, and they correct my Aetherian every morning."),
    ("ah_tf_rows_earth_cook", "Ruben Castellanos", "human", M, "The Rows",
     "They call me the soup man. In Seville I had a tapas bar with eleven tables, and here I've got one pot and four "
     "hundred bowls. The pot's winning."),
    ("ah_tf_rows_twins", "Asa and Bryn Lowe", "aetherian", M, "The Rows",
     "We're twins, and we lived on Veyl, and our mother's still up there on the chains with the anchor-keepers. She "
     "says she'll come down when the island does, and that's not funny."),
    # ---- the Rescue Post
    ("ah_tf_rescue_stretcher", "Stretcher-Bearer Holt Grey", "aetherian", M, "The Rescue Post",
     "Two of us to a stretcher, four to a cliff. I've carried more people up out of the cracks this month than I'd met "
     "in my whole life before it."),
    ("ah_tf_rescue_earth_nurse", "Siobhan Keane", "human", F, "The Rescue Post",
     "Corra and I worked in different hospitals in different countries and we run this place like we've known each "
     "other for years. Pass me that roll of linen, would you?"),
    ("ah_tf_rescue_patient", "Wynn Halloway", "aetherian", M, "The Rescue Post",
     "Broke both legs when our street dropped six feet in a night. The medics say I'll walk by midsummer, and the "
     "big Earthborn keeps promising to race me."),
    # ---- the Lamplit Hall
    ("ah_tf_hall_cardplayers", "Gideon Marsh", "aetherian", M, "The Lamplit Hall",
     "The garrison left their card tables behind when they marched out. We've been playing for their abandoned boots "
     "ever since, and I'm up three pairs."),
    ("ah_tf_hall_singer", "Elowen Brisk", "aetherian", F, "The Lamplit Hall",
     "I sing in the hall of an evening, the old island songs, so the children from Lowmere hear the ones their "
     "grandmothers knew. Some of them have started singing them back."),
    ("ah_tf_hall_earth_dj", "Kwame Asante", "human", M, "The Lamplit Hall",
     "I was a wedding DJ in Accra. Up here I've got no speakers and no power, so I taught the hall to clap a beat. It "
     "works better than you'd think."),
    # ---- Fort Tamsin
    ("ah_tf_fort_clerk", "Tally-Clerk Annis Rowe", "aetherian", F, "Fort Tamsin",
     "I keep the warden's lists: who came in, who's missing, who's been found. The missing list is longer than the "
     "others, and I write every name in it twice, in case one copy goes."),
    ("ah_tf_fort_crewlead", "Crew-Lead Saul Brannock", "aetherian", M, "Fort Tamsin",
     "Six crews out at dawn, six crews back at dusk, and the warden counts us in at the gate. She hasn't had to stop "
     "counting short yet, and I'd like to keep it that way."),
    ("ah_tf_fort_earth_volunteer", "Hana Okafor", "human", F, "Fort Tamsin",
     "Everybody assumes the Earthborn are the ones who need rescuing. I was a rope-access tech on oil rigs, so now I'm "
     "the one who goes down the cliff on the end of the rope."),
    # ---- the Muster Yard
    ("ah_tf_yard_recruit", "Recruit Dannel Ash", "aetherian", M, "The Muster Yard",
     "Sergeant Fenwick says I hold a spear like a man holding a fish. I've never held a fish, so I can't say if he's "
     "right, but he probably is."),
    ("ah_tf_yard_earth_recruit", "Kenji Morimoto", "human", M, "The Muster Yard",
     "Back in Osaka I taught kendo to office workers on Tuesday nights. The sergeant found that out in about four "
     "minutes, and now I teach his recruits on Tuesdays too."),
    # ---- the Salvage Shelf
    ("ah_tf_shelf_sorter", "Sorter Willa Crane", "aetherian", F, "The Salvage Shelf",
     "Anything with a name on it goes in the left pile for the families. Anything without goes right, to be sold. "
     "There's a third pile I don't talk about, for what came back burnt."),
    ("ah_tf_shelf_tinker", "Tinker Abel Morrow", "aetherian", M, "The Salvage Shelf",
     "Half the crystal that comes off the fallen islands is cracked straight through, as though something bit it. "
     "Dex says not to say that out loud, so I'm only saying it to you."),
    ("ah_tf_shelf_earth_scrapper", "Bogdan Novak", "human", M, "The Salvage Shelf",
     "Dex and I could run a scrapyard anywhere. This one just happens to be bolted onto a rock that might fall off the "
     "sky. Hand me that crowbar, would you?"),
    # ---- the Skiff Perch
    ("ah_tf_perch_rigger", "Rigger Sela Vance", "aetherian", F, "The Skiff Perch",
     "I rig the skiffs, and the warden's my aunt, and no, that doesn't get you a cheaper fare. Nobody's had a cheap "
     "fare since the storms started."),
    ("ah_tf_perch_watcher", "Old Corwin Dale", "aetherian", M, "The Skiff Perch",
     "I sit up here and watch for the skiffs coming in. My daughter keeps the anchor on the Tether, so I watch for her "
     "too, though she never comes."),
]
