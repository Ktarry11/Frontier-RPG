"""Kargath's people: the Horde's canyon town in the Badlands (8 Dec 2026, claude/badlands_gorge_steppes_brief.md).

The orcs who've held the canyon for years, a few trolls and goblins who came with the supply wyverns, and the Earthborn
of the Wash Camp, who walked in out of the American Southwest when it landed on top of the Badlands. None of them gives
a quest, sells or trains. The Earthborn carry "_earth" in the id.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the North Gate
    ("kg_tf_orc_lookout", "Grunt Durza", "orc", F, "The North Gate",
     "From the tower you can see the dig. Some nights there's a light down there that isn't a trogg fire, and it moves in straight lines."),
    ("kg_tf_goblin_hauler", "Fizzwick", "goblin", M, "The North Gate",
     "Water's two coppers a skin at this gate. I haul it up from the spring every morning, and everybody who leaves buys some. The smart ones buy two."),
    # ---- the Warlord's Ledge
    ("kg_tf_orc_veteran", "Old Grokk", "orc", M, "The Warlord's Ledge",
     "When the Warlord was still a pup, we fought the Dark Irons out of this canyon. Back then the enemy came from one direction, and you knew what it was."),
    ("kg_tf_orc_recruit", "Grunt Lusha", "orc", F, "The Warlord's Ledge",
     "They sent me out from Orgrimmar a month ago. I thought the Badlands would be quiet, but there are statues out there that move when you don't look at them."),
    ("kg_tf_troll_drummer", "Zan'jo", "troll", M, "The Warlord's Ledge",
     "Da drum is for when da scouts come home, mon. Lately I been beatin' it less than I'd like."),
    # ---- the Canyon Market
    ("kg_tf_orc_cook", "Mother Hagra", "orc", F, "The Canyon Market",
     "Shagra runs the inn, but I run the fire behind it. If you've eaten anything in Kargath that didn't taste of sand, you've eaten my cooking."),
    ("kg_tf_goblin_peddler", "Nixxa Sparkbolt", "goblin", F, "The Canyon Market",
     "The Earthborn want coffee and the orcs want grog, and I've figured out how to sell both of them the same thing. Don't tell either of them."),
    ("kg_tf_earth_trucker", "Ray Lucero", "human", M, "The Canyon Market",
     "Twenty years I drove a big rig on Route 191. Now I push a handcart from the spring to the market, and the orcs call me 'the cart man' like it's a rank."),
    ("kg_tf_orc_peon", "Peon Gurk", "orc", M, "The Canyon Market",
     "Every morning I sweep the sand off the market, and every afternoon the wind brings it back. I don't mind, because it's honest work."),
    # ---- the Wyvern Ledge
    ("kg_tf_orc_handler", "Handler Vosh", "orc", M, "The Wyvern Ledge",
     "One of the wyverns won't eat since she flew over the statue field. She just sits on the ledge and watches the south."),
    # ---- the Wash Camp
    ("kg_tf_earth_grandpa", "Walt Begay-Tate", "human", M, "The Wash Camp",
     "Nora's my daughter, and she runs the post now. I just sit in the shade and tell the orcs which clouds are going to rain, and I'm right more often than their shaman."),
    ("kg_tf_earth_kid", "Danny Ayer", "human", M, "The Wash Camp",
     "My mom says the rocks here are from two different places at once. I found a fossil shell in one, and the orc kids think it's a curse."),
    ("kg_tf_earth_ranger", "Marisol Vega", "human", F, "The Wash Camp",
     "Canyonlands was my park, and I was a ranger there for nine years. I still wear the hat, and I still tell people to stay on the trail, only now the trail has ogres on it."),
    ("kg_tf_earth_hiker", "Josh Pruitt", "human", M, "The Wash Camp",
     "It happened three days into a backpacking trip. I've been out here three years now, and I'm finally starting to get my water rationing right."),
    # ---- the Pens
    ("kg_tf_orc_kodo_boy", "Rhuk's boy Tagar", "orc", M, "The Pens",
     "Father says I'll run the pens one day. Today I just shovel what the kodos leave behind, which is a lot."),
    ("kg_tf_earth_wrangler", "Betty Sandoval", "human", F, "The Pens",
     "I grew up on a cattle ranch outside Kanab, so a kodo's just a big cow with opinions. Rhuk lets me help, and he says I've got the touch."),
    # ---- the East Gate
    ("kg_tf_orc_gate_grunt", "Grunt Thokk", "orc", M, "The East Gate",
     "The south road goes past the dragon bones. Some of the scouts say the bones are standing up a little straighter every week."),
    ("kg_tf_troll_trader", "Ru'zala", "troll", F, "The East Gate",
     "Da Earthborn and da orcs both trade with me, mon. One pays in coins and one pays in stories, and I like both."),
]
