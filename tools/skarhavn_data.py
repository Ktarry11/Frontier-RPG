"""
Skarhavn (60), the first zone of Thunvald (docs/thunvald_plan.md, docs/skarhavn_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_skarhavn.py and handbuilt_home_skarhavn_deeps.py, the fights are combat/encounters/skarhavn.py and the quests are tools/skarhavn_quests.py.

THE STORY. The giants fish off the end of a pier, and there isn't any sea under it, there's us. You come up on a hook. They're going to put you back, since you're too small, and then somebody speaks up for you. There's a law about guests, and the way to be one is to pull an oar. They're loud, and they're kind, and they'd kill you
over a point of manners and be sorry about it afterward. They'll tell you what they've got on a chain up north, over dinner, and they'll ask if you'd like to go and see it. The tide goes out when its heart stops. It's been going out farther, and there's a ship on the bottom that's felt the air on it, and its crew have got up to finish the voyage.
"""
from tools import handbuilt_home_skarhavn as TW

KEY, PREFIX = "skarhavn", "skv"
LAND = "Skarhavn"
KEEL, CELLAR, BELL = "The Upturned Keel", "The Salting Cellar", "The Bell Pool"
PARENT, DEEPS = LAND, "handbuilt_home_skarhavn_deeps"
OPEN = {LAND: "handbuilt_home_skarhavn"}
ZONE_LEVELS = {LAND: [60, 60], KEEL: [60, 60], CELLAR: [60, 60], BELL: [60, 60]}
QUEST_MAPS = {"lantern_trench": ("tools.handbuilt_sea_lantern_trench", "START", None), "longfall": (None, None, ("The Lantern Trench", "Longfall")),
              "longfall:_the_ship_on_her_side": (None, None, ("The Lantern Trench", "Longfall: The Ship on Her Side"))}
