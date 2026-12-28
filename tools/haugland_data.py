"""
Haugland (60), the second country of Thunvald's old road (docs/thunvald_plan.md, docs/haugland_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_haugland.py and handbuilt_home_haugland_deeps.py, the fights are combat/encounters/haugland.py and the quests are tools/haugland_quests.py.

THE STORY. The dead outnumber the living by forty to one, and they've got the vote. Somebody's been fixing it. The oldest graves have been left hanging through the bottom of the country with nobody's name on them, and the dead have said no twelve times to anybody going down to look.
There's a vote in one of their hands that was never counted.
"""
from tools import handbuilt_home_haugland as TW

KEY, PREFIX = "haugland", "hgl"
LAND = "Haugland"
BARROW, GRAVES, SETT = "The Long Barrow", "The Hanging Graves", "The Crowned Sett"
PARENT, DEEPS = LAND, "handbuilt_home_haugland_deeps"
OPEN = {LAND: "handbuilt_home_haugland"}
ZONE_LEVELS = {LAND: [60, 60], BARROW: [60, 60], GRAVES: [60, 60], SETT: [60, 60]}
QUEST_MAPS = {"barskog": ("tools.handbuilt_home_barskog", "START", None)}
REWARD_START = 43
LIFT, QUEST_LIFT = 16, 13            # rares and bosses 76, quests 74 and 75


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Down Ram": _m("beast_fast", "th_down_ram", "beast", "physical", ["Downhill With His Eyes Shut", "Shakes His Head at You", "Knocks You Into a Hill"]),
    "Barrow Badger": _m("beast_large", "th_barrow_badger", "beast", "physical", ["In From the Side", "Won't Be Moved Along", "Has Your Dinner"]),
    "Mound Owl": _m("beast_fast", "th_mound_owl", "beast", "physical", ["Didn't Hear It Coming", "Goes for Your Hat", "Stares Straight In"]),
    "Grass Adder": _m("beast_large", "th_grass_adder", "beast", "nature", ["Out of the Warm Grass", "Doesn't Move Over", "Teeth Like Hayforks"]),
    "Thane Out of Bed": _m("humanoid_warrior", "th_thane", "warrior", "physical", ["Swings It the Old Way", "Told to Stand Here", "Turf in His Beard"]),
    "Grave-Candle": _m("elemental_caster", "th_grave_candle", "caster", "fire", ["Come Along This Way", "Gutters at You", "Lit for Somebody Else"]),
    "Kerbstone That Moved": _m("elemental_bruiser", "th_kerbstone", "warrior", "nature", ["Been Holding Up a Hill", "Leans on You", "Two Tons and Its Moss"]),
    "The Horse He Was Buried With": _m("beast_fast", "th_rare_warhorse", "rare", "shadow", ["Nose Against the Door", "Both Back Feet", "Rides You Down Anyway", "Still in His Harness"], mult=1.9),
    "The Ram That Nobody's Shorn": _m("beast_large", "th_rare_unshorn", "rare", "physical", ["Goes Along by the Smell", "Through the Fence, With the Fence", "Sixty Years of It", "Can't Lie Down"], mult=2.0),
    "The Twelfth Bearer": _m("elemental_bruiser", "th_rare_bearer", "rare", "shadow", ["Shoulder Under It", "Thinks You're Taking the End", "In Step With Nobody", "Never Dropped It"], mult=2.0),
    # ---------------------------------------------------------------- the Long Barrow
    "Hired Vote": _m("humanoid_warrior", "th_hired_vote", "warrior", "physical", ["Told Which Way", "Says Aye", "Paid in Advance"], BARROW),
    "Guard Who Wasn't Relieved": _m("humanoid_warrior", "th_old_guard", "warrior", "physical", ["Nine Hundred Years on His Feet", "Halts You", "Pike in the Dark"], BARROW),
    "Loose Hand": _m("beast_fast", "th_loose_hand", "beast", "shadow", ["Shakes Yours", "Up Your Sleeve", "Won't Let Go"], BARROW),
    "Harper Who Went In With Him": _m("humanoid_caster", "th_dead_harper", "caster", "frost", ["The One Tune", "Nobody's Asked for Another", "String Goes"], BARROW),
    "The Doorkeeper, Who Wants Your Name": _m("elemental_bruiser", "th_boss_doorkeeper", "boss", "nature", ["Fills the Door", "Writes It Down", "You're Not on the List"], BARROW, 2.6),
    "Two Kings in the One Bed": _m("elemental_caster", "th_boss_twokings", "boss", "arcane", ["Has All the Blankets", "It Was Dug for Me", "And Another From the Left"], BARROW, 2.7),
    "The Show of Hands": _m("beast_large", "th_boss_hands", "boss", "shadow", ["All Those in Favor", "Every One of Them", "Hands You Along"], BARROW, 2.7),
    "The Worm on the Grave Goods": _m("beast_large", "th_boss_goldworm", "boss", "fire", ["Counts It Again", "Coin Under Every Scale", "Breathes on You"], BARROW, 2.7),
    "King Skuli, Who's Got the Votes": _m("humanoid_warrior", "th_boss_barrow_king", "boss", "frost", ["And How's the Knee?", "Shakes You Warmly by the Hand", "Gets Up"], BARROW, 2.9),
    "The Teller, Who's Still Counting": _m("humanoid_caster", "th_boss_teller", "boss", "shadow", ["Four Hundred and Seven", "Loses His Place", "Starts Again With You"], BARROW, 2.8),
    # ---------------------------------------------------------------- the caves
    "Coffin Bat": _m("beast_fast", "th_coffin_bat", "beast", "shadow", ["Off the Lid", "All Go Up at Once", "Hangs On"], GRAVES),
    "What's Been at the Ropes": _m("beast_large", "th_boss_ropes", "boss", "physical", ["Chews Through It", "Swings Across", "Drops What It's Holding"], GRAVES, 2.4),
    "The Badger With the Crown On": _m("beast_large", "th_boss_crownbadger", "boss", "physical", ["Digs In From the Side", "Sits On What's His", "The Royal We"], SETT, 2.4),
}
HEAVY = {"The Doorkeeper, Who Wants Your Name": "Shuts It on You", "Two Kings in the One Bed": "Throws the Other One Out", "The Show of Hands": "Carried Unanimously", "The Worm on the Grave Goods": "Rolls Over in Its Sleep", "King Skuli, Who's Got the Votes": "Nine Hundred Years, Standing Up", "The Teller, Who's Still Counting": "Strikes You Off",
         "What's Been at the Ropes": "Lets Go of the Rope", "The Badger With the Crown On": "Whole Weight of the Crown"}
