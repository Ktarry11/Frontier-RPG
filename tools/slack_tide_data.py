"""
The Slack Tide (42-44) and the Thunderhead (44-46), in the sky off Caelora, with the town of Slackwater, the Office of Tomorrow's Weather and two caves. Read by tools/levelling_zone.py; the
maps are tools/handbuilt_home_slack_tide.py, handbuilt_home_thunderhead.py and handbuilt_home_slack_tide_deeps.py, the fights are combat/encounters/slack_tide.py, the quests are
tools/slack_tide_quests.py, and the plan is docs/slack_tide_brief.md.

THE STORY. There's a beach up here, and the tide's made of cloud. It comes in twice a day, and it brings the rain, and the fish, and whatever's been lost off a boat. It went out nine days ago.
In the cloud next door there's an office where they decide tomorrow's weather. They've got a new Director, and she's kind, and she can't bear to give anybody bad news. So it's been fine. It's
been fine for nine days, and it's going to be fine tomorrow. All the rain that ought to have fallen has been put in a drawer, and the drawer won't shut.
"""
from tools import handbuilt_home_slack_tide as TW

KEY, PREFIX = "slack_tide", "slk"
TIDE, HEAD = "The Slack Tide", "The Thunderhead"
OFFICE, PUDDLE, STILL = "The Weather House", "The Puddle", "The Still Middle"
PARENT, DEEPS = HEAD, "handbuilt_home_slack_tide_deeps"
PARENTS = {PUDDLE: TIDE}
OPEN = {TIDE: "handbuilt_home_slack_tide", HEAD: "handbuilt_home_thunderhead"}
ZONE_LEVELS = {TIDE: [42, 44], HEAD: [44, 46], OFFICE: [44, 46], PUDDLE: [42, 44], STILL: [44, 46]}
QUEST_MAPS = {}
REWARD_START = 97


