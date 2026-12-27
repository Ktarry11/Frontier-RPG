"""
Arrebol (22-24), with the town of Ocaso, the Long Evening and two caves. Off the Crownlands, in Caelora, and anybody can go. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_arrebol.py and
handbuilt_home_arrebol_deeps.py, the fights are combat/encounters/arrebol.py, the quests are tools/arrebol_quests.py, and the plan is docs/arrebol_brief.md.

THE STORY. Every sunset comes down as dust, and it leaves one stripe on the hills, and the people here can read them. The stripes are getting thin. A company's been digging the good ones out and selling them by the jar, and it's dug right down to a night that was there before there'd been any evenings. The dark's got out, and
it comes earlier every day. The town's always been fond of its evenings. It's kept a lamp in every window until the morning, for longer than anybody can remember, and it's never let a night come in and sit down. An evening needs a night on the top of it, or it doesn't set. So they put the lamps out, all of them, for once.

WHAT NOBODY EXPLAINS. There's one thin stripe, a bit over three years down, and nobody's got a name for the color.
"""
from tools import handbuilt_home_arrebol as TW

KEY, PREFIX = "arrebol", "arr"
LAND = "Arrebol"
QUARRY, CUT, SHIFT = "The Long Evening", "The Wedding Cut", "The Dark Shift"
PARENT, DEEPS = LAND, "handbuilt_home_arrebol_deeps"
OPEN = {LAND: "handbuilt_home_arrebol"}
ZONE_LEVELS = {LAND: [22, 24], QUARRY: [23, 24], CUT: [22, 23], SHIFT: [23, 24]}
QUEST_MAPS = {"crownlands": ("tools.handbuilt_caelora_crownlands", "START", None)}
REWARD_START = 143


