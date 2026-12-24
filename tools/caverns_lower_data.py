"""The Caverns of Time's creatures and rares in the ages underneath and the Red Court (docs/caverns_of_time_brief.md). Read by
tools/build_caverns_content.py, which has the first three ages in it and all of the rules. Everything's level 60. Borrowed pictures
until Kyle's sheets CC1 and CC2 are cut."""
SEA, BURN, GROWN, UNDER, COURT = "The Stopped Sea", "The Long Burning", "The Grown-Over City", "Under the Drag", "The Red Court"


def _m(template, sprite, shape, school, names, where, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    # ================================================================ the Stopped Sea
    "Sea-Glass Swimmer": _m("elemental_bruiser", "elemental_water", "warrior", "frost", ["Glass Arm", "Long Stroke", "Swum Through"], SEA),
    "Foam-Shell Crab": _m("beast_large", "sea_spur_crab", "bruiser", "physical", ["Slow Claw", "Frozen Spray", "Shut Like a Door"], SEA),
    "Clockwing Gull": _m("beast_fast", "cs_stormcrest_gull", "beast", "physical", ["Same Dive Again", "Snatched Chip", "Pecked on the Hour"], SEA),
    "Gust Left Over": _m("elemental_bruiser", "cs_wind_sprite", "caster", "nature", ["Cold Draught", "Doors Banging", "Off Your Feet"], SEA),
    "Drowned Lamplighter": _m("undead_warrior", "pl_darrowshire_ghost", "warrior", "shadow", ["Wet Sleeve", "Boat Hook", "Come In Under"], SEA),
    "Boat Hermit": _m("beast_large", "crab_giant_2", "bruiser", "physical", ["Dropped Keel", "Backed Into It", "Bailing Out"], SEA),
    "Stopped Swordfish": _m("beast_fast", "coral_reef_shark", "beast", "frost", ["Point First", "Hung in the Air", "Cut on the Way Past"], SEA),
    "The Same Seagull": _m("beast_fast", "vy_storm_hawk", "rare", "physical", ["Your Lunch", "Your Lunch, Again", "Laughing at You", "It's Been the Same One the Whole Time"], SEA, 1.9),
    "First Mate Corrigan": _m("undead_warrior", "dm_noble_general", "rare", "shadow", ["All Hands", "Belaying Pin", "Keelhauled", "He's Still Got Six Hours of His Watch to Go"], SEA, 1.9),
    "Whatever Was Under the Wave": _m("beast_large", "abyss_gulper_eel", "rare", "frost", ["Shadow on the Bottom", "Mouth Like a Cellar", "Dragged Off the Shelf", "It Was About to Come Up"], SEA, 1.9),
    "The Sunset's Own": _m("elemental_bruiser", "elemental_fire_3", "rare", "fire", ["Last Light", "In Your Eyes", "Burnt Copper", "It Isn't Allowed to Go Down"], SEA, 1.9),
    # ================================================================ the Long Burning
    "Street Constable, Second Class": _m("humanoid_warrior", "fw_felguard", "warrior", "physical", ["Move Along", "Truncheon", "Down at the Station"], BURN),
    "Toll Collector": _m("humanoid_warrior", "doomguard_1", "bruiser", "fire", ["Exact Change", "Late Fee", "Repossessed"], BURN),
    "Broom Imp": _m("demon_caster", "imp_2", "caster", "fire", ["Hot Ashes", "Swept Up", "Missed a Bit"], BURN),
    "Old Kennel Hound": _m("demon_hound", "felhound_3", "beast", "shadow", ["Grey Muzzle", "Bad Tempered", "Won't Let Go of the Sleeve"], BURN),
    "Cadet of the Ninth": _m("humanoid_warrior", "fw_satyr_trickster", "warrior", "shadow", ["Practice Sword", "By the Book", "Extra Credit"], BURN),
    "Paving Infernal": _m("elemental_bruiser", "fw_infernal", "bruiser", "fire", ["Loose Slab", "Resurfaced", "Closed for Repairs"], BURN),
    "Chained Flame": _m("elemental_bruiser", "elemental_fire_2", "caster", "fire", ["Spat Cinder", "End of the Chain", "Never Been Outside"], BURN),
    "Wine-Fed Alderman": _m("humanoid_warrior", "fw_boss_hold_warden", "bruiser", "shadow", ["Points of Order", "Red Vintage", "Motion Carried"], BURN),
    "The Inspector of Hedges": _m("humanoid_warrior", "fw_doomguard", "rare", "fire", ["Measuring Rod", "Not to Regulation", "Trimmed", "There Haven't Been Any Hedges for Nine Hundred Years"], BURN, 1.9),
    "Employee of the Age": _m("demon_caster", "fw_boss_corrupted_ancient", "rare", "shadow", ["Rubber Stamp", "In Triplicate", "Working Through Lunch", "He Hasn't Had a Day Off Since the Invasion"], BURN, 1.9),
    "Somebody's Good Dog": _m("demon_hound", "taf_kennel_felhound", "rare", "shadow", ["Sat on Your Feet", "Wouldn't Drop It", "Rolled Right Over", "His Tag Says Biscuit"], BURN, 1.9),
    "The Last Bonfire": _m("elemental_bruiser", "elemental_fire_4", "rare", "fire", ["Old Timber", "Older Timber", "Still Hungry", "It Used to Be an Orchard"], BURN, 1.9),
    # ================================================================ the Grown-Over City
    "Ivy Guard": _m("undead_warrior", "az_ghost_guard", "warrior", "shadow", ["Halt, in the Name of Nobody", "Rusted Axe", "Grown Into the Wall"], GROWN),
    "Moss-Back Wolf": _m("beast_fast", "az_timber_wolf", "beast", "physical", ["Bitten Heel", "All Together", "Howl in the Valley"], GROWN),
    "Rust Walker": _m("elemental_bruiser", "cs_hauling_golem", "bruiser", "physical", ["Seized Arm", "Lets Off Steam", "Doesn't Know the War's Off"], GROWN),
    "Fern Kodo": _m("beast_large", "dm_ghost_kodo", "bruiser", "nature", ["Rooted Horn", "Through the Greenery", "Sat on the House"], GROWN),
    "Roost Wyvern": _m("beast_fast", "wt_wyvern", "beast", "physical", ["Tail Barb", "Off the Tower", "Two Talons"], GROWN),
    "Strangler Bloom": _m("beast_large", "ug_bloodpetal", "caster", "nature", ["Spat Pollen", "Round the Ankle", "Drowsy"], GROWN),
    "Rust-Red Stalker": _m("beast_fast", "panther_1", "beast", "shadow", ["Hot Breath", "Ribbon on Its Neck", "Doesn't Sleep"], GROWN),
    "Drill Sergeant Vorka": _m("undead_warrior", "dm_boss_kreeg", "rare", "shadow", ["Again", "Again, Maggot", "Drop and Give Me Twenty", "Nobody's Dismissed Her"], GROWN, 1.9),
    "The Queen of the Roost": _m("beast_large", "wt_wyvern_matriarch", "rare", "physical", ["Matriarch's Tail", "Beat of Wings", "Thrown Out of the Nest", "She Was Hatched in the Bank"], GROWN, 1.9),
    "Boomstick": _m("elemental_bruiser", "cs_rune_golem", "rare", "fire", ["One Last Shell", "Misfire", "Steam Whistle", "There's a Bird's Nest in His Hat"], GROWN, 1.9),
    "Old Ironjaw": _m("beast_large", "crocolisk_2", "rare", "physical", ["Jaws in the Lilies", "Rolled Under", "Took the Oar", "He Lives in the Auction House"], GROWN, 1.9),
    # ================================================================ Under the Drag
    "Drag Rat": _m("beast_fast", "rat_plague_1", "beast", "physical", ["Yellow Teeth", "Off With Your Bread", "Forty of Them"], UNDER),
    "Seepwater Ooze": _m("elemental_bruiser", "fw_toxic_ooze", "bruiser", "nature", ["Cold Slap", "Up the Trouser Leg", "Hard to Get Off"], UNDER),
    "Blind Cave Lurker": _m("beast_large", "wt_bark_lizard", "bruiser", "physical", ["Heard You", "Long Tongue", "Under the Ledge"], UNDER),
    "Lamp Thief": _m("humanoid_rogue", "goblin_sapper_1", "beast", "shadow", ["Lights Out", "Pocket Knife", "Knows These Tunnels"], UNDER),
    "Fevered Digger": _m("humanoid_warrior", "dm_grunt", "warrior", "shadow", ["Pick Handle", "Can't Stop Now", "Nearly Through"], UNDER),
    "Spore Creeper": _m("beast_large", "cs_bloated_toad", "caster", "nature", ["Puff", "Itching All Over", "Seeing Two of You"], UNDER),
    "Old Two-Lamps": _m("humanoid_rogue", "goblin_overseer", "rare", "shadow", ["The First Lamp", "The Second Lamp", "Dark as Anything", "He's Got Everybody's Lamps but His Own"], UNDER, 1.9),
    "The Foreman Who Dug Down": _m("humanoid_warrior", "dm_boss_gordok", "rare", "shadow", ["Bigger Pick", "Put Your Backs Into It", "Roof's Coming In", "Somebody's Promised Him the Bottom"], UNDER, 1.9),
    "Grandfather Rat": _m("beast_large", "rat_plague_2", "rare", "physical", ["No Teeth Left", "One Tooth Left", "Sat on Your Chest", "He's Older Than the Street Is"], UNDER, 1.9),
    # ================================================================ the Red Court
    "Oxblood Courtier": _m("humanoid_rogue", "scholo_boss_noble_lord", "beast", "shadow", ["A Low Bow", "Forgive My Glove", "Such a Pleasure"], COURT),
    "Lady-in-Waiting": _m("humanoid_caster", "scholo_boss_noble_lady", "caster", "shadow", ["Dropped Fan", "Long Red Train", "She's Been Waiting for Years"], COURT),
    "Lacquered Guard": _m("humanoid_warrior", "pl_death_knight", "warrior", "physical", ["Black Lance", "Eyes Front", "Stand Aside"], COURT),
    "Silver-Fingered Steward": _m("humanoid_rogue", "dm_noble_host", "warrior", "shadow", ["Top You Up", "Corkscrew", "He'll See to You"], COURT),
    "Collared Mosquito": _m("beast_fast", "cs_shardlight_bat", "beast", "shadow", ["Long Drink", "Whine in the Ear", "Back for More"], COURT),
    "Red Glass Hound": _m("beast_fast", "dw_three_age_wolf", "beast", "shadow", ["Splinter Bite", "Goes Where She Points", "Cut to Ribbons"], COURT),
    "Rose Wall": _m("elemental_bruiser", "cs_thorn_bramble", "bruiser", "nature", ["Thorn", "Closed Behind You", "In Full Flower"], COURT),
    "The Man Who Was Late to Dinner": _m("humanoid_warrior", "noble_armoured", "rare", "shadow", ["Terribly Sorry", "Won't Happen Again", "On His Knees", "It Was Eleven Minutes"], COURT, 1.9),
    "The Lady Who Wore the Same Red": _m("humanoid_caster", "scholo_boss_ghost_lady", "rare", "shadow", ["Such a Lovely Colour", "Unpicked", "Hem Coming Down", "She Hadn't Known"], COURT, 1.9),
    "The Portrait Painter": _m("humanoid_caster", "bloodelf_magister", "rare", "arcane", ["Hold Still", "Something About the Mouth", "Painted Over", "It Was a Very Good Likeness"], COURT, 1.9),
    "Her Second-Best Hound": _m("beast_large", "dw_tumour_wolf", "rare", "shadow", ["Good Girl", "Bad Girl", "Fetched Something", "The Best One's Out With Her"], COURT, 1.9),
}


