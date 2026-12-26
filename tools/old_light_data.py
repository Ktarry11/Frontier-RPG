"""
The Salt Mirror (33-35) and the Red Lagoon (35-37), in the sky off the west of Caelora, with the town of Saltholm, the Cut on two floors and two caves. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_salt_mirror.py, handbuilt_home_red_lagoon.py and handbuilt_home_old_light_deeps.py, the fights are combat/encounters/old_light.py, the quests are tools/old_light_quests.py, and the plan
is docs/old_light_brief.md.

THE STORY. The Salar de Uyuni came down in the sky, and there's an inch of water on it, and it doesn't hold the sky that's over it. It holds the one that you used to have, whoever you are. People walk for weeks to stand on it and look down.
It isn't home. It's light that left home before anything happened, and it's still getting here, and it's going to stop. An astronomer's worked out when. And there's a pilot who put a hundred and twelve people down on the salt that night,
and promised that he'd get them home, and he thinks that if you cut a hole in it, then you'd fall the right way.

NOBODY IN THIS ZONE KNOWS WHY THE WORLDS CAME TOGETHER, and nobody guesses.
"""
from tools import handbuilt_home_salt_mirror as TW

KEY, PREFIX = "old_light", "oll"
MIRROR, LAGOON = "The Salt Mirror", "The Red Lagoon"
CUT, UNDER, SHORE, SUN = "The Cut", "The Cut: Under the Salt", "The Old Shore", "The Morning Sun"
PARENT, DEEPS = MIRROR, "handbuilt_home_old_light_deeps"
PARENTS = {SUN: LAGOON}
OPEN = {MIRROR: "handbuilt_home_salt_mirror", LAGOON: "handbuilt_home_red_lagoon"}
ZONE_LEVELS = {MIRROR: [33, 35], LAGOON: [35, 37], CUT: [35, 36], UNDER: [36, 37], SHORE: [33, 35], SUN: [35, 37]}
QUEST_MAPS = {}
REWARD_START = 41


