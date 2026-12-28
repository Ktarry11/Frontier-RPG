"""Stenmel's people: Meitilby, down in the quarry, and whoever's out on the sand (27 Dec 2026). None of them gives a quest, sells or trains."""
M, F = "male", "female"

PEOPLE = [
    ('stm_tf_baker', 'Asgrid Holds-the-Other-End', 'kharad', F, 'Meitilby',
     "I do Thursdays. I don't know what you mean, I'm only saying that I'm a bit tired on a Friday."),
    ('stm_tf_mason', 'Grettir Long-Mallet', 'kharad', M, 'Meitilby',
     "You start at the top. If you start at the feet, then you'll have him all finished, and he's got a head like a pea."),
    ('stm_tf_polisher', 'Ulfrun Fine-Grit', 'kharad', F, 'Meitilby',
     "I do elbows. I've done elbows for eighteen years. There's a woman in the next yard who does knees, and I couldn't."),
    ('stm_tf_carter', 'Kolfinn Slow-Rollers', 'kharad', M, 'Meitilby',
     "That one's going to Skarhavn. It'll be there by the spring after next. He's only just died, so he's in no hurry."),
    ('stm_tf_mother', 'Hallveig Counts-Noses', 'kharad', F, 'Meitilby',
     "There's four of mine, and I've got them drawn on the back of the door. I do them again every birthday. It's a good door."),
    ('stm_tf_clerk', 'Aslaug Checks-the-Spelling', 'kharad', F, 'Meitilby',
     "You only get the one go at it. There's a very brave man out there who's going to be 'Haralb' until he falls over."),
    ('stm_tf_vet', 'Ozur Forty-Eggs', 'kharad', M, 'Meitilby',
     "Third on the left, that's me. I ate forty eggs. It was a slow year."),
    ('stm_tf_gran', 'Old Yrr', 'kharad', F, 'Meitilby',
     "They want to do me. I said, 'You leave me be, I'll go on the wall with my sister.' She was good at nothing as well."),
    ('stm_tf_goblin', 'Razzle Snipwick', 'goblin', F, 'Meitilby',
     "I do souvenir statues! You get your own face, and you get it in an hour, and it's the size of an egg cup. They hate it. They've all bought one."),
    ('stm_tf_tauren', 'Hakan Quiet-Hoof', 'tauren', M, 'Meitilby',
     "Nobody told me to take off my shoes when I came in at the gate, and I did it. The old man with the hat saw it, and he's brought me soup every night since."),
    ('stm_tf_lamp', 'Thora Lamp-in-the-Dust', 'kharad', F, 'Meitilby',
     "If I hold it low you'll see all of the marks. Everybody looks better with the light coming up from underneath. It's a trade secret."),
    ('stm_tf_guard', 'Ragna West-Gate', 'kharad', F, 'The Avenue of Names',
     "I stop the rain coming in. I know that it doesn't. But I stand here, and it stops there, and you can't tell me that it's a coincidence."),
    ('stm_tf_widower', 'Hauk Leaves-a-Flower', 'kharad', M, 'The Avenue of Names',
     "Sixth on the right. She got a wolf off a child with a frying pan. They've put the frying pan in. It's very like."),
    ('stm_tf_lad', 'Bjarki Reads-Slowly', 'kharad', M, 'The Reading Wall',
     "I'm doing the short ones. 'Odd, who was.' I like him. I do him twice."),
    ('stm_tf_knitter', 'Oddrun Sits-on-the-Hand', 'kharad', F, 'The Cupped Hand',
     "It's the only place where there's anything green to look at. I bring my knitting. She doesn't mind if you sit on her thumb."),
    ('stm_tf_sledge', 'Vemund Long-Tow', 'kharad', M, 'The Quarry Steps',
     "It's eleven tons, is that one. You want to breathe *out* when you lift, and you want to make sure that there's somebody else on the other rope."),
]
#: which picture each of them is, where it matters (world/race_registry.py _KHARAD_VARIANTS, counted from 0)
LOOKS = {'stm_tf_baker': 26, 'stm_tf_mason': 16, 'stm_tf_polisher': 17, 'stm_tf_carter': 35, 'stm_tf_mother': 28, 'stm_tf_clerk': 37, 'stm_tf_vet': 7, 'stm_tf_gran': 24, 'stm_tf_lamp': 40, 'stm_tf_guard': 10, 'stm_tf_widower': 42, 'stm_tf_lad': 25, 'stm_tf_knitter': 38, 'stm_tf_sledge': 44}
