"""
The Wandering Wood (10-13) and the Winter Ground (13-16), between Tirisfal and Silverpine, with the town of Tanglefoot, the House That Stayed and two caves. Read by tools/levelling_zone.py; the maps
are tools/handbuilt_home_wandering_wood.py, handbuilt_home_winter_ground.py and handbuilt_home_wandering_wood_deeps.py, the fights are combat/encounters/wandering_wood.py, the quests are
tools/wandering_wood_quests.py, and the plan is docs/wandering_wood_brief.md.

THE STORY. This wood goes south for the winter. It gets up in October, and it walks, and in the spring it walks home. It's got a town in it, and they've gone along with it for three hundred years,
and everything they own's got wheels on. There's one tree who goes in front. This year he got to the winter ground six weeks early, on his own, and he sat down, and he's not come back for the rest.
He's got old Nan Marrow with him. She's ninety-one. She's been carried south in his branches every winter of her life, and this year she told him that she couldn't manage it again. So he's stopped.
"""
from tools import handbuilt_home_wandering_wood as TW

KEY, PREFIX = "wandering_wood", "wwd"
WOOD, WINTER = "The Wandering Wood", "The Winter Ground"
HOUSE, LOG, NEST = "The House That Stayed", "The Hollow Log", "The Nest"
PARENT, DEEPS = WINTER, "handbuilt_home_wandering_wood_deeps"
PARENTS = {LOG: WOOD}
OPEN = {WOOD: "handbuilt_home_wandering_wood", WINTER: "handbuilt_home_winter_ground"}
ZONE_LEVELS = {WOOD: [10, 13], WINTER: [13, 16], HOUSE: [14, 16], LOG: [10, 12], NEST: [13, 15]}
QUEST_MAPS = {}
REWARD_START = 131


