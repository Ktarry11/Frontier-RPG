"""
Erythra (27-30), with the town of Emberley, the Warmworks and two caves. Only for somebody who's prestiged five times. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_erythra.py and
handbuilt_home_erythra_deeps.py, the fights are combat/encounters/erythra.py, the quests are tools/erythra_quests.py, and the plan is docs/erythra_brief.md.

THE STORY. The snow's red and it's warm, and it keeps the winter off a whole valley. It falls in a slow beat, and people tell the time by it. Sometimes it stops. They call that a Hold. The cold comes in, and everybody counts, and then there's one crack of dry thunder out of a clear sky, and it
starts again. A company's come to cut the warm out and sell it, and where they've cut, the white's come up. The Holds are getting longer, and nobody can say if it's the company's doing. The company's stopped, and the town shares out what it's got, and they sit through the longest one there's been.

WHAT NOBODY KNOWS. Why it snows. They call it weather.
"""
from tools import handbuilt_home_erythra as TW

KEY, PREFIX = "erythra", "ery"
LAND = "Erythra"
WORKS, FLUE, CELLAR = "The Warmworks", "The Long Flue", "The Cold Cellar"
PARENT, DEEPS = LAND, "handbuilt_home_erythra_deeps"
OPEN = {LAND: "handbuilt_home_erythra"}
ZONE_LEVELS = {LAND: [27, 30], WORKS: [29, 30], FLUE: [27, 28], CELLAR: [28, 29]}
QUEST_MAPS = {"undelivered": ("tools.handbuilt_home_undelivered", "START", None)}
REWARD_START = 311


