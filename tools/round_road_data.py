"""
The Round Road (22-25), with the village of Number One, the Eighty-Eighth and two caves. The first place that only opens to somebody who's prestiged. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_round_road.py and handbuilt_home_round_road_deeps.py, the fights are combat/encounters/round_road.py, the quests are tools/round_road_quests.py, and the plan is
docs/round_road_brief.md.

THE STORY. It's a pilgrim road from Earth, it's twelve hundred years old, and it goes in a circle. There are eighty-eight temples on it, and you walk from the first to the last, and then you go back to the first one to say thank you. It came through with
eighty-seven. There's a mountain in the middle of the ring with its head in the cloud, and nobody can find the steps. People have been going round for four years, because they can't get to the end of it, and some of them have stopped wanting to.
The steps are there. You can only see them if you've been round before.

THE ONE RULE OF THE PLACE. You're never walking by yourself: there's you, and there's the first person who ever walked it, and your staff's him. Everybody there knows that. It's a kindness, and nobody in the zone makes fun of it.
"""
from tools import handbuilt_home_round_road as TW

KEY, PREFIX = "round_road", "rnd"
ROAD = "The Round Road"
LAST, WHIRL, KITCHEN = "The Eighty-Eighth", "The Whirl", "The Kitchen on the Pass"
PARENT, DEEPS = ROAD, "handbuilt_home_round_road_deeps"
OPEN = {ROAD: "handbuilt_home_round_road"}
ZONE_LEVELS = {ROAD: [22, 25], LAST: [24, 26], WHIRL: [23, 24], KITCHEN: [24, 25]}
QUEST_MAPS = {}
REWARD_START = 77


