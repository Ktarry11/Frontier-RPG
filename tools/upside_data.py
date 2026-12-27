"""
The Upside-Down Forest (31-34), with the town of Taproot, the Crown and two caves. Only for somebody who's prestiged. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_upside.py and
handbuilt_home_upside_deeps.py, the fights are combat/encounters/upside.py, the quests are tools/upside_quests.py, and the plan is docs/upside_down_brief.md.

THE STORY. The trees go down. Their roots are up in the air, holding on to the clouds, and a crew of netters has been taking the clouds away by the barrel, so the trees are slipping. It all grew from one acorn, and Wilhelmina Oakes planted it
when she was six, and she put it in the wrong way up, and she's never told anybody. She's eighty-six.
"""
from tools import handbuilt_home_upside as TW

KEY, PREFIX = "upside", "upd"
WOOD = "The Upside-Down Forest"
CROWN, LARDER, POND = "The Crown", "The Larder", "Under the Pond"
PARENT, DEEPS = WOOD, "handbuilt_home_upside_deeps"
OPEN = {WOOD: "handbuilt_home_upside"}
ZONE_LEVELS = {WOOD: [31, 34], CROWN: [33, 34], LARDER: [31, 32], POND: [32, 33]}
QUEST_MAPS = {"hammerfall": ("tools.handbuilt_hammerfall", "START", None)}
REWARD_START = 133