def _m(template, lo, hi, sprite, shape, school, names, where=MIRROR, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Salt Mirror
    "Salt Crust, Walking": _m("elemental_bruiser", 33, 34, "ol_salt_golem", "bruiser", "physical", ["Flat Hand", "Six-Sided", "Dries You Out"]),
    "Blue-Tailed Skink": _m("beast_fast", 33, 34, "lizard_rock", "beast", "physical", ["Quick Bite", "Drops Its Tail", "Licks the Salt Off You"]),
    "Rim Condor": _m("beast_fast", 33, 35, "vulture_1", "beast", "physical", ["Hooked Beak", "Folds Its Wings", "Ten Feet of Shadow"]),
    "Reflection, Loose": _m("elemental_caster", 34, 35, "ol_reflection", "caster", "frost", ["Cold Hand, Same as Yours", "A Step Behind You", "Ripples"]),
    "Salt-Cutter": _m("humanoid_warrior", 34, 35, "sc_splitstone_tunneler", "warrior", "physical", ["Long Saw", "Pry Bar", "Salt in the Cut"]),
    "Hill Scorpion": _m("beast_large", 33, 34, "scorpion", "beast", "nature", ["Pincers", "Tail Over the Top", "Under the Stone"]),
    "The Ram's Head of Tunupa": _m("elemental_bruiser", 35, 35, "sk_crystal_elemental", "rare", "physical", ["Shoulder of the Mountain", "Forty Thousand Summers", "Cracks From Side to Side", "Sheds a Slab"], mult=1.7),
    "Your Own Good Self": _m("elemental_caster", 35, 35, "md_moonwater", "rare", "frost", ["Does What You Did", "Does It Better", "Looks Tired", "Won't Let You Go First"], mult=1.7),
    # ---------------------------------------------------------------- the Red Lagoon
    "James's Flamingo": _m("beast_fast", 35, 36, "ol_flamingo", "beast", "physical", ["Bent Beak", "All Turn at Once", "Wings Out"], LAGOON),
    "Andean Fox": _m("beast_fast", 35, 36, "az_timber_wolf", "beast", "physical", ["Nips and Runs", "Egg on Its Chin", "Round the Back"], LAGOON),
    "Borax Hulk": _m("elemental_bruiser", 35, 36, "sf_glacier_hulk", "bruiser", "physical", ["White Fist", "Crumbles on You", "Burns in a Graze"], LAGOON),
    "Devil in the Dust": _m("elemental_caster", 35, 37, "elemental_air_1", "caster", "nature", ["Red Grit", "Round and Round", "Takes Your Hat"], LAGOON),
    "Copper Thief": _m("humanoid_rogue", 36, 37, "syndicate_rogue_1", "warrior", "physical", ["Bolt Cutters", "Coil of Wire", "Off Into the Dark"], LAGOON),
    "Scalding Spray": _m("elemental_caster", 35, 37, "elemental_water", "caster", "fire", ["Boiling", "Sulfur", "Where You Were Standing"], LAGOON),
    "The Grey Cat of the Puna": _m("beast_fast", 37, 37, "panther_2", "rare", "physical", ["You Didn't Hear It", "By the Neck", "Drags It Uphill", "Watches You From the Rocks"], LAGOON, 1.7),
    "The Voice Between the Stations": _m("elemental_caster", 37, 37, "cs_squall_wraith", "rare", "nature", ["Hiss", "Half a Word", "Turns Itself Up", "Loses the Signal"], LAGOON, 1.7),
    # ---------------------------------------------------------------- the Cut
    "Passenger, Row Thirty": _m("humanoid_rogue", 35, 36, "syndicate_rogue_2", "warrior", "physical", ["Safety Card", "Elbows", "Has to Get Home"], CUT),
    "Cabin Crew": _m("humanoid_caster", 35, 36, "cs_salvage_bandit", "caster", "holy", ["Please Sit Down", "Brace", "Points Out the Exits"], CUT),
    "Block That Got Up": _m("elemental_bruiser", 35, 36, "ol_salt_golem", "bruiser", "physical", ["Square Corner", "Leans", "Salt Dust"], CUT),
    "Cutter-Boss Rusk": _m("humanoid_warrior", 35, 35, "sc_boss_crowbar_dunn", "boss", "physical", ["Crowbar", "Straight Down", "Half as Long Again"], CUT, 2.4),
    "The Salt That Healed": _m("elemental_bruiser", 36, 36, "vh_rime_colossus", "boss", "frost", ["Closes Its Hand", "New Crust", "Over the Top of You"], CUT, 2.5),
    "First Officer Whitlock": _m("humanoid_caster", 36, 36, "sc_splitstone_sentry", "boss", "holy", ["Checklist", "Says It Again, Louder", "Has the Controls"], CUT, 2.5),
    "Reflection With Nobody Over It": _m("elemental_caster", 36, 37, "ol_reflection", "caster", "frost", ["Reaches Up", "Still Smiling", "Takes Your Place"], UNDER),
    "Homesick Light": _m("elemental_caster", 36, 37, "cs_star_wisp", "caster", "arcane", ["Old Glow", "Somebody's Porch Lamp", "Gone When You Look"], UNDER),
    "Falling Passenger": _m("undead_basic", 36, 37, "cs_sealed_fellow", "bruiser", "shadow", ["Grabs at You", "Still Going", "Hasn't Landed"], UNDER),
    "Blackout": _m("elemental_bruiser", 36, 37, "sk_hollow_storm", "bruiser", "shadow", ["One Goes Out", "Then the Next", "Whole Streets at a Time"], UNDER),
    "What Looks Up": _m("elemental_caster", 36, 36, "ol_reflection", "boss", "frost", ["Opens Its Eyes", "Palm to Palm", "Knows Your Face"], UNDER, 2.5),
    "The Moon You Had": _m("elemental_caster", 37, 37, "dh_starved_light", "boss", "arcane", ["Pale Light", "Pulls at the Water", "Same Side as Always"], UNDER, 2.5),
    "Captain Lowell Pruitt": _m("humanoid_warrior", 37, 37, "db_captain_lowell_pruitt", "boss", "physical", ["Flashlight", "This Is Your Captain", "Rolls Up His Sleeves"], UNDER, 2.7),
    "The Last Night of It": _m("elemental_caster", 37, 37, "sun_shadow_of_tethys", "boss", "shadow", ["Dims", "No More After This", "Shuts the Door Quietly"], UNDER, 2.6),
    # ---------------------------------------------------------------- the caves
    "Ghost Shrimp of the Reef": _m("beast_fast", 33, 34, "cs_glasswater_crab", "beast", "physical", ["Snaps", "Flicks Backward", "Glass Legs"], SHORE),
    "Eel in the Coral": _m("beast_fast", 34, 35, "kelp_silt_eel", "beast", "nature", ["Out of the Hole", "Back in the Hole", "Tight Knot"], SHORE),
    "The Reef, Remembering": _m("elemental_bruiser", 35, 35, "dg_holdfast_colossus", "boss", "nature", ["Coral Fist", "High Water", "Stinging Fronds"], SHORE, 2.4),
    "Fumarole": _m("elemental_bruiser", 35, 36, "elemental_fire_2", "bruiser", "fire", ["Hot Breath", "Yellow Smoke", "Cracks the Ground"], SUN),
    "Mud Pot": _m("elemental_caster", 35, 37, "dw_mud_horror", "caster", "nature", ["Blup", "Hot Gray Slap", "Up to the Knee"], SUN),
    "The One That Goes at Dawn": _m("elemental_caster", 37, 37, "um_sun_that_came_through", "boss", "fire", ["Draws Its Breath In", "Fifty Feet Straight Up", "Comes Down as Rain"], SUN, 2.5),
}
HEAVY = {"Cutter-Boss Rusk": "Drops the Block", "The Salt That Healed": "The Whole Sheet Shuts", "First Officer Whitlock": "Final Approach", "What Looks Up": "Changes Places With You", "The Moon You Had": "Full, and Very Close", "Captain Lowell Pruitt": "Brace, Brace",
         "The Last Night of It": "All the Lights in the World", "The Reef, Remembering": "The Tide That Was Here", "The One That Goes at Dawn": "Right on Time"}