def _t(*rows):
    return dict(rows)


TABLES = {
    SEA: {"open_zone": _t(("Sea-Glass Swimmer", 4), ("Gust Left Over", 3), ("Clockwing Gull", 3)), "subzones": {
        "The Last Beach": {"Foam-Shell Crab": 4, "Clockwing Gull": 4, "The Same Seagull": 0}, "The Sun Road": {"Sea-Glass Swimmer": 4, "Clockwing Gull": 3, "Stopped Swordfish": 2},
        "The Standing Waves": {"Stopped Swordfish": 4, "Sea-Glass Swimmer": 3, "Boat Hermit": 2, "First Mate Corrigan": 0}, "The Great One": {"Stopped Swordfish": 4, "Sea-Glass Swimmer": 4, "Whatever Was Under the Wave": 0},
        "The Round": {"Gust Left Over": 6, "Clockwing Gull": 2}, "The Light": {"Drowned Lamplighter": 5, "Boat Hermit": 3}, "The Sun": {"Sea-Glass Swimmer": 3, "Gust Left Over": 3, "The Sunset's Own": 0}}},
    BURN: {"open_zone": _t(("Broom Imp", 4), ("Paving Infernal", 3), ("Chained Flame", 3)), "subzones": {
        "The Outer Gate": {"Street Constable, Second Class": 4, "Toll Collector": 3}, "The Crossing": {"Toll Collector": 4, "Street Constable, Second Class": 4, "Employee of the Age": 0},
        "The Parade Ground": {"Street Constable, Second Class": 4, "Old Kennel Hound": 4, "Somebody's Good Dog": 0}, "The Burning Moon": {"Chained Flame": 5, "Broom Imp": 3, "The Last Bonfire": 0},
        "The Academy": {"Cadet of the Ninth": 6, "Wine-Fed Alderman": 2}, "The Fields": {"Old Kennel Hound": 4, "Chained Flame": 3, "Paving Infernal": 2}, "The Glasshouse": None, "The Old Quarter": None,
        "The Iron Hedge": {"Paving Infernal": 4, "Wine-Fed Alderman": 3, "The Inspector of Hedges": 0}}},
    GROWN: {"open_zone": _t(("Moss-Back Wolf", 4), ("Strangler Bloom", 3), ("Ivy Guard", 3)), "subzones": {
        "The Gate That Fell In": {"Ivy Guard": 5, "Rust Walker": 3}, "The Avenue": {"Ivy Guard": 4, "Moss-Back Wolf": 3, "Rust Walker": 2, "Boomstick": 0}, "The Drowned Market": {"Strangler Bloom": 4, "Moss-Back Wolf": 3, "Old Ironjaw": 0},
        "The Low Homes": None, "The Cold Forges": {"Rust Walker": 5, "Rust-Red Stalker": 3}, "The Quiet Lodge": {"Moss-Back Wolf": 4, "Strangler Bloom": 3}, "The Roost": {"Roost Wyvern": 6, "The Queen of the Roost": 0},
        "The Hall of Nobody": {"Ivy Guard": 5, "Rust-Red Stalker": 2, "Drill Sergeant Vorka": 0}, "The Orchard": {"Strangler Bloom": 3, "Fern Kodo": 3}, "The Open Pens": {"Fern Kodo": 5, "Moss-Back Wolf": 3}}},
    UNDER: {"open_zone": _t(("Drag Rat", 4), ("Seepwater Ooze", 3)), "subzones": {
        "The Way Down": {"Drag Rat": 5, "Seepwater Ooze": 3, "Grandfather Rat": 0}, "The Slit": {"Drag Rat": 3, "Lamp Thief": 3}, "Lamp Street": None, "The Moot": None, "The Warm End": None,
        "The Mushroom Rooms": {"Spore Creeper": 5, "Blind Cave Lurker": 3, "Old Two-Lamps": 0}, "The Long Stair": {"Blind Cave Lurker": 3, "Lamp Thief": 4, "Fevered Digger": 2}, "The Last Door": {"Fevered Digger": 6, "The Foreman Who Dug Down": 0}}},
    COURT: {"open_zone": _t(("Oxblood Courtier", 4), ("Collared Mosquito", 3), ("Red Glass Hound", 3)), "subzones": {
        "The South Gate": None, "The West Gate": {"Lacquered Guard": 4, "Oxblood Courtier": 3}, "The East Gate": {"Lacquered Guard": 4, "Collared Mosquito": 3}, "The Heart": {"Lacquered Guard": 6},
        "The Ministers' Walk": {"Oxblood Courtier": 4, "Silver-Fingered Steward": 4, "The Man Who Was Late to Dinner": 0}, "The Guests' Gardens": {"Lady-in-Waiting": 4, "Oxblood Courtier": 3, "The Lady Who Wore the Same Red": 0},
        "The Long Gallery": {"Lady-in-Waiting": 4, "Silver-Fingered Steward": 3, "The Portrait Painter": 0}, "The Kneeling Court": {"Lacquered Guard": 4, "Red Glass Hound": 4, "Her Second-Best Hound": 0}, "The Laundry": {"Collared Mosquito": 5, "Silver-Fingered Steward": 2},
        "The Orchard of Names": {"Rose Wall": 5, "Collared Mosquito": 3}, "The Empty Quarter": {"Red Glass Hound": 4, "Rose Wall": 3}}},
}
MODULES = {SEA: "stopped", BURN: "burning", GROWN: "grown", UNDER: "under", COURT: "redcourt"}