def _m(template, lo, hi, sprite, shape, school, names, where=LAND, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Driftfoot Hare": _m("beast_fast", 27, 28, "ey_hare", "beast", "physical", ["Both Back Feet", "Bites", "Goes Under"]),
    "Madder Wolf": _m("beast_fast", 27, 28, "ey_wolf", "beast", "physical", ["Bites Low", "Snow in Its Coat", "Comes Round Behind"]),
    "Emberley Fox": _m("beast_fast", 27, 28, "ey_fox", "beast", "fire", ["Warm Teeth", "Brush", "Pounces Through the Crust"]),
    "Rustback Beetle": _m("vermin_sneaky", 27, 28, "ey_beetle", "beast", "nature", ["Horn", "Rust", "Turns You Over"]),
    "Undersnow Mole": _m("beast_large", 27, 28, "ey_mole", "beast", "physical", ["Digging Claw", "Comes Up Underneath", "Shoves"]),
    "Snow-Light Moth": _m("beast_fast", 28, 29, "ey_moth", "beast", "arcane", ["Dusty Wings", "In Your Face", "Follows the Lamp"]),
    "Sunk Wood Owl": _m("beast_fast", 28, 29, "ey_owl", "beast", "physical", ["Talons", "No Sound at All", "Drops"]),
    "Sunk Wood Stag": _m("beast_large", 28, 29, "ey_stag", "beast", "physical", ["Antlers", "Stamps", "Red to the Knees"]),
    "Rose Bear": _m("beast_large", 28, 29, "ey_bear", "beast", "physical", ["Swats", "Leans on You", "Woken Up Too Soon"]),
    "Drift That Got Up": _m("elemental_bruiser", 29, 30, "ey_drift", "warrior", "fire", ["Falls on You", "Heavy", "Packs Down"]),
    "Slow Melt": _m("elemental_caster", 29, 30, "ey_melt", "caster", "fire", ["Runs Down Your Neck", "Warm Water", "Finds the Gap in Your Boots"]),
    "White-Edge Wolf": _m("beast_fast", 28, 29, "ey_white_wolf", "beast", "frost", ["Cold Teeth", "Runs You Out on the Ice", "Waits"]),
    "Stag Gone White": _m("beast_large", 29, 30, "ey_white_stag", "beast", "frost", ["Antlers Like Glass", "Kicks", "Doesn't Blink"]),
    "What Comes Up White": _m("elemental_caster", 29, 30, "ey_white_walker", "caster", "frost", ["Hard Frost", "Splits", "Gets In at the Door"]),
    "The Fox That Went Over": _m("beast_fast", 28, 28, "ey_rare_fox", "rare", "frost", ["Cold Brush", "Looks Back at You", "Bites and Lets Go", "Wants You to Follow"], mult=1.7),
    "Grandmother Russet": _m("beast_large", 29, 29, "ey_rare_bear", "rare", "physical", ["Old Paw", "Sits on You", "Deep Growl", "Wants Her Den Back"], mult=1.7),
    "The First Shovel": _m("elemental_bruiser", 30, 30, "ey_rare_engine", "rare", "fire", ["Bent Scoop", "Leaks", "Still Digging", "Doesn't Know the Way Home"], mult=1.8),
    # ---------------------------------------------------------------- the Warmworks
    "Company Shoveler": _m("elemental_bruiser", 29, 30, "ey_shoveller", "warrior", "physical", ["Shovel", "Load", "Doesn't Stop for You"], WORKS),
    "Press-Hand": _m("humanoid_warrior", 29, 30, "ey_presser", "warrior", "physical", ["Tongs", "Lamp Oil", "Paid by the Block"], WORKS),
    "Steam Off the Press": _m("elemental_caster", 29, 30, "ey_melt", "caster", "fire", ["Scalds", "Hisses", "Can't Get Out"], WORKS),
    "White in the Works": _m("elemental_caster", 29, 30, "ey_white_walker", "caster", "frost", ["Hard Frost", "Splits", "Came In Under the Door"], WORKS),
    "Foreman Nix Brisk, Paid by the Ton": _m("humanoid_warrior", 30, 30, "ey_boss_foreman", "boss", "physical", ["Clipboard", "Pistol", "Shouts the Odds"], WORKS, 2.5),
    "The Big Shovel": _m("elemental_bruiser", 30, 30, "ey_boss_shovel", "boss", "physical", ["Saw Blade", "Other Saw Blade", "Full Steam"], WORKS, 2.5),
    "The White That Got In": _m("elemental_caster", 30, 30, "ey_boss_white", "boss", "frost", ["Bites Clean Through", "Cold Off Its Back", "Makes Itself at Home"], WORKS, 2.6),
    "Madam Merrick, Who Owns the Warm": _m("humanoid_caster", 30, 30, "ey_boss_madam", "boss", "frost", ["Cold Look", "Small Print", "Pulls Her Furs Round Her"], WORKS, 2.6),
    "What They Pressed": _m("elemental_bruiser", 30, 30, "ey_boss_pressed", "boss", "fire", ["Hot Hand", "Sticks to You", "Wants to Be Snow"], WORKS, 2.8),
    "The Knock": _m("elemental_caster", 30, 30, "ey_boss_knock", "boss", "nature", ["Bright", "Loud", "Bright Again"], WORKS, 2.7),
    # ---------------------------------------------------------------- the caves
    "Moth in the Flue": _m("beast_fast", 27, 28, "ey_soot_moth", "beast", "shadow", ["Sooty Wings", "In Your Face", "All at Once"], FLUE),
    "Chimney Mole": _m("beast_large", 27, 28, "ey_soot_mole", "beast", "physical", ["Digging Claw", "Shoves", "Brings the Bricks Down"], FLUE),
    "Soot That Won't Settle": _m("elemental_caster", 28, 28, "ey_boss_soot", "boss", "shadow", ["Black Paw", "Cinders", "Goes Up Your Sleeve"], FLUE, 2.4),
    "Wolf in the Larder": _m("beast_fast", 28, 29, "ey_white_wolf", "beast", "frost", ["Cold Teeth", "Drags It Off", "Had the Hams"], CELLAR),
    "Frost on the Shelf": _m("elemental_caster", 28, 29, "ey_white_walker", "caster", "frost", ["Hard Frost", "Splits", "Creeps Along the Wall"], CELLAR),
    "Old January": _m("beast_large", 29, 29, "ey_boss_january", "boss", "frost", ["Tusk", "Weight", "Breathes on You"], CELLAR, 2.4),
}
HEAVY = {"Foreman Nix Brisk, Paid by the Ton": "Time and a Half", "The Big Shovel": "Takes the Whole Corner Off", "The White That Got In": "Shuts the Door Behind It", "Madam Merrick, Who Owns the Warm": "All of It, at Once", "What They Pressed": "Slumps Over You", "The Knock": "Right Overhead",
         "Soot That Won't Settle": "Whole Chimney of It", "Old January": "Sits Down"}