def _m(template, lo, hi, sprite, shape, school, names, where=WOOD, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Sky Mole": _m("beast_large", 31, 32, "ud_sky_mole", "beast", "physical", ["Digs Up", "Big Pink Hands", "Falls Out of the Roots"]),
    "Red Squirrel With Opinions": _m("beast_fast", 31, 32, "ud_squirrel", "beast", "physical", ["Throws an Acorn", "Up Your Trouser Leg", "Tells You Off"]),
    "Beetle, Wrong Way Up": _m("vermin_sneaky", 31, 32, "ud_bark_beetle", "beast", "physical", ["Pinch", "Rolls Over", "Waves Its Legs"]),
    "Hart With Leaves On": _m("beast_large", 31, 32, "ud_root_stag", "beast", "nature", ["Lowers Its Branches", "Green Hoof", "Rustles Off"]),
    "Tree That's Had Enough": _m("elemental_bruiser", 32, 33, "ud_treant", "bruiser", "nature", ["Swings a Root", "Creaks", "Lets Go of the Cloud"]),
    "Root That Wants a Hand": _m("elemental_bruiser", 32, 33, "ud_strangler", "bruiser", "nature", ["Round Your Boot", "Pulls Itself Up on You", "Won't Be a Bridge"]),
    "Boar, Mostly Moss": _m("beast_large", 32, 33, "ud_moss_boar", "beast", "physical", ["Tusk", "Soft Landing", "Goes Straight Through"]),
    "Spider Gone Down for the Winter": _m("vermin_sneaky", 32, 33, "ud_spider", "beast", "nature", ["Drops Up", "Green Thread", "Bites Your Hat"]),
    "Owl in a Burrow": _m("beast_fast", 32, 33, "ud_burrow_owl", "beast", "physical", ["Out of the Ground", "Both Feet", "Looks Offended"]),
    "Bat That Stands Up Straight": _m("beast_fast", 32, 33, "ud_ground_bat", "beast", "physical", ["Flaps at You", "Small Teeth", "Gets Dizzy"]),
    "Cross Little Sprite": _m("elemental_caster", 32, 33, "ud_sprite", "caster", "arcane", ["Spark", "Pulls Your Hair", "Fetches Her Sisters"]),
    "Cloud-Netter": _m("humanoid_rogue", 33, 34, "ud_netter", "warrior", "physical", ["Boat Hook", "Net Over Your Head", "Paid by the Barrel"]),
    "Cloud on a Rope": _m("elemental_caster", 33, 34, "ud_cloud_ray", "caster", "frost", ["Rains on You", "Tugs", "Small Thunder"]),
    "The Fox Who Fell Up": _m("beast_fast", 32, 32, "ud_rare_fox", "rare", "arcane", ["Lands on Its Feet, Overhead", "Red Streak", "Laughs at You From Up There", "Down Again"], mult=1.7),
    "The Sunday Moth": _m("vermin_sneaky", 33, 33, "ud_rare_moth", "rare", "nature", ["Best Wings On", "Gold Powder", "Round the Lamp", "Won't Be Brushed Off"], mult=1.7),
    "The Hill That Walked Off": _m("beast_large", 33, 33, "ud_rare_tortoise", "rare", "nature", ["Sits Down", "Whole Copse on Its Back", "Slow and Then Not", "Beak Like a Gate"], mult=1.8),
    "Drury, Who Sells It by the Barrel": _m("humanoid_caster", 34, 34, "ud_boss_netter", "rare", "frost", ["Cold Snap", "Ties It Off", "Has a Permit", "Lets the Winch Go"], mult=1.8),
    # ---------------------------------------------------------------- the Crown
    "Borer in the Bole": _m("vermin_sneaky", 33, 34, "ud_root_crawler", "beast", "physical", ["Drills", "Sawdust in Your Eyes", "In One Side"], CROWN),
    "Leaf Mite, Well Fed": _m("vermin_sneaky", 33, 34, "ud_leaf_mite", "beast", "nature", ["Nibbles", "Too Fat to Fly", "Sits on You"], CROWN),
    "Sprite Who's Allergic": _m("elemental_caster", 33, 34, "ud_petal", "caster", "arcane", ["Sneezes", "Blows Its Nose on You", "Pollen Everywhere"], CROWN),
    "Loose Petal": _m("elemental_caster", 34, 34, "ud_petal", "caster", "nature", ["Soft Slap", "Drifts Over Your Face", "Smells Lovely"], CROWN),
    "Bough With a Grudge": _m("elemental_bruiser", 33, 34, "ud_crown_guard", "bruiser", "nature", ["Whips Back", "Knots Up", "Remembers Being Climbed"], CROWN),
    "Old Hollow": _m("elemental_bruiser", 34, 34, "ud_boss_hollow", "boss", "nature", ["Root Like a Leg", "Groans", "Nobody's Been In for Years"], CROWN, 2.5),
    "The Owl Who Sleeps Standing Up": _m("beast_large", 34, 34, "ud_boss_owl", "boss", "physical", ["Wing Across the Ear", "Talons", "You Woke It"], CROWN, 2.5),
    "Puddle That Fell In": _m("elemental_caster", 34, 34, "ud_boss_puddle", "boss", "frost", ["Slaps You", "Cold All Down Your Back", "Wants to Go Home"], CROWN, 2.5),
    "The Star-Moss": _m("elemental_bruiser", 34, 34, "ud_boss_star", "boss", "arcane", ["Glowing Fist", "Spores Like Sparks", "Thinks It's the Sky"], CROWN, 2.6),
    "What's Eating the Blossom": _m("beast_large", 34, 34, "ud_boss_eater", "boss", "nature", ["Mouth All the Way Round", "Sticky", "Room for One More"], CROWN, 2.8),
    "The Squirrel Who Remembers Where": _m("beast_large", 34, 34, "ud_boss_squirrel", "boss", "physical", ["Tail Like a Broom", "Front Teeth", "It Was HERE"], CROWN, 2.7),
    # ---------------------------------------------------------------- the caves
    "Squirrel on Guard": _m("beast_fast", 31, 32, "ud_squirrel", "beast", "physical", ["Halt", "Hazelnut", "Chatters for Help"], LARDER),
    "Weevil in the Stores": _m("vermin_sneaky", 31, 32, "ud_leaf_mite", "beast", "physical", ["Snout", "Out of the Nut", "Eats the Label"], LARDER),
    "The One Who's Been Counting": _m("beast_large", 32, 32, "ud_boss_mole", "boss", "physical", ["Taps You on the Head", "Claw", "Now I'll Have to Start Again"], LARDER, 2.4),
    "Diving Beetle": _m("vermin_sneaky", 32, 33, "ud_bark_beetle", "beast", "physical", ["Oars", "Bubble", "Nips Your Ankle"], POND),
    "Water-Spider's Aunt": _m("vermin_sneaky", 32, 33, "ud_spider", "beast", "nature", ["Bell of Air", "Bite", "Doesn't Approve"], POND),
    "The Newt on the Ceiling": _m("beast_large", 33, 33, "ud_newt", "boss", "frost", ["Wet Slap", "Tail", "Upside Down to You"], POND, 2.4),
}
HEAVY = {"Old Hollow": "Falls Over On You", "The Owl Who Sleeps Standing Up": "Wide Awake", "Puddle That Fell In": "Splash", "The Star-Moss": "Falls Out of the Sky", "What's Eating the Blossom": "Swallows", "The Squirrel Who Remembers Where": "Cheekful", "The One Who's Been Counting": "Whole Sack of Them",
         "The Newt on the Ceiling": "Lets Go of the Ceiling"}
