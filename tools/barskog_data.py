"""
Barskog (60), the first country of Thunvald's old road (docs/thunvald_plan.md, docs/barskog_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_barskog.py and handbuilt_home_barskog_deeps.py, the fights are combat/encounters/barskog.py and the quests are tools/barskog_quests.py.

THE STORY. It's dark by three. Every house has a lamp in the window, and it's left burning all night, and it's for whoever's still out there. People get lost. Now and then the whole wood goes silent, all at once, and if you're in it when that happens then you don't know which way you were walking. That's when the Hunt comes by. There's a horn, and hounds, and in the morning there's
somebody who isn't there. So they bar the door, and they light the lamp. Halla's lit hers for fifty-one years, for her brother. The Hunt isn't hunting anybody. It's looking for them. It's everybody who was ever lost, and they've joined on at the back, and they go round and round in the dark with a horn, calling the others in. Nobody's ever left a door open.
"""
from tools import handbuilt_home_barskog as TW

KEY, PREFIX = "barskog", "bsk"
LAND = "Barskog"
HALL, INSIDE, DEN = "The Night Hall", "Inside the Grandmother", "The Winter Den"
PARENT, DEEPS = LAND, "handbuilt_home_barskog_deeps"
OPEN = {LAND: "handbuilt_home_barskog"}
ZONE_LEVELS = {LAND: [60, 60], HALL: [60, 60], INSIDE: [60, 60], DEN: [60, 60]}
QUEST_MAPS = {}
REWARD_START = 53
LIFT, QUEST_LIFT = 16, 13            # rares and bosses 76, quests 74 and 75


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Three O'Clock Wolf": _m("beast_fast", "th_night_wolf", "beast", "physical", ["Out of the Blue Dark", "Goes for the Lantern", "Walks Where You Walked"]),
    "Snow Lynx": _m("beast_fast", "th_snow_lynx", "beast", "physical", ["Off a Low Branch", "No Sound at All", "Ears Like Paintbrushes"]),
    "Birch Elk": _m("beast_large", "th_birch_elk", "beast", "physical", ["Moss on the Antlers", "Stamps the Ice", "Won't Move Over"]),
    "Wick-Moth": _m("beast_fast", "th_window_moth", "beast", "holy", ["Round and Round the Light", "Dust Off the Wings", "Beats on the Glass"]),
    "Snow Ape": _m("beast_large", "th_snow_ape", "beast", "frost", ["Throws a Tree", "Big Cold Hands", "Sits on You"]),
    "Walking Birch": _m("elemental_bruiser", "th_walking_birch", "warrior", "nature", ["Peels", "White Arms", "Wasn't There a Minute Ago"]),
    "Rider at the Back": _m("humanoid_ranged", "th_hunt_rider", "warrior", "frost", ["Calls Your Name Wrong", "Cold Arrow", "Come Along, Come Along"]),
    "Somebody Still Looking": _m("humanoid_warrior", "th_hunt_guest", "warrior", "frost", ["Took You for Somebody Else", "Holds On to Your Coat", "Which Way Is Home?"]),
    "Soft Paws at the Door": _m("beast_fast", "th_rare_lynx", "rare", "shadow", ["Tries the Latch", "Has Had the Cream", "Two Green Lamps", "Up on the Roof Beam"], mult=1.9),
    "The Elk Who Holds the Ford": _m("beast_large", "th_rare_elk", "rare", "frost", ["You Shall Go Round", "Cracks the River", "Head Down, and Waiting", "Breath Like a Kettle"], mult=2.0),
    "Old Half-Past-Four": _m("beast_fast", "th_rare_oldwolf", "rare", "physical", ["Has Your Scent", "Slow, but He Gets There", "Three Good Teeth", "Always After Dark"], mult=1.9),
    # ---------------------------------------------------------------- the Night Hall
    "Hound of the Hunt": _m("beast_fast", "th_night_wolf", "beast", "frost", ["Found You!", "Cold Nose", "Bays for the Others"], HALL),
    "Guest at the Long Table": _m("humanoid_warrior", "th_hunt_guest", "warrior", "frost", ["Is That Seat Taken?", "Hands Like Ice", "Won't Let You Up"], HALL),
    "Rider Come In From the Dark": _m("humanoid_ranged", "th_hunt_rider", "warrior", "frost", ["Bow Still Strung", "Snow Off the Cloak", "Whistles Up a Hound"], HALL),
    "Singer Who's Lost the Words": _m("humanoid_caster", "th_hunt_horn", "caster", "arcane", ["Same Verse Again", "Hums It at You", "Starts From the Beginning"], HALL),
    "The First Hound": _m("beast_large", "th_boss_firsthound", "boss", "frost", ["Good Nose", "Won't Let Go of Your Sleeve", "Herds You"], HALL, 2.6),
    "The Man Who Blows the Horn": _m("humanoid_warrior", "th_boss_horn", "boss", "frost", ["One Long Note", "Staff on the Flagstones", "Can You Hear Me?"], HALL, 2.6),
    "Three Who Came In Together": _m("humanoid_caster", "th_spare_elders", "boss", "arcane", ["All Talking at Once", "Hand in Hand in Hand", "Tell It Their Own Way"], HALL, 2.7),
    "The Stag They've Never Caught": _m("beast_large", "th_boss_whitestag", "boss", "holy", ["Over the Table", "Seven Lamps on Each Horn", "Looks Back to See if You're Coming"], HALL, 2.7),
    "The Green Huntsman": _m("humanoid_warrior", "th_boss_green_huntsman", "boss", "nature", ["Arrow With a Light on It", "Holly in Your Eyes", "Counts You In"], HALL, 2.9),
    "What Puts the Lamps Out": _m("elemental_caster", "th_boss_nobody", "boss", "shadow", ["Pinches the Wick", "No Sound, No Light", "Never Been Anywhere"], HALL, 2.8),
    # ---------------------------------------------------------------- the caves
    "Grandmother's Beetle": _m("beast_large", "th_bark_beetle", "beast", "nature", ["Long Slow Bite", "Sawdust in Your Eyes", "Knocks Twice"], INSIDE),
    "Angry Splinter": _m("elemental_bruiser", "th_walking_birch", "warrior", "nature", ["As Long as a Spear", "Under the Nail", "Dry as a Bone"], INSIDE),
    "The Worm Who's Read Every Ring": _m("beast_large", "th_boss_ringworm", "boss", "nature", ["Back to the Beginning", "Chews Through a Century", "Round Again"], INSIDE, 2.4),
    "Dormouse With a Grudge": _m("vermin_sneaky", "th_barley_mouse", "beast", "physical", ["You've Woken the Lot", "Fat, and Quick With It", "Yawns, and Then Bites"], DEN),
    "Icicle, Dropped": _m("elemental_caster", "th_draft", "caster", "frost", ["Straight Down", "Down the Back of Your Neck", "In Several Pieces"], DEN),
    "The She-Bear Who Was Nearly Asleep": _m("beast_large", "th_boss_denbear", "boss", "physical", ["Five More Minutes", "Rolls Over", "Up on Her Back Legs"], DEN, 2.4),
}
HEAVY = {"The First Hound": "Brings You Back", "The Man Who Blows the Horn": "Everybody Hears It", "Three Who Came In Together": "All Three at Once", "The Stag They've Never Caught": "Lowers His Head", "The Green Huntsman": "Looses the Lot", "What Puts the Lamps Out": "Out Goes Yours",
         "The Worm Who's Read Every Ring": "Skips to the End", "The She-Bear Who Was Nearly Asleep": "Now She's Awake"}
