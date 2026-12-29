"""
Stenhald (60), the Kharad's capital, where Thunvald's three roads meet (docs/thunvald_plan.md, docs/stenhald_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_stenhald.py and handbuilt_home_stenhald_deeps.py, the fights are combat/encounters/stenhald.py and the quests are tools/stenhald_quests.py.

THE STORY. There's a window in the floor in front of the High Seat, and whoever's got the Seat looks down through it every morning and says "I see it." At midwinter the Queen had a rug put down.
"""
from tools import handbuilt_home_stenhald as TW

KEY, PREFIX = "stenhald", "stn"
LAND = "Stenhald"
FEAST, CHIMNEY, BOARDS = "The Long Feast", "The Chimney Stair", "Under the Boards"
PARENT, DEEPS = LAND, "handbuilt_home_stenhald_deeps"
OPEN = {LAND: "handbuilt_home_stenhald"}
ZONE_LEVELS = {LAND: [60, 60], FEAST: [60, 60], CHIMNEY: [60, 60], BOARDS: [60, 60]}
QUEST_MAPS = {"haugland": ("tools.handbuilt_home_haugland", "START", None)}
REWARD_START = 61
LIFT, QUEST_LIFT = 16, 13            # rares and bosses 76, quests 74 and 75


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Stack-Spider": _m("beast_fast", "th_stack_spider", "beast", "nature", ["Out From Between Two Logs", "Ties Your Boots", "As Big as a Cow"]),
    "Log That Got Up": _m("elemental_bruiser", "th_log_loose", "warrior", "nature", ["Rolls at You", "Splinters", "With the Grain"]),
    "Icicle That Let Go": _m("elemental_bruiser", "th_eaves_drip", "warrior", "frost", ["Point First", "Wants to Know Who Pushed It", "Drips on You"]),
    "Snow Moth": _m("beast_fast", "th_snow_moth", "beast", "frost", ["In Your Hat", "Dust Off Its Wings", "After the Shine"]),
    "Midden Gull": _m("beast_fast", "th_midden_gull", "beast", "physical", ["Has Your Chips", "Screams in Your Ear", "Steps on Your Hand"]),
    "Knot of Midden Rats": _m("beast_large", "th_midden_rat", "beast", "nature", ["All Pull at Once", "Nine Opinions", "Bites, and Bites, and Bites"]),
    "Walking Cinder": _m("elemental_caster", "th_walking_cinder", "caster", "fire", ["Still Going", "Spits", "Yesterday's Fire"]),
    "Clinker Boar": _m("beast_large", "th_clinker_boar", "beast", "physical", ["Like a Chandelier", "Can't Turn", "Scratches Itself on You"]),
    "The Log That Wouldn't Burn": _m("elemental_bruiser", "th_rare_yule_log", "rare", "fire", ["Nine Days in the Fire", "Warm All Through", "Puts Out a Leaf", "Forty of Us, and We All Sang"], mult=2.0),
    "Grandfather Icicle": _m("elemental_bruiser", "th_rare_icicle", "rare", "frost", ["Been Up There Since the Roof", "A Very Long Arm", "Nobody Heard Him Go", "Comes Down"], mult=2.0),
    "The Gull With the Queen's Spoon": _m("beast_fast", "th_rare_spoon_gull", "rare", "physical", ["Looks You in the Eye", "On Guard", "Calls the Others", "Doesn't Let Go of It"], mult=1.9),
    # ---------------------------------------------------------------- the Long Feast
    "Guest Who's Had Enough": _m("humanoid_warrior", "th_feast_guest", "warrior", "physical", ["Not Another Bite", "Bangs the Table", "Pushes His Chair Back"], FEAST),
    "Cup-Bearer": _m("humanoid_warrior", "th_cup_bearer", "warrior", "physical", ["Fills You Up", "Swings the Barrel", "Didn't Ask if You Wanted It"], FEAST),
    "Feast-Hound": _m("beast_fast", "th_feast_hound", "beast", "physical", ["From Under the Table", "Was That Yours?", "Four Hundred Years of Scraps"], FEAST),
    "Candle at the Table": _m("elemental_caster", "th_table_candle", "caster", "fire", ["Burned Down to Here", "Hot Wax", "Leans Over to Look at You"], FEAST),
    "Thora, Who Turns the Spit": _m("humanoid_warrior", "th_boss_spitboy", "boss", "fire", ["With the Ladle", "Out of My Kitchen", "Once More Round"], FEAST, 2.6),
    "The Boar, Third Helping": _m("beast_large", "th_boss_boar", "boss", "fire", ["Off the Dish", "Hot Fat", "Goes Through You"], FEAST, 2.7),
    "Ketil and Kol, Who Haven't Let Go": _m("humanoid_warrior", "th_boss_armwrestle", "boss", "physical", ["With the Other Hand", "Nearly Had Him There", "Uses You as a Table"], FEAST, 2.7),
    "The Skald With One More Verse": _m("humanoid_caster", "th_boss_toast", "boss", "arcane", ["Where Was I", "The Long Note", "Everybody Now"], FEAST, 2.7),
    "King Eystein, Who Said He'd Carve": _m("humanoid_warrior", "th_boss_eystein", "boss", "physical", ["We'll Eat First", "The Good Knife", "Sit Down"], FEAST, 2.9),
    "The Boar, the Next Morning": _m("beast_large", "th_boss_boar_morning", "boss", "nature", ["Gets Up Again", "Remembers", "Eight Hundred and Twelve Years of It"], FEAST, 2.8),
    # ---------------------------------------------------------------- the caves
    "Soot Swift": _m("beast_fast", "th_soot_swift", "beast", "shadow", ["Like a Sack of Knives", "Straight Down the Stair", "In Your Eyes"], CHIMNEY),
    "What Lives on the Smoke": _m("elemental_caster", "th_boss_smoke", "boss", "shadow", ["Breathes In", "Turns Round", "Says Hello Back"], CHIMNEY, 2.4),
    "Under-Board Rat": _m("beast_fast", "rat_plague_2", "beast", "nature", ["Behind You", "Has Your Thimble", "Gnaws"], BOARDS),
    "What Takes the Spoons": _m("beast_large", "th_boss_spoons", "boss", "physical", ["Counts Them", "Forks", "Would Like Your Buttons"], BOARDS, 2.4),
}
HEAVY = {"Thora, Who Turns the Spit": "The Handle Comes Round", "The Boar, Third Helping": "Hasn't Finished", "Ketil and Kol, Who Haven't Let Go": "The Table Goes", "The Skald With One More Verse": "And They All Fell Down", "King Eystein, Who Said He'd Carve": "Carves", "The Boar, the Next Morning": "Every Night, and Every Morning",
         "What Lives on the Smoke": "All the Way Up the Stair", "What Takes the Spoons": "The Whole Drawer"}
