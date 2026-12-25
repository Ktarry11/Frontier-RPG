"""
The Hinterlands (48-51), east of Hillsbrad and north of Arathi: Hinterlands West, Hinterlands East, Jintha'Alor and two caves. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_hinterlands_west.py, handbuilt_home_hinterlands_east.py and handbuilt_home_hinterlands_deeps.py, the fights are combat/encounters/hinterlands.py, the quests are
tools/hinterlands_quests.py, and the plan is docs/hinterlands_brief.md.

THE STORY. There's a stair up the side of a mountain in the Hinterlands, and there's one more step on the top of it every morning, and nobody's building it. That's what the dwarves will tell you, anyway.
The stonemason who's staying in Revantusk will tell you that it's nine thousand steps and that no two of them were cut by the same hand. The dead of the valley lay one each. The Vilebranch told them that if
the stair ever got high enough, then she'd look at them again, so they've kept on going up. She left them a thousand years ago, because they'd started throwing people off it. She walked down. She went
past the whole lot of them on the way, and nobody noticed, since they were all looking up. She's on the beach at Revantusk, at the bottom of it, shelling beans.
"""
from tools import handbuilt_home_hinterlands_east as TW

KEY, PREFIX = "hinterlands", "hin"
WEST, EAST = "Hinterlands West", "Hinterlands East"
STAIR, CUT, ROCK, UNDER = "Jintha'Alor", "The Weaver's Cut", "Skulk Rock", "The Stair Under the Stair"
PARENT, DEEPS = EAST, "handbuilt_home_hinterlands_deeps"
PARENTS = {CUT: WEST}
OPEN = {WEST: "handbuilt_home_hinterlands_west", EAST: "handbuilt_home_hinterlands_east"}
ZONE_LEVELS = {WEST: [48, 50], EAST: [49, 51], STAIR: [50, 52], UNDER: [51, 52], CUT: [48, 50], ROCK: [49, 51]}
QUEST_MAPS = {}
REWARD_START = 296


