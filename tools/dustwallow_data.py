"""
Dustwallow Marsh (36-44): The Drowned Road, Where Theramore Was and The Wyrmbog, with the ogres' town of Brackenwall, the three floors of the Foundations and two caves. Read by
tools/levelling_zone.py; the maps are tools/handbuilt_home_dustwallow_*.py and handbuilt_home_brackenwall.py, the fights are combat/encounters/dustwallow.py, the quests are
tools/dustwallow_quests.py, and the plan is docs/dustwallow_brief.md.

THE STORY. Theramore isn't there. There's an eight-cornered hole where it was, and round it live the ones who were out in the boats that morning. They've hung a light up every night for
three years, so that the city can find its way back. Nobody up there knows that the cellars didn't go. There were four hundred people underneath, and there still are, some of them, and
they don't know that there's no city on top of them. They think that nobody's come because nobody cared. Nobody in the game knows why it happened, and nobody says.
"""
from tools import handbuilt_home_brackenwall as BW
from tools import handbuilt_home_dustwallow_rim as RM

KEY, PREFIX = "dustwallow", "dwm"
ROAD, RIM, WYRM, TOWN_ = "The Drowned Road", "Where Theramore Was", "The Wyrmbog", "Brackenwall Village"
CELLARS, LOCKUP, MOORINGS, LARDER, EMBER = "The Foundations", "The Foundations: The Lock-Up", "The Foundations: The Deep Moorings", "The Hag's Larder", "The Emberden"
PARENT, DEEPS = RIM, "handbuilt_home_dustwallow_deeps"
#: which map each floor hangs off, where it isn't PARENT
PARENTS = {LARDER: ROAD, EMBER: WYRM}
OPEN = {ROAD: "handbuilt_home_dustwallow_road", RIM: "handbuilt_home_dustwallow_rim", WYRM: "handbuilt_home_dustwallow_wyrmbog", TOWN_: "handbuilt_home_brackenwall"}
ZONE_LEVELS = {ROAD: [36, 39], RIM: [39, 42], WYRM: [41, 44], TOWN_: [36, 39], CELLARS: [41, 42], LOCKUP: [42, 43], MOORINGS: [43, 45], LARDER: [37, 40], EMBER: [42, 44]}
QUEST_MAPS = {}
REWARD_START = 63


