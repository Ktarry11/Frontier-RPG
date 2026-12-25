"""
The Hush (40-44), through the crack at the bottom of the Long Gutter: the White Fold, the Far Bells, the Last Lamp on two floors and the Moonmilk. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_white_fold.py, handbuilt_home_far_bells.py and handbuilt_home_hush_deeps.py, the fights are combat/encounters/hush.py, the quests are tools/hush_quests.py, and the plan is docs/hush_brief.md.

THE STORY. Three hundred dwarves came down here to dig, a hundred and forty years ago, and their lamps went out. Their great-grandchildren keep sheep. They get about by bells and by rope, and they aren't blind.
Nobody's ever told them. They've got perfectly good eyes, and there's never been anything to use them on. It's all white, all of it, as far as you can see, and there isn't one of them who knows. The last
lampwright shut himself in with the last lamp and nine hundred barrels of oil, because of what the light brought up out of the Black.
"""
from tools import handbuilt_home_white_fold as TW

KEY, PREFIX = "hush", "hsh"
FOLD, BELLS = "The White Fold", "The Far Bells"
LAMP, OIL, MILK = "The Last Lamp", "The Last Lamp: Under the Oil", "The Moonmilk"
PARENT, DEEPS = BELLS, "handbuilt_home_hush_deeps"
PARENTS = {MILK: FOLD}
OPEN = {FOLD: "handbuilt_home_white_fold", BELLS: "handbuilt_home_far_bells"}
ZONE_LEVELS = {FOLD: [40, 42], BELLS: [42, 44], LAMP: [42, 43], OIL: [43, 44], MILK: [41, 43]}
QUEST_MAPS = {}
REWARD_START = 488