def _m(template, lo, hi, sprite, shape, school, names, where=LAND, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Sundown Hare": _m("beast_fast", 22, 23, "ar_hare", "beast", "physical", ["Kicks Like a Mule", "Nips Your Fingers", "Off Up the Slope"]),
    "Ochre Fox": _m("beast_fast", 22, 23, "ar_fox", "beast", "physical", ["Quick Teeth", "Kicks Dust Up", "Round the Other Side of You"]),
    "Highband Goat": _m("beast_large", 22, 23, "ar_goat", "beast", "physical", ["Head Down, Horns First", "Four Hard Feet", "Comes at You Downhill"]),
    "Stripeback Lizard": _m("vermin_sneaky", 22, 23, "ar_lizard", "beast", "fire", ["Hot Belly", "Flicks Its Tail", "Lies on Your Foot"]),
    "Band Viper": _m("vermin_sneaky", 22, 23, "ar_viper", "beast", "nature", ["Two Neat Holes", "Winds Round", "Looks Like the Ground"]),
    "Evening Condor": _m("beast_fast", 22, 23, "ar_vulture", "beast", "physical", ["Beak Made for It", "Big Slow Wings", "Down Off the Warm Air"]),
    "Loose Afternoon": _m("elemental_caster", 22, 23, "ar_loose", "caster", "fire", ["Glare Off the Stone", "Straight in Your Eyes", "Wanders Into You"]),
    "Last Week's Dust": _m("elemental_bruiser", 22, 23, "ar_dust", "warrior", "nature", ["Grit in Your Teeth", "Goes Round and Round", "In Your Tea"]),
    "Early Owl": _m("beast_fast", 23, 24, "ar_owl", "beast", "physical", ["Eight Soft Claws", "Sees You First", "Up Too Soon"]),
    "Dark That Came Early": _m("elemental_caster", 23, 24, "ar_dark", "caster", "shadow", ["Cold Fingers on Your Neck", "Puts Your Lamp Out", "No Farther Than Your Hand"]),
    "Ashlar Carter": _m("humanoid_warrior", 23, 24, "ar_cutter", "warrior", "physical", ["Haft of a Pick", "Elbow in the Ribs", "Says the Lady's Paid For It"]),
    "Hundred-Stripe": _m("beast_large", 23, 23, "ar_rare_ram", "rare", "physical", ["Great Curled Horns", "Stamps the Hill", "Down the Whole Hill", "Won't Give Up the Path"], mult=1.7),
    "Last to Land": _m("beast_fast", 23, 23, "ar_rare_vulture", "rare", "physical", ["Long Bald Beak", "Wing Like a Door", "Out of the Low Sun", "Waits Until You're Tired"], mult=1.7),
    "Somebody's Tuesday": _m("elemental_caster", 24, 24, "ar_rare_dust", "rare", "arcane", ["Washing Day", "Bit of Rain", "Soup Again", "Nothing Much Happened"], mult=1.8),
    # ---------------------------------------------------------------- the Long Evening
    "Ashlar Cutter": _m("humanoid_warrior", 23, 24, "ar_cutter", "warrior", "physical", ["Quarry Pick", "Chalk in Your Eyes", "Swings From the Hip"], QUARRY),
    "Ashlar Sifter": _m("elemental_bruiser", 23, 24, "ar_sifter", "warrior", "physical", ["Shakes You Out", "Heavy Tray", "Rattles the Fillings Out"], QUARRY),
    "Quarry Hound": _m("beast_fast", 23, 24, "ar_hound", "beast", "physical", ["Won't Let Go of Your Sleeve", "Red Dust in Its Coat", "Pulls You Down"], QUARRY),
    "Bit of an Afternoon": _m("elemental_caster", 23, 24, "ar_loose", "caster", "fire", ["White Glare", "Hot as a Griddle", "Won't Go Back in the Jar"], QUARRY),
    "Dark Off the Seam": _m("elemental_caster", 23, 24, "ar_dark", "caster", "shadow", ["Cold Fingers on Your Neck", "No Edges to It", "Right Behind You"], QUARRY),
    "Gangmaster Ulick Sorrell": _m("humanoid_warrior", 24, 24, "ar_boss_gang", "boss", "physical", ["Haft of a Pick", "Hobnail Boot", "Shouts Down the Hole"], QUARRY, 2.5),
    "The Afternoon, Let Out": _m("elemental_caster", 24, 24, "ar_boss_noon", "boss", "fire", ["Broad Daylight", "Back of Your Neck", "Goes On and On"], QUARRY, 2.5),
    "The Riddling Engine": _m("elemental_bruiser", 24, 24, "ar_boss_sieve", "boss", "physical", ["Shakes the Floor", "Drops the Tray", "Fine Mesh"], QUARRY, 2.6),
    "Lady Honoria Ashlar": _m("humanoid_caster", 24, 24, "ar_boss_lady", "boss", "arcane", ["Looks at You Through a Jar", "Small Silver Hammer", "Outbids You"], QUARRY, 2.6),
    "The Night Underneath": _m("elemental_caster", 24, 24, "ar_boss_night", "boss", "shadow", ["Comes Up Over Your Boots", "Leans on the Lamp", "Older Than You"], QUARRY, 2.8),
    "The Very First Evening": _m("elemental_caster", 24, 24, "ar_boss_first", "boss", "fire", ["All of the Colors, Badly", "Slants", "Hasn't Learned to Stop"], QUARRY, 2.7),
    # ---------------------------------------------------------------- the caves
    "Bit of a Reel": _m("elemental_caster", 22, 23, "ar_loose", "caster", "fire", ["Spins You Round", "On Your Good Shoes", "Once More From the Top"], CUT),
    "Bride's Side Goat": _m("beast_large", 22, 23, "ar_goat", "beast", "physical", ["Head Down, Uninvited", "Ribbon in Its Teeth", "Ate the Flowers"], CUT),
    "The Guest Who Stayed On": _m("elemental_caster", 23, 23, "ar_boss_guest", "boss", "arcane", ["Won't Hear of You Leaving", "One More Glass", "Takes Both Your Hands"], CUT, 2.4),
    "Past the Third Prop": _m("elemental_caster", 23, 24, "ar_dark", "caster", "shadow", ["Cold Fingers on Your Neck", "Doesn't Answer", "Nearer Than It Was"], SHIFT),
    "Owl Down the Hole": _m("beast_fast", 23, 24, "ar_owl", "beast", "physical", ["Eight Soft Claws", "Hits the Roof", "Straight at Your Lamp"], SHIFT),
    "Old Wednesday": _m("beast_large", 24, 24, "ar_boss_wolf", "boss", "shadow", ["Bites the Light", "Walks All Round You", "Never Did Clock Off"], SHIFT, 2.4),
}
HEAVY = {"Gangmaster Ulick Sorrell": "Brings the Face Down", "The Afternoon, Let Out": "Three Hours of It", "The Riddling Engine": "Whole Hopper", "Lady Honoria Ashlar": "Sold", "The Night Underneath": "All the Way Up", "The Very First Evening": "Takes Your Breath Away",
         "The Guest Who Stayed On": "Everybody Up", "Old Wednesday": "Pulls You Off the Path"}