REWARD_START = 7
LIFT, QUEST_LIFT = 16, 13            # rares and bosses 76, quests 74 and 75


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Skar Eagle": _m("beast_fast", "th_sea_eagle", "beast", "physical", ["Fish Breath", "Talons Like Boat Hooks", "Takes You for a Herring"]),
    "Silver Otter": _m("beast_fast", "th_silver_otter", "beast", "physical", ["Cracks You on Its Chest", "Slides Into You", "Wants to Play"]),
    "Sky Ray": _m("beast_large", "th_sky_ray", "beast", "arcane", ["Wing Tip", "Long Thin Tail", "Comes Up From Under"]),
    "Rack Raven": _m("beast_fast", "th_ragged_raven", "beast", "physical", ["Goes for the Shiny Bits", "Heavy Black Beak", "Calls the Rest of Them"]),
    "Fell Ram": _m("beast_large", "th_thunder_ram", "beast", "nature", ["Crack of the Horns", "Static in the Wool", "Clears the Path"]),
    "Rower Who Got Up": _m("humanoid_warrior", "drowned_sailor_2", "warrior", "frost", ["Oar Handle", "Cold Grip", "Keeps the Stroke"]),
    "Bailer Who Got Up": _m("humanoid_caster", "drowned_sailor_3", "caster", "frost", ["Bucket of the Deep", "Weed Round Your Ankles", "Still Bailing"]),
    "Hookman of Skarde's": _m("humanoid_warrior", "th_berserker", "warrior", "physical", ["Gaff Hook", "Big Wet Boot", "Holds You Up by the Belt"]),
    "Gutter of Skarde's": _m("humanoid_warrior", "th_flenser", "warrior", "physical", ["Gutting Knife", "Throws a Fish at You", "Slippery Hands"]),
    "The One He Told Them About": _m("beast_large", "th_rare_ray", "rare", "arcane", ["Old Hook Still In", "Shadow the Size of the Harbor", "Knows About Bait", "Dives and Takes You With It"], mult=1.9),
    "Old Thunderhoof": _m("beast_large", "th_rare_ram", "rare", "nature", ["Rolls Down the Fell", "Horn Full of Weather", "Stamps Twice", "Doesn't Care for Company"], mult=1.9),
    "Grandfather Herring-Thief": _m("beast_fast", "th_rare_eagle", "rare", "physical", ["Took a Man's Hat Once", "Beak Like a Plow", "Drops You to See if You'll Crack", "Won't Share"], mult=1.9),
    # ---------------------------------------------------------------- the Upturned Keel
    "Oarsman of the Keel": _m("humanoid_warrior", "drowned_sailor_1", "warrior", "frost", ["Swings the Oar", "Salt in the Wound", "In Time With the Rest"], KEEL),
    "Lookout of the Keel": _m("humanoid_caster", "drowned_sailor_3", "caster", "frost", ["Sees You Coming", "Lantern Full of Water", "Points at You"], KEEL),
    "What Lives in the Bilge": _m("beast_large", "abyss_trench_hagfish", "beast", "nature", ["Round Mouth", "Slime", "Ties Itself Round You"], KEEL),
    "Keel-Wight": _m("elemental_caster", "abyss_drowned_deepcaller", "caster", "shadow", ["Cold Off the Bottom", "Speaks Your Name Wrong", "No Air in Here"], KEEL),
    "Skarde Hook-Hand": _m("humanoid_warrior", "th_captain", "boss", "physical", ["The Hook", "The Other Hand", "Weighs You Up"], KEEL, 2.6),
    "The Hand on the Rope": _m("elemental_bruiser", "th_spare_drowning_hand", "boss", "frost", ["Closes", "Rings the Bell", "Drags It Tight"], KEEL, 2.6),
    "The Bench That Kept Rowing": _m("elemental_caster", "th_spare_elders", "boss", "frost", ["Pull", "And Pull", "And Pull Again"], KEEL, 2.7),
    "The Eel in the Mast-Step": _m("beast_large", "abyss_gulper_eel", "boss", "nature", ["Swallows the Lamp", "Whole Length of It", "Thrashes"], KEEL, 2.6),
    "Hraudung, Who Wouldn't Turn Back": _m("humanoid_caster", "th_spare_tethys", "boss", "frost", ["Order of the Day", "Weight of the Water", "Goes Down With You"], KEEL, 2.9),
    "The Ebb": _m("elemental_caster", "abyss_smoker_elemental", "boss", "arcane", ["Takes the Floor Away", "Long Pull Outward", "Nothing Under You"], KEEL, 2.8),
    # ---------------------------------------------------------------- the caves
    "Crusted Thing": _m("elemental_bruiser", "th_sand_statue", "warrior", "nature", ["Salt Fist", "Flakes", "Shuts Its Arms"], CELLAR),
    "Cellar Raven": _m("beast_fast", "th_ragged_raven", "beast", "shadow", ["Had the Eyes Out of the Cod", "Flaps in Your Face", "Knows Where the Door Is"], CELLAR),
    "The Cook Who Went for a Barrel": _m("humanoid_warrior", "th_cook", "boss", "nature", ["Ladle", "Pinch of Salt", "Nobody Leaves Hungry"], CELLAR, 2.4),
    "Pool Otter": _m("beast_fast", "th_silver_otter", "beast", "physical", ["Two at Once", "Slaps the Water", "Took Your Boot"], BELL),
    "Ringing in the Water": _m("elemental_caster", "abyss_whisper_wisp", "caster", "arcane", ["Low Note", "Goes Through Your Teeth", "And the Echo of It"], BELL),
    "Mother of the Holt": _m("beast_large", "th_rare_otter", "boss", "physical", ["Cracks You Like a Mussel", "Rolls Over and Over", "Behind You, Under You"], BELL, 2.4),
}
HEAVY = {"Skarde Hook-Hand": "Throws You Back", "The Hand on the Rope": "Makes a Fist", "The Bench That Kept Rowing": "All Nine Together", "The Eel in the Mast-Step": "Down in One", "Hraudung, Who Wouldn't Turn Back": "Hold Your Course", "The Ebb": "All the Way Out",
         "The Cook Who Went for a Barrel": "Drops the Lid on You", "Mother of the Holt": "Takes You to the Bottom"}
