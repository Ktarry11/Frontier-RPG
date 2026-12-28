"""Kvernfoss's people: the mill town, where it's too loud to hear yourself (27 Dec 2026, when Kyle's sheet of ordinary giants came in: "so we got another sheet of giants to spread throughout the continent"). None of them gives a quest, sells or trains."""
M, F = "male", "female"

PEOPLE = [
    ('kvf_tf_wash', 'Ragnheid Peg-Mouth', 'kharad', F, 'The Drying Green',
     "(She's got four pegs in her mouth. She waves at you, and she points at the washing, and she points at the sky, and she makes a face.) It's going to rain."),
    ('kvf_tf_flour', 'Bard All-White', 'kharad', M, 'The White Bank',
     "I had black hair when I started here. I was fourteen, and by dinner time it was like this, and I've never got it out."),
    ('kvf_tf_shovel', 'Hergeir Spade-First', 'kharad', M, 'The White Bank',
     "I shift it off the path in the morning, and it's back by the night. You've got to be a patient sort of a man. I've broken nine shovels."),
    ('kvf_tf_noble', 'Torhild Good-Cloak', 'kharad', F, 'Kvernfoss',
     "WHAT'S THAT YOU SAY? I SAID, IT'S A VERY PRETTY TOWN! (She pats you on the head. You feel it in your knees.)"),
    ('kvf_tf_gran', 'Old Yngva', 'kharad', F, 'The Millpond',
     "I'm the only one here who sleeps well. I've been deaf since the summer that they put the second wheel in, and I can't recommend it enough."),
    ('kvf_tf_ferry', 'Asgeir Pole-Steady', 'kharad', M, 'The Water Meadows',
     "I'll take you over for nothing if you'll sit in the middle. I lost a man off the end once. He'd only leaned out to look at a duck."),
    ('kvf_tf_baker', 'Magnhild First-Loaf', 'kharad', F, 'Kvernfoss',
     "(She breaks a loaf in half, and she holds it up, so that you can see the steam come off it. She looks very proud. She gives you the bigger half.) You don't need words for that, do you?"),
    ('kvf_tf_smith', 'Orri Tooth-Filer', 'kharad', M, "The Ninth Mill's Yard",
     "Every tooth on that wheel's been cut by hand. There are four hundred and six, and they've all got to agree with each other."),
    ('kvf_tf_couple', 'Eldar Red-Ears', 'kharad', M, 'Courting Rock',
     "(He sees you coming, and he hides a bunch of flowers behind his back, and he goes red right down to his collar.) Don't you go telling anybody that I'm here."),
    ('kvf_tf_trout', 'Vigga Cold-Ankles', 'kharad', F, 'The Trout Stair',
     "They come up it one step at a time, and so do I. We're neither of us getting any younger."),
    ('kvf_tf_scarf', 'Osvifr Many-Scarves', 'kharad', M, 'The Drying Green',
     "They're all mine. That one's for good morning, and that one's for go away, and that one's for my wife."),
    ('kvf_tf_weaver', 'Hallbera Loud-Loom', 'kharad', F, 'The Millpond',
     "It's the one trade where you can sing at your work and nobody'll ask you to stop."),
    ('kvf_tf_bucket', 'Snaebjorn Leaky', 'kharad', M, 'The Headrace',
     "Somebody's got to skim the leaves off, or it'll choke the First. It isn't what you'd call important, until the day that you don't do it."),
    ('kvf_tf_cat', 'Mother Tuva', 'kharad', F, 'The Water Meadows',
     "It's quieter down here. You can nearly hear yourself, if you're careful about it, and then you wish that you couldn't."),
    ('kvf_tf_bold', 'Ragnvald Barrel-Rider', 'kharad', M, 'The Last Fall',
     "My cousin went over in a barrel for a bet. We don't know if he won it. He took the money with him."),
]
#: which picture each of them is, where it matters (world/race_registry.py _KHARAD_VARIANTS, counted from 0)
LOOKS = {'kvf_tf_wash': 38, 'kvf_tf_flour': 25, 'kvf_tf_shovel': 44, 'kvf_tf_noble': 41, 'kvf_tf_gran': 24, 'kvf_tf_ferry': 35, 'kvf_tf_baker': 26, 'kvf_tf_smith': 16, 'kvf_tf_couple': 25, 'kvf_tf_trout': 34, 'kvf_tf_scarf': 27, 'kvf_tf_weaver': 38, 'kvf_tf_bucket': 35, 'kvf_tf_cat': 24, 'kvf_tf_bold': 12}
