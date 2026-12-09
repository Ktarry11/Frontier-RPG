"""Flame Crest's people: the Horde's ridge fortress in the Burning Steppes (8 Dec 2026,
claude/badlands_gorge_steppes_brief.md).

The orcs who've held the ridge for years, a few trolls and goblins who came up with the supply wyverns, and the Nine
Banners' herders who ride up from the grass to trade. None of them gives a quest, sells or trains. The Earthborn carry
"_earth" in the id.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the North Gate
    ("fc_tf_orc_lookout", "Grunt Durgha", "orc", F, "The North Gate",
     "From the gate you can see the whole east half, gold to the edge. Some mornings the smoke rolls in and you can't see past the wall."),
    ("fc_tf_goblin_hauler", "Spazzle", "goblin", M, "The North Gate",
     "Wet rags, two coppers each. You'll want one over your face when the wind turns, and it always turns."),
    # ---- the War Hall
    ("fc_tf_orc_veteran", "Old Durotan's-Axe", "orc", M, "The War Hall",
     "They call me that because I carried his axe once, for an afternoon. I've dined out on it for twenty years, and I'm not stopping now."),
    ("fc_tf_orc_recruit", "Grunt Sasha", "orc", F, "The War Hall",
     "Orgrimmar sent me here to fight Blackrock orcs. Nobody told me the grass would be on fire, or that I'd learn to ride a horse."),
    ("fc_tf_troll_drummer", "Zul'tha", "troll", F, "The War Hall",
     "Da drum is for when da riders come up da road, mon. Da herders like it. Dey say it sounds like home."),
    # ---- the Ridge Market
    ("fc_tf_orc_cook", "Mother Gruk", "orc", F, "The Ridge Market",
     "The herders brought a cheese that you dry on the roof until it's hard as a stone. I've started making it myself, and the grunts break their teeth on it happily."),
    ("fc_tf_goblin_peddler", "Fizzy Bolttwist", "goblin", F, "The Ridge Market",
     "The herders pay in felt and the orcs pay in gold, and I'm the only one who knows the exchange rate. It's a good rate, for me."),
    ("fc_tf_earth_singer", "Oyunaa", "human", F, "The Ridge Market",
     "I sing in the old style, two notes at once from one throat. The orcs stopped laughing the first time they heard it, and now they ask for it at night."),
    ("fc_tf_orc_peon", "Peon Drok", "orc", M, "The Ridge Market",
     "I sweep the ash off the market every morning. On a windy day I sweep it again at noon, and again at dusk."),
    # ---- the Wyvern Ledge
    ("fc_tf_orc_handler", "Handler Gresh", "orc", M, "The Wyvern Ledge",
     "One of the wyverns came back from the mountain with a scorched wing. Black dragonfire doesn't heal right, and she knows it."),
    # ---- the Herders' Yard
    ("fc_tf_earth_grandmother", "Grandmother Tsetseg", "human", F, "The Herders' Yard",
     "I've moved camp sixty times in my life, and the sixty-first was the strangest. The grass is the same, the sky is the same, and the dragons are new."),
    ("fc_tf_earth_boy", "Erlan", "human", M, "The Herders' Yard",
     "I'm going to be an eagle hunter like Aigerim. She says I've got to be patient first, and patient is the hardest part."),
    ("fc_tf_earth_horseman", "Batbayar", "human", M, "The Herders' Yard",
     "The orcs ride wolves and we ride horses, and every evening one of them asks to try. Most of them stay on for nearly a minute."),
    # ---- the Lookout
    ("fc_tf_orc_watcher", "Watcher Kesh", "orc", F, "The Lookout",
     "The dragons fly at dusk. You learn to count them, and you learn to stop counting when the number gets too high."),
    ("fc_tf_troll_mystic", "Ven'jin", "troll", M, "The Lookout",
     "Da fire on da grass talks, mon, if you listen. Most nights it just says it be hungry."),
    # ---- the South Gate
    ("fc_tf_orc_gate_grunt", "Grunt Hurok", "orc", M, "The South Gate",
     "The road south goes down to the burn line. Past it the ground is black and it crunches when you walk on it."),
    ("fc_tf_earth_rider", "Nomin", "human", F, "The South Gate",
     "I ride messages for Baatar between here and the main camp. If the fire moves, I ride around it, and if the dragons come, I ride faster."),
]
