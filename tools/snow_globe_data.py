"""
The Glass Vale (6-9) and the Giant's Hall (8-11), with the village of Little Flurry, the Cat and two caves. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_snow_globe.py,
handbuilt_home_mantelpiece.py and handbuilt_home_snow_globe_deeps.py, the fights are combat/encounters/snow_globe.py, the quests are tools/snow_globe_quests.py, and the plan is
docs/snow_globe_brief.md.

THE STORY. An old giant called Torm built a valley, and he put a dome of rune-glass over it, and he carved forty people to live in it. It was for his wife, Eydis. It hangs on chains in his hall. Once a year, at midnight at
midwinter, he gets up out of his chair, and he winds the clock, and he gives the cat her fish, and he takes hold of the chains and gives the valley the one gentle tip, so that it snows. This year the clock stopped at a quarter to
twelve, so it's never got to be midnight, and he's still asleep. The cat knows what comes next, so she's been trying to do it herself. She's also got a burr between her shoulders, and she can't reach it.
"""
from tools import handbuilt_home_snow_globe as TW

KEY, PREFIX = "snow_globe", "sgl"
GLOBE, SHELF = "The Glass Vale", "The Giant's Hall"
CAT, NUT, CRACKER = "The Great Cat's Den", "The Walnut", "The Midwinter Chest"
PARENT, DEEPS = SHELF, "handbuilt_home_snow_globe_deeps"
PARENTS = {NUT: GLOBE}
OPEN = {GLOBE: "handbuilt_home_snow_globe", SHELF: "handbuilt_home_mantelpiece"}
ZONE_LEVELS = {GLOBE: [6, 9], SHELF: [8, 11], CAT: [9, 11], NUT: [6, 8], CRACKER: [8, 10]}
QUEST_MAPS = {}
REWARD_START = 229


