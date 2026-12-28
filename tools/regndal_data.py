"""
Regndal (60, step 2), the first country behind Stenhald's North Door (docs/thunvald_plan.md, docs/regndal_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_regndal.py and handbuilt_home_regndal_deeps.py, the fights are combat/encounters/regndal.py and the quests are tools/regndal_quests.py.

THE STORY. There's a gorge, and it hasn't got a bottom, and everybody's always thrown things down it that they didn't want to think about. It rains upward out of the deepest part. It always has done, a little. This year it's bringing things back.
There's a rain-wife up in the old hall, and she's asking for something, and she's been asking for sixty years, and she's only just got strong enough to be heard.
"""
from tools import handbuilt_home_regndal as TW

KEY, PREFIX = "regndal", "rgn"
LAND = "Regndal"
HALL, TURNS, TREE = TW.HALL, TW.TURNS, TW.TREE
PARENT, DEEPS = LAND, "handbuilt_home_regndal_deeps"
OPEN = {LAND: "handbuilt_home_regndal"}
ZONE_LEVELS = {LAND: [60, 60], HALL: [60, 60], TURNS: [60, 60], TREE: [60, 60]}
QUEST_MAPS = {"stenhald": ("tools.handbuilt_home_stenhald", "START", None)}
REWARD_START = 7
LIFT, QUEST_LIFT = 19, 16            # rares and bosses 79, quests 77 and 78


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Fern-Backed Croc": _m("beast_large", "th_fern_croc", "beast", "physical", ["You Thought It Was a Bank", "Rolls Over With You", "Smiles First"]),
    "Moss-Coat Cat": _m("beast_fast", "th_moss_cat", "beast", "physical", ["Out of the Ferns", "Goes for the Back of the Knee", "Gone Again"]),
    "Puff-Throat Frog": _m("beast_fast", "th_puff_frog", "beast", "nature", ["Tongue Like a Wet Towel", "Fills Itself Up", "Lets It All Out at Once"]),
    "Snake-Eating Bird": _m("beast_fast", "th_serpent_bird", "beast", "physical", ["Stamps on You Twice", "Looks Down Its Beak", "Kicks Like a Door"]),
    "Strangler Vine": _m("beast_large", "th_strangler", "beast", "nature", ["Been Climbing You for a While", "Takes Up the Slack", "Thorns All Down It"]),
    "Rain Going the Wrong Way": _m("elemental_caster", "th_up_rain", "caster", "frost", ["Up Your Nose", "Takes Your Hat With It", "Pulls at Your Feet"]),
    "Rain-Caller": _m("humanoid_caster", "th_rain_caller", "caster", "frost", ["Holds Out the Bowl", "Asks for It", "Spills Some on Purpose"]),
    "Bough Ape": _m("beast_large", "th_bough_ape", "beast", "physical", ["Drops In", "Swings You Round", "Wants What You're Holding"]),
    "The Hill That Went for a Drink": _m("beast_large", "th_rare_hill", "rare", "nature", ["Puts Its Foot Down", "Leans, Slowly", "Has a Tree Fall Off It", "Doesn't Notice You"], mult=2.0),
    "The Cat That's Gone to Seed": _m("beast_fast", "th_rare_mosscat", "rare", "nature", ["You Were Looking Right at It", "Spores", "Both Front Feet", "Lies Down on You"], mult=1.9),
    "The Fig That Ate Its Tree": _m("elemental_bruiser", "th_rare_fig", "rare", "nature", ["Puts Its Arms Round You", "Hollow in the Middle", "A Hundred Years of Squeezing", "Drops Fruit"], mult=2.0),
    # ---------------------------------------------------------------- the Rain-Wives' Hall
    "Choir Frog": _m("beast_fast", "th_choir_frog", "beast", "nature", ["Comes In Early", "One Note, Very Loud", "Lands on You"], HALL),
    "Drip That Got In": _m("elemental_caster", "th_drip", "caster", "frost", ["Down the Back of Your Neck", "And Again", "Finds the Hole in Your Boot"], HALL),
    "Root Through the Wall": _m("beast_large", "th_wall_root", "beast", "nature", ["Comes Up Through the Floor", "Gets In at the Joints", "Has Hold of Your Foot"], HALL),
    "Hall-Sister": _m("humanoid_caster", "th_hall_sister", "caster", "frost", ["Listens to the Bowl", "Asks Her to Wait", "Puts It Over Your Head"], HALL),
    "The Croc Who Lies Across the Door": _m("beast_large", "th_boss_doorcroc", "boss", "physical", ["Opens One Eye", "Shuts the Door", "Rolls Over With All of You"], HALL, 2.6),
    "The Orchid in the Font": _m("elemental_caster", "th_boss_orchid", "boss", "nature", ["Smells Like Your Mother's Kitchen", "Opens Up", "Drinks From Your End"], HALL, 2.7),
    "The Frog Who Sings Bass": _m("beast_large", "th_boss_bass", "boss", "nature", ["You Feel It in Your Ribs", "Takes a Breath", "Sits on the Front Row"], HALL, 2.7),
    "The Serpent on the Rain Stair": _m("beast_large", "th_boss_gorge_serpent", "boss", "frost", ["Up Two Steps, and Down One", "Goes Straight Through You", "Coils on the Landing"], HALL, 2.7),
    "Ragnfrid, Who's Still Waiting": _m("humanoid_caster", "th_boss_ragnfrid", "boss", "frost", ["Holds Out the Bowl Again", "Is That You?", "Sixty Years of Rain"], HALL, 2.9),
    "Everything Anybody Threw Away": _m("elemental_bruiser", "th_boss_thrown", "boss", "physical", ["Hits You With a Wardrobe", "Somebody's Good Table", "And the Letters"], HALL, 2.8),
    # ---------------------------------------------------------------- the caves
    "Rain That's Stopped": _m("elemental_caster", "th_still_rain", "caster", "frost", ["Hangs in Front of You", "You Walk Into It", "All Lets Go at Once"], TURNS),
    "The Drop That Can't Decide": _m("elemental_bruiser", "th_boss_halfway", "boss", "frost", ["Down", "Up", "Takes You Along While It Thinks"], TURNS, 2.4),
    "Ladder Frog": _m("beast_fast", "th_ladder_frog", "beast", "nature", ["Off the Wall", "Sticks to Your Face", "Tongue Round Your Wrist"], TREE),
    "The Ape Who Throws It Back": _m("beast_large", "th_boss_thrower", "boss", "physical", ["Didn't Want It Either", "Good Arm on It", "Has Another One Ready"], TREE, 2.4),
}
HEAVY = {"The Croc Who Lies Across the Door": "Whole Length of It", "The Orchid in the Font": "Shuts on You", "The Frog Who Sings Bass": "Hits the Low One", "The Serpent on the Rain Stair": "All the Way to the Top", "Ragnfrid, Who's Still Waiting": "Give Him Back", "Everything Anybody Threw Away": "All of It, at Once",
         "The Drop That Can't Decide": "Makes Up Its Mind", "The Ape Who Throws It Back": "Throws the Anvil"}
