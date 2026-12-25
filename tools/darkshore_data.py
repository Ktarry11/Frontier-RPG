"""
Darkshore (13-18), on the north coast of Kalimdor: Darkshore North, Darkshore South, the harbor town of Auberdine, the Lamplit House and two caves. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_darkshore_north.py, handbuilt_home_darkshore_south.py, handbuilt_home_auberdine.py and handbuilt_home_darkshore_deeps.py, the fights are combat/encounters/darkshore.py, the quests are
tools/darkshore_quests.py, and the plan is docs/darkshore_brief.md.

THE STORY. Three years ago a fishing village out of Newfoundland turned up on the south side of Auberdine's harbor, in the fog that it had been standing in at the time. It was ordinary fog. It would've
burned off by noon. It hasn't lifted since. An hour before that, the ferry had gone out to the Tree with sixty-one people on it, and there were three dories out from the village as well, and nobody's
seen any of them. Leander Pike built a horn out of a copper boiler, and he sounds it every four minutes. Last month something answered. The fog's coming up out of Ameth'Aran, where the dead have found
out that they can stand up in it, and one of them walks down the pier every evening to see a druid who's been alone for ten thousand years.

NOBODY KNOWS WHAT BECAME OF THE TREE. They went out to look for it, and they didn't find it, and they didn't find that it wasn't there. Nothing in the zone says more than that.
"""
from tools import handbuilt_home_auberdine as TW

KEY, PREFIX = "darkshore", "dsh"
NORTH, SOUTH, TOWNMAP = "Darkshore North", "Darkshore South", "Auberdine"
HOUSE, FALLS, DEN = "The Lamplit House", "Cliffspring Falls", "Blackwood Den"
PARENT, DEEPS = SOUTH, "handbuilt_home_darkshore_deeps"
PARENTS = {FALLS: NORTH}
OPEN = {NORTH: "handbuilt_home_darkshore_north", SOUTH: "handbuilt_home_darkshore_south", TOWNMAP: "handbuilt_home_auberdine"}
ZONE_LEVELS = {NORTH: [13, 16], SOUTH: [15, 18], TOWNMAP: [13, 16], HOUSE: [16, 18], FALLS: [14, 16], DEN: [15, 17]}
QUEST_MAPS = {}
REWARD_START = 262


