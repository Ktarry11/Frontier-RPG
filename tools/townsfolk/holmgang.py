"""Holmgang's people: Skjoldby, and the shore, and whoever's rowing out (27 Dec 2026). None of them gives a quest, sells or trains."""
M, F = "male", "female"

PEOPLE = [
    ('hlm_tf_red', 'Hallstein in the Red', 'kharad', M, 'Skjoldby',
     "It's his hedge. It's a very good hedge. But it's on *my side* of the ditch, and I'm due out at four."),
    ('hlm_tf_blue', 'Gunnulf in the Blue', 'kharad', M, 'Skjoldby',
     "It's my hedge. We had a drink last night, him and me. We always do, the night before. He's paying for the boat."),
    ('hlm_tf_bread', 'Astrid Egg-Counter', 'kharad', F, 'Skjoldby',
     "Two eggs for the one, and two eggs for the other. I had a double yolk, on Thursday, and I had to start again."),
    ('hlm_tf_bandage', 'Leiknir Bone-Setter', 'kharad', M, 'Skjoldby',
     "I'm the only one who's always busy. I've got a chair for the winner, and I've got a chair for the loser, and they always want to sit together."),
    ('hlm_tf_widow', 'Torgunn Never-Rowed', 'kharad', F, 'Skjoldby',
     "I've lived here for sixty years, and I've not had one quarrel. People used to come and look at me."),
    ('hlm_tf_skald', 'Eyvor Short-Verse', 'kharad', M, 'Skjoldby',
     "It's no good for songs, it's all so quick. 'He hit him, and it was his cow.' You can't dance to it."),
    ('hlm_tf_noble', 'Lady Asvor of the Point', 'kharad', F, 'Skjoldby',
     "One comes for the season. One takes a house. I had the most delightful argument with a man about a spoon."),
    ('hlm_tf_guard', 'Vigdis Keeps-the-Rods', 'kharad', F, 'Skjoldby',
     "You can have a sword, and you can have an ax, and you can have a chair leg if that's what you've got. You can't have it in the *inn*."),
    ('hlm_tf_goblin', 'Snick Oddsmaker', 'goblin', M, 'Skjoldby',
     "I'm not a bookmaker. I'm an enthusiast. I'm an enthusiast who'll give you five to two on the fellow with the ears."),
    ('hlm_tf_troll', "Tazul Slow-Drum", 'troll', M, 'Skjoldby',
     "Dey ask me to drum for de big one. I say, how it go? Dey say, 'You start, and den you stop when he fall over.' I can do dat."),
    ('hlm_tf_clerk', 'Dyrfinna Two-Columns', 'kharad', F, 'Skjoldby',
     "It's 'Right' on this side, and 'Wrong' on that side. It's the easiest sort of book to keep. I've been told to buy a new one, with *lines* in it."),
    ('hlm_tf_boat', 'Ulfkel Rows-You-Out', 'kharad', M, 'The Near Shore',
     "I take them out there one at a time, and I bring them back both together. You wouldn't think that the boat would hold it."),
    ('hlm_tf_net', 'Solvor Shore-Watcher', 'kharad', F, 'The Near Shore',
     "My lad's out there. It's his first. It's over a girl, and she's on the other island, and she's reading a book."),
    ('hlm_tf_tent', 'Hakon Tent-Peg', 'kharad', M, "The Seconds' Camp",
     "I've been a second for eleven people, and I've not been hit on purpose yet."),
    ('hlm_tf_cook', 'Ragnfast Big-Pot', 'kharad', M, "The Seconds' Camp",
     "It's bean soup. If you're going to be stood behind somebody for an hour in the cold, then it's bean soup."),
    ('hlm_tf_sand', 'Bothild Sand-Carrier', 'kharad', F, 'The Pairs',
     "It comes up from Stenmel on a sledge. It's the whitest there is. You've got to have it white, so that you can see."),
]
#: which picture each of them is, where it matters (world/race_registry.py _KHARAD_VARIANTS, counted from 0)
LOOKS = {'hlm_tf_red': 12, 'hlm_tf_blue': 29, 'hlm_tf_bread': 26, 'hlm_tf_bandage': 9, 'hlm_tf_widow': 24, 'hlm_tf_skald': 5, 'hlm_tf_noble': 41, 'hlm_tf_guard': 10, 'hlm_tf_clerk': 37, 'hlm_tf_boat': 35, 'hlm_tf_net': 34, 'hlm_tf_tent': 44, 'hlm_tf_cook': 39, 'hlm_tf_sand': 28}
