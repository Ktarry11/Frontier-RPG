"""
Under the Wave (34-37) and the Standing Sea (36-39), on the coast between Stranglethorn and Arathi, with the village of Friday, the Big One and two caves. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_under_the_wave.py, handbuilt_home_standing_sea.py and handbuilt_home_standing_sea_deeps.py, the fights are combat/encounters/standing_sea.py, the quests are
tools/standing_sea_quests.py, and the plan is docs/standing_sea_brief.md.

THE STORY. There was a wedding, sixty years ago, and Elspeth Rook had written a tune for it. She got to the last turn and she looked up, and there was a wave over the village as high as a hill. She was
too frightened to stop playing, so she went back round to the start, and the wave stopped to listen. They've played it in shifts ever since, day and night, and they've never played the end. This week it
moved. They think that it's going to fall on them. It's leaning in. It only wants to know how it goes.
"""
from tools import handbuilt_home_under_the_wave as TW

KEY, PREFIX = "standing_sea", "wav"
UNDER, SEA = "Under the Wave", "The Standing Sea"
BIG, DRUM, BOX = "The Big One", "The Thunder Hole", "The Breathing Cave"
PARENT, DEEPS = SEA, "handbuilt_home_standing_sea_deeps"
PARENTS = {DRUM: UNDER}
OPEN = {UNDER: "handbuilt_home_under_the_wave", SEA: "handbuilt_home_standing_sea"}
ZONE_LEVELS = {UNDER: [34, 37], SEA: [36, 39], BIG: [37, 39], DRUM: [34, 36], BOX: [36, 38]}
QUEST_MAPS = {}
REWARD_START = 163