def _m(template, lo, hi, sprite, shape, school, names, where=NORTH, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- Darkshore North
    "Shingle Crawler": _m("beast_large", 13, 15, "sea_clambed_crab", "beast", "physical", ["Pinch", "Scuttle", "Hard Shell"]),
    "Moonstalker Prowler": _m("beast_fast", 13, 15, "panther_4", "beast", "physical", ["Claw", "Pounce From the Fog", "Low Growl"]),
    "Thistle Bear": _m("beast_large", 14, 16, "bear_2", "beast", "physical", ["Swipe", "Maul", "Thick Hide"]),
    "Cliffspring Fisher": _m("humanoid_warrior", 14, 16, "fe_naga_raider", "warrior", "frost", ["Spear Thrust", "Cold Net", "Coils Up"]),
    "Dark Strand Cultist": _m("humanoid_caster", 14, 16, "cultist_robed_5", "caster", "shadow", ["Shadow Bolt", "Whispered Curse", "Borrowed Strength"]),
    "The Pale Moonstalker": _m("beast_fast", 16, 16, "cs_mist_prowler", "rare", "physical", ["Silent Claw", "Out of the White", "Gone Again", "Old Hunger"], mult=1.7),
    "Old Limpet-Back": _m("beast_large", 16, 16, "turtle_snapping", "rare", "physical", ["Snap", "Won't Let Go", "Pulls His Head In", "Lies on You"], mult=1.7),
    # ---------------------------------------------------------------- Darkshore South
    "Highborne Shade": _m("undead_caster", 15, 17, "az_ghost_tormented", "caster", "shadow", ["Cold Touch", "Unquiet Wail", "Fades a Little"], SOUTH),
    "Fog Stalker": _m("beast_fast", 15, 17, "cs_mist_lurker", "beast", "frost", ["Bite", "Rises Out of the Road", "Cold Breath"], SOUTH),
    "Raging Grizzly": _m("beast_large", 15, 17, "bear_4", "beast", "physical", ["Rakes You", "Stands Up", "Roar"], SOUTH),
    "Blackwood Warrior": _m("humanoid_warrior", 15, 17, "fw_deadwood_warrior", "warrior", "physical", ["Club", "Shoulder", "War Bark"], SOUTH),
    "Blackwood Shaman": _m("humanoid_caster", 16, 17, "fw_deadwood_shaman", "caster", "nature", ["Lightning", "Thornskin", "Angry Spirits"], SOUTH),
    "Reef Crawler": _m("beast_large", 16, 18, "az_shore_crab", "beast", "physical", ["Big Claw", "Little Claw", "Digs In"], SOUTH),
    "The Lady With the Lamp": _m("undead_caster", 18, 18, "scholo_boss_ghost_lady", "rare", "shadow", ["Holds Up the Lamp", "Follow Me", "Cold Hands", "Leads You Off the Path"], SOUTH, 1.7),
    "Longtooth of the Spit": _m("beast_large", 18, 18, "saber_cat", "rare", "physical", ["Both Teeth", "Sand in Your Eyes", "Drags You Down the Beach", "King of Very Little"], SOUTH, 1.7),
    # ---------------------------------------------------------------- the Lamplit House
    "Servant Who Stayed On": _m("undead_caster", 16, 17, "scholo_ghost_servant", "caster", "shadow", ["Takes Your Coat", "Shows You Out", "Dusts Herself Down"], HOUSE),
    "Guest, Late for Dinner": _m("undead_warrior", 16, 18, "dw_dancing_ghost", "warrior", "physical", ["Sweeps Past You", "Treads on Your Foot", "Fashionably Late"], HOUSE),
    "Watchman of Ameth'Aran": _m("undead_warrior", 16, 18, "az_ghost_guard", "warrior", "physical", ["Glaive", "Who Goes There", "Holds the Door"], HOUSE),
    "Hound of the House": _m("beast_fast", 16, 17, "az_ghost_hound", "beast", "frost", ["Bite", "Good Nose", "Howls Down the Hall"], HOUSE),
    "Lamp-Mist": _m("elemental_caster", 17, 18, "ps_mere_wisp", "caster", "frost", ["Flickers", "Chill", "Burns Up Bright"], HOUSE),
    "Housekeeper Ysille": _m("undead_caster", 16, 16, "az_ghost_handmaiden", "boss", "shadow", ["Tuts at You", "Counts the Silver", "Everything in Its Place"], HOUSE, 2.2),
    "The Evening Choir": _m("undead_caster", 17, 17, "pl_wailing_spirit", "boss", "shadow", ["Low Voices", "High Voices", "All Together"], HOUSE, 2.3),
    "Watch-Captain Theladris": _m("undead_warrior", 17, 17, "az_ghost_noble", "boss", "physical", ["Backhand", "Turns You Around", "Ten Thousand Years on His Feet"], HOUSE, 2.4),
    "The Held Breath": _m("elemental_bruiser", 18, 18, "md_moonwater", "boss", "frost", ["Fills the Room", "Down Your Throat", "Nearly Lets Go"], HOUSE, 2.5),
    "Star-Reader Velanor": _m("undead_caster", 18, 18, "az_ghost_arcanist", "boss", "arcane", ["Falling Star", "Loses His Page", "Saw It Coming"], HOUSE, 2.5),
    # ---------------------------------------------------------------- the caves
    "Weir-Builder": _m("humanoid_warrior", 14, 15, "naga_myrmidon_1", "warrior", "physical", ["Shield Edge", "Trident", "Braces"], FALLS),
    "Cliffspring Diver": _m("humanoid_rogue", 14, 16, "naga_warrior", "warrior", "frost", ["Both Blades", "Slips Under", "Up Behind You"], FALLS),
    "Lady Vesthra of the Weir": _m("humanoid_caster", 16, 16, "fe_naga_priestess", "boss", "frost", ["Water Bolt", "Turns the Stream on You", "Mends Her Scales"], FALLS, 2.2),
    "Blackwood Den-Guard": _m("humanoid_warrior", 15, 16, "fw_deadwood_watcher", "warrior", "physical", ["Spear Butt", "Shove", "Calls the Others"], DEN),
    "Sleepless Pathfinder": _m("humanoid_rogue", 15, 17, "fw_deadwood_pathfinder", "warrior", "physical", ["Swings Wild", "Bites", "Can't Stand Still"], DEN),
    "Den-Mother Urshka": _m("humanoid_warrior", 17, 17, "fw_deadwood_alpha", "boss", "physical", ["Cuffs You", "Roars in Your Face", "Won't Lie Down"], DEN, 2.3),
}
HEAVY = {"Housekeeper Ysille": "Slams Every Shutter", "The Evening Choir": "The Long Note", "Watch-Captain Theladris": "Overhand Cut", "The Held Breath": "All the Weight of the Well", "Star-Reader Velanor": "The Sky Falls In", "Lady Vesthra of the Weir": "Opens the Weir", "Den-Mother Urshka": "Both Paws"}
HEROIC_ONLY = ("Star-Reader Velanor",)
TABLES = {
    NORTH: {"open_zone": {"Moonstalker Prowler": 4, "Thistle Bear": 3}, "subzones": {
        "Mist's Edge": {"Moonstalker Prowler": 6, "Thistle Bear": 3, "The Pale Moonstalker": 0}, "Bashal'Aran": {"Dark Strand Cultist": 8}, "The Long Strand": {"Shingle Crawler": 8, "Old Limpet-Back": 0}, "Cliffspring River": {"Cliffspring Fisher": 6, "Moonstalker Prowler": 3},
        "Keeper's Point": {"Shingle Crawler": 5}, "The Mistwood": {"Thistle Bear": 6, "Moonstalker Prowler": 4}, "Drowned Bay": {"Shingle Crawler": 7}}},
    SOUTH: {"open_zone": {"Raging Grizzly": 4, "Fog Stalker": 3}, "subzones": {
        "The Causeway": {"Fog Stalker": 5, "Raging Grizzly": 4}, "Ameth'Aran": {"Highborne Shade": 8, "Fog Stalker": 2, "The Lady With the Lamp": 0}, "The Drowned Quay": {"Reef Crawler": 5, "Highborne Shade": 3}, "Wildbend River": {"Raging Grizzly": 6, "Fog Stalker": 2}, "The Grove": None,
        "The Long Spit": {"Reef Crawler": 8, "Longtooth of the Spit": 0}, "Blackwood Hollow": {"Blackwood Warrior": 5, "Blackwood Shaman": 4}, "Twilight Shore": {"Reef Crawler": 5, "Raging Grizzly": 3}}},
    TOWNMAP: {"open_zone": {}, "subzones": {"The Long Pier": None, "Lampside": None, "Little Mercy": None, "The Square": None}},
}
_N = {"ore_copper": 3, "ore_tin": 5, "herb_silverleaf": 3, "herb_peacebloom": 3, "herb_mageroyal": 3, "herb_briarthorn": 3, "wood_ashwood": 6}
_FISH = {"slots": 9, "active_percent": 0.6, "table": {"fish_smallfish": 3, "fish_bristle_whisker_catfish": 2}}
NODES = {"darkshore_north": {"slots": 26, "active_percent": 0.45, "table": _N}, "darkshore_south": {"slots": 26, "active_percent": 0.45, "table": {**_N, "ore_copper": 1, "ore_tin": 7}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Pale Moonstalker": [("White Cat's Mantle", "back", "of the Monkey", _a("cloth"), A), ("Claw Out of the Fog", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Moonstalker-Hide Gloves", "hands", "of the Tiger", _a("leather"), A), ("Eye That Saw You First", "neck", "of the Hunt", None, A)],
    "Old Limpet-Back": [("Barnacled Shell Shield", "off_hand", "of the Defender", _w("shield"), S), ("Shellback Girdle", "waist", "of the Eagle", _a("mail"), Y), ("Beak-Nipped Boots", "feet", "of the Champion", _a("plate"), S), ("Grey Pearl of the Strand", "ring", "of the Restorer", None, H)],
    "The Lady With the Lamp": [("Lamp She Carried", "off_hand", "of the Prophet", None, H), ("Gown of a Very Old Fashion", "chest", "of the Invoker", _a("cloth"), I), ("Night-Glass Wand", "ranged", "of the Sorcerer", _w("wand"), I), ("Slippers That Leave No Print", "feet", "of the Restorer", _a("cloth"), H)],
    "Longtooth of the Spit": [("Longtooth's Longer Tooth", "main_hand", "of the Hunt", _w("dagger"), A), ("Salt-Matted Pelt", "shoulder", "of the Monkey", _a("leather"), A), ("Sand-Scoured Greaves", "legs", "of the Defender", _a("plate"), S), ("King of the Beach", "ring", "of the Champion", None, S)],
    "Housekeeper Ysille": [("Apron With the Keys Still On", "waist", "of the Restorer", _a("cloth"), H), ("Carving Knife of the Great House", "main_hand", "of the Monkey", _w("dagger"), A), ("Tray for the Good Glasses", "off_hand", "of the Eagle", _w("shield"), X), ("White Cotton Gloves", "hands", "of the Sorcerer", _a("cloth"), I)],
    "The Evening Choir": [("Hood of the Second Row", "head", "of the Prophet", _a("cloth"), H), ("Conductor's Baton", "ranged", "of the Invoker", _w("wand"), I), ("Folded Song, Never Finished", "neck", "of the Restorer", None, H), ("Choir-Stall Leggings", "legs", "of the Eagle", _a("mail"), Y)],
    "Watch-Captain Theladris": [("Theladris's Moon Glaive", "two_hand", "of the Champion", _w("polearm"), S), ("Breastplate of the Last Watch", "chest", "of the Defender", _a("plate"), S), ("Watchman's Spaulders", "shoulder", "of the Hunt", _a("mail"), A), ("Doorkeeper's Boots", "feet", "of the Tiger", _a("leather"), A)],
    "The Held Breath": [("Staff of the Drawn Breath", "two_hand", "of the Restorer", _w("staff"), H), ("Moonwell-Soaked Bracers", "wrist", "of the Eagle", _a("mail"), Y), ("Cold Iron of Ameth'Aran", "main_hand", "of the Champion", _w("sword_1h"), S), ("Fog in a Ring of Glass", "ring", "of the Sorcerer", None, I)],
    "Star-Reader Velanor": [("Chart of a Sky That's Gone", "off_hand", "of the Invoker", _w("tome"), I), ("Star-Reader's Long Coat", "chest", "of the Monkey", _a("leather"), A), ("Lens-Grinder's Bow", "ranged", "of the Hunt", _w("bow"), A), ("Observatory Key", "neck", "of the Prophet", None, H)],
    "Lady Vesthra of the Weir": [("Coral Crook of the Weir", "two_hand", "of the Invoker", _w("staff"), I), ("Fishscale Wraps", "wrist", "of the Tiger", _a("leather"), A), ("Weir-Stake", "main_hand", "of the Champion", _w("mace_1h"), S), ("Vesthra's Tide-Beads", "neck", "of the Restorer", None, H)],
    "Den-Mother Urshka": [("Urshka's Bone Totem", "off_hand", "of the Restorer", None, H), ("Leaf-Lined Leggings", "legs", "of the Monkey", _a("leather"), A), ("Den-Mother's Heavy Paw", "two_hand", "of the Champion", _w("mace_2h"), S), ("Winter Pelt of the Blackwood", "back", "of the Defender", _a("cloth"), S)],
}
LORE = {
    HOUSE: "Ameth'Aran went into the ground in one night, with the lamps lit and dinner on. The great house went down whole. Nobody in it ever had the time to find out that they were dead, and then a fog came, and they got up and carried on.",
    FALLS: "The Cliffspring used to come down off the mountain so hard that you could hear it from the harbor. There's half as much of it now. Somebody's built a wall across the inside of the hill, a stone at a time, and she's keeping the other half for herself.",
    DEN: "The Blackwood sleep the winter through, and they've done it for longer than there've been elves on this coast. This is the third winter that they haven't slept. You can hear them walking up and down in there.",
    "Housekeeper Ysille": "She'd forty rooms to see to, and there was a party that night, and the shutters were banging. She's still going around after them. She'd like to know who let you in with those boots on.",
    "The Evening Choir": "There were nine of them, and they sang on the balcony when the lamps were lit. They'd got to the last page. They've been holding on to the one note for ten thousand years, and they can hear that somebody's flat.",
    "Watch-Captain Theladris": "He was told that nobody was to go down to the well until the mistress said so. She never said so. He's a careful man, and he's turned away a great many people, and he's never sat down.",
    "The Held Breath": "When the ground opened, everybody in the house breathed in. It's down here still. It got into the well, and it's been let out a little bit at a time ever since the fog came, so as to keep them all standing.",
    "Star-Reader Velanor": "He'd seen it in the sky a week before, and he'd checked his sums, and he'd gone down to dinner and not liked to say. He's gone back up to check them again.",
    "Lady Vesthra of the Weir": "She came up the river from the sea to look for something that she'd lost, and she found that if you stop water, people will come and ask you for it. It's the first time that anybody's ever asked her for anything.",
    "Den-Mother Urshka": "There are forty cubs in that hill, and she's carried every one of them to bed since the leaves came down, and every one of them's got up again. She hasn't slept herself for three years. She thinks that you've come to wake them.",
}
TOWN = dict(
    map=TW, inn="dsh_innkeeper", trainers={"dsh_nan": ["cooking", "fishing"], "dsh_herbs": ["herbalism", "alchemy"], "dsh_smith": ["blacksmithing", "mining"], "dsh_tailor": ["leatherworking", "skinning"]},
    box=("mailbox_dsh_innkeeper", (78, 72), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's got a lamp on it, and there's a slate that says when the next boat might be."),
    vendors={
        "dsh_innkeeper": ("Innkeeper Mona Careen", "human", "female", 43, "down", 14, False, ["meal_trailbread", "drink_barley_beer", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "Come in out of that, you're soaked to the bone. I'll put a drop of tea in you first, and then you can tell me who you belong to. I can bind your hearth here if you like. There's always a light on, and I've got a bad hip, so I'm always up."),
        "dsh_shop": ("Gus Hiscock", "human", "male", 41, "right", 14, False, ["healing_potion_standard", "mana_potion_standard", "clasped_traveling_bag", "parchment", "vial_empty", "whetstone", "flux_weak", "coal"],
                     "Hiscock, my son. H, I, S. You can laugh, they all do, the elves had to have it explained to them. I've got potions, I've got bags, and I've got eleven pairs of left boots. If you know anybody who's looking for those, then you send him to me."),
    },
    people={
        "dsh_smith": ("Delanar Nightforge", "night_elf", "male", 2, "down", "I made glaives for four thousand years. Then a man came across the harbor and asked if I could mend a kettle. I've mended all of their kettles now. I find that I sleep better."),
        "dsh_horn": ("Leander Pike", "human", "male", 32, "left", "Hold your ears a minute. There she goes. It's four minutes between, and it's a long one, so they'll know that it's us and not some ship. I made her out of the boiler from the fish plant. She's not much to look at, but they heard her in Ashenvale."),
        "dsh_harbor": ("Harbormistress Shaldra Mistvale", "night_elf", "female", 4, "down", "The Silverwake left this pier at dawn, on a clear morning, with sixty-one people aboard. I wrote it in the book. There's a line next to it for the hour that she came back. I've ruled that line again four times, because the ink fades."),
        "dsh_druid": ("Cerellean Whiteclaw", "night_elf", "male", 6, "left", "I come down here in the evenings. It's a pleasant walk, and the water's quiet. I'd take it as a kindness if you'd leave the last bench free. I'm expecting someone."),
        "dsh_nan": ("Nan Bride Tobin", "human", "female", 55, "down", "Sit yourself down there, duckie, and don't mind the cat. You'll have a bit of fish. I know that you said you're not hungry. I didn't ask you if you were hungry, did I now?"),
        "dsh_herbs": ("Alanndra Fernsong", "night_elf", "female", 9, "right", "Things that love the sun have done badly here. Things that love the dark have done rather well. I've had to throw out nine hundred years of notes and start again, and I'll tell you a secret, it's the most fun that I've had since I was young."),
        "dsh_sentinel": ("Sentinel Vaelis Thornbow", "night_elf", "female", 1, "right", "You're not on my list, and you're not a deer, so I expect that you came on the boat. You may pass. I'd stay on the road when you're through the gate. The cats have found out that we can't see them either."),
        "dsh_boat": ("Captain Fizzek Brine", "goblin", "male", 8, "down", "That's the Ratchet run, twice a day, and I do it by ear! I listen for the horn, I point the pointy end at it, and I shut my eyes. I've only hit the pier the four times. You want to go back, then you just step on."),
        "dsh_priest": ("Sister Aquinne Moonlight", "night_elf", "female", 7, "down", "The well still shines, if you put your face close to it. I tell people that she can see us through any amount of fog. I believe it, too, on most days. On the other days I polish the lamps."),
        "dsh_tailor": ("Perpetua Quill", "human", "female", 30, "left", "I do sails, I do boots, and I do oilskins. There's always work for a woman who can put a needle through wet leather. I'd a job lined up in Toronto, you know. I was going on the Thursday."),
        "dsh_oldman": ("Uncle Ambrose Tobin", "human", "male", 60, "down", "I've seen fog, my love. I've seen fog that you could cut up and salt. In all my life I never knew one that went past dinner time. This one came in with us on the Tuesday, and I'd said to them, 'She'll burn off by noon.' I'd like to have a word with whoever's got the noon."),
        "dsh_lamps": ("Faelis the Lamplighter", "night_elf", "female", 5, "down", "There are thirty-one lamps in the town, and I light them all twice a day, since nobody can tell anymore which end of it's the night. The people across the harbor brought me a cake when I'd finished. I've never been brought a cake before."),
        "dsh_grocer": ("Bartley Snook", "human", "male", 47, "left", "I play the accordion, and I sing a bit, and I get paid in fish. The elves come over on a Saturday now. They stood at the back for a year, looking like a funeral. You should've been here the night that one of them asked for another."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"dsh_grove", "dsh_scholar"}
ELSEWHERE = {
    "dsh_light": ("darkshore_north", (44, 111), ("Keeper Naelin Duskwatch", "night_elf", "male", 3, "left", "You've come a long way out to look at a dark lamp. I've kept this light since before your people had boats, and I've never lost a ship. I don't count the Silverwake. I don't count her because I don't know yet.")),
    "dsh_bones": ("darkshore_north", (70, 62), ("Uda Stillwater", "tauren", "female", 3, "left", "Walk softly, little one. They aren't sleeping, but it's manners. Every one of these swam past a hundred beaches to die on this one, and nobody's ever been able to tell me why. I stay with them so that they've got some company while I think about it.")),
    "dsh_ranger": ("darkshore_north", (92, 33), ("Ranger Kelanis Swiftbow", "night_elf", "female", 8, "down", "Stand still for a moment. There. She's gone. That was a moonstalker, about nine paces behind you, and she's been there since the bridge. I didn't want to say so until she'd made up her mind.")),
    "dsh_salvage": ("darkshore_north", (72, 188), ("Wince Pardy, Beachcomber", "human", "male", 23, "left", "Wincenty, if you're writing it down. Wince if you're buying. There's boats come ashore here that nobody was ever in, and there's boats that somebody was. You learn to have a look at the seats.")),
    "dsh_gauge": ("darkshore_north", (103, 97), ("Tibbet Sprocketwell", "gnome", "female", 4, "left", "Shh, I'm counting a river! I've got a stick with marks on it, and I put it in at the same place every morning, and I write down where it's wet to. That's science. Everybody thinks that it's a good deal more complicated than that.")),
    "dsh_grove": ("darkshore_south", (118, 149), ("Thaelan Rootspeaker", "night_elf", "male", 0, "down", "You're the first one in a week to come down that road and not be a bear. Sit by the fire. The old tree's asleep, and I'd be glad if we let it alone. It had a bad night. We've all had rather a lot of them.")),
    "dsh_scholar": ("darkshore_south", (107, 151), ("Dr. Inês Carvalho", "human", "female", 26, "right", "I've spent fifteen years digging up people who couldn't answer a question. Now I've got a whole town of them, and they come up to me and say 'Good evening', and I can't think of one thing to ask. I had a list! I had such a good list.")),
    "dsh_anaya": ("darkshore_south", (131, 68), ("Anaya Dawnrunner", "echo", "female", 0, "down", "Good evening. Forgive me, I'd offer you a chair, but I'm not certain that there's been one here for some time. You're warm, aren't you? You can feel it from here. It's like standing next to a window.")),
    "dsh_bear": ("darkshore_south", (138, 178), ("Moss-Ear, Who Talks", "furbolg", "male", 2, "right", "You not run? Good. Moss-Ear not chase. Moss-Ear is tired. All Blackwood is tired. When you are tired you hit things, and you do not know why you hit them, and then you look, and it was your cousin.")),
    "dsh_scout": ("darkshore_south", (96, 206), ("Scout Rakha Splitlip", "orc", "female", 5, "left", "I walked up from Ashenvale to see what the elves were hiding behind all this. It's nothing. It's weather. I've sat here for nine days watching nothing, and I'll be honest with you, it's the best posting that I've ever had.")),
    "dsh_declan": ("orgrimmar", (88, 57), ("Declan Pike", "human", "male", 24, "down", "You want a stew? It's boar, and it's boar tomorrow as well. I had a head like a hammer when I got here, and I'd a mouth on me, and they gave me a ladle. I've been stirring ever since. It's better than what I had coming.")),
}
FACTIONS = {k: "feathermoon_sentinels" for k in ("dsh_harbor", "dsh_druid", "dsh_herbs", "dsh_sentinel", "dsh_priest", "dsh_light", "dsh_ranger", "dsh_grove", "dsh_anaya")}
DEFAULT_FACTION = "orgrimmar"
CACHES = {NORTH: (4, 15), SOUTH: (4, 17)}
FOUND = {
    "glade": ["The fog's thin here, and there's a bit of actual sun on the grass. Somebody's had the same idea. They've left a folded coat.", "There's a ring of flat stones, and moss on all of them but one, and that one's still warm.", "Somebody's tied a strip of blue cloth to a branch so that they could find it again, and then they never did."],
    "behind": ["It's down in behind the roots, wrapped up in an oilskin with a good knot.", "It's been pushed in as far as an arm would go. It was a longer arm than yours."],
    "island": ["You can't see the shore from here. You can hear the horn, though, and you can work it out from that. So did whoever left this.", "There's one set of prints in the shingle, and they come up out of the water, and they don't go back."],
}
from tools.darkshore_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