HEROIC_ONLY = ("The Knock",)
TABLES = {
    LAND: {"open_zone": {"Madder Wolf": 3, "Emberley Fox": 4, "Driftfoot Hare": 3, "Rustback Beetle": 2, "Undersnow Mole": 2}, "subzones": {
        "Emberley": None, "The Thickfall": {"Drift That Got Up": 5, "Slow Melt": 4}, "The Sunk Wood": {"Sunk Wood Stag": 4, "Sunk Wood Owl": 4, "Snow-Light Moth": 3, "Grandmother Russet": 0}, "The Link": {"Rustback Beetle": 6, "Undersnow Mole": 3},
        "The Treetops": {"Rose Bear": 4, "Undersnow Mole": 2, "Driftfoot Hare": 2}, "Old Harrow": {"Snow-Light Moth": 5, "Sunk Wood Owl": 2, "Rose Bear": 2}, "The White Edge": {"White-Edge Wolf": 5, "Stag Gone White": 3, "The Fox That Went Over": 0},
        "The Takings": {"What Comes Up White": 6, "Stag Gone White": 2, "The First Shovel": 0}}},
}
_N = {"herb_kingsblood": 3, "herb_wild_steelbloom": 2, "herb_liferoot": 2, "ore_iron": 4, "ore_silver": 1, "ore_mithril": 1}
NODES = {"erythra": {"slots": 24, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Fox That Went Over": [("Fur Collar, Half and Half", "neck", "of the Tiger", None, A), ("Hood That Went White", "head", "of the Prophet", _a("cloth"), H), ("Foxfoot Boots", "feet", "of the Monkey", _a("leather"), A), ("Snow-Blind Links", "chest", "of the Eagle", _a("mail"), Y)],
    "Grandmother Russet": [("Russet Hide Mantle", "shoulder", "of the Tiger", _a("leather"), A), ("Den-Mother's Maul", "two_hand", "of the Champion", _w("mace_2h"), S), ("Bearskin, Well Slept In", "back", "of the Defender", _a("cloth"), S), ("Honey-Stained Cuffs", "wrist", "of the Prophet", _a("cloth"), H)],
    "The First Shovel": [("Scoop Off the First Shovel", "off_hand", "of the Defender", _w("shield"), S), ("Rivet-Backed Gloves", "hands", "of the Eagle", _a("mail"), Y), ("Axle With a Bend in It", "main_hand", "of the Champion", _w("mace_1h"), S), ("Pressure Gauge Ring", "ring", "of the Sorcerer", None, I)],
    "Foreman Nix Brisk, Paid by the Ton": [("Brisk's Pistol", "ranged", "of the Hunt", _w("gun"), A), ("Hard Hat With the Horns On", "head", "of the Champion", _a("plate"), S), ("Tally-Man's Belt", "waist", "of the Eagle", _a("mail"), Y), ("Stub of Red Pencil", "ranged", "of the Invoker", _w("wand"), I)],
    "The Big Shovel": [("Half a Saw Blade", "two_hand", "of the Champion", _w("axe_2h"), S), ("Boilerplate Leggings", "legs", "of the Defender", _a("plate"), S), ("Driver's Oily Vest", "chest", "of the Tiger", _a("leather"), A), ("Whistle Chain", "neck", "of the Prophet", None, H)],
    "The White That Got In": [("Splinter Off Its Back", "main_hand", "of the Tiger", _w("dagger"), A), ("Rimed Handwraps", "hands", "of the Sorcerer", _a("cloth"), I), ("Cold-Cracked Girdle", "waist", "of the Champion", _a("plate"), S), ("Draft Under the Door", "back", "of the Invoker", _a("cloth"), I)],
    "Madam Merrick, Who Owns the Warm": [("Merrick's Red Furs", "shoulder", "of the Restorer", _a("cloth"), H), ("Walking Cane of the Company", "two_hand", "of the Invoker", _w("staff"), I), ("Gloves She Kept On", "hands", "of the Tiger", _a("leather"), A), ("Ring for Each Good Winter", "ring", "of the Eagle", None, X)],
    "What They Pressed": [("Lid of the Press", "off_hand", "of the Defender", _w("shield"), S), ("Robe With the Warm Left In", "chest", "of the Prophet", _a("cloth"), H), ("Red-Hot Tongs", "main_hand", "of the Champion", _w("axe_1h"), S), ("Mail From the Bottom of the Vat", "legs", "of the Eagle", _a("mail"), Y)],
    "The Knock": [("Bow of the Clear Sky", "ranged", "of the Hunt", _w("bow"), A), ("Helm That Rings", "head", "of the Champion", _a("plate"), S), ("Hem of Dry Thunder", "legs", "of the Sorcerer", _a("cloth"), I), ("Nine-Count Band", "ring", "of the Prophet", None, H)],
    "Soot That Won't Settle": [("Sweep's Long Brush", "two_hand", "of the Invoker", _w("staff"), I), ("Hood, Black Both Sides", "head", "of the Tiger", _a("leather"), A), ("Cinder-Holed Cloak", "back", "of the Prophet", _a("cloth"), H), ("Andiron", "main_hand", "of the Champion", _w("mace_1h"), S)],
    "Old January": [("January's Short Tusk", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Winter-Store Greaves", "feet", "of the Defender", _a("plate"), S), ("Mail Hung Up With the Hams", "shoulder", "of the Eagle", _a("mail"), Y), ("Candle for the Eleven Steps", "off_hand", "of the Restorer", None, H)],
}
LORE = {
    WORKS: "There's a yard, and there's a press, and it runs day and night. They cut the snow out in blocks, and they squeeze it, and what comes out goes into a blue tin about as big as your fist. You put one in a cradle, and it'll keep a baby warm until the spring. It says so on the lid, and it's true.",
    FLUE: "Every house in Old Harrow had a fire in it, and they all went into the one chimney, since it was cheaper on bricks. When the snow came up over the roofs they put another yard on the top of it, and then another. There were ninety feet of it when it went over. There are still fires in some of those houses.",
    CELLAR: "They dug it in the days when it was only an ordinary valley, and it snowed white. You'd put your apples in, and your hams, and a block or two of ice off the pond, and shut the door on it. When the red snow came nobody needed a cold cellar. They'd shut the door, and they forgot what they'd left inside.",
    "Foreman Nix Brisk, Paid by the Ton": "He isn't a bad man to work for, if you're quick. He's got a daughter at a good school, and he's worked out what she costs him in tons. He knows that it's coming up white behind them. It's in the tally, in a column by itself, and it hasn't got a heading.",
    "The Big Shovel": "There used to be three men in it, and a boy to shout. Now there's only the one of them, and he can't hear anything, and he can't see over the front. If he's told to dig, then he digs. He dug through a wall on Tuesday, and there was a family behind it having their tea.",
    "The White That Got In": "It's what's under the red. It's been there all of this time, waiting, with a mountain of warm lying on top of it. They cut one block too many, and it put its head up through the hole. It's found a room with a good stout door, and it likes it.",
    "Madam Merrick, Who Owns the Warm": "She was born in Old Harrow, in the last white winter, before any of the red came down. There were two girls in one bed. In the morning there was only the one of them who woke up. She's got a fur for every year since, and she wears them all at once, and she's still cold.",
    "What They Pressed": "You can squeeze the warm out of a thing, but it doesn't stop belonging where it was. They've had a whole winter's snow through that press, and it's all gone down into the one vat, and it's thick, and it's red, and it's as hot as an oven. It wants to go back up and come down again. That's all it's ever done.",
    "The Knock": "It comes when the snow's stopped. You'll have counted, and you'll have got to forty, or to ninety, and there's one great crack out of a clear sky, and it starts falling again. Nobody minds it. They say, 'There it is,' and they pick up their knitting. It's a different matter when you're standing right underneath.",
    "Soot That Won't Settle": "It's what went up the chimney. It's had forty years of everybody's supper, and all of their letters that they didn't want to keep. Then the chimney fell over, and there wasn't any up for it to go to. It walks from one end to the other. It's looking for the sky.",
    "Old January": "He was a very small mammoth when he wandered in after the apples. They shut the door, and they didn't look. He's eaten everything in there, and he's lain down against the back wall, and he's got the last of the real winter in under his coat with him. He hasn't been warm for forty years. It's never crossed his mind.",
}
TOWN = dict(
    map=TW, inn="ery_innkeeper", trainers={"ery_orc": ["skinning", "leatherworking"], "ery_undead": ["alchemy"], "ery_tauren": ["herbalism"], "ery_runner": ["tailoring"]},
    box=("mailbox_ery_innkeeper", (96, 131), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. Somebody's knitted it a hat, and there's a small heap of red snow on the hat."),
    vendors={
        "ery_innkeeper": ("Innkeeper Leocadia Thorn", "human", "female", 34, "down", 28, False, ["meal_river_fish", "drink_spring_flask", "spiced_wine", "mushroom_broth", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Come in, and shake it off on the mat. You needn't bother with a fire, we've only got the one, and it's for looking at. Put your bed up against the north wall, it's got nine feet of snow on the other side of it, and you'll sleep like a baby. I can bind your hearth here, if you want."),
        "ery_shop": ("Casimir Dole, Dry Goods", "human", "male", 28, "left", 28, False, ["healing_potion_greater", "mana_potion_greater", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "It's all dry. That's the joke, and I've been making it for eleven years. I've got gloves that nobody's bought since my father's time. I'd sold four pairs by last Friday. I ought to be pleased about that, and I'm not."),
        "ery_smith": ("Brannoch Underhearth, Smith", "dwarf", "male", 14, "left", 28, True, ["whetstone", "flux_weak", "coal"],
                      "You'll never get a better quench than that stuff. You put a hot blade in it, and it doesn't scream, it sighs. I came here for a week to try it. My wife's sent me a letter asking which week I'd meant."),
    },
    people={
        "ery_mayor": ("Reeve Halsten Stroud", "human", "male", 44, "down", "You've noticed the snow, then. Everybody stands there like that, with their hand out. It's quite all right, it's only warm. It's been coming down for forty years, and there's not a soul in this valley who's had a chilblain. I'd be glad if somebody would tell me why it's started to stop."),
        "ery_bell": ("Nell Quaintance, Who Counts", "human", "female", 38, "right", "Two hundred and six, two hundred and seven. Don't talk to me yet, I'm nearly at the hour. That's done it. You can hear it if you listen, or you can sort of feel it. It comes down, and it waits, and it comes down. We don't have clocks. They'd only be wrong."),
        "ery_troll": ("Tez'kali, Warm at Last", "troll", "male", 12, "up", "I been cold since de boat, mon. Lordaeron cold, dat be de worst, it get in your teeth. Den I come t'rough a hole in a hill, an' I lie down, an' I don't get up for two days. Dey t'ought I was dead. I was *smilin'*. You try tellin' me to leave dis place."),
        "ery_orc": ("Urzoga, Night-Watch", "orc", "female", 31, "left", "There was nothing to watch here. That's why I took it. I had a chair. Now there are wolves on the north road, and they're the wrong color, and when it stops falling I can hear them coming down over the crust. I've put the chair away."),
        "ery_undead": ("Barnaby Mould, Who Can't Feel It", "forsaken", "male", 13, "left", "They tell me that it's lovely. I've had it described to me by some very good people. I stand out in it with my face turned up, like the rest of them, and I get wet. I keep the book, since I'm the only one here who can sit outside in a Hold with a pencil and not lose the hand."),
        "ery_tauren": ("Honaw Deepdrift", "tauren", "male", 19, "right", "There's a wood under your feet, and it's awake. It's had no sun for forty years. It's had red light, and it's had warm feet. The pines have put out flowers, and a pine doesn't do that. I tell them that they're doing very well."),
        "ery_runner": ("Jorunn Pask, Sledge-Driver", "human", "female", 24, "down", "I did the company's deliveries. I'll say so before somebody else does. It was good money, and I liked the dogs. I'd take the tins down through the hill to Postmark, and they'd be standing there in the road with their hands out. I thought that I was doing something nice. I was, that's what makes me so cross."),
        "ery_widow": ("Old Mrs. Harrowgate", "human", "female", 46, "left", "I'm from the village. I don't mean this one, dear, I mean the one that's under. We'd gone to bed in our own house, and we got up in the morning, and it was dark, and my husband opened the front door, and it was all red. He said, 'Well, it's warm.' He put the kettle on."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"ery_fall", "ery_wood", "ery_link", "ery_harrow", "ery_edge"}
ELSEWHERE = {
    "ery_fall": ("erythra", TW.NPCS["fall"], ("Ondine Faraday, With a Bucket", "human", "female", 41, "left", "I measure it. I've got a bucket and a stick, and I've had a paper turned down by three universities. It falls hardest here, right here, and it doesn't matter which way the wind's blowing. The rest of it lies round this place in rings. You can count them, like a tree.")),
    "ery_wood": ("erythra", TW.NPCS["wood"], ("Cuthbert Lisle, Lamplighter", "human", "male", 30, "right", "There used to be a path through here, with lamps on it, for the school. I still light them. There hasn't been a school for forty years, and I know that. But the owls have got used to it, and there's a stag that stands under the third one along, and I wouldn't like to be the one to tell him.")),
    "ery_link": ("erythra", TW.NPCS["link"], ("Gorrim Slagpick, Scrap and Salvage", "dwarf", "male", 27, "right", "Do you see that? You're looking at more good iron than there is in all of Ironforge, and it's in one piece, and I can't shift it. I've been at it for two years. I've broken forty saws. I don't know who made it. I don't know what you'd *want* it for. It came down in the night, the winter that the snow turned, and it broke every window in the valley.")),
    "ery_harrow": ("erythra", TW.NPCS["harrow"], ("Ysolde Finnegan, Chimney-Keeper", "human", "female", 19, "left", "Mind where you're walking, that's a roof. There are eleven houses under here, and there's somebody still at home in six of them. They like it. They've got a ladder up the inside of the chimney. I go round in the morning, and I knock on the pots, and somebody knocks back.")),
    "ery_edge": ("erythra", TW.NPCS["edge"], ("Ranger Sunniva Holt", "human", "female", 33, "up", "This is where it stops. It's red here, and it's white there, and you can stand with a foot on each. I put a stake in along the line every spring, so that I'd know. That one's this year's. That's last year's, over there, forty yards behind us. It's never come in before.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
CACHES = {LAND: (4, 28)}
FOUND = {
    "glade": ["The drift's hollow. You put your boot through it, and you're standing in a pine wood about as big as a kitchen, and everything's gone quiet.", "There's a bench in here, and a lamp, and somebody's left a book on the bench with a leaf in it.", "It's a dry stone hut with the snow right over the top of it. The hearth's cold, and it's as warm as toast."],
    "behind": ["It's down in the hollow round the trunk, where the snow doesn't reach. A fox has been sleeping on it.", "Somebody buried this, and they put a stick in to mark the place, and then it snowed for another nine years."],
    "island": ["You lie back in it. It comes down on your face, and it stops, and it comes down. You could stay here for a good while, and by the look of that hollow somebody has.", "Somebody's made a snow angel here, and somebody a good deal smaller has made one next to it."],
}
from tools.erythra_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
