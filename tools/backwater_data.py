"""
The Backwater (18-21) and the Headwaters (20-24), in the hills behind Silverpine and Hillsbrad, with the town of Millward, the First Cup and two caves. Read by tools/levelling_zone.py; the maps
are tools/handbuilt_home_backwater.py, handbuilt_home_headwaters.py and handbuilt_home_backwater_deeps.py, the fights are combat/encounters/backwater.py, the quests are
tools/backwater_quests.py, and the plan is docs/backwater_brief.md.

THE STORY. A river turned round. It comes up out of the sea and it goes up the hill, and it's been doing it for a year, and people have got used to it, because people do. The ferryman rows home
now, and he used to drift. The harbor's dry, and there's a ship on the mountain. Everybody's got an idea about it: a curse, a goblin, the end of the world. It's only that there was a spring at
the top who gave that water out, for nine thousand years, and all that anybody ever did for her was that once a year they'd carry a cup of it back up and say thank you. Then somebody put in a
pump, so that they wouldn't have to walk so far. Nobody meant anything by it. She'd like it back now.
"""
from tools import handbuilt_home_backwater as TW

KEY, PREFIX = "backwater", "bkw"
VALLEY, HEAD = "The Backwater", "The Headwaters"
CUP, PUMP, MOUTH = "The First Spring", "The Pump House", "The Old Mouth"
PARENT, DEEPS = HEAD, "handbuilt_home_backwater_deeps"
PARENTS = {MOUTH: VALLEY}
OPEN = {VALLEY: "handbuilt_home_backwater", HEAD: "handbuilt_home_headwaters"}
ZONE_LEVELS = {VALLEY: [18, 21], HEAD: [20, 24], CUP: [22, 24], PUMP: [21, 23], MOUTH: [18, 20]}
QUEST_MAPS = {}
REWARD_START = 83


