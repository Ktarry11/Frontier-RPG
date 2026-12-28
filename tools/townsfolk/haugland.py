"""Haugland's people: the town among the barrows (27 Dec 2026, when Kyle's sheet of ordinary giants came in: "so we got another sheet of giants to spread throughout the continent"). None of them gives a quest, sells or trains."""
M, F = "male", "female"

PEOPLE = [
    ('hgl_tf_wife', 'Oddlaug Clean-Plates', 'kharad', F, 'Tingstad',
     "I take my dad's up to him on a tray. He doesn't eat it, but he never did like my cooking, so it's no change."),
    ('hgl_tf_candle', 'Widow Halldis', 'kharad', F, "Kings' Row",
     "I come up at the end of the day and I tell him what the weather's done. He was always one for the weather."),
    ('hgl_tf_shepherd', 'Kolgrim Slow-Dog', 'kharad', M, 'The Chalk Road',
     "They keep the grass down on the mounds. They'll go all over them, and they've got no manners, but they'll never go up on the king's. I couldn't tell you why."),
    ('hgl_tf_weaver', 'Asny Good-Blanket', 'kharad', F, 'Tingstad',
     "I do the blankets for when they go in. It isn't that they feel the cold. It's so that *we* don't have to think about it."),
    ('hgl_tf_pipe', 'Gamli Left-Hand', 'kharad', M, 'The Dew Pond',
     "My brother and I haven't spoken for thirty years. He's in the third one along. We're getting on much better."),
    ('hgl_tf_flute', 'Vigfus Low-Tune', 'kharad', M, 'The Speaking Ground',
     "I play them in when there's a vote on. You've got to keep it slow. Some of them have got a long way to come."),
    ('hgl_tf_count', 'Hallbjorn Two-Stones', 'kharad', M, 'The Speaking Ground',
     "My great-great-grandad's voted against everything since he went in. He voted against the new roof. He'd have liked the new roof!"),
    ('hgl_tf_rope', 'Freydis Long-Pull', 'kharad', F, 'The Rope Sheds',
     "It's got to be hemp, and it's got to be new, and it's got to be longer than you think. It's always got to be longer than you think."),
    ('hgl_tf_chair', 'Oleif Chair-Mender', 'kharad', M, "Kings' Row",
     "They get left out in the rain, so they go in the legs. There are four thousand chairs, and there's one of me. It's steady work."),
    ('hgl_tf_dog', 'Ragna Stick-Thrower', 'kharad', F, "The Dogs' Mounds",
     "This one's Grip, and that's Holdfast, and that's Good Boy. We couldn't think of anything better, and there wasn't anything better."),
    ('hgl_tf_chalk', 'Jostein White-Boots', 'kharad', M, 'The Chalk Man',
     "He wants scrubbing twice a year or he goes green. He's got one foot longer than the other, and that was my uncle, and he's very sorry."),
    ('hgl_tf_bread', 'Thorunn Eleven-Plates', 'kharad', F, 'Tingstad',
     "That's eleven for up the hill, and four for us. It used to be the other way about, when I was a girl."),
    ('hgl_tf_bucket', 'Kolbjorn Dew-Catcher', 'kharad', M, 'The Dew Pond',
     "There's no stream runs into it, and it's never been dry. My gran said that it's from everybody up on the mounds, on Sundays."),
    ('hgl_tf_guard', 'Signy Back-to-the-Wind', 'kharad', F, 'The Turned Stones',
     "Nobody's asked me to stand here. I just thought that they'd got their backs to something, and somebody ought to be looking the same way."),
    ('hgl_tf_small', 'Father Lorcan Dale', 'human', M, 'The Chalk Road',
     'I buried people for thirty years, and I thought that I knew how it was done. They invited one of theirs to a birthday last week. She sent a card.'),
]
#: which picture each of them is, where it matters (world/race_registry.py _KHARAD_VARIANTS, counted from 0)
LOOKS = {'hgl_tf_wife': 26, 'hgl_tf_candle': 45, 'hgl_tf_shepherd': 31, 'hgl_tf_weaver': 38, 'hgl_tf_pipe': 27, 'hgl_tf_flute': 46, 'hgl_tf_count': 9, 'hgl_tf_rope': 47, 'hgl_tf_chair': 4, 'hgl_tf_dog': 43, 'hgl_tf_chalk': 44, 'hgl_tf_bread': 2, 'hgl_tf_bucket': 25, 'hgl_tf_guard': 10}