S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


RARE_POOLS = {
    "The Same Seagull": [("Chip-Stealer's Beak", "main_hand", "of the Quickblade", _w("dagger"), A), ("Cape of the Same Seagull", "back", "of the Falcon", _a("cloth"), A), ("Gull-Proof Hat", "head", "of the Physician", _a("cloth"), H), ("Lunch, Returned", "neck", "of the Restorer", None, H)],
    "First Mate Corrigan": [("Corrigan's Watch-Coat", "chest", "of the Vanquisher", _a("plate"), S), ("Six Hours to Go", "ring", "of the Hourglass", None, I), ("Deck-Walker's Boots", "feet", "of the Assassin", _a("leather"), A), ("The Mate's Pistol", "ranged", "of the Longbow", _w("gun"), A)],
    "Whatever Was Under the Wave": [("Cellar-Mouth Greaves", "feet", "of the Ramparts", _a("plate"), S), ("Shelf-Dragger's Hide", "chest", "of the Thornhide", _a("leather"), A), ("Tooth From Under the Wave", "main_hand", "of the Executioner", _w("sword_1h"), S), ("Drowned Bell-Rope", "waist", "of the Dawn", _a("mail"), H)],
    "The Sunset's Own": [("Rod of the Last Light", "ranged", "of the Pyre", _w("wand"), I), ("Burnt-Copper Mantle", "shoulder", "of the Pyre", _a("cloth"), I), ("Ring That Won't Go Down", "ring", "of the Physician", None, H), ("Evening-Coloured Kilt", "legs", "of the Stormcaller", _a("mail"), Y)],
    "The Inspector of Hedges": [("Measuring Rod, Regulation", "two_hand", "of the Soldier", _w("polearm"), S), ("Inspector's Clipped Gloves", "hands", "of the Witchfire", _a("cloth"), I), ("Hedge-Height Helm", "head", "of the Bulwark", _a("plate"), S), ("Badge of Hedges", "neck", "of the Sentinel", None, S)],
    "Employee of the Age": [("The Stamp", "main_hand", "of the Oracle", _w("mace_1h"), H), ("Sleeve-Garters of Good Conduct", "wrist", "of the Archmage", _a("cloth"), I), ("Unused Holiday", "trinket", "of the Archmage", None, I), ("Ledger of the Age", "off_hand", "of the Hourglass", None, I)],
    "Somebody's Good Dog": [("Biscuit's Collar", "neck", "of the Unbroken", None, S), ("Fetch-Worn Grips", "hands", "of the Nightstalker", _a("leather"), A), ("Hearthrug Cloak", "back", "of the Prophet", _a("cloth"), H), ("Good Dog's Girdle", "waist", "of the Champion", _a("plate"), S)],
    "The Last Bonfire": [("Applewood Staff, Charred", "two_hand", "of the Pyre", _w("staff"), I), ("Orchard-Ash Robe", "chest", "of the Restorer", _a("cloth"), H), ("Ember-Eaten Axe", "main_hand", "of the Berserker", _w("axe_1h"), S), ("Last Warm Boots", "feet", "of the Tidecaller", _a("mail"), I)],
    "Drill Sergeant Vorka": [("Vorka's Good Voice", "neck", "of the Warmonger", None, S), ("Parade Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Stick for Pointing", "main_hand", "of the Vanquisher", _w("mace_1h"), S), ("Boots You Could See Your Face In", "feet", "of the Sentinel", _a("plate"), S)],
    "The Queen of the Roost": [("Matriarch's Barb", "two_hand", "of the Longbow", _w("polearm"), A), ("Bank-Hatched Hauberk", "chest", "of the Beastmaster", _a("mail"), A), ("Nest-Thrown Bracers", "wrist", "of the Falcon", _a("mail"), A), ("Egg-Warmer's Wrap", "waist", "of the Lifebloom", _a("leather"), H)],
    "Boomstick": [("Boomstick's One Last Shell", "trinket", "of the Quickblade", None, A), ("Nest in a Hat", "head", "of the Restorer", _a("leather"), H), ("Rivet Gun of Old Boomstick", "ranged", "of the Beastmaster", _w("gun"), A), ("Steam-Whistle Gauntlets", "hands", "of the Tinkerer", _a("mail"), Y)],
    "Old Ironjaw": [("Auctioneer's Lost Gavel", "main_hand", "of the Hierophant", _w("mace_1h"), H), ("Ironjaw-Hide Leggings", "legs", "of the Thornhide", _a("leather"), A), ("Lily-Pad Buckler of Ironjaw", "off_hand", "of the Bulwark", _w("shield"), S), ("Bid Ring", "ring", "of the Archmage", None, I)],
    "Old Two-Lamps": [("The Other Lamp", "off_hand", "of the Pyre", None, I), ("Lamp-Thief's Soft Shoes", "feet", "of the Viper", _a("leather"), A), ("Snuffer", "main_hand", "of the Assassin", _w("dagger"), A), ("Hood With No Light On It", "head", "of the Nightstalker", _a("leather"), A)],
    "The Foreman Who Dug Down": [("The Bigger Pick", "two_hand", "of the Warmonger", _w("axe_2h"), S), ("Props-and-Planks Breastplate", "chest", "of the Ramparts", _a("plate"), S), ("Bottom-of-the-Shaft Signet", "ring", "of the Berserker", None, S), ("Roof-Fall Shoulders", "shoulder", "of the Crusade", _a("plate"), X)],
    "Grandfather Rat": [("Grandfather's One Tooth", "main_hand", "of the Viper", _w("dagger"), A), ("Rat-Fur Mitts", "hands", "of the Swift Hand", _a("cloth"), H), ("Street-Old Tail Belt", "waist", "of the Quickblade", _a("leather"), A), ("Cheese Medal", "neck", "of the Prophet", None, H)],
    "The Man Who Was Late to Dinner": [("Eleven Minutes", "trinket", "of the Vanquisher", None, S), ("Apologetic Gorget", "neck", "of the Crusade", None, X), ("Knee-Worn Legplates", "legs", "of the Vanquisher", _a("plate"), S), ("Dinner Sword", "main_hand", "of the Soldier", _w("sword_1h"), S)],
    "The Lady Who Wore the Same Red": [("Gown of the Same Red", "chest", "of the Void", _a("cloth"), I), ("Unpicked Hem Slippers", "feet", "of the Witchfire", _a("cloth"), I), ("Pin From Somebody's Hair", "main_hand", "of the Void", _w("dagger"), I), ("Dance-Card Choker", "neck", "of the Swift Hand", None, H)],
    "The Portrait Painter": [("The Mouth, Nearly Right", "off_hand", "of the Swift Hand", None, H), ("Painter's Spattered Cuffs", "wrist", "of the Lifebloom", _a("leather"), H), ("Palette-Knife Wand", "ranged", "of the Moon", _w("wand"), I), ("Good-Likeness Mask", "head", "of the Dawn", _a("mail"), H)],
    "Her Second-Best Hound": [("Second-Best Collar", "neck", "of the Assassin", None, A), ("Red-Glass Fang", "main_hand", "of the Falcon", _w("sword_1h"), A), ("Kennel-Mistress's Spaulders", "shoulder", "of the Beastmaster", _a("mail"), A), ("Fetched Leg-Guards", "legs", "of the Tidecaller", _a("mail"), I)],
}
_N = {"slots": 28, "active_percent": 0.45}
NODES = {
    "stopped_sea": dict(_N, table={"herb_dreamfoil": 3, "ore_truesilver": 2, "ore_thorium": 4, "wood_ebonthorn_stump": 1}), "long_burning": dict(_N, table={"ore_ashen_steel": 5, "ore_thorium": 4, "herb_firebloom": 3, "wood_ebonthorn_stump": 1}),
    "grown-over_city": dict(_N, table={"herb_golden_sansam": 4, "herb_dreamfoil": 4, "wood_ebonthorn_stump": 5, "ore_thorium": 2}), "under_the_drag": dict(_N, table={"ore_thorium": 5, "ore_ashen_steel": 4, "herb_dreamfoil": 3}),
    "red_court": dict(_N, table={"herb_golden_sansam": 4, "herb_firebloom": 4, "ore_truesilver": 2, "wood_ebonthorn_stump": 2}),
}
