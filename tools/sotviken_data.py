"""
Sotviken (60, step 4), the first of the last three countries (docs/thunvald_plan.md, docs/sotviken_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_sotviken.py and handbuilt_home_sotviken_deeps.py, the fights are combat/encounters/sotviken.py and the quests are tools/sotviken_quests.py.

THE STORY. It's the best-lit city above the clouds. The harvest fleet comes in here, and what it brings goes into the lamps, and there hasn't been a dark night in eight hundred years.
All of the lamps go down together, now and then, and they come up again. There's a girl whose job is to light them, and she's started to count.
"""
from tools import handbuilt_home_sotviken as TW

KEY, PREFIX = "sotviken", "sot"
LAND = "Sotviken"
STORE, RUNS, CELLAR = TW.STORE, TW.RUNS, TW.CELLAR
PARENT, DEEPS = LAND, "handbuilt_home_sotviken_deeps"
OPEN = {LAND: "handbuilt_home_sotviken"}
ZONE_LEVELS = {LAND: [60, 60], STORE: [60, 60], RUNS: [60, 60], CELLAR: [60, 60]}
QUEST_MAPS = {"crossroads": ("tools.handbuilt_crossroads", "START", None)}
REWARD_START = 397
LIFT, QUEST_LIFT = 25, 22            # rares and bosses 85, quests 83 and 84


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


