"""Skarhavn's people: the harbor at the end of the sea (27 Dec 2026, when Kyle's sheet of ordinary giants came in: "so we got another sheet of giants to spread throughout the continent"). None of them gives a quest, sells or trains."""
M, F = "male", "female"

PEOPLE = [
    ('skv_tf_baker', 'Thordis Sea-Loaf', 'kharad', F, 'Skarhavn',
     "It's got salt in it whether I put any in or not. You get so that you can't eat the other sort."),
    ('skv_tf_piper', 'Old Ottar', 'kharad', M, 'Skarhavn',
     "I sit here and I watch them come in. You can tell who's caught something from how loudly they're singing, and you can tell who hasn't from how fast."),
    ('skv_tf_clerk', 'Gyda Tally-Rope', 'kharad', F, 'The Catch Yard',
     "Everything that comes up on a hook goes down in my book. There's a page for fish, and there's a page for boots, and there's a new page this year for people."),
    ('skv_tf_net', 'Steinulf Bad-Eye', 'kharad', M, 'The Drying Racks',
     "I've mended this one so often that there's none of the old net left in it. It's the same net, though. You'd know it anywhere."),
    ('skv_tf_shovel', 'Bork Wet-Boots', 'kharad', M, 'The Shingle',
     "I dig the boats out. The tide comes in, and it puts half of the beach in them, and it goes off again. It hasn't said sorry yet."),
    ('skv_tf_mother', 'Svanhild Many-Shawls', 'kharad', F, 'Keelshade',
     "I've got five of them out on the water today, and I've got five bowls on the table. I don't sit down until there's somebody behind each one."),
    ('skv_tf_rope', 'Hakon Splice', 'kharad', M, 'The Shingle',
     "That's my dad's knot, and that one's mine, and that one there's my lad's. You could tell the three of us apart with your eyes shut."),
    ('skv_tf_mugs', 'Frodi Four-Mugs', 'kharad', M, 'Keelshade',
     "Mind out, these are hot, and there's a step. There's always been a step. You'd think that somebody'd have moved it."),
    ('skv_tf_lamp', 'Asta Pier-Light', 'kharad', F, "The Pier's End",
     "There's a lamp out at the end, and it's lit every night. It isn't for anybody who's coming in. It's so that you'll know where to stop."),
    ('skv_tf_candle', 'Hallgerda Still-Waiting', 'kharad', F, 'The Quiet Fleet',
     "He's in the third one from the end. They faced him out to sea, and he'd have liked that, he never could stand looking at the town."),
    ('skv_tf_scout', 'Bodil Rail-Leaner', 'kharad', F, 'The Oar',
     "You're the ones that came up on the hook! We'd got a bet on. My brother said that you'd be a seal."),
    ('skv_tf_ram', 'Olvir Wet-Wool', 'kharad', M, 'The High Grass',
     "They won't go near the edge. You can put salt down, you can call them, they'll look at you as if you're simple. That's a very clever animal, is a ram."),
    ('skv_tf_miner', 'Kjartan Ballast', 'kharad', M, 'The Low Fell',
     "Every boat wants a stone in the bottom of it, and it's got to be the right stone. This one's nearly right. My last one was nearly right."),
    ('skv_tf_flute', 'Sverri Off-Key', 'kharad', M, 'Skarhavn',
     "There's a song for hauling, and there's one for rowing, and there's one for when nobody's caught anything. You'll hear the last one a good deal."),
    ('skv_tf_goblin', 'Mixxi Tidewrench', 'goblin', F, 'Keelshade',
     "They dropped a coin down the back of a bench and they said that I could keep it. It's my kitchen table now."),
]
#: which picture each of them is, where it matters (world/race_registry.py _KHARAD_VARIANTS, counted from 0)
LOOKS = {'skv_tf_baker': 26, 'skv_tf_piper': 27, 'skv_tf_clerk': 37, 'skv_tf_net': 33, 'skv_tf_shovel': 44, 'skv_tf_mother': 28, 'skv_tf_rope': 4, 'skv_tf_mugs': 39, 'skv_tf_lamp': 40, 'skv_tf_candle': 45, 'skv_tf_scout': 11, 'skv_tf_ram': 31, 'skv_tf_miner': 16, 'skv_tf_flute': 46}