def _m(template, lo, hi, sprite, shape, school, names, where=UNDER, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- Under the Wave
    "Crab in Three-Four Time": _m("beast_large", 34, 36, "sea_clambed_crab", "beast", "physical", ["One", "Two", "Three, and Pinch"]),
    "Gull Who Can't Stand the Tune": _m("beast_fast", 34, 36, "cs_stormcrest_gull", "beast", "physical", ["Screams Through the Slow Bit", "Goes for the Sheet Music", "Beak"]),
    "Drip Off the Wave": _m("elemental_caster", 35, 37, "cs_water_wisp", "caster", "frost", ["Down the Back of Your Neck", "Splat", "Looks in at the Window"]),
    "Hush-Boy Wrecker": _m("humanoid_rogue", 35, 37, "pirate_bosun", "warrior", "physical", ["Points at His Ears", "Rope's End", "Can't Hear You"]),
    "Tide-Hound Off the Lead": _m("beast_fast", 35, 37, "sun_tide_hound", "beast", "frost", ["Jumps Up", "Shakes Himself Off", "Has Your Hat"]),
    "Quiet Jack Tarry": _m("humanoid_rogue", 37, 37, "pirate_captain", "rare", "physical", ["Lowers His Voice", "Shush", "A Hundred Thousand Gold", "Nothing Personal"], mult=1.7),
    "The Ray Who Came to Listen": _m("beast_large", 37, 37, "sea_rare_old_goldenwing", "rare", "nature", ["Wings Down Flat", "Tail Up", "Out of the Way", "Keeps Everybody Back"], mult=1.7),
    # ---------------------------------------------------------------- the Standing Sea
    "Shark, Turning Left": _m("beast_fast", 36, 38, "coral_reef_shark", "beast", "physical", ["Turns Left", "Turns Left Again", "Comes Round and Bites"], SEA),
    "Jelly Going Nowhere": _m("elemental_caster", 36, 38, "sea_lagoon_jelly", "caster", "nature", ["Trails Across Your Face", "Tingles", "Drifts Into You"], SEA),
    "Sailor With His Foot on the Rail": _m("humanoid_warrior", 37, 39, "drowned_sailor_1", "warrior", "physical", ["Abandon Ship", "Swings for You", "The Rail's Gone"], SEA),
    "Hush-Boy Diver": _m("humanoid_rogue", 36, 38, "pirate_cutthroat_1", "warrior", "physical", ["Taps the Side of His Head", "Snip", "Pockets It"], SEA),
    "Eel in the Deep Part": _m("beast_large", 37, 39, "sea_blue_hole_moray", "beast", "frost", ["Up Through the Floor", "Holds On", "Goes Back Down"], SEA),
    "The Hammerhead Who Was Nearly Out": _m("beast_large", 39, 39, "coral_old_hammerhead", "rare", "physical", ["One More Flick", "Sixty Years of It", "Side to Side", "Eats the Stool"], SEA, 1.7),
    "The Lookout Who Said It Was a Swell": _m("humanoid_warrior", 39, 39, "drowned_sailor_3", "rare", "physical", ["It's Only a Swell", "Nothing to See", "Don't Look Behind You", "Glass Across the Ear"], SEA, 1.7),
    # ---------------------------------------------------------------- the Big One
    "Sailor, Still Bailing": _m("humanoid_warrior", 37, 38, "drowned_sailor_2", "warrior", "frost", ["Bucketful", "Another Bucketful", "The Bucket"], BIG),
    "Lantern-Fish That Got Lost": _m("beast_fast", 37, 39, "abyss_abyssal_lanternfish", "beast", "nature", ["Shines It in Your Eyes", "Thought You Were Food", "Goes Out"], BIG),
    "Pocket of Cold Water": _m("elemental_caster", 37, 39, "md_moonwater", "caster", "frost", ["Takes Your Breath Away", "Up to the Long Pier", "Doesn't Mean To"], BIG),
    "Siren Who's Forgotten Hers": _m("humanoid_caster", 38, 39, "sun_wavecaller", "caster", "shadow", ["Hums a Bit of It", "It Goes Something Like", "Loses Her Place"], BIG),
    "Crab in the Captain's Hat": _m("beast_large", 37, 38, "sea_wreck_lurker", "bruiser", "physical", ["Gives an Order", "Pinches You for Cheek", "Goes Down With the Ship"], BIG),
    "The Shark at the Very Front": _m("beast_large", 38, 38, "lev_ghost_shark", "boss", "physical", ["Shows You All of Them", "Rolls Over", "Swims Straight at You"], BIG, 2.4),
    "Captain Tull, One Arm Up": _m("humanoid_warrior", 38, 38, "sea_rare_captain_abernathy_cole", "boss", "shadow", ["Stand to Your Posts", "Across the Deck", "Never Told Them to Stop"], BIG, 2.4),
    "The Undertow": _m("beast_large", 39, 39, "seacave_what_ate_the_whale", "boss", "frost", ["Round Your Ankles", "Straight Down", "All Mouth"], BIG, 2.5),
    "The Big One, Listening": _m("elemental_bruiser", 39, 39, "cv_boss_last_wave", "boss", "frost", ["Leans In", "Waves a Hand at You", "A Ship Falls Out of It"], BIG, 2.7),
    "The Seventh Wave": _m("elemental_bruiser", 39, 39, "sun_drowning_hand", "boss", "frost", ["The One Behind It", "Always the Biggest", "Doesn't Care for Music"], BIG, 2.7),
    # ---------------------------------------------------------------- the caves
    "Crab on the Off-Beat": _m("beast_large", 34, 35, "cv_foam_crab", "beast", "physical", ["And", "And Again", "Comes in Late"], DRUM),
    "Boom That Came Back": _m("elemental_caster", 34, 36, "rd_hollow_echo", "caster", "nature", ["Rattles Your Teeth", "Same Again, Quieter", "Under Your Feet"], DRUM),
    "Old Thump, Who Keeps Time": _m("beast_large", 36, 36, "sea_rare_hymnback", "boss", "physical", ["Both Claws", "Counts You In", "A Bit Quicker"], DRUM, 2.3),
    "Jelly With a Wheeze": _m("elemental_caster", 36, 37, "kelp_bladder_jelly", "caster", "nature", ["Breathes In", "Breathes Out", "Gets You in the Face"], BOX),
    "Small Flat Note": _m("beast_fast", 36, 38, "cs_cistern_eel", "beast", "physical", ["Sets Your Teeth on Edge", "Slides Down", "Bites on the Beat"], BOX),
    "The Eel With a Tune in Him": _m("beast_large", 38, 38, "sea_ironjaw", "boss", "physical", ["All the Landings at Once", "Rolls on the Bass Side", "Can't Get It Up or Down"], BOX, 2.3),
}
HEAVY = {"The Shark at the Very Front": "Comes Out of the Front of It", "Captain Tull, One Arm Up": "Brings the Arm Down", "The Undertow": "Has the Floor Away", "The Big One, Listening": "Forty Ships at Once", "The Seventh Wave": "All of It", "Old Thump, Who Keeps Time": "The Loud Bit", "The Eel With a Tune in Him": "Right Out, and Shut"}
HEROIC_ONLY = ("The Seventh Wave",)
TABLES = {
    UNDER: {"open_zone": {"Crab in Three-Four Time": 4, "Gull Who Can't Stand the Tune": 4}, "subzones": {
        "Friday": None, "The Landing": {"Crab in Three-Four Time": 5, "Gull Who Can't Stand the Tune": 3}, "The Low Green": {"Hush-Boy Wrecker": 5, "Tide-Hound Off the Lead": 5, "Crab in Three-Four Time": 2, "Quiet Jack Tarry": 0, "The Ray Who Came to Listen": 0},
        "The High Green": {"Drip Off the Wave": 6, "Gull Who Can't Stand the Tune": 4}, "The Long Pier": None, "The Jetties": {"Gull Who Can't Stand the Tune": 5, "Drip Off the Wave": 2}}},
    SEA: {"open_zone": {"Shark, Turning Left": 4, "Jelly Going Nowhere": 4}, "subzones": {
        "The Long Swell": {"Shark, Turning Left": 5, "Jelly Going Nowhere": 4}, "Dry Dock": None, "The Back of It": {"Sailor With His Foot on the Rail": 6, "Eel in the Deep Part": 3, "The Lookout Who Said It Was a Swell": 0},
        "The Shoulder": {"Eel in the Deep Part": 6, "Hush-Boy Diver": 4, "The Hammerhead Who Was Nearly Out": 0}, "The Hollow": {"Shark, Turning Left": 4, "Eel in the Deep Part": 4, "Jelly Going Nowhere": 4}, "The Curl": {"Hush-Boy Diver": 6, "Jelly Going Nowhere": 3}, "The Fingers": {"Jelly Going Nowhere": 4, "Sailor With His Foot on the Rail": 3}}},
}
_N = {"herb_stranglekelp": 5, "herb_goldthorn": 2, "herb_liferoot": 2, "ore_iron": 3, "ore_gold": 1, "ore_mithril": 2, "wood_driftwood_stump": 5}
_FISH = {"slots": 8, "active_percent": 0.6, "table": {"fish_rockscale_cod": 3, "fish_firefin_snapper": 4, "fish_mithril_head_trout": 2}}
NODES = {"under_the_wave": {"slots": 24, "active_percent": 0.45, "table": _N, "fishing": _FISH}, "standing_sea": {"slots": 24, "active_percent": 0.45, "table": {**_N, "ore_mithril": 4, "wood_driftwood_stump": 6}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Quiet Jack Tarry": [("Soft-Soled Boots of a Wrecker", "feet", "of the Tiger", _a("leather"), A), ("False Light on a Stick", "ranged", "of the Sorcerer", _w("wand"), I), ("Jack's Velvet Collar", "neck", "of the Monkey", None, A), ("Sack for Other People's Things", "back", "of the Champion", _a("cloth"), S)],
    "The Ray Who Came to Listen": [("Gold Wing Mantle", "shoulder", "of the Restorer", _a("cloth"), H), ("Front-Row Hauberk", "chest", "of the Eagle", _a("mail"), Y), ("Tail-Spine Knife", "main_hand", "of the Hunt", _w("dagger"), A), ("Smooth Patch of Sand, Set in a Ring", "ring", "of the Prophet", None, H)],
    "The Hammerhead Who Was Nearly Out": [("Head and Shoulders", "head", "of the Defender", _a("plate"), S), ("What's Left of the Stool", "main_hand", "of the Champion", _w("mace_1h"), S), ("Sharkskin Bracers of the Last Flick", "wrist", "of the Tiger", _a("leather"), A), ("Somebody Else's Hook", "neck", "of the Hunt", None, A)],
    "The Lookout Who Said It Was a Swell": [("Crow's Nest Coat", "chest", "of the Hunt", _a("mail"), A), ("Glass With a Crack Across It", "off_hand", "of the Invoker", None, I), ("Mast-Climber's Leggings", "legs", "of the Monkey", _a("leather"), A), ("Halyard Belt", "waist", "of the Champion", _a("plate"), S)],
    "The Shark at the Very Front": [("Tooth From the Second Row", "main_hand", "of the Champion", _w("sword_1h"), S), ("Grey Fin Cloak", "back", "of the Monkey", _a("cloth"), A), ("Gill-Slit Helm", "head", "of the Eagle", _a("mail"), Y), ("Rough-Hide Gloves", "hands", "of the Tiger", _a("leather"), A)],
    "Captain Tull, One Arm Up": [("Long Glove for a Raised Arm", "hands", "of the Champion", _a("plate"), S), ("Tull's Speaking Trumpet", "off_hand", "of the Prophet", None, H), ("Captain's Blue Greatcoat", "chest", "of the Sorcerer", _a("cloth"), I), ("Flintlock That Kept Its Powder Dry", "ranged", "of the Hunt", _w("gun"), A)],
    "The Undertow": [("Boots That Were Nearly Kept", "feet", "of the Defender", _a("plate"), S), ("Drag-Line Whip of a Spear", "two_hand", "of the Hunt", _w("polearm"), A), ("Cold Water Kilt", "legs", "of the Eagle", _a("mail"), Y), ("Breath, Held", "neck", "of the Restorer", None, H)],
    "The Big One, Listening": [("Mast of the Merry Widow", "two_hand", "of the Restorer", _w("staff"), H), ("Breakwater of Friday", "off_hand", "of the Defender", _w("shield"), S), ("Crest and Shoulders of It", "shoulder", "of the Champion", _a("plate"), S), ("Curl-Top Hood", "head", "of the Invoker", _a("cloth"), I)],
    "The Seventh Wave": [("Six and Then This", "two_hand", "of the Champion", _w("mace_2h"), S), ("Storm-Drain Robe", "chest", "of the Prophet", _a("cloth"), H), ("Wrist-Deep Wraps", "wrist", "of the Tiger", _a("leather"), A), ("Seventh Ring", "ring", "of the Sorcerer", None, I)],
    "Old Thump, Who Keeps Time": [("Drum-Skin Buckler", "off_hand", "of the Eagle", _w("shield"), X), ("Claw That Counts to Four", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Purple Shell Pauldrons", "shoulder", "of the Defender", _a("plate"), S), ("Metronome on a Chain", "neck", "of the Invoker", None, I)],
    "The Eel With a Tune in Him": [("Bellows-Fold Sash", "waist", "of the Restorer", _a("cloth"), H), ("Pearl Button Ring", "ring", "of the Monkey", None, A), ("Scaled Leggings of the Bass Side", "legs", "of the Hunt", _a("mail"), A), ("Reed Knife", "main_hand", "of the Sorcerer", _w("dagger"), I)],
}
LORE = {
    BIG: "They'd thought for sixty years that it was only water. Britta Holm's walked all the way round the outside of it with a bit of chalk, and she's marked where it's hollow. There are forty ships in there, and there's a way in, and there's a place right in the middle where it goes quiet.",
    DRUM: "It's as round as a plate, and the floor's stretched, and there are two sticks lying across it that are each as long as a boat. The crabs have always kept time in here. Nobody's ever liked to ask who used to.",
    BOX: "The sea goes in and out of it, about once a minute, and it takes a breath each time. It's got a low note at the one end, and a high one at the other. An eel lives in it, and he's got a squeezebox stuck halfway down.",
    "The Shark at the Very Front": "He was ahead of it all. There was nothing in front of him but beach. He'd have been the first thing that anybody in Friday ever saw of it, and he's never got over it.",
    "Captain Tull, One Arm Up": "He put up his arm, and he shouted 'Hold fast!' It was a good order, and they were a good crew. They've held fast for sixty years. He'd only meant until it had gone by.",
    "The Undertow": "Every sea's got a part of it that wants you to come and see the bottom. It isn't cruel. It's just never understood why people don't stay.",
    "The Big One, Listening": "It was only passing. It'd come from the other side of the world, with forty ships in its pockets, and it was going to go by a mile out. Then it heard a fiddle. It's been bending down ever since, so as not to miss the end.",
    "The Seventh Wave": "Any sailor'll tell you that they come in sevens, and that it's the last one that gets you. This one's been stuck in the queue for sixty years. It hasn't got an ear for music, and it'd like to get by.",
    "Old Thump, Who Keeps Time": "He's kept the band together on more bad nights than they know about. He's got a beat in him as slow as a tide. Then he felt the big one lean, and it went up, and he can't get it down again.",
    "The Eel With a Tune in Him": "It was lying on the bottom, and it was red, and it was wriggling. He's never made a sound in his life, and now he can't breathe in without a polka.",
}
TOWN = dict(
    map=TW, inn="wav_innkeeper", trainers={"wav_cook": ["cooking", "fishing"], "wav_clock": ["engineering"]},
    box=("mailbox_wav_innkeeper", (101, 103), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. There's a drip going into it. All of the letters are in jars."),
    vendors={
        "wav_innkeeper": ("Innkeeper Dorrit Salt", "human", "female", 43, "down", 36, False, ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "You'll get used to it. Everybody says that they won't, and then they wake up in the night because somebody's sneezed. I can bind your hearth here. I always say to people that they should think about it, and then I point upward."),
        "wav_shop": ("Nibs Fathom", "goblin", "female", 9, "down", 36, False, ["healing_potion_major", "mana_potion_major", "heavy_arrows", "heavy_bolts", "beast_lure", "parchment", "vial_empty"],
                     "What do you need? I've got potions, and I've got arrows. I had earplugs. I've stopped doing the earplugs. I don't want to talk about it, and you'd have to shout."),
        "wav_smith": ("Netsmith Angus Kell", "dwarf", "male", 3, "left", 36, True, ["whetstone", "flux_weak", "coal"],
                      "I came to mend the nets, and there's been no tide for sixty years, so there's been no nets. I do the fiddles. It's the same job when you come down to it. It's mostly holes, and it's how you tie them together."),
    },
    people={
        "wav_fiddle": ("Elspeth Rook", "human", "female", 27, "down", "I can't stop, love, so you'll have to excuse my elbow. I was nineteen, and I'd just had my hair done. I'm on until four, and then it's Barnaby. It goes round. You'll have it in your head by the time you leave, and you'll have it in your head when you're ninety."),
        "wav_squeeze": ("Barnaby Wick", "human", "male", 11, "right", "I'm the squeezebox. I do four until half past five. I was born under this. My mother said that I came out on the beat, and that I cried in the right key. I don't know any other tunes. I heard one once, off a sailor, and I had to go and sit down."),
        "wav_tikk": ("Tikk on the Spoons", "goblin", "male", 7, "up", "Boom, ticka, tock, and hello! I can't talk while I'm doing the knock-knock! You'll have to come back after! There isn't an after! Boom, ticka, tock, knock-knock!"),
        "wav_mayor": ("Mayor Hortense Dray", "human", "female", 47, "right", "Welcome to Friday. It was a Friday, you see, and nobody's felt that they could say that it was over. We don't have a great many rules. You mustn't whistle, and you mustn't say 'the end', and we do like people to use the bins."),
        "wav_cook": ("Wilhelmina Bass", "human", "female", 32, "left", "There's a pot on. There's always a pot on. My mother did sixty dinners a day out of it, and I do the same, and I've never seen the bottom. I think that there's a spoon down there. It'd be a very good spoon, for its time."),
        "wav_window": ("Alfie Tidd, Windows", "human", "male", 23, "right", "I'd steer clear of the ladder. I do the inside, and I do the outside, and then I look up at that, and I think, 'Who does yours, then?' It'd take you a week. You'd want a very long pole."),
        "wav_clock": ("Ignatz Fuhr, Clocks", "gnome", "male", 4, "down", "Every clock in Friday says four minutes to twelve. I could mend them. They aren't broken! It's only that they'd all agreed, and I didn't like to be the one to say different. I've a very good one at home that goes. I keep it in a sock."),
        "wav_priest": ("Sister Maren Tolliver", "human", "female", 8, "up", "I was sent to say whether it's a miracle. There's a form. It's got a box for 'Yes', and it's got a box for 'No', and I've been here for eleven years. I look up at it every morning, and I put the pen back in my pocket."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"wav_salvor", "wav_carpenter"}
ELSEWHERE = {
    "wav_gate": ("under_the_wave", (116, 174), ("Nessa Rill at the Landing", "human", "female", 52, "left", "There's a toll. It's a penny, and it goes on strings. Keep your voice down, and don't look up until I say. All right, you can look up now. Yes, I know. Everybody says that word.")),
    "wav_pier": ("under_the_wave", (107, 54), ("Pier-Master Odo Crane", "human", "male", 47, "right", "It's the longest pier on the coast, and nobody's tied up to it since before I was born. I paint it every year. You never know, do you? I'd feel terrible if they all came in at once and it wanted a coat.")),
    "wav_lens": ("under_the_wave", (95, 25), ("Cecily Thrupp, Lenses", "human", "female", 30, "left", "Nine hundred and one, nine hundred and two. Don't talk to me. Nine hundred and three. Oh, no. No, I'll go again. I must have missed out Gerald.")),
    "wav_diver": ("under_the_wave", (140, 146), ("Kit Larkin, Clams", "human", "male", 41, "down", "You can still hear it when you're under. It's better, if you ask me. It comes at you from all sides, and it gets in at your ribs. I've had clams open up for the slow bit. I didn't have the heart.")),
    "wav_bride": ("under_the_wave", (94, 78), ("Isla Rook, Nearly Married", "human", "female", 55, "up", "I took this house because of the window. People say that it's dark up here, and that I ought to move down to the sunny end. I've got a very nice view, thank you. You've got to know where to look.")),
    "wav_salvor": ("standing_sea", (57, 170), ("Britta Holm, Salvor", "human", "female", 31, "right", "Watch where you put your feet, there's a cod. It's my ship, this. I didn't buy it. It was going down, and it stopped, and there wasn't anybody using it. She's dead level. I've had a marble on that table for nine years.")),
    "wav_carpenter": ("standing_sea", (66, 171), ("Ned Oakum, Shipwright", "human", "male", 62, "down", "There's forty ships in here, and I could float every one of them by the summer, if somebody'd only give me something to float them on. That's a joke. It's the only one I've got. You try and think of another one, up here.")),
    "wav_doctor": ("standing_sea", (176, 60), ("Dr. Amara Diallo", "human", "female", 26, "left", "Would you mind not stamping? Thank you. I've got a microphone on a long cable, and you're coming through as a very large shrimp. I had a class of forty students, in Dakar. I keep on turning round to show them something.")),
    "wav_surfer": ("standing_sea", (134, 36), ("Kaleo Nakoa", "human", "male", 41, "left", "Man, you smell that? It's clean. I've got nowhere to be. I've been looking down that line for five months, and every day I think that I've got it figured, and then the sun goes behind it, and I see a bit that I'd missed.")),
    "wav_angler": ("standing_sea", (206, 154), ("Morag Sill, Not a Nibble", "human", "female", 42, "down", "Shh. There's nine hundred of them in there. I can see their wee faces. I've tried a worm, and I've tried bread, and I've tried a fly that I tied myself. There's one down there who's had his mouth open since Monday, and he'll not shut it.")),
    "wav_dancer": ("hammerfall", (63, 71), ("Grunt Varga Loosefoot", "orc", "female", 5, "up", "I stand here, and I look as if I'm on guard. I'm listening to the drum. My foot's been going since the morning, and I've told it, and it won't be told. There's nothing in the rules about feet. I've checked.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {UNDER: (4, 35), SEA: (4, 38)}
FOUND = {
    "glade": ["It's sunny here. It's the last bit of it before the shade starts, and somebody's left a chair on the line.", "The sand's been stamped flat, in a ring, and all of the footprints are in time with each other.", "Somebody's drawn a wave in the sand with a stick, and then they've drawn a very small person, waving back."],
    "behind": ["It's behind a boat that's got a bush growing in it. Whoever left it here had meant to be back by the evening.", "It's been tied on with four good knots. They're the sort of knots that you'd do if you were expecting some weather."],
    "island": ["Nobody's walked here. There's one set of claw marks, and they go 'one, two, three', and then there's a hop.", "It's a long way from the music, out here. You can just hear it, if you hold your breath, and then you notice that everything else is holding its breath as well."],
}
from tools.standing_sea_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