def _m(template, lo, hi, sprite, shape, school, names, where=VALLEY, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Backwater
    "Homesick Crab": _m("beast_large", 18, 20, "crab_giant_2", "beast", "physical", ["Pinches", "Sideways", "Hides Under Your Boot"]),
    "Uphill Eel": _m("beast_fast", 18, 20, "eel_electric_1", "beast", "nature", ["Slippery Bite", "Goes Up Your Sleeve", "Small Shock"]),
    "Barrel Rustler": _m("humanoid_rogue", 18, 20, "bandit_human_2", "warrior", "physical", ["Boathook", "Finders Keepers", "Stave to the Knee"]),
    "Mudflat Murloc": _m("humanoid_warrior", 19, 21, "murloc_2", "warrior", "physical", ["Mud in Your Eye", "Bent Spear", "Gurgles at You"]),
    "Salted Scarecrow": _m("elemental_bruiser", 19, 21, "scarecrow_golem", "bruiser", "nature", ["Crusty Swing", "Straw in Your Mouth", "Flaps Its Arms"]),
    "Cider-Drunk Boar": _m("beast_large", 18, 20, "boar_3", "beast", "physical", ["Misses, Then Doesn't", "Leans on You Heavily", "Hiccup"]),
    "The Gull That Owns the Bridge": _m("beast_fast", 20, 20, "cs_stormcrest_gull", "rare", "physical", ["Takes Your Lunch", "Screams About It", "Peck in the Hat", "Stands on the Rail"], mult=1.7),
    "Old Rowan, Still Rowing": _m("humanoid_warrior", 21, 21, "drowned_sailor_2", "rare", "shadow", ["Oar", "Nearly There Now", "Cold Hands", "Splashes You on Purpose"], mult=1.7),
    # ---------------------------------------------------------------- the Headwaters
    "Wayward Wave": _m("elemental_caster", 20, 22, "elemental_water", "caster", "frost", ["Slap", "Wrong Way Up", "Down Your Collar"], HEAD),
    "Crag Ram": _m("beast_large", 20, 22, "ram", "beast", "physical", ["Head Down", "Downhill Run", "Chews Your Strap"], HEAD),
    "Haulage Toll-Man": _m("humanoid_rogue", 20, 22, "goblin_sapper_1", "warrior", "fire", ["Itemized", "Late Fee", "Small Explosion"], HEAD),
    "Haulage Ganger": _m("humanoid_warrior", 21, 23, "goblin_overseer", "warrior", "physical", ["Whip Crack", "Lift With Your Knees", "Docks Your Pay"], HEAD),
    "Bank-Side Stone": _m("elemental_bruiser", 21, 23, "cs_moss_golem", "bruiser", "nature", ["Mossy Fist", "Hasn't Moved in Years", "Falls on You"], HEAD),
    "Deckhand Who Stayed On": _m("humanoid_warrior", 21, 23, "drowned_sailor_3", "warrior", "shadow", ["Rusty Hook", "All Hands", "Swabs You"], HEAD),
    "The Ram at the Top": _m("beast_large", 23, 23, "er_wreck_ram", "rare", "physical", ["Looks Down on You", "Off the Edge", "Won't Share the Path", "Stamps Twice"], HEAD, 1.7),
    "Ganger Brakk, Paid by the Ton": _m("humanoid_warrior", 23, 23, "goblin_sapper_2", "rare", "fire", ["Overtime", "Puts His Back Into It", "Cuts the Rope", "Mind Your Heads"], HEAD, 1.7),
    # ---------------------------------------------------------------- the First Cup
    "Hill Herring": _m("beast_fast", 22, 23, "sun_glassfin_shoal", "beast", "frost", ["Forty Small Bites", "All Turn at Once", "Flash of Silver"], CUP),
    "Homeward Drop": _m("elemental_caster", 22, 23, "cs_water_wisp", "caster", "frost", ["Plop", "Runs Up Your Leg", "Joins Another One"], CUP),
    "Salvage Hand": _m("humanoid_rogue", 22, 23, "cv_tunnel_goblin", "warrior", "physical", ["Prybar", "Was That Yours?", "Bag Over the Head"], CUP),
    "Wall-Climbing Crayfish": _m("beast_large", 22, 24, "cs_pool_crayfish", "bruiser", "physical", ["Big Claw", "Little Claw", "Drops In"], CUP),
    "Captain's Man": _m("humanoid_warrior", 23, 24, "drowned_sailor_1", "warrior", "shadow", ["Cutlass Drill", "Aye Aye", "Goes Down With You"], CUP),
    "Font Maiden": _m("humanoid_caster", 23, 24, "dm_noble_lady", "caster", "frost", ["Pours", "Cold Marble Hand", "Steps Off the Wall"], CUP),
    "Mags Rustbucket, in the Big Suit": _m("humanoid_warrior", 22, 22, "abyss_the_hollow_diver", "boss", "physical", ["Lead Boot", "Diver's Knife", "Knocks on the Glass"], CUP, 2.4),
    "The Shoal, All Together": _m("beast_large", 23, 23, "sun_glassfin_shoal", "boss", "frost", ["Silver Side", "Ten Thousand Tails", "Swims Through You"], CUP, 2.5),
    "Captain Oakes, Still Going Down": _m("humanoid_warrior", 23, 23, "sea_rare_captain_abernathy_cole", "boss", "shadow", ["Captain's Cutlass", "Salute", "Steady as She Goes"], CUP, 2.5),
    "Old Mother Tarn, Who Wants It Back": _m("humanoid_caster", 24, 24, "um_mother_undertow", "boss", "frost", ["Cold Slap", "Wrings Out Her Hair", "Looks at the Cup"], CUP, 2.7),
    "The First Drop": _m("elemental_bruiser", 24, 24, "md_moonwater", "boss", "frost", ["Nine Thousand Years Old", "Very Cold Shoulder", "Splash"], CUP, 2.6),
    # ---------------------------------------------------------------- the caves
    "Pump Fitter": _m("humanoid_rogue", 21, 22, "goblin_sapper_2", "warrior", "fire", ["Wrench", "Blowlamp", "That's Not My Department"], PUMP),
    "Grit in the Works": _m("elemental_bruiser", 21, 23, "golem_stone_1", "bruiser", "physical", ["Grinds", "Jams Your Knee", "Rattles About"], PUMP),
    "The Convenience": _m("humanoid_warrior", 23, 23, "md_boss_tide_engine", "boss", "physical", ["Clunk", "And Clunk Again", "Steam Out of the Side"], PUMP, 2.5),
    "Paying Tenant": _m("beast_large", 18, 19, "wt_reef_crab", "beast", "physical", ["Nips Your Ankle", "Sub-Lets", "Shuts the Door"], MOUTH),
    "Pool Shrimp": _m("beast_fast", 18, 19, "md_pale_crayfish", "beast", "nature", ["Tail Flick", "Whiskers", "Backwards, Quickly"], MOUTH),
    "The Landlord of the Low Tide": _m("beast_large", 20, 20, "dh_old_barnacle", "boss", "physical", ["Rent Day", "Notice to Quit", "Knocks With the Big Claw"], MOUTH, 2.4),
}
HEAVY = {"Mags Rustbucket, in the Big Suit": "Falls Over on You", "The Shoal, All Together": "All of Them", "Captain Oakes, Still Going Down": "Runs You Through", "Old Mother Tarn, Who Wants It Back": "Pulls You Under", "The First Drop": "Lands on You",
         "The Convenience": "Both Pistons", "The Landlord of the Low Tide": "Puts You Out in the Street"}