def _m(template, lo, hi, sprite, shape, school, names, where=FOLD, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the White Fold
    "Strayed Ram": _m("beast_large", 40, 41, "kw_white_ram", "beast", "physical", ["Head Down", "Takes Your Legs", "Won't Be Told"]),
    "Listening Hound": _m("beast_fast", 40, 42, "kw_listening_hound", "beast", "physical", ["Bite", "Hears Your Heart", "Comes In Low"]),
    "Long-Billed Feeler": _m("beast_fast", 40, 42, "kw_feeler_bird", "beast", "physical", ["Feels for You", "Unpicks a Seam", "Stabs Where You Were"]),
    "Pale Mole": _m("beast_large", 40, 42, "kw_pale_mole", "beast", "physical", ["Shovel Hand", "Soft Ground", "Pulls You Down to Look"]),
    "Thunderfoot": _m("beast_large", 42, 42, "kw_thunderfoot", "rare", "physical", ["Head Down", "Big Low Bell", "Walks Through You", "Doesn't Follow"], mult=1.7),
    "The One Who Answers": _m("elemental_caster", 42, 42, "kw_one_who_answers", "rare", "shadow", ["Says It Back", "Your Own Voice", "Come In and Wash Your Hands", "A Bit Sharp"], mult=1.7),
    # ---------------------------------------------------------------- the Far Bells
    "Whisker Bear": _m("beast_large", 42, 43, "kw_whisker_bear", "beast", "physical", ["Heavy Paw", "Feels You Coming", "Leans"], BELLS),
    "Shore Listener": _m("beast_large", 42, 44, "kw_listening_crab", "beast", "physical", ["Pinch", "Two Legs Up", "Closer"], BELLS),
    "Quiet One": _m("elemental_caster", 42, 44, "kw_listener", "caster", "shadow", ["Takes the Sound Out", "Stands Behind You", "Hush"], BELLS),
    "Far Hound": _m("beast_fast", 42, 44, "kw_far_hound", "beast", "physical", ["Bite", "Runs You Down", "One of Eight"], BELLS),
    "The Ninth Hound": _m("beast_fast", 44, 44, "kw_ninth_hound", "rare", "physical", ["Only the Last One", "Shuts the Gate", "Never a Foot Wrong", "Eight Behind You"], BELLS, 1.7),
    "Table for Eight": _m("beast_large", 44, 44, "kw_table_for_eight", "rare", "physical", ["Big Pinch", "Everybody Sit Down", "Lays a Place for You", "Tips Over"], BELLS, 1.7),
    # ---------------------------------------------------------------- the Last Lamp
    "Miner With No Light": _m("undead_warrior", 42, 43, "kw_lamp_miner", "warrior", "physical", ["Swings the Lamp", "Pick", "Still on Shift"], LAMP),
    "Lamp Golem": _m("elemental_bruiser", 42, 43, "kw_lamp_golem", "bruiser", "physical", ["Stone Fist", "Up the Corridor", "Down the Corridor"], LAMP),
    "Door Hound": _m("beast_fast", 42, 43, "kw_listening_hound", "beast", "physical", ["Bite", "Got In Somehow", "Hears Your Heart"], LAMP),
    "Oil-Soaked Miner": _m("undead_warrior", 43, 44, "kw_oil_miner", "warrior", "fire", ["Slick Hands", "Drips", "Don't Strike a Light"], OIL),
    "Something in Your Voice": _m("elemental_caster", 43, 44, "kw_listener", "caster", "shadow", ["Calls You", "Laughs Like You", "Around the Corner"], OIL),
    "Barrel Crab": _m("beast_large", 43, 44, "kw_barrel_crab", "beast", "physical", ["Pinch", "Out of the Barrel", "Back In It"], OIL),
    "Door-Warden Baird": _m("undead_warrior", 42, 42, "kw_bell_knight", "boss", "physical", ["Rings First", "Then Swings", "By the Regulations"], LAMP, 2.4),
    "The Unlit Watch": _m("elemental_bruiser", 43, 43, "kw_unlit_watch", "boss", "physical", ["Up", "Down", "Where's the Lamp"], LAMP, 2.4),
    "What Learned Its Name": _m("elemental_caster", 43, 43, "kw_learned_its_name", "boss", "shadow", ["Says Your Name", "Says It Better", "Waits for You to Answer"], OIL, 2.4),
    "Lampwright Orrin, Who Kept It": _m("humanoid_caster", 44, 44, "kw_lamp_keeper", "boss", "fire", ["Keep Back", "Hot Oil", "You'll Bring It Here"], OIL, 2.4),
    "The Mouth": _m("beast_large", 44, 44, "kw_mouth", "boss", "frost", ["Bites the Dark", "Hangs Out Its Light", "Breathes In"], OIL, 2.6),
    "The Last Lamp, Still Lit": _m("elemental_caster", 44, 44, "kw_last_lamp", "boss", "holy", ["Too Bright", "A Hundred and Forty Years", "Burns Straight Up"], OIL, 2.5),
    # ---------------------------------------------------------------- the Moonmilk
    "Milk-Pale Crawler": _m("beast_fast", 41, 43, "kw_milk_crawler", "beast", "nature", ["Nip", "Off the Ceiling", "Soft Feet"], MILK),
    "Curdled Drip": _m("elemental_caster", 41, 43, "kw_curdled_drip", "caster", "nature", ["Cold Drop", "Sets", "Sour"], MILK),
    "The Milk That Got Up": _m("elemental_bruiser", 43, 43, "kw_milk_got_up", "boss", "nature", ["Leans In", "Sets Around You", "Drip, Drip"], MILK, 2.3),
}
HEAVY = {"Door-Warden Baird": "Last Bell", "The Unlit Watch": "End of the Round", "What Learned Its Name": "Your Whole Name", "Lampwright Orrin, Who Kept It": "Nine Hundred Barrels", "The Mouth": "Shut", "The Last Lamp, Still Lit": "All of It at Once", "The Milk That Got Up": "Whole Bucket"}
HEROIC_ONLY = ("The Last Lamp, Still Lit",)
TABLES = {
    FOLD: {"open_zone": {"Strayed Ram": 3, "Listening Hound": 4, "Pale Mole": 2}, "subzones": {
        "Coldbyre": None, "The Draft Side": {"Strayed Ram": 4, "Listening Hound": 3}, "The Combings": {"Long-Billed Feeler": 9}, "The Nine Folds": {"Strayed Ram": 8, "Thunderfoot": 0}, "The Milk": {"Pale Mole": 8}, "The Last Post": {"Listening Hound": 7, "The One Who Answers": 0},
        "Moonmilk Bank": {"Listening Hound": 5, "Pale Mole": 3}}},
    BELLS: {"open_zone": {"Whisker Bear": 4, "Far Hound": 3, "Quiet One": 2}, "subzones": {
        "The Far Post": {"Quiet One": 8}, "The Hill With No Bell": {"Far Hound": 8, "The Ninth Hound": 0}, "The Lamp Gate": {"Quiet One": 5, "Far Hound": 3}, "The Blackshore": {"Shore Listener": 9, "Table for Eight": 0}, "The Bone Meadow": {"Whisker Bear": 8}, "The Thirty": {"Shore Listener": 5, "Quiet One": 3}}},
}
_N = {"herb_khadgar": 5, "herb_goldthorn": 2, "herb_fadeleaf": 2, "ore_mithril": 5, "ore_gold": 1, "ore_truesilver": 2}
_FISH = {"slots": 8, "active_percent": 0.6, "table": {"fish_smallfish": 1, "fish_bristle_whisker_catfish": 3}}
NODES = {"white_fold": {"slots": 26, "active_percent": 0.45, "table": _N}, "far_bells": {"slots": 26, "active_percent": 0.45, "table": {"herb_khadgar": 2, "herb_purple_lotus": 5, "ore_mithril": 4, "ore_truesilver": 6}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Thunderfoot": [("Bellwether's Yoke", "shoulder", "of the Defender", _a("plate"), S), ("Horn-Tip Knuckles", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Fleece That Wouldn't Be Led", "back", "of the Restorer", _a("cloth"), H), ("Gate-Breaker Boots", "feet", "of the Champion", _a("plate"), S)],
    "The One Who Answers": [("Throat-Lozenge Charm", "neck", "of the Sorcerer", None, I), ("Hood of the Second Voice", "head", "of the Invoker", _a("cloth"), I), ("Echo-Strung Bow", "ranged", "of the Monkey", _w("bow"), A), ("Mitts With Clean Hands In", "hands", "of the Prophet", _a("cloth"), H)],
    "The Ninth Hound": [("Ninth Hound's Pelt", "back", "of the Monkey", _a("cloth"), A), ("Collar for the Last in Line", "neck", "of the Hunt", None, A), ("Soft-Shut Leggings", "legs", "of the Tiger", _a("leather"), A), ("Gate-Latch Bracers", "wrist", "of the Champion", _a("plate"), S)],
    "Table for Eight": [("Table-Top Shield", "off_hand", "of the Defender", _w("shield"), S), ("Second-Course Claw", "main_hand", "of the Champion", _w("axe_1h"), S), ("Napkin-White Hauberk", "chest", "of the Eagle", _a("mail"), Y), ("Place-Setting Band", "ring", "of the Prophet", None, H)],
    "Door-Warden Baird": [("Baird's Second Bell", "main_hand", "of the Defender", _w("mace_1h"), S), ("Helm With No Need of Holes", "head", "of the Champion", _a("plate"), S), ("Regulation Gauntlets", "hands", "of the Hunt", _a("mail"), A), ("Doorstep Loop", "ring", "of the Restorer", None, H)],
    "The Unlit Watch": [("Lens Nobody Lit", "off_hand", "of the Invoker", None, I), ("Greaves of the Same Corridor", "legs", "of the Defender", _a("plate"), S), ("Round-Walker's Girdle", "waist", "of the Eagle", _a("mail"), Y), ("Half a Mile of Stone", "two_hand", "of the Champion", _w("mace_2h"), S)],
    "What Learned Its Name": [("Mantle That Says It Back", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Knife From Around the Corner", "main_hand", "of the Tiger", _w("dagger"), A), ("Hush-Soled Slippers", "feet", "of the Monkey", _a("leather"), A), ("Name-Tag, Yours", "neck", "of the Prophet", None, H)],
    "Lampwright Orrin, Who Kept It": [("Lampwright's Scorched Robe", "chest", "of the Invoker", _a("cloth"), I), ("Lamp-Smashing Hammer", "main_hand", "of the Eagle", _w("mace_1h"), X), ("Beard-Clasp of the Last Watch", "ring", "of the Sorcerer", None, I), ("Cuffs Singed at the Edge", "wrist", "of the Prophet", _a("cloth"), H)],
    "The Mouth": [("Stalk With the Light Still On", "two_hand", "of the Sorcerer", _w("staff"), I), ("Jawbone Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Throat-Hide Jerkin", "chest", "of the Hunt", _a("leather"), A), ("Tooth It Kept Thirty Behind", "two_hand", "of the Tiger", _w("polearm"), A)],
    "The Last Lamp, Still Lit": [("Halo of a Hundred and Forty Years", "head", "of the Prophet", _a("cloth"), H), ("Straight-Up Flame", "ranged", "of the Restorer", _w("wand"), H), ("Breastplate That Lights the Way", "chest", "of the Defender", _a("plate"), S), ("Edge of the First Morning Here", "main_hand", "of the Hunt", _w("sword_1h"), A)],
    "The Milk That Got Up": [("Curd-Set Cuirass", "chest", "of the Champion", _a("plate"), S), ("Skimmer's Wand", "ranged", "of the Invoker", _w("wand"), I), ("Drip-Drip Sash", "waist", "of the Restorer", _a("cloth"), H), ("Boots From the Cheese Shelf", "feet", "of the Hunt", _a("mail"), A)],
}
LORE = {
    LAMP: "They came down with three hundred lamps, and they built a hall to keep them in. It's got handrails now, and there isn't one lamp in it that works. The dead are still on shift. The door was shut from the inside.",
    OIL: "It's barrels, all the way down. There are nine hundred of them, and somebody told his whole family that there weren't any. It's warm down here. There's a light on at the end.",
    MILK: "It drips, and it sets, and it's as soft as curd, and they keep the cheese in it all summer. There's a good thick door. Nobody's ever asked what the milk does when the door's shut.",
    "Door-Warden Baird": "Regulations say that you ring before you strike, so that nobody can say they weren't told. He's been dead for a hundred years. He's never missed the bell.",
    "The Unlit Watch": "It was built to carry a lamp up the corridor, and then down the corridor. The lamp went out. Nobody had thought to tell it about that.",
    "What Learned Its Name": "It started with footsteps, and then it was coughs. By the winter it could do your mother. It's got everybody's voice, and it's never had anything to say with one.",
    "Lampwright Orrin, Who Kept It": "He put out two hundred and ninety-nine lamps in one night, and he saved everybody who was left. Then he had one more to do. He's still holding it.",
    "The Mouth": "It hangs a small cold light out in front of itself, on a stalk, and it waits. It came up out of the Black a hundred and forty years ago, because somebody had done the same thing, and theirs was brighter.",
    "The Last Lamp, Still Lit": "He put it in here so that nothing would find it. It's been looked at by one man for a hundred and forty years, and he was crying for most of it. It wants to be looked at by somebody else.",
    "The Milk That Got Up": "It's had a very long time to set, and nobody had stirred it.",
}
TOWN = dict(
    map=TW, inn="hsh_innkeeper", trainers={"hsh_cook": ["cooking", "fishing"], "hsh_herbs": ["herbalism", "alchemy"], "hsh_smith": ["blacksmithing", "mining"], "hsh_hide": ["leatherworking", "skinning"]},
    box=("mailbox_hsh_innkeeper", (124, 114), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. There's a bell on the flap, and it's got two notes. One of them's for if there's something in it."),
    vendors={
        "hsh_innkeeper": ("Innkeeper Morwen Softstep", "dwarf", "female", 1, "down", 40, False, ["meal_kodo_ribs", "drink_birch_wine", "hunters_brace_platter", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "That's a new one. That's a heavy boot, and there's a squeak in the left. You come in, there's three steps down, and there's a bench on your right hand. I can bind your hearth here. You'll not see much. That's a thing that visitors say, and I've never known what they mean by it."),
        "hsh_shop": ("Ewan, Who's Got It on a Hook", "dwarf", "male", 2, "left", 41, False, ["healing_potion_major", "mana_potion_major", "parchment", "vial_empty", "whetstone", "flux_weak", "coal", "broadhead_arrows", "quarrel_bolts"],
                     "Every bottle's got a string on it, and there's knots in the string. One's for healing. Two's for the other thing. Three knots, you put it back, and you go and wash your hands, and you tell my wife."),
    },
    people={
        "hsh_smith": ("Hilda Ringiron", "dwarf", "female", 3, "right", "I cast bells. I'll do you a sword as well, if you want one, but I'll warn you now, it'll have a note. They've all got a note. I had a fellow come in here once with a sword that was a B flat, and he'd never noticed. I felt quite sorry for him."),
        "hsh_hide": ("Una, Who Weaves by Thumb", "dwarf", "female", 5, "left", "Don't lean on that, it's my sister. I've got her down as far as the elbows. You can hold her hand, if you like, it's finished, and people do. She's been gone six years, and she's still got the best handshake in Coldbyre."),
        "hsh_cook": ("Brona the Cheesewife", "dwarf", "female", 0, "down", "You tap it. You hear that? That's hollow, that's not ready. That one's ready. That one, I don't know what that one's doing, and I've asked it to leave. There's a hard one and a soft one, and there's the blue, and you've got to sign something."),
        "hsh_herbs": ("Tam Smells-It", "dwarf", "male", 5, "right", "You've been in the wet. You've had pie. You're fond of somebody who's not here, and he smells of soap. I'm not being rude, it's just there, it's all over your collar. What was it that you were after?"),
        "hsh_elder": ("Grandmother Hesper", "dwarf", "female", 7, "down", "I'm a hundred and one. I can tell you who's at the door by how long they stand there before they knock. You didn't stand there at all. You came straight in, and you put your hat on the peg, and you'd never been here before in your life."),
        "hsh_ringer": ("Ringer Alasdair", "dwarf", "male", 8, "down", "There's a morning bell, and there's a dinner bell, and there's one for coming in. The one for coming in goes down at the end. My father wrote that. He said that you want them to feel as if they've put something heavy on the floor."),
        "hsh_rory": ("Rory Coldbyre, Map-Maker", "dwarf", "male", 11, "right", "It's eleven steps to the well, and it's forty to the big gate, and it's two hundred and six if you go the way that you're not supposed to. I've got it all in my head. It's getting a bit full, so I'm going to have to write it down, and I've got to invent that first."),
        "hsh_tuner": ("Anneliese Vogt, Piano-Tuner", "human", "female", 61, "left", "Your left knee is a little bit sharp. You should have somebody oil it. I'm sorry, it's a habit. When everyone arrived, they were all given somebody to lead them about. They gave me three people to lead."),
        "hsh_painter": ("Yusuf Demir, Who Used to Paint", "human", "male", 62, "down", "It's a very nice evening, isn't it? There's a lot of air. The grass has a sort of a, well. It's got a sort of a *sound*. I'm not good at this. They've all been so kind to me, and I'm a terrible liar."),
        "hsh_counter": ("Gudrun, Who Counts Them In", "dwarf", "female", 9, "right", "That's sixty-one, and that's sixty-two. Don't talk to me until there's a gap. Sixty-three, and that's Bernard, he's late, he's always late, and that's sixty-four. You can stand there, if you like, but if you've got a bell on you then I'll have to count you as well."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"hsh_ailsa", "hsh_post"}
ELSEWHERE = {
    "hsh_ailsa": ("white_fold", (188, 38), ("Ailsa Long-Rope", "dwarf", "female", 2, "right", "Stand still a minute. That's better, I've got you now. You breathe through your mouth when you're thinking, did you know that? The sheep like you. They'd have moved off by now if they didn't, and I'd have moved off with them.")),
    "hsh_post": ("white_fold", (28, 142), ("Fergus at the Last Post", "dwarf", "male", 13, "left", "That's the last bell, there. There's nothing past it that rings. I do it on the hour, and I do it twice if it's foggy, because Morwen says that it comes over a bit thin in the fog. I'd not know. I'm always at this end.")),
    "hsh_stones": ("far_bells", (148, 176), ("Nan, Who Says Good Night to Them", "dwarf", "female", 10, "down", "That's Eilidh, and that's wee Tom, and that's his brother. You put your thumb in, there, where it's worn. Just say hello. They'll not know who you are, but they like to have a visitor. I've told them everything that I know already.")),
    "hsh_gate": ("far_bells", (62, 62), ("Dougal, Who Sweeps the Step", "dwarf", "male", 6, "right", "Mind the step, I've just done it. You're the first who's ever come. I've got a mat, and I've got a boot scraper. I've had them out for thirty years. You might just wipe your feet, if it's not a trouble. It'd mean a lot to me.")),
    "hsh_clerk": ("booty_bay", (44, 60), ("Barnaby Coldbyre, Shipping Clerk", "dwarf", "male", 9, "down", "If it's come in, then it's on a list. If it's gone out, then it's on another list. If it's not on either of them then it's a person, and I can't help you. My family's always been very careful about things that have been sent off and not come back.")),
}
FACTIONS = {"hsh_clerk": "the_fold"}
DEFAULT_FACTION = "the_fold"
CACHES = {FOLD: (4, 41), BELLS: (4, 43)}
FOUND = {
    "glade": ["The grass has been slept in here, by something round. It's still warm.", "Somebody's tied a tiny bell to a stalk of grass, and it's going, ever so slightly, all by itself.", "It's a flat stone, and there's a game scratched into it that you play with your fingertips. It's your turn."],
    "behind": ["You only find it if you've got your hand on the wall, and nobody who can see ever does.", "It's in a hollow about as deep as an elbow. There's a knot of wool to mark the place."],
    "island": ["It's just out of reach of the rope. There's a cheese on it, and it's got a bite out of it.", "You can hear the milk going by on both sides. There's a stool here, with three legs, and somebody's milking bucket."],
}
from tools.hush_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