def _m(template, lo, hi, sprite, shape, school, names, where=GLOBE, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Glass Vale
    "Loose Snowflake": _m("elemental_caster", 6, 8, "lattice_grown_1", "caster", "frost", ["One Point", "Six Points", "Down Your Collar"]),
    "Snowman With Ideas": _m("elemental_bruiser", 7, 9, "yeti_1", "bruiser", "frost", ["Pats You Flat", "Rolls a Bit Bigger", "Borrows Your Hat"]),
    "Robin Off a Card": _m("beast_fast", 6, 8, "vy_war_bird", "beast", "physical", ["Puts His Chest Out", "Pecks", "Was Here First"]),
    "Squirrel With a Grudge": _m("beast_fast", 6, 8, "cs_canopy_squirrel", "beast", "physical", ["Throws a Bauble", "Up Your Trouser Leg", "Chatters at You"]),
    "Draft Through the Crack": _m("elemental_caster", 7, 9, "sk_gust_sprite", "caster", "nature", ["Whistles", "Lifts You an Inch", "Smells of Dinner"]),
    "The Snowman Who Ate the Carrot": _m("elemental_bruiser", 9, 9, "yeti_2", "rare", "frost", ["Looks at Your Nose", "Has a Nibble", "Two Coal Eyes", "Wants Another"], mult=1.7),
    "The Fairy Off the Top of the Tree": _m("elemental_caster", 9, 9, "cs_goldleaf_sprite", "rare", "arcane", ["Glitters at You", "On One Leg for Fifty Years", "Pudding", "Still Smiling"], mult=1.7),
    # ---------------------------------------------------------------- the Giant's Hall
    "Dust Bunny": _m("beast_fast", 8, 10, "cs_meadow_hare", "beast", "physical", ["Up Your Nose", "Breeds", "Goes Under Something"], SHELF),
    "Tin Soldier, Wound Up": _m("humanoid_warrior", 9, 11, "noble_armoured", "warrior", "physical", ["Left", "Right", "About Turn, Into You"], SHELF),
    "Ember That Hopped Out": _m("elemental_caster", 8, 10, "elemental_fire_1", "caster", "fire", ["Pop", "On Your Sock", "Glows When You Blow on It"], SHELF),
    "Moth at the Candle": _m("beast_fast", 8, 10, "cs_wither_moth", "beast", "nature", ["Bats About", "Dusty Wings", "Can't Help It"], SHELF),
    "Mouse With a List": _m("humanoid_rogue", 9, 11, "rat_plague_2", "beast", "physical", ["Squeaks", "Takes Your Cheese", "Ticks You Off"], SHELF),
    "The Spider in the Clock": _m("beast_large", 11, 11, "spider_3", "rare", "nature", ["Spins", "Grabs the Minute Hand", "Wraps You for Later", "All the Time in the World"], SHELF, 1.7),
    "The Cuckoo Who's Never Been Let Out": _m("beast_fast", 11, 11, "cs_clockwork_owl", "rare", "physical", ["Cuckoo", "Cuckoo, Again", "Bonk", "Thirteen O'Clock"], SHELF, 1.7),
    # ---------------------------------------------------------------- the Cat
    "Cat Flea": _m("beast_fast", 9, 10, "st_bark_beetle", "beast", "physical", ["Jumps", "Bites", "Jumps Again"], CAT),
    "Hooked Burr": _m("elemental_bruiser", 9, 11, "cs_thorn_bramble", "bruiser", "nature", ["Hooks In", "Sticks", "Digs"], CAT),
    "Cold Draft": _m("elemental_caster", 10, 11, "elemental_air_3", "caster", "nature", ["Gets Down Your Neck", "Whistles", "Blows the Lamp Out"], CAT),
    "Wall Rat": _m("beast_fast", 11, 11, "rat_plague_1", "beast", "shadow", ["Bites Your Ankle", "Runs Up the Wall", "Drops on You"], CAT),
    "The Old Flea": _m("beast_large", 9, 9, "st_beetle_mother", "boss", "physical", ["Jumps on You", "Bites Deep", "Has a Good Drink"], CAT, 2.2),
    "The Bell She Lost": _m("elemental_bruiser", 10, 10, "um_tolling_bell", "boss", "physical", ["Tinkle", "Rolls Off", "Gives You Away"], CAT, 2.3),
    "The Burr in Her Side": _m("elemental_bruiser", 11, 11, "um_old_mother_thistle", "boss", "physical", ["Hooks In", "Digs a Bit Deeper", "Likes It Here"], CAT, 2.5),
    "The Rat She Never Caught": _m("beast_large", 11, 11, "rat_plague_2", "boss", "physical", ["Is Bigger Than You'd Think", "Gets Away", "Turns Round"], CAT, 2.5),
    # ---------------------------------------------------------------- the caves
    "Weevil in Residence": _m("beast_fast", 6, 7, "cs_heartwood_beetle", "beast", "physical", ["Chews", "Has Paid Up to March", "Slams the Door"], NUT),
    "Bit of Shell": _m("elemental_bruiser", 6, 8, "st_pumice_golem", "bruiser", "physical", ["Sharp Side", "Curved Side", "Under Your Bare Foot"], NUT),
    "The Nutcracker, Off Duty": _m("humanoid_warrior", 8, 8, "dm_warpwood_crusher", "boss", "physical", ["Clack", "Pulls His Own Lever", "Shows You His Teeth"], NUT, 2.1),
    "Paper Hat, Torn": _m("elemental_caster", 8, 9, "cs_quillwing", "caster", "physical", ["Comes Down Over Your Eyes", "Rustles", "Too Small for You"], CRACKER),
    "Snap That Didn't Go Off": _m("elemental_caster", 8, 10, "cs_spark_imp", "caster", "fire", ["Fizz", "Wait for It", "Snap"], CRACKER),
    "The Joke That Nobody Got": _m("elemental_bruiser", 10, 10, "cs_page_golem", "boss", "physical", ["Knock, Knock", "Explains Itself", "Tells It Again, Louder"], CRACKER, 2.2),
}
HEAVY = {"The Old Flea": "Lands on You From the Rafters", "The Bell She Lost": "Dong", "The Burr in Her Side": "All of Its Hooks", "The Rat She Never Caught": "It's Behind You", "The Nutcracker, Off Duty": "Shuts His Mouth", "The Joke That Nobody Got": "The Punchline"}
HEROIC_ONLY = ("The Rat She Never Caught",)
TABLES = {
    GLOBE: {"open_zone": {"Loose Snowflake": 4, "Robin Off a Card": 3, "Squirrel With a Grudge": 3}, "subzones": {
        "Little Flurry": None, "The Giant's Stair": None, "The Pines": {"Robin Off a Card": 6, "Squirrel With a Grudge": 4}, "The Hill": {"Snowman With Ideas": 6, "Loose Snowflake": 3, "The Snowman Who Ate the Carrot": 0}, "The Pond": {"Squirrel With a Grudge": 5, "Loose Snowflake": 4},
        "The Deep Drifts": {"Draft Through the Crack": 7, "Snowman With Ideas": 3}, "The Top of the Glass": {"Loose Snowflake": 6, "Robin Off a Card": 3, "The Fairy Off the Top of the Tree": 0}}},
    SHELF: {"open_zone": {"Dust Bunny": 5, "Moth at the Candle": 3}, "subzones": {
        "Quarter To": None, "The Clock": {"Mouse With a List": 6, "The Spider in the Clock": 0}, "The West Aisle": {"Dust Bunny": 5, "Mouse With a List": 4}, "The East Aisle": {"Tin Soldier, Wound Up": 7, "Dust Bunny": 2}, "The Hearth": {"Ember That Hopped Out": 8, "Dust Bunny": 2},
        "The Furs": {"Dust Bunny": 5}, "The Long Shelf": {"Moth at the Candle": 6, "Dust Bunny": 4, "The Cuckoo Who's Never Been Let Out": 0}}},
}
_N = {"ore_copper": 5, "ore_tin": 1, "herb_peacebloom": 5, "herb_silverleaf": 3, "herb_earthroot": 2, "wood_ashwood": 4}
NODES = {"glass_vale": {"slots": 22, "active_percent": 0.45, "table": _N}, "giants_hall": {"slots": 18, "active_percent": 0.45, "table": {**_N, "wood_ashwood": 7, "ore_tin": 3}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Snowman Who Ate the Carrot": [("Scarf That Held Him Together", "back", "of the Champion", _a("cloth"), S), ("Twig Arm", "two_hand", "of the Sorcerer", _w("staff"), I), ("Snow-Packed Mitts", "hands", "of the Defender", _a("plate"), S), ("Second-Best Hat", "head", "of the Tiger", _a("leather"), A)],
    "The Fairy Off the Top of the Tree": [("Wand With a Star on the End", "ranged", "of the Invoker", _w("wand"), I), ("Slightly Bent Wings", "back", "of the Restorer", _a("cloth"), H), ("Slippers of One Leg", "feet", "of the Prophet", _a("cloth"), H), ("Tinsel Belt", "waist", "of the Hunt", _a("mail"), A)],
    "The Spider in the Clock": [("Silk Off the Big Wheel", "legs", "of the Sorcerer", _a("cloth"), I), ("Minute Hand", "main_hand", "of the Champion", _w("sword_1h"), S), ("Eight Small Boots, Knotted", "feet", "of the Monkey", _a("leather"), A), ("Cogwheel Buckler", "off_hand", "of the Defender", _w("shield"), S)],
    "The Cuckoo Who's Never Been Let Out": [("Little Blue Door", "off_hand", "of the Eagle", _w("shield"), X), ("Spring-Loaded Jerkin", "chest", "of the Tiger", _a("leather"), A), ("Beak of the Thirteenth Hour", "main_hand", "of the Hunt", _w("dagger"), A), ("Chain Off the Weights", "neck", "of the Prophet", None, H)],
    "The Old Flea": [("Rent Book", "off_hand", "of the Invoker", _w("tome"), I), ("Spring-Heeled Shoes", "feet", "of the Hunt", _a("mail"), A), ("Sharp Little Straw", "main_hand", "of the Tiger", _w("dagger"), A), ("Landlord's Waistcoat", "chest", "of the Champion", _a("mail"), S)],
    "The Bell She Lost": [("Red Ribbon Collar", "neck", "of the Champion", None, S), ("Clapper, Muffled", "main_hand", "of the Defender", _w("mace_1h"), S), ("Hush-Lined Hood", "head", "of the Restorer", _a("cloth"), H), ("Gloves for Holding It Still", "hands", "of the Monkey", _a("leather"), A)],
    "The Burr in Her Side": [("Back-Scratcher", "two_hand", "of the Champion", _w("polearm"), S), ("Burr-Hook Pauldrons", "shoulder", "of the Defender", _a("plate"), S), ("Ginger Fur Trews", "legs", "of the Tiger", _a("leather"), A), ("Root of the Trouble", "main_hand", "of the Prophet", _w("mace_1h"), H)],
    "The Rat She Never Caught": [("Cloak With a Tail on It", "back", "of the Monkey", _a("cloth"), A), ("Whisker, as Long as a Lance", "two_hand", "of the Hunt", _w("polearm"), A), ("Very Large Round Ears", "head", "of the Sorcerer", _a("cloth"), I), ("Cheese She Never Sees", "ring", "of the Restorer", None, H)],
    "The Nutcracker, Off Duty": [("Lever Out of His Back", "main_hand", "of the Champion", _w("mace_1h"), S), ("Painted-On Jacket", "chest", "of the Defender", _a("plate"), S), ("Cotton-Wool Beard", "neck", "of the Invoker", None, I), ("Half a Walnut, Handled", "off_hand", "of the Eagle", _w("shield"), X)],
    "The Joke That Nobody Got": [("Punchline, Finally", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Paper Crown, Gold Side Out", "head", "of the Prophet", _a("cloth"), H), ("Tiny Set of Screwdrivers", "ring", "of the Monkey", None, A), ("Plastic Comb of Protection", "waist", "of the Eagle", _a("mail"), Y)],
}
LORE = {
    CAT: "The old giant's got a hunting cat, and she's fourteen, and she's ginger. She used to bring him home a bear. She sleeps behind his chimney now, where the bricks stay warm, and she'll let you walk right by her if you're small enough. There's a worn place on her back, where two people used to put their hands.",
    NUT: "It rolled in when the valley was tipped. It's been on the sideboard since the year before last, because nobody's got the teeth for it. There's a family of mice living in the left half, and they've never told him that they're there.",
    CRACKER: "You need two people. He puts it out every midwinter, by the clock, and he looks at it, and he puts it away again. The cat's had a go at it. It's got a hat in it, and a snap, and a very small set of screwdrivers.",
    "The Old Flea": "It's as big as a dog, because she's as big as a barn. It's been on her since she was a kitten, and it's had the best place for all of that time, and it's bitten every one of the others off it.",
    "The Bell She Lost": "The giant hung it on her so that the birds would have a chance. It's bronze, and there's a rune in it. It came off in the scraps, and it's been ringing itself ever since, and it wakes her up every time that she nods off.",
    "The Burr in Her Side": "It only wanted a lift. It got its hooks in, out in the garden, and it had a look round, and it was warm. It's put down roots. She's very patient about it, for somebody who's got a thorn bush growing between her shoulders.",
    "The Rat She Never Caught": "There's always one. She's sat by that hole every night for fourteen years. It's got a notch in its ear from the only time that she got close. It's nearly as old as she is, and it'd miss her.",
    "The Nutcracker, Off Duty": "He's got one lever, and one job, and a very fine jacket. He was put next to the nuts, and then he was put on top of the nuts, and nobody ever told him if he was supposed to be guarding them.",
    "The Joke That Nobody Got": "It's been folded up in the dark for eleven years, waiting for somebody to say 'Go on, then, what does it say?' It's quite a good one. It's only that it's forgotten how to stop.",
}
TOWN = dict(
    map=TW, inn="sgl_innkeeper", trainers={"sgl_baker": ["cooking"], "sgl_toys": ["woodcutting", "woodworking"], "sgl_post": ["first_aid"]},
    box=("mailbox_sgl_innkeeper", (101, 91), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's been nailed down. All of the letters in it have gone round so many times that they've come out as confetti."),
    vendors={
        "sgl_innkeeper": ("Innkeeper Merry Tindle", "human", "female", 7, "down", 8, False, ["meal_tough_jerky", "drink_waterskin", "meal_trailbread", "drink_barley_beer", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "Come in and shut the door! If it goes 'mrrp', then you grab the bar, it's screwed to the floor. I've put you in the room with the straps. I can bind your hearth here. It's a real one, it's got a real fire in it, and I'm very proud of it."),
        "sgl_shop": ("Tinsel Nickelby", "goblin", "male", 3, "down", 8, False, ["healing_potion_minor", "mana_potion_minor", "parchment", "vial_empty"],
                     "I've got nails, I've got string, and I've got glue! You're going to want glue! I've got potions as well, they've been shaken, but it says to do that on the bottle."),
        "sgl_smith": ("Ferris Dunnock, Putty", "human", "male", 0, "left", 8, True, ["whetstone", "flux_weak", "coal"],
                      "I can mend that. I can mend most things, so long as they're in here. I've shod the one horse eleven times this month. He keeps on coming down on his feet."),
    },
    people={
        "sgl_mayor": ("Mayor Percival Drift", "human", "male", 5, "down", "It's perfectly normal! It's a seasonal adjustment! I've told everybody to stay indoors, and to stay away from the doors, and if they find that they're on the ceiling then they're to wait there."),
        "sgl_baker": ("Mrs. Nutmeg Pye", "human", "female", 11, "right", "You're all so thin, out there. I've got a pie here, and it's only been on the roof the once. You eat that. I'm not going to say anything. I'm going to stand here and look at you until you have."),
        "sgl_broom": ("Toby Shovel, Sweep", "human", "male", 7, "left", "I clear it over there, and it comes down over here. I clear it over here, and it goes up. I had a dream last night, and it was about sand."),
        "sgl_toys": ("Anselm Holly, Toymaker", "human", "male", 32, "right", "I make the toys, and somebody made me. I've never minded it. You can see the marks, if I turn round, he did me in a hurry. I've got a trouser leg that's only been sketched in."),
        "sgl_post": ("Postmistress Ivy Sleet", "human", "female", 19, "left", "There's no post going out, and there's no post coming in, and I've got nine sacks of it. It goes by the window at about ten past. You can put your hand out, if you're quick, but you'll not get to choose."),
        "sgl_glass": ("Wendell Pane, Glass", "human", "male", 40, "up", "It's bigger than it looks, is the inside. I do a yard a day, and I've got round it the once. If you stand up close to it, and you cup your hands, you can see somebody looking in. It's always you. I still wave."),
        "sgl_choir": ("Noella Carrick, Choir", "human", "female", 13, "down", "And two, and three, and hold on to the railing, and four. We've got it so that we can do the whole of the second verse upside down. The sopranos go a bit red."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"sgl_tin", "sgl_clock"}
ELSEWHERE = {
    "sgl_gate": ("glass_vale", (36, 98), ("Yulia Hearth, Door-Warden", "human", "female", 41, "left", "It isn't a door, by rights. It's where the glass has got a bit thin. You must've leaned on it. Wipe your feet. I know that it's snow. It's *clean* snow.")),
    "sgl_fisher": ("glass_vale", (68, 128), ("Olaf Bream, Fishing", "human", "male", 21, "up", "Shh. I've got one looking at me. No, it's me. No, it isn't.")),
    "sgl_sledge": ("glass_vale", (146, 72), ("Greta Slope, Sledges", "human", "female", 14, "down", "It's a penny a go, and there's no brakes. You steer with your face. There's a hedge at the bottom, and it's very understanding.")),
    "sgl_plate": ("glass_vale", (78, 184), ("Silas Brass, Plate-Reader", "human", "male", 60, "right", "I like it down here. You can't see the snow, and it's a good solid bit of stone, and there's something to read. I've read it a great many times. I'm hoping that I've missed a bit.")),
    "sgl_tin": ("giants_hall", (118, 55), ("Captain Tin Halberd", "human", "male", 3, "down", "Nobody's to go past the clock! That's my orders. I've had them for thirty years, and there's been nobody who wanted to. I've got a bit of rust in the one knee. I'd be obliged if you didn't tell the men.")),
    "sgl_clock": ("giants_hall", (108, 40), ("Tock, Who Winds It", "gnome", "female", 9, "down", "It's forty turns on the big one, and it's twenty on the little one, and you've got to say 'There you are, my lad' when you've done it. I don't know if it helps. My mother said it, and it never stopped once.")),
    "sgl_candle": ("giants_hall", (34, 50), ("Phoebe Wicks, Candles", "human", "female", 25, "right", "I've been up and down that candle so often that I've got wax in my ears. It's a good candle, it's proper beeswax. She'd never have the other sort in the house. He still gets it from the same man.")),
    "sgl_ash": ("giants_hall", (52, 162), ("Cole Ash", "dwarf", "male", 3, "right", "Mind yourself, it's hot. It's hot over there as well. It's all hot, I'll be honest. I've not got any eyebrows. You get used to being surprised.")),
    "sgl_china": ("giants_hall", (96, 184), ("Bess, Who's China", "human", "female", 45, "right", "Do keep your voice down. If you jump, then I'll jump, and I've only the one jump in me. You haven't seen a sheep, have you? He's about so high. He's got a chip out of his ear, and he's a dreadful coward.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {GLOBE: (4, 8), SHELF: (4, 10)}
FOUND = {
    "glade": ["There's a very small angel here, in the snow, where somebody's lain down and waved their arms about.", "It's all footprints. There's a big pair and a little pair, and then there's only the big pair, and they're deeper.", "Somebody's built a wall of snowballs, all of the same size, and then they've been called in for their tea."],
    "behind": ["It's been wrapped in brown paper, and there's a tag on it with nothing written on it yet.", "It's been hidden where you'd hide a present from somebody who always looks."],
    "island": ["It's quiet, and you can see your breath. There's a light on, a long way off.", "Nobody ever dusts this bit."],
}
from tools.snow_globe_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
