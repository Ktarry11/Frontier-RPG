"""Thorium Point's people: the Thorium Brotherhood's town on the Searing Gorge's rim (8 Dec 2026,
claude/badlands_gorge_steppes_brief.md).

Dark Iron dwarves who walked out of the Cauldron with Thane Coalbeard, the Icelandic drilling crew who came through with
the rift, a few slaves who got out of the pits, and the Horde's wind riders. None of them gives a quest, sells or
trains. The Earthborn carry "_earth" in the id.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the North Gate
    ("tp_tf_dwarf_carter", "Hodric Soothcart", "dwarf", M, "The North Gate",
     "Every cart up from the Cauldron gets searched at this gate, mine included. The Thane doesn't trust anything that comes up out of there, and she's right not to."),
    ("tp_tf_earth_hiker", "Katla Sveinsdottir", "human", F, "The North Gate",
     "Back home I led hikes up to the craters at Myvatn. Here the craters come to you, mostly at night, so I've stopped leading hikes."),
    # ---- the Forge Terrace
    ("tp_tf_dwarf_apprentice", "Apprentice Gorrik Ashbellow", "dwarf", M, "The Forge Terrace",
     "Forgemaster Blackanvil says my folds are uneven. They're more even than they were last week, and he hasn't thrown one back at me since Tuesday."),
    ("tp_tf_dwarf_old_smith", "Old Mother Tharga", "dwarf", F, "The Forge Terrace",
     "Two hundred years at the Firelord's anvils, and the first thing I ever made for myself was a teapot. Ugly, but it's mine."),
    ("tp_tf_dwarf_bellows", "Durgin Puffcheek", "dwarf", M, "The Forge Terrace",
     "Somebody has to work the bellows, and they say I've got the lungs for it. Mostly I've got the arms, and they ache."),
    # ---- the Drill Camp
    ("tp_tf_earth_welder", "Ragnar Hauksson", "human", M, "The Drill Camp",
     "Thorium welds beautifully once you learn the trick. The dwarves taught me the trick, and I taught them the coffee. It was a fair trade."),
    ("tp_tf_earth_cook", "Halla Gudmundsdottir", "human", F, "The Drill Camp",
     "My lamb stew feeds the whole crew and half the Brotherhood. Nobody up here had heard of lamb, so I've been making it with ram, and nobody's complained."),
    ("tp_tf_earth_student", "Siggi Jonsson", "human", M, "The Drill Camp",
     "Two weeks into my first field season, the world changed. My thesis was meant to be about a single vent, and now it's about all of them."),
    # ---- the Market Ledge
    ("tp_tf_dwarf_brewer", "Brewer Holga Kettlecrown", "dwarf", F, "The Market Ledge",
     "The Icelanders brought a black liquor that tastes of caraway and regret. I've been trying to brew it for a month, and I'm getting closer."),
    ("tp_tf_goblin_trader", "Snivvel Coppergrin", "goblin", M, "The Market Ledge",
     "Thorium's the best metal on two worlds, and the Brotherhood will only sell it to friends. So I've been very, very friendly."),
    ("tp_tf_dwarf_child", "Little Nessa", "dwarf", F, "The Market Ledge",
     "Bram says the Seam goes all the way down to the Firelord's toes. Auntie Hagra says it doesn't, but she doesn't look at it much."),
    # ---- the Overlook
    ("tp_tf_orc_rider", "Rider Hrasza", "orc", F, "The Overlook",
     "My wyvern won't land anywhere near the steam, so we come in high and drop fast. It's the only ledge between Kargath and the Steppes, and we need it."),
    ("tp_tf_dwarf_watcher", "Watcher Dolm Cinderbrow", "dwarf", M, "The Overlook",
     "Night watch on the Seam is quiet till it isn't. Last week a whole shelf fell into it, and the glow came up the cliff like dawn."),
    # ---- the Quartermaster's Yard
    ("tp_tf_dwarf_freed", "Freed Kerra", "dwarf", F, "The Quartermaster's Yard",
     "Three years in the slave pits, and the Brotherhood bought me out with a sack of thorium. Now I count it for them, and every bar reminds me."),
    ("tp_tf_human_freed", "Jory Coalsack", "human", M, "The Quartermaster's Yard",
     "They took me off a caravan in the Badlands. Now I sweep this yard, and every evening I go and look at the gate, just because I can walk through it."),
    # ---- the Cauldron Gate
    ("tp_tf_dwarf_gate_smith", "Gate-Smith Barrok", "dwarf", M, "The Cauldron Gate",
     "This gate's been rebuilt three times since spring. The loyalists keep testing it, and I keep making it thicker."),
    ("tp_tf_earth_seismologist", "Dr. Freyja Arnadottir", "human", F, "The Cauldron Gate",
     "My seismometers are bolted to the gatehouse floor, because it's the closest stone to the Cauldron that nobody's shooting at."),
]
