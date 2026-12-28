"""Vidmark's people: the town that keeps in the shade (27 Dec 2026, when Kyle's sheet of ordinary giants came in: "so we got another sheet of giants to spread throughout the continent"). None of them gives a quest, sells or trains."""
M, F = "male", "female"

PEOPLE = [
    ('vdm_tf_wife', 'Ingrid Early-Shadow', 'kharad', F, 'Langskygge',
     "You get used to it. You go to bed on the one side of the road, and you wake up and it's time to hitch up the house."),
    ('vdm_tf_ram', 'Thrand Two-Lambs', 'kharad', M, 'The Bright Side',
     "I've never minded the sun, it's only the other people who mind it. I've got this pair for company. That one's called Nuisance, and so's that one."),
    ('vdm_tf_bucket', 'Eskil Slops-a-Bit', 'kharad', M, 'Langskygge',
     "It's a long walk to the well, and it's a longer one back. I've usually got about a bucket and a half by the time that I'm home."),
    ('vdm_tf_carpenter', 'Dagrun Axle', 'kharad', F, 'Langskygge',
     "There isn't a house in this town that I haven't put a wheel on. My sister's got six. She doesn't need six, she only likes how it looks."),
    ('vdm_tf_gran', 'Old Bothild', 'kharad', F, 'The Fallen Arm',
     "I was here when that came down. It took all day to fall, and we'd got time to move the washing."),
    ('vdm_tf_flute', 'Hallkel Grass-Pipe', 'kharad', M, 'The Counting Stones',
     "The wind only does the four notes out here. I've been trying to teach it a fifth."),
    ('vdm_tf_smith', 'Yrsa Hub-Hammer', 'kharad', F, 'Langskygge',
     "A house wants a new axle every nine years, if you don't take it over the stones. They always take it over the stones."),
    ('vdm_tf_scout', 'Svala Out-Ahead', 'kharad', F, 'The Bright Side',
     "Somebody's got to walk in front and see where the shade's going to be. It's lonely, but you get the first look at everything."),
    ('vdm_tf_skald', 'Bragi Long-Verse', 'kharad', M, 'The Drummer',
     "There's a song about each of them. His is the only one with a good beat in it."),
    ('vdm_tf_bees', 'Lofn Clover-Skirts', 'kharad', F, 'The Mother',
     "The bees won't build anywhere except on her. She's got a hive in every fold of her skirt. You can smell it when the sun's on her."),
    ('vdm_tf_mourner', 'Aldis Dry-Eyes', 'kharad', F, 'The Reeve',
     "My mother used to bring me here, and she'd say that he was watching. He isn't, though. He's looking at something over there, and nobody's ever found out what."),
    ('vdm_tf_ox', 'Hroar Good-Ox', 'kharad', M, 'The Wallow',
     "He doesn't pull. He used to pull, and then he stopped, and now he just comes along with us. You'd miss him."),
    ('vdm_tf_well', 'Ketill Dropped-It', 'kharad', M, 'The Listening Well',
     "If you drop something down there then you don't hear it land. My hat's down there, and my good knife, and I'm not a careless man."),
    ('vdm_tf_mason', 'Bergthora Chalk-Hair', 'kharad', F, 'The Short One',
     "People ask me if we're ever going to finish him. He's got a very nice pair of boots! It's more than some people have got."),
    ('vdm_tf_baker', 'Unn Flat-Loaf', 'kharad', F, 'Langskygge',
     "The bread doesn't rise if you bake it on the move, so ours is flat. We've told everybody that we like it that way, and now we do."),
]
#: which picture each of them is, where it matters (world/race_registry.py _KHARAD_VARIANTS, counted from 0)
LOOKS = {'vdm_tf_wife': 28, 'vdm_tf_ram': 31, 'vdm_tf_bucket': 25, 'vdm_tf_carpenter': 47, 'vdm_tf_gran': 24, 'vdm_tf_flute': 46, 'vdm_tf_smith': 3, 'vdm_tf_scout': 14, 'vdm_tf_skald': 5, 'vdm_tf_bees': 32, 'vdm_tf_mourner': 45, 'vdm_tf_ox': 29, 'vdm_tf_well': 35, 'vdm_tf_mason': 17, 'vdm_tf_baker': 26}