def _m(template, lo, hi, sprite, shape, school, names, where=WOOD, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Wandering Wood
    "Acorn-Fed Boar": _m("beast_large", 10, 12, "cs_goldcrest_boar", "beast", "physical", ["Snuffles", "Charges", "That Was His Acorn"]),
    "Leaf-Pile Spider": _m("beast_fast", 10, 12, "spider_2", "beast", "nature", ["Was in the Leaves", "Bites", "Goes Back in the Leaves"]),
    "Twig That Got Left Behind": _m("elemental_bruiser", 11, 12, "treant_2", "bruiser", "nature", ["Scratches", "Drops a Branch", "Wants to Know Where Everybody Is"]),
    "Owl, Up Too Early": _m("beast_fast", 10, 12, "st_canopy_owl", "beast", "physical", ["Glares", "Swoops", "It's the Middle of the Day"]),
    "Hallow Tree-Marker": _m("humanoid_rogue", 11, 13, "bandit_human_5", "warrior", "physical", ["White Paint in Your Eye", "Hatchet", "Puts an X on You"]),
    "The Stag With a Town on His Mind": _m("beast_large", 13, 13, "cv_leaf_stag", "rare", "nature", ["This Way, Please", "Lowers His Head", "Stamps", "We're Late"], mult=1.7),
    "Whitewash Pete": _m("humanoid_rogue", 13, 13, "bandit_human_1", "rare", "physical", ["Big Wet Brush", "X Marks the Spot", "Kicks the Bucket Over", "Second Coat"], mult=1.7),
    # ---------------------------------------------------------------- the Winter Ground
    "Thin Winter Lynx": _m("beast_fast", 13, 15, "sf_snowdrift_lynx", "beast", "physical", ["Hungry Bite", "Circles You Twice", "All Ribs and Teeth"], WINTER),
    "Snowdrift With Eyes": _m("elemental_bruiser", 13, 15, "elemental_water", "bruiser", "frost", ["Down Your Collar", "Up to Your Knees", "Up to Your Waist"], WINTER),
    "Hallow Axeman": _m("humanoid_warrior", 13, 15, "bandit_human_4", "warrior", "physical", ["Chop", "Other Chop", "Timber"], WINTER),
    "Hallow Sawyer": _m("humanoid_warrior", 14, 16, "bandit_human_6", "warrior", "physical", ["Back", "And Forth", "And Back"], WINTER),
    "Heron on One Leg": _m("beast_fast", 13, 15, "ps_reed_heron", "beast", "physical", ["Stabs", "Changes Legs", "Stabs Again"], WINTER),
    "Foreman Crosscut Bill": _m("humanoid_warrior", 16, 16, "bandit_human_2", "rare", "physical", ["Measures You Up", "Cuts Once", "Works to a Deadline", "Somebody Hold the Other End"], WINTER, 1.7),
    "The Big Drift": _m("elemental_bruiser", 16, 16, "wd_high_chieftain_snowmaw", "rare", "frost", ["Over the Top of the Door", "All in One Go", "Where Did the Path Go", "Settles"], WINTER, 1.7),
    # ---------------------------------------------------------------- the House
    "Mouse of the House": _m("beast_fast", 14, 15, "rat_plague_1", "beast", "physical", ["Nibbles", "Up Your Sleeve", "Has the Cheese"], HOUSE),
    "Ivy Indoors": _m("elemental_caster", 14, 16, "vine_strangler_1", "caster", "nature", ["Tickles", "Round Your Wrist", "Up the Curtains"], HOUSE),
    "Bit of a Draft": _m("elemental_caster", 14, 16, "elemental_air_3", "caster", "frost", ["Round Your Ankles", "Blows the Candle Out", "Bangs a Door"], HOUSE),
    "Root in the Floorboards": _m("elemental_bruiser", 15, 16, "tf_upturned_root", "bruiser", "physical", ["Trips You", "Up Through the Rug", "Trips You Again"], HOUSE),
    "Spider Behind the Dresser": _m("beast_fast", 14, 16, "spider_4", "beast", "nature", ["Runs Out", "Runs at You", "It's Bigger Than You Thought"], HOUSE),
    "The Draft Under the Door": _m("elemental_caster", 15, 15, "elemental_air_1", "boss", "physical", ["Whistles", "Gets in at Your Neck", "Puts the Fire Out"], HOUSE, 2.3),
    "Ivy, Making Itself at Home": _m("elemental_bruiser", 15, 15, "cs_ivy_lurker", "boss", "physical", ["Has the Good Chair", "Has Your Other Arm", "Goes Up the Wall"], HOUSE, 2.4),
    "The Front Tree, Holding On": _m("elemental_bruiser", 16, 16, "az_autumn_treant", "boss", "physical", ["Shuts the Door", "Puts an Arm Round the House", "Shakes the Snow Off"], HOUSE, 2.6),
    "The First Frost": _m("elemental_bruiser", 16, 16, "sf_hoarfrost_stalker", "boss", "physical", ["Flowers on the Window", "Knocks Once", "Comes Down the Chimney"], HOUSE, 2.6),
    # ---------------------------------------------------------------- the caves
    "Weevil, Eating": _m("beast_fast", 10, 11, "tf_grain_weevil", "beast", "physical", ["Munch", "Crunch", "Doesn't Look Up"], LOG),
    "Fat Beetle Grub": _m("beast_large", 10, 12, "cs_sap_leech", "beast", "nature", ["Wriggles", "Rolls Onto You", "Squeaks"], LOG),
    "Old Weevil, Who's Nearly Through": _m("beast_large", 12, 12, "st_bark_beetle", "boss", "physical", ["Big Munch", "Wood Dust", "Doesn't Look Up Either"], LOG, 2.2),
    "Egg-Thief Owl": _m("beast_fast", 13, 14, "cs_canopy_owl", "beast", "physical", ["Tilts Its Head", "Swoops Past", "Only Wanted the One"], NEST),
    "Jackdaw With a Blanket": _m("beast_fast", 13, 15, "vulture_1", "beast", "physical", ["Tugs", "Pecks", "It's His Now"], NEST),
    "The Heron Who Lost Them": _m("beast_large", 15, 15, "um_heron_of_seven_necks", "boss", "physical", ["Looks Down Her Beak", "Stabs", "Covers Them Up"], NEST, 2.3),
}
HEAVY = {"The Draft Under the Door": "Slams Every Door in the House", "Ivy, Making Itself at Home": "Through the Window", "The Front Tree, Holding On": "Brings a Big Branch Down", "The First Frost": "Hard Overnight", "Old Weevil, Who's Nearly Through": "Bites Clean Through", "The Heron Who Lost Them": "Both Wings"}
HEROIC_ONLY = ("The First Frost",)
TABLES = {
    WOOD: {"open_zone": {"Acorn-Fed Boar": 4, "Leaf-Pile Spider": 3, "Owl, Up Too Early": 3}, "subzones": {
        "Tanglefoot": None, "The South Road": {"Acorn-Fed Boar": 5, "Twig That Got Left Behind": 5}, "The Front of the Wood": {"Twig That Got Left Behind": 5, "Owl, Up Too Early": 3, "The Stag With a Town on His Mind": 0}, "The High Groves": {"Hallow Tree-Marker": 7, "Owl, Up Too Early": 3, "Whitewash Pete": 0},
        "The East Grove": {"Acorn-Fed Boar": 6, "Leaf-Pile Spider": 3}, "The West Grove": {"Leaf-Pile Spider": 6, "Twig That Got Left Behind": 3}, "The Near Groves": {"Leaf-Pile Spider": 4, "Owl, Up Too Early": 5}}},
    WINTER: {"open_zone": {"Thin Winter Lynx": 4, "Snowdrift With Eyes": 4}, "subzones": {
        "The Mouth": {"Thin Winter Lynx": 5, "Snowdrift With Eyes": 4}, "Halfway": None, "The Ponds": {"Heron on One Leg": 6, "Thin Winter Lynx": 3}, "The Side Valley": {"Hallow Axeman": 5, "Hallow Sawyer": 4, "Foreman Crosscut Bill": 0}, "The Upper Vale": {"Snowdrift With Eyes": 5, "Thin Winter Lynx": 3, "The Big Drift": 0}}},
}
_N = {"ore_tin": 4, "ore_rough_iron": 1, "ore_silver": 1, "herb_mageroyal": 3, "herb_briarthorn": 3, "wood_ashwood": 4}
NODES = {"wandering_wood": {"slots": 22, "active_percent": 0.45, "table": _N}, "winter_ground": {"slots": 20, "active_percent": 0.45, "table": {**_N, "ore_tin": 5}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Stag With a Town on His Mind": [("Antler He'd Finished With", "two_hand", "of the Restorer", _w("staff"), H), ("Leaf-Mould Mantle", "back", "of the Monkey", _a("cloth"), A), ("Hoof-Print Bracers", "wrist", "of the Hunt", _a("mail"), A), ("Oak-Gall Ring", "ring", "of the Invoker", None, I)],
    "Whitewash Pete": [("Pete's Bucket", "head", "of the Defender", _a("plate"), S), ("Wide Bristle Brush", "main_hand", "of the Champion", _w("mace_1h"), S), ("Paint-Stiff Trousers", "legs", "of the Tiger", _a("leather"), A), ("Apron With an X on It", "chest", "of the Sorcerer", _a("cloth"), I)],
    "Foreman Crosscut Bill": [("Half of a Two-Man Saw", "two_hand", "of the Champion", _w("sword_2h"), S), ("Bill's Loud Check Shirt", "chest", "of the Hunt", _a("mail"), A), ("Pencil From Behind His Ear", "off_hand", "of the Prophet", None, H), ("Steel-Toed Boots", "feet", "of the Defender", _a("plate"), S)],
    "The Big Drift": [("Shoulders Up to Here", "shoulder", "of the Champion", _a("plate"), S), ("Snowed-In Shawl", "back", "of the Restorer", _a("cloth"), H), ("Lost Glove of the Drift", "hands", "of the Monkey", _a("leather"), A), ("Icicle Out of the Gutter", "main_hand", "of the Invoker", _w("dagger"), I)],
    "The Draft Under the Door": [("Long Sausage for the Door", "waist", "of the Prophet", _a("cloth"), H), ("Hood With a Whistle in It", "head", "of the Tiger", _a("leather"), A), ("Latch That Won't Stay Shut", "neck", "of the Monkey", None, A), ("Gauntlets for Cold Handles", "hands", "of the Defender", _a("plate"), S)],
    "Ivy, Making Itself at Home": [("Trellis Shield", "off_hand", "of the Eagle", _w("shield"), X), ("Ivy-Cutter on a Long Pole", "two_hand", "of the Hunt", _w("polearm"), A), ("Ivy-Wound Leggings", "legs", "of the Sorcerer", _a("cloth"), I), ("Tendril Band", "ring", "of the Champion", None, S)],
    "The Front Tree, Holding On": [("Knot From His Elbow", "main_hand", "of the Champion", _w("mace_1h"), S), ("Bark of the One in Front", "chest", "of the Defender", _a("plate"), S), ("Last Red Leaf", "neck", "of the Restorer", None, H), ("Bow of a Bent Branch", "ranged", "of the Hunt", _w("bow"), A)],
    "The First Frost": [("Window-Flower Wand", "ranged", "of the Sorcerer", _w("wand"), I), ("Milk-Bottle Lid Buckler", "off_hand", "of the Defender", _w("shield"), S), ("Crunchy Boots", "feet", "of the Hunt", _a("mail"), A), ("Rimed Shoulderguards", "shoulder", "of the Monkey", _a("leather"), A)],
    "Old Weevil, Who's Nearly Through": [("Wood-Dust Gloves", "hands", "of the Invoker", _a("cloth"), I), ("Wing-Case Pauldrons", "shoulder", "of the Eagle", _a("mail"), Y), ("Mandible Off the Old One", "main_hand", "of the Tiger", _w("dagger"), A), ("Ring With a Hole in It", "ring", "of the Prophet", None, H)],
    "The Heron Who Lost Them": [("Grey Wader's Boots", "feet", "of the Restorer", _a("cloth"), H), ("Beak-Sharp Sword", "main_hand", "of the Champion", _w("sword_1h"), S), ("Eggshell Helm", "head", "of the Champion", _a("plate"), S), ("Down-Lined Jerkin", "chest", "of the Tiger", _a("leather"), A)],
}
LORE = {
    HOUSE: "She built it in his branches when she was twenty, and it's gone south with him seventy-one times. He's got it in his lap now, and he's grown right round it, to keep the wind off. He means it kindly. You can't get the back door open.",
    LOG: "He fell over on the way south, four hundred years ago. He was a big one, and he was in a hurry. All of the others walk round him, every year, and they slow down a bit when they do it.",
    NEST: "The wood follows the herons, and the herons follow the warm. She's come down here to lay them every winter, because there'd be a wood round her by then. She's sat on them for six weeks, and there's nothing round her at all.",
    "The Draft Under the Door": "It's only a little one. It gets in, and it goes round your ankles, and it goes out again. This house hasn't got anywhere for it to go out. It's been round the front room about nine thousand times, and it's picking up speed.",
    "Ivy, Making Itself at Home": "It only came in for the warm. It was very well-behaved, and it wiped its feet. Then she asked it if it would like a chair, and that was that. It's got the kitchen now. It's got plans for the stairs.",
    "The Front Tree, Holding On": "He's carried her south since she was a baby in a basket. This year she patted him, and she said, 'I don't think I can do it again, old love.' So he brought her here ahead of everybody, and he put his arms round the house, and he's not going to let anything happen.",
    "The First Frost": "It always comes on the same night, and it goes from door to door, and it breathes on the glass. It's never met a house that wouldn't let it in. It's trying the chimney.",
    "Old Weevil, Who's Nearly Through": "He started at the one end when he was very small. He's always thought that there must be something wonderful at the other. He's about a yard off.",
    "The Heron Who Lost Them": "She hasn't lost them. They're right there under her. It's only that there ought to be trees, and there ought to be a town with its lights on, and she's started to think that she's brought them to the wrong place.",
}
TOWN = dict(
    map=TW, inn="wwd_innkeeper", trainers={"wwd_cook": ["cooking"], "wwd_leaf": ["herbalism"], "wwd_wheel": ["woodcutting", "woodworking"]},
    box=("mailbox_wwd_innkeeper", (106, 94), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's on a very long rope, so that it can keep up. Most of the letters say 'Where are you?'"),
    vendors={
        "wwd_innkeeper": ("Innkeeper Hob Tarrow", "human", "male", 19, "down", 12, False, ["meal_trailbread", "drink_barley_beer", "spiced_wine", "mushroom_broth", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "It's the Rolling Stone, and it does, as a rule. We've got the chocks in at the moment. I can bind your hearth here, but I'd better tell you that 'here' moves. You'd wake up a mile south with a stiff neck. You would have, anyway."),
        "wwd_shop": ("Tibby Loosestrap", "goblin", "female", 9, "down", 12, False, ["healing_potion_standard", "mana_potion_standard", "beast_lure", "parchment", "vial_empty"],
                     "I sell straps! You'd be amazed at what comes down off a shelf when the floor gets up. I've got straps for plates, and straps for the cat. There's been no call for them in six weeks. I've been selling the other things to keep going."),
        "wwd_smith": ("Wheelwright Dunstan Hoop", "dwarf", "male", 6, "left", 12, True, ["whetstone", "flux_weak", "coal"],
                      "There's four hundred and six wheels in this town, and I've had my hands on every one. They seize up if they're not turned. I've been going round at night with a jack, and I give each of them a bit of a spin, so that they don't lose heart."),
    },
    people={
        "wwd_walker": ("Walkmaster Ansel Thorne", "human", "male", 28, "down", "I shout 'Hold on!' That's the job. The trees lift, and I shout it, and everybody grabs a rail. I've had my mouth open ready for six weeks. The word's still in there."),
        "wwd_crockery": ("Mistress Pearl Ambry", "human", "female", 43, "right", "It's all glued down, dear. The cups are, and the clock is, and Mr. Ambry was, the once. My mother never lost a plate in forty winters. I put one on the table last night with nothing under it. I just left it there. I couldn't sleep."),
        "wwd_cook": ("Cook Jonty Fennel", "human", "male", 40, "up", "You've not had soup until you've had it on the move. You've got to lean. I had a new lad once who was sick for the whole of October. It's all standing still in the pot now, and it doesn't taste right, and I can't tell you why."),
        "wwd_leaf": ("Leaf-Counter Marigold Shaw", "human", "female", 27, "down", "Four thousand and eleven this morning. That's just off that one. They always come down, but they come down behind us, so that you never see it. You don't know what it does to a person, seeing it all in the one heap."),
        "wwd_post": ("Postman Eustace Limb", "forsaken", "male", 9, "left", "I'm the only postman in the Eastern Kingdoms who has to catch his round. I've run after this town with a sack for thirty years. I got here in October, and it was just sitting there. I thought that I'd died. I had to check."),
        "wwd_old": ("Old Corin Marrow", "human", "male", 32, "right", "She's my big sister, is Nan. She's ninety-one, and I'm eighty-four, and I'm still not allowed to use the good scissors. She said goodnight to me, and she went up his ladder, the same as always. When I woke up, he'd gone without us."),
        "wwd_teacher": ("Schoolmaster Bram Oakley", "human", "male", 22, "down", "The first thing that they learn is 'left, right, left, right'. The second thing's geography. I do it by looking out of the window. It's been the same window for six weeks. We've done that lake. I've done it as a sum, and I've done it as a song."),
        "wwd_wheel": ("Carter Rosalind Bench", "human", "female", 37, "left", "I walk behind and I pick up what's dropped. There's hats, and there's kettles, and there was a baby once, he was laughing. I give it all back in the spring. If nobody's going anywhere then nobody drops anything. I never thought I'd miss it."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"wwd_nan", "wwd_scout"}
ELSEWHERE = {
    "wwd_gate": ("wandering_wood", (113, 188), ("Tail-Watcher Sissy Holloway", "human", "female", 16, "left", "I'm at the back. I make sure that nobody gets left. You see all that bare ground behind me? That's us. That's where we were. It'll be bluebells by May, we're very good for the soil.")),
    "wwd_tip": ("wandering_wood", (113, 24), ("Bridge-Finder Jory Pell", "human", "male", 45, "left", "The front tree finds the way over, and the rest of them put their feet where he did. There's a causeway, it's just under the water. They're all stood here, look, with their toes in. They don't know which bit.")),
    "wwd_nutter": ("wandering_wood", (160, 92), ("Swineherd Tuppence Reed", "human", "female", 12, "down", "They follow us for the acorns. We've been stopped so long that they've eaten the lot, and they've got fat on it, and they've got ideas. That one's looking at my lunch. He's been looking at it since Tuesday.")),
    "wwd_sap": ("wandering_wood", (52, 104), ("Sapwife Hester Rudd", "human", "female", 49, "right", "You put your ear against it. Go on. You can hear it going up in the spring, and you can hear it going down in the autumn. It's not doing either. It's holding its breath.")),
    "wwd_painted": ("wandering_wood", (146, 56), ("Woodward Giles Coppice", "human", "male", 25, "left", "There's a white cross on that one, and there's a white cross on that one. I washed them off on Monday. I'm no fool, I know what it means. It means that somebody's noticed we've stopped.")),
    "wwd_scout": ("winter_ground", (72, 130), ("Meg Farthing, Gone Ahead", "human", "female", 25, "right", "There's nine of us who couldn't stand it any more, so we walked. It's only four miles. We've never walked it before! We've always been carried. I'd no idea that it was so far, or that there was so much sky.")),
    "wwd_ice": ("winter_ground", (116, 100), ("Skater Piet Vandermeer", "human", "male", 51, "down", "I'm from Friesland. We wait our whole lives for ice like this. There's a race that they've only run fifteen times. I've been round it four hundred laps, by myself. It's perfect. I keep on thinking that I ought to tell somebody.")),
    "wwd_clerk": ("winter_ground", (160, 122), ("Mr. Percival Hallow, Junior", "human", "male", 32, "left", "It's 'Hallow and Sons'. I'm a son. Father's very pleased. He's always said that the trouble with that wood is that it won't stand still. I drew up the papers myself. I've got very neat writing. I didn't know that there'd be people in it.")),
    "wwd_nan": ("winter_ground", (100, 36), ("Nan Marrow", "human", "female", 15, "down", "You've come a long way to see an old woman, and you've let the cold in. I only popped out for the washing. He's shut the door behind me again. He doesn't mean anything by it. He gets anxious.")),
    "wwd_heronry": ("winter_ground", (68, 90), ("Heronwatcher Silas Quill", "human", "male", 44, "left", "They come down the week before the wood does, every year. You can set your clock by them. I've got them written down back to my great-grandfather. There's a column for 'Wood', and there's a tick in it, and there's a tick, and there's a tick. I've left this year's blank.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
CACHES = {WOOD: (4, 12), WINTER: (4, 15)}
FOUND = {
    "glade": ["There's a ring of holes here, and they're all about as big as your foot, if your foot was a tree's.", "Somebody's swept all of the leaves into a heap, and somebody else has jumped in it.", "It's a clearing. It's only a clearing because everybody's stood round the edge of it."],
    "behind": ["It's been wedged into a root, so that it wouldn't fall off.", "It's got a strap on it, and the strap's done up very tight."],
    "island": ["There's nobody's footprints but yours, and there's a very old hat.", "It's quiet, and it's the sort of quiet that you get when somebody's just stopped walking."],
}
from tools.wandering_wood_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