HEROIC_ONLY = ("What Puts the Lamps Out",)
TABLES = {
    LAND: {"open_zone": {"Three O'Clock Wolf": 4, "Snow Lynx": 3, "Birch Elk": 2, "Walking Birch": 2, "Snow Ape": 1}, "subzones": {
        "Kveldsro": None, "The Stair's Head": None, "Lamp Lane": {"Three O'Clock Wolf": 5, "Wick-Moth": 4, "Old Half-Past-Four": 0}, "The Root-Hole": {"Snow Ape": 5, "Birch Elk": 3}, "The Elk Ford": {"Birch Elk": 7, "The Elk Who Holds the Ford": 0}, "The Birch Rooms": {"Walking Birch": 6, "Snow Lynx": 3, "Soft Paws at the Door": 0},
        "The Huntsman's Table": {"Rider at the Back": 5, "Somebody Still Looking": 4}, "The Stillness": {"Somebody Still Looking": 6, "Rider at the Back": 2}, "The Long Trunk": {"Snow Ape": 3, "Wick-Moth": 3, "Three O'Clock Wolf": 3}}},
}
_N = {"herb_icecap": 4, "herb_dreamfoil": 3, "herb_golden_sansam": 2, "ore_thorium": 4}
NODES = {"barskog": {"slots": 32, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Soft Paws at the Door": [("Gloves That Don't Knock", "hands", "of the Tiger", _a("leather"), A), ("Cream-Jug Charm", "neck", "of the Restorer", None, H), ("Latch, Lifted", "main_hand", "of the Monkey", _w("dagger"), A), ("Roof-Beam Cloak", "back", "of the Eagle", _a("cloth"), X)],
    "The Elk Who Holds the Ford": [("Antler, Six Points of It", "two_hand", "of the Champion", _w("polearm"), S), ("River-Ice Breastplate", "chest", "of the Defender", _a("plate"), S), ("Ford-Holder's Greaves", "legs", "of the Hunt", _a("mail"), Y), ("Frozen Breath Vial", "off_hand", "of the Invoker", None, I)],
    "Old Half-Past-Four": [("Third-Best Tooth", "main_hand", "of the Champion", _w("sword_1h"), S), ("Gray Muzzle Hood", "head", "of the Tiger", _a("leather"), A), ("Patience, in Silver", "ring", "of the Defender", None, S), ("Pads Worn Smooth", "feet", "of the Hunt", _a("mail"), A)],
    "The First Hound": [("Collar With No Name On", "neck", "of the Champion", None, S), ("Cold-Nose Gauntlets", "hands", "of the Hunt", _a("mail"), Y), ("Lead That She Never Needed", "ranged", "of the Sorcerer", _w("wand"), I), ("Hound-Warmer", "back", "of the Prophet", _a("cloth"), H)],
    "The Man Who Blows the Horn": [("Staff for Banging on Floors", "two_hand", "of the Invoker", _w("staff"), I), ("Mantle of the Long Note", "shoulder", "of the Champion", _a("plate"), S), ("Mouthpiece, Still Warm", "ring", "of the Restorer", None, H), ("Boots for Going Round Again", "feet", "of the Monkey", _a("leather"), A)],
    "Three Who Came In Together": [("Belt That Fits All Three", "waist", "of the Defender", _a("plate"), S), ("The One Lantern Between Them", "off_hand", "of the Prophet", None, H), ("Robe of the Middle One", "chest", "of the Sorcerer", _a("cloth"), I), ("Hatchet They Took Turns With", "main_hand", "of the Tiger", _w("axe_1h"), A)],
    "The Stag They've Never Caught": [("Crown of Fourteen Lamps", "head", "of the Restorer", _a("cloth"), H), ("Maul Like a Hoof Coming Down", "two_hand", "of the Champion", _w("mace_2h"), S), ("Leggings of the Near Miss", "legs", "of the Monkey", _a("leather"), A), ("Snow-White Tassets", "waist", "of the Eagle", _a("mail"), Y)],
    "The Green Huntsman": [("Bow With a Light on the Tip", "ranged", "of the Hunt", _w("bow"), A), ("Coat of Everybody's Coats", "chest", "of the Tiger", _a("leather"), A), ("Shield Hung by the Door", "off_hand", "of the Defender", _w("shield"), S), ("Holly-Berry Seal", "ring", "of the Invoker", None, I)],
    "What Puts the Lamps Out": [("Candle-Snuffer", "main_hand", "of the Invoker", _w("mace_1h"), I), ("Shoulders Nobody Saw", "shoulder", "of the Tiger", _a("leather"), A), ("Bracers of No Sound at All", "wrist", "of the Defender", _a("plate"), S), ("Last Inch of Wick", "neck", "of the Eagle", None, X)],
    "The Worm Who's Read Every Ring": [("Ring Number Nine Hundred", "ring", "of the Monkey", None, A), ("Heartwood Hafted Axe", "two_hand", "of the Champion", _w("axe_2h"), S), ("Page Made of Bark", "off_hand", "of the Restorer", None, H), ("Bore-Hole Bracers", "wrist", "of the Hunt", _a("mail"), Y)],
    "The She-Bear Who Was Nearly Asleep": [("Blanket She Was Using", "back", "of the Defender", _a("leather"), S), ("Claw, Trimmed for Winter", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Mittens the Wrong Way Round", "hands", "of the Prophet", _a("cloth"), H), ("Den-Dark Legplates", "legs", "of the Champion", _a("plate"), S)],
}
LORE = {
    HALL: "You'll not find it in the daytime. There's a gate there, between two trees, and you can walk round it. But if you're out after the lamps are lit, and it's gone quiet, then there's a light on the other side, and somebody's laughing. It's a long hall with a fire down the middle. There's a place laid at the table, and it's got your name on it. They've spelled it wrong.",
    INSIDE: "She came down in the autumn, all in one night, and nobody'd touched her. She was nine hundred years old. You can walk up the middle of her now. The rings go by on both sides like the pages in a book, there's a fat year and a thin year, and there's one that's gone black. Something's in there ahead of you, and it's reading.",
    DEN: "It's warm in there. That's the first thing. There's breath hanging on the roof of it, and it freezes, and it drops on you. Everything that sleeps through the winter has got in here together, and there's been an agreement about it for longer than anybody can remember. Nobody eats anybody until the spring. You weren't there when they agreed it.",
    "The First Hound": "She was only a farm dog. She went out one night to look for a boy, and she found him, and by then she didn't know the way back either. So she kept hold of his sleeve, and she waited. Somebody came along with a horn. She's found four hundred and eleven of them since then. She's never once bitten anybody. It's only that she won't let go.",
    "The Man Who Blows the Horn": "You blow it so that they'll know which way to walk. That's all that it's for. He's stood at the edge of every village in this wood, and he's blown it as loud as he could, and every time he's heard the bolts go across. He's thought about changing the tune.",
    "Three Who Came In Together": "There were three of them, and one lantern. They'd each thought that one of the other two knew the way. They've been arguing about it for a hundred and sixty years, and they've never let go of each other's hands. They'll all tell you about it. You'd better sit down.",
    "The Stag They've Never Caught": "They don't want to catch him. He's got a light on every point, and he's always just a bit ahead, and if you follow him then you get somewhere. It's just that he goes so fast. They've been trying to ask him to slow down.",
    "The Green Huntsman": "He was the warden here, when the stair was new. There was a night when the whole wood went quiet, and there were forty people out in it, and he put on his green coat and went to look for them. He found thirty-nine. He's still got the one to find. He's picked up a good many others on the way, and he can't send them home, since he's tried, and the doors are shut. So he keeps them warm. He'll not be pleased to see you. You're out after dark.",
    "What Puts the Lamps Out": "It isn't anybody. You'll want it to be, but it isn't. It's what's there when the big sound stops, and it's been there since before there was one. It doesn't hate you. It goes along Lamp Lane, and it gets to a lamp, and then there isn't one.",
    "The Worm Who's Read Every Ring": "It started at the bark, and it's been going in toward the middle. It's read every summer that she ever had. It can tell you when there was a fire, and when there was a wedding under her, and it can tell you the year when she first felt something in the ground go *thump*. It's nearly at the beginning now. It's going slower and slower. It doesn't want to find out that it's finished.",
    "The She-Bear Who Was Nearly Asleep": "She'd got one more to count. She has three cubs, and a dormouse, and some bats, and a fox who's no trouble. She counts all of them in, and then she can drop off. She'd got as far as the bats. Then you trod on something.",
}
TOWN = dict(
    map=TW, inn="bsk_innkeeper", trainers={"bsk_dwarf": ["mining", "blacksmithing"], "bsk_troll": ["herbalism", "alchemy"], "bsk_dead": ["enchanting"]},
    box=("mailbox_bsk_innkeeper", (128, 64), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox, and it's got a small lamp on top, so that the letters can find it."),
    vendors={
        "bsk_innkeeper": ("Ingunn Wide-Door", "kharad", "female", 1, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Come in, come in, and shut it behind you! Now, there's a place at the end of the table that's always laid. We put a bowl out every night. It's for whoever comes, and nobody's ever come, and I'd nearly given up on it. You sit yourself down. I can bind your hearth to this one. It hasn't gone out since my great-grandmother's time."),
        "bsk_shop": ("Solveig Tallow-Hand", "kharad", "female", 14, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "It's candles, mostly. You'd be amazed at how many we get through. There's the big ones, for the windows, those'll do you from three o'clock until nine in the morning. And there's a little one for your pocket. If it goes quiet, then you light that, and you stand still. That's all that you've got to remember. You stand *still*."),
        "bsk_smith": ("Orm Bolt-Maker", "kharad", "male", 3, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I do bolts. They're good ones, you won't get through one of those. There are eleven doors in Kveldsro, and every one's got three on it, and I check them all at sundown. It's a funny thing to be proud of, when you say it out loud. I'll put an edge on that for you, if you like."),
    },
    people={
        "bsk_lamps": ("Halla, Who Lights the Window", "kharad", "female", 12, "down", "I'll just trim this. You've got to do it on the slant, or else it smokes. It's fifty-one years now. I was nine, and he was twelve, and he'd gone to get the goat in. He was called Sten. I don't suppose that he'd know the house. We've had a new roof."),
        "bsk_brother": ("Arnulf Three-Bolts", "kharad", "male", 0, "right", "I'll tell you what I tell everybody. You're in by three, and the bolts go across, and if you hear a horn then you put your head under the pillow. My father opened the door once. He'd heard somebody call out. He looked, and he shut it again. He never told us who it was."),
        "bsk_singer": ("Yngvild Low-Voice", "kharad", "female", 5, "up", "We sing in the evenings, so that there'll be something to hear. When it goes quiet you can't hear yourself. I've had my mouth open, and I was singing as hard as I could, and there was nothing. It was like being painted. It lasts for as long as it takes to be really frightened, and then it all comes back at once."),
        "bsk_dwarf": ("Grenna Flint-Pocket", "orc", "female", 21, "up", "I came up the stair for a bet. It was a stupid bet. I got to the fourth step and I'd won it, and I thought that I'd just see what was round the corner. That was in the spring. I've seen a pine cone that I couldn't lift. I'm not going down until I've told somebody about it, and there's nobody here who'd be surprised."),
        "bsk_troll": ("Mazu'ji Snow-Blind", "troll", "male", 9, "left", "It's too cold for a troll, mon. My tusks ache. But there's herbs here that I only ever saw in a drawing, and the drawing was *wrong*. I go out at noon, and I come back at two, and I run the last bit. I saw somebody, last week, between the trees. I waved at him, and he waved back. And then I saw that I could see the tree."),
        "bsk_dead": ("Constance Wick", "forsaken", "female", 9, "right", "They bar the door against the dead, and then they turned round, and there was I. Nobody's mentioned it. They're very well brought up. I went out in it once, when it went quiet, to see. I'm dead already, so I thought, what's the harm? There was a dog. It took hold of my sleeve, ever so gently, and it *looked* at me."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"bsk_ford", "bsk_birch", "bsk_table", "bsk_root", "bsk_stair", "bsk_lane", "bsk_trunk"}
ELSEWHERE = {
    "bsk_ford": ("barskog", TW.NPCS["ford"], ("Tormod Ice-Walker", "kharad", "male", 7, "right", "Don't stamp. It's four feet thick, and you can see the bottom, and there isn't one. It's only blue down there. I walk up and down it, and I listen. It sings. It's got one note, and when it changes, then you want to be on the bank.")),
    "bsk_birch": ("barskog", TW.NPCS["birch"], ("Eydis Bark-Peeler", "kharad", "female", 19, "right", "You can write on it, do you see? It comes off like paper. There's a birch here for everybody who was ever lost, we plant one, and we put their name on. There were two hundred and six in my gran's day. You can't get a cart through it now.")),
    "bsk_table": ("barskog", TW.NPCS["table"], ("Bjarte Late-Home", "kharad", "male", 13, "right", "I was out in it. I'm the only one who ever was, and came home. I was six. I'd lost my mitten, and it went quiet, and I sat down. There was somebody in a green coat, and he'd got a very cold hand, and he walked me to the end of the lane. Nobody's ever believed me. He was *crying*.")),
    "bsk_root": ("barskog", TW.NPCS["root"], ("Ragnhild Fallen-Wood", "kharad", "female", 17, "left", "We don't cut a tree in Barskog. You wait. One comes down, every ten years or so, and you've got your beams, and your boats, and your firewood, and you say thank you. But she wasn't *due*. I've been over her with a hammer, and she's as sound as a bell. She didn't fall. Something shook her loose.")),
    "bsk_stair": ("barskog", TW.NPCS["stair"], ("Kettil Stone-Friend", "kharad", "male", 8, "left", "You came *up* it? With those legs? I've been sweeping this stair for thirty years, and I'd always wondered what it was for. These two were put here to see who came. They've had their faces worn off, waiting. I'll tell them that you're here. They'll be so pleased.")),
    "bsk_lane": ("barskog", TW.NPCS["lane"], ("Snorri Lamp-Lane", "kharad", "male", 16, "right", "There are eleven on the lane, and I do them all at half past two. I start at the bottom and I run. I'm not as quick as I was. There's one down by the Stillness that I don't do any more. I lit it every day for a year. I'd turn round, and it'd be out, and there wasn't a breath of wind.")),
    "bsk_trunk": ("barskog", TW.NPCS["trunk"], ("Una Ring-Counter", "kharad", "female", 10, "up", "I've got as far as four hundred. You start at the outside, and you go in, and you say what happened. That's the year that I was married. That's the dry one. There's a black one, do you see, all the way round? I've asked everybody, and nobody knows what that was. Every tree in the wood's got it.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["There's a ring in the snow where something big has slept, and it's got a small ring next to it.", "It's a very little house, with a very little window, and there's a lamp in it, and it's lit. You can't see who'd have lit it.", "The birches have all got names on. You read a few. There's one that only says, 'The Goat.'"],
    "behind": ["It's in the crook of a root as high as your head, where the snow can't get in. Somebody's left a blanket.", "There's a hollow behind the bark, and it's full of buttons."],
    "island": ["You can see all of the windows from here. There are eleven. You count them again, and there are twelve.", "It's stopped snowing. It's so quiet that you can hear your own eyelashes."],
}
from tools.barskog_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