def _m(template, lo, hi, sprite, shape, school, names, where=ROAD, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Drowned Road
    "Causeway Crocolisk": _m("beast_large", 36, 38, "crocolisk_2", "beast", "physical", ["Drags You Under", "Rolls Over", "Long Smile"]),
    "Withervine Choker": _m("elemental_bruiser", 36, 38, "vine_strangler_2", "bruiser", "nature", ["Round Your Ankle", "Squeeze", "Sour Sap"]),
    "Darkmist Weaver": _m("beast_fast", 36, 38, "spider_4", "beast", "nature", ["Wet Bite", "Wraps You", "Drops From Above"]),
    "Bluefen Fisher": _m("humanoid_warrior", 36, 38, "murloc_3", "warrior", "physical", ["Gaff Hook", "Net Over You", "Slippery"]),
    "Bluefen Tide-Talker": _m("humanoid_caster", 37, 39, "murloc_oracle", "caster", "frost", ["Cold Slap", "Swamp Water", "Gurgled Word"]),
    "Lantern Midges": _m("beast_fast", 36, 38, "swamp_mosquito_swarm", "beast", "nature", ["In Your Ears", "Itch", "All at Once"]),
    "Drowned Levy": _m("undead_warrior", 37, 39, "drowned_sailor_1", "warrior", "physical", ["Rusted Pike", "Holds the Line", "Water in the Helmet"]),
    "Old Nine-Eggs": _m("beast_large", 39, 39, "bayou_bull_gator", "rare", "physical", ["Nine Rows of Teeth", "Sits on You", "Tail Like a Log", "Mother's Temper"], mult=1.7),
    "The Toll Collector": _m("humanoid_warrior", 38, 38, "ogre_2", "rare", "physical", ["One Copper Each", "And One for the Goat", "Under the Arch", "Exact Change"], mult=1.7),
    # ---------------------------------------------------------------- Where Theramore Was
    "Rimwater Makrura": _m("beast_large", 39, 41, "fe_makrura", "beast", "physical", ["Crusher Claw", "Snips", "Sidesteps"], RIM),
    "Tidefury Hydra": _m("beast_large", 40, 42, "fe_coast_hydra", "bruiser", "frost", ["All Three Mouths", "Spray", "The Middle One"], RIM),
    "Gull-Eater Crab": _m("beast_large", 39, 41, "crab_giant_2", "beast", "physical", ["Pinch", "Feathers Everywhere", "Won't Let Go"], RIM),
    "Somebody's Neighbor": _m("undead_caster", 40, 42, "pl_darrowshire_ghost", "caster", "shadow", ["Is It This Street", "Walks Through You", "Nobody's In"], RIM),
    "Rim Eel": _m("beast_fast", 39, 41, "ps_bog_eel", "beast", "nature", ["Shock", "Round Your Leg", "Slick"], RIM),
    "Salvage Cutthroat": _m("humanoid_rogue", 40, 42, "pirate_cutthroat_2", "warrior", "physical", ["Boathook", "Finders Keepers", "Sand in Your Eyes"], RIM),
    "The Pilot, Bringing Her In": _m("undead_warrior", 42, 42, "drowned_sailor_2", "rare", "physical", ["Hard Over", "Mind the Bar", "Steady as She Goes", "Rope's End"], RIM, 1.7),
    "Widow Current": _m("elemental_caster", 41, 41, "sea_witch", "rare", "frost", ["Pulls You Out", "Cold Round the Knees", "Seventh Wave", "Undertow"], RIM, 1.7),
    # ---------------------------------------------------------------- the Wyrmbog
    "Cinderfen Whelp": _m("beast_fast", 41, 43, "black_whelp", "caster", "fire", ["Hiccup", "Hot Little Teeth", "Flaps at You"], WYRM),
    "Peat-Fire": _m("elemental_caster", 41, 43, "elemental_fire_2", "caster", "fire", ["Smoulders", "Comes Up Through the Floor", "Smoke in Your Eyes"], WYRM),
    "Stonemaul Straggler": _m("humanoid_warrior", 41, 43, "fe_gordunni_mauler", "warrior", "physical", ["Big Swing", "Forgot Why", "Falls on You"], WYRM),
    "Ashfen Raptor": _m("beast_fast", 41, 43, "raptor_3", "beast", "physical", ["Hooked Claw", "Jumps", "The Other One's Behind You"], WYRM),
    "Burnt Bog Lord": _m("elemental_bruiser", 42, 44, "bog_lord_2", "bruiser", "nature", ["Charred Fist", "Still Steaming", "Bark and All"], WYRM),
    "Rake-Born Drakonid": _m("humanoid_warrior", 42, 44, "black_dragonspawn", "warrior", "fire", ["Halberd", "Hot Breath", "Stamps"], WYRM),
    "Smoulder, Who Never Grew": _m("beast_large", 43, 43, "az_blue_whelp", "rare", "fire", ["Very Big Flame", "Bites Your Nose", "Tantrum", "Up on Your Shoulders"], WYRM, 1.7),
    "The Thing Under the Peat": _m("elemental_bruiser", 44, 44, "ps_bog_hulk", "rare", "nature", ["Reaches Up", "Pulls Your Boots Off", "Two Thousand Years of Leaves", "Settles on You"], WYRM, 1.7),
    # ---------------------------------------------------------------- the Foundations
    "Cellar Militia": _m("humanoid_warrior", 41, 42, "human_militia", "warrior", "physical", ["Broom With a Knife On", "Who Goes There", "Not on the Rota"], CELLARS),
    "Rat-Keeper": _m("humanoid_rogue", 41, 42, "bandit_human_3", "warrior", "physical", ["Stick With a Nail", "Sets Them On You", "Whistle"], CELLARS),
    "Cask Rat": _m("beast_fast", 41, 42, "rat_plague_1", "beast", "nature", ["Nips", "Up Your Trouser Leg", "Drunk Too"], CELLARS),
    "Seconder of Motions": _m("humanoid_caster", 41, 42, "cv_fever_noble", "caster", "shadow", ["Seconded", "All Those Against", "Carried"], CELLARS),
    "Trusty With a Club": _m("humanoid_warrior", 42, 43, "bandit_human_5", "warrior", "physical", ["Club", "Lights Out", "Back in Your Cell"], LOCKUP),
    "Lifer": _m("humanoid_warrior", 42, 43, "ob_forgotten_prisoner", "bruiser", "physical", ["Bare Hands", "Nothing to Lose", "Twelve Years' Worth"], LOCKUP),
    "Lock-Up Hound": _m("beast_fast", 42, 43, "sdb_war_hound", "beast", "physical", ["Got Your Sleeve", "Shakes It", "Bays"], LOCKUP),
    "Warder on the Wrong Side": _m("humanoid_caster", 42, 43, "sm_boss_interrogator", "caster", "shadow", ["Rattles the Keys", "Begs You", "Loses His Temper"], LOCKUP),
    "Mooring Crab": _m("beast_large", 43, 44, "crab_giant_1", "beast", "physical", ["Pinch and Drag", "Shell", "Up the Rope"], MOORINGS),
    "Drowned Stevedore": _m("undead_warrior", 43, 44, "drowned_sailor_3", "warrior", "physical", ["Bale Hook", "Heave", "Lifts With His Back"], MOORINGS),
    "Tide-Clerk": _m("undead_caster", 43, 44, "scholo_ghost_servant", "caster", "frost", ["Wet Ink", "Stamped", "Where Are Your Papers"], MOORINGS),
    "Bilge Lurker": _m("beast_fast", 43, 44, "abyss_trench_hagfish", "beast", "nature", ["Slime", "Bores In", "Ties Itself in a Knot"], MOORINGS),
    "Cooper Hask, Who Drinks With His Work": _m("humanoid_warrior", 42, 42, "pirate_bosun", "boss", "physical", ["Mallet", "Splash", "Another Round"], CELLARS, 2.4),
    "Madam Speaker, Who Has the Floor": _m("humanoid_caster", 42, 42, "scholo_boss_noble_lady", "boss", "shadow", ["Through the Chair", "Struck From the Minutes", "Extraordinary Session"], CELLARS, 2.4),
    "Good Dog": _m("beast_large", 43, 43, "sdb_kennel_hound", "boss", "physical", ["Teeth", "Shaken Like a Rat", "Smells Dinner"], LOCKUP, 2.4),
    "Prisoner Eleven": _m("humanoid_warrior", 43, 43, "bandit_human_6", "boss", "physical", ["Fists", "Through the Bars", "Twelve Years"], LOCKUP, 2.5),
    "What Came Up the Chain": _m("beast_large", 44, 44, "tentacle_horror_2", "boss", "nature", ["Arm Over the Side", "Suckers", "Hungrier"], MOORINGS, 2.5),
    "The Harbormaster, Still Signing Them In": _m("undead_warrior", 44, 44, "dg_admiral_grey", "boss", "physical", ["Ledger", "Cold Hand", "End of the Watch"], MOORINGS, 2.7),
    "The Bell Under the Harbor": _m("elemental_bruiser", 45, 45, "um_tolling_bell", "boss", "arcane", ["Toll", "Ringing in Your Teeth", "Another Hour"], MOORINGS, 2.6),
    # ---------------------------------------------------------------- the caves
    "Pantry Spider": _m("beast_fast", 37, 39, "spider_2", "beast", "nature", ["Quick Bite", "In the Flour", "Eight Little Feet"], LARDER),
    "Something in a Jar": _m("elemental_caster", 38, 39, "slime_green_2", "caster", "nature", ["Out Through the Lid", "Vinegar", "Sticks to You"], LARDER),
    "Grandmother Sedge": _m("humanoid_caster", 40, 40, "ps_boss_bog_hag", "boss", "nature", ["Ladle", "Marinade", "Sharpening Her Knife"], LARDER, 2.4),
    "Emberden Hatchling": _m("beast_fast", 42, 43, "dragon_whelp", "caster", "fire", ["First Breath", "Eggshell", "Under Your Feet"], EMBER),
    "Nest-Warmer": _m("humanoid_warrior", 42, 44, "red_dragonspawn", "bruiser", "fire", ["Hot Shovel", "Stokes It", "Not Near the Eggs"], EMBER),
    "The Broody One": _m("beast_large", 44, 44, "black_drake", "boss", "fire", ["Wing", "Scorched", "Counts Them Again"], EMBER, 2.5),
}
HEAVY = {"Cooper Hask, Who Drinks With His Work": "Rolls the Big One", "Madam Speaker, Who Has the Floor": "Gavel", "Good Dog": "Whole Arm", "Prisoner Eleven": "Door Off Its Hinges", "What Came Up the Chain": "Pulls the Quay Down", "The Harbormaster, Still Signing Them In": "Signed In",
         "The Bell Under the Harbor": "Six Tons", "Grandmother Sedge": "In You Go", "The Broody One": "Off My Eggs"}