HEROIC_ONLY = ("The Boar, the Next Morning",)
TABLES = {
    LAND: {"open_zone": {"Stack-Spider": 2, "Snow Moth": 3, "Icicle That Let Go": 2}, "subzones": {
        "The Long Fire": None, "The High Seat": None, "The Seaward Bench": None, "The Barley Bench": None, "The Elder Bench": None, "The Weapon Wall": None, "The Small Table": None, "The Sledge Yard": None,
        "The Woodpile": {"Stack-Spider": 5, "Log That Got Up": 5, "The Log That Wouldn't Burn": 0}, "The Roof-Slide": {"Icicle That Let Go": 5, "Snow Moth": 4, "Grandfather Icicle": 0}, "The Midden": {"Midden Gull": 5, "Knot of Midden Rats": 5, "The Gull With the Queen's Spoon": 0}, "The Ash Heap": {"Walking Cinder": 5, "Clinker Boar": 5}}},
}
_N = {"herb_dreamfoil": 2, "herb_mountain_silversage": 2, "herb_icecap": 5, "ore_thorium": 5}
NODES = {"stenhald": {"slots": 26, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Log That Wouldn't Burn": [("Yule-Bark Breastplate", "chest", "of the Champion", _a("plate"), S), ("Ring of the Gold Seam", "ring", "of the Invoker", None, I), ("Splitting Maul, Warm to the Touch", "two_hand", "of the Champion", _w("mace_2h"), S), ("Cloak That Smells of Birch Smoke", "back", "of the Restorer", _a("cloth"), H)],
    "Grandfather Icicle": [("Northwest Corner Greaves", "feet", "of the Defender", _a("plate"), S), ("Meltwater Pendant", "neck", "of the Prophet", None, H), ("Eaves-Shadow Hood", "head", "of the Monkey", _a("leather"), A), ("Long Cold Point", "main_hand", "of the Tiger", _w("dagger"), A)],
    "The Gull With the Queen's Spoon": [("Mainsail Feather Mantle", "shoulder", "of the Hunt", _a("mail"), Y), ("Gull-Grip Crossbow", "ranged", "of the Tiger", _w("crossbow"), A), ("Eggshell Bracers", "wrist", "of the Restorer", _a("cloth"), H), ("Band for a Very Small Finger", "ring", "of the Eagle", None, X)],
    "Thora, Who Turns the Spit": [("Thora's Second-Best Ladle", "main_hand", "of the Champion", _w("mace_1h"), S), ("Fire-Side Apron", "chest", "of the Hunt", _a("mail"), Y), ("Basting-Stained Sleeves", "wrist", "of the Sorcerer", _a("cloth"), I), ("Handle Worn to Her Hand", "off_hand", "of the Prophet", None, H)],
    "The Boar, Third Helping": [("Crackling Shoulderguards", "shoulder", "of the Champion", _a("plate"), S), ("Tusk on a String", "neck", "of the Tiger", None, A), ("Boar-Bristle Leggings", "legs", "of the Monkey", _a("leather"), A), ("Apple From Its Mouth", "off_hand", "of the Restorer", None, H)],
    "Ketil and Kol, Who Haven't Let Go": [("Ketil's Good Arm", "hands", "of the Champion", _a("plate"), S), ("Kol's Good Arm", "hands", "of the Hunt", _a("mail"), Y), ("Elbow-Worn Table Leg", "two_hand", "of the Hunt", _w("staff"), A), ("Ring That Neither of Them Won", "ring", "of the Tiger", None, A)],
    "The Skald With One More Verse": [("Harp-Gut Longbow", "ranged", "of the Hunt", _w("bow"), A), ("Robe of the Unfinished Line", "chest", "of the Invoker", _a("cloth"), I), ("Slippers for a Long Evening", "feet", "of the Prophet", _a("cloth"), H), ("Wand That's Lost Its Place", "ranged", "of the Sorcerer", _w("wand"), I)],
    "King Eystein, Who Said He'd Carve": [("Eystein's Carving Knife", "main_hand", "of the Champion", _w("sword_1h"), S), ("Crown That He Wouldn't Take Off for Dinner", "head", "of the Eagle", _a("plate"), X), ("Napkin of State", "waist", "of the Invoker", _a("cloth"), I), ("Shield From the Back of His Chair", "off_hand", "of the Defender", _w("shield"), S)],
    "The Boar, the Next Morning": [("Hide That's Healed Four Hundred Times", "back", "of the Defender", _a("cloth"), S), ("Second-Morning Treads", "feet", "of the Monkey", _a("leather"), A), ("Staff Cut From the Spit", "two_hand", "of the Prophet", _w("staff"), H), ("Wishbone Pendant", "neck", "of the Sorcerer", None, I)],
    "What Lives on the Smoke": [("Flue-Black Cowl", "head", "of the Sorcerer", _a("cloth"), I), ("Long Brush From the Second Landing", "two_hand", "of the Hunt", _w("polearm"), A), ("Belt With Soot in the Holes", "waist", "of the Hunt", _a("mail"), Y), ("Breath, Kept in a Ring", "ring", "of the Restorer", None, H)],
    "What Takes the Spoons": [("Gauntlets of Mixed Cutlery", "hands", "of the Champion", _a("plate"), S), ("Fork, the Large One", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Button-Sewn Jerkin", "chest", "of the Tiger", _a("leather"), A), ("Somebody's Wedding Ring, Unclaimed", "ring", "of the Prophet", None, H)],
}
LORE = {
    FEAST: "They came home from fastening the chain, and there was a dinner. It was eight hundred and twelve years ago. The king was going to sit down and carve, and somebody asked him something, and he said, 'We'll eat first.' He hasn't carved. It isn't over until he's carved, and you can't get up from the king's table until it's over.",
    CHIMNEY: "It's for the sweep. It goes up inside the wall for two landings, and then you come out in among the rafters, and you've got a mile of fire underneath you. It's been dusty up there since midwinter. The smoke's stopped going out.",
    BOARDS: "You've dropped something, at some time or other, and you've heard it roll, and it's gone down between the boards. Everybody's done it, and it's all still down there. Somebody's been sorting it.",
    "Thora, Who Turns the Spit": "She was told that nobody gets up until the boar's done. She's turned that handle since the first night, and every time that she thinks it's done it's kicked. She was going to be married in the spring. She's kept the dress on a nail by the fire, and it's gone the color of toast.",
    "The Boar, Third Helping": "They had it on the first night, and there was nothing left of it but the bones, and in the morning it was standing in the yard. They thought that it was the best thing that had ever happened. They had it again. They'd been doing that for nine years before anybody said, 'You know, if it works on a *boar*...'",
    "Ketil and Kol, Who Haven't Let Go": "They were each of them the strongest man in the world, and there was some doubt about it. They sat down to settle it before the soup. They've not moved so much as an inch. Neither of them's looked away, and it's been eight hundred years, and they've got to be very fond of each other.",
    "The Skald With One More Verse": "He was asked to say a few words about the chain. He'd got as far as the part where they fasten it, and he looked up to see if the king was enjoying himself, and he saw the king's face. He's been putting in verses ever since. He doesn't want to be the one who gets to the end.",
    "King Eystein, Who Said He'd Carve": "It was all his idea. He was the cleverest king that they ever had, and he was the kindest, he couldn't stand to see a child go hungry. He went up to see it done, and he was the first man who ever stood that close. Somebody put a cup down in front of him that night, with three words scratched in the bottom of it. He knew the answer. That's what's the matter with him.",
    "The Boar, the Next Morning": "Nobody's ever stayed to watch it get up. It's bones, and then it isn't. It stands there with the light coming through it, and it looks round at the plates. It's had eight hundred and twelve years to think about it, and it's thought about it every morning, and you're the first person who's been in the room.",
    "What Lives on the Smoke": "The hall breathes out, in the mornings. It always has. There's something in the chimney that lived on that, and it never did any harm, and one day there wasn't any. It held its breath, to see if it had missed it. It's been holding it since midwinter.",
    "What Takes the Spoons": "It doesn't eat them. It doesn't sell them. It likes them to be all the same way round. It's got nine hundred and four, and it's got them in order, and there's a gap in the second row, and it thinks about that gap a good deal.",
}
TOWN = dict(
    map=TW, inn="stn_innkeeper", trainers={"stn_armsman": ["blacksmithing", "mining"], "stn_mapper": ["enchanting"], "stn_seer": ["alchemy", "herbalism"]},
    box=("mailbox_stn_innkeeper", (88, 196), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. It's about the size of a shed, and somebody's put a smaller one next to it, on a box, with a step."),
    vendors={
        "stn_innkeeper": ("Borghild Soup-Stone", "kharad", "female", 26, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You'll want feeding. Don't tell me that you've eaten, I can see from here that you haven't. That's the soup, it's always on, and that's the bread, and you can have the bed over the oven if you don't mind the cat. She doesn't belong to anybody. She'll be about the size of your horse."),
        "stn_shop": ("Ingolf Three-Roads", "kharad", "male", 42, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "It all comes through here. That's salt off the sea road, and that's barley off the farm road, and that's a wreath off the old one, I don't know who sent it. I've got a shelf down at your end. It's what we'd call the thimble shelf. There isn't anything on it that you couldn't lift."),
        "stn_smith": ("Ulf Two-Hammers", "kharad", "male", 23, "right", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I do the hinges, and I do the kettles, and I do the North Door. Well, I've got the *order* for the North Door. It's forty feet of iron, and it's not been moved since I was a lad, and I go round there every so often with a can of oil and I look at it. Give me that. I'll do it while I'm thinking."),
    },
    people={
        "stn_queen": ("Queen Hallgerd", "kharad", "female", 41, "down", "You needn't bow, you'd only bump your head on the step. I like to see who's come in. I used to be able to tell you the name of everybody in this hall, and what they'd had for their breakfast. Go on, warm your hands. It's what it's there for."),
        "stn_steward": ("Torfinn the Steward", "kharad", "male", 36, "down", "Good morning, and welcome, and it's all going very well. The Queen's very well, and the hall's very well, and there's nothing out of the ordinary at all. Is there anything that you'd like to see? There's a gong."),
        "stn_fire": ("Dagny Fire-Walker", "kharad", "female", 28, "left", "Walk and talk, I can't stop. It's four times a day, there and back, and I've a bad hip on the turns. You talk to it as you go along. You don't have to say much. You just say 'There you are,' and you put another one on."),
        "stn_banker": ("Fizz Underledger", "goblin", "male", 3, "down", "Deposits on the left, withdrawals on the right, and mind the tablecloth. I've been in business for two years, and I've never been robbed. You know why? They can't fit their *hands* in."),
        "stn_auction": ("Ragna Loud-Voice", "kharad", "female", 38, "left", "WHO'LL GIVE ME FORTY? I'm sorry, love, I didn't see you, I'd have said it quieter. It's an auction. You put your thing up here where they can see it, and I shout, and somebody buys it. I've got a stool for you to stand on, and I've got a feather for your ears."),
        "stn_armsman": ("Thorgerd of the Weapon Wall", "kharad", "female", 11, "right", "Every one of these has got a name, and I've got to know them all. That's Last Word, and that's Mind Your Fingers, and that little one's Diplomacy. You're standing up straight, and that's good. You can always tell a lot by whether they stand up straight, when they've got to look up."),
        "stn_mapper": ("Wilhelmina Strake", "human", "female", 8, "left", "Would you mind holding the other end of this? Thank you. It's a tape measure. It's sixty feet, it's the longest that they make, and it goes about as far as his shoe. I've been at it for two years. I've got a very good map of the shoe."),
        "stn_seer": ("Groa Door-Watcher", "kharad", "female", 24, "right", "I sit by the door, and I watch who comes in. That's most of being a seer, there's nothing to it. People tell you everything by how they wipe their feet. You looked up at the roof, and then you looked behind you to see if the way out was still there. That's very sensible."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"stn_wood", "stn_slide", "stn_midden", "stn_ash", "stn_yard"}
ELSEWHERE = {
    "stn_wood": ("stenhald", TW.NPCS["wood"], ("Stig Stacker", "kharad", "male", 4, "up", "Don't touch that one, it's holding up all of the others. You'd be surprised how many people want to touch it. It's bark side up, always, and you leave a gap that a mouse could run through, but not a mouse with a cat after it. My dad told me that.")),
    "stn_slide": ("stenhald", TW.NPCS["slide"], ("Runa Eaves-Warden", "kharad", "female", 43, "up", "Shh! (She's got her head on one side. She's got one boot off, and her bare foot flat on the snow.) That's nothing, that's only settling. You can walk past now. I'd walk past quite *fast*.")),
    "stn_midden": ("stenhald", TW.NPCS["midden"], ("Halla Midden-Picker", "kharad", "female", 20, "left", "I had a queen's cradle out of here once. I had half a longship. People throw away the most beautiful things, and they do it so *fast*, they never look at them. You're not throwing that hat away, are you? I'm only asking.")),
    "stn_ash": ("stenhald", TW.NPCS["ash"], ("Kol Ash-Carter", "kharad", "male", 44, "left", "You'll want to stand on the other side of me. No, it's the wind. There. Now it's all going on somebody else. I've got a very good job, I'm warm, and nobody bothers me. There's nobody who's ever come out here to ask me how the ash is.")),
    "stn_yard": ("stenhald", TW.NPCS["yard"], ("Frode Sledge-Master", "kharad", "male", 35, "down", "Mind your backs! That's the salt come up from Vidmark way, it's two days late, and there's a sheep asleep on it. You want to get in out of the cold. It's straight on. You can't miss it, it's the only one that there is.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["There's a gap in the middle of the stack, and somebody's got a chair in there, and a lamp, and half of a pie. There's a sign on the chair, and it says 'STIG'S BREAK.'", "It's a snowman. He's sixty feet tall. He's got a real hat on."],
    "behind": ["You go round behind the woodpile. It's out of the wind, and somebody's drawn a face on the end of every log.", "There's a gap between the wall and the drift, and it's warm in there. There are eleven cats."],
    "island": ["It's flat on the top, and you can see right along the roof from here. There's a whole row of people sitting up on the ridge with their backs against the chimney, having their lunch.", "You're on top of the stack. There's a very small flag. You're not the first."],
}
from tools.stenhald_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