HEROIC_ONLY = ("The Last Night of It",)
TABLES = {
    MIRROR: {"open_zone": {"Salt Crust, Walking": 4, "Blue-Tailed Skink": 3, "Rim Condor": 2}, "subzones": {
        "Saltholm": None, "The Rim Road": {"Rim Condor": 5, "Blue-Tailed Skink": 3}, "The Cones": {"Salt Crust, Walking": 6, "Blue-Tailed Skink": 3}, "The Polygons": {"Salt Crust, Walking": 5, "Rim Condor": 3, "The Ram's Head of Tunupa": 0}, "Fish Island": {"Hill Scorpion": 6, "Blue-Tailed Skink": 2},
        "The Standing Water": {"Reflection, Loose": 6, "Your Own Good Self": 0}, "The Hard Pan": {"Salt-Cutter": 7}, "The Long White": {"Blue-Tailed Skink": 4, "Reflection, Loose": 3, "Rim Condor": 2}}},
    LAGOON: {"open_zone": {"Andean Fox": 4, "Devil in the Dust": 3, "Borax Hulk": 2}, "subzones": {
        "The Stair": {"Andean Fox": 4, "Devil in the Dust": 3}, "The Dishes": {"Copper Thief": 5, "The Voice Between the Stations": 0}, "The Water's Edge": {"James's Flamingo": 6, "Andean Fox": 3}, "The Borax Shore": {"Borax Hulk": 6, "James's Flamingo": 2}, "Morning Ground": {"Scalding Spray": 7},
        "The Stone Tree": {"Devil in the Dust": 5, "Andean Fox": 2, "The Grey Cat of the Puna": 0}, "The Bofedal": {"Andean Fox": 5, "Devil in the Dust": 2}, "The Leg": {"Copper Thief": 4, "Devil in the Dust": 3}}},
}
_N = {"herb_liferoot": 3, "herb_kingsblood": 3, "herb_goldthorn": 2, "ore_iron": 4, "ore_silver": 2, "ore_gold": 2, "ore_coal": 1}
NODES = {"salt_mirror": {"slots": 22, "active_percent": 0.42, "table": _N}, "red_lagoon": {"slots": 24, "active_percent": 0.42, "table": {**_N, "ore_mithril": 1}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Ram's Head of Tunupa": [("Slab of the Old Shoreline", "off_hand", "of the Defender", _w("shield"), S), ("Salt-Rimed Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Tunupa's Tear", "neck", "of the Restorer", None, H), ("Forty-Thousand-Summer Boots", "feet", "of the Hunt", _a("mail"), A)],
    "Your Own Good Self": [("Gloves on the Other Hand", "hands", "of the Tiger", _a("leather"), A), ("Mirrored Edge", "main_hand", "of the Monkey", _w("sword_1h"), A), ("Hood With Your Face In", "head", "of the Sorcerer", _a("cloth"), I), ("Ripple in a Ring", "ring", "of the Prophet", None, H)],
    "The Grey Cat of the Puna": [("Grey Cat's Ruff", "back", "of the Monkey", _a("cloth"), A), ("Rock-Watcher's Leggings", "legs", "of the Tiger", _a("leather"), A), ("Uphill Claw", "main_hand", "of the Hunt", _w("fist_weapon"), A), ("Herder's Lost Bell", "neck", "of the Defender", None, S)],
    "The Voice Between the Stations": [("Headphones, Still Warm", "head", "of the Invoker", _a("cloth"), I), ("Aerial With a Bend in It", "ranged", "of the Sorcerer", _w("wand"), I), ("Static-Shock Mitts", "hands", "of the Eagle", _a("mail"), Y), ("Half of a Weather Report", "off_hand", "of the Restorer", None, H)],
    "Cutter-Boss Rusk": [("Rusk's Third Crowbar", "main_hand", "of the Champion", _w("mace_1h"), S), ("Pit-Prop Shield", "off_hand", "of the Defender", _w("shield"), S), ("Cutter's Knee-Pads", "legs", "of the Champion", _a("plate"), S), ("Saw-Pit Jerkin", "chest", "of the Tiger", _a("leather"), A)],
    "The Salt That Healed": [("Scab of the White Floor", "chest", "of the Defender", _a("plate"), S), ("Crust-Fingered Gloves", "hands", "of the Restorer", _a("cloth"), H), ("Overnight Bracers", "wrist", "of the Eagle", _a("mail"), Y), ("Seam That Won't Show", "ring", "of the Champion", None, S)],
    "First Officer Whitlock": [("Whitlock's Checklist", "off_hand", "of the Prophet", _w("tome"), H), ("Four-Stripe Mantle", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Sensible Shoes for a Crash", "feet", "of the Restorer", _a("cloth"), H), ("Second Set of Controls", "main_hand", "of the Tiger", _w("dagger"), A)],
    "What Looks Up": [("Hand Pressed to the Other Side", "hands", "of the Invoker", _a("cloth"), I), ("Upside-Down Cloak", "back", "of the Hunt", _a("cloth"), A), ("Stillwater Staff", "two_hand", "of the Restorer", _w("staff"), H), ("Belt That Buckles Backward", "waist", "of the Champion", _a("plate"), S)],
    "The Moon You Had": [("Moonlight Off a Kitchen Floor", "chest", "of the Prophet", _a("cloth"), H), ("Tide-Puller's Ring", "ring", "of the Sorcerer", None, I), ("Crescent Hatchet", "main_hand", "of the Hunt", _w("axe_1h"), A), ("Hauberk of the Near Side", "chest", "of the Eagle", _a("mail"), Y)],
    "Captain Lowell Pruitt": [("Captain's Shirt, Sleeves Rolled", "chest", "of the Monkey", _a("leather"), A), ("Flashlight He Held for Them", "ranged", "of the Invoker", _w("wand"), I), ("Hundred and Twelve", "neck", "of the Defender", None, S), ("Fire Axe From Behind the Seat", "two_hand", "of the Champion", _w("axe_2h"), S)],
    "The Last Night of It": [("Porch Lamp, Going Out", "ranged", "of the Restorer", _w("wand"), H), ("Cowl of the Shut Door", "head", "of the Sorcerer", _a("cloth"), I), ("Leggings of the Long Look", "legs", "of the Hunt", _a("mail"), A), ("Dark Between Two Stars", "main_hand", "of the Tiger", _w("dagger"), A)],
    "The Reef, Remembering": [("Coral-Knuckled Mace", "main_hand", "of the Eagle", _w("mace_1h"), X), ("Fan-Coral Mantle", "shoulder", "of the Invoker", _a("cloth"), I), ("Clam-Shell Bulwark", "off_hand", "of the Champion", _w("shield"), S), ("Wading Leggings of the Dry Sea", "legs", "of the Monkey", _a("leather"), A)],
    "The One That Goes at Dawn": [("Dawn-Scalded Helm", "head", "of the Defender", _a("plate"), S), ("Kettle-Bottom Girdle", "waist", "of the Prophet", _a("cloth"), H), ("Sulfur-Yellow Spear", "two_hand", "of the Hunt", _w("polearm"), A), ("Steam-Pressed Robe", "chest", "of the Sorcerer", _a("cloth"), I)],
}
LORE = {
    CUT: "A plane came down on the flat on the first night. It went through the crust, and by the morning the crust had healed. The captain got a hundred and twelve people off it first. They've been digging it out ever since, and it was a year before anybody noticed that the plane had gone, and that they'd kept on digging.",
    UNDER: "They thought that they'd come to rock. It's about nine feet of salt, and then there's a sky. It's the one from before, and it's all still there: the street lamps, and the ships, and somebody's kitchen. You could walk right up to it. You can't walk into it, and that's the trouble.",
    SHORE: "There was a lake here, forty thousand years ago, as big as a country. It dried up and left the salt, and it left this hill, and the hill's a reef. The cactus on top of it doesn't know that. The reef does.",
    SUN: "It only goes at dawn. The ground's cold then, and the steam shows. There were tours, and they'd drive up in the dark to be on time for it. Nobody's told it that there isn't a dawn up here to speak of, and it's been holding its breath.",
    "Cutter-Boss Rusk": "He's a salt man, and he was a good one, and the captain asked him how you'd make a hole. He said that you couldn't, it'd close. The captain said, 'Then we'll cut faster.' He's cut the same trench nine hundred times.",
    "The Salt That Healed": "You can drive a truck across it, and it'll crack behind you, and by the morning it'll be whole. It isn't angry. It's a floor, and somebody keeps on putting a hole in it.",
    "First Officer Whitlock": "She landed the thing. He'd frozen for about four seconds, and she took it, and she's never told anybody that. She thinks that he's wrong about the hole. She's his first officer. She's said it twice, and she's logged it, and she's stood by him.",
    "What Looks Up": "Everybody has somebody underneath them who does what they do. It works very well, so long as you're there. This one's been left by itself.",
    "The Moon You Had": "You'd know it anywhere. It's got the same side turned toward you. It isn't the moon, it's only the light off it, and it's been on its way to you for a long time, and it never was any good at stopping.",
    "Captain Lowell Pruitt": "He stood at the bottom of the slide, and he counted them off, and he told every one of them that he'd get them home. He was still saying it when he saw the stars. He's a man who does what he says. There isn't anything else the matter with him.",
    "The Last Night of It": "The light's still coming, and some night there'll be the last of it. It's not a wicked thing. It's got to come in behind all the rest, and turn off the lamps.",
    "The Reef, Remembering": "It was alive for nine thousand years, and it's been dead for forty. That's not so long, for a reef. It hears you splash about, and it thinks that the water's come back.",
    "The One That Goes at Dawn": "It's never been late. Every guide in the province set his watch by it. It's been waiting for the sun to come up over the right mountain.",
}
TOWN = dict(
    map=TW, inn="oll_innkeeper", trainers={"oll_cook": ["cooking"], "oll_herbs": ["herbalism", "alchemy"], "oll_salter": ["mining"], "oll_photo": ["enchanting"]},
    box=("mailbox_oll_innkeeper", (160, 134), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's cut out of a block of salt. There's a card in the window of it that says, 'Please Do Not Put Wet Letters In Here.'"),
    vendors={
        "oll_innkeeper": ("Innkeeper Rosalba Condori", "human", "female", 14, "down", 34, False, ["meal_kodo_ribs", "drink_birch_wine", "hunters_brace_platter", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "Welcome, sit down. The chair's salt, and the table's salt, and the bed's salt with a very good mattress on it. I can bind your hearth here. There's only the one rule, and it's on the wall behind you, in eleven languages. Please don't lick it."),
        "oll_shop": ("Teofilo Huanca, General Goods", "human", "male", 22, "left", 34, False, ["healing_potion_major", "mana_potion_major", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "You'll want sunglasses. Everybody thinks that they don't, and by four o'clock they've gone the color of a crab. I've got hats, and I've got water, and I've got a postcard of this exact spot. It looks better on the postcard. It's got the right sky."),
        "oll_smith": ("Hekla Stonethumb", "dwarf", "female", 12, "left", 34, True, ["whetstone", "flux_weak", "coal"],
                      "Salt'll go through a good blade in a week. You've got to oil it every night, and you've got to mean it. I came up here to see a mountain, and I stayed to shout at people about rust."),
    },
    people={
        "oll_salter": ("Eusebio Choque, of the Cooperative", "human", "male", 45, "down", "You scrape it into heaps, and the water runs out, and then you put it on the truck. My father did it, and his father did it with a llama. It grows back. That's what I love about it. You take as much as you like, and in the morning it's all there again."),
        "oll_mokra": ("Old Mokra", "orc", "female", 9, "right", "Sit, if you want to. I won't be much company. I come out here at about this time every night, and I look down for a bit, and then I go in. It's just that I've got used to it. There isn't anything there."),
        "oll_warden": ("Path-Warden Sele Marrin", "aetherian", "female", 4, "down", "They come from all over. They come from Orgrimmar, and from the Undercity, and there was a gnome who'd walked from Ironforge with a stool, so that he'd be able to sit. I tell them which way to go, and I tell them to take off their shoes. Nobody ever asks me why."),
        "oll_june": ("June Abernathy", "human", "female", 21, "left", "It's nearly full tonight. Not that one! The one down there. My mom's in Duluth, and when I went off to school we said that we'd both look at the moon at ten o'clock. So it's ten o'clock."),
        "oll_purser": ("Kwame Boateng, Purser", "human", "male", 37, "up", "I was in the back with the coffee when the seatbelt sign came on. I've got a hundred and twelve names on this list, and I've crossed off sixty-one who've let me find them a bed. The rest of them are out there with him, and they're digging."),
        "oll_cook": ("Nilda Poma", "human", "female", 26, "down", "It's quinoa, and it's peppers, and there's a potato in it that's been frozen on a roof and trodden on by my aunt. You'll like it. You'll want salt? Reach out, you're sitting on it."),
        "oll_photo": ("Ilse Vandermeer, Photographer", "human", "female", 33, "left", "I came for the famous picture. It's the one where you can't find the join, and there's a jeep driving on the sky. I've got two thousand plates now, and there's a different sky on every one, and it depends on who was holding the camera."),
        "oll_herbs": ("Hahtu Stillgrass", "tauren", "male", 7, "right", "There are two moons in mine. They're low, over Red Cloud Mesa, and there's a cooking fire. I think that it's my sister's. She burns everything. I've stood here for a whole night to watch it go out, and it was a very good night."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"oll_edge", "oll_astronomer", "oll_tech", "oll_herder"}
ELSEWHERE = {
    "oll_edge": ("salt_mirror", (208, 172), ("Edge-Walker Tobin Farr", "aetherian", "male", 10, "left", "Shoes off, please. You can put them there with the others. No, it isn't holy, it's just that you'd scratch it. Go on out, it'll hold you. Look where you're going, and then have a look at where you're going.")),
    "oll_guide": ("salt_mirror", (124, 110), ("Wilmer Quispe, Island Guide", "human", "male", 24, "right", "They grow a finger's width in a year. That big one there's nine hundred years old. It was that high when there were kings, and it's never been anywhere, and it's never needed to. I tell it good morning. You ought to, when somebody's nine hundred.")),
    "oll_astronomer": ("red_lagoon", (128, 40), ("Dr. Amparo Villca", "human", "female", 41, "left", "Would you shut the door, please? You're letting the light in. I'm sorry, I'm not usually short with people. I've done the same sum eleven times, and I was hoping that I'd made a mistake.")),
    "oll_tech": ("red_lagoon", (108, 40), ("Priyanka Nair, Dish Engineer", "human", "female", 29, "right", "There are sixty-six of them, and we got three. They weigh a hundred tons, and they've got to be right to the width of a hair, and somebody's had the copper out of that one with a pair of bolt cutters. I'm fine. I'm having my lunch, and I'm fine.")),
    "oll_herder": ("red_lagoon", (70, 146), ("Justa Flores", "human", "female", 57, "down", "Don't look at that one, she spits. That's Reina. They've all got a name, and they've all got a tassel, and the tassel's so that the mountain can tell whose they are. I don't know if this is the same mountain. I've done the tassels anyway.")),
    "oll_baths": ("red_lagoon", (46, 98), ("Old Grumbold", "dwarf", "male", 15, "right", "It's just the one pool that's safe, lad, and I'm in it. Forty degrees, and it does wonders for your hip. That one'll cook an egg. That one there'll cook a cow, and I know it for a fact, and I'd rather not say how.")),
}
FACTIONS = {}
DEFAULT_FACTION = "aetherians"
CACHES = {MIRROR: (4, 34), LAGOON: (4, 36)}
FOUND = {
    "glade": ["There's a folding chair here, and there's a flask beside it, and there's a ring worn in the salt where somebody's put it down in the same place every night.", "Somebody's written a name in the salt with their finger, and gone over it, and gone over it.", "It's a row of shoes, all neatly in pairs. One of the pairs is very small, and it's got salt grown right over it."],
    "behind": ["It's in behind the crust, where a sheet of it's buckled up and made a sort of a cupboard.", "It's under a cairn, and there's a stone on top that's been painted white, so that you'd have to be looking."],
    "island": ["You wouldn't see it unless you'd stopped to look down. There's a star that isn't moving with the rest.", "It's dry here, just in this one spot. There's a blanket folded up on it, and a tin."],
}
from tools.old_light_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
