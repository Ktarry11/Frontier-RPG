"""Barskog's people: the forest village (27 Dec 2026, when Kyle's sheet of ordinary giants came in: "so we got another sheet of giants to spread throughout the continent"). None of them gives a quest, sells or trains."""
M, F = "male", "female"

PEOPLE = [
    ('bsk_tf_gran', 'Granny Aslaug', 'kharad', F, 'Kveldsro',
     "Come in out of the dark, you'll let it get in. It isn't that there's anything out there. It's just that it's rude to leave the door open on it."),
    ('bsk_tf_wood', 'Randi Dry-Birch', 'kharad', F, 'Kveldsro',
     "You want birch for the light and you want pine for the smell. And you want ash if you're sitting up with somebody, because it doesn't spit."),
    ('bsk_tf_bucket', 'Little Knut', 'kharad', M, 'Kveldsro',
     "I'm not little, that's just my name. I had a very big dad, and when I was born he looked in the cradle and he laughed so hard that he fell off his chair."),
    ('bsk_tf_lamp', 'Lovisa Second-Lamp', 'kharad', F, 'Lamp Lane',
     "I do the even ones, and there's somebody else who does the odd ones. We've never met. We've been leaving each other biscuits for six years."),
    ('bsk_tf_traveler', 'Hallvor Just-Passing', 'kharad', M, "The Stair's Head",
     "I thought that I'd go down and have a look at your place. I got as far as the first step. It's very *low*, isn't it?"),
    ('bsk_tf_carver', 'Ingerid Spoon-Maker', 'kharad', F, 'The Long Trunk',
     "There's enough in this one tree for everybody to have a table, and a bed, and a boat to be buried in. It took nine days to fall asleep. You could hear it."),
    ('bsk_tf_hunter', 'Solvei Quiet-Feet', 'kharad', F, "The Huntsman's Table",
     "You leave him the first cut, and you don't look round. There isn't any more to it than that. He's always been very fair."),
    ('bsk_tf_axe', 'Audun One-Tree', 'kharad', M, 'The Long Trunk',
     "My dad was cutting this one when I was born, and we're about a third of the way along. It's nice to know what you'll be doing on Monday."),
    ('bsk_tf_shovel', 'Halvard Snow-Again', 'kharad', M, 'Kveldsro',
     "That's the path clear. (He looks up. It's started to snow.) Well, it was, and you saw it."),
    ('bsk_tf_skald', 'Eirny Lamp-Song', 'kharad', F, 'Lamp Lane',
     "There's a song that you sing between the lamps. It's just as long as the dark bit is. If you get to the end of it and there isn't a lamp then you turn round."),
    ('bsk_tf_elk', 'Gudbrand Salt-Lick', 'kharad', M, 'The Elk Ford',
     "They come down when it's getting light. You stand very still, and you hold out the salt, and you try not to think about how big they are."),
    ('bsk_tf_birch', 'Ylva White-Bark', 'kharad', F, 'The Birch Rooms',
     "You can write on it. We all come up here and we write down what's bothering us, and we put it back on the tree. It feels a lot better, after."),
    ('bsk_tf_root', 'Isak Mind-the-Hole', 'kharad', M, 'The Root-Hole',
     "The kids all want to have a look down it, so I sit here and I tell them that they can't. Do you want to have a look down it?"),
    ('bsk_tf_small', 'Prudence Ashworth', 'human', F, 'Kveldsro',
     "They've put me a little step by every door. They never said anything about it. One morning there was just a step."),
    ('bsk_tf_still', 'Torunn Hush', 'kharad', F, 'The Stillness',
     "(She puts a finger up to her lips. She points at the trees. There's nothing there that you can see. She nods at you, as if you'd both seen it.) It's lovely today."),
]
#: which picture each of them is, where it matters (world/race_registry.py _KHARAD_VARIANTS, counted from 0)
LOOKS = {'bsk_tf_gran': 24, 'bsk_tf_wood': 28, 'bsk_tf_bucket': 25, 'bsk_tf_lamp': 40, 'bsk_tf_traveler': 42, 'bsk_tf_carver': 47, 'bsk_tf_hunter': 14, 'bsk_tf_axe': 4, 'bsk_tf_shovel': 44, 'bsk_tf_skald': 41, 'bsk_tf_elk': 31, 'bsk_tf_birch': 37, 'bsk_tf_root': 27, 'bsk_tf_still': 45}