HEROIC_ONLY = ("The Ebb",)
TABLES = {
    LAND: {"open_zone": {"Skar Eagle": 3, "Fell Ram": 2, "Silver Otter": 2, "Rack Raven": 2}, "subzones": {
        "Skarhavn": None, "Keelshade": None, "The Drying Racks": {"Rack Raven": 6, "Skar Eagle": 3, "Grandfather Herring-Thief": 0}, "The Shingle": {"Rower Who Got Up": 6, "Bailer Who Got Up": 4}, "The Oar": {"Silver Otter": 5, "Skar Eagle": 2}, "The Catch Yard": {"Hookman of Skarde's": 5, "Gutter of Skarde's": 4},
        "The Quiet Fleet": {"Rower Who Got Up": 4, "Bailer Who Got Up": 5}, "The Pier's End": {"Sky Ray": 6, "Skar Eagle": 3, "The One He Told Them About": 0}, "The High Grass": {"Fell Ram": 6, "Skar Eagle": 2, "Old Thunderhoof": 0}, "The Low Fell": {"Fell Ram": 5, "Rack Raven": 3}}},
}
_N = {"herb_dreamfoil": 4, "herb_mountain_silversage": 3, "ore_thorium": 5}
NODES = {"skarhavn": {"slots": 30, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The One He Told Them About": [("Hook It Kept", "main_hand", "of the Tiger", _w("dagger"), A), ("Cape Cut From a Shadow", "back", "of the Monkey", _a("leather"), A), ("Ray-Tail Lash", "ranged", "of the Invoker", _w("wand"), I), ("Greaves of the Long Dive", "feet", "of the Defender", _a("plate"), S)],
    "Old Thunderhoof": [("Thunderhoof's Shed Horn", "off_hand", "of the Restorer", None, H), ("Fell-Wool Mantle", "shoulder", "of the Prophet", _a("cloth"), H), ("Hoof-Struck Maul", "two_hand", "of the Champion", _w("mace_2h"), S), ("Hide With the Static Left In", "chest", "of the Eagle", _a("mail"), Y)],
    "Grandfather Herring-Thief": [("Keelshade Sunday Hat", "head", "of the Sorcerer", _a("cloth"), I), ("Bow From the High Nest", "ranged", "of the Hunt", _w("bow"), A), ("Fish-Scale Wristguards", "wrist", "of the Eagle", _a("mail"), Y), ("Ring He'd Lined the Nest With", "ring", "of the Eagle", None, X)],
    "Skarde Hook-Hand": [("The Hook Itself", "main_hand", "of the Champion", _w("axe_1h"), S), ("Skarde's Belt, Taken In", "waist", "of the Tiger", _a("leather"), A), ("Weighing-Up Gauntlets", "hands", "of the Champion", _a("plate"), S), ("Undersized Ring", "ring", "of the Monkey", None, A)],
    "The Hand on the Rope": [("Bell-Rope Cord", "waist", "of the Prophet", _a("cloth"), H), ("Knuckle of the Hand", "neck", "of the Defender", None, S), ("Handwraps, Wrung Out", "hands", "of the Sorcerer", _a("cloth"), I), ("Bell Off the Wrist", "main_hand", "of the Restorer", _w("mace_1h"), H)],
    "The Bench That Kept Rowing": [("Blade of the Ninth Oar", "two_hand", "of the Champion", _w("axe_2h"), S), ("Rower's Shoulders", "shoulder", "of the Tiger", _a("leather"), A), ("Coat of the Same Stroke", "chest", "of the Champion", _a("plate"), S), ("Calluses", "hands", "of the Eagle", _a("mail"), Y)],
    "The Eel in the Mast-Step": [("Leggings, Eel-Slick", "legs", "of the Monkey", _a("leather"), A), ("Light It Hadn't Digested", "off_hand", "of the Invoker", None, I), ("Mast-Step Wedge", "off_hand", "of the Defender", _w("shield"), S), ("Coil of the Bilge", "neck", "of the Sorcerer", None, I)],
    "Hraudung, Who Wouldn't Turn Back": [("Trident of the Set Course", "two_hand", "of the Invoker", _w("staff"), I), ("Crown That Went Down With Him", "head", "of the Champion", _a("plate"), S), ("Robe of the Last Order", "chest", "of the Prophet", _a("cloth"), H), ("Keel-Iron Sword", "main_hand", "of the Champion", _w("sword_1h"), S)],
    "The Ebb": [("Boots With Nothing Under Them", "feet", "of the Tiger", _a("leather"), A), ("Veil of the Bare Sea Bed", "back", "of the Sorcerer", _a("cloth"), I), ("Low-Water Mark", "ring", "of the Prophet", None, H), ("Legplates, Left High and Dry", "legs", "of the Defender", _a("plate"), S)],
    "The Cook Who Went for a Barrel": [("Ladle for a Table of Forty", "main_hand", "of the Champion", _w("mace_1h"), S), ("Brined Apron", "chest", "of the Tiger", _a("leather"), A), ("Lid of the Great Barrel", "off_hand", "of the Defender", _w("shield"), S), ("Pinch in a Locket", "neck", "of the Restorer", None, H)],
    "Mother of the Holt": [("Otterskin Hood", "head", "of the Monkey", _a("leather"), A), ("Mussel-Cracking Stone", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Slide-Smooth Links", "legs", "of the Eagle", _a("mail"), Y), ("Cloak That Sheds Water", "back", "of the Champion", _a("cloth"), S)],
}
LORE = {
    KEEL: "She was called the Straight Course, and she had ninety oars. The tide was going out and Hraudung said that he'd seen lower. They'd shouted to him from the pier. They could see the end of the water, and he'd got his back to it. She went over the edge at the full stroke, and she turned right over, and she caught by the keel on the underside of the shelf. She's been hanging there for six hundred years, with her deck to the sky below. The benches are on the ceiling. They've never stopped rowing.",
    CELLAR: "They've been cutting salt out of here since before there was a pier. You can live on what's in the barrels until the spring, if you don't mind cod. There's a rule about going in alone. It isn't on account of anything in there. It's only that it's all white, and all the same, and you sit down for a minute.",
    BELL: "Somebody dropped a bell in it. It was meant for the hall, and it was the biggest that they'd ever cast, and four of them were carrying it over the top on a pole. You can still hear it on a still night. The otters like it. They swim down and push it.",
    "Skarde Hook-Hand": "Anything that comes up on a line is catch. That's what he was taught. He'll grant you that some of it talks. His father kept a thing in a jar that could count up to ten, and it was dead by the winter, and nobody wrote a song about it. Now there's a street of them, with washing out. He isn't cruel, by his own lights. He's only sorting.",
    "The Hand on the Rope": "There was a man at the stern whose job it was to hold the bell rope, and to ring it if they were in danger. He was ringing it when they went over. All the rest of him's gone. It's a good hand. It hasn't let go.",
    "The Bench That Kept Rowing": "It was the ninth bench on the steering side, and they'd rowed together since they were lads. Nobody told them to stop. They know that they're upside down, and that there's no water. If they stop then somebody'll have to be the first to say so.",
    "The Eel in the Mast-Step": "It came in when it was as thick as a thumb, through the hole where the mast had been. It's comfortable in there. It ate the lamps one after another, as they went by, and it glows a bit now, all the way down.",
    "Hraudung, Who Wouldn't Turn Back": "He could have. There was a moment when there was still water under her, and ninety men with their oars up, all looking at him. He'd said in front of the whole harbor that he'd bring her round the point on the ebb. He's had six hundred years to think of what he ought to have said instead. It was only two words long, and he's still not going to say it.",
    "The Ebb": "There isn't anybody in it. It's just the water going out. But it's gone out over the edge every day since the beginning, and it's taken nine hundred boats, and by now it's got the habit.",
    "The Cook Who Went for a Barrel": "She said that she'd be two minutes. There were forty for dinner, and the king's brother, and she'd left the pan on. That's a hundred and twelve years ago. She's still got the ladle. She keeps on finding the right barrel, and then she thinks that it could do with a little more salt.",
    "Mother of the Holt": "She's brought up nineteen litters in that pool, and she's taught every one of them to ring the bell. She doesn't mind the giants. They're slow, and they throw fish. It's the new small ones that she can't make out. They're just about the size of something that she'd have to teach the pups to open.",
}
#: Kharad looks are places in world/race_registry.py's list: jarl 0 brewer 1 cook 2 smith 3 shipwright 4 skald 5 captain 6 fisherman 7 seer 8 healer 9 gate_guard 10 shieldmaiden 11 ... herder 13 hunter 14 ... carver 17 drummer 18
TOWN = dict(
    map=TW, inn="skv_innkeeper", trainers={"skv_seer": ["alchemy", "herbalism"], "skv_human": ["fishing", "cooking"], "skv_dagna": ["mining"], "skv_troll": ["leatherworking", "skinning"]},
    box=("mailbox_skv_innkeeper", (112, 62), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. It's an ordinary one. Somebody's nailed it to the leg of theirs, about a third of the way up."),
    vendors={
        "skv_innkeeper": ("Gudny Fullcup", "kharad", "female", 1, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "SIT YOURSELF DOWN! I'm sorry, I've been told that I've got to do it quietly, for you people. There's a bench there, and there's a smaller bench on top of the bench, and there's a cushion. You'll have a thimble of the dark. It's what we wash the thimbles in. I can bind your hearth here, if you'd like to fall into the same bed twice."),
        "skv_shop": ("Ormar Keelhand", "kharad", "male", 35, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "I build ships. That's my trade. But the wife said that you'd be wanting little things, in little bottles, and she's got better eyes than I have. They're all on the one shelf. You'll have to tell me what you're holding up, I can't make it out."),
        "skv_smith": ("Torgrim Linkwright", "kharad", "male", 21, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "Hold it still, and hold it closer. Is that a *sword*? I thought that you'd got a splinter. I'll do it, I like fine work. I'm on links the rest of the time. It's the one link, over and over, as big as a barn, and it goes north on the sledge, and they send down for another."),
    },
    people={
        "skv_jarl": ("Jarl Hallvard Nine-Oars", "kharad", "male", 36, "down", "So this is what's been walking about under my table. You look me in the eye. That's good, there's a fair bit of neck in it. I'll tell you how we are here. If you've eaten my bread then I'd die for you. If you haven't, then I don't know who you are, and it's a slippery sort of pier."),
        "skv_skald": ("Eivor Long-Breath", "kharad", "female", 37, "down", "I'm on verse four hundred. It's only the one song. It's got everybody in it who ever did anything, and I sing it to the end, and then I put in whoever's done something since. I've a gap in the four hundreds that wants somebody small in it. It's hard to rhyme, mind you."),
        "skv_shipwright": ("Yngvar Tarbrush", "kharad", "male", 4, "right", "Mind the bucket. I lost a man's dog in it last week, he came out black, and he's very pleased with himself. I'm to have her tight by the big tide. She's got to have ninety oars, and I've got eighty-nine. Somebody's using the other one for a bridge."),
        "skv_harbor": ("Ketil Tide-Table", "kharad", "male", 6, "down", "That's the board. It says when it goes out, and it says when it comes back, and I've chalked it up every morning for forty years. It's been an hour late, three days running. I rubbed it out, and I wrote it in where it ought to have been. I'm not proud of that."),
        "skv_seer": ("Vigdis Who Listens", "kharad", "female", 8, "up", "Hush now, and put your hand flat on the stone. There, did you feel it? It's as slow as somebody asleep in the next room. That's the Drum. You'll have thought that it was the sea. There, it's done it again. Every one of us was rocked to that. I counted a gap this morning, and I don't care for gaps."),
        "skv_dagna": ("Dagna Copperlatch", "dwarf", "female", 7, "right", "It's twenty-nine years ago. I was tickling trout in Loch Modan. I'd got my sleeve rolled up, and something took hold of my belt from behind. I was that cross, I'd nearly had him. You'll want to keep off the quay when they're rolling barrels, and don't let anybody tell you that you're sweet. I'm on the council. I've got a chair."),
        "skv_goblin": ("Rikkit Fizzwhistle", "goblin", "male", 5, "left", "Do you know what falls in the sea? *Everything* falls in the sea. They've got two hundred years of it in that yard, and they were using it for BALLAST! I've got a cannon. I've got half a Zeppelin. I've got nine left boots from the one ship. I came up on a line with my own sign round my neck, and I've not had a bad day since."),
        "skv_human": ("Ambrose Pell, of Southshore", "human", "male", 24, "right", "I had a wife who said that I'd fish anywhere. I'd like to be able to tell her. It's the drop that gets you, the first time. You let out line, and you let out line, and it's all day, and then it goes slack, and that's the *water*. That's the top of our water. I've sat here and I've caught haddock out of my own bay."),
        "skv_troll": ("Zanjaro, Twice Caught", "troll", "male", 14, "up", "First time, dey t'row me back, I was too small. I fall for a day an' a half, mon, an' I land in de same boat. So I t'ink about dat. I t'ink, 'Zanjaro, dey got no mosquitoes up dere.' So I eat big for one year, an' I go sit in de same place, an' I hold on to de hook."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"skv_racks", "skv_shingle", "skv_fleet", "skv_pier", "skv_high", "skv_yard"}
ELSEWHERE = {
    "skv_racks": ("skarhavn", TW.NPCS["racks"], ("Halla Split-Cod", "kharad", "female", 34, "left", "It's three days on the rack, and then you turn it, and it's three days more. It's four thousand fish. If a raven has one eye out of each then it's four thousand fish that nobody wants looking at them. I've got a stick. They've worked out how long the stick is.")),
    "skv_shingle": ("skarhavn", TW.NPCS["shingle"], ("Arna Wet-Feet", "kharad", "female", 28, "down", "I walk the line at low water. I pick up what's been left. It's mostly rope. Do you see those? Those are footprints, and they're coming *up*. There's no boat. I've followed them back down as far as I dared to go, and they start where the water does.")),
    "skv_fleet": ("skarhavn", TW.NPCS["fleet"], ("Old Mother Runa", "kharad", "female", 24, "right", "We don't burn them and we don't put them in the sea. We build them a boat out of stones, so that it won't go anywhere without them. That's my mother. That's her mother, the long one. I come up and bail them out after the rain. I know that there's no water in it. It's only manners.")),
    "skv_pier": ("skarhavn", TW.NPCS["pier"], ("Bersi Down-Fisher", "kharad", "male", 7, "up", "Don't wriggle! It'll only go in farther. There. That's you off. You weren't on for more than an hour, and I've seen worse. I was after ray. You're not a ray. I'd say that you're under the size, and I'd usually put you straight back, but you've got a hat on, and it always makes me feel bad if they've got a hat on.")),
    "skv_high": ("skarhavn", TW.NPCS["high"], ("Solveig Ram-Caller", "kharad", "female", 13, "down", "They come down to me when I call. They did. It's this air, it's got a prickle to it, and it makes them silly. I got knocked over a wall on Tuesday, and I'm not a small woman. I lay there, and I looked up at all of that sky, and I thought, 'Well, it's a nice day for it.'")),
    "skv_yard": ("skarhavn", TW.NPCS["yard"], ("Liv, Who Quit Skarde", "kharad", "female", 43, "left", "I sorted for him for nine years. You've got a table, and you've got three baskets, and it's 'metal,' and it's 'wood,' and it's 'other.' There was one in 'other' last month that looked up at me. It said, 'Excuse me.' I put my knife down. I've been trying to think of what I'd say to it ever since.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["It's somebody's workshop, and all the tools are your size. There's a kettle on, and there isn't anybody here.", "It's the inside of a boot. It's been here for a good long time, and there's moss on the laces, and a small round window's been cut in the toe.", "The rock's hollow, and you can hear the Drum in here, much closer than you could outside."],
    "behind": ["It's in behind the root, wrapped up in a sail, and the sail's a hundred feet long. It takes you a while.", "Somebody your own size hid this. You know, because it's where you'd have put it."],
    "island": ["There's nothing between you and the end of the sea. You can hear it going over. You find that you've sat down.", "Somebody's left a chair here, and it faces the edge, and there's a fishing rod next to it with no line on."],
}
from tools.skarhavn_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