def _m(template, lo, hi, sprite, shape, school, names, where=WEST, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- Hinterlands West
    "Silvermane Howler": _m("beast_fast", 48, 49, "cv_moss_wolf", "beast", "physical", ["Bite", "Hamstring", "Calls the Rest"]),
    "Grounded Razorbeak": _m("beast_large", 48, 49, "cs_heartland_griffon", "beast", "physical", ["Beak", "Flaps at You", "Runs You Down on Foot"]),
    "Vilebranch Scout": _m("humanoid_rogue", 48, 50, "troll_axe_2", "warrior", "physical", ["Thrown Axe", "Cuts Low", "Back Into the Trees"]),
    "Shadra's Broodling": _m("beast_fast", 48, 50, "spider_4", "beast", "nature", ["Fangs", "Slow Venom", "Drops On You"]),
    "Granite Bear": _m("beast_large", 49, 50, "fe_ironfur_bear", "beast", "physical", ["Heavy Swipe", "Leans", "Won't Be Moved"]),
    "Ravine Shrieker": _m("beast_fast", 48, 49, "dw_fused_bat", "caster", "shadow", ["Shriek", "Shriek, Closer", "In Your Hair"]),
    "Queen of the Roost": _m("beast_large", 50, 50, "az_cliff_hippogryph", "rare", "physical", ["Talons", "Nobody Sits Up Here but Me", "Wings Out", "Shoves You Off"], mult=1.7),
    "The Grey Who Walks Behind": _m("beast_fast", 50, 50, "dw_three_age_wolf", "rare", "physical", ["One Bite", "You Heard Nothing", "Keeps Pace", "Goes for the Straggler"], mult=1.7),
    # ---------------------------------------------------------------- Hinterlands East
    "Saltwater Snapjaw": _m("beast_large", 49, 50, "swamp_snapping_turtle", "beast", "physical", ["Snap", "Pulls In", "Lies Across Your Feet"], EAST),
    "Vilebranch Headhunter": _m("humanoid_warrior", 49, 51, "troll_axe_3", "warrior", "physical", ["Long Axe", "Overhead", "Takes Your Measure"], EAST),
    "Vilebranch Soul-Drummer": _m("humanoid_caster", 50, 51, "troll_witchdoctor", "caster", "shadow", ["Low Beat", "Gets in Your Chest", "Quickens"], EAST),
    "Cliff Gryphon": _m("beast_fast", 49, 50, "cs_golden_drakeling", "beast", "physical", ["Claw", "Hop and Bite", "Down the Cliff at You"], EAST),
    "Jade Ooze of the Rock": _m("elemental_bruiser", 49, 51, "slime_green_2", "bruiser", "nature", ["Slaps", "Splits a Bit", "Eats Your Boot"], EAST),
    "Seradane Sleepwalker": _m("elemental_caster", 50, 51, "md_drowsing_drake", "caster", "nature", ["Green Breath", "Heavy Eyelids", "Walks Through You"], EAST),
    "Grandfather Snapjaw": _m("beast_large", 51, 51, "turtle_snapping", "rare", "physical", ["The Big Snap", "Older Than the Village", "Shuts the Door", "Doesn't Let Go Until It Thunders"], EAST, 1.7),
    "The One Who Fell Off": _m("undead_warrior", 51, 51, "zombie_5", "rare", "shadow", ["Grabs Hold", "Didn't Jump", "Look Up There", "All the Way Down"], EAST, 1.7),
    # ---------------------------------------------------------------- Jintha'Alor
    "Step-Layer, Long Dead": _m("undead_warrior", 50, 51, "skeleton_warrior_2", "warrior", "physical", ["Sets One Down", "Squares It Off", "Carries It Up"], STAIR),
    "Vilebranch Kennel Dog": _m("beast_fast", 50, 51, "qg_thornback_wolf", "beast", "physical", ["Bite", "Shakes You", "Off the Chain"], STAIR),
    "Gust That Can't Get Out": _m("elemental_caster", 51, 51, "elemental_air_2", "caster", "nature", ["Shoves", "Round and Round", "Slams a Door"], STAIR),
    "Toll-Keeper Mazj'in": _m("humanoid_warrior", 50, 50, "troll_axe_1", "boss", "physical", ["Hand Out", "Nobody Goes Up for Nothing", "Counts You"], STAIR, 2.3),
    "Old Gnasher": _m("beast_large", 50, 50, "qg_palemane_howler", "boss", "physical", ["Bite", "Chain's Too Long", "Smells Your Hand"], STAIR, 2.3),
    "Vile Priestess Hexx": _m("humanoid_caster", 51, 51, "zm_troll_warrior", "boss", "shadow", ["Black Words", "Higher, She Says", "Marks Your Forehead"], STAIR, 2.4),
    "The Wind Under the Stair": _m("elemental_caster", 51, 51, "cv_last_wind", "boss", "nature", ["Rattles It", "Finds the Gap", "Three Years in a Cupboard"], STAIR, 2.4),
    "Step Nine Thousand and One": _m("elemental_bruiser", 52, 52, "golem_stone_4", "boss", "physical", ["Wet Mortar", "One More", "Square on the Corners"], STAIR, 2.5),
    "What They Thought Was Up There": _m("elemental_caster", 52, 52, "um_heron_of_seven_necks", "boss", "holy", ["Looks Down", "All That Light", "Doesn't Know Your Name"], STAIR, 2.5),
    # ---------------------------------------------------------------- the Stair Under the Stair
    "Fallen Axe-Bearer": _m("undead_warrior", 51, 52, "hin_fallen_axe", "warrior", "physical", ["Broken Axe", "Broken Arm", "Gets Back Up"], UNDER),
    "Fallen Headhunter": _m("undead_warrior", 51, 52, "hin_fallen_hunter", "warrior", "physical", ["Splintered Arrow", "Draws the Bow Anyway", "Aims Where You Were"], UNDER),
    "Fallen Witch Doctor": _m("undead_caster", 51, 52, "hin_fallen_doctor", "caster", "shadow", ["Wrong Way Round Hex", "Rattles", "Says It Backward"], UNDER),
    "Landing Ghost": _m("undead_caster", 51, 52, "hin_landing_ghost", "caster", "frost", ["Goes Past You", "Cold Draft", "Arms Out"], UNDER),
    "The First One Over": _m("undead_warrior", 51, 51, "hin_first_over", "boss", "physical", ["Grabs Your Wrist", "Thousand-Year Grudge", "Didn't Slip"], UNDER, 2.4),
    "Ix'wani, Who Pairs the Sandals": _m("undead_caster", 51, 51, "hin_ixwani", "boss", "shadow", ["What Size Are You", "Left One, Right One", "Puts You on the Shelf"], UNDER, 2.4),
    "Everybody Who Landed": _m("undead_warrior", 52, 52, "pl_flesh_golem", "boss", "physical", ["A Lot of Hands", "All Talking at Once", "Leans Up at You"], UNDER, 2.5),
    "High Priest Mal'kiri, Who Did the Pushing": _m("undead_caster", 52, 52, "hin_pusher", "boss", "shadow", ["Open Palm", "Says a Blessing", "Mind the Edge"], UNDER, 2.5),
    "Somebody Who's Still Falling": _m("undead_caster", 52, 52, "hin_still_falling", "boss", "frost", ["Goes By Again", "Catches at You", "Colder Every Time"], UNDER, 2.5),
    "The Hand in Your Back": _m("undead_caster", 52, 52, "spectre", "boss", "shadow", ["A Small Push", "Right Between the Shoulders", "Nobody There"], UNDER, 2.5),
    # ---------------------------------------------------------------- the caves
    "Web-Hung Broodmother": _m("beast_large", 49, 50, "spider_broodmother_1", "beast", "nature", ["Big Fangs", "Spins", "Rears Up"], CUT),
    "Thread-Runner": _m("beast_fast", 48, 50, "spider_5", "beast", "nature", ["Nip", "Down the Line", "Tugs"], CUT),
    "The Last of Shadra's Daughters": _m("beast_large", 50, 50, "spider_broodmother_2", "boss", "nature", ["Old Venom", "Eight Knives", "Feels You Move"], CUT, 2.3),
    "Green That Got In": _m("elemental_bruiser", 49, 51, "ooze_acid_2", "bruiser", "nature", ["Burns", "Drips on You", "Up Your Sleeve"], ROCK),
    "Rock-Sick Bat": _m("beast_fast", 49, 50, "cs_shardlight_bat", "beast", "nature", ["Bites", "Glows at You", "Flies Into the Wall"], ROCK),
    "The Slow Green": _m("elemental_bruiser", 51, 51, "mar_noxious_slime", "boss", "nature", ["Leans on You", "Gets Everywhere", "Isn't in Any Hurry"], ROCK, 2.4),
}
HEAVY = {"Toll-Keeper Mazj'in": "Paid in Full", "Old Gnasher": "End of the Chain", "Vile Priestess Hexx": "Throws You Off", "The Wind Under the Stair": "Every Door at Once", "Step Nine Thousand and One": "Set in Place", "What They Thought Was Up There": "The Whole Sky",
         "The First One Over": "Takes You With Him", "Ix'wani, Who Pairs the Sandals": "A Perfect Fit", "Everybody Who Landed": "Everybody Lands", "High Priest Mal'kiri, Who Did the Pushing": "Both Hands", "Somebody Who's Still Falling": "Nine Hundred Years of It", "The Hand in Your Back": "One Good Push",
         "The Last of Shadra's Daughters": "Both Fangs", "The Slow Green": "All of It"}