HEROIC_ONLY = ("Everything Anybody Threw Away",)
TABLES = {
    LAND: {"open_zone": {"Moss-Coat Cat": 3, "Puff-Throat Frog": 3, "Strangler Vine": 2, "Snake-Eating Bird": 2}, "subzones": {
        "Hengeby": None, "The Wet Road": {"Moss-Coat Cat": 4, "Puff-Throat Frog": 4, "Strangler Vine": 2}, "The Rising": {"Rain Going the Wrong Way": 6, "Snake-Eating Bird": 2}, "The Catching Nets": {"Rain Going the Wrong Way": 5, "Rain-Caller": 3}, "The Rain-Wives' Hall": {"Rain-Caller": 6, "Fern-Backed Croc": 2, "Rain Going the Wrong Way": 2},
        "The Fern Stair": {"Moss-Coat Cat": 4, "Rain-Caller": 3, "Strangler Vine": 2, "The Cat That's Gone to Seed": 0}, "The Dry": None, "Old Drip": {"Bough Ape": 5, "Strangler Vine": 3, "The Fig That Ate Its Tree": 0}, "The Croc Shallows": {"Fern-Backed Croc": 5, "Snake-Eating Bird": 3, "Puff-Throat Frog": 2, "The Hill That Went for a Drink": 0},
        "The Gutter": {"Puff-Throat Frog": 5, "Snake-Eating Bird": 2, "Bough Ape": 2}, "The Orchid Walk": {"Strangler Vine": 5, "Snake-Eating Bird": 3, "Moss-Coat Cat": 2}}},
}
_N = {"herb_dreamfoil": 4, "herb_golden_sansam": 5, "herb_mountain_silversage": 2, "ore_thorium": 3}
NODES = {"regndal": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Hill That Went for a Drink": [("Shell With a Path Up It", "off_hand", "of the Defender", _w("shield"), S), ("Greaves Under Forty Years of Moss", "legs", "of the Champion", _a("plate"), S), ("Pond in a Locket", "neck", "of the Restorer", None, H), ("Sapling That Came Off in Your Hand", "two_hand", "of the Prophet", _w("staff"), H)],
    "The Cat That's Gone to Seed": [("Greenfoot Slippers", "feet", "of the Tiger", _a("leather"), A), ("Claw With a Fern on It", "main_hand", "of the Monkey", _w("fist_weapon"), A), ("Whisker-Wire Band", "ring", "of the Hunt", None, Y), ("Shoulders Gone Over to Fern", "shoulder", "of the Hunt", _a("mail"), Y)],
    "The Fig That Ate Its Tree": [("Strangler's Embrace", "chest", "of the Defender", _a("plate"), S), ("Hollow-Heart Longbow", "ranged", "of the Hunt", _w("bow"), A), ("Belt That Took a Hundred Years", "waist", "of the Champion", _a("plate"), S), ("Fig Leaf, Life Size", "back", "of the Invoker", _a("cloth"), I)],
    "The Croc Who Lies Across the Door": [("Doorstop-Hide Hauberk", "chest", "of the Hunt", _a("mail"), Y), ("Hinge-Jaw Cleaver", "main_hand", "of the Champion", _w("axe_1h"), S), ("Boots That Got Past It", "feet", "of the Monkey", _a("leather"), A), ("Tooth for a Doorknob", "neck", "of the Tiger", None, A)],
    "The Orchid in the Font": [("Petal-Lined Cowl", "head", "of the Invoker", _a("cloth"), I), ("Nectar-Stained Gloves", "hands", "of the Sorcerer", _a("cloth"), I), ("Font-Rim Ring", "ring", "of the Eagle", None, X), ("Pistil, Sharpened", "main_hand", "of the Tiger", _w("dagger"), A)],
    "The Frog Who Sings Bass": [("Low-Note Drum Mallet", "main_hand", "of the Champion", _w("mace_1h"), S), ("Choirmaster's Collar", "neck", "of the Prophet", None, H), ("Frogskin Waders", "legs", "of the Tiger", _a("leather"), A), ("Hymn Sheet, Wet Through", "off_hand", "of the Restorer", None, H)],
    "The Serpent on the Rain Stair": [("Stair-Worn Scale Leggings", "legs", "of the Hunt", _a("mail"), Y), ("Banister of the Rain Stair", "two_hand", "of the Hunt", _w("polearm"), A), ("Wristguards of the Third Landing", "wrist", "of the Defender", _a("plate"), S), ("Fang That Points Up", "ranged", "of the Sorcerer", _w("wand"), I)],
    "Ragnfrid, Who's Still Waiting": [("Bowl She Never Put Down", "off_hand", "of the Sorcerer", None, I), ("Robe of Sixty Years' Rain", "chest", "of the Restorer", _a("cloth"), H), ("Listening-Room Greatsword", "two_hand", "of the Champion", _w("sword_2h"), S), ("Hood With the Water Running Off It", "head", "of the Monkey", _a("leather"), A)],
    "Everything Anybody Threw Away": [("Somebody's Good Breastplate", "chest", "of the Champion", _a("plate"), S), ("Bundle of Letters, Unopened", "off_hand", "of the Invoker", None, I), ("The Odd Glove", "hands", "of the Tiger", _a("leather"), A), ("Wedding Knife, Hardly Used", "main_hand", "of the Hunt", _w("dagger"), A)],
    "The Drop That Can't Decide": [("Band Worn Either Way Up", "ring", "of the Invoker", None, I), ("Halfway Cloak", "back", "of the Hunt", _a("cloth"), Y), ("Gauntlets That Float a Bit", "hands", "of the Defender", _a("plate"), S), ("Stopped-Rain Slippers", "feet", "of the Prophet", _a("cloth"), H)],
    "The Ape Who Throws It Back": [("Anvil on a Stick", "two_hand", "of the Champion", _w("mace_2h"), S), ("Catcher's Mitts", "hands", "of the Hunt", _a("mail"), Y), ("Pauldrons With a Dent Each", "shoulder", "of the Defender", _a("plate"), S), ("Heartwood Bead", "neck", "of the Sorcerer", None, I)],
}
LORE = {
    HALL: "They were the grandest people in Regndal, once. There were nine of them, and they'd stand in here with their bowls out, and they'd ask for the rain, and it came. Then one of them asked for more than there was. The roof went, and the water came up to the second step, and the trees have been moving in ever since. There's a light on in the top room.",
    TURNS: "Behind the first fall there's a cave, and the rain comes in at one side of it and goes out at the other, and it isn't the same direction. In between there's a place about as big as a barn where it hasn't made up its mind. If you put your hat down there, then it stays where you put it. It just isn't on anything.",
    TREE: "Nobody's ever got to the top of Old Drip, so they've gone up the inside. There's a room at the bottom with four hundred rings in the floor. Kings get their coronations marked on it, and so did the baker's twins. Something's moved in up at the next landing. It's been collecting.",
    "The Croc Who Lies Across the Door": "There's got to be somebody on the door. She came up the steps one wet spring, when she was about as long as a boat, and she lay down across the threshold, since it's the only bit that's warm. She's got a good deal bigger since then. You can go in, if she's asleep, and if you can climb. She's never been known to sleep.",
    "The Orchid in the Font": "They used to float a flower in the font, for luck, and change it on a Sunday. On the last Sunday nobody came. It's had the whole bowl to itself for eight hundred years. It smells of whatever you like best in the world, and it's got no idea that it's cruel. It's only a flower, and it's hungry.",
    "The Frog Who Sings Bass": "The rain-wives had a choir, and it was very fine, and it had one really good bass. When they'd gone the frogs moved into the stalls, because of the echo. They've kept the services going. They've got the tune about right. He's in the front row, with the daisies on him, and he comes in late, and he holds it.",
    "The Serpent on the Rain Stair": "The water on the left of the stairs is going down, and the water on the right of them is going up. There's a serpent who's worked out that you can go round, and round, and never have to stop. He's done it for so long that he's mostly made of water. You're standing in his way, that's all.",
    "Ragnfrid, Who's Still Waiting": "She's the last of the rain-wives, and she's eighty-four. When she was twenty-four she'd a row with her husband, and she took off her ring, and she threw it down the gorge. He said, 'I'll get it.' It's the last thing that he said. She's stood by the hole in the floor ever since with her bowl out, and she's asked for it to rain the other way.",
    "Everything Anybody Threw Away": "If you'd got something that you couldn't look at, then you took it to the edge, and you let go of it, and you went home and had your dinner. Everybody did it. Nobody ever said so. It's all been going round together down there, in the dark, for a thousand years, and it's got very good at being angry. Every bit of it belonged to somebody.",
    "The Drop That Can't Decide": "It fell out of a cloud like any other. It got as far as the middle of the cave, and there was just as much up as there was down. That was some time ago. It's picked up a good deal more water since then. It'd love for somebody to tell it which way to go, and it'll take you with it, whichever it is.",
    "The Ape Who Throws It Back": "For years, whenever somebody threw a thing down the gorge, it'd go past his window. He put his hand out one day, and he caught a kettle. He thought about it. Then he threw it back. It's how it all started. He's got the best arm in Regndal, and he's kept everything that he couldn't lift with only the one hand.",
}
TOWN = dict(
    map=TW, inn="rgn_innkeeper", trainers={"rgn_troll": ["herbalism", "alchemy"], "rgn_gnome": ["engineering"]},
    box=("mailbox_rgn_innkeeper", (111, 127), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. It's got its own little roof, and its own little gutter, and there's a frog in it. He looks as if he pays rent."),
    vendors={
        "rgn_innkeeper": ("Gudny Wet-Hem", "kharad", "female", 26, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Come in, come in, get under! You can hang that up by the fire, and it'll be only damp by the morning. There's always stew on, we just leave it out with the lid off and it never runs down. Do you mind a room that swings? Some people come over funny. There's a bucket."),
        "rgn_shop": ("Toki Under-the-Eaves", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "It's all oilcloth, on this side, and it's all rope, on that. I do a hat with a gutter round the brim. It lets it out down the back, look, like a little tail. I did try selling sunshades. I'd got one from Sunnavang, it was yellow, and everybody came in to look at it, and they'd say 'Imagine!'"),
        "rgn_smith": ("Ulfhild Rust-Never", "kharad", "female", 3, "right", 60, True, ["whetstone", "flux_weak", "coal"],
                      "You've come up from the capital with that? It'll be orange by Thursday. Give it here. It wants goose fat, and then it wants beeswax, and then you've got to keep on doing it for the rest of your life. I'd an apprentice who thought that he could take a Sunday off. That's his anvil, over there. It's the red heap."),
    },
    people={
        "rgn_plumb": ("Jorunn Long-Line", "kharad", "female", 37, "down", "Four fathoms since breakfast. Sorry, I'm the Measurer. I let a line down in the morning, with a weight on it, and I see how far it goes before it stops pulling down and starts pulling up. It used to be a hundred and twelve. It's a very old job. There's never been any news in it before."),
        "rgn_troll": ("Zanjali Rainfoot", "troll", "female", None, "left", "Ah, you feel dat? Dat be proper air! I been cold for two years, mon, up in dem snowy halls, wit' my knees knockin'. Den somebody open a door, and it smell like home. It be Stranglethorn, only everyt'ing be de size of a house. I nearly been eaten by a *begonia*."),
        "rgn_gnome": ("Pip Dampwick", "gnome", "male", None, "up", "Mind the rope! And that one. I'm working on a dry cupboard. It's only a cupboard, and it's dry inside. They cried, you know. I opened the door, and there was a towel in it, and it was *fluffy*. There's a waiting list that goes back to spring. Are you any good at holding a lamp?"),
        "rgn_oldman": ("Asmund Never-Mind", "kharad", "male", 7, "right", "I'm not doing anything. I'm looking at the rain. I like to have a look at it. You don't want to go up by the Rising, not at the minute, things have been coming up. It'll be nothing. It'll be a bit of old rope. I shouldn't pick any of it up, if I were you."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"rgn_nets", "rgn_dry", "rgn_gutter", "rgn_orchid", "rgn_croc", "rgn_tree", "rgn_sister"}
ELSEWHERE = {
    "rgn_nets": ("regndal", TW.NPCS["nets"], ("Orm Catch-All", "kharad", "male", 33, "left", "Got one! No. It's a leaf. I'll tell you what I've had this morning, I've had eleven boots, and there's no two of them that go together, and a cradle, and a goat. The goat was all right. She was only cross. You stand there, and if anything comes up, you shout.")),
    "rgn_dry": ("regndal", TW.NPCS["dry"], ("Sister Vala of the Dry", "kharad", "female", 45, "down", "(She puts her finger to her lips. It isn't unkind. She points at your boots, and then at a row of about forty pairs of boots, and she waits.) There. Now you listen. (You can't hear anything.) *That's* it. People come from three valleys for that.")),
    "rgn_gutter": ("regndal", TW.NPCS["gutter"], ("Bersi Gutter-Reeve", "kharad", "male", 47, "left", "It's four miles long, and it's held up with pegs. It takes the water off the town and it drops it where the crocs are, and they like it, and nobody gets wet who isn't wet already. My father built it. He said, 'It'll want looking at now and again.' I've not sat down since I was nineteen.")),
    "rgn_orchid": ("regndal", TW.NPCS["orchid"], ("Eydis Petal-Counter", "kharad", "female", 34, "right", "Don't touch that one. That one's all right. That one's *fine*, but she'll want to know your name. I've got two hundred and six sorts here, and there's four that I can turn my back on. They only do it out of love. They've got no idea how strong they are.")),
    "rgn_croc": ("regndal", TW.NPCS["croc"], ("Ketilrid Two-Boats", "kharad", "female", 43, "right", "I had three. Don't sit on that. No, it's not a log, it's never a log. You can tell because a log doesn't go quiet when you come up to it. I do the ferry, and I do the eggs, and I've got all of my toes. There's not many out here who can say that, and I don't think it's nice to boast.")),
    "rgn_tree": ("regndal", TW.NPCS["tree"], ("Hogni Halfway-Up", "kharad", "male", 42, "right", "You see that branch? No. Further. No, *up*. I've slept on that one. There's another one like it, a day above that, and that's as far as anybody's been. My uncle says that there isn't a top. He says that it just goes on till it's roots again, and there's somebody up there looking at it and saying the same thing.")),
    "rgn_sister": ("regndal", TW.NPCS["sister"], ("Old Bergljot", "kharad", "female", 24, "left", "I bring her a dinner. She's up there, in the top room, she's my sister. She doesn't come down. I leave it on the third step, and in the morning the plate's washed. It's sixty years. We've not had what you'd call a chat. She always did wash up nicely.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["It's a hollow with a leaf over it, and the leaf's as big as a barn roof. Somebody's put a stool in here. It's worn, and it's just the one.", "The rain doesn't get in here. You can hear it on every side, and there's one dry patch of moss, and it's the shape of somebody lying down.", "There's a shoe hung up on a branch by its lace, and there's a wren in it. There's a card, and it says 'Whose is this?' Nobody's written anything."],
    "behind": ["It's in behind the ferns, where the water comes down like a curtain. You put your arm through, and then you put the rest of you through.", "You push the leaf to one side, and it tips about a bathful down your neck. There's something back here."],
    "island": ["There's a bit of ground that's stayed up out of the water. There's a ring of stones on it, and an old fire, and somebody's initials, and somebody else's.", "It's dry enough to sit on. From here you can see the lights in the town, all nine of them, going very slightly from side to side."],
}
from tools.regndal_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
