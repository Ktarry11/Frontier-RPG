"""Sunnavang's people: the farm (27 Dec 2026, when Kyle's sheet of ordinary giants came in: "so we got another sheet of giants to spread throughout the continent"). None of them gives a quest, sells or trains."""
M, F = "male", "female"

PEOPLE = [
    ('snv_tf_bread', 'Geirny Warm-Apron', 'kharad', F, 'Sunnavang',
     'There are sixty of us at harvest, and they all want a second one. I put the dough to rise in the bath.'),
    ('snv_tf_bees', 'Signe Never-Stung', 'kharad', F, 'The Cabbage Rows',
     "If you hum then they think that you're one of them. You've got to mean it, mind. They can tell if you're only putting it on."),
    ('snv_tf_firewood', 'Marit Kindling', 'kharad', F, 'Sunnavang',
     "It's only stubble, it doesn't burn for long. It smells wonderful, though. It smells like the end of the summer."),
    ('snv_tf_cat', 'Tormund Soft-Voice', 'kharad', M, 'The Stooks',
     "She does the mice, and I do the lifting. I wouldn't like to say which of us they'd miss the most."),
    ('snv_tf_hay', 'Dagmar Pitch-High', 'kharad', F, 'The Stooks',
     "You put your back into it, and you don't look at how much is left. That's farming, and there isn't any more to it than that."),
    ('snv_tf_piper', 'Gaffer Hroar', 'kharad', M, 'The Duck Pond',
     "I come down here to think. I haven't had one yet today, but it's early."),
    ('snv_tf_scythe', 'Arni Whet-Stone', 'kharad', M, 'The Standing Barley',
     "You've got to keep it moving, and you've got to keep it low, and you've got to shout first. There's people live in there."),
    ('snv_tf_bucket', 'Sigrid Milk-Early', 'kharad', F, 'Sunnavang',
     "It's four in the morning when you start, and it's four in the morning when you finish, that's how it feels. The cream's good, though."),
    ('snv_tf_duck', 'Hedda Crumb-Pocket', 'kharad', F, 'The Duck Pond',
     "That big one's called the Jarl. He'll have your bread, and he'll have your bag, and then he'll look at you until you say thank you."),
    ('snv_tf_digger', 'Torleif Stone-Picker', 'kharad', M, 'The Furrows',
     "Every spring there's more stones come up. My dad picked this field clean, and his dad did, and somewhere down there there's somebody putting them back."),
    ('snv_tf_dog', "Aslak Nobody's-Fool", 'kharad', M, 'The Fallow',
     "It's having a rest, that field. It's had seven good years, and you can't ask any more than that of a field, or of anybody."),
    ('snv_tf_crow', 'Kitty Barleycorn', 'human', F, 'Sunnavang',
     "We were on the zeppelin before yours. We thought that we'd stop until they'd mended it, and that was two harvests ago."),
    ('snv_tf_piper2', 'Gisli Reed-and-Whistle', 'kharad', M, 'The Lying-Down',
     "The barley lies down for the music. That's what my gran told me. It might just be the wind, but it does it for me and it doesn't do it for my cousin."),
    ('snv_tf_peddler', 'Valdis Pan-Seller', 'kharad', F, 'Tall Tom',
     "Good pans, those are! You drop one of those on your foot and you'll know that you've dropped it."),
    ('snv_tf_cabbage', 'Hilda Green-Knees', 'kharad', F, 'The Cabbage Rows',
     "There's something in there that eats them from the inside. You knock on it, like that, and if it knocks back then you leave that one alone."),
]
#: which picture each of them is, where it matters (world/race_registry.py _KHARAD_VARIANTS, counted from 0)
LOOKS = {'snv_tf_bread': 26, 'snv_tf_bees': 32, 'snv_tf_firewood': 28, 'snv_tf_cat': 29, 'snv_tf_hay': 30, 'snv_tf_piper': 27, 'snv_tf_scythe': 15, 'snv_tf_bucket': 2, 'snv_tf_duck': 24, 'snv_tf_digger': 44, 'snv_tf_dog': 9, 'snv_tf_piper2': 46, 'snv_tf_peddler': 47, 'snv_tf_cabbage': 30}
