"""
Kvernfoss (60), the second country of Thunvald's farm road (docs/thunvald_plan.md, docs/kvernfoss_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_kvernfoss.py and handbuilt_home_kvernfoss_deeps.py, the fights are combat/encounters/kvernfoss.py and the quests are tools/kvernfoss_quests.py.

THE STORY. Nine mills on one river, and it's so loud that nobody's heard anybody else for three hundred years. They talk with their hands. There's a man missing from the last mill, and all eight of the others saw him say where he was going, and there are eight different answers. A woman who was born deaf puts it together.
He'd found that the river was warm below his own mill, where he washes his stones, and he went to see where it goes. It goes off the edge. He's been sat behind the last fall for five weeks with a broken leg, waving for help, and they've all been waving back.
"""
from tools import handbuilt_home_kvernfoss as TW

KEY, PREFIX = "kvernfoss", "kvf"
LAND = "Kvernfoss"
MILL, BEHIND, RACE = "The Ninth Mill", "Behind the Last Fall", "The Old Race"
PARENT, DEEPS = LAND, "handbuilt_home_kvernfoss_deeps"
OPEN = {LAND: "handbuilt_home_kvernfoss"}
ZONE_LEVELS = {LAND: [60, 60], MILL: [60, 60], BEHIND: [60, 60], RACE: [60, 60]}
QUEST_MAPS = {"sunnavang": ("tools.handbuilt_home_sunnavang", "START", None)}
REWARD_START = 41
LIFT, QUEST_LIFT = 16, 13            # rares and bosses 76, quests 74 and 75


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Weir Heron": _m("beast_fast", "th_weir_heron", "beast", "physical", ["Stands Very Still First", "Beak Like a Boathook", "Takes You for a Trout"]),
    "Spray Toad": _m("beast_large", "th_spray_toad", "beast", "nature", ["Mouth Open in the Rain", "Sits on Your Foot", "Tongue as Long as a Rope"]),
    "Race Otter": _m("beast_fast", "th_race_otter", "beast", "physical", ["Has Your Laces", "Under and Up Again", "Cracks You on a Stone"]),
    "Loose Water": _m("elemental_caster", "th_loose_water", "caster", "frost", ["Hasn't Got a Bed", "Fills Your Boots", "Falls Over You"]),
    "Heap of Flour": _m("elemental_bruiser", "th_flour_man", "warrior", "nature", ["Sits Up", "Armful of Itself", "Smothers You, Softly"]),
    "Flour Moth": _m("beast_fast", "th_flour_moth", "beast", "nature", ["Dust Off Its Wings", "Wants the Lamp", "Eats Your Sleeve"]),
    "Slipped Cog": _m("elemental_bruiser", "th_slipped_cog", "warrior", "physical", ["Edge On", "Catches Your Sleeve", "Can't Find Its Shaft"]),
    "Warm Eel": _m("beast_large", "th_warm_eel", "beast", "shadow", ["Pink All the Way Along", "Keeps Time", "Round Your Knees"]),
    "Wheel-Pit Crab": _m("beast_large", "th_pit_crab", "beast", "physical", ["Greasy Claws", "Goes Sideways at You", "Won't Let Go of It"]),
    "The One-Legged Heron": _m("beast_fast", "th_rare_heron", "rare", "physical", ["Been There for an Hour", "Other Leg", "Swallows It Whole", "Looks Down on You"], mult=1.9),
    "The Pike That Nobody Mentions": _m("beast_large", "th_rare_pike", "rare", "nature", ["Eye Like a Plate", "Tows You Round the Pond", "Swings the Anchor", "Thinking About It"], mult=2.0),
    "The Tenth Mill": _m("elemental_bruiser", "th_rare_tenthmill", "rare", "physical", ["Puts Its Foot In It", "Front Door Slams", "Wheel Going Backward", "Not Enough River"], mult=2.0),
    # ---------------------------------------------------------------- the Ninth Mill
    "The Eel in the Wheel-Pit": _m("beast_large", "th_boss_pit_eel", "boss", "shadow", ["Up Through the Grating", "Warm as a Bath", "Round the Wheel and Back"], MILL, 2.6),
    "The Great Spur Wheel, Off Its Shaft": _m("elemental_bruiser", "th_boss_spurwheel", "boss", "physical", ["Tooth by Tooth", "Rolls Over Your Shadow", "Looks for Its Shaft"], MILL, 2.7),
    "The Damsel, Who Never Stops Talking": _m("elemental_caster", "th_boss_damsel", "boss", "nature", ["And Another Thing", "Shakes You by the Shoulders", "Clatter Clatter Clatter"], MILL, 2.7),
    "The Dust, Waiting for a Candle": _m("elemental_caster", "th_boss_flourdust", "boss", "fire", ["Up Your Nose", "Hangs in the Air", "Whoomp"], MILL, 2.7),
    "The Runner": _m("elemental_bruiser", "th_boss_runner", "boss", "shadow", ["Nine Harps of Teeth", "Nothing Under Him", "Can't Be Stopped Now"], MILL, 2.9),
    "Nobody Said When": _m("elemental_bruiser", "th_boss_quern", "boss", "frost", ["Grinds a Bit More", "Salt in It", "Up to the Rafters"], MILL, 2.8),
    # ---------------------------------------------------------------- the caves
    "Word That Got Away": _m("elemental_caster", "th_lost_word", "caster", "arcane", ["Mind the Step", "Did You Lock the Door", "What Was I Saying"], BEHIND),
    "Everything That Nobody Heard": _m("elemental_caster", "th_boss_unheard", "boss", "arcane", ["Three Hundred Years of It", "Your Dinner's Ready", "Are You Listening"], BEHIND, 2.4),
    "Blind Crayfish": _m("beast_large", "th_blind_crayfish", "beast", "physical", ["Feels for Your Ankle", "Snips Twice", "White as a Plate"], RACE),
    "The Old Dog Otter": _m("beast_large", "th_boss_dogotter", "boss", "physical", ["Brought Up in a Drawer", "Whistles for the Rest", "Thirty Winters of Eels"], RACE, 2.4),
}
HEAVY = {"The Eel in the Wheel-Pit": "Pulls You Down Through It", "The Great Spur Wheel, Off Its Shaft": "Comes Down Flat", "The Damsel, Who Never Stops Talking": "Shakes the Teeth Out of You", "The Dust, Waiting for a Candle": "Somebody's Struck a Light", "The Runner": "Four Tons of Him", "Nobody Said When": "The Whole Sea's Worth",
         "Everything That Nobody Heard": "All of It at Once", "The Old Dog Otter": "Breaks the Drawer"}