def _m(template, lo, hi, sprite, shape, school, names, where=TIDE, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Slack Tide
    "Stranded Sky Crab": _m("beast_large", 42, 43, "sk_sky_crab", "beast", "physical", ["Nips at Your Laces", "Digs In", "Can't Find the Water"]),
    "Dry-Throated Gull": _m("beast_fast", 42, 43, "cs_stormcrest_gull", "beast", "physical", ["Pecks for a Drink", "Screeches", "Goes for Your Flask"]),
    "Beached Ray": _m("beast_large", 42, 44, "sk_sky_ray", "beast", "nature", ["Slaps the Sand", "Barb", "Lies on You"]),
    "Tide-Line Scavenger": _m("humanoid_rogue", 42, 44, "cs_salvage_bandit", "warrior", "physical", ["Hooked Stick", "I Saw It First", "Sand in Your Face"]),
    "Cloud Sheep, Shrinking": _m("beast_large", 43, 44, "sk_cloud_sheep", "beast", "physical", ["Soft Butt", "Harder Butt", "Evaporates a Bit"]),
    "Walking Topsoil": _m("elemental_caster", 43, 44, "elemental_air_3", "caster", "nature", ["Grit", "Up Your Trouser Leg", "Round and Round"]),
    "Old Barnacle-Back": _m("beast_large", 44, 44, "sun_wreck_crab", "rare", "physical", ["Big Claw, Slowly", "Sits on the Anchor", "Won't Be Told", "Buries the Boat"], mult=1.7),
    "The Fish That Stayed Out": _m("beast_large", 44, 44, "sk_sky_eel", "rare", "nature", ["Flops", "Flops at You", "Swims Through the Air, Nearly", "It's Only a Bit Further"], mult=1.7),
    # ---------------------------------------------------------------- the Thunderhead
    "Unfiled Squall": _m("elemental_caster", 44, 45, "elemental_air_1", "caster", "frost", ["Sudden", "Sideways Rain", "Inside Out Goes Your Umbrella"], HEAD),
    "Rumble": _m("elemental_bruiser", 44, 46, "sk_storm_elemental", "bruiser", "nature", ["Low One", "Lower One", "You Feel It in Your Teeth"], HEAD),
    "Billow Wolf": _m("beast_fast", 44, 45, "sk_cloud_wolf", "beast", "frost", ["Cold Nose", "Colder Teeth", "Isn't Quite There"], HEAD),
    "Fork, Looking for a Tree": _m("elemental_caster", 45, 46, "sk_lightning_elemental", "caster", "nature", ["Shortest Way Down", "Twice in the Same Place", "Crackle"], HEAD),
    "Fair-Weather Warden": _m("humanoid_warrior", 44, 46, "ae_warden", "warrior", "physical", ["Parasol", "Please Enjoy the Sunshine", "Escorts You to a Deckchair"], HEAD),
    "Hail, by the Sack": _m("elemental_bruiser", 45, 46, "sk_crystal_elemental", "bruiser", "frost", ["Pea-Sized", "Egg-Sized", "As Big as Your Fist"], HEAD),
    "The Drizzle That Never Got Its Chance": _m("elemental_caster", 46, 46, "md_moonwater", "rare", "frost", ["Spits a Bit", "Works Itself Up", "Really Comes Down", "Sorry, Sorry"], HEAD, 1.7),
    "Warden-Captain Solace Bright": _m("humanoid_warrior", 46, 46, "ae_officer", "rare", "holy", ["Very Shiny Boots", "Nothing to See Here", "Blinding Smile", "Move Along Into the Shade"], HEAD, 1.7),
    # ---------------------------------------------------------------- the Office
    "Clerk With Good News": _m("humanoid_caster", 44, 45, "ae_scholar", "caster", "holy", ["Good Morning", "And Isn't It Lovely", "Stamps Your Hand"], OFFICE),
    "Bit of Drizzle": _m("elemental_caster", 44, 45, "cs_water_wisp", "caster", "frost", ["Spot of Wet", "Down Your Neck", "Sets In for the Day"], OFFICE),
    "Gust in a Hurry": _m("elemental_caster", 44, 45, "cs_wind_sprite", "caster", "nature", ["There Go Your Papers", "Slams the Door", "Late for a Kite"], OFFICE),
    "Thunder, Filed": _m("elemental_bruiser", 45, 46, "sk_hollow_storm", "bruiser", "nature", ["Muffled Boom", "Rattles the Drawer", "Under 'T'"], OFFICE),
    "Sunbeam, On Duty": _m("elemental_caster", 45, 46, "cs_fallen_starlight", "caster", "fire", ["Right in Your Eyes", "Catches Your Neck", "Double Shift"], OFFICE),
    "Apology Slip": _m("beast_fast", 44, 46, "cs_quillwing", "beast", "physical", ["Paper Edge", "We Regret", "Flutters in Your Face"], OFFICE),
    "Scattered Showers": _m("elemental_caster", 44, 44, "cs_water_wisp", "boss", "frost", ["Here", "And Over There", "Not Where You Were Looking"], OFFICE, 2.4),
    "The Cold Front": _m("humanoid_warrior", 45, 45, "rl_rime_king", "boss", "physical", ["Shoulder, Very Cold", "Moves In From the West", "Doesn't Take His Coat Off"], OFFICE, 2.5),
    "The Forecaster, Who's Never Wrong": _m("humanoid_caster", 45, 45, "ae_sage", "boss", "holy", ["Pointer", "As You Can See Here", "Taps the Map"], OFFICE, 2.5),
    "Director Fayre, Who Only Does Fine": _m("humanoid_caster", 46, 46, "cs_ring_matron", "boss", "holy", ["Lovely Warm Hand", "Now, Now", "Let's Look on the Bright Side"], OFFICE, 2.7),
    "Red Sky in the Morning": _m("elemental_bruiser", 46, 46, "di_firesworn_guard", "boss", "fire", ["First Light", "Red All Over", "All the Way Across"], OFFICE, 2.6),
    # ---------------------------------------------------------------- the caves
    "Puddle-Jumper": _m("beast_fast", 42, 43, "cs_glow_toad", "beast", "nature", ["Splash", "Lands on Your Foot", "Splash Again"], PUDDLE),
    "Last Wisp of the Tide": _m("elemental_caster", 42, 44, "sk_fading_wisp", "caster", "frost", ["Damp Hand", "Thins Out", "Hangs On to You"], PUDDLE),
    "The Last Bit of the Tide": _m("elemental_bruiser", 44, 44, "sk_cloud_elemental", "boss", "frost", ["Rolls Over You", "Back Against the Wall", "Leaves You Something It Found"], PUDDLE, 2.4),
    "Eyewall Rider": _m("humanoid_ranged", 44, 45, "vy_wind_archer", "warrior", "physical", ["Shoots Round the Corner", "Tailwind", "Whoops at You"], STILL),
    "Outer Wind": _m("elemental_bruiser", 44, 46, "elemental_air_2", "bruiser", "nature", ["Whole Roof Tile", "Leans on You", "Never Lets Up"], STILL),
    "Perfectly Calm": _m("elemental_caster", 46, 46, "cv_last_wind", "boss", "nature", ["Breathes Out", "Not a Leaf Stirs", "Tidies Your Hair"], STILL, 2.5),
}
HEAVY = {"Scattered Showers": "Heavy at Times", "The Cold Front": "Sits Down on the Whole Valley", "The Forecaster, Who's Never Wrong": "Turns Over the Chart", "Director Fayre, Who Only Does Fine": "Not Another Word About It", "Red Sky in the Morning": "Sets Light to the Horizon",
         "The Last Bit of the Tide": "Comes In All at Once", "Perfectly Calm": "And Then It Isn't"}