HEROIC_ONLY = ("The First Drop",)
TABLES = {
    VALLEY: {"open_zone": {"Homesick Crab": 4, "Uphill Eel": 3, "Barrel Rustler": 3}, "subzones": {
        "Millward": None, "The Wrong Bank": {"Homesick Crab": 5, "Uphill Eel": 4}, "The Up-Falls": {"Barrel Rustler": 6, "Uphill Eel": 3}, "Cider Neck": {"Cider-Drunk Boar": 7, "Homesick Crab": 2, "The Gull That Owns the Bridge": 0},
        "The Salt Meadow": {"Salted Scarecrow": 6, "Homesick Crab": 3}, "Low Harbor": {"Mudflat Murloc": 6, "Homesick Crab": 3}, "The Dry Strand": {"Mudflat Murloc": 5, "Homesick Crab": 4, "Old Rowan, Still Rowing": 0}, "The Head of the Road": {"Barrel Rustler": 6, "Uphill Eel": 2}}},
    HEAD: {"open_zone": {"Crag Ram": 4, "Wayward Wave": 4, "Bank-Side Stone": 2}, "subzones": {
        "The Fork": {"Wayward Wave": 5, "Crag Ram": 3}, "Cold Spring": {"Wayward Wave": 5, "Bank-Side Stone": 4}, "Lamb's Spring": {"Crag Ram": 6, "Wayward Wave": 3, "The Ram at the Top": 0}, "Old Pump Hill": {"Haulage Ganger": 5, "Haulage Toll-Man": 4, "Ganger Brakk, Paid by the Ton": 0},
        "Tarn's Head": {"Wayward Wave": 5, "Bank-Side Stone": 4}, "Bridie's Spring": {"Crag Ram": 4, "Bank-Side Stone": 4}, "The Ship": {"Deckhand Who Stayed On": 7, "Wayward Wave": 2}, "The Gap": {"Haulage Toll-Man": 6, "Crag Ram": 3}, "Sheepfold": {"Crag Ram": 7}}},
}
_N = {"ore_tin": 4, "ore_silver": 1, "ore_iron": 2, "herb_mageroyal": 3, "herb_briarthorn": 3, "herb_bruiseweed": 3, "wood_ashwood": 2}
_FISH = {"slots": 8, "active_percent": 0.6, "table": {"fish_loch_frenzy": 3, "fish_sagefish": 4}}
NODES = {"backwater": {"slots": 22, "active_percent": 0.45, "table": _N, "fishing": _FISH}, "headwaters": {"slots": 24, "active_percent": 0.45, "table": {**_N, "ore_iron": 4, "herb_wild_steelbloom": 3, "herb_kingsblood": 2}, "fishing": _FISH}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Gull That Owns the Bridge": [("Toll in Fish", "neck", "of the Monkey", None, A), ("Gull-Feather Drape", "back", "of the Invoker", _a("cloth"), I), ("Somebody's Lunch Pail", "off_hand", "of the Restorer", None, H), ("Rail-Perch Boots", "feet", "of the Tiger", _a("leather"), A)],
    "Old Rowan, Still Rowing": [("Rowan's Better Oar", "two_hand", "of the Champion", _w("polearm"), S), ("Rowlock Ring", "ring", "of the Prophet", None, H), ("Blistered Gloves", "hands", "of the Hunt", _a("mail"), A), ("Wet Coat, Never Dried", "chest", "of the Sorcerer", _a("cloth"), I)],
    "The Ram at the Top": [("Summit Horn Helm", "head", "of the Defender", _a("plate"), S), ("Fleece With Frost in It", "back", "of the Prophet", _a("cloth"), H), ("Bell-Wether's Collar", "neck", "of the Champion", None, S), ("Cliff-Edge Treads", "feet", "of the Monkey", _a("leather"), A)],
    "Ganger Brakk, Paid by the Ton": [("Brakk's Piece-Work Hammer", "main_hand", "of the Champion", _w("mace_1h"), S), ("Hauler's Harness", "chest", "of the Hunt", _a("mail"), A), ("Rope-Burned Cuffs", "wrist", "of the Tiger", _a("leather"), A), ("Tonnage Ledger", "off_hand", "of the Invoker", _w("tome"), I)],
    "Mags Rustbucket, in the Big Suit": [("Helmet With a Window", "head", "of the Defender", _a("plate"), S), ("Lead-Soled Boots", "feet", "of the Champion", _a("plate"), S), ("Diver's Long Knife", "main_hand", "of the Monkey", _w("dagger"), A), ("Air Hose Belt", "waist", "of the Restorer", _a("cloth"), H)],
    "The Shoal, All Together": [("Ten Thousand Scales", "chest", "of the Hunt", _a("mail"), A), ("Silver-Flash Bow", "ranged", "of the Tiger", _w("bow"), A), ("Herringbone Leggings", "legs", "of the Invoker", _a("cloth"), I), ("Turning-All-at-Once Ring", "ring", "of the Owl", None, Y)],
    "Captain Oakes, Still Going Down": [("Oakes's Dress Cutlass", "main_hand", "of the Champion", _w("sword_1h"), S), ("Ship's Wheel, One Spoke Short", "off_hand", "of the Defender", _w("shield"), S), ("Captain's Barnacled Coat", "back", "of the Champion", _a("cloth"), S), ("Spyglass Full of Water", "ranged", "of the Sorcerer", _w("wand"), I)],
    "Old Mother Tarn, Who Wants It Back": [("Robe of the Long Pour", "chest", "of the Prophet", _a("cloth"), H), ("Tarnwater Staff", "two_hand", "of the Sorcerer", _w("staff"), I), ("Shoulders of the High Spring", "shoulder", "of the Eagle", _a("mail"), X), ("Cup She'd Been Waiting For", "neck", "of the Restorer", None, H)],
    "The First Drop": [("Cold Clear Ring", "ring", "of the Invoker", None, I), ("Nine-Thousand-Year Mantle", "shoulder", "of the Prophet", _a("cloth"), H), ("Drip-Worn Shield", "off_hand", "of the Defender", _w("shield"), S), ("Spring-Tempered Blade", "two_hand", "of the Tiger", _w("sword_2h"), S)],
    "The Convenience": [("Brass Piston Maul", "two_hand", "of the Champion", _w("mace_2h"), S), ("Valve-Wheel Buckler", "off_hand", "of the Eagle", _w("shield"), X), ("Boiler-Lagging Jerkin", "chest", "of the Monkey", _a("leather"), A), ("Pressure Gauge", "neck", "of the Sorcerer", None, I)],
    "The Landlord of the Low Tide": [("Landlord's Knocking Claw", "main_hand", "of the Champion", _w("fist_weapon"), A), ("Rent-Book", "off_hand", "of the Restorer", _w("tome"), H), ("Barnacled Pauldrons", "shoulder", "of the Defender", _a("plate"), S), ("Sideways Slippers", "feet", "of the Invoker", _a("cloth"), I)],
}
LORE = {
    CUP: "There's a spring at the top of the hill, and somebody built a temple round it, a very long time ago. People would climb up on the first day of the year with a cup of water, and they'd pour it back in and say thank you. The river came out under the door for nine thousand years. It's going back in.",
    PUMP: "It was put in by public subscription, so that nobody in Millward would have to walk up to the spring any more. There was a band. It's never broken down in sixty years, and nobody's ever been back up here to look at it.",
    MOUTH: "This used to be under the sea at high water. The sea went off up the valley last year, and it left the door open. There's one crab in here who's bought up all of the pools.",
    "Mags Rustbucket, in the Big Suit": "She was hired to find out why the river was running backwards. She found a room that everything in the sea washes up in, sooner or later, for nothing. She sent back a report that said, 'Still looking.'",
    "The Shoal, All Together": "They're only herring, and they followed the water because it's what you do. They're six hundred feet up a mountain now, and it's fresh water, and they don't feel well, and they've noticed that nothing bothers them if they all stay close.",
    "Captain Oakes, Still Going Down": "He swore that he'd go down with his ship. He stood on the deck of the Maiden's Patience, and he saluted, and he shut his eyes. It went up. He hasn't opened them. Nobody's had the heart to say.",
    "Old Mother Tarn, Who Wants It Back": "She's the spring. She gave it all away, every drop, to anybody who came, and she never asked. But they used to bring her a cup of it back, on the first day of the year, and she'd drink it with them. She's waited sixty years for somebody to come up the path. Then she got thirsty.",
    "The First Drop": "It was the very first one out, and it went all the way down to the sea, and it's been round the world a few times. It got home before the others did. It's got opinions.",
    "The Convenience": "It goes clunk, and then it goes clunk again. It'd been drawing the water down for sixty years, and then one day the water pulled back. It isn't a clever machine. It only thinks that it's got to pull harder.",
    "The Landlord of the Low Tide": "There are eleven rock pools left with any sea in them, and he's got all of them. He lets them by the week. There's a little notice next to each one, and he can't write, so they've only got a claw on them.",
}
TOWN = dict(
    map=TW, inn="bkw_innkeeper", trainers={"bkw_cook": ["cooking"], "bkw_fisher": ["fishing"], "bkw_herbs": ["herbalism", "alchemy"], "bkw_miller": ["woodcutting"]},
    box=("mailbox_bkw_innkeeper", (58, 137), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. There's a crab living in the bottom of it. He'll let you post things, if you're quick."),
    vendors={
        "bkw_innkeeper": ("Innkeeper Nell Tunbridge", "human", "female", 14, "down", 20, False, ["meal_trailbread", "drink_barley_beer", "spiced_wine", "mushroom_broth", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "You'll have seen the river, then. You get used to it. The only thing is that the cellar floods from the top now. I've got rooms on the dry side, and I can bind your hearth here if you're stopping."),
        "bkw_shop": ("Quimby Halfsack", "gnome", "male", 11, "down", 20, False, ["healing_potion_standard", "mana_potion_standard", "clasped_traveling_bag", "buckled_saddlebag", "beast_lure", "parchment", "vial_empty"],
                     "I order it from downstream, and it comes up by itself! I just stand there with a net. I've never paid for carriage since. I do sometimes get somebody else's order as well, and I couldn't tell you whose."),
        "bkw_smith": ("Greta Anvilhand", "dwarf", "female", 15, "left", 20, True, ["whetstone", "flux_weak", "coal"],
                      "It's all salt. Every hinge in this town's gone green. I've got more work than I can do, and I ought to be glad, and my own front door's fallen off. What've you got for me?"),
    },
    people={
        "bkw_miller": ("Miller Josiah Crank", "human", "male", 46, "left", "It goes round the other way. You'd think that I'd put flour in and get wheat out, wouldn't you? I thought so too. I stood there with a bag. It's just flour. I was nearly disappointed."),
        "bkw_ferry": ("Ferryman Absalom Reed", "human", "male", 57, "right", "For forty years I rowed to work, and I drifted home. I'd put my feet up. My wife could hear me singing from the bend. Now I drift to work, and I row home, and I'm too out of breath to sing."),
        "bkw_mayor": ("Reeve Constance Hale", "human", "female", 21, "down", "I've had forty-one letters about the river. Nineteen of them say that it's a curse, and eleven of them want to know who's going to pay for the fence. I haven't got a column for it. I've put it under 'Roads'."),
        "bkw_cook": ("Cook Dorrit Pellow", "human", "female", 33, "up", "They jump out of the river straight into the yard, and they're herring! We're thirty miles from the sea! I've done them fried, and I've done them in oats, and I've got a barrel of them that I'm not on speaking terms with."),
        "bkw_herbs": ("Herbwife Isolde Fenn", "night_elf", "female", 8, "right", "The willows have started to lean the other way. That's what frightened me. A river can be wrong for a year and get over it. A tree doesn't change its mind unless it thinks that you mean it."),
        "bkw_teacher": ("Schoolmistress Tabitha Lorne", "human", "female", 29, "left", "I taught them that water runs downhill. I had a diagram. I've got nineteen children in there, and there's a window, and they can all see out of it. I've moved on to spelling."),
        "bkw_fisher": ("Old Gideon Saltmarsh", "human", "male", 60, "right", "I was thirty years at sea, and I came up here to get away from it. I bought a cottage with no view. I woke up last spring, and there was a mackerel on the step. It's found me."),
        "bkw_old": ("Granny Una Thistlewood", "human", "female", 39, "down", "I'm ninety-four, and I'm the only one here who's not surprised. There's a rhyme for it. There's always a rhyme for it. Nobody's asked me, so I haven't said."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"bkw_keeper", "bkw_scout", "bkw_smuggler", "bkw_captain", "bkw_harbor", "tarren_mill_miller", "hbw_purgation_castaway", "sepulcher_mourner"}
ELSEWHERE = {
    "bkw_road": ("backwater", (22, 84), ("Toll-Keeper Barnaby Stook", "human", "male", 18, "left", "It's a copper to cross the bridge, and it's a copper to come back. It used to be a halfpenny if you were going downstream. I don't know what to charge now. I've written off for advice.")),
    "bkw_bank": ("backwater", (58, 86), ("Goodwife Martha Ferriby", "human", "female", 19, "down", "The ford moved in the night. I'd only come over to feed the hens. That's my house, there, with the light on, and that's my husband waving. We've been waving since the spring. He's put on weight.")),
    "bkw_harbor": ("backwater", (140, 196), ("Harbormaster Edwin Cold", "forsaken", "male", 7, "left", "There are eleven ships in my harbor. They're all tied up properly. They're all paid up until Friday. There isn't any water, and I've looked in the book, and there isn't a fine for that.")),
    "bkw_cider": ("backwater", (176, 94), ("Cidermaker Rosamund Pike", "human", "female", 26, "left", "It's the water. It comes up from the roots now, and it's got the sea in it. You'd think that it would ruin the apples. It's made the best cider that I've ever tasted, and I can't get the boars to leave.")),
    "bkw_salt": ("backwater", (188, 172), ("Farmer Silas Wheatley", "human", "male", 38, "down", "That was barley. My dad cleared it, and his dad cleared the bit by the wall. It only had the sea on it for the one night. It's white all the way down, now. I dug a hole to see.")),
    "bkw_falls": ("backwater", (134, 46), ("Falls-Watcher Jory Finch", "human", "male", 24, "left", "Forty barrels, two doors, a rowboat, and a lady's shoe. That's since breakfast. I write it all down. There was a piano on Sunday. It went over the top as if it weighed nothing, and it played a bit.")),
    "bkw_keeper": ("headwaters", (132, 160), ("Aldith Rowe, the Last Keeper", "human", "female", 44, "right", "My grandmother kept the spring. There was a house, and a gate, and a cup on a chain. When they put the pump in they thanked her, and they gave her a clock. I've still got the clock. I came up to see if anybody had looked after the gate.")),
    "bkw_scout": ("headwaters", (142, 164), ("Ifeoma Okonjo", "human", "female", 30, "left", "I'm a hydrologist. It's a real job, I did it for eleven years in Port Harcourt. I've checked my levels four times, and I've turned them upside down. It's going up at three miles an hour, and it doesn't care who my professor was.")),
    "bkw_smuggler": ("headwaters", (126, 168), ("Barge-Boss Skizz Ratchet", "goblin", "male", 9, "up", "Free haulage! Do you know what it costs to get a ton of iron up a hill? I do. It's nothing! It's been nothing for a year! If you're here to fix it, then I'd like to talk to you first, and I'd like you to look at this purse.")),
    "bkw_shepherd": ("headwaters", (50, 92), ("Shepherd Angus Dunmoor", "dwarf", "male", 13, "right", "The sheep won't drink it. They've been drinking out of that spring since before there were dwarves, and now they stand there, and they look at it, and they look at me. I haven't told them anything. They just know.")),
    "bkw_captain": ("headwaters", (182, 92), ("First Mate Perpetua Voss", "forsaken", "female", 12, "right", "That's my ship. She was on her way to Southshore with a load of tin baths. I jumped when she started to climb. I've drowned once before, and I thought that I knew how it went. I didn't have a plan for a hill.")),
    "bkw_engineer": ("headwaters", (32, 72), ("Mirabel Cogwright", "gnome", "female", 14, "left", "My grandfather built the pump. There's a statue of him, holding a spanner. He used to say that it was the one thing that he'd got completely right. I've come to turn it off, and I can't get past the goblins, and I haven't told my mother.")),
    "bkw_hillsroad": ("headwaters", (204, 146), ("Wayfarer Tobiah Lunn", "human", "male", 41, "left", "I'm walking from the sea to the source. It's a hobby. I've done nine rivers. This is the only one where I've been overtaken by it.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
CACHES = {VALLEY: (4, 20), HEAD: (4, 22)}
FOUND = {
    "glade": ["Somebody's had a picnic here, and they've left a cup out, the right way up, with a flat stone over it.", "There's a row of small boats made out of bark here. They've all been set down facing uphill.", "There's a line of old stepping stones here, and they don't go anywhere now."],
    "behind": ["It's in behind the rock, where the water used to come through.", "It's been wedged up above the old flood mark, by somebody who was thinking about the wrong direction."],
    "island": ["It's got no path to it, and there's one set of footprints, and they're a crab's.", "You can hear the river from both sides here, and it's going both ways."],
}
from tools.backwater_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