HEROIC_ONLY = ("Nobody Said When",)
TABLES = {
    LAND: {"open_zone": {"Weir Heron": 3, "Spray Toad": 3, "Race Otter": 3, "Loose Water": 2}, "subzones": {
        "Kvernfoss": None, "Courting Rock": None, "The Headrace": {"Race Otter": 5, "Loose Water": 3, "Wheel-Pit Crab": 3}, "The Millpond": {"Weir Heron": 4, "Wheel-Pit Crab": 4, "Race Otter": 2, "The Pike That Nobody Mentions": 0}, "The Drying Green": {"Flour Moth": 4, "Spray Toad": 3}, "The White Bank": {"Heap of Flour": 6, "Flour Moth": 4},
        "The Trout Stair": {"Weir Heron": 6, "Spray Toad": 3, "Loose Water": 2, "The One-Legged Heron": 0}, "The Water Meadows": {"Spray Toad": 6, "Weir Heron": 3, "The Tenth Mill": 0}, "The Ninth Mill's Yard": {"Slipped Cog": 7, "Wheel-Pit Crab": 2}, "The Last Fall": {"Warm Eel": 6, "Loose Water": 4}}},
}
_N = {"herb_dreamfoil": 3, "herb_mountain_silversage": 4, "herb_golden_sansam": 3, "ore_thorium": 4}
NODES = {"kvernfoss": {"slots": 32, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The One-Legged Heron": [("Waders for One", "legs", "of the Tiger", _a("leather"), A), ("Gray Primary, Kept Dry", "off_hand", "of the Restorer", None, H), ("Boathook Beak", "two_hand", "of the Champion", _w("polearm"), S), ("Collar of Standing Still", "neck", "of the Eagle", None, X)],
    "The Pike That Nobody Mentions": [("Somebody's Anchor, Swallowed", "main_hand", "of the Champion", _w("mace_1h"), S), ("Pikeskin Vest", "chest", "of the Monkey", _a("leather"), A), ("Tow Rope, With a Tune in It", "waist", "of the Hunt", _a("mail"), Y), ("Scale as Big as a Tray", "off_hand", "of the Defender", _w("shield"), S)],
    "The Tenth Mill": [("Front Doorknob", "ring", "of the Champion", None, S), ("Shingles Off the North Side", "shoulder", "of the Defender", _a("plate"), S), ("Sill-Warmed Slippers", "feet", "of the Invoker", _a("cloth"), I), ("Oilcan That He Kept Full", "off_hand", "of the Prophet", None, H)],
    "The Eel in the Wheel-Pit": [("Grating Cover", "chest", "of the Champion", _a("plate"), S), ("Belt That Won't Stay Dry", "waist", "of the Restorer", _a("cloth"), H), ("Eel-Rake", "two_hand", "of the Hunt", _w("polearm"), A), ("Warm Pink Band", "ring", "of the Sorcerer", None, I)],
    "The Great Spur Wheel, Off Its Shaft": [("One Oak Tooth, Shod in Iron", "main_hand", "of the Champion", _w("mace_1h"), S), ("Sleeve That Got Caught", "wrist", "of the Monkey", _a("leather"), A), ("Hub Plate Helm", "head", "of the Defender", _a("plate"), S), ("Lost Shaft, Pared Down", "two_hand", "of the Prophet", _w("staff"), H)],
    "The Damsel, Who Never Stops Talking": [("Her Last Word", "neck", "of the Invoker", None, I), ("Rattle-Iron Dirk", "main_hand", "of the Tiger", _w("dagger"), A), ("Shaken-Loose Leggings", "legs", "of the Hunt", _a("mail"), Y), ("Shoes With a Good Deal to Say", "feet", "of the Restorer", _a("cloth"), H)],
    "The Dust, Waiting for a Candle": [("Lantern With a Good Tight Glass", "off_hand", "of the Sorcerer", None, I), ("Bolting-Cloth Veil", "head", "of the Restorer", _a("cloth"), H), ("Gloves That Don't Spark", "hands", "of the Tiger", _a("leather"), A), ("Loft Window Bow", "ranged", "of the Hunt", _w("bow"), A)],
    "The Runner": [("Cracked Harp of the Runner Stone", "two_hand", "of the Champion", _w("mace_2h"), S), ("Rynd-Iron Girdle", "waist", "of the Defender", _a("plate"), S), ("Miller's Dusted Mantle", "shoulder", "of the Prophet", _a("cloth"), H), ("Eye of the Stone", "ring", "of the Eagle", None, X)],
    "Nobody Said When": [("Quern Handle, Still Turning", "main_hand", "of the Invoker", _w("sword_1h"), I), ("Salt-Stiff Cloak", "back", "of the Champion", _a("cloth"), S), ("Attic Boots, Full to the Top", "feet", "of the Hunt", _a("mail"), Y), ("Two Words on a String", "neck", "of the Monkey", None, A)],
    "Everything That Nobody Heard": [("Speaking Tube", "ranged", "of the Sorcerer", _w("wand"), I), ("Hood With the Ears Left Out", "head", "of the Prophet", _a("cloth"), H), ("Answer, Three Hundred Years Late", "ring", "of the Invoker", None, I), ("Echoing Pauldrons", "shoulder", "of the Hunt", _a("mail"), Y)],
    "The Old Dog Otter": [("Drawer Front", "off_hand", "of the Defender", _w("shield"), S), ("Holt-Warm Jerkin", "chest", "of the Tiger", _a("leather"), A), ("Eel-Cracking Stone", "main_hand", "of the Hunt", _w("fist_weapon"), A), ("Whistle That Brings Sixty", "neck", "of the Eagle", None, X)],
}
LORE = {
    MILL: "It's the last mill on the river, and it's where the red comes to be ground. It comes in cakes, and it goes out again as fine as snuff, for the farm. The miller stepped out one evening to look at something, and he thought that he'd be an hour. He'd left the water on. A mill that's got nothing in its mouth will start to eat itself, and that was five weeks ago.",
    BEHIND: "You go in behind the water, and it stops being loud. It's the only place in the valley that's like that, and there's a reason. Three hundred years of people have been shouting across that river, and hardly a word of it's ever got to the other side. It all had to go somewhere. It's been coming in here, and it's very glad of the company.",
    RACE: "They dug it for a tenth mill, and then they decided that there wasn't enough river to go round. It never had a drop in it. There was a girl at the Third who'd brought up an otter in a kitchen drawer, and it got too big for the drawer, so she carried it over here and showed it the way in. She came to see it every Sunday until she was ninety.",
    "The Eel in the Wheel-Pit": "He left the grating up. There's always something that'll get in if you leave the grating up, and it's generally a trout. This one came up the river, against the stream, from below the last mill, where it's warm. It's been lying round the bottom of the wheel ever since, and it goes round when the wheel does. It's got a bit longer every time.",
    "The Great Spur Wheel, Off Its Shaft": "It's got a hundred and four teeth, and each of them's an oak tree that somebody's grandfather planted for it. It's turned the stones for four hundred years. When it jumped its shaft it didn't know that it had. It's still doing its work, as it sees it, up and down the floor. It's looking for something to turn.",
    "The Damsel, Who Never Stops Talking": "The damsel's the iron bar that stands on the millstone, and it rattles against the shoe, and that's what shakes the corn down. Every mill in the world's got one, and they've called her that since there were mills, because she never stops talking. She's had no corn to shake for five weeks, and there's been nobody in. She's saved it all up.",
    "The Dust, Waiting for a Candle": "It's only flour. You could eat it. It's hanging in the air up there as thick as fog, and it's quite happy to go on hanging there. Every miller's child is told about it before they're told about anything else. You don't take a light up to the loft. The one at the Seventh's been rebuilt twice.",
    "The Runner": "There are two stones. The one underneath's the bedstone, and it's never moved. The one on top's the runner. He's four tons, and he's cut with nine harps of grooves, and he floats on the corn with about the thickness of a sheet of paper under him. There's no corn under him now. What's got into him over thirty-one years is red, and he's started to go round to the time that it keeps.",
    "Nobody Said When": "It's a little old quern, up in the attic, with a wooden handle. Eyvind's great-grandmother brought it with her, and she never let anybody use it. You ask it for something, and it grinds you some, and it doesn't stop until somebody says the word. A lad went up there once to ask it for a bit of salt. He asked it very nicely. It was a loud day, and he couldn't make out what he was supposed to say next.",
    "Everything That Nobody Heard": "'Mind the ice.' 'I said that I was sorry.' 'It's a girl.' 'Come in, your dinner's ready.' It's every word that's ever been shouted over that river and got lost in it. It isn't angry about it. It's just that it's been waiting to be listened to for a long time, and it's got no idea how to go about it one at a time.",
    "The Old Dog Otter": "You call them that, a dog and a bitch, the same as if they were foxes. He was the size of a slipper when she found him. He had milk out of a spoon, and he slept in the drawer with the tea towels. He's thirty now, and he's as long as a boat. He still can't go past a drawer that's been left open. He'll stand there and look at it.",
}
TOWN = dict(
    map=TW, inn="kvf_innkeeper", trainers={"kvf_gunner": ["engineering", "blacksmithing"]},
    box=("mailbox_kvf_innkeeper", (54, 116), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. Somebody's written on it in chalk, 'DON'T KNOCK, NOBODY CAN HEAR YOU,' and somebody else has written, 'What?'"),
    vendors={
        "kvf_innkeeper": ("Bergljot Loud-Kettle", "kharad", "female", 1, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Shut the door behind you! There, you see? It's cut right back into the hill. My mother dug it. She'd got nine children, and she wanted to be able to tell them off. You can talk in here, and I'll hear nearly all of it. I've got beds with moss in the walls. I can bind your hearth as well, if you'd like somewhere quiet to come home to."),
        "kvf_shop": ("Steinar Slate-Seller", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "(He's got a slate round his neck. It says, 'WHAT WOULD YOU LIKE?' He turns it round. It says, 'NO, WE'RE OUT OF THAT.' He's very proud of it. He sells about forty of them a week. They write on them, and they hold them up, and then the spray gets on it and they come back in for some more chalk.)"),
        "kvf_smith": ("Gunnhild Cog-Cutter", "kharad", "female", 3, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I'm the only smith in the country who's never woken a baby. I cut the cogs, and I dress the stones, and I grease the teeth. You see a wheel going round out there, and it's got my hands on it. Give us your sword. You hold it against your cheekbone when you sharpen it, and you can feel when it's right. Everybody else has to *listen*, poor things."),
    },
    people={
        "kvf_reeve": ("Thorleif, Who Counts the Sacks", "kharad", "male", 33, "down", "Nine mills, and nine tags, every week, for forty-one years. You're not a sack, are you? I'd have to put you down. I'm sorry, I've not been sleeping. I've got a hole in the book where the Ninth ought to be, and I keep on going back to look at it, as if it'd have filled itself in."),
        "kvf_hands": ("Runa Quiet-Born", "kharad", "female", 38, "right", "(She looks at you, and she waits. She points at her ear, and she shakes her head. Then she points at *your* ears, and she looks out at that great roaring lump of water, and she raises one eyebrow. You get the feeling that she's asked you what good they're doing you.)"),
        "kvf_gunner": ("Murgash Half-Ear", "orc", "male", 17, "up", "YOU'LL HAVE TO SAY THAT AGAIN! I'm only joking with you. I do that to everybody. I can't hear a thing, and I haven't for twenty years, and neither can any of them, so it's the first place that I've ever lived where I'm good at it. You talk with your hands, or you talk to my left side, or you don't talk at all. I find that you don't miss as much as you'd think."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"kvf_first", "kvf_third", "kvf_fourth", "kvf_fifth", "kvf_trout", "kvf_meadow", "kvf_eighth", "kvf_eyvind"}
ELSEWHERE = {
    "kvf_first": ("kvernfoss", TW.NPCS["first"], ("Ulf First-Mill", "kharad", "male", 35, "right", "THIS IS THE FIRST MILL! IT GETS THE WATER BEFORE ANYBODY ELSE HAS HAD IT! You'll notice that it's *cleaner*. They'll tell you that there's no difference. Well, they would. They've never had it like this. I don't look down on them for it. I can't see most of them from here.")),
    "kvf_third": ("kvernfoss", TW.NPCS["third"], ("Asta Third-Mill", "kharad", "female", 26, "down", "You've been up to the First. I can tell, you've got that look. Did he tell you that it's cleaner? I've been washing my smalls above the Second for thirty years, and you can tell him that from me. No, don't. I like to have it to think about.")),
    "kvf_fourth": ("kvernfoss", TW.NPCS["fourth"], ("Finn Fourth-Mill", "kharad", "male", 46, "right", "Can you see the Fifth from here? I can. It's only that window that I can see. She puts the lamp in it at six, and she takes it out at ten. I'm not *looking*. It's just that it's where my chair is.")),
    "kvf_fifth": ("kvernfoss", TW.NPCS["fifth"], ("Siv Fifth-Mill", "kharad", "female", 47, "up", "Careful, that's not snow! Everybody thinks that it's snow, and they put out their tongue, and then they're stuck like that for the afternoon. It comes out of the crack in the chute. I've made bread for this whole valley since I was sixteen, and I've lost more than I've baked.")),
    "kvf_trout": ("kvernfoss", TW.NPCS["trout"], ("Trygve Trout-Tickler", "kharad", "male", 7, "left", "(He's up to his chest in the river, and he's got both of his arms under. He shakes his head at you very slightly. He holds quite still for about a minute. Then he looks down, and he sighs, and he takes his hands out.) That was a rock.")),
    "kvf_meadow": ("kvernfoss", TW.NPCS["meadow"], ("Dagny Ditch-Walker", "kharad", "female", 43, "left", "It's wet, and then it's wetter, and then it's the river. I keep the ditches. If I stopped for a week then it'd be all one thing, and you'd be able to row to Sunnavang. You get used to having webbed feet. I'm not joking about that. My gran had.")),
    "kvf_eighth": ("kvernfoss", TW.NPCS["eighth"], ("Oddny Eighth-Mill", "kharad", "female", 24, "down", "Good morning! You've got to give it plenty of arm, like this, or they won't see it. I do all of them, every day, from the top to the bottom. It's nice to be nice. I'll tell you who's cheerful, and that's old Eyvind. He's been waving to me for *weeks*.")),
    "kvf_eyvind": ("behind_the_last_fall", (52, 96), ("Eyvind Ninth-Mill", "kharad", "male", 42, "right", "Say it again. Go on, say anything. I haven't heard anybody say something for five weeks, and before that I hadn't heard anybody say something for sixty-eight years. You've got a lovely voice. I'd got no idea that they all sounded *different*.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["The ferns are taller than you are in here, and they're all dripping, and there's a rainbow about as big as a dinner plate. You put your hand through it, and it's on your hand.", "Somebody's hung up a swing. It's made out of a wagon wheel, and the grass has grown up underneath of it.", "It's a very small mill, about as high as your waist, with its own very small stream. There's a doll in it. She's got a sack."],
    "behind": ["It's in behind a fall that's no wider than a door. You get wet, and then you don't.", "The moss comes away in one piece, like a blanket, and there's a gap."],
    "island": ["You can see all nine of them from up here, one under the other, and they're all going round. They're not in time. You watch them for a while, and you find that you're waiting for it.", "There's a stone to sit on, and there's a hollow in it, and it's just the shape of somebody who used to come here. The spray comes up as far as your boots, and no farther."],
}
from tools.kvernfoss_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