def _m(template, lo, hi, sprite, shape, school, names, where=ROAD, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Round Road
    "Cedar Stump, Out for a Walk": _m("elemental_bruiser", 22, 23, "rr_cedar_stump", "bruiser", "nature", ["Root in the Path", "Leans", "Four Hundred Rings"]),
    "White Fox on the Wall": _m("beast_fast", 22, 23, "rr_white_fox", "beast", "fire", ["Nips", "Pale Fire", "Wasn't There a Minute Ago"]),
    "Raccoon Dog in a Hat": _m("humanoid_rogue", 22, 23, "rr_raccoon_dog", "warrior", "physical", ["Flask to the Ear", "Sells You a Leaf", "Drums on Its Stomach"]),
    "Macaque With Your Staff": _m("beast_fast", 22, 23, "rr_macaque", "beast", "physical", ["Pokes You With It", "Shows Its Teeth", "Up a Tree"]),
    "Moss-Back Boar": _m("beast_large", 22, 23, "rr_moss_boar", "beast", "physical", ["Straight Down the Rows", "Gores", "Sheds a Fern"]),
    "Umbrella Nobody Came Back For": _m("elemental_caster", 23, 24, "rr_umbrella", "caster", "frost", ["Hops", "Shuts on You", "One Wet Eye"]),
    "River Child": _m("humanoid_rogue", 23, 24, "rr_river_imp", "warrior", "frost", ["Pulls You Under", "Very Polite Bow", "Mustn't Spill"]),
    "Gorge Salamander": _m("beast_large", 23, 24, "rr_salamander", "beast", "nature", ["Wide Mouth", "Slime", "Looks Like a Rock"]),
    "Mountain Goblin, Very Proud": _m("humanoid_warrior", 24, 25, "rr_mountain_goblin", "warrior", "nature", ["Feather Fan", "Knocks You Down the Hill", "Tells You That You're Doing It Wrong"]),
    "Three-Legged Crow": _m("beast_fast", 23, 24, "rr_three_crow", "beast", "physical", ["Three Sets of Claws", "Knows the Way", "Out of the Sun"]),
    "Cliff Serow": _m("beast_large", 23, 24, "rr_serow", "beast", "physical", ["Short Horns", "Goes Straight Up", "Stares at You"]),
    "Sandals, Worn Through": _m("elemental_bruiser", 24, 25, "rr_sandal_beast", "bruiser", "physical", ["Nine Hundred Miles", "Left, Right", "Straw in Your Eyes"]),
    "Walker With No Face": _m("undead_basic", 24, 25, "rr_mist_pilgrim", "bruiser", "shadow", ["Asks You the Way", "Walks Through You", "Little Bell"]),
    "Lantern That Got Up": _m("elemental_bruiser", 24, 25, "rr_walking_lantern", "bruiser", "fire", ["Stone Arm", "Opens Its Shutter", "Been Lit All Night"]),
    "The Raccoon Dog Who Sold You That": _m("humanoid_rogue", 23, 23, "rr_sold_you_that", "rare", "physical", ["It Was a Leaf the Whole Time", "Turns Into a Kettle", "No Refunds", "Gets Away With It"], mult=1.6),
    "Longer Than the Bridge": _m("vermin_sneaky", 25, 25, "rr_centipede", "rare", "nature", ["All of Its Feet at Once", "Round the Mountain Seven Times", "Venom", "Hates Spit"], mult=1.7),
    "Somebody Very Small in a Big Hat": _m("elemental_caster", 24, 24, "rr_rain_child", "rare", "frost", ["Tilts the Hat", "Tofu", "It Starts to Rain", "Follows You Home"], mult=1.6),
    # ---------------------------------------------------------------- the Eighty-Eighth
    "Walker Who Nearly Got There": _m("undead_basic", 24, 25, "rr_nearly_there", "bruiser", "shadow", ["Knocks on the Floor", "So Close", "Won't Sit Down"], LAST),
    "Temple Lantern": _m("elemental_bruiser", 24, 25, "rr_temple_lantern", "bruiser", "fire", ["Burns Low", "Falls on You", "Hot Stone"], LAST),
    "Bundle That Nobody Wanted": _m("elemental_bruiser", 24, 25, "rr_bundle", "bruiser", "physical", ["Flops", "Old Rope", "Something Sharp in the Bottom"], LAST),
    "Hornet in the Rafters": _m("vermin_sneaky", 24, 25, "rr_hornet", "beast", "nature", ["Sting", "Clicks Its Jaws", "Drops on You"], LAST),
    "The One Who Says Ah": _m("humanoid_warrior", 24, 24, "rr_boss_open_mouth", "boss", "fire", ["Thunder Club", "Stamps", "Mouth Wide Open"], LAST, 2.4),
    "The One Who Says Um": _m("humanoid_warrior", 24, 24, "rr_boss_shut_mouth", "boss", "frost", ["Flat of the Hand", "Grinds His Teeth", "Mouth Shut Tight"], LAST, 2.4),
    "Everything They Were Carrying": _m("elemental_bruiser", 25, 25, "rr_boss_bundles", "boss", "physical", ["Trunk Lid", "Trailing Rope", "All of It at Once"], LAST, 2.5),
    "The Bell Nobody's Rung": _m("elemental_caster", 25, 25, "rr_boss_bell", "boss", "nature", ["Bronze Lip", "Still Ringing", "Longing"], LAST, 2.5),
    "Everybody's Staff": _m("elemental_bruiser", 26, 26, "rr_boss_staffs", "boss", "holy", ["Ten Thousand Knocks", "Splinters", "The Light Where Its Heart Is"], LAST, 2.7),
    "The Landlady, Who'd Rather You Stayed": _m("humanoid_caster", 26, 26, "rr_long_neck", "boss", "shadow", ["Tea, Too Hot", "Over Your Shoulder", "Turns Down the Lamp"], LAST, 2.6),
    # ---------------------------------------------------------------- the caves
    "Whirlpool Imp": _m("humanoid_rogue", 23, 24, "rr_whirl_imp", "warrior", "frost", ["Holds Your Ankles", "Laughs in Bubbles", "Cold Hands"], WHIRL),
    "Salamander From Further Down": _m("beast_large", 23, 24, "rr_deep_salamander", "beast", "nature", ["No Eyes", "Clamps On", "Rolls"], WHIRL),
    "The Carp That Got Up the Falls": _m("beast_large", 24, 24, "rr_boss_carp", "boss", "frost", ["Slaps the Water", "Whiskers", "Nearly a Dragon"], WHIRL, 2.4),
    "Pantry Hornet": _m("vermin_sneaky", 24, 25, "rr_hornet", "beast", "nature", ["Sting", "Fat on Persimmons", "Gets in Your Collar"], KITCHEN),
    "Her Daughter-in-Law": _m("undead_basic", 24, 25, "rr_daughter", "caster", "shadow", ["Sweeps Up", "Doesn't Look at You", "Shakes Her Head"], KITCHEN),
    "The Old Woman With the Good Knife": _m("humanoid_warrior", 25, 25, "rr_hag", "boss", "physical", ["Chops", "Wild White Hair", "Sniffs"], KITCHEN, 2.4),
}
HEAVY = {"The One Who Says Ah": "Brings It Down", "The One Who Says Um": "Claps", "Everything They Were Carrying": "Lets Go of It", "The Bell Nobody's Rung": "Comes Off the Beam", "Everybody's Staff": "All of Them Together", "The Landlady, Who'd Rather You Stayed": "Tucks You In",
         "The Carp That Got Up the Falls": "Goes Under You", "The Old Woman With the Good Knife": "Two-Handed"}
