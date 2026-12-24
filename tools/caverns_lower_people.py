"""Who's in the ages underneath and the Red Court (docs/caverns_of_time_brief.md). Read by tools/build_long_lodge.py.

THE STOPPED SEA: a handful of people who were out on the last evening, and it's still that evening.
THE LONG BURNING: the demons won a thousand years ago and they've gone to seed. They're officials. The people who live under them have
never seen a green tree, except for the one in the Glasshouse.
OLD ORGRIMMAR: up top there's one shop. Down below there's a town, and it's a good one. Rekka of the Low Drag comes from here.
THE RED COURT: hers. It's where you find out how small the things were that people died of.
"""
from tools import handbuilt_caverns_stopped as ST, handbuilt_caverns_burning as BU, handbuilt_caverns_grown as GR
from tools import handbuilt_caverns_under as UN, handbuilt_caverns_redcourt as RC

M, F = "male", "female"
MODULES = (ST, BU, GR, UN, RC)
#: npc_id -> (map, name, race, gender, variant, facing, greeting)
PEOPLE = {
    # ---- the Stopped Sea
    "cvt_door_hunter": (ST, "Tracker Selwen Ash", "dwarf", F, 22, "right",
                        "It's quite safe to walk on. I didn't believe it either, I had a rope round me for the first week. Just don't stand still for too long, because after a bit you start to forget that you were going anywhere."),
    "cvt_beachcomber": (ST, "Old Tamsin Reeve", "human", F, 60, "right",
                        "I come down every evening for what the tide leaves. It hasn't gone out yet, today. I've been waiting for it. I've had the same sandwich in my pocket the whole time, and it's still fresh."),
    "cvt_captain": (ST, "Captain Idris Fallow", "human", M, 60, "down",
                    "We're at an angle, but we're holding. I've told the lads that we'll be in by supper. They've been playing the same hand of cards since I said it, and I think that somebody's about to win."),
    "cvt_timekeeper": (ST, "Relief Keeper Osric Vane", "human", M, 61, "right",
                       "I've come to take over. He's done his watch and he can go home now. I've been knocking. I can hear him up there, walking round and round the lamp, and he keeps on saying 'just one more hour'."),
    "cvt_painter": (ST, "Painter Lisette Morrow", "human", F, 61, "up",
                    "I've always said that if it'd only hold still for five minutes then I'd get it. Well, I've done eleven hundred of them now. It's the yellow. It's very nearly the yellow, and it isn't."),
    "cvt_listener": (ST, "Zul'mara the Listener", "troll", F, 22, "up",
                     "Hush now, mon, she comin' round again. You feel dat? Dat's de last wind dere is. She lookin' for somebody. She say a name every time, and I nearly got it, and den she gone past."),
    "cvt_wife": (ST, "Netta Corrigan", "human", F, 62, "left",
                 "His ship's just out there. You can see it, can't you? I came down to wave him in. My arm got tired, so I've sat down, but I'll get up again when he's a bit closer."),
    # ---- the Long Burning
    "cvb_door_hunter": (BU, "Marksman Korrin Vael", "tauren", M, 24, "left",
                        "Keep your papers where they can see them. You haven't got any? Then hold up a letter and look bored, that's what I do. They won a thousand years ago, and nobody's checked a thing since."),
    "cvb_clerk": (BU, "Third Under-Clerk Vrizz", "goblin", M, 25, "left",
                  "Business or pleasure? It has to be one of them, there's a box. Look, I don't make the rules. I've put in to have them changed, and it went off to the Governor's office, and that was before I had horns."),
    "cvb_keeper": (BU, "Glasshouse Keeper Ilvara", "night_elf", F, 30, "left",
                   "It's one copper to look, and please don't breathe on it. It's an ordinary apple tree. My great-grandmother dug it up with her hands on the last night and carried it here in her skirt. It's got four leaves this year."),
    "cvb_digger": (BU, "Digger Talwen", "night_elf", M, 28, "right",
                   "We dig from the one end to the other, and then we dig it back. My father did this row. There isn't anything in it, no. They like to see that the line's straight."),
    "cvb_teacher": (BU, "Mistress Sathrelle", "night_elf", F, 31, "down",
                    "I teach the Glorious Victory, mornings and afternoons. There's a page at the back of the book that isn't printed, and I've got it by heart. Some days I drop my chalk just there, and I say it to the floor."),
    "cvb_grandfather": (BU, "Grandfather Ellandor", "night_elf", M, 29, "down",
                        "That was a lake once. It was water, all the way across, and it was cold, and you got in it on purpose. They don't believe me. They're good children, and they laugh, and they ask me to tell them it again."),
    "cvb_lampman": (BU, "Lampman Dorrien", "night_elf", M, 30, "down",
                    "I do the lamps on this side. They're the green ones, everybody's got the green ones. My gran used to say that there's another sort that was gold, and it didn't hurt your eyes, and you'd put a wish on it."),
    "cvb_student": (BU, "Cadet Ravane", "night_elf", F, 32, "down",
                    "I'm top of the class. We've had a thousand years of peace, and I can tell you the date of every battle. There's one thing that I'd like to know, but you mustn't say I asked. What was it like before?"),
    # ---- the Grown-Over City
    "cvo_door_hunter": (GR, "Marksman Telleron", "blood_elf", M, 21, "left",
                        "I come through that gate and I still look up to see who's on the wall. There's a tree on the wall. It's a very nice tree. Mind your feet on the avenue, because it's a river."),
    "cvo_granddaughter": (GR, "Nazka of the Shop", "orc", F, 36, "right",
                          "He opens up at sunrise and he sweeps the step. I've told him, there's only eleven people come up here in a year. He says that it's when you're shut that they'll want something."),
    "cvo_ferry": (GR, "Ferrywoman Urda", "orc", F, 37, "down",
                  "I'll take you across to the Oak for nothing, I'm going over anyway. That's the auction house you're floating on. On a clear day you can see the counter."),
    "cvo_beekeeper": (GR, "Beekeeper Orrasha", "tauren", F, 20, "down",
                      "They used to call this the Cleft, and it was the darkest place in the city. Then the roof came in. It's the best orchard in Kalimdor now. I like to think that it was only ever waiting for somebody to let the light in."),
    "cvo_roostwife": (GR, "Roostkeeper Jinsi", "troll", F, 23, "down",
                      "Dey think dat dey let me live here, and I think dat I let dem. Nobody ever ride one. My grandma say dat people used to, dey'd sit up on top and go anywhere. I look at dem teeth and I think, who was de first one to try?"),
    "cvo_historian": (GR, "Historian Perrin Quillfeather", "gnome", M, 23, "right",
                      "I've walked for two years to see this room. They sat a Warchief in that chair! There were eleven of them, one after the other, and then there was one, and then there was nobody who wanted to. There wasn't any war. It just got to be a long way to come."),
    "cvo_poolkeeper": (GR, "Shaman Thoma", "orc", M, 38, "right",
                       "I sweep the leaves off, that's all it is. Somebody has to. The spirits talk to me now and then, and they aren't sad. They say that it's quite usual. They say that it was supposed to be louder than this."),
    # ---- Under the Drag
    "cvu_mayor": (UN, "Moot-Speaker Karga", "orc", F, 39, "down",
                  "You're a new face. Good, hands up if they can stay for supper! That's that carried. We vote on everything down here. It took us nine days to choose the colour of that door, and I'd do it again."),
    "cvu_baker": (UN, "Baker Loko", "troll", M, 24, "down",
                  "Dat fire been goin' since before dere was an Orgrimmar. We don' touch it, we don' ask it nothin', we just put de bread next to it. Hold de baby a minute, would you? I need two hands for dis one."),
    "cvu_gardener": (UN, "Gardener Shenna", "orc", F, 40, "right",
                     "Mind the light! You're standing on it. It'll be a hand further over by this time tomorrow, and the beans'll have to be moved, and then it's the turnips' go. I was born when it was just there, by that stone."),
    "cvu_lamplighter": (UN, "Lamplighter Rukk", "orc", M, 41, "down",
                        "There's a hundred and forty lamps on this street, and there's a hundred and thirty six this morning. It isn't the rats. A rat'd leave the glass."),
    "cvu_seamstress": (UN, "Seamstress Olba", "orc", F, 42, "down",
                       "I make everything out of what they left up there. That's a banner, that is, he's wearing the Warsong's banner as trousers. It's good stuff. They'd want it used."),
    "cvu_mushroomer": (UN, "Mushroomer Tizo", "troll", M, 25, "down",
                       "De blue ones for eatin', de other blue ones for not eatin'. You get so you can tell. My brother could tell. Dat one dere's his hat."),
    "cvu_stairkeeper": (UN, "Stairkeeper Grathnok", "orc", M, 43, "up",
                        "This stair goes down to the old floors. The one below's from when there were ten of us to a room. The one below that's older than the city, and I don't know who it's from. I sit on the top step. That's the whole job."),
    "cvu_doorwatcher": (UN, "Doorwatcher Yarrok", "orc", M, 44, "up",
                        "Nobody built that. It was a wall when I was a boy, I used to kick a ball at it. Then there were some men who started to dig, and they didn't stop for their dinner. It's got a red light under it. It smells like flowers."),
    "cvu_oldest": (UN, "Mother Halka", "orc", F, 45, "down",
                   "My girl went off with a man in a brown coat. She was good with a spear, and he said that he'd got something difficult for her. I keep her bowl out. If you ever see her, she's got my nose, then tell her that we moved the beans."),
    # ---- the Red Court
    "cvr_door_hunter": (RC, "Ranger Isolde Thorne", "human", F, 63, "left",
                        "Don't be rude to anybody. I mean that. Say please to the doors. I've been in every age there is, and this is the only one where I've slept with my back against a wall."),
    "cvr_laundress": (RC, "Laundress Perpetua", "forsaken", F, 20, "right",
                      "It doesn't come out. I do the sheets, and the cuffs, and I do the tablecloths on a Tuesday, and it doesn't come out, it never has. I've stopped seeing it. You'll say if there's any on me, won't you?"),
    "cvr_clerk": (RC, "The Clerk of Small Slights", "forsaken", M, 21, "left",
                  "What's your name? Thank you. And have you ever been short with a lady in a red coat? You'd be surprised. That whole street over there was somebody who didn't hold a door."),
    "cvr_gardener": (RC, "Rosarian Emmerich", "forsaken", M, 22, "right",
                     "One tree to a family. I plant them on the day, while there's still somebody to ask what they were called. She likes them in bloom, so they're always in bloom. I'd give anything to see a leaf fall."),
    "cvr_minister": (RC, "Minister Valcourt", "human", M, 63, "right",
                     "We were losing, you see. We'd already lost. He went down to the chapel on his own, and he came back up smiling, and he said that he'd found us a friend. I drew up the terms. I've read them a great many times since."),
    "cvr_window": (RC, "Madame Odile", "human", F, 64, "down",
                   "I light the windows. There are four thousand and nine of them. She says that a city ought to look lived in. I used to know who was behind each one, and I don't let myself say them any more, I just do the candles."),
    "cvr_guest": (RC, "Sir Anselm Roth", "human", M, 64, "right",
                  "I came for the victory ball, and I haven't been able to find my coat. You can't just leave, you know, not without saying goodbye to the hostess. I've been trying to catch her eye. No, I haven't. I've been trying not to."),
}
#: the ones who aren't drawn as people: npc -> (one of our creatures, how much bigger than a person)
FIGURES = {"cvb_clerk": ("imp_1.png", 0.95)}
#: the Last Open Shop: he's a shopkeeper, so he's in vendors.json
SHOP = {
    "vendor_id": "cvo_shopkeeper", "name": "Old Gorrum", "zone": "grown-over_city", "x": GR.NPC_POSITIONS["cvo_shopkeeper"][0], "y": GR.NPC_POSITIONS["cvo_shopkeeper"][1],
    "tile_sprite": "npc", "buys_from_player": True, "faction": "neutral", "gear_level": 62, "sells_gear": True, "race": "orc", "gender": "male", "appearance_variant": 46, "facing": "down",
    "greeting": ("Come in, come in, mind the step, there's a root in it! It's good to have somebody in. I've got rope, I've got nails, I've got a very nice hat. My father had this shop, and his did, and there's always been somebody "
                 "come along in the end. There, you see? There you are."),
    "sells": ["healing_potion_sovereign", "mana_potion_sovereign", "starleaf_arrows", "starleaf_bolts", "meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "whetstone"],
}