HEROIC_ONLY = ("The Squirrel Who Remembers Where",)
TABLES = {
    WOOD: {"open_zone": {"Sky Mole": 4, "Beetle, Wrong Way Up": 3, "Red Squirrel With Opinions": 3}, "subzones": {
        "Taproot": None, "The Old Well": {"Tree That's Had Enough": 4, "Bat That Stands Up Straight": 4, "The Fox Who Fell Up": 0}, "The Green Well": {"Hart With Leaves On": 5, "Spider Gone Down for the Winter": 4}, "The Gold Well": {"Owl in a Burrow": 4, "Cross Little Sprite": 4, "The Sunday Moth": 0},
        "The Red Well": {"Root That Wants a Hand": 5, "Boar, Mostly Moss": 4}, "The Hanging Water": {"Cross Little Sprite": 4, "Beetle, Wrong Way Up": 4}, "The Nettery": {"Cloud-Netter": 6, "Cloud on a Rope": 4, "Drury, Who Sells It by the Barrel": 0}, "The Slip": {"Tree That's Had Enough": 5, "Root That Wants a Hand": 3},
        "The Low Wood": {"Boar, Mostly Moss": 5, "Red Squirrel With Opinions": 3, "The Hill That Walked Off": 0}}},
}
_N = {"herb_kingsblood": 3, "herb_liferoot": 3, "herb_fadeleaf": 2, "herb_goldthorn": 2, "ore_iron": 3, "ore_silver": 1, "ore_mithril": 1}
NODES = {"upside-down_forest": {"slots": 26, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Fox Who Fell Up": [("Brush That Points Up", "back", "of the Monkey", _a("cloth"), A), ("Fox-Fast Gloves", "hands", "of the Tiger", _a("leather"), A), ("Laughing Fang", "main_hand", "of the Tiger", _w("dagger"), A), ("Hoop It Jumped Through", "ring", "of the Sorcerer", None, I)],
    "The Sunday Moth": [("Best Wings, Folded", "shoulder", "of the Prophet", _a("cloth"), H), ("Powder-Gold Sash", "waist", "of the Invoker", _a("cloth"), I), ("Lamp It Couldn't Leave", "off_hand", "of the Restorer", None, H), ("Dusted Links", "chest", "of the Eagle", _a("mail"), Y)],
    "The Hill That Walked Off": [("Piece of the Hill", "off_hand", "of the Defender", _w("shield"), S), ("Copse-Crowned Helm", "head", "of the Champion", _a("plate"), S), ("Slow Boots", "feet", "of the Defender", _a("plate"), S), ("Beak Pendant", "neck", "of the Tiger", None, A)],
    "Drury, Who Sells It by the Barrel": [("Drury's Permit", "off_hand", "of the Sorcerer", None, I), ("Winch Handle", "main_hand", "of the Champion", _w("mace_1h"), S), ("Oilskin With Deep Pockets", "chest", "of the Tiger", _a("leather"), A), ("Cloud-Wet Gauntlets", "hands", "of the Eagle", _a("mail"), Y)],
    "Old Hollow": [("Bark Breastplate", "chest", "of the Defender", _a("plate"), S), ("Knot From the Inside", "ring", "of the Prophet", None, H), ("Heartwood Wand", "ranged", "of the Invoker", _w("wand"), I), ("Root-Laced Boots", "feet", "of the Monkey", _a("leather"), A)],
    "The Owl Who Sleeps Standing Up": [("Feathered Nightcap", "head", "of the Sorcerer", _a("cloth"), I), ("Talon on a Stick", "two_hand", "of the Champion", _w("polearm"), S), ("Owl-Down Mantle", "shoulder", "of the Tiger", _a("leather"), A), ("Lid of One Eye", "neck", "of the Prophet", None, H)],
    "Puddle That Fell In": [("Wellingtons", "feet", "of the Prophet", _a("cloth"), H), ("Rain-Barrel Lid", "off_hand", "of the Defender", _w("shield"), S), ("Drip on a String", "neck", "of the Invoker", None, I), ("Damp Bracers", "wrist", "of the Eagle", _a("mail"), Y)],
    "The Star-Moss": [("Glowing Handwraps", "hands", "of the Prophet", _a("cloth"), H), ("Moss-Grown Blade", "main_hand", "of the Champion", _w("sword_1h"), S), ("Girdle That Lights the Way", "waist", "of the Eagle", _a("plate"), X), ("Star You Can Reach", "ring", "of the Tiger", None, A)],
    "What's Eating the Blossom": [("Silk It Meant to Use", "back", "of the Prophet", _a("cloth"), H), ("Chewed Bough", "two_hand", "of the Sorcerer", _w("staff"), I), ("Petal-Lined Leggings", "legs", "of the Tiger", _a("leather"), A), ("Greaves, Green Forever", "legs", "of the Champion", _a("plate"), S)],
    "The Squirrel Who Remembers Where": [("The One It Was Looking For", "ring", "of the Champion", None, S), ("Nut-Brown Hood", "head", "of the Monkey", _a("leather"), A), ("Bow of Bent Hazel", "ranged", "of the Hunt", _w("bow"), A), ("Robe Full of Pockets", "chest", "of the Prophet", _a("cloth"), H)],
    "The One Who's Been Counting": [("Tally Stick", "main_hand", "of the Restorer", _w("mace_1h"), H), ("Spectacles on a Cord", "neck", "of the Sorcerer", None, I), ("Digger's Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Velvet Waistcoat", "chest", "of the Monkey", _a("leather"), A)],
    "The Newt on the Ceiling": [("Newt-Skin Girdle", "waist", "of the Tiger", _a("leather"), A), ("Ripple, Set in Silver", "ring", "of the Invoker", None, I), ("Hood of the Other Way Up", "head", "of the Eagle", _a("mail"), Y), ("Lily-Stem Wand", "ranged", "of the Prophet", _w("wand"), H)],
}
LORE = {
    CROWN: "If you want to get to the top of a tree here, you've got to go down. It's two hundred and eleven steps on the inside of the trunk, and then it opens out, and there are boughs, and then there are leaves, and then you're standing in the crown of it with the wind in your face. It flowers once in eighty years. It's got one flower.",
    LARDER: "Four thousand and eleven acorns, two thousand hazels, and one shelf that's marked 'Not Sure.' It isn't the squirrels who count them. They only bring them in. The squirrels can't count, and they know it, and it worries them, so they've hired somebody.",
    POND: "The pools don't sit on anything. If you go in at the bottom, and swim up, then you come out inside, and it's a whole small round world in there with its own sun. The sun's a hole in the leaves. Everything that lives there thinks it's the right way up, and it's been very patient with visitors.",
    "Old Hollow": "It's the first door in the trunk, and it's been hollow since before there was a town. Children used to keep things in it. It didn't mind that. Then they all grew up, and nobody came and got them, and it's been standing there with its arms full of other people's marbles ever since.",
    "The Owl Who Sleeps Standing Up": "It ought to be hanging by its feet, if it was going to do the thing properly. All the other birds do. It tried it once, and it fell on its head, or it fell on the sky, it's never been sure. It sleeps standing up now, and it'd rather that nobody saw.",
    "Puddle That Fell In": "It was a pool, and a perfectly good one. It used to hang between two roots, and it had a frog. Then the clouds went, and the roots shook, and it slid off, and it went all the way down the Well. It's landed in a bough. It keeps on raining itself back up at the hole.",
    "The Star-Moss": "There's no sky down there, so the tree's grown one. It's a sort of moss, and it lights up at night, and it's got all of the stars in the right places. It's been told that it's very like. It's started to think that the other one's the copy.",
    "What's Eating the Blossom": "It's only a caterpillar. It isn't wicked, and it doesn't know what it's in. It hatched in the bud, eighty years ago this spring, and it's been waiting just as long as everybody else has. It's got one idea, and the idea is breakfast.",
    "The Squirrel Who Remembers Where": "They bury ten thousand each, and they forget nine, and that's how you get a wood. There's one that never forgot any. It knows where every single one of them is. It's never been able to eat one, because there's always another that it'd have to go and check on.",
    "The One Who's Been Counting": "He's a mole, and he can't see a thing, so he does it by feel. He's very good, and he's very expensive. He'd got as far as four thousand and eleven when you knocked.",
    "The Newt on the Ceiling": "It's got a smile that it can't do anything about. It's been standing on what you'd call the ceiling, watching you walk about on what it calls the ceiling, and it's decided that somebody ought to help you down.",
}
TOWN = dict(
    map=TW, inn="upd_innkeeper", trainers={"upd_tauren": ["herbalism"], "upd_orc": ["leatherworking", "skinning"], "upd_nurse": ["alchemy", "cooking"]},
    box=("mailbox_upd_innkeeper", (108, 170), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. The slot's in the bottom of it. Somebody's written 'POST UPWARD, PLEASE' in very patient capitals."),
    vendors={
        "upd_innkeeper": ("Innkeeper Rosamund Teague", "human", "female", 34, "down", 32, False, ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Bedrooms are down the stairs, and the cellar's up. You'll get it wrong for the first week, and I've put a cushion on the beam. If you hear a creak in the night, then that's only the tree. If you hear a creak, and then your tea slides, you come and wake me. I can bind your hearth here."),
        "upd_shop": ("Kwabena Asante, Rope and Hooks", "human", "male", 36, "left", 32, False, ["healing_potion_superior", "mana_potion_superior", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "What have you got on your belt? Is that all? You want a hook on it, friend. I sell four sizes of hook. People come out of Hillsbrad with a good stout pair of boots on, and they say, 'I've been in a wood before.' I say, 'You've been in one of the *old-fashioned* ones.'"),
        "upd_smith": ("Hilde Barkbiter, Smith", "dwarf", "female", 21, "left", 32, True, ["whetstone", "flux_weak", "coal"],
                      "I've got the only chimney in the wood that goes down. It draws beautifully. There's an owl at the bottom who isn't speaking to me. I came for the iron, it gets pulled up in the roots, you can just go along and pick it like apples. I'd recommend a helmet. It's good for business, and it's also the apples."),
    },
    people={
        "upd_mayor": ("Alderman Piotr Lis", "human", "male", 47, "down", "We've an inch a night. I've put a nail in the wall, and I measure from it. It doesn't sound like much, does it? There was another town, over at the Slip, and they were an inch a night for a year, and nobody liked to make a fuss. One Tuesday it was all of the inches at once."),
        "upd_gardener": ("Wilhelmina Oakes", "human", "female", 50, "right", "I'm eighty-six, and I was born over there, before there was a wood. It was a field. It was a *very* flat field. People are always asking me how it started, on account of my being the oldest. I say, 'I couldn't tell you, dear.' Would you like a biscuit? There's hazelnut in them."),
        "upd_troll": ("Zunji of the Hanging Pools", "troll", "female", 16, "up", "You want to swim, you got to jump! You run, an' you jump, an' you go in at de bottom, an' your head come out at de top, an' dere you are, sittin' in de sky wit' your feet hangin' out. De first time, I scream. De second time I scream too. It's de best t'ing in de world, mon."),
        "upd_orc": ("Morgha, Who Walks the Roots", "orc", "female", 58, "left", "I was a siege-climber. Forty feet of wet wall, at night, with a knife in my teeth. I thought that I was a brave woman. I walked out on a root here, across the Green Well, and I looked down, and there was a bird flying. I was looking at its *back*. I sat down. I was there until Thursday."),
        "upd_undead": ("Cuthbert Nagle, Forsaken", "forsaken", "male", 19, "left", "I'd been underground before, naturally. I hadn't cared for it. I heard about this place, and I thought, 'Down there's where the leaves are.' Well, nobody tells you that, do they? They put you in a hole, and they say a few words, and they don't say that it might be only the wrong hole."),
        "upd_tauren": ("Halona Skyroot", "tauren", "female", 14, "right", "My mother taught me that a tree's got its feet in the earth and its hands in the sky. I came here, and I looked at them, and I thought that they'd got it wrong. Then I lay on my back for a day. They're holding hands with it. I don't think that I'd ever seen a tree hold on to something before."),
        "upd_postie": ("Femi Adeola, Postman", "human", "male", 44, "down", "I do Hillsbrad on Mondays, and I do here on Tuesdays, and I'm sick on Wednesdays. It's the coming back up. I like it, though. I've never had a round where people were so pleased to get a letter. They always look at the stamp, to see which way the head is, and they say, 'Ah, bless.'"),
        "upd_nurse": ("Signe Dahlgren, Bone-Setter", "human", "female", 23, "right", "It's ankles, mostly, and it's heads. When they fall down it's an ankle, and when they fall up it's a head. I had a man last week who'd done both. I asked him how, and he drew it for me, and I've pinned it to the wall. I look at it when I'm sad."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"upd_green", "upd_waters", "upd_low", "upd_slip", "upd_gold"}
ELSEWHERE = {
    "upd_green": ("upside-down_forest", TW.NPCS["green"], ("Tam Birkett, Forester", "human", "male", 28, "left", "I fell *in* love with this one. It's the greenest. You lie on your stomach, on a root, and put your chin on your hands, and it's all going on down there. There's weather. There's a pair of buzzards that I've been watching since March, and I've only ever seen the tops of them.")),
    "upd_waters": ("upside-down_forest", TW.NPCS["waters"], ("Perla Vidal, Pool-Keeper", "human", "female", 55, "left", "I skim them. You get leaves, and you get frogs who've lost count. That little one over there's new, it was only a drop in the spring. They start off as a drop, on the end of a root, and if nobody walks into it, then it grows. I've put a flag on it. It's got two water boatmen already. They're very proud.")),
    "upd_low": ("upside-down_forest", TW.NPCS["low"], ("Ulrika Frost, of the Nursery", "human", "female", 44, "right", "Hush, they can hear you. These are the little ones. They've come up the ordinary way, and they don't know why, and the big ones go over the top of them with their roots all waving about, and nobody says anything. I tell them that there's nothing wrong with it. I tell them that there are whole forests like that. I don't think that they believe me.")),
    "upd_slip": ("upside-down_forest", TW.NPCS["slip"], ("Ignatius Boyle, at the Edge", "human", "male", 39, "left", "There were sixty of us in that one. We all got out, thank God, it was a Tuesday, and they were at market. It went in the time that it takes to say it. It let go of the sky, and there was a sort of a sigh, and there was a hole. I come and sit here. My hat's down there. I know that it's stupid, it's just that it was a very good hat.")),
    "upd_gold": ("upside-down_forest", TW.NPCS["gold"], ("Shu-Fen Liang, Leaf-Catcher", "human", "female", 31, "right", "You've come at the wrong time of the year for it! In the autumn they come *up*. The whole Well lets go at once. They come up past you, gold, thousands of them, and they don't make a sound, and they go on up through the roots until you can't see them. I've got a net. I've never used it. I always think, 'I'll catch the next one.'")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {WOOD: (4, 33)}
FOUND = {
    "glade": ["There's a swing here. It's tied to a root, and it goes up.", "Somebody's planted a row of beans, and they've grown straight down, and there's a very small harvest festival going on in the hole.", "There's a bird's nest on the ground, the right way up, with a sign next to it that says 'MIND YOUR FEET, SHE'S SHY.'"],
    "behind": ["It's in behind the root, where the bark's come away, with a marble and half of a biscuit.", "Somebody's pushed it into a knot hole, and then a second knot's grown over the top of it."],
    "island": ["You're standing on the end of a root, with a cloud all round your knees.", "It's as high as you can go. From up here all of the wells look like buttons."],
}
from tools.upside_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