HEROIC_ONLY = ("The Teller, Who's Still Counting",)
TABLES = {
    LAND: {"open_zone": {"Down Ram": 3, "Barrow Badger": 2, "Mound Owl": 3, "Grass Adder": 1, "Kerbstone That Moved": 1}, "subzones": {
        "Tingstad": None, "The Chalk Road": {"Barrow Badger": 4, "Mound Owl": 4, "Down Ram": 2}, "Kings' Row": {"Barrow Badger": 4, "Mound Owl": 3, "Thane Out of Bed": 3, "Kerbstone That Moved": 2, "The Horse He Was Buried With": 0}, "The Speaking Ground": {"Kerbstone That Moved": 4, "Mound Owl": 3, "Thane Out of Bed": 2, "The Ram That Nobody's Shorn": 0}, "The Long Barrow": {"Thane Out of Bed": 6, "Kerbstone That Moved": 3},
        "The Chalk Man": {"Barrow Badger": 4, "Down Ram": 4, "Mound Owl": 2}, "The Dogs' Mounds": {"Grave-Candle": 5, "Barrow Badger": 2}, "The Rope Sheds": {"Down Ram": 4, "Barrow Badger": 2}, "The Deep Graves": {"Grave-Candle": 5, "Kerbstone That Moved": 3}, "The Turned Stones": {"Thane Out of Bed": 4, "Mound Owl": 3, "The Twelfth Bearer": 0}, "The Dew Pond": {"Grass Adder": 7, "Mound Owl": 2}}},
}
_N = {"herb_dreamfoil": 3, "herb_mountain_silversage": 3, "herb_golden_sansam": 4, "ore_thorium": 4}
NODES = {"haugland": {"slots": 32, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Horse He Was Buried With": [("Captain's Stirrup-Boots", "feet", "of the Champion", _a("plate"), S), ("Harness Buckle, Worn Thin", "ring", "of the Tiger", None, A), ("Horsehair-Crested Helm", "head", "of the Hunt", _a("mail"), Y), ("Sugar Lump in Silver Paper", "neck", "of the Restorer", None, H)],
    "The Ram That Nobody's Shorn": [("Grandmother's Other Shears", "main_hand", "of the Tiger", _w("dagger"), A), ("Fleece With a Gate in It", "back", "of the Defender", _a("cloth"), S), ("Forty-Fathom Mittens", "hands", "of the Invoker", _a("cloth"), I), ("Great Curled Horn", "off_hand", "of the Prophet", None, H)],
    "The Twelfth Bearer": [("Bearer's Good Shoulder", "shoulder", "of the Champion", _a("plate"), S), ("Gloves With the Rope's Lay in Them", "hands", "of the Monkey", _a("leather"), A), ("The End That He Carried", "two_hand", "of the Champion", _w("mace_2h"), S), ("Band Worn on the March", "ring", "of the Eagle", None, X)],
    "The Doorkeeper, Who Wants Your Name": [("Lintel Shield", "off_hand", "of the Defender", _w("shield"), S), ("Visitor's Cloak, Never Collected", "back", "of the Sorcerer", _a("cloth"), I), ("Latch-Iron Bracers", "wrist", "of the Champion", _a("plate"), S), ("Key to Somebody Else's Door", "neck", "of the Tiger", None, A)],
    "Two Kings in the One Bed": [("The Elder's Half of the Blanket", "legs", "of the Restorer", _a("cloth"), H), ("The Younger's Half of the Ring", "ring", "of the Invoker", None, I), ("Bed-Knife From Under the Pillow", "main_hand", "of the Monkey", _w("dagger"), A), ("Nightcap of State", "head", "of the Prophet", _a("cloth"), H)],
    "The Show of Hands": [("Somebody's Best Gloves", "hands", "of the Hunt", _a("mail"), Y), ("Gauntlets in Favor", "hands", "of the Champion", _a("plate"), S), ("Finger-Bone Wand", "ranged", "of the Sorcerer", _w("wand"), I), ("Wristguards of the Motion Carried", "wrist", "of the Hunt", _a("mail"), Y)],
    "The Worm on the Grave Goods": [("Coin-Scaled Hauberk", "chest", "of the Hunt", _a("mail"), Y), ("Gold-Warmed Sabatons", "feet", "of the Defender", _a("plate"), S), ("Worm-Tooth Pike", "two_hand", "of the Hunt", _w("polearm"), A), ("Cup That Was in With Him", "off_hand", "of the Restorer", None, H)],
    "King Skuli, Who's Got the Votes": [("Skuli's Handshake", "main_hand", "of the Champion", _w("mace_1h"), S), ("Crown He Taxed Eggs For", "head", "of the Champion", _a("plate"), S), ("Mantle With the Good Manners", "shoulder", "of the Invoker", _a("cloth"), I), ("Lamp He Was Left", "off_hand", "of the Prophet", None, H)],
    "The Teller, Who's Still Counting": [("Four Hundred and Seven Beads", "neck", "of the Sorcerer", None, I), ("Tally-Stick Staff", "two_hand", "of the Prophet", _w("staff"), H), ("Robe With Ink to the Elbow", "chest", "of the Invoker", _a("cloth"), I), ("Belt Notched on Both Sides", "waist", "of the Monkey", _a("leather"), A)],
    "What's Been at the Ropes": [("Chewed-Through Bowline", "waist", "of the Tiger", _a("leather"), A), ("Drop-Forged Grapple", "main_hand", "of the Hunt", _w("fist_weapon"), A), ("Longbow Strung With the Old Rope", "ranged", "of the Hunt", _w("bow"), A), ("Leggings for a Head for Heights", "legs", "of the Champion", _a("plate"), S)],
    "The Badger With the Crown On": [("Gudrod's Second-Best Axe", "main_hand", "of the Champion", _w("axe_1h"), S), ("Badger-Gray Jerkin", "chest", "of the Monkey", _a("leather"), A), ("Bracken-Lined Slippers", "feet", "of the Restorer", _a("cloth"), H), ("Sapphire as Big as an Egg", "ring", "of the Eagle", None, X)],
}
LORE = {
    BARROW: "He was king for four years, and he's been dead for nine hundred, and he's never been able to leave it alone. It's the biggest mound in Haugland. He's had a carpet put in. If you've been lying in the dark for a couple of hundred years with nobody coming to the door, then there'll be a knock one night, and it'll be him, and he'll have brought a bottle.",
    GRAVES: "They're the oldest graves there are, and somebody wanted them a long way off. They dug, and they went on digging, and they came out through the bottom of the country, and they let the boxes down into the sky on ropes. There were thirty-one of them. There isn't a name on one. They've all got their backs to the north.",
    SETT: "It was a mound once, with a king in it, and nobody wrote him down, and it fell in. The badgers dug down to him from the side about three hundred years ago. They've been in with him ever since. They change the bedding on a Friday.",
    "The Doorkeeper, Who Wants Your Name": "You've got to have a doorkeeper, or anybody might come in. He's stood there for nine hundred years with a slate. He writes your name down when you go in, and he rubs it out when you go out again, and there's a very long list of people who he hasn't rubbed out.",
    "Two Kings in the One Bed": "Asgrim and Osgrim were brothers, and they fell off the same horse. There was the one mound dug, and there was a good deal of shouting about whose it was, and it was coming on to rain. So they were put in together, with a line down the middle. They've each got one of the blankets. They've neither of them ever admitted who was holding the reins.",
    "The Show of Hands": "He'll shake hands with anybody, will Skuli. It's what everybody says about him. What they don't say is that he doesn't always give it back. He keeps them in here. When he wants to know how a vote's going to go, he puts the lamp up, and he asks them, and he counts.",
    "The Worm on the Grave Goods": "You'll always get a worm. If you put gold down in a hole, and you leave it for long enough, then there'll be one morning when there's something lying on it. Nobody's ever seen one arrive. It isn't greedy. It's only that it's been told to look after something, and it's not sure by whom, and it's not going to be the one who lost any.",
    "King Skuli, Who's Got the Votes": "Skuli the Obliging taxed eggs, and he lost two wars, and he's the only king on the hill who anybody ever liked. He remembers your name, and he'll remember your mother's. He's lain there in the dark for all this time and he's worried about people. There's something hanging under the country that he doesn't want you to have to know.",
    "The Teller, Who's Still Counting": "There's always been somebody to do the count, and for the first one there was him. He'd got as far as three hundred when somebody took him to one side. He's been trying to get back to it ever since. He's very nearly there. He gets to the last one, and it isn't on the table, and he looks up, and he starts again.",
    "What's Been at the Ropes": "Nobody knows what it lives on, down there. There's nothing for a mile in any direction, and that's straight down. It's found that if it chews through the rope then the box falls, and it goes down after it, all of the way, and it's gone for about an hour. Then it comes back up. It seems to be enjoying itself.",
    "The Badger With the Crown On": "He isn't a king, he's only looking after it. There's always one of them who does. It gets handed down. He sleeps up against the box, on the side where the lid's cracked, and he's gone gray, and he snores. If you'd had nobody else to come and see you for a thousand years then you might not mind it.",
}
TOWN = dict(
    map=TW, inn="hgl_innkeeper", trainers={"hgl_dead": ["tailoring"], "hgl_tauren": ["herbalism", "leatherworking"]},
    box=("mailbox_hgl_innkeeper", (116, 156), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. It's got two slots. There's one that says 'LIVING', and there's one that says 'OTHER', and the second one's a good deal more worn."),
    vendors={
        "hgl_innkeeper": ("Solveig Two-Tables", "kharad", "female", 2, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Come in, wipe your feet, that's the dinner for the hill, so don't lean on it. I've always got two tables laid. There's one for whoever's here. The other one isn't, but you never know, and I'd hate for them to come all that way. You can have a bed. If you hear somebody on the stairs in the night then you just say 'Occupied.'"),
        "hgl_shop": ("Arnfinn Candle-Seller", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "I do candles, and I do string, and I do a very good line in chairs. They're for outside. They've got to stand up to the weather, and to being sat on by people who can't feel if it's wobbly. You'll be after something for a cut, I expect. I'm afraid that most of my customers have gone past it."),
        "hgl_smith": ("Asbrand Hinge-Mender", "kharad", "male", 4, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "It's all hinges, here. It's three hundred and eleven front doors, and they're stone, and they've each got to open for somebody who isn't very strong. I've got it so as my mother can do it with one finger. She's been dead since the spring. She said that it squeaked. Give that here, I'll do you an edge while I'm waiting for this to cool."),
    },
    people={
        "hgl_speaker": ("Yrsa, Who Does the Count", "kharad", "female", 37, "down", "Two hundred and four, two hundred and five, you'll have to hold on a minute. Two hundred and *five*. I can talk, as long as I keep my finger on it. I'm the Law-Speaker. If you want to know if something's allowed then I'll tell you, and if you want to know if it's right then you've got to ask everybody."),
        "hgl_digger": ("Kettil Deep-Digger", "kharad", "male", 44, "up", "I'm not being morbid. Everybody thinks that I'm going to be morbid. I like it, I like it that there's a bed made up for everybody. I've done four on my own. You've got to think about what they'd want to look at. Old Mrs. Sten wanted the bakery."),
        "hgl_tauren": ("Orro Longgrass", "tauren", "male", 12, "left", "Peace to you, and to whoever's walking with you. You'd be surprised how often there's somebody. I came to see how these people talk to their dead. I'd thought that I would teach them something. I'm so glad that I kept my mouth shut."),
        "hgl_dead": ("Edmund Clay, Late of Lordaeron", "undead", "male", 13, "right", "Do sit down. You'll excuse my not shaking hands, there's been some trouble about it locally. I'm the only one here who's dead and *up*. They do find it a bit forward of me. But they've given me a chair, and somebody comes and sits by it on a Sunday, and I haven't the heart to tell them that I'm in it."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"hgl_row", "hgl_dogs", "hgl_ropes", "hgl_man", "hgl_pond", "hgl_turned", "hgl_deep"}
ELSEWHERE = {
    "hgl_row": ("haugland", TW.NPCS["row"], ("Ragnhild Sunday-Best", "kharad", "female", 41, "left", "Don't mind me, I'm only having a word with my husband. No, he's *listening*. He's a much better listener than he used to be. I'm just telling him who's had a baby. You'd think that he'd have something to say about it, it's his own cousin.")),
    "hgl_dogs": ("haugland", TW.NPCS["dogs"], ("Eirik Dog-Keeper", "kharad", "male", 31, "left", "Get down, Bramble! I'm sorry. You'll have wet on your trousers. No, you won't be able to see it. They've not had anybody new up here for a month, and they get silly. You're allowed to say hello. You just put your hand down, about there.")),
    "hgl_ropes": ("haugland", TW.NPCS["ropes"], ("Tove Rope-Walker", "kharad", "female", 14, "right", "You're all right, stay there, I'll be back. (She walks away from you, backward, twisting. It takes her some time. She comes back.) There. You were saying? You'll have to be quick, I'm off again in a minute. It's two hundred yards to that post, and I've got it so that I can do a whole conversation in about nine goes.")),
    "hgl_man": ("haugland", TW.NPCS["man"], ("Hroald White-Knees", "kharad", "male", 25, "right", "You're standing on his elbow. It doesn't matter, everybody does. My dad did this, and his dad did it, and I've done it for fifty years, and there isn't one of us who's ever known who he's meant to be. He's just some fellow having a lie-down.")),
    "hgl_pond": ("haugland", TW.NPCS["pond"], ("Inga Pond-Sitter", "kharad", "female", 30, "left", "Shh, look, there's one asleep on my bucket. I've been standing here for twenty minutes. I said 'Excuse me,' and it opened one eye, and it shut it again. I've got a kettle on at home.")),
    "hgl_turned": ("haugland", TW.NPCS["turned"], ("Old Sigrun of the Stones", "kharad", "female", 45, "down", "Nobody comes up here, so I'm out of practice. You say something, and then I say something, is that it? They're all looking the other way, aren't they? You get used to it. I had my chair on that side for years, so as to see their faces. They haven't got any.")),
    "hgl_deep": ("haugland", TW.NPCS["deep"], ("Kettil's Gran", "kharad", "female", 24, "right", "I dug for fifty-one years, and then it was my back. I can still tell you what's under your feet. That's clay, and that's chalk, and then that's *nothing*. You listen at the edge there. You can hear it whistle.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["There's a very small mound in here, about as big as a loaf. There's a stone on it that's got 'Mouse' on it. Somebody's put down a crumb.", "It's all cowslips. There's a chair in the middle of it, and there isn't a door anywhere. It looks as if somebody just likes it here.", "Somebody's laid a table in the grass, for two. It's been out for years. There's a bird's nest in one of the cups."],
    "behind": ["It's in behind the hill, where it's always in the shade. There's a door there, no bigger than a cupboard, and somebody's left a pair of slippers outside.", "You push the grass to one side, and there's a step, and another step."],
    "island": ["You can see all of the lights from up here, one to a door, right along the hill. You can't tell from here which of the houses have got somebody alive in them.", "The top's been worn flat. There's room for two people to sit, if they were fond of each other."],
}
from tools.haugland_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