HEROIC_ONLY = ("The Landlady, Who'd Rather You Stayed",)
TABLES = {
    ROAD: {"open_zone": {"White Fox on the Wall": 3, "Raccoon Dog in a Hat": 3, "Cedar Stump, Out for a Walk": 3}, "subzones": {
        "Number One": None, "The Cedar Mile": {"Cedar Stump, Out for a Walk": 5, "White Fox on the Wall": 4}, "The Tea Hills": {"Moss-Back Boar": 5, "White Fox on the Wall": 2, "Raccoon Dog in a Hat": 3, "The Raccoon Dog Who Sold You That": 0},
        "The Hot Water": {"Macaque With Your Staff": 6, "Raccoon Dog in a Hat": 3}, "The Vine Bridge": {"River Child": 5, "Gorge Salamander": 4, "Longer Than the Bridge": 0}, "The Red Valley": {"Mountain Goblin, Very Proud": 5, "Three-Legged Crow": 4},
        "The Cape": {"Cliff Serow": 5, "Umbrella Nobody Came Back For": 3, "Somebody Very Small in a Big Hat": 0}, "Eighty-Seven": {"Sandals, Worn Through": 6, "Umbrella Nobody Came Back For": 3}, "The Steps": {"Walker With No Face": 5, "Lantern That Got Up": 5}}},
}
_N = {"herb_bruiseweed": 3, "herb_wild_steelbloom": 2, "herb_kingsblood": 2, "ore_tin": 3, "ore_iron": 3, "ore_silver": 2, "ore_coal": 1}
NODES = {"round_road": {"slots": 26, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Raccoon Dog Who Sold You That": [("Leaf, Sold as a Cloak", "back", "of the Defender", _a("cloth"), S), ("Kettle With a Tail", "off_hand", "of the Restorer", None, H), ("Bill of Sale", "neck", "of the Monkey", None, A), ("Genuine Silk Sash", "waist", "of the Sorcerer", _a("cloth"), I)],
    "Longer Than the Bridge": [("One Plate of Very Many", "chest", "of the Champion", _a("mail"), S), ("Hundredth Boot", "feet", "of the Tiger", _a("mail"), A), ("Bow With Spit on the String", "ranged", "of the Hunt", _w("bow"), A), ("Seven Times Round", "ring", "of the Prophet", None, H)],
    "Somebody Very Small in a Big Hat": [("The Big Hat", "head", "of the Prophet", _a("cloth"), H), ("Rain That Followed You", "back", "of the Monkey", _a("cloth"), A), ("Red Clay Lantern", "off_hand", "of the Sorcerer", None, I), ("Tofu Knife", "main_hand", "of the Tiger", _w("dagger"), A)],
    "The One Who Says Ah": [("Thunder Club of the Left Side", "main_hand", "of the Champion", _w("mace_1h"), S), ("Red-Lacquered Shoulders", "shoulder", "of the Defender", _a("plate"), S), ("Breath In", "neck", "of the Sorcerer", None, I), ("Gatekeeper's Bare Feet", "feet", "of the Tiger", _a("leather"), A)],
    "The One Who Says Um": [("Flat Blue Hand", "hands", "of the Defender", _a("plate"), S), ("Breath Out", "neck", "of the Prophet", None, H), ("Shut-Mouth Mask", "head", "of the Monkey", _a("leather"), A), ("Splinter of the Right Side", "ranged", "of the Invoker", _w("wand"), I)],
    "Everything They Were Carrying": [("Rope Off the Biggest Bundle", "waist", "of the Champion", _a("plate"), S), ("Somebody's Best Coat", "chest", "of the Tiger", _a("leather"), A), ("Trunk Lid With Stickers", "off_hand", "of the Defender", _w("shield"), S), ("What Was at the Bottom", "neck", "of the Restorer", None, H)],
    "The Bell Nobody's Rung": [("Sash off the Bell Rope", "waist", "of the Prophet", _a("cloth"), H), ("Bronze Striker", "two_hand", "of the Champion", _w("mace_2h"), S), ("Hand From Underneath", "hands", "of the Invoker", _a("cloth"), I), ("One Clear Note", "wrist", "of the Eagle", _a("plate"), "str_int_hybrid")],
    "Everybody's Staff": [("Your Staff", "two_hand", "of the Restorer", _w("staff"), H), ("Same Two Travelers", "two_hand", "of the Hunt", _w("polearm"), A), ("White Coat, Eighty-Eight Stamps", "chest", "of the Sorcerer", _a("cloth"), I), ("Hat With the Four Lines on It", "head", "of the Champion", _a("plate"), S)],
    "The Landlady, Who'd Rather You Stayed": [("Yukata From the Peg", "chest", "of the Prophet", _a("cloth"), H), ("Key to Room Forty-Four", "neck", "of the Tiger", None, A), ("Very Long Scarf", "back", "of the Defender", _a("cloth"), S), ("Tea-Whisk Wand", "ranged", "of the Sorcerer", _w("wand"), I)],
    "The Carp That Got Up the Falls": [("Scale From the Way Up", "off_hand", "of the Champion", _w("shield"), S), ("Whirlpool Ring", "ring", "of the Sorcerer", None, I), ("Whisker-Wrapped Grips", "hands", "of the Tiger", _a("leather"), A), ("Leggings of the Hundredth Try", "legs", "of the Eagle", _a("mail"), Y)],
    "The Old Woman With the Good Knife": [("The Good Knife", "main_hand", "of the Tiger", _w("dagger"), A), ("Kitchen Apron, Don't Ask", "chest", "of the Champion", _a("mail"), S), ("White Hair Cord", "neck", "of the Invoker", None, I), ("Daughter-in-Law's Slippers", "feet", "of the Prophet", _a("cloth"), H)],
}
LORE = {
    LAST: "There are eighty-eight temples on the road, and this is the last one, and it's where you leave your staff. It came through on the first night with everybody else, only it came through higher up. Four thousand staffs were leaning on the walls. Nobody's come for four years to leave another one, and they've noticed.",
    WHIRL: "The tide goes one way through the strait and the other way back, and where they meet, it turns. You can stand on the cape and look right down the hole. There's a cave behind the falling water, and a fish has been trying to get up it for longer than there's been a road.",
    KITCHEN: "Every mountain pass has got a hut with a light on, and an old woman, and a pot. She's ever so pleased to see you. She'll be busy in the back for a minute, and she'll ask you not to look in the other room.",
    "The One Who Says Ah": "There are two of them at every gate. This one's got his mouth open, and it's the first sound that there ever was. He's meant to keep the wrong people out. He can't remember what the right ones looked like.",
    "The One Who Says Um": "The other one's got his mouth shut, and it's the last sound. Between the two of them they've said everything. They've been carved from the one tree, and they've never seen each other's faces.",
    "Everything They Were Carrying": "You're supposed to put it down, at the end. People brought all sorts, in bundles, on their backs, for seven hundred miles: ashes, and letters, and things that they'd said to their sons. They set them down here, and they went home lighter, and nobody ever thought about where it went.",
    "The Bell Nobody's Rung": "You ring it when you come in, so that they'll know you're here. It's hung there for four years, and it's listened to them all going past at the bottom of the hill. It'd give anything for somebody to pull the rope.",
    "Everybody's Staff": "Your staff walks with you. It's the first one who ever walked the road, and he's next to you the whole way. Then you get to the end, and you lean him on the wall, and you go home. It isn't angry. There are four thousand of him in there, and he only wanted to know if anybody was ever going to come back.",
    "The Landlady, Who'd Rather You Stayed": "It's such a nice inn. There's a bath, and there's supper, and the bed's been turned down. You could go on in the morning. You've been saying that for a while, now, and she's never looked at the clock.",
    "The Carp That Got Up the Falls": "If a carp can get to the top of the falls, then it turns into a dragon. Everybody knows that. This one's got the whiskers, and it's got one of the horns. It's always the last ten feet.",
    "The Old Woman With the Good Knife": "She's got lovely manners. She's put another log on, she's told you to warm your feet. She did look in the other room herself, once, a long time ago, and she's never been able to say what she did it for.",
}
TOWN = dict(
    map=TW, inn="rnd_innkeeper", trainers={"rnd_cook": ["cooking"], "rnd_herd": ["herbalism"], "rnd_weaver": ["leatherworking"]},
    box=("mailbox_rnd_innkeeper", (105, 168), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's a round red one, as tall as you are, and somebody's knitted it a hat."),
    vendors={
        "rnd_innkeeper": ("Innkeeper Haruko Miyata", "human", "female", 15, "down", 23, False, ["meal_kodo_ribs", "drink_birch_wine", "hunters_brace_platter", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Shoes off, and put your staff in the rack, and give its foot a wash before you do your own. It's walked further than you have. Your bath's hot, supper's at six, and I can bind your hearth here. You'll be setting off again in the morning. Everybody always is."),
        "rnd_shop": ("Genta Oku, Hats and Sandals", "human", "male", 27, "left", 23, False, ["healing_potion_major", "mana_potion_major", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "You'll need a white coat, a hat, a bell and a book. I sell them in a bundle. There's a man here who's bought eleven pairs of sandals off me, and he asked for a discount, and I said, 'It's a circle, sir, I'll be seeing you.'"),
        "rnd_smith": ("Kanae Toda, Knives", "human", "female", 33, "left", 23, True, ["whetstone", "flux_weak", "coal"],
                      "I do kitchen knives. I don't do swords. Well, I do them. You fold it, and you fold it again, and you don't talk while you're doing it. Don't put it in the dish rack. If I hear that you've put it in the dish rack, then I'll come and get it back."),
    },
    people={
        "rnd_stamps": ("Old Shigeru, Who Does the Stamps", "human", "male", 60, "down", "You've got your book? Good, open it flat. I do three red stamps and I write the name over the top, and you don't touch it until it's dry. This is Number One. There's eighty-eight of them. I've been in this chair for forty years, and I've never done anybody's last page, because that isn't here. They come back and show me, though. They used to."),
        "rnd_bus": ("Takeshi Mori, Bus Driver", "human", "male", 41, "right", "We do it in nine days, by bus. There's thirty-one of them, and there's lunch. We'd got as far as Number Eighty-Seven, and I'd said, 'Last one tomorrow, ladies and gentlemen.' I haven't got a bus any more. I've still got the flag. They follow it. I daren't put it down."),
        "rnd_orc": ("Grunt Urzok, Eleventh Time Round", "orc", "male", 22, "left", "I'm on my eleventh. I took it up because I'd something to be sorry for. You carry it round, they told me, and you put it down at the end. So where's the end? It's not that I mind the walking. It's that I've started to get fond of what I'm carrying."),
        "rnd_edmund": ("Edmund Thrale, Deceased", "forsaken", "male", 13, "down", "They wear white because it's what you're buried in. It's in case you die on the way. I turned up in mine. I said, 'I've come as I am,' and the lady at the inn laughed so much that she had to hold on to the door. Nobody'd laughed at me since I died. I've been round four times."),
        "rnd_linnea": ("Linnea Dahl, From Uppsala", "human", "female", 25, "left", "I've got a blister on my blister. I'd finished my exams, and I thought that I'd walk until I knew what I wanted to do. It's seven hundred miles. I'd given myself until the end of it to decide. So you can see that I'm not in as much of a hurry as the others."),
        "rnd_cook": ("Mrs. Ito, Who Won't Take Money", "human", "female", 52, "down", "Sit down, sit down. It's a rice ball and it's a tangerine. No, you put that away! You don't pay a walker's lunch, you *give* it. If you're walking, then I'm walking, and I've never been further than the bridge. That's how it works. Eat the tangerine."),
        "rnd_kondo": ("Mrs. Kondo, Who Can See Yellow", "human", "female", 71, "right", "Is that you, dear? You'll have to come a bit closer. No, I can't see you, but you've a nice shape. I'm eighty-three, and my daughter said, 'Mother, you'll never manage it,' so here I am. I follow the flag. It's a lovely yellow. I couldn't tell you what's round me, but I've smelled every bit of it."),
        "rnd_herd": ("Akecheta Roundhorn", "tauren", "male", 11, "right", "My people have always gone round. You follow the herd, and the herd follows the grass, and you come back to the same river. When I heard that there were humans who did it too, and with no herd, I had to come and see. I asked one of them, 'What are you following?' and he showed me his stick."),
        "rnd_weaver": ("Ama-Rae, Learning the Bridge", "troll", "female", 18, "left", "Dey build dat bridge out of vines, mon, an' every t'ree years dey take it all down an' dey build it again. De same bridge. I say, 'Why you don' use rope?' an' de old man look at me like I asked him why he don' use a different mot'er."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"rnd_bridge", "rnd_tea", "rnd_gate", "rnd_lamp"}
ELSEWHERE = {
    "rnd_tea": ("round_road", TW.NPCS["tea"], ("Nozomi Hara, Tea Hills", "human", "female", 29, "down", "First flush is in the spring, and it's the best, and I drink it by myself with the door shut. That's my grandmother's hill, and that's my mother's, and the crooked one's mine. I talk to them. I tell them what the weather's going to do, and they let me know if I'm wrong.")),
    "rnd_bridge": ("round_road", TW.NPCS["bridge"], ("Yoshio Kubo, Bridge-Weaver", "human", "male", 57, "right", "It moves when you walk on it. It's meant to. If it didn't move, then it'd break. You can see the river between your feet. I tell people, 'Look at the other side,' and they all look down. Everybody looks down. It's a very beautiful river.")),
    "rnd_gate": ("round_road", TW.NPCS["gate"], ("Abbot Ryosen, of Eighty-Seven", "human", "male", 64, "down", "Welcome to Eighty-Seven. It used to be a very quiet temple. You'd get a stamp, and you'd have a cup of tea, and you'd say, 'Nearly there!' and I'd say, 'Nearly there.' I've been saying it for four years to the same people. I've got eleven hundred of them camped in my garden.")),
    "rnd_lamp": ("round_road", TW.NPCS["cape"], ("Fumiko, on the Cape", "human", "female", 38, "left", "There's a cave down there where he sat, the first one, when he was young. It's only a hole in the rock. You can see the sky and the sea from it, and nothing else. So he took it for his name. I come down here when it's all too loud. It's two things. You can manage two things.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {ROAD: (4, 24)}
FOUND = {
    "glade": ["There's a very small shrine here with a tangerine on it, and the tangerine's fresh.", "Somebody's taken their boots off and lined them up, and there's a pair of footprints going off across the moss, and they stop.", "It's a stack of flat stones, and every one of them's been put there by a different hand."],
    "behind": ["It's in behind the big cedar, in where the roots make a sort of a cupboard, and there's a straw rope across the front of it.", "There's a gap in at the back of the lantern, and it's just about as wide as your arm."],
    "island": ["You'd have to have come round the wrong way to see it.", "There's a bench with its back to the road, and it's looking at nothing at all, and it's the best view on the mountain."],
}
from tools.round_road_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