HEROIC_ONLY = ("The Very First Evening",)
TABLES = {
    LAND: {"open_zone": {"Sundown Hare": 3, "Ochre Fox": 4, "Highband Goat": 3, "Stripeback Lizard": 3, "Evening Condor": 1}, "subzones": {
        "Ocaso": None, "The Doorstep": {"Sundown Hare": 4, "Ochre Fox": 4}, "The Blue Week": {"Band Viper": 5, "Highband Goat": 3, "Last to Land": 0}, "The Undated": {"Evening Condor": 5, "Highband Goat": 4, "Hundred-Stripe": 0},
        "The Early Dark": {"Dark That Came Early": 6, "Early Owl": 5}, "Cutter's Row": {"Ashlar Carter": 6, "Last Week's Dust": 2}, "The Long Year": {"Stripeback Lizard": 5, "Band Viper": 2, "Sundown Hare": 2},
        "The Sieves": {"Loose Afternoon": 5, "Last Week's Dust": 5, "Somebody's Tuesday": 0}}},
}
_N = {"herb_bruiseweed": 3, "herb_wild_steelbloom": 3, "herb_kingsblood": 2, "ore_tin": 3, "ore_iron": 4, "ore_silver": 2}
NODES = {"arrebol": {"slots": 24, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Hundred-Stripe": [("Rack of a Hundred Rings", "head", "of the Defender", _a("plate"), S), ("Ram's-Horn Knocker", "two_hand", "of the Champion", _w("mace_2h"), S), ("Fleece in Nine Colors", "back", "of the Prophet", _a("cloth"), H), ("Hill-Path Hoofboots", "feet", "of the Monkey", _a("leather"), A)],
    "Last to Land": [("Quill Out of the Sunset", "ranged", "of the Invoker", _w("wand"), I), ("Condor-Shadow Spaulders", "shoulder", "of the Tiger", _a("leather"), A), ("Bracers of the Long Glide", "wrist", "of the Eagle", _a("mail"), Y), ("Ring Off Its Leg", "ring", "of the Hunt", None, A)],
    "Somebody's Tuesday": [("Tuesday's Apron", "chest", "of the Restorer", _a("cloth"), H), ("Good Plain Ladle", "main_hand", "of the Champion", _w("mace_1h"), S), ("Lid of a Stewpot", "off_hand", "of the Defender", _w("shield"), S), ("Peg-Bag Belt", "waist", "of the Sorcerer", _a("cloth"), I)],
    "Gangmaster Ulick Sorrell": [("Sorrell's Second-Best Pick", "two_hand", "of the Champion", _w("axe_2h"), S), ("Chalk-Line Girdle", "waist", "of the Eagle", _a("mail"), Y), ("Gangmaster's Kneecaps", "legs", "of the Tiger", _a("leather"), A), ("Whistle for the Bottom Gang", "neck", "of the Defender", None, S)],
    "The Afternoon, Let Out": [("Hours Between Two and Five", "two_hand", "of the Invoker", _w("staff"), I), ("Straw Hat, Sun-Rotted", "head", "of the Prophet", _a("cloth"), H), ("Hot-Stone Gauntlets", "hands", "of the Champion", _a("plate"), S), ("Bee in Amber Light", "ring", "of the Eagle", None, X)],
    "The Riddling Engine": [("Bottom of the Finest Sieve", "off_hand", "of the Defender", _w("shield"), S), ("Rattle-Pan Hauberk", "chest", "of the Eagle", _a("mail"), Y), ("Shaker's Crank", "main_hand", "of the Champion", _w("mace_1h"), S), ("What Didn't Go Through", "neck", "of the Sorcerer", None, I)],
    "Lady Honoria Ashlar": [("Silver Hammer for Tapping Lids", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Ashlar's Viewing Gloves", "hands", "of the Sorcerer", _a("cloth"), I), ("Train of the Violet Hour", "legs", "of the Restorer", _a("cloth"), H), ("Paperknife, Lot Nineteen", "main_hand", "of the Tiger", _w("dagger"), A)],
    "The Night Underneath": [("Edge of the Black Seam", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Cloak With No Stripe in It", "back", "of the Monkey", _a("cloth"), A), ("Breastplate From Below the Bottom", "chest", "of the Defender", _a("plate"), S), ("Hood for Walking Home Late", "head", "of the Sorcerer", _a("cloth"), I)],
    "The Very First Evening": [("Bow Bent Like the Sky", "ranged", "of the Hunt", _w("bow"), A), ("Slippers of the Low Sun", "feet", "of the Prophet", _a("cloth"), H), ("Pauldrons, First Gold", "shoulder", "of the Champion", _a("plate"), S), ("Band Nobody'd Seen Before", "ring", "of the Invoker", None, I)],
    "The Guest Who Stayed On": [("Dancing Shoes, Forty Years In", "feet", "of the Monkey", _a("leather"), A), ("Orange-Blossom Circlet", "head", "of the Restorer", _a("cloth"), H), ("Cake Knife", "main_hand", "of the Tiger", _w("dagger"), A), ("Sash From the Top Table", "waist", "of the Champion", _a("plate"), S)],
    "Old Wednesday": [("Fang That Bit a Lamp Out", "main_hand", "of the Champion", _w("axe_1h"), S), ("Clock-Off Cape", "back", "of the Invoker", _a("cloth"), I), ("Pelt of the Dark Shift", "chest", "of the Tiger", _a("leather"), A), ("Lamp-Peg Rod", "two_hand", "of the Prophet", _w("staff"), H)],
}
LORE = {
    QUARRY: "They started with last spring, and it sold. So they went down a bit. Each step's an older evening than the one above it, and the older they are the better they keep, and there's a lord in Aurelion who'll pay four hundred gold for anything with green in it. They've been at it for six years. In the autumn they came to a band that hadn't got any color, and it didn't stop when they stopped.",
    CUT: "Two people got married here, forty years ago, in the last week of a good summer. It was one of the finest evenings that there's ever been. It lay in the hill with the rest of them, and it did nobody any harm. Then somebody put a pick through it, looking for something to sell, and the music started up again where it had left off.",
    SHIFT: "The company's first shaft went in from the east side. It was no good, there was too much gray in it, and they'd have shut it on the Thursday. The Wednesday shift went down at six with eleven lamps. The dark was only ankle deep then. They all came home, and they'd every one of them left the lamp behind, and none of them would say why.",
    "Gangmaster Ulick Sorrell": "He can look at a hill and tell you to the inch where the money is. He hasn't been wrong about a gold yet. He was born in Ocaso, up behind the north tower, and there's a stripe that's his by rights. He dug it out himself, in the second year. He says that he got a fair price for it.",
    "The Afternoon, Let Out": "It isn't an evening at all, and that was the trouble with it. It got in by mistake. There'd been a day when the sun simply wouldn't go down, and everybody was too hot to complain, and some of the afternoon settled along with the rest. It's been shut up in the dark for two hundred years, and it's got a great deal of afternoon left to do.",
    "The Riddling Engine": "You put a ton of hillside in at the top. It shakes it, and it goes on shaking it, and what comes through the last sieve would fit in a teacup, and it's worth more than the engine. Nobody's told it what counts as hillside. It had the foreman's lunch, and his chair, and after that they put a rail up.",
    "Lady Honoria Ashlar": "She's got two hundred and six of them, in a long room with the shutters closed. She'll open one after dinner. Her guests say how lovely, and they go home. She's never told any of them that she can't see color. She was born without it. She buys what other people cry at, and she sits there in the dark with the lid off, and she waits.",
    "The Night Underneath": "Before there was ever an evening, there was this. It wasn't waiting for anything. Then something bright went down behind a hill for the very first time, and it landed on top, and that was the end of having the place to itself. It isn't wicked, and it doesn't hate you. It's only that nobody's ever asked it in.",
    "The Very First Evening": "Nobody'd seen one. There wasn't anybody to see it, there was only a hill, and some grass, and the light going over sideways. It didn't know what color it ought to be, so it tried all of them. Every one that's come since has been a bit more sensible.",
    "The Guest Who Stayed On": "Nobody could say whose side she was on. The bride's people thought that she was with the groom, and the groom's lot thought that she'd come with the band. She danced every dance. At the end of it the lamps were going out, and they were stacking the chairs, and she said, 'Oh, not yet.' And it wasn't.",
    "Old Wednesday": "It was only a dark place at the back of the shaft, about as big as a dog. The men used to throw it a bit of their bread. It's had nobody to talk to since the Wednesday, and it's put on some size, and it still gets up when it hears boots. It thinks that you've come on shift.",
}
TOWN = dict(
    map=TW, inn="arr_innkeeper", trainers={"arr_weaver": ["tailoring"], "arr_orc": ["mining"], "arr_tauren": ["herbalism"], "arr_undead": ["alchemy"]},
    box=("mailbox_arr_innkeeper", (97, 93), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. There's a finger's depth of pink dust on the top of it, and somebody's drawn a smiling sun."),
    vendors={
        "arr_innkeeper": ("Innkeeper Fermina Olloa", "human", "female", 33, "down", 23, False, ["meal_river_fish", "drink_spring_flask", "spiced_stew", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You'll want the bench on the west side, everybody does. We put the chairs out at five. It used to be six. You sit there with a glass of something, and it comes down on your sleeves, and you don't brush it off until it's finished. I can bind your hearth here, if you'd like to see another one tomorrow."),
        "arr_shop": ("Basilio Crane, Jars and Lids", "human", "male", 36, "left", 23, False, ["healing_potion_greater", "mana_potion_greater", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "I sell the jars. I don't sell what goes in them. You go up the hill and get your own, a spoonful, off your own stripe, and you put the lid on tight. It'll light a room for an hour, and it'll be that evening while it lasts. That's how it's always been done. It was never supposed to be by the ton."),
        "arr_smith": ("Thudra Kettlebrow, Smith", "dwarf", "female", 9, "left", 23, True, ["whetstone", "flux_weak", "coal"],
                      "It gets in the forge, and it comes out in the steel. I made a gate last month, and it's got a sunset in it from one end to the other. I'd only been asked for black. She cried when she saw it, so I've put the price up."),
    },
    people={
        "arr_mayor": ("Mayor Ines Corvalan", "human", "female", 40, "down", "You've come up through the Doorstep, I can see it on your knees. The pink's from Thursday. I'm sorry that you've found us like this, we're usually a cheerful town, and we usually get a good deal more of the afternoon. Did you notice what time it got dark?"),
        "arr_reader": ("Leopoldo Varga, Who Reads the Hills", "human", "male", 47, "right", "Come round to this side, you're standing in my light, and there isn't as much of it as there was. Do you see that thin blue one, with the two reds on top of it? That's a flood, and that's the week when everybody made it up with their brothers. I'll read you anything on that hill. It's the last six years that I can't make out."),
        "arr_weaver": ("Nieves Mamani, Weaver", "human", "female", 29, "right", "We've got a mountain like this at home, behind Ausangate. My grandmother called it the one with the belt on. The visitors come up with their telephones, and they're out of breath, and they stand there. I was taking the alpacas over the top, and there was some fog. I came down on this side. I looked at the hills and I thought, 'Good, I'm nearly home.'"),
        "arr_orc": ("Gorzha, Early Watch", "orc", "female", 24, "left", "They gave me the evening watch, since I'd said that I liked the evenings. It was from six until eight. I had a chair and a pipe. It's from three now, and next week they'll want me straight after lunch. I don't smoke the pipe any more. It shows them where I am."),
        "arr_undead": ("Philippa Stiles, Late of Brill", "forsaken", "female", 11, "left", "Twenty-two years I sat out on the step in Brill, every evening, with my knitting. There was only the one that I didn't see the end of. They tell me that they all come down here, from everywhere, sooner or later. So I've come to have a look for it. I'd like to know how it finished."),
        "arr_tauren": ("Hawatu, Who Walks the Tops", "tauren", "male", 26, "right", "Go barefoot, if you can bear it. The old ones are cool, and the new one's warm, and if you go up slowly then you can feel the years change under your heel. My people say that the sun goes down to sleep in the earth. I'd always thought that it was a way of talking."),
        "arr_boy": ("Teo Olloa, Learning It", "human", "male", 18, "down", "I'm learning to read. I don't mean books, I can do books. I mean that. Leopoldo's teaching me, and he says that I've got the eye for it, but I'm no good at the dates. There isn't anybody else who wants to, and he's seventy-nine. I've done the sum, and I've got to learn eleven years a week."),
        "arr_widow": ("Amparo Ibarra", "human", "female", 45, "left", "You'll have seen it, if you came along the west side. It was the wide gold one, about as high as my shoulder, with a pink edge to it. That was ours. We used to walk out and sit against it, on the day. I still do. I take a cushion. There isn't anything to lean on now, there's only the hole."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"arr_blue", "arr_undated", "arr_row", "arr_year", "arr_sieves", "arr_dark"}
ELSEWHERE = {
    "arr_blue": ("arrebol", TW.NPCS["blue"], ("Edda Marlowe, Storm-Reader", "human", "female", 22, "up", "There are seven of them, do you see? They're all that same cold green, and there's a line of white in between. That's seven nights running that the sun went down under a storm, and it came up clear every morning. Nobody'd write that down in a book. They'd say that you were making a pattern of it.")),
    "arr_undated": ("arrebol", TW.NPCS["undated"], ("Lucan Threadgold, Unpublished", "gnome", "male", 16, "up", "I have a theory that it goes back nine thousand years. I've another theory that it's upside down. I came here for a fortnight in order to settle it, and I've sent for my winter things. These are the ones that nobody's read, you know. There isn't a name on any of them. I find that I've started taking my hat off.")),
    "arr_row": ("arrebol", TW.NPCS["row"], ("Wilf Tanner, Off the Crew", "human", "male", 23, "left", "I've handed my pick in. You needn't look at me like that, I've done it myself, in the shaving mirror. It's good pay, and it's indoors, more or less. I've cut the birthdays out of half this valley, and I never thought about it, I only thought about the thickness. Then I opened one up, and there was somebody singing in it.")),
    "arr_year": ("arrebol", TW.NPCS["year"], ("Hettie Achterberg, Sweeping", "human", "female", 44, "left", "It's three hundred and sixty-five, and I've counted them. It's the whole of the one year, with the top dusted off so that you can see it. I do from the corner up to the Midwinter feast before my dinner, and I do the spring after. It's got to be a soft brush. If you lean on it then you'll have somebody's anniversary off.")),
    "arr_sieves": ("arrebol", TW.NPCS["sieves"], ("Ximena Quispe, Sifter", "human", "female", 20, "down", "We used to do one basket each. You'd shake out the grit, and you'd keep the shine, and there'd be enough for the feast lamps, and you'd put the rest back up on the hill. Then the company put in the big pans. They run them all night. It doesn't get a chance to settle, and it gets up, and it walks about. I'd be in a temper as well.")),
    "arr_dark": ("arrebol", TW.NPCS["dark"], ("Ivor Blacklamp", "dwarf", "male", 21, "right", "Stop there. Put your toe on that line, and don't go over it. That's where it's got to this morning. I've a peg in the ground for yesterday, and it's forty feet behind me, in the dark, and I'm not going back to fetch it. I was a miner for sixty years. I know what a dark place is like. This isn't a dark place. It's the dark, and it's come out for a walk.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
CACHES = {LAND: (4, 23)}
FOUND = {
    "glade": ["The gap's no wider than your shoulders. Then you're through, and there's a round hollow with stripes going all the way up it, and one small bench.", "Somebody's got a garden in here. There are nine pots, and every one's got a different year painted round it.", "It's cool in here, and it's quiet, and the dust comes down through a crack in the top, very slowly, and it never stops."],
    "behind": ["It's been pushed in under the overhang, and a week of evenings has come down on top of it. You blow, and there's a buckle.", "There's a fox-hole behind the rock, and whoever hid this had longer arms than a fox."],
    "island": ["You can see the whole country from up here, with all of its stripes. Somebody else has sat in this exact place. There's a dip.", "It's one step, cut in the rock, and it doesn't go up to anything. It's just the right height for watching from."],
}
from tools.arrebol_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