THRUM, HOIST, HAKON, WYRM, EDVARD, PAINTED = "Thrumglass, the Jar That Still Beats", "Old Hoister, the Crane That Walks", "Hakonar, Keeper of the Red Book", "The Milewyrm", "Harborlord Edvard", "Himmelhval, As She Was Painted"
TOW, EVER = "The Crimson Undertow", "Everbright, the Wick That Won't Go Down"
ROSTER = {
    "Harvest Gull": _m("beast_fast", "th_sweet_gull", "beast", "physical", ["Red-Beak Rake", "Drops On You From a Mast", "Screams for the Flock"]),
    "Rosehorn Hare": _m("beast_fast", "th_rose_hare", "beast", "nature", ["Thorned Antlers", "Bounding Gore", "Pollen in Your Eyes"]),
    "Bloodrose Walker": _m("elemental_bruiser", "th_walking_rose", "warrior", "nature", ["Thorned Whip", "Roots You Where You Stand", "Drinks Deep"]),
    "Renderer's Hound": _m("beast_fast", "th_works_dog", "beast", "fire", ["Molten Bite", "Runs You to the Ground", "Shakes Off Sparks"]),
    "Lamplight Watchman": _m("humanoid_warrior", "th_store_watch", "warrior", "physical", ["Tower Shield Slam", "Halt in the Name of the Light", "Closes the Street"]),
    "Hunting Hook": _m("elemental_bruiser", "th_flown_hook", "warrior", "physical", ["Barbed Rake", "Drags You In", "Swings on Its Chain"]),
    "Quay Reaver": _m("beast_large", "th_quay_crab", "beast", "physical", ["Hull-Cracker Claw", "Vise of the Quay", "Froths Red"]),
    "Old Fatwing": _m("beast_fast", "th_rare_fatgull", "rare", "physical", ["Belly-Flop From the Bell Tower", "Swallows the Pie Whole", "Harbor-Shaking Belch", "Can't Take Off"], mult=2.0),
    "The First Rose": _m("elemental_caster", "th_rare_firstrose", "rare", "nature", ["Perfume of the Deep Bed", "Thorns the Length of a Spear", "Eight Hundred Summers", "Turns Its Face North"], mult=1.9),
    "The Ghost Skimmer": _m("elemental_bruiser", "th_rare_emptyboat", "rare", "frost", ["Rams You at the Mooring", "Nobody's at the Tiller", "Cold Rope Lash", "The Bell Rings Itself"], mult=2.0),
    # ---------------------------------------------------------------- the Long Store
    "Store Porter": _m("humanoid_warrior", "th_store_hand", "warrior", "physical", ["Boat-Hook Sweep", "Hurls the Cask", "Stands on Your Foot"], STORE),
    "Barrel-Roller": _m("humanoid_warrior", "th_barrel_roller", "warrior", "fire", ["Rolls One at You", "Bursting Cask", "Swings the Mallet"], STORE),
    "Red Drop": _m("elemental_caster", "th_red_drop", "caster", "fire", ["Scalding Spatter", "Pools Round Your Boots", "Beats Once"], STORE),
    "Racked Hook": _m("elemental_bruiser", "th_racked_hook", "warrior", "physical", ["Drops Off the Rack", "Gleaming Barb", "Spins Up"], STORE),
    "Night Watchman": _m("humanoid_warrior", "th_store_watch", "warrior", "physical", ["Lantern in Your Eyes", "Shield Across the Door", "Blows the Whistle"], STORE),
    THRUM: _m("elemental_caster", "th_boss_beatjar", "boss", "fire", ["Glass Splinter", "Blood-Warm", "Hollow Thud"], STORE, 2.6),
    HOIST: _m("elemental_bruiser", "th_boss_crane", "boss", "physical", ["Flail of Chain", "Piston Stamp", "Rust Shower"], STORE, 2.7),
    HAKON: _m("humanoid_caster", "th_boss_redbook", "boss", "shadow", ["Red-Ink Spatter", "Balances You", "Snaps the Book Shut"], STORE, 2.7),
    WYRM: _m("elemental_bruiser", "th_boss_milerope", "boss", "physical", ["Tar-Black Lash", "Fray", "Pulls Itself Tight"], STORE, 2.7),
    EDVARD: _m("humanoid_warrior", "th_boss_harbor", "boss", "fire", ["Lamplight Lance", "Eight Hundred Bright Winters", "Will Not Have It Dark"], STORE, 2.9),
    PAINTED: _m("elemental_caster", "th_boss_beforechain", "boss", "arcane", ["Fin of Stars", "Cloudburst", "Looks Right at You"], STORE, 2.8),
    # ---------------------------------------------------------------- the caves
    "Runs Eel": _m("beast_large", "th_runs_eel", "beast", "fire", ["Fever Bite", "Wraps Your Leg", "Slick All Over"], RUNS),
    TOW: _m("elemental_caster", "th_boss_poured", "boss", "fire", ["Red Tide", "Drowns the Grating", "Finds Its Level"], RUNS, 2.4),
    "Wick Moth": _m("beast_fast", "th_wick_moth", "beast", "fire", ["Burning Dust", "Beats at Your Lamp", "Singed Wing"], CELLAR),
    EVER: _m("elemental_caster", "th_boss_wick", "boss", "fire", ["Dripping Fire", "Blinding", "Burns at Both Ends"], CELLAR, 2.4),
}
HEAVY = {THRUM: "Heart Against the Glass", HOIST: "Full Load", HAKON: "Struck From the Record", WYRM: "The Whole Mile", EDVARD: "Light of Lysby", PAINTED: "Breaks the Frame", TOW: "Everything You Poured Away", EVER: "White-Hot"}
HEROIC_ONLY = (PAINTED,)
TABLES = {
    LAND: {"open_zone": {"Harvest Gull": 3, "Rosehorn Hare": 3, "Hunting Hook": 2, "Renderer's Hound": 2}, "subzones": {
        "Lysby": None, "The Lamp Road": {"Rosehorn Hare": 5, "Harvest Gull": 3}, "The White Basin": {"Quay Reaver": 5, "Harvest Gull": 5, "The Ghost Skimmer": 0}, "The Ropewalk": {"Lamplight Watchman": 5, "Hunting Hook": 3}, "The Try-Works": {"Renderer's Hound": 6, "Lamplight Watchman": 3},
        "The Tenter Fields": {"Quay Reaver": 5, "Harvest Gull": 4, "Old Fatwing": 0}, "The Red Gardens": {"Bloodrose Walker": 7, "Rosehorn Hare": 3, "The First Rose": 0}, "The Throwers' Rock": {"Hunting Hook": 8}, "The Old Slip": {"Quay Reaver": 5, "Harvest Gull": 3}, "The Sweepings": {"Renderer's Hound": 5, "Bloodrose Walker": 3}}},
}
_N = {"herb_dreamfoil": 3, "herb_golden_sansam": 3, "herb_starpetal_bloom": 3, "ore_thorium": 7}
NODES = {"sotviken": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Fatwing": [("Cape of the Grounded Gull", "back", "of the Tiger", _a("cloth"), A), ("Hooked Red Beak", "main_hand", "of the Monkey", _w("dagger"), A), ("Pie-Crust Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Bell-Tower Weathervane", "two_hand", "of the Champion", _w("polearm"), S)],
    "The First Rose": [("Crown of the First Rose", "head", "of the Restorer", _a("cloth"), H), ("Thorn as Long as a Spear", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Petal-Lined Gloves", "hands", "of the Restorer", _a("leather"), H), ("Rosewood Wand of Eight Hundred Summers", "ranged", "of the Prophet", _w("wand"), H)],
    "The Ghost Skimmer": [("Bell That Rings Itself", "neck", "of the Sorcerer", None, I), ("Mooring-Chain Leggings", "legs", "of the Hunt", _a("mail"), Y), ("Nobody's Tiller", "two_hand", "of the Invoker", _w("staff"), I), ("Hull-Frost Boots", "feet", "of the Defender", _a("plate"), S)],
    THRUM: [("Shard of the Beating Jar", "main_hand", "of the Invoker", _w("dagger"), I), ("Heartglass Signet", "ring", "of the Champion", None, S), ("Robe Dyed in Leviathan Light", "chest", "of the Invoker", _a("cloth"), I), ("Greaves of the Second Beat", "legs", "of the Champion", _a("plate"), S)],
    HOIST: [("Old Hoister's Iron Claw", "main_hand", "of the Champion", _w("fist_weapon"), A), ("Thousand-Barrel Girdle", "waist", "of the Champion", _a("plate"), S), ("Rust-Shower Hauberk", "chest", "of the Hunt", _a("mail"), Y), ("Counterweight of Old Hoister", "two_hand", "of the Executioner", _w("mace_2h"), S)],
    HAKON: [("Hakonar's Red Book", "off_hand", "of the Sorcerer", None, I), ("Mantle of the Final Reckoning", "shoulder", "of the Invoker", _a("cloth"), I), ("Ink-Stained Cuffs", "wrist", "of the Restorer", _a("cloth"), H), ("Letter Opener of the Counting Room", "main_hand", "of the Monkey", _w("dagger"), A)],
    WYRM: [("Longbow Strung With Milewyrm", "ranged", "of the Tiger", _w("bow"), A), ("Hood of Tarred Hemp", "head", "of the Tiger", _a("leather"), A), ("Belt of the Whole Mile", "waist", "of the Hunt", _a("mail"), Y), ("Knot of the Milewyrm", "neck", "of the Eagle", None, X)],
    EDVARD: [("Staff of the Harborlord", "two_hand", "of the Invoker", _w("staff"), I), ("Breastplate of Eight Hundred Bright Winters", "chest", "of the Defender", _a("plate"), S), ("Seal of Lysby", "ring", "of the Restorer", None, H), ("Harborlord's Evening Cloak", "back", "of the Hunt", _a("cloth"), Y)],
    PAINTED: [("Shield With the Sky Painted on It", "off_hand", "of the Defender", _w("shield"), S), ("Vestment of the Upper Sky", "chest", "of the Prophet", _a("cloth"), H), ("Brush That Remembered Her", "ranged", "of the Sorcerer", _w("wand"), I), ("Greatsword Before the Chain", "two_hand", "of the Champion", _w("sword_2h"), S)],
    TOW: [("Crimson Undertow Slippers", "feet", "of the Prophet", _a("cloth"), H), ("Grating-Bar Longsword", "main_hand", "of the Champion", _w("sword_1h"), S), ("Fever-Warm Vest", "chest", "of the Tiger", _a("leather"), A), ("Ring That Went Down the Runs", "ring", "of the Sorcerer", None, I)],
    EVER: [("Everbright Wick", "off_hand", "of the Restorer", None, H), ("Moth-Wing Epaulets", "shoulder", "of the Restorer", _a("leather"), H), ("Lamp-Trimmer's Hand Axe", "main_hand", "of the Hunt", _w("axe_1h"), A), ("Candle-End Bracers", "wrist", "of the Tiger", _a("leather"), A)],
}
LORE = {
    STORE: "Every light above the clouds starts in here. The harvest comes up from the quay in barrels, and it's weighed, and it's written down in red, and it goes up on the racks, and they say that if every lamp in Thunvald burned all night then it'd last for a hundred years. That's what the Harborlord says. It's a very big building, and it's very well guarded, and it echoes a good deal more than a full one should.",
    RUNS: "There's a gutter under every street in Lysby, and whatever's spilled goes down it. Nobody's supposed to spill any. But it's been eight hundred years, and it's all had to go somewhere. It's warm down there. It comes and goes with a beat, like a tide, and in the last year or so it's been coming back up.",
    CELLAR: "The lamplighters bring them down here to be cleaned and filled. There are nine thousand hooks, and there's a street name over every row. The girl who does it says that you can tell them apart by how they burn. There's one that nobody's filled since before she was born. It won't go down. It's got so bright at the back there that they've stopped going in.",
    THRUM: "It was the first jar that they ever filled, on the first day of the harvest, and they were in a hurry, and they put the lid on while it was still going. It's kept time with her ever since. When her heart stops, so does it. They used to set the harbor clock by it. It's been out by a little more every week, and it knows why, and it's throwing itself against the glass.",
    HOIST: "It's older than the building. They put the walls up round it. Its driver died at the levers two hundred years ago, with a load in the air, and it lowered the load down as gently as an egg, and then it went on to the next one. It won't have anything taken off the racks that hasn't got a docket. You haven't got a docket.",
    HAKON: "He's written down every drop since he was a boy, in black for what comes in and in red for what goes out. He's proud of his hand. Then one spring there was more red than black. He thought that he'd made a mistake. He's added it up four thousand times now, down there with the door shut, and it's done something to him. He's got it into his head that if there was nobody left to read it then it wouldn't be true.",
    WYRM: "They wound it on the Ropewalk for the great hook, a mile without a join, and every one of its strands was steeped in her light so that it'd never rot. It never did. It's been lying coiled in the loft since the last great hunt, in the dark, getting a taste for it. They sent a boy up to measure it. It was a mile and a quarter.",
    EDVARD: "There's nobody in Lysby who doesn't love him. He walks the whole town every evening with his staff, and he wishes every single house good night. When he was seven, there was a night when a lamp went out, only the one, on his own street, and his sister went to see. She was never found. He swore that there'd never be another. He's known for a year that the barrels are coming in light. He's never told a soul. He's been burning the reserve.",
    PAINTED: "Somebody painted her the week before the hunt. Nobody knows who. She's going up over the moon, with nothing on her, and her eyes are open. It hung over the mantel for eight hundred years, and they'd warm their hands under it, and they'd tell the children that it was only a story. They used her own light to mix the paint.",
    TOW: "It's what got spilled. It's what got swept off the quay, and tipped out of the bottom of a cup, and poured away since there was plenty more. It's all run down to the same place, and it's been lying there in the dark, and it's never stopped being part of something alive.",
    EVER: "It was lit for somebody who was late home. She told them to leave it burning until he came. He never did come, and she went on asking them to, and then there was nobody to ask, and nobody liked to be the one. It's a hundred and sixty years old. It's never needed filling. It isn't burning what the others burn.",
}
_SQ = TW._SQ
TOWN = dict(
    map=TW, inn="sot_innkeeper", trainers={"sot_dwarf": ["jewelcrafting", "engineering"]},
    box=("mailbox_sot_innkeeper", (_SQ[0] - 2, _SQ[1] - 6), "assets/tiles/market/props/mailbox_orc.png", "It's a red iron mailbox with a crystal set in the top, and it's lit. There's a brass plate. It says, 'COLLECTED AT ALL HOURS. IT IS NEVER TOO DARK TO WRITE HOME.'"),
    vendors={
        "sot_innkeeper": ("Magda Warm-Windows", "kharad", "female", 1, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Welcome to the Lantern! Come in, come in, there's a fire, and there's a lamp in every room, and you needn't turn it down. We've had captains in that chair who've fought storms with their bare hands, and they'll still ask me to leave the landing light on. Nobody here's ever been ashamed of that."),
        "sot_shop": ("Leopold Best-Quality", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "Everything that a hunter needs before he goes aloft! (There's a shelf of tins behind him, with a whale on every label, and it's leaping. They all say 'HIMMELHVAL, BEST QUALITY, LYSBY.') That's lamp light, that is, the finest there is. You'll want to keep the lid on."),
        "sot_smith": ("Brita Barb-Setter", "kharad", "female", 3, "down", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I make the barbs. It's a hook as long as a house, and it's thrown from a moving ship, in a storm, at a thing the size of a mountain, so it wants to be right. (She runs her thumb down the edge of one, and there's a line of blue light after it.) I'll put that same edge on yours."),
    },
    people={
        "sot_mayor": ("Augusta Good-Evening", "kharad", "female", 0, "down", "Good evening, and welcome to Lysby. It's always evening here, you'll find that it's the best time of the day. You're looking at the greatest harbor in the sky. There hasn't been one dark night in it for eight hundred years, and we're very proud of that."),
        "sot_lamp": ("Ebba Lights-the-Way", "kharad", "female", 28, "right", "I've got nine thousand of them, and I do every one. I sing to them a bit. (She's young, for a giant, and she's got a crystal on the end of a long pole, and there are shadows under her eyes.) You didn't see them dip just now, did you, all of them together? Nobody else ever sees it."),
        "sot_goblin": ("Rizzek Brightcoin", "goblin", "male", None, "left", "You know what I got, down on the ground? I got tallow. I got *whale oil*, from a regular whale. And these guys have got a lamp that never goes out! I been trying to buy a barrel off them for a month. They keep on telling me there's plenty. So why won't they sell me one?"),
        "sot_dwarf": ("Morwenna Lensgrinder", "dwarf", "female", None, "right", "I came up here for the crystal. Ye'll not find cutting like it anywhere under the moon. They set the light inside it, and it goes round and round in there and cannae get out. I'll teach ye what I ken. I just try no' tae look at one for too long. It's like bein' looked at back."),
        "sot_undead": ("Alaric Dimwell", "undead", "male", None, "down", "I was a lighthouse keeper for forty years, when I was alive. I came up to pay my respects to the craft. It is magnificent. It is also the only harbor I ever saw where nobody can tell you what they're afraid of."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"sot_quay", "sot_rope", "sot_try", "sot_tent", "sot_rose", "sot_thrower", "sot_slip", "sot_sweep"}
ELSEWHERE = {
    "sot_quay": ("sotviken", TW.NPCS["quay"], ("Johanna Counts-Them-In", "kharad", "female", 37, "right", "Stand clear of the cable! That's the Red Widow coming down, and she doesn't stop for anybody. I'm the quaymaster. Every barrel that lands in Sotviken goes past this post, and I put a chalk mark on it. I've got through a good deal less chalk this year.")),
    "sot_rope": ("sotviken", TW.NPCS["rope"], ("Ulrik Walks-Backward", "kharad", "male", 16, "left", "Can't stop! You start at the wheel, and you walk away from it backward, and you pay it out as you go, and you don't look round. It's half a mile. I've walked to the moon and back in here, and I couldn't tell you what's at the other end.")),
    "sot_try": ("sotviken", TW.NPCS["try"], ("Cornelia Six-Fires", "kharad", "female", 13, "down", "Mind the edge. There are six pots, and there's been a fire under every one since my grandmother's grandmother lit them. It comes in cloudy, and you bring it up slowly, and you skim it, and it goes clear, and then you can see it moving in there. You've got to want to do it.")),
    "sot_tent": ("sotviken", TW.NPCS["tent"], ("Klara Stretches-the-Sky", "kharad", "female", 17, "up", "That's sailcloth. That's what I call it. It's what she sheds, up there, along her back, and it comes away in sheets, and we peg it out to dry. There's nothing like it. You put a yard of it over a ship, and the ship forgets that it's heavy.")),
    "sot_rose": ("sotviken", TW.NPCS["rose"], ("Mathilde Thorn-Tamer", "kharad", "female", 28, "down", "They'll go for your ankles, so you want to keep to the gravel. They're the only roses in the world that'll bloom in snow. It's what we dig in. They grew to the height of a man in the one week, the first time, and they opened, and they'd got *teeth*.")),
    "sot_thrower": ("sotviken", TW.NPCS["thrower"], ("Birger Threw-the-Ninth", "kharad", "male", 42, "left", "You see that ring? That's where you put it. Nine great hooks there've been, in eight hundred years, that went in and held. I threw the ninth. They carried me home on their shoulders. (He's got one arm in a sling, and it's an old sling.) I've not picked one up since.")),
    "sot_slip": ("sotviken", TW.NPCS["slip"], ("Oline Before-the-Lamps", "kharad", "female", 31, "right", "You'll not have been sent to see me. Nobody is. They come down here for the bones, and to look at the first ship, and they pat it. I'm a hundred and ninety-one. My great-grandmother told me what it was like in the dark, and hers told her, and I'm the last one who was ever told.")),
    "sot_sweep": ("sotviken", TW.NPCS["sweep"], ("Emil Up-Before-Everybody", "kharad", "male", 44, "down", "You weren't supposed to see this. It comes down in the night, in big warm flakes, and I've got it all off the streets by the time that anybody's up. I get paid to. They told me, 'It upsets people.' It's off the ships, you see. It's off the hooks.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_lamplighters"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["There's a ring of bare ground in the snow, and it's warm. Somebody's buried something here, and they've set a very small lamp on top of it, and it's lit.", "It's one old harpoon, standing up in the ground on its point. There are ribbons tied on it, hundreds of them, and they've all gone gray.", "Somebody's built a little harbor here out of pebbles, with ships made from bark. They've all got their sails up, and they're all sailing out."],
    "behind": ["There's a gap behind the rock, just wide enough. There's red light coming from in there, and it comes and goes.", "You feel along the back of the cliff, and there's a handle. It's a cupboard, or it was one for a giant. There's room in it for you and a friend."],
    "island": ["There's cloud on every side of it, and it goes by quite slowly. Somebody's scratched a line of ships into the stone. There's a tally under every one, and the last few are very short.", "It's only a rock with a mooring ring in it. The ring's as thick as your waist, and it's been worn right through on the one side."],
}
from tools.sotviken_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
