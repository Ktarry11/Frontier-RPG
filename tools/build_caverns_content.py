#!/usr/bin/env python3
"""The Caverns of Time's creatures, first three ages: the outside maps' animals and people, their rares and rare loot, the
encounter tables, zone levels and gathering. Idempotent.

    PYTHONPATH=. python3 tools/build_caverns_content.py          # then tools/build_caverns_all.py

docs/caverns_of_time_brief.md. Everything's level 60. What's gone wrong in every age is the same: a fever that's come down
through the cracks from somebody nobody names. In the First Morning it's in a few animals, in the Night Before it's in the
people who've had her wine, and in the Quiet Azeroth there's something else as well: the Unarrived, who are the shapes of the
people who never came, walking about looking for where they live.

The First Morning's animals have the names that Pip Thistledew gave them. Kyle's sheet CC1 draws them when it comes: until
then each one's a picture we had. `NEW_ART` says which.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools import build_desolace_content as D  # noqa: E402
from tools import build_silithus_content as SI  # noqa: E402
from tools.build_return_voyage_content import CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, loot_audit  # noqa: E402

RARE_LOOT = ROOT / "data/loot/caverns_rare_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
SHORE, HILLS, LANTERN, ROAD, QUIET = "The Unnamed Shore", "The Unfinished Hills", "The Lantern Provinces", "The Moon Road", "The Quiet Azeroth"
ZONES = (SHORE, HILLS, LANTERN, ROAD, QUIET)
ZONE_LEVELS = {z: [60, 60] for z in ZONES + ("The Long Lodge", "First Fire", "Lanternwake", "The Last Open Shop")}
RARE_ILVL = 67


def _m(template, sprite, shape, school, names, where, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
ROSTER = {
    # ================================================================ the Unnamed Shore
    "Thrumble": _m("beast_large", "cs_glow_toad", "bruiser", "nature", ["Belly Flop", "Enormous Hop", "Sat Upon"], SHORE),
    "Lesser Thrumble": _m("beast_fast", "cs_bloated_toad", "beast", "nature", ["Slap", "Sticky Tongue", "Stinging Slime"], SHORE),
    "Mossback Wander": _m("beast_large", "cs_mosshorn_elk", "bruiser", "physical", ["Green Antler", "Leaning On You", "Walked Straight Through"], SHORE),
    "Fernstalker": _m("beast_fast", "ug_dakotaraptor", "beast", "physical", ["First Claw", "Sudden Leap", "Torn Open"], SHORE),
    "Wadewing": _m("beast_fast", "vy_raptor_bird", "beast", "physical", ["Spear Beak", "Wing Buffet", "Held Under"], SHORE),
    "Tidepool Clatter": _m("beast_large", "kelp_kelp_crab", "bruiser", "physical", ["Big Claw", "Bigger Claw", "Pinned to the Sand"], SHORE),
    "Fever-Lit Moth": _m("beast_fast", "cs_lantern_moth", "beast", "fire", ["Hot Wings", "Circling Closer", "Feverish Dust"], SHORE),
    "Fevered Thrumble": _m("beast_large", "cs_sap_wraith", "bruiser", "shadow", ["Burning Belly", "Can't Keep Still", "Red Sweat"], SHORE),
    "Kevin": _m("beast_large", "raptor_3", "rare", "physical", ["Kevin's Bite", "Kevin Bites Again", "Won't Let Go", "Everybody Knows Kevin"], SHORE, 1.9),
    "Bother": _m("beast_fast", "vy_war_bird", "rare", "nature", ["Peck", "Peck on the Same Spot", "Stolen Hat", "Oh, Bother"], SHORE, 1.9),
    "One Toe Too Many": _m("beast_large", "sb_charged_boar", "rare", "physical", ["Six-Toed Kick", "Heavy Landing", "Flattened", "It Had Meant to Stop at Five"], SHORE, 1.9),
    "The Mother of Everything Small": _m("beast_large", "cs_rare_underside_mother", "rare", "nature", ["Patient Claw", "All of Them at Once", "Fetched Back", "Not Near the Nursery"], SHORE, 1.9),
    # ================================================================ the Unfinished Hills
    "Rough Cut": _m("elemental_bruiser", "golem_stone_2", "bruiser", "physical", ["Square Fist", "Shoulder Barge", "Knocked Flat"], HILLS),
    "Block-Hauler": _m("elemental_bruiser", "cs_hauling_golem", "bruiser", "physical", ["Swung Block", "Set Down Hard", "In the Way"], HILLS),
    "Chisel-Hand": _m("elemental_bruiser", "cs_sawblade_construct", "warrior", "physical", ["Chisel", "Second Pass", "Taken Down a Size"], HILLS),
    "Plumb Wisp": _m("elemental_bruiser", "cs_downward_wisp", "caster", "arcane", ["True Line", "Dead Weight", "Pulled Straight"], HILLS),
    "Clay Grazer": _m("beast_large", "md_dreamt_stag", "beast", "nature", ["Soft Horn", "Wet Clay", "Left a Dent"], HILLS),
    "Half a Ram": _m("beast_fast", "um_stitched_stag", "beast", "physical", ["Front Half", "Charge, Mostly", "Dazed by the Good End"], HILLS),
    "Fold Cat": _m("beast_fast", "sk_sky_lion", "beast", "physical", ["New Claws", "Off the High Fold", "Opened Up"], HILLS),
    "Fevered Clay": _m("elemental_bruiser", "ae_crystal_golem", "bruiser", "shadow", ["Running Hand", "Won't Set", "Red in the Cracks"], HILLS),
    "Second Draft": _m("elemental_bruiser", "titan_stone_keeper", "rare", "arcane", ["Better Than the First", "Rubbed Out", "Start Again", "There Won't Be a Third"], HILLS, 1.9),
    "Wrong Number of Legs": _m("beast_large", "cs_measuring_construct", "rare", "physical", ["This Leg", "And This Leg", "Tangled", "They Did Say That They'd Fix It"], HILLS, 1.9),
    "The Foreman's Dog": _m("beast_large", "ae_construct_hound", "rare", "physical", ["Iron Teeth", "Off the Lead", "Good at Its Job", "Nobody's Called It In"], HILLS, 1.9),
    "Off by an Inch": _m("elemental_bruiser", "cs_plumb_line_wisp", "rare", "arcane", ["A Little to the Left", "Swinging Weight", "Marked for Removal", "It's the Only Mistake on the Plan"], HILLS, 1.9),
    # ================================================================ the Lantern Provinces
    "Clipped Warden": _m("elemental_bruiser", "cs_topiary_sentinel", "bruiser", "nature", ["Hedge Fist", "Shears", "Kept Off the Lawn"], LANTERN),
    "Canal Serpent": _m("beast_fast", "az_serpent_hatchling", "beast", "frost", ["Cold Bite", "Under the Bridge", "Towed"], LANTERN),
    "Rosewalk Saber": _m("beast_fast", "saber_cat", "beast", "physical", ["Raking Claw", "Out of the Roses", "Bleeding Badly"], LANTERN),
    "Garden Engine": _m("elemental_bruiser", "az_arcane_construct", "caster", "arcane", ["Pruning Beam", "Watering Hour", "Weeded"], LANTERN),
    "Lamp-Drunk Moth": _m("beast_fast", "wt_leafwing_moth", "beast", "nature", ["Soft Wings", "Straight at Your Face", "Itching Powder"], LANTERN),
    "Fever-Bright Guest": _m("humanoid_rogue", "dm_noble_lady", "beast", "shadow", ["Dance With Me", "Again, Again", "Never Tired"], LANTERN),
    "Fever-Bright Footman": _m("humanoid_warrior", "dm_noble_host", "warrior", "shadow", ["Silver Tray", "May I Take Your Coat", "He Insists"], LANTERN),
    "The Best Dancer": _m("humanoid_rogue", "scholo_boss_noble_lady", "rare", "shadow", ["First Dance", "Spun Round", "Led by the Wrist", "She Hasn't Sat Down for Nine Days"], LANTERN, 1.9),
    "Old Snips": _m("elemental_bruiser", "cs_grove_treant", "rare", "nature", ["Snip", "Snip, Snip", "Shaped", "There's a Bird Nesting in Him"], LANTERN, 1.9),
    "The Lake's Own": _m("beast_large", "az_serpent_hatchling", "rare", "frost", ["Older Than the Lake", "The Moon Goes Out", "Held in the Deep End", "They Dug It Around Him"], LANTERN, 1.9),
    "Lord Verrin, Who Feels Marvellous": _m("humanoid_warrior", "scholo_boss_noble_lord", "rare", "shadow", ["A Firm Handshake", "Never Better", "Look at This!", "He Was Dead in the Spring"], LANTERN, 1.9),
    # ================================================================ the Moon Road
    "Road Sentinel": _m("elemental_bruiser", "ae_sentinel", "warrior", "arcane", ["Halt", "Moon-Glass Blade", "Turned Back"], ROAD),
    "Eclipse Shade": _m("undead_caster", "cs_mirror_shade", "caster", "shadow", ["A Bit Darker", "Thirteenth Night", "Counted Out"], ROAD),
    "Garden Saber": _m("beast_fast", "saber_cat", "beast", "physical", ["Raking Claw", "Over the Wall", "Bleeding Badly"], ROAD),
    "Cracklight Imp": _m("demon_caster", "imp_1", "caster", "fire", ["Green Spit", "Catch", "Still Burning"], ROAD),
    "Cracklight Scout": _m("humanoid_warrior", "fw_felguard", "warrior", "physical", ["Notched Axe", "First One In", "Got Through"], ROAD),
    "Recovered Patient": _m("humanoid_warrior", "dm_noble_general", "warrior", "shadow", ["Stronger Than She Looks", "Out of Bed", "Thank You, Nurse"], ROAD),
    "Red-Thread Courier": _m("humanoid_rogue", "az_ghost_noble", "beast", "shadow", ["Pinprick", "Quick Delivery", "Tied On Tight"], ROAD),
    "First Through the Gap": _m("humanoid_warrior", "az_doomguard_sentinel", "rare", "fire", ["Early", "Wings in a Small Room", "Marked for the Rest of Them", "He Was Told to Wait"], ROAD, 1.9),
    "Lady Much Better": _m("humanoid_rogue", "scholo_boss_ghost_lady", "rare", "shadow", ["A Little Colour in Her Cheeks", "Up and About", "Do Sit Down", "The Nurse Doesn't Go In Any More"], ROAD, 1.9),
    "The Ninth Stone": _m("elemental_bruiser", "cs_cracked_rune_golem", "rare", "nature", ["Black Marble", "Cracked Right Across", "Green Light", "It Was Only Ever Meant to Be Walked On"], ROAD, 1.9),
    "Captain of the Wrong Side": _m("humanoid_warrior", "nightelf_sentinel", "rare", "physical", ["Moonglaive", "Open the Gate", "Nobody Will Remember", "She's Been Promised a Year"], ROAD, 1.9),
    # ================================================================ the Quiet Azeroth
    "Unarrived Traveller": _m("undead_caster", "dw_dancing_ghost", "caster", "shadow", ["Do You Know Me", "Wrong Door", "Still Looking"], QUIET),
    "Unarrived Builder": _m("undead_warrior", "pl_silver_hand_ghost", "warrior", "shadow", ["Tools of the Trade", "It Goes Here", "Measured for a Room"], QUIET),
    "Unarrived Watchman": _m("undead_warrior", "az_ghost_guard", "warrior", "shadow", ["Lamp in the Eyes", "Who's There", "Locked Up for the Night"], QUIET),
    "Fever-Struck Boar": _m("beast_fast", "boar_2", "beast", "physical", ["Tusk", "Blind Charge", "Running Hot"], QUIET),
    "Fever-Struck Kodo": _m("beast_large", "kodo_1", "bruiser", "physical", ["Horn Toss", "Can't Stop", "Trodden On"], QUIET),
    "Fever-Struck Prowler": _m("beast_fast", "panther_1", "beast", "physical", ["Rake", "Out of the Gold Grass", "Won't Lie Down"], QUIET),
    "Quiet Coast Crawler": _m("beast_large", "crab_giant_1", "bruiser", "physical", ["Slow Pincer", "Sideways, Fast", "Shut Tight"], QUIET),
    "Thunder Ridge Longtail": _m("beast_large", "basilisk", "bruiser", "nature", ["Tail", "Static in the Teeth", "Numb"], QUIET),
    "The Welcoming Party": _m("undead_caster", "scholo_ghost_servant", "rare", "shadow", ["There You Are", "We Kept You a Plate", "Come In Out of the Dark", "They've Been Waiting for Years"], QUIET, 1.9),
    "Somebody's Dog": _m("beast_fast", "az_ghost_hound", "rare", "shadow", ["Won't Fetch", "Jumped Up At", "Pulled by the Sleeve", "He's Still Listening for the Door"], QUIET, 1.9),
    "Old Unhunted": _m("beast_large", "boar_4", "rare", "physical", ["Tusks to the Ground", "Nobody Ever Came", "Through the Fence", "Forty Years Without a Scratch"], QUIET, 1.9),
    "The Man With the List": _m("undead_warrior", "pl_darrowshire_ghost", "rare", "shadow", ["You're Not On Here", "Crossed Through", "Read Out Twice", "It Has Everybody's Name On It"], QUIET, 1.9),
}
RARES = {n for n, r in ROSTER.items() if r[3]}
#: the picture each one gets from sheet CC1, once it's cut (docs/caverns_art_prompts.md)
NEW_ART = {}


def _t(*rows):
    return {k: v for k, v in rows}


TABLES = {
    SHORE: {"open_zone": _t(("Lesser Thrumble", 4), ("Thrumble", 3), ("Mossback Wander", 3), ("Fernstalker", 2)), "subzones": {
        "The Unnamed Door": None, "The Ring of First Fire": None, "The Nursery": {"Mossback Wander": 4, "Lesser Thrumble": 4, "The Mother of Everything Small": 0},
        "The Warm Shallows": {"Tidepool Clatter": 5, "Wadewing": 3, "Bother": 0}, "The Tall Ferns": {"Fernstalker": 5, "Fever-Lit Moth": 3, "Kevin": 0},
        "The First Print": {"Wadewing": 4, "Thrumble": 3, "Fevered Thrumble": 3}, "The Prints": {"Fevered Thrumble": 3, "Wadewing": 3, "Lesser Thrumble": 3, "One Toe Too Many": 0},
        "The Hill Road": {"Mossback Wander": 4, "Fernstalker": 3}}},
    HILLS: {"open_zone": _t(("Fold Cat", 4), ("Clay Grazer", 3), ("Rough Cut", 3)), "subzones": {
        "The Finished Side": {"Fold Cat": 4, "Clay Grazer": 3, "Half a Ram": 3}, "The High Folds": {"Fold Cat": 5, "Half a Ram": 3, "Wrong Number of Legs": 0},
        "The End of the River": {"Clay Grazer": 3, "Rough Cut": 3, "Chisel-Hand": 2}, "The Blocks": {"Rough Cut": 4, "Block-Hauler": 4, "Chisel-Hand": 3, "Second Draft": 0},
        "The Clay": {"Fevered Clay": 4, "Plumb Wisp": 3, "Clay Grazer": 3}, "The Yard Wall": {"Chisel-Hand": 4, "Block-Hauler": 4, "The Foreman's Dog": 0},
        "The Plumb Line": {"Plumb Wisp": 5, "Fevered Clay": 3, "Off by an Inch": 0}, "The Dry Bed": {"Fevered Clay": 4, "Half a Ram": 3}}},
    LANTERN: {"open_zone": _t(("Lamp-Drunk Moth", 4), ("Rosewalk Saber", 3), ("Clipped Warden", 3)), "subzones": {
        "The Moonlit Door": None, "The Festival Green": None, "The Moon": {"Canal Serpent": 5, "Lamp-Drunk Moth": 3, "The Lake's Own": 0},
        "The Terraces": {"Clipped Warden": 4, "Garden Engine": 3, "Fever-Bright Footman": 2, "Lord Verrin, Who Feels Marvellous": 0}, "The Night Farms": {"Lamp-Drunk Moth": 4, "Rosewalk Saber": 3, "Fever-Bright Footman": 2},
        "The Glasshouses": {"Garden Engine": 5, "Lamp-Drunk Moth": 3}, "The West Gardens": {"Clipped Warden": 5, "Rosewalk Saber": 3, "Old Snips": 0},
        "The Outer Gate": {"Fever-Bright Guest": 4, "Fever-Bright Footman": 4}, "The Rose Walk": {"Rosewalk Saber": 4, "Fever-Bright Guest": 4, "The Best Dancer": 0}}},
    ROAD: {"open_zone": _t(("Eclipse Shade", 4), ("Garden Saber", 3), ("Road Sentinel", 3)), "subzones": {
        "The First Dark": {"Eclipse Shade": 5, "Garden Saber": 2}, "The Waxing": {"Eclipse Shade": 3, "Road Sentinel": 4}, "The Full Moon": None,
        "The Waning": {"Road Sentinel": 4, "Eclipse Shade": 3, "Red-Thread Courier": 2, "The Ninth Stone": 0}, "The Last Dark": {"Cracklight Imp": 4, "Cracklight Scout": 4},
        "The Villas": {"Garden Saber": 3, "Recovered Patient": 4, "Red-Thread Courier": 3, "Lady Much Better": 0}, "The Moon Guard's Camp": None, "The Pilgrims' Rest": {"Garden Saber": 4, "Eclipse Shade": 3},
        "The Quarantine": {"Recovered Patient": 5, "Red-Thread Courier": 3, "Captain of the Wrong Side": 0}, "The Green Light": {"Cracklight Scout": 5, "Cracklight Imp": 4, "First Through the Gap": 0}}},
    QUIET: {"open_zone": _t(("Fever-Struck Boar", 4), ("Fever-Struck Prowler", 3), ("Unarrived Traveller", 3)), "subzones": {
        "The Third Door": None, "Razor Hill": None, "Orgrimmar's Gate": {"Unarrived Watchman": 5, "Unarrived Traveller": 3, "The Man With the List": 0}, "The Valley": None, "The Crossroads": None,
        "The Outlines": {"Unarrived Builder": 5, "Unarrived Traveller": 4, "The Welcoming Party": 0}, "The Still Water": {"Fever-Struck Prowler": 4, "Fever-Struck Kodo": 4, "Old Unhunted": 0},
        "The Southfury": {"Fever-Struck Boar": 4, "Quiet Coast Crawler": 3}, "The Quiet Coast": {"Quiet Coast Crawler": 5, "Unarrived Traveller": 3, "Somebody's Dog": 0},
        "Thunder Ridge": {"Thunder Ridge Longtail": 5, "Fever-Struck Boar": 3}}},
}

S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "Kevin": [("Kevin's Best Tooth", "main_hand", "of the Quickblade", _w("dagger"), A), ("Kevin-Bitten Bracers", "wrist", "of the Unbroken", _a("plate"), S),
              ("Kevin-Proof Leggings", "legs", "of the Thornhide", _a("leather"), A), ("Kevin's Own Feather", "neck", "of the Tempest", None, I)],
    "Bother": [("Bother-Down Mantle", "shoulder", "of the Dawn", _a("cloth"), H), ("Stolen Hat of Bother", "head", "of the Longbow", _a("mail"), A),
               ("The Bother Egg", "off_hand", "of the Physician", None, H), ("Ring Out of the Nest", "ring", "of the Falcon", None, A)],
    "One Toe Too Many": [("The Sixth Toe", "main_hand", "of the Berserker", _w("mace_1h"), S), ("Wide-Fitting Boots", "feet", "of the Ramparts", _a("plate"), S),
                         ("Muddy Print Belt", "waist", "of the Beastmaster", _a("mail"), A), ("Hoof-Bone Signet", "ring", "of the Champion", None, S)],
    "The Mother of Everything Small": [("Nest-Lined Robe", "chest", "of the Lifebloom", _a("cloth"), H), ("Patience of Small Things", "trinket", "of the Restorer", None, H),
                                       ("Brooding Gloves", "hands", "of the Restorer", _a("leather"), H), ("Shell-Fragment Hauberk", "chest", "of the Stormcaller", _a("mail"), Y)],
    "Second Draft": [("Corrected Greatsword", "two_hand", "of the Executioner", _w("sword_2h"), S), ("Second-Draft Cowl", "head", "of the Archmage", _a("cloth"), I),
                     ("Rubbed-Out Girdle", "waist", "of the Soldier", _a("plate"), S), ("The Better Idea", "trinket", "of the Hourglass", None, I)],
    "Wrong Number of Legs": [("Extra Leggings", "legs", "of the Falcon", _a("mail"), A), ("Fifth-Leg Polearm", "two_hand", "of the Warmonger", _w("polearm"), S),
                             ("Tangle-Foot Slippers", "feet", "of the Void", _a("cloth"), I), ("Spare Kneecap", "neck", "of the Bulwark", None, S)],
    "The Foreman's Dog": [("Iron Dog Collar", "neck", "of the Vanquisher", None, S), ("Fetched Chisel", "main_hand", "of the Assassin", _w("dagger"), A),
                          ("Kennel-Bronze Pauldrons", "shoulder", "of the Crusade", _a("plate"), X), ("Whistled-For Cloak", "back", "of the Nightstalker", _a("cloth"), A)],
    "Off by an Inch": [("Crooked Wand", "ranged", "of the Witchfire", _w("wand"), I), ("Inch-Short Sleeves", "wrist", "of the Moon", _a("cloth"), I),
                       ("Band of the Near Miss", "ring", "of the Longbow", None, A), ("Left-Leaning Shield", "off_hand", "of the Sentinel", _w("shield"), S)],
    "The Best Dancer": [("Slippers of the Ninth Day", "feet", "of the Swift Hand", _a("cloth"), H), ("Dancing Knife", "main_hand", "of the Quickblade", _w("dagger"), A),
                        ("Last-Dance Gloves", "hands", "of the Void", _a("cloth"), I), ("Ribbon-Bound Bracers", "wrist", "of the Viper", _a("leather"), A)],
    "Old Snips": [("Snips's Good Shears", "main_hand", "of the Vanquisher", _w("axe_1h"), S), ("Hedge-Heart Staff", "two_hand", "of the Oracle", _w("staff"), H),
                  ("Clipped-Leaf Shoulders", "shoulder", "of the Thornhide", _a("leather"), A), ("Nest Out of Old Snips", "off_hand", "of the Hierophant", None, H)],
    "The Lake's Own": [("Moon-Swallower's Scale", "back", "of the Torrent", _a("cloth"), I), ("Deep-End Greaves", "feet", "of the Sentinel", _a("plate"), S),
                       ("Lake-Eel Belt", "waist", "of the Dawn", _a("mail"), H), ("Pearl the Queen Dropped", "ring", "of the Torrent", None, I)],
    "Lord Verrin, Who Feels Marvellous": [("Verrin's Walking Stick, Thrown Away", "two_hand", "of the Warmonger", _w("mace_2h"), S), ("Unbuttoned Dress Coat", "chest", "of the Champion", _a("plate"), S),
                                          ("Verrin's Medicine Glass", "off_hand", "of the Witchfire", None, I), ("Loosened Signet", "ring", "of the Unbroken", None, S)],
    "First Through the Gap": [("Too-Early Axe", "two_hand", "of the Berserker", _w("axe_2h"), S), ("Gap-Scorched Leggings", "legs", "of the Pyre", _a("cloth"), I),
                              ("Doorway Helm", "head", "of the Ramparts", _a("plate"), S), ("Green-Lit Pendant", "neck", "of the Pyre", None, I)],
    "Lady Much Better": [("Bed-Jacket of Lady Much Better", "chest", "of the Prophet", _a("cloth"), H), ("Smelling Salts", "trinket", "of the Swift Hand", None, H),
                         ("Get-Well Gloves", "hands", "of the Restorer", _a("mail"), H), ("Turned-Down Coverlet", "back", "of the Hierophant", _a("cloth"), H)],
    "The Ninth Stone": [("Black Marble Maul", "two_hand", "of the Unbroken", _w("mace_2h"), S), ("Cracked-Plaza Legplates", "legs", "of the Bulwark", _a("plate"), S),
                        ("Chip of the Ninth Stone", "trinket", "of the Sentinel", None, S), ("Moonstep Boots", "feet", "of the Assassin", _a("leather"), A)],
    "Captain of the Wrong Side": [("Turncoat Glaive", "two_hand", "of the Falcon", _w("polearm"), A), ("Unpicked Moon Guard Tunic", "chest", "of the Viper", _a("leather"), A),
                                  ("Gate-Key Bow", "ranged", "of the Longbow", _w("bow"), A), ("Promise of a Year", "neck", "of the Nightstalker", None, A)],
    "The Welcoming Party": [("Plate They Kept Warm", "off_hand", "of the Ramparts", _w("shield"), S), ("Guest-Room Slippers", "feet", "of the Archmage", _a("cloth"), I),
                            ("Lamp Left On", "off_hand", "of the Moon", None, I), ("Embroidered With Your Name", "back", "of the Physician", _a("cloth"), H)],
    "Somebody's Dog": [("Chewed Leather Belt", "waist", "of the Nightstalker", _a("leather"), A), ("Collar With No Address", "neck", "of the Beastmaster", None, A),
                       ("Fetching Stick", "main_hand", "of the Oracle", _w("mace_1h"), H), ("Doormat Shoulders", "shoulder", "of the Falcon", _a("mail"), A)],
    "Old Unhunted": [("Forty-Year Tusk", "main_hand", "of the Champion", _w("sword_1h"), S), ("Unscratched Hide Leggings", "legs", "of the Lifebloom", _a("leather"), H),
                     ("Bristle-Backed Hood", "head", "of the Thornhide", _a("leather"), A), ("Fence-Breaker Gauntlets", "hands", "of the Warmonger", _a("plate"), S)],
    "The Man With the List": [("The List", "off_hand", "of the Void", None, I), ("Clerk's Long Coat", "chest", "of the Hourglass", _a("cloth"), I),
                              ("Crossing-Out Pen", "main_hand", "of the Archmage", _w("dagger"), I), ("Spectacles of the Man With the List", "head", "of the Tinkerer", _a("mail"), Y)],
}
_N = {"slots": 26, "active_percent": 0.42}
NODES = {
    "unnamed_shore": dict(_N, table={"herb_golden_sansam": 4, "herb_dreamfoil": 4, "wood_ebonthorn_stump": 3, "ore_thorium": 2}),
    "unfinished_hills": dict(_N, table={"ore_thorium": 5, "ore_ashen_steel": 3, "ore_truesilver": 1, "herb_golden_sansam": 3, "wood_ebonthorn_stump": 1}),
    "lantern_provinces": dict(_N, table={"herb_dreamfoil": 4, "herb_golden_sansam": 3, "wood_ebonthorn_stump": 4, "ore_truesilver": 1}),
    "moon_road": dict(_N, table={"herb_dreamfoil": 4, "ore_truesilver": 1, "ore_thorium": 4, "wood_ebonthorn_stump": 2}),
    "quiet_azeroth": dict(_N, table={"herb_golden_sansam": 3, "herb_firebloom": 4, "ore_thorium": 4, "ore_ashen_steel": 2, "wood_ebonthorn_stump": 2}),
}
# the ages underneath and the Red Court (tools/caverns_lower_data.py)
from tools import caverns_lower_data as LO  # noqa: E402
ROSTER.update(LO.ROSTER)
TABLES.update(LO.TABLES)
RARE_POOLS.update(LO.RARE_POOLS)
NODES.update(LO.NODES)
RARES = {n for n, r in ROSTER.items() if r[3]}
ZONE_LEVELS.update({z: [60, 60] for z in LO.MODULES})
SPRITE_HEAD = "    # THE CAVERNS OF TIME (generated by tools/build_caverns_content.py; do not edit by hand)\n"
SPRITE_FOOT = "    # end of the Caverns\n"


def check(rare_loot):
    import importlib
    from collections import Counter
    import creature_sprites as CS
    bad, named = [], set()
    mods = {SHORE: "shore", HILLS: "hills", LANTERN: "lantern", ROAD: "moonroad", QUIET: "quiet", **LO.MODULES}
    for zone, m in mods.items():
        t = TABLES[zone]
        declared = {s[0] for s in importlib.import_module(f"tools.handbuilt_caverns_{m}").SUBZONES}
        if set(t["subzones"]) != declared:
            bad.append(f"{zone} subzones disagree with the map: {sorted(set(t['subzones']) ^ declared)}")
        for sz, table in [("open", t["open_zone"])] + list(t["subzones"].items()):
            named |= set(table or {})
            bad += [f"{zone} / {sz}: {n} is rostered to {ROSTER[n][8]}" for n in table or {} if ROSTER[n][8] != zone]
    if named != set(ROSTER):
        bad.append(f"tables and roster differ: {sorted(named ^ set(ROSTER))}")
    if set(RARE_POOLS) != RARES:
        bad.append(f"rare pools and rares differ: {sorted(set(RARE_POOLS) ^ RARES)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    abil = Counter()
    for name, r in ROSTER.items():
        if not CS.sprite_path(r[4]).exists() and not CS.VARIANTS.get(r[4]):
            bad.append(f"{name}'s sprite {r[4]} is not on disk")
        prev = existing.get(name)
        if prev and (prev.get("ability_kit") != kit_slug(name) or prev.get("level_range") != [r[1], r[2]]):
            bad.append(f"{name} is already a different creature in creatures.json")
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
        abil.update(set(r[7]))
    names = [i["name"] for v in rare_loot.values() for i in v]
    SI.RARE_LOOT = RARE_LOOT
    import glob
    import re
    other = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if not p.endswith("caverns_rare_loot.json"):
            other.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8", errors="ignore")))
    dup, clash = [n for n, c in Counter(names).items() if c > 1], sorted(set(names) & other)
    if dup or clash:
        bad.append(f"item names: twice here {dup}, used elsewhere {clash}")
    return bad


def main():
    SI.SPRITE_HEAD, SI.SPRITE_FOOT = SPRITE_HEAD, SPRITE_FOOT
    from tools.build_caverns_bosses import CREATURES as BOSSES     # the seven raid-like bosses' pictures too
    SI.write_sprite_rules({**ROSTER, **{b: (None,) * 4 + (r[0],) for b, r in BOSSES.items()}})
    D.ROSTER = ROSTER
    rare_loot, rows = D._make_pool(RARE_POOLS, lambda n: RARE_ILVL, "cvr_")
    for v in rare_loot.values():
        for i in v:
            i["required_level"] = 60
    bad = check(rare_loot) + loot_audit(rows)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    creatures = {}
    for name, (template, lo, hi, mult, *_r) in ROSTER.items():
        creatures[name] = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            creatures[name]["boss_multiplier"] = mult
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): D.kit(n) for n in ROSTER}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(enc, raw)
    for zone, table in TABLES.items():
        e = enc["zones"].setdefault(zone, {})
        e["name"] = zone
        e["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        e["subzones"] = {s: ({"name": s, "safe": True, "creatures": {}} if c is None else {"name": s, "creatures": dict(c)}) for s, c in table["subzones"].items()}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    indent, newline = _detect_format(lv, raw)
    lv["zones"].update(ZONE_LEVELS)
    LEVELS.write_text(json.dumps(lv, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")
    p = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(p.read_text(encoding="utf-8"))
    nd["zones"].update({k: dict(v) for k, v in NODES.items()})
    p.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": "The Caverns of Time's open-world rares (60). ONE item per kill from the rare's four; item level 67. Hand-authored in tools/build_caverns_content.py."}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    env = {**os.environ, "PYTHONPATH": str(ROOT)}
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL, env=env)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT, env=env, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(RARES)} rares); {len(rows)} rare items; gathering on {', '.join(NODES)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