HEROIC_ONLY = ("What They Thought Was Up There", "The Hand in Your Back")
TABLES = {
    WEST: {"open_zone": {"Silvermane Howler": 4, "Granite Bear": 3}, "subzones": {
        "The Bothy": None, "Aerie Peak": {"Grounded Razorbeak": 7, "Queen of the Roost": 0}, "Plaguemist Ravine": {"Ravine Shrieker": 8}, "Quel'Danil Lodge": {"Vilebranch Scout": 7, "Silvermane Howler": 2}, "Valorwind Lake": {"Silvermane Howler": 5, "Granite Bear": 3, "The Grey Who Walks Behind": 0},
        "The Creeping Ruin": {"Vilebranch Scout": 5, "Granite Bear": 3}, "Shadra'Alor": {"Shadra's Broodling": 9}}},
    EAST: {"open_zone": {"Vilebranch Headhunter": 3, "Cliff Gryphon": 2, "Granite Bear": 2}, "subzones": {
        "Revantusk": None, "Seradane": {"Seradane Sleepwalker": 8}, "Skulk Rock": {"Jade Ooze of the Rock": 8}, "The Altar of Zul": {"Vilebranch Headhunter": 5, "Vilebranch Soul-Drummer": 4}, "Under the Landings": {"Vilebranch Headhunter": 5, "Vilebranch Soul-Drummer": 3, "The One Who Fell Off": 0},
        "The Overlook": {"Cliff Gryphon": 8}, "The Long Beach": {"Saltwater Snapjaw": 8, "Grandfather Snapjaw": 0}, "The Low Strand": {"Saltwater Snapjaw": 8}}},
}
_N = {"herb_khadgar": 3, "herb_purple_lotus": 4, "herb_fadeleaf": 2, "ore_mithril": 5, "ore_truesilver": 3, "ore_gold": 1}
_FISH = {"slots": 10, "active_percent": 0.6, "table": {"fish_smallfish": 1, "fish_bristle_whisker_catfish": 3}}
NODES = {"hinterlands_west": {"slots": 26, "active_percent": 0.45, "table": _N}, "hinterlands_east": {"slots": 26, "active_percent": 0.45, "table": {**_N, "ore_truesilver": 4}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Queen of the Roost": [("Queen's Moulted Mantle", "shoulder", "of the Monkey", _a("leather"), A), ("Roost-Ring", "ring", "of the Hunt", None, A), ("Highest-Branch Hood", "head", "of the Sorcerer", _a("cloth"), I), ("Perch-Splinter Spear", "two_hand", "of the Tiger", _w("polearm"), A)],
    "The Grey Who Walks Behind": [("Pelt You Never Heard", "back", "of the Tiger", _a("cloth"), A), ("Straggler's Boots", "feet", "of the Hunt", _a("mail"), A), ("Gauntlets of the Last in Line", "hands", "of the Champion", _a("plate"), S), ("Grey Whisker Charm", "neck", "of the Prophet", None, H)],
    "Grandfather Snapjaw": [("Grandfather's Front Door", "off_hand", "of the Defender", _w("shield"), S), ("Snapjaw Greaves", "legs", "of the Champion", _a("plate"), S), ("Salt-Crusted Kilt", "legs", "of the Eagle", _a("mail"), Y), ("Pearl From Under His Tongue", "ring", "of the Prophet", None, H)],
    "The One Who Fell Off": [("Handful of Somebody's Robe", "hands", "of the Invoker", _a("cloth"), I), ("Knife That Kept Falling", "main_hand", "of the Tiger", _w("dagger"), A), ("Belt That Didn't Hold", "waist", "of the Monkey", _a("leather"), A), ("Stone He Was Carrying", "off_hand", "of the Restorer", None, H)],
    "Toll-Keeper Mazj'in": [("Toll-Keeper's Heavy Hand", "main_hand", "of the Champion", _w("mace_1h"), S), ("Coin-Sewn Hauberk", "chest", "of the Hunt", _a("mail"), A), ("Bracers of the First Landing", "wrist", "of the Defender", _a("plate"), S), ("Ring Off the Next Finger", "ring", "of the Invoker", None, I)],
    "Old Gnasher": [("Gnasher's Collar", "neck", "of the Tiger", None, A), ("Kennel-Hide Jerkin", "chest", "of the Monkey", _a("leather"), A), ("Chain With Nothing On It", "waist", "of the Champion", _a("plate"), S), ("Good Old Tooth", "main_hand", "of the Hunt", _w("fist_weapon"), A)],
    "Vile Priestess Hexx": [("Robe of Black Words", "chest", "of the Sorcerer", _a("cloth"), I), ("Hexx's Mourning Beads", "neck", "of the Prophet", None, H), ("Higher-She-Says", "two_hand", "of the Invoker", _w("staff"), I), ("Priestess's Quiet Slippers", "feet", "of the Restorer", _a("cloth"), H)],
    "The Wind Under the Stair": [("Bow Strung With a Draft", "ranged", "of the Hunt", _w("bow"), A), ("Shoulders of the Shut Door", "shoulder", "of the Eagle", _a("mail"), Y), ("Cloak That Won't Hang Straight", "back", "of the Restorer", _a("cloth"), H), ("Boots That Never Touch the Step", "feet", "of the Tiger", _a("leather"), A)],
    "Step Nine Thousand and One": [("Capstone", "two_hand", "of the Champion", _w("mace_2h"), S), ("Breastplate, Square on the Corners", "chest", "of the Defender", _a("plate"), S), ("Mortar-Wet Gloves", "hands", "of the Restorer", _a("mail"), H), ("Mason's Plumb Line", "ranged", "of the Sorcerer", _w("wand"), I)],
    "What They Thought Was Up There": [("Crown of an Empty Seat", "head", "of the Prophet", _a("cloth"), H), ("Edge of All That Light", "main_hand", "of the Champion", _w("sword_1h"), S), ("Seven-Necked Mantle", "shoulder", "of the Invoker", _a("cloth"), I), ("Leggings of the Long Look Down", "legs", "of the Tiger", _a("leather"), A)],
    "The First One Over": [("Wrist-Grabber's Gauntlets", "hands", "of the Champion", _a("plate"), S), ("First Over's Broken Glaive", "two_hand", "of the Tiger", _w("polearm"), A), ("Grudge, Nearly Finished", "neck", "of the Defender", None, S), ("Hauberk With No Back to It", "chest", "of the Eagle", _a("mail"), Y)],
    "Ix'wani, Who Pairs the Sandals": [("The Only Matching Pair", "feet", "of the Prophet", _a("cloth"), H), ("Shoehorn of Black Bone", "main_hand", "of the Sorcerer", _w("dagger"), I), ("Shelf-Dust Cowl", "head", "of the Invoker", _a("cloth"), I), ("Sandal-Strap Bracers", "wrist", "of the Monkey", _a("leather"), A)],
    "Everybody Who Landed": [("Pauldrons of a Lot of Hands", "shoulder", "of the Defender", _a("plate"), S), ("Everybody's Elbow", "main_hand", "of the Champion", _w("mace_1h"), S), ("Kilt From the Bottom of the Heap", "legs", "of the Hunt", _a("mail"), A), ("Ring That Isn't Yours Either", "ring", "of the Prophet", None, H)],
    "High Priest Mal'kiri, Who Did the Pushing": [("Mal'kiri's Clean Gloves", "hands", "of the Sorcerer", _a("cloth"), I), ("Staff of a Long Way Down", "two_hand", "of the Prophet", _w("staff"), H), ("Leggings That Never Knelt", "legs", "of the Invoker", _a("cloth"), I), ("Edge-Walker's Belt", "waist", "of the Tiger", _a("leather"), A)],
    "Somebody Who's Still Falling": [("Cloak Still Going Up", "back", "of the Hunt", _a("cloth"), A), ("Helm With the Wind in It", "head", "of the Champion", _a("plate"), S), ("Breath He'd Been Holding", "off_hand", "of the Restorer", None, H), ("Knife Dropped on the Way", "main_hand", "of the Monkey", _w("dagger"), A)],
    "The Hand in Your Back": [("Mark Between the Shoulders", "back", "of the Sorcerer", _a("cloth"), I), ("Handprint Breastplate", "chest", "of the Champion", _a("plate"), S), ("Bow Drawn From Behind", "ranged", "of the Tiger", _w("bow"), A), ("Charm Against Being Next", "neck", "of the Restorer", None, H)],
    "The Last of Shadra's Daughters": [("Daughter's Silk Wraps", "wrist", "of the Sorcerer", _a("cloth"), I), ("Eighth Knife", "main_hand", "of the Tiger", _w("dagger"), A), ("Spinneret Wand", "ranged", "of the Restorer", _w("wand"), H), ("Web-Stiff Leggings", "legs", "of the Monkey", _a("leather"), A)],
    "The Slow Green": [("Girdle It Hadn't Finished", "waist", "of the Eagle", _a("mail"), Y), ("Etched Great-Axe", "two_hand", "of the Champion", _w("axe_2h"), S), ("Glow-Green Signet", "ring", "of the Sorcerer", None, I), ("Shield With a Hole Eaten in It", "off_hand", "of the Eagle", _w("shield"), X)],
}
LORE = {
    UNDER: "For three hundred years the priests threw people off the top of Jintha'Alor, because somebody had told them that she'd like it. Everybody thinks about the top. Nobody ever went to see where they'd landed. They've built it again, down here, step for step, the only way that was left.",
    "The First One Over": "He was a farmer, and he'd come up to ask for rain. He's had a very long time to go over it, and he's sure that he didn't slip.",
    "Ix'wani, Who Pairs the Sandals": "Your sandals come off on the way down. She goes around after them, and she finds the other one, and she puts them on the shelf together. She's got four thousand pairs. She thinks that you've come for yours.",
    "Everybody Who Landed": "They all came down in the one place. After a while it was difficult to say where one of them stopped.",
    "High Priest Mal'kiri, Who Did the Pushing": "He did it every new moon for forty years, and he always said something kind first. He turned around once, at the edge, and there was somebody behind him. He's never found out who. He's got a list.",
    "Somebody Who's Still Falling": "He went off nine hundred years ago, and he hasn't landed. He goes past, and then he goes past again. If he could only hit something, then it'd be over with.",
    "The Hand in Your Back": "It's what they all felt. It was only for a moment, and it was flat, and warm, and right between the shoulders. It wasn't a priest's.",
    STAIR: "It was a city once, and there were seven landings. Then the dead began to build. There are nine thousand steps now, and no two of them were cut by the same hand, and it goes up into the cloud. Nobody living has ever been to the top.",
    CUT: "There was a goddess in the hollow with eight legs, and she had daughters, and the trolls fed them. She's been gone for years now. Nobody's told the daughters, and nobody's fed them since.",
    ROCK: "A hill, with a crack in it that goes all the way down. The dwarves say that somebody threw a hammer. Something green came up through the crack about the time that the world changed, and it's been coming ever since, at about a foot a year.",
    "Toll-Keeper Mazj'in": "Everybody who goes up has got to leave something. It used to be a coin, and then it was a ring. He's got a room full of it, and he's never been any further up than the first landing himself.",
    "Old Gnasher": "The Vilebranch raised wolves to run down anybody who changed their mind. He's the last of the old line. He's on a very long chain, and he's got no teeth on the left side, and he was somebody's once.",
    "Vile Priestess Hexx": "She tells the dead that it's only a bit higher. She's told them that for so long that she's started telling it to herself. She believes that there's a face up there, and that it's turned away, and that it'll turn back.",
    "The Wind Under the Stair": "They needed the air to be still, so that the mortar would set. So they caught the wind that lives in this valley, and they shut it in under the fourth flight. It's why nothing in the Hinterlands can fly.",
    "Step Nine Thousand and One": "It's tonight's step. It isn't finished, and it's got everybody's hands on it.",
    "What They Thought Was Up There": "If enough people look at an empty chair for long enough, then something will come and sit in it. It's very bright, and it's got her face, or what they remember of it. It hasn't got the first idea who any of them are.",
    "The Last of Shadra's Daughters": "She's got a thread out to every tree in the hollow, and she's sitting in the middle of it with one foot on each. She's waiting for one of them to be her mother.",
    "The Slow Green": "It eats rock, and it isn't fussy. It's worked out that if it lies still, then things come and stand on it.",
}
TOWN = dict(
    map=TW, inn="hin_innkeeper", trainers={"hin_cook": ["cooking", "fishing"], "hin_herbs": ["herbalism", "alchemy"], "hin_smith": ["blacksmithing", "mining"], "hin_hide": ["leatherworking", "skinning"]},
    box=("mailbox_hin_innkeeper", (195, 129), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's half of a boat, stood on its end, and somebody's painted an eye on it."),
    vendors={
        "hin_innkeeper": ("Innkeeper Sassi", "troll", "female", 3, "down", 48, False, ["meal_saltback_roast", "drink_deepwell_cordial", "hunters_brace_platter", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "You came down the cliff path in those shoes? Sit down, you poor thing. There's fish, and there's more fish. I can bind your hearth here if you want it. You'll hear the drums at night, and they're only ours if they're on the beat."),
        "hin_shop": ("Rix'tar of the Two Boats", "troll", "male", 5, "left", 48, False, ["healing_potion_masterwork", "mana_potion_masterwork", "parchment", "vial_empty", "whetstone", "flux_weak", "coal"],
                     "I had one boat, and then the sea brought me another one, all tied up nice with nobody in it. So I've got a shop now. You want rope? I've got so much rope. I've got healing, too, and it isn't out of date by very much."),
    },
    people={
        "hin_smith": ("Smith Vol'taro", "troll", "male", 7, "right", "I beat fish hooks. Before that I beat axes, and before that I was up there on the third landing, beating chisels, and I didn't ask who they were for. I ask now. I ask everybody. What do you want it for?"),
        "hin_granny": ("Granny Nuhu", "troll", "female", 9, "left", "Sit down here by me, child, you're blocking the sun. You take that bowl, and you put your thumb in, and you push. Now you're doing beans. It's the best thing in the world for the knees, doing beans."),
        "hin_elder": ("Elder Torntusk", "troll", "male", 8, "down", "We're the ones who came down. There were nineteen of us, and we walked down off the third landing in the night with our boats on our heads. We've been here for four generations, and I've still got cousins up there. I hear them at night. They're off the beat."),
        "hin_mason": ("Wilfredo Quispe, Mason", "human", "male", 41, "right", "I'm from Cusco. My father was a mason, and his father too, and there's a wall in my street that nobody's put a knife blade into for five hundred years. So people say, 'Wilfredo, who's building that stair?' And I say that you've got to look at the joints."),
        "hin_herbs": ("Zuka the Leaf-Reader", "troll", "female", 6, "right", "The purple ones are for sleeping. The other purple ones are for not waking up. I've put a bit of string on one of the jars so that I'd remember, and I can't remember which one the string was for. You'd better let me smell it."),
        "hin_cook": ("Big Otha", "troll", "female", 4, "left", "Everybody wants to know what's in it. It's in the name! It's fish stew! And there's a turtle in it as well, but he was very old, and he'd had a good life, and he bit my sister."),
        "hin_hide": ("Marrok Two-Knots", "troll", "male", 3, "right", "You feel that? That's snapjaw hide. You can't get a needle through it. You've got to ask it, and you've got to soak it for a week, and then you've got to hit it with a rock, and after that it'll outlast your children."),
        "hin_boat": ("Captain Jerza", "goblin", "female", 5, "left", "There's no wind. There's been no wind in three years, not for forty miles! Do you know what a sailing boat is when there's no wind? It's a bath. I'm living in a bath. I row the thing. I'm a captain, and I've got arms like a gorilla."),
        "hin_drum": ("Jin'zaro, Who Keeps the Beat", "troll", "male", 1, "down", "I drum when the sun goes down, and I don't stop until I can't hear them. They've got a slow one, up there. It's in time with your heart, and then it's a little bit slower, and your heart goes along with it. So I give people another one."),
        "hin_guard": ("Mishta of the Cliff Path", "troll", "female", 2, "left", "You can go up, and you can go down. It's my job to look at everybody who does it. There's some who come down that path with stone dust on their hands, and they don't blink. I send those ones to the water, and I tell them to wash."),
        "hin_soup": ("Tanji, With the Pot", "troll", "female", 0, "right", "It's somebody's turn every day to take Granny Nuhu her soup, and it's been my turn since I was seven. I don't mind it. She always knows how I am. I've not told her, she just knows, and then she gives me a job to do."),
        "hin_rescue": ("Morag Sinclair", "human", "female", 38, "right", "Cairngorm Mountain Rescue. There were six of us out on a shout, in a white-out, and we got to where the lad was supposed to be, and it was sunny. We found him, mind. He was fine. He's married to a dwarf."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"hin_bothy", "hin_brewer", "hin_gate"}
ELSEWHERE = {
    "hin_bothy": ("hinterlands_west", (46, 146), ("Angus Rennie, Mountain Rescue", "human", "male", 54, "down", "The door's never locked. That's the rule with a bothy. You come in, you leave it as you found it, and you leave some firewood for the next one. There's soup on. If you're not lost, then you will be, so have some anyway.")),
    "hin_gate": ("hinterlands_west", (50, 53), ("Rhona Skybrace", "dwarf", "female", 4, "right", "Don't you look at them like that, they're ashamed enough as it is. That one there went to the top of the sky with my mother on her back. She walked down to the water this morning, and she tripped on a root, and she wouldn't let me see her face.")),
    "hin_brewer": ("hinterlands_west", (54, 149), ("Dougal Halfpint", "dwarf", "male", 6, "left", "I was going to the Peak with a cartload of the good stuff for a wedding. The gate was shut. So I sat down to wait for it, and I got a bit thirsty. That was three years ago. There's one barrel left, and I've promised it that I won't.")),
    "hin_elf": ("hinterlands_west", (174, 54), ("Ranger Elsabeth Dawnrise", "blood_elf", "female", 4, "right", "There were forty rangers at this lodge. There's a book in the hall with all of our names in it, and you signed out when you went, and you signed back in again. I'm the only one who's here. I keep the pen filled.")),
    "hin_spider": ("hinterlands_west", (122, 152), ("Dr. Nkechi Obi", "human", "female", 29, "down", "Stop! Stand perfectly still. Now look down. You see that thread by your left boot? If you'd touched it, she'd have known how heavy you are, and whether you'd had lunch. Isn't she *wonderful*? I've got a grant for this. I had a grant for this.")),
    "hin_dream": ("hinterlands_east", (102, 48), ("Keeper Ysonde", "night_elf", "female", 10, "up", "Whisper, if you would. There's a door here, in between those two trees. On this side of it it's an afternoon. On the other side everybody's asleep, and they've been having a very bad time of it, and now and then one of them gets up and walks.")),
    "hin_look": ("hinterlands_east", (156, 64), ("Scout Juma Redtusk", "orc", "male", 12, "right", "I'm to count every sail that I see and send it to Grom'gol. That's the order. I've got a good spot, and I've got a good eye, and there's no wind. I've counted none. I've sent them none eleven hundred times. I've started to draw them a little picture with it.")),
    "hin_altar": ("hinterlands_east", (48, 125), ("Zalani, Who Left the Altar", "troll", "female", 5, "left", "I was going to be a priestess. I'd learned all of the words. Then one night I was sweeping up there, and I thought, 'Who are we saying them to?' It's a terrible thing to think when you've got a broom in your hand. I'd come down by the morning.")),
    "hin_stone": ("orgrimmar", (53, 73), ("Zun'jari the Net-Mender", "troll", "male", 4, "down", "My mother stayed. We took the boat, and she stood there on the landing, and she waved. She said that she'd something to finish. I've mended nets in this city for forty years, and I've never found out what it was.")),
}
FACTIONS = {"hin_look": "orgrimmar", "hin_stone": "orgrimmar"}
DEFAULT_FACTION = "the_revantusk"
CACHES = {WEST: (4, 49), EAST: (4, 50)}
FOUND = {
    "glade": ["Somebody's built a very small stair here, out of pebbles. It's got four steps, and there's a snail on the top of it.", "There's a ring of flat grass, and there's one enormous feather standing up in the middle of it.", "It's out of the way of everything here. Somebody's hung a kettle on a branch, and they've left a note that says 'help yourself'."],
    "behind": ["It's in under the stone, wrapped up in a bit of tartan.", "It's down behind the rock, about as far as a troll's arm would go."],
    "island": ["You've got to get your feet wet. There's a flat rock, and there's a circle of beans on it, all laid out in order of size.", "There's a boat here, no bigger than your hand, and it's got a sail on it, and the sail's hanging straight down."],
}
from tools.hinterlands_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