HEROIC_ONLY = ("Red Sky in the Morning",)
TABLES = {
    TIDE: {"open_zone": {"Stranded Sky Crab": 4, "Dry-Throated Gull": 4, "Beached Ray": 2}, "subzones": {
        "Slackwater": None, "The West Point": {"Stranded Sky Crab": 5, "Dry-Throated Gull": 3}, "The Boat Meadow": {"Cloud Sheep, Shrinking": 6, "Dry-Throated Gull": 2}, "The Puddle Field": {"Dry-Throated Gull": 5, "Cloud Sheep, Shrinking": 3}, "Rainless": {"Walking Topsoil": 6, "Dry-Throated Gull": 2},
        "The Bell Sands": {"Tide-Line Scavenger": 6, "Beached Ray": 3, "Old Barnacle-Back": 0}, "The Long Hem": {"Beached Ray": 5, "Stranded Sky Crab": 4}, "The Skerries": {"Tide-Line Scavenger": 5, "Beached Ray": 4, "The Fish That Stayed Out": 0}}},
    HEAD: {"open_zone": {"Unfiled Squall": 4, "Billow Wolf": 3, "Rumble": 3}, "subzones": {
        "The Low Billows": {"Unfiled Squall": 5, "Billow Wolf": 4}, "The Filing": {"Rumble": 5, "Hail, by the Sack": 4}, "The Sulk": {"Fork, Looking for a Tree": 5, "Rumble": 4, "The Drizzle That Never Got Its Chance": 0}, "The Updraft": {"Unfiled Squall": 5, "Fork, Looking for a Tree": 3},
        "The Long Shelf": {"Billow Wolf": 6, "Hail, by the Sack": 3}, "The Forecourt": {"Fair-Weather Warden": 7}, "The Leading Edge": {"Fair-Weather Warden": 5, "Billow Wolf": 3, "Warden-Captain Solace Bright": 0}}},
}
_N = {"herb_khadgar": 3, "herb_purple_lotus": 3, "herb_fadeleaf": 3, "ore_mithril": 4, "ore_truesilver": 2, "ore_gold": 1, "ore_coal": 1}
NODES = {"slack_tide": {"slots": 22, "active_percent": 0.42, "table": _N}, "thunderhead": {"slots": 24, "active_percent": 0.42, "table": {**_N, "ore_truesilver": 3}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Barnacle-Back": [("Shield With Lodgers", "off_hand", "of the Defender", _w("shield"), S), ("Anchor-Chain Belt", "waist", "of the Champion", _a("plate"), S), ("Tide-Line Ring", "ring", "of the Prophet", None, H), ("Crab-Walker Boots", "feet", "of the Monkey", _a("leather"), A)],
    "The Fish That Stayed Out": [("Cloudfin Wrap", "back", "of the Restorer", _a("cloth"), H), ("Eelskin Leggings of the Far Bank", "legs", "of the Tiger", _a("leather"), A), ("Hook It Spat Out", "main_hand", "of the Hunt", _w("dagger"), A), ("Scale From the Dry Side", "neck", "of the Invoker", None, I)],
    "The Drizzle That Never Got Its Chance": [("Robe That's Always a Bit Damp", "chest", "of the Prophet", _a("cloth"), H), ("Rain Stick", "two_hand", "of the Sorcerer", _w("staff"), I), ("Dripping Pauldrons", "shoulder", "of the Eagle", _a("mail"), Y), ("Apologetic Little Bell", "off_hand", "of the Restorer", None, H)],
    "Warden-Captain Solace Bright": [("Solace's Shining Breastplate", "chest", "of the Champion", _a("plate"), S), ("Regulation Parasol", "two_hand", "of the Tiger", _w("polearm"), A), ("Dress Whites, Dazzling", "legs", "of the Defender", _a("plate"), S), ("Tinted Eyeglass", "neck", "of the Monkey", None, A)],
    "Scattered Showers": [("Umbrella Stand Shield", "off_hand", "of the Eagle", _w("shield"), X), ("Squelching Slippers", "feet", "of the Invoker", _a("cloth"), I), ("Drip-Catcher's Gloves", "hands", "of the Hunt", _a("mail"), A), ("Puddle in a Ring", "ring", "of the Restorer", None, H)],
    "The Cold Front": [("Icicle Off the North Side", "main_hand", "of the Champion", _w("sword_1h"), S), ("Greatcoat of the First Frost", "back", "of the Defender", _a("cloth"), S), ("Cold-Shoulder Plates", "shoulder", "of the Champion", _a("plate"), S), ("Mittens of the West Wind", "hands", "of the Monkey", _a("leather"), A)],
    "The Forecaster, Who's Never Wrong": [("Pointer of Total Confidence", "ranged", "of the Sorcerer", _w("wand"), I), ("Map of Somewhere Sunny", "off_hand", "of the Invoker", _w("tome"), I), ("Hat He Didn't Think He'd Need", "head", "of the Prophet", _a("cloth"), H), ("Wet Trousers of the Expert", "legs", "of the Hunt", _a("mail"), A)],
    "Director Fayre, Who Only Does Fine": [("Fayre's Sunday Gown", "chest", "of the Sorcerer", _a("cloth"), I), ("Lovely Day Mace", "main_hand", "of the Restorer", _w("mace_1h"), H), ("Smile That Won't Come Off", "head", "of the Tiger", _a("leather"), A), ("Director's Gilt Greaves", "legs", "of the Eagle", _a("plate"), X)],
    "Red Sky in the Morning": [("Shepherd's Warning", "two_hand", "of the Champion", _w("axe_2h"), S), ("Horizon, Folded", "back", "of the Invoker", _a("cloth"), I), ("Dawn-Struck Hauberk", "chest", "of the Hunt", _a("mail"), A), ("Ember of the Early Shift", "neck", "of the Prophet", None, H)],
    "The Last Bit of the Tide": [("Cloud You Can Wear", "chest", "of the Restorer", _a("cloth"), H), ("Something It Found on the Beach", "ring", "of the Champion", None, S), ("Wading Boots of the Ebb", "feet", "of the Defender", _a("plate"), S), ("Longshore Bow", "ranged", "of the Tiger", _w("bow"), A)],
    "Perfectly Calm": [("Quiet Blade", "main_hand", "of the Monkey", _w("sword_1h"), A), ("Unruffled Cowl", "head", "of the Sorcerer", _a("cloth"), I), ("Deckchair, Collapsed", "off_hand", "of the Defender", _w("shield"), S), ("Bracers With Not a Hair Out of Place", "wrist", "of the Eagle", _a("mail"), Y)],
}
LORE = {
    OFFICE: "People think that it's a forecast, but it's an order. The giants built this house, up in the cloud, before there was anybody to get wet. Somebody writes 'Tomorrow: Rain' on a card, and hangs it out of the window, and the sky does what it's told. It's always worked that way.",
    PUDDLE: "When the tide went out, one bit of it didn't get away in time. It ran in here, and it's got its back to the wall. It's been here for nine days, and it's getting smaller, and it thinks that everybody's come to drink it.",
    STILL: "A storm's got to have a middle, and nothing's allowed to happen in it. The rest of the wind goes round and round the outside and never gets a rest. They've put a chair in. Nobody's ever been brave enough to sit down.",
    "Scattered Showers": "They aren't one thing. They're about nine things, and none of them can agree where to be. They were told to wait in this room until they were wanted. They've been over every inch of it, one corner at a time.",
    "The Cold Front": "He was due on the Tuesday, and he'd packed. He's sat out here in his coat with his bag on his knees for nine days, and every morning a nice young woman comes and tells him that it won't be today. He's started to take it personally.",
    "The Forecaster, Who's Never Wrong": "He's never been wrong. He used to be wrong about a third of the time, and he was good at it, and people brought him cakes. Now whatever he says is what happens. He's got no idea any more what the weather would've done if he'd left it alone.",
    "Director Fayre, Who Only Does Fine": "On her first day she opened the letters. There was one from a girl whose wedding got rained on. She cried for an hour, and then she got out her pen, and she promised herself that nobody would ever have to write a letter like that again.",
    "Red Sky in the Morning": "There's one card that they keep in a glass box, and it only ever says the one thing. It's to go up when it's already too late. It's been trying to get somebody's attention for a week.",
    "The Last Bit of the Tide": "It's got a boot, and two oars, and a bell, and a very small shoe. It was going to put them all on the beach, the way that it always does. Then the rest of it went away. It's kept hold of them. It doesn't know what else to do.",
    "Perfectly Calm": "She's very nice. She'll ask you to sit down. She's got the whole storm going round her on the end of a string, and she's never raised her voice, and you don't want to be there on the day that she does.",
}
TOWN = dict(
    map=TW, inn="slk_innkeeper", trainers={"slk_cook": ["cooking"], "slk_net": ["tailoring"], "slk_boats": ["woodworking"], "slk_kite": ["leatherworking"]},
    box=("mailbox_slk_innkeeper", (90, 78), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's full of sand. Somebody's stuck a little flag in the top of it."),
    vendors={
        "slk_innkeeper": ("Innkeeper Corla Venn", "aetherian", "female", 2, "down", 43, False, ["meal_kodo_ribs", "drink_birch_wine", "hunters_brace_platter", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "There's a bed, and I can bind your hearth to it, and there's ale. There isn't any water. I never thought that I'd say that. I've got a sign up that says 'Please Don't Bathe', and I had to climb over nine days' worth of crab to hang it."),
        "slk_shop": ("Barrett Quill, Dry Goods", "human", "male", 33, "down", 43, False, ["healing_potion_mega", "mana_potion_mega", "broadhead_arrows", "quarrel_bolts", "parchment", "vial_empty", "beast_lure"],
                     "It says 'Dry Goods' over the door. It used to be the funniest thing about me. I've sold eleven umbrellas since I came up here, and I sold them all to the same man, and he keeps on leaving them on the beach."),
        "slk_smith": ("Anchor-Smith Hadda Roan", "dwarf", "female", 17, "left", 43, True, ["whetstone", "flux_weak", "coal"],
                      "I make the anchors. They've got to be good ones, there's nine miles of rope on them. They're all just hanging there now. If you go to the edge, and you lie on your belly, then you can see them swinging. I wouldn't do it, myself."),
    },
    people={
        "slk_radio": ("Siobhan Kearney", "human", "female", 28, "down", "I read the sea areas on the radio at home. It was a quarter to one in the morning, and there'd be nobody up but fishermen. I've gone on doing it here. I stand on the step, and I read it out, and it's been the same word for nine days."),
        "slk_gale": ("Auntie Gale Merrin", "aetherian", "female", 6, "right", "It's my knee. It's told me about every drop of rain that's fallen on this island for sixty years. I woke up last week, and it didn't hurt. I've never been so frightened in my life."),
        "slk_reeve": ("Tide-Reeve Osric Vane", "aetherian", "male", 3, "up", "I ring the bell when it's in, and I ring it when it's out. I rang it nine days ago. My hand's still on the rope. If I let go of it, then it's really gone, isn't it?"),
        "slk_net": ("Netmender Isaura Pell", "aetherian", "female", 11, "left", "You don't fish for cloud with a hook. You want a net so fine that you can't see it, and you let the tide walk through it, and you see what it leaves you. I've mended every net on this island twice. I've started on the curtains."),
        "slk_cook": ("Cook Bram Tolliver", "human", "male", 15, "down", "It was cloud-herring on a Monday, and it was rainwater soup on a Tuesday. It's biscuits now. It's biscuits on Wednesday as well. I had a man in tears yesterday over a radish."),
        "slk_boats": ("Boatwright Tam Orrel", "aetherian", "male", 8, "left", "She's flat on the bottom, look, so that she sits on it. You can't sink in a cloud. You only sort of settle. I've got forty of them in that meadow, and the sheep have started to sleep in them."),
        "slk_kite": ("Kite-Master Wen Halloran", "human", "male", 27, "right", "I make kites, and I've got a theory. My gran used to say that this whole island was on a rope, and that somebody big was holding the end of it. There's always been a tug on it. You could feel it in your feet. I can't feel it now."),
        "slk_well": ("Well-Keeper Adair Moss", "aetherian", "female", 14, "down", "That's how deep it is, and that's where the water is. I'm letting them have a cup each in the morning, and half a cup at night. I've not had mine. Don't you tell them."),
        "slk_teacher": ("Schoolmaster Linus Ferrow", "aetherian", "male", 12, "right", "I've got them drawing clouds from memory. The little ones have started to put faces on. There's one lad who's drawn just an empty page, and he's called it 'Tuesday', and I don't know what to give him for it."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"slk_clerk", "slk_soggy"}
ELSEWHERE = {
    "slk_point": ("slack_tide", (36, 88), ("Bridge-Warden Petra Holm", "aetherian", "female", 9, "left", "You've come over from the March? Then you've seen it from the outside. You can see the bottoms of the boats. I've lived here all my life, and I'd never seen the bottom of a boat.")),
    "slk_shepherd": ("slack_tide", (76, 50), ("Cloud-Shepherd Ione Farrow", "aetherian", "female", 15, "down", "They're not very bright, but they're clean. They're made of the same stuff as the tide, and they drink it in the mornings, and they puff up. That one there was as big as a cottage last week. You could put him in your hat now.")),
    "slk_farmer": ("slack_tide", (70, 120), ("Farmer Joss Kettering", "human", "male", 48, "up", "I prayed for it to be fine. It was harvest, and I went down on my knees in that field and I asked for just a few dry days. So I'd like to know who I see about taking it back.")),
    "slk_bells": ("slack_tide", (128, 116), ("Bell-Ringer Tacitus Lowe", "aetherian", "male", 16, "left", "They're fog bells. You ring them so that the boats know where the land is. There's no fog, and there aren't any boats, and I ring them anyway. It's so quiet otherwise. You can hear the sun.")),
    "slk_hem": ("slack_tide", (100, 158), ("String-Walker Philippa Dunne", "human", "female", 39, "right", "I walk the Skerries. Somebody's got to check the knots. It's four little islands on a rope, and then it's the cloud, and there's a rope bridge over that I wouldn't put a goat on. There's a storm in there. It isn't doing anything. It's just looking at me.")),
    "slk_soggy": ("thunderhead", (52, 152), ("Deckhand Rufus Oakum", "human", "male", 44, "right", "I'm the only wet man in the sky! I was out in it when it went. I held on. It dragged me nine miles, and it left me here, and I've been wrung out by a bolt of lightning. I'd do anything for a towel.")),
    "slk_rod": ("thunderhead", (100, 122), ("Ezra Cole, Lightning Rod", "human", "male", 31, "right", "I was a roofer in Ohio. I've been hit four times. Once at home, and three times up here, and I'll tell you, they've got better manners up here. They let you know. All your hair stands up, and it's like somebody saying 'Excuse me'.")),
    "slk_sulk": ("thunderhead", (166, 158), ("Tempest, Not Allowed Out", "aetherian", "female", 13, "down", "I was going to be a big one. I had it all planned out. I was going to take a roof off. I've been told that I can come out when I've cheered up.")),
    "slk_clerk": ("thunderhead", (120, 44), ("Junior Clerk Pim Haverty", "aetherian", "male", 5, "left", "Good morning, and isn't it lovely! I'm sorry. I've got to say that. If you come a bit closer, then I'd like to say something else, and I'd like you to look as if I'd told you that it was lovely.")),
    "slk_porter": ("thunderhead", (96, 44), ("Old Porter Grice", "aetherian", "male", 18, "right", "Forty years I've carried the cards up. Rain, wind, snow, sleet. I had a favourite, it was 'Bright Spells'. I've carried up the same one nine times now, and last night I couldn't find any others. She's had them burned.")),
    "slk_pilot": ("thunderhead", (194, 42), ("Skiff-Pilot Mattias Reel", "aetherian", "male", 20, "left", "I brought the Director over from Aurelion. She'd made sandwiches for the whole crew. She's the nicest person that I've ever had on board, and I'd like you to remember that when you get in there, because I keep having to.")),
}
FACTIONS = {}
DEFAULT_FACTION = "aetherians"
CACHES = {TIDE: (4, 43), HEAD: (4, 45)}
FOUND = {
    "glade": ["Somebody's laid out a picnic here, and there's a wet patch in the middle of the cloth, and it's the only one on the island.", "There's a row of cups on the ground, all set out to catch the rain. They're full of sand.", "There's a small kite here, and it's lying down."],
    "behind": ["It's in behind the rock, where the tide used to put things.", "It's been wedged up high, above the old tide mark, by somebody who believed in one."],
    "island": ["There's nobody's footprints here, and then there's one, and it's a crab's.", "You can hear the bells from here, a long way off, all on their own."],
}
from tools.slack_tide_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