HEROIC_ONLY = ("The Bell Under the Harbor",)
TABLES = {
    ROAD: {"open_zone": {"Causeway Crocolisk": 4, "Lantern Midges": 3, "Withervine Choker": 3}, "subzones": {
        "The First Arch": {"Causeway Crocolisk": 4, "Lantern Midges": 4, "The Toll Collector": 0}, "Darkmist": {"Darkmist Weaver": 6, "Withervine Choker": 3}, "The Bluefen": {"Bluefen Fisher": 5, "Bluefen Tide-Talker": 3, "Old Nine-Eggs": 0},
        "Witch Hill": {"Withervine Choker": 5, "Lantern Midges": 3}, "The Last Watch": {"Drowned Levy": 6, "Causeway Crocolisk": 2}, "Blackhoof Stand": {"Drowned Levy": 4, "Causeway Crocolisk": 3}, "The Ogre Gate": {"Withervine Choker": 4, "Causeway Crocolisk": 3}}},
    RIM: {"open_zone": {"Rimwater Makrura": 4, "Gull-Eater Crab": 3, "Rim Eel": 3}, "subzones": {
        "Evenwatch": None, "The Dreadmurk": {"Salvage Cutthroat": 5, "Rim Eel": 3}, "The Causeway's End": {"Rimwater Makrura": 4, "Rim Eel": 3}, "The Rim": {"Somebody's Neighbor": 6, "Rimwater Makrura": 2, "Widow Current": 0},
        "Tidefury Flats": {"Tidefury Hydra": 5, "Gull-Eater Crab": 3, "The Pilot, Bringing Her In": 0}, "Gull Rock": {"Gull-Eater Crab": 5}}},
    WYRM: {"open_zone": {"Peat-Fire": 4, "Ashfen Raptor": 3, "Cinderfen Whelp": 3}, "subzones": {
        "The Singe": {"Cinderfen Whelp": 4, "Peat-Fire": 4}, "The Rake": {"Peat-Fire": 5, "Rake-Born Drakonid": 3}, "Stonemaul Hold": {"Stonemaul Straggler": 6, "Burnt Bog Lord": 2}, "The Emberfoot": {"Cinderfen Whelp": 6, "Rake-Born Drakonid": 2},
        "The Ashfen": {"Ashfen Raptor": 6, "Burnt Bog Lord": 2, "The Thing Under the Peat": 0}, "The Shut Den": {"Rake-Born Drakonid": 5, "Burnt Bog Lord": 3, "Smoulder, Who Never Grew": 0}}},
    TOWN_: {"open_zone": {}, "subzones": {"The Gate": None, "The Long Table": None}},
}
_N = {"herb_goldthorn": 3, "herb_kingsblood": 3, "herb_liferoot": 4, "herb_fadeleaf": 3, "herb_khadgar": 2, "ore_iron": 3, "ore_gold": 2, "ore_mithril": 2, "ore_verdant_iron": 2, "wood_marshwillow": 3, "wood_duskwood_stump": 2}
_FISH = {"slots": 8, "active_percent": 0.6, "table": {"fish_rockscale_cod": 3, "fish_firefin_snapper": 4, "fish_mithril_head_trout": 2}}
NODES = {"drowned_road": {"slots": 26, "active_percent": 0.42, "table": _N, "fishing": _FISH}, "where_theramore_was": {"slots": 22, "active_percent": 0.42, "table": _N, "fishing": _FISH}, "wyrmbog": {"slots": 26, "active_percent": 0.42, "table": {**_N, "ore_mithril": 4}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Nine-Eggs": [("Nine-Egg Hide Leggings", "legs", "of the Tiger", _a("leather"), A), ("Gatorback Shoulderguards", "shoulder", "of the Hunt", _a("mail"), A), ("Tooth on a Long Cord", "neck", "of the Champion", None, S), ("Swampbed Slippers", "feet", "of the Prophet", _a("cloth"), H)],
    "The Toll Collector": [("Gate That Was Also a Shield", "off_hand", "of the Defender", _w("shield"), S), ("Toll-Bag Belt", "waist", "of the Champion", _a("plate"), S), ("Bridge Post", "two_hand", "of the Champion", _w("mace_2h"), S), ("Goat's Copper", "ring", "of the Owl", None, I)],
    "The Pilot, Bringing Her In": [("Pilot's Oilskin", "chest", "of the Eagle", _a("mail"), Y), ("Sounding Lead", "main_hand", "of the Physician", _w("mace_1h"), H), ("Bar-Crosser's Boots", "feet", "of the Defender", _a("plate"), S), ("Whistle for the Fog", "neck", "of the Restorer", None, H)],
    "Widow Current": [("Robe of the Pulling Tide", "chest", "of the Sorcerer", _a("cloth"), I), ("Seventh-Wave Wand", "ranged", "of the Invoker", _w("wand"), I), ("Weed-Woven Gloves", "hands", "of the Prophet", _a("leather"), H), ("Ring the Sea Gave Back", "ring", "of the Tiger", None, A)],
    "Smoulder, Who Never Grew": [("Very Small Dragonscale Bracers", "wrist", "of the Hunt", _a("mail"), A), ("Scorched Hood", "head", "of the Sorcerer", _a("cloth"), I), ("Milk-Tooth Knife", "main_hand", "of the Monkey", _w("dagger"), A), ("Fireproof Apron", "waist", "of the Restorer", _a("leather"), H)],
    "The Thing Under the Peat": [("Bog-Oak Stave", "two_hand", "of the Physician", _w("staff"), H), ("Boots It Kept", "feet", "of the Monkey", _a("leather"), A), ("Two-Thousand-Year Breastplate", "chest", "of the Defender", _a("plate"), S), ("Butter-Black Band", "ring", "of the Champion", None, S)],
    "Cooper Hask, Who Drinks With His Work": [("Hoop-Iron Girdle", "waist", "of the Champion", _a("plate"), S), ("Hask's Good Mallet", "main_hand", "of the Champion", _w("mace_1h"), S), ("Stave Buckler", "off_hand", "of the Defender", _w("shield"), S), ("Wine-Dark Cloak", "back", "of the Monkey", _a("cloth"), A)],
    "Madam Speaker, Who Has the Floor": [("Gown for an Extraordinary Session", "chest", "of the Invoker", _a("cloth"), I), ("The Casting Vote", "ring", "of the Sorcerer", None, I), ("Speaker's Chain of Office", "neck", "of the Prophet", None, H), ("Gavel of Order", "main_hand", "of the Physician", _w("mace_1h"), H)],
    "Good Dog": [("Studded Collar", "neck", "of the Tiger", None, A), ("Chewed Bracers", "wrist", "of the Monkey", _a("leather"), A), ("Kennel-Master's Mitts", "hands", "of the Hunt", _a("mail"), A), ("Bone He Was Saving", "main_hand", "of the Restorer", _w("mace_1h"), H)],
    "Prisoner Eleven": [("Cell Door, Carried", "off_hand", "of the Defender", _w("shield"), S), ("Leg-Iron Greaves", "feet", "of the Eagle", _a("plate"), X), ("Twelve-Year Tally Blade", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Jacket With a Number On", "chest", "of the Monkey", _a("leather"), A)],
    "What Came Up the Chain": [("Sucker-Marked Leggings", "legs", "of the Eagle", _a("mail"), Y), ("Its Beak, on a Pole", "two_hand", "of the Tiger", _w("polearm"), A), ("Ink-Slick Mantle", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Anchor-Link Ring", "ring", "of the Defender", None, S)],
    "The Harbormaster, Still Signing Them In": [("Harbormaster's Greatcoat", "chest", "of the Hunt", _a("mail"), A), ("Seal of the Port", "ring", "of the Prophet", None, H), ("Ledger of Three Years", "off_hand", "of the Invoker", _w("tome"), I), ("Pauldrons of the Long Watch", "shoulder", "of the Eagle", _a("plate"), X)],
    "The Bell Under the Harbor": [("Clapper, Six Tons of It", "two_hand", "of the Champion", _w("mace_2h"), S), ("Verdigris Crown", "head", "of the Defender", _a("plate"), S), ("Bell-Rope Sash", "waist", "of the Prophet", _a("cloth"), H), ("Tide-Struck Kris", "main_hand", "of the Sorcerer", _w("dagger"), I)],
    "Grandmother Sedge": [("Grandmother's Best Shawl", "back", "of the Restorer", _a("cloth"), H), ("Knife for the Fiddly Bits", "main_hand", "of the Monkey", _w("dagger"), A), ("Stewpot Helm", "head", "of the Defender", _a("plate"), S), ("Jar With Something In", "off_hand", "of the Sorcerer", None, I)],
    "The Broody One": [("Nest-Warm Leggings", "legs", "of the Invoker", _a("cloth"), I), ("Clutch-Keeper's Gauntlets", "hands", "of the Champion", _a("plate"), S), ("Hooked Wing-Bone", "ranged", "of the Hunt", _w("bow"), A), ("Eggshell Amulet", "neck", "of the Prophet", None, H)],
}
LORE = {
    CELLARS: "There were wine cellars under half of the city, and they all joined up. On the morning that it went there were four hundred people down here, and one of them had a cork half out. They've had a government since the second week. It's on its ninth.",
    LOCKUP: "The keep had a lock-up under it, and it was full that morning. The turnkey had the only set of keys. He was a fair man, and he fed them before he fed himself, and it was him that they missed when somebody took the keys off him.",
    MOORINGS: "It's where the smugglers used to come in, and then it's where the navy used to come in and pretend that it wasn't. There's a tunnel out to the sea, and it's been shut by a rockfall for three years. The tide still comes through. So do one or two other things.",
    LARDER: "It's under the biggest mangrove on Witch Hill. She's very organized. There's a shelf for roots and a shelf for toads, and there's a shelf for people who called her a witch.",
    EMBER: "When the bog caught fire, most things left. She moved in. The floor's always warm and nobody ever comes, and she's got sixty eggs, and she counts them out loud.",
    "Cooper Hask, Who Drinks With His Work": "He'd made nine hundred barrels, and somebody told him that they'd have to be emptied to be any use as beds. He said that he'd see to it. He's done his best. He rolls the empties at people who come about the noise.",
    "Madam Speaker, Who Has the Floor": "She called the first meeting, and thank goodness that she did, because people were starting to shout. She's never closed it. There's a motion before the house that nobody's allowed to look up.",
    "Good Dog": "He was the turnkey's. He'd sit when he was told, and he'd give you his paw. Nobody's told him to do anything for a long time now, and he's been feeding himself.",
    "Prisoner Eleven": "He'd done twelve years, and he had a week to go. Then the roof went quiet, and nobody came to let him out. When the week was up he let himself out.",
    "What Came Up the Chain": "There's an anchor chain that goes down into the dock, and it used to have an anchor on it. It's thicker than it was, and it's wet all the way to the top.",
    "The Harbormaster, Still Signing Them In": "He was at his desk when the water came in, and he had a ship due. He's still got the book open. Every night he writes down that nothing came, and then he waits a bit longer, in case.",
    "The Bell Under the Harbor": "It hung in the sailors' chapel, and they rang it for boats that were late. It's been ringing on its own for three years. There are a great many boats that are late.",
    "Grandmother Sedge": "She'll ask you in, and she'll ask you if you're hungry, and it isn't that sort of question. Her hair's got frogs in it. She knows all of their names.",
    "The Broody One": "She isn't the one who burned the bog. She only found it like that. But she's not going to have you walking about in here with your cold boots on.",
}
TOWN = dict(
    map=BW, inn="dwm_innkeeper", trainers={"dwm_herbs": ["herbalism", "alchemy"], "dwm_hides": ["skinning", "leatherworking"], "dwm_cook": ["cooking"], "dwm_fisher2": ["fishing"]},
    box=("mailbox_dwm_innkeeper", (52, 60), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. An ogre's scrubbed it. There's a small card on it that says 'Thank you'."),
    vendors={
        "dwm_innkeeper": ("Innkeeper Mudda Grole", "ogre", "female", 1, "down", 37, False, ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "How do you do! Mudda does very well, thank you for asking. You didn't ask, but you were about to, and it's on page two. Wipe your feet, there's a mat now, and Mudda will bind your hearth."),
        "dwm_shop": ("Shopkeeper Thunk Ollow", "ogre", "male", 8, "down", 37, False, ["healing_potion_major", "mana_potion_major", "beast_lure_lesser", "beast_lure", "heavy_arrows", "heavy_bolts", "parchment", "vial_empty"],
                     "Thunk used to hit customers. Now Thunk says, 'Would sir care for a bottle?' and sells three times as many. Nobody ever told Thunk. All that time, and nobody told him!"),
        "dwm_smith": ("Smith Bragga Ironpan", "ogre", "female", 7, "left", 38, True, ["whetstone", "flux_weak", "coal"],
                      "Bragga makes good armor. It's thick, and it stays on. She did a lace collar for the breastplates, because the book has a picture, but it's iron lace. You can have that off if you want."),
    },
    people={
        "dwm_chief": ("Chief Morok Twice-Washed", "ogre", "male", 0, "up", "Sit, if you please. No, that's a table. Morok beat every ogre in this swamp to be chief, and then he read a book, and he's got to be sorry to all of them now. He's done eleven. It's harder than the fighting."),
        "dwm_manners": ("Professor Dunt", "ogre", "male", 2, "left", "This is the book. It came in on a barrel, and it's called 'The Young Officer at Table'. Dunt's read it forty times. He's got page nineteen by heart, and he doesn't know what a fish knife's for, and it keeps him awake."),
        "dwm_cook": ("Cook Olg Broadspoon", "ogre", "male", 3, "down", "Olg does courses now. First there's one thing, and then you wait, and then there's another thing! They cried, when Olg did that. They thought that the first thing was all there was."),
        "dwm_herbs": ("Old Mother Quagg", "ogre", "female", 9, "right", "It's herbs, and it's boiling them. Quagg learned it off a witch, before they fell out. She'll teach you, and you'll wash your hands before and not just after."),
        "dwm_hides": ("Stitcher Nub", "ogre", "male", 10, "left", "You take the skin off, and you say thank you. Nub does waistcoats. Every ogre in Brackenwall wants a waistcoat, and there isn't a crocolisk in the swamp that's big enough to do Morok."),
        "dwm_gate": ("Gatekeeper Hum", "ogre", "male", 4, "up", "How do you do. Hum's on the gate. He used to say 'WHO', very loud. Now he says 'How do you do', and people tell him who. It's a much better word."),
        "dwm_poet": ("Poetess Gurda", "ogre", "female", 5, "down", "Gurda's made a poem about the marsh. It goes 'Wet.' She's working on the second line. You can't rush it, and she's got it down to two words, and she can't choose."),
        "dwm_twins": ("Bim and Bom", "ogre", "male", 6, "right", "\"After you,\" says Bim. \"No, after you,\" says Bom. They've been trying to go through that door since breakfast. \"It's in the book,\" says Bom, and he looks tired."),
        "dwm_nurse": ("Washer Tolla", "ogre", "female", 16, "right", "Forty napkins, every day. Do you know what they did before there were napkins? Tolla had forty elbows to wash instead. She'd sooner have the napkins."),
        "dwm_fisher2": ("Fisherman Ogg Damp", "ogre", "male", 11, "left", "Fish don't care if you say please. Ogg's tried it. But the marsh goes quiet when you're waiting, and he thinks that's what they mean by manners. He'll show you how to hold the line."),
        "dwm_tauren": ("Envoy Talohn Greywater", "tauren", "male", 6, "left", "The Warchief's council sent me to ask the ogres for forty clubs. They've given me a chair, and a cup of something, and they've asked after my mother. It's been two weeks. I don't want to go home."),
    })
MORE_TOWNS = [dict(
    map=RM, inn="dwm_innkeeper2", trainers={"dwm_fisher": ["fishing"], "dwm_mapmaker": ["mining"]},
    box=("mailbox_dwm_innkeeper2", (140, 23), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox at Evenwatch. It's on a raft. There's a notice in it that says there's been no post from the city."),
    vendors={
        "dwm_innkeeper2": ("Innkeeper Constance Bray", "human", "female", 54, "down", 40, False, ["meal_kodo_ribs", "drink_birch_wine", "spiced_stew", "cook_flour", "cook_honey", "cook_water", "salt"],
                           "It rocks a bit, and you get used to it. I'd nineteen rooms on Harbor Street, and I'd only rowed out for eels. Now I've nine hammocks and a stove. I'll bind your hearth, but I'd keep hold of the rail while I do it."),
        "dwm_shop2": ("Chandler Ives Motley", "human", "male", 59, "right", 40, True, ["healing_potion_major", "mana_potion_major", "broadhead_arrows", "quarrel_bolts", "whetstone", "coal", "parchment", "beast_lure"],
                      "Horde money spends, and I've never known a fish ask who caught it. I sell what floats. If it's come up out of the hole then I don't sell it, I give it to Margery, and she finds whose it was."),
    },
    people={
        "dwm_lamplighter": ("Lamplighter Rosalie Fenn", "human", "female", 39, "left", "I light it at dusk, and I put it out at dawn, and I've not missed a night in three years. If you'd gone somewhere, and you didn't know the way home, you'd want somebody to have left a light on."),
        "dwm_harbor": ("Acting Harbormaster Tobin Wray", "human", "male", 45, "right", "I was the third assistant. The other two were in the city, and so was he. So I'm it. I've got a hat that belonged to a much bigger man, and I've got forty-four boats, and I've got no harbor."),
        "dwm_list": ("Margery Holt, Who Keeps the List", "human", "female", 15, "left", "It's everybody who was in there. There's eight thousand, one hundred and six, and I've got them by street. People come and tell me one that I've missed. I've not had a new one since the spring, and I don't like to think why."),
        "dwm_diver": ("Diver Sam Pell", "human", "male", 57, "left", "I've been down the outside of it as far as I can hold my breath. It's cut as clean as cheese. There was a drainpipe sticking out, about forty feet down, and I put my ear on it. I'll not say what I thought I heard."),
        "dwm_bell": ("Bellringer Faye Dunmore", "human", "female", 46, "down", "I ring it for supper, and I ring it for fog. Some nights I stop, and I could swear that it carries on for one more. It's an echo. There's a big hole over there, so you'd expect an echo."),
        "dwm_baker": ("Baker Jonah Crumb", "human", "male", 60, "left", "That's my shop. That's the front of it. I'd nipped out to see about some flour, and there was a tray in the oven. They'd have been cheese ones. I've never been able to have a cheese one since."),
        "dwm_mapmaker": ("Surveyor Edda Lyle", "human", "female", 29, "up", "I've measured it forty times. It's got eight points, and it's exact to the inch. It took the walls, and it took the ground that the walls stood on, and it left a man's hat on a post. I can't make the numbers mean anything."),
        "dwm_stair": ("Mason Griff Ottaway", "dwarf", "male", 12, "right", "I've cut two hundred and eleven steps down that wall. Everybody thinks that I'm daft. But a hole's got a bottom, hasn't it? And I'm sure there's somebody knocking. It's three, and then a stop, and then three."),
        "dwm_fisher": ("Cockler Jem Sands", "human", "male", 61, "down", "You want to watch the flats. They've got hydra now. We never used to have them, because the city'd make a noise and they'd stop away. You miss a noise. I'll teach you to fish, if you like, and we needn't talk."),
        "dwm_light": ("Keeper Barnaby Stell", "human", "male", 20, "left", "Nobody's come past this light in three years, except for you, and you walked. I still trim it. I had a wife on Baker's Row, and she always said that she could see it from the bed."),
    })]

COUNSEL = {"dwm_innkeeper", "dwm_shop", "dwm_smith", "dwm_chief", "dwm_manners", "dwm_cook", "dwm_herbs", "dwm_hides", "dwm_gate", "dwm_poet", "dwm_twins", "dwm_nurse", "dwm_fisher2", "dwm_tauren",
           "dwm_innkeeper2", "dwm_shop2", "dwm_lamplighter", "dwm_harbor", "dwm_list", "dwm_diver", "dwm_bell"}
HUB_GIVERS = COUNSEL | {"mh_tf_az_old_sailor", "taurajo_elder"}
ELSEWHERE = {
    "dwm_road_scout": ("drowned_road", (24, 96), ("Scout Rethka Farstep", "orc", "female", 4, "right", "It's a good road. I'll say that for them. You could've marched ten thousand up it in a day. I counted the stones on the first bit, and somebody's scratched a name on every one.")),
    "dwm_seer": ("drowned_road", (112, 146), ("Far-Walker Ohanze", "tauren", "male", 9, "down", "There were nineteen of us at Blackhoof, and it burned in one night. I was away. I've come back to sit with them for a while. The fire doesn't need much wood, but I like to see it.")),
    "dwm_sergeant": ("drowned_road", (208, 124), ("Sergeant Wyll Amberton", "human", "male", 47, "down", "Halt. Or don't, there's only me and five others. We were posted to the end of the road, and we were told that we'd be relieved on the Tuesday. I've still got the order. It's quite clear.")),
    "dwm_hermit": ("drowned_road", (164, 62), ("Hob Tansy, Who Keeps Out of It", "human", "male", 32, "right", "I don't know anything about her. I live next door, and I mind my own business. If somebody was to ask me what the smoke was, I'd say that it was Tuesday.")),
    "dwm_stonemaul": ("wyrmbog", (190, 68), ("Grandfather Stonemaul", "ogre", "male", 14, "left", "This was the big hold. We'd three hundred at the table. It came down in the night, and it had claws like doors, and it wasn't even looking at us. It was only landing.")),
    "dwm_eggman": ("wyrmbog", (52, 34), ("Egg-Broker Vizzik", "goblin", "male", 5, "down", "They're a delicacy! You take the top off, and you've got about four seconds. I had two partners when I started. One of them's still got most of a hand.")),
    "dwm_doorwatch": ("wyrmbog", (184, 158), ("Ysolde Marn, Who Watches the Door", "human", "female", 41, "up", "I've been here for eleven years, and I've never seen it open. I've seen it shut, though. That's what worries me. You can only see a door shut if it's been open, and I only looked away to sneeze.")),
}
FACTIONS = {"dwm_road_scout": "orgrimmar", "taurajo_elder": "orgrimmar", "dwm_eggman": "steamwheedle_cartel"}
DEFAULT_FACTION = "the_long_table"
CACHES = {ROAD: (3, 38), RIM: (2, 41), WYRM: (3, 43)}
FOUND = {
    "glade": ["Somebody had a camp here, on the only dry bit for a mile. They've left their kettle.", "The reeds have been tied back with string, very neatly, by somebody who meant to come again.", "There's a flat stone here with a cup on it, and the cup's got a lid."],
    "behind": ["It's in behind the roots, where you'd have to be the right height to see it.", "It's been wrapped up in oilcloth and pushed in as far as an arm would go."],
    "island": ["There's solid ground out here, and somebody else has found it before you.", "You can't see this from the shore. You can see the shore from it very well."],
}
from tools.dustwallow_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
