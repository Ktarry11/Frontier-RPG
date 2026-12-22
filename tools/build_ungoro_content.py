#!/usr/bin/env python3
"""Un'Goro Crater's creatures: the three outside maps, their rares and rare loot, encounter tables, zone levels and
gathering. The Understory, the caves and the two dungeons come with their own builders. Idempotent.

    PYTHONPATH=. python3 tools/build_ungoro_content.py

docs/ungoro_brief.md. Kyle, 21 Dec 2026: 48-55, one map after another; Earth's real dinosaurs came through, the Titans'
crater woke up, and silithids are breaking in. The Basin (48-50) is the crater as it always was, the Terror Run (50-52)
is the piece of Montana and where the two kinds meet, and the Ridge (52-54) is the volcano and the hive.

SPRITES: Kyle's UG1 sheet for the dinosaurs, the tar, the bloodpetals and the Titans' drones; the game's own raptors,
gorillas, fire elementals, silithids and serpents for the rest.

THE NUMBERS are Desolace's (tools/build_desolace_content.py, whose kit and pool makers this uses): trash basic 4L - 10,
a rare's 9L - 30, rares at multiplier 1.8, one item a kill from four at the rare's level + 3.

After this: PYTHONPATH=. python3 tools/build_collection.py --write, so every new creature can drop its own look.
"""
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools import build_desolace_content as D  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, loot_audit)

RARE_LOOT = ROOT / "data/loot/ungoro_rare_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
BASIN, RUN, RIDGE, UNDER = "The Lakkari Basin", "The Terror Run", "Fire Plume Ridge", "The Understory"
ZONE_LEVELS = {BASIN: [48, 50], RUN: [50, 52], RIDGE: [52, 54], UNDER: [53, 55], "Marshal's Refuge": [48, 55]}

#: name -> (template, lo, hi, multiplier or None, sprite, kit shape, school, [ability names], where)
ROSTER = {
    # ================================================================ the Lakkari Basin (48-50)
    "Ravasaur Runner":        ("beast_fast", 48, 49, None, "raptor_1", "beast", "physical",
                               ["Bite", "Leaping Rake", "Sickle Wound"], BASIN),
    "Ravasaur Hunter":        ("beast_fast", 48, 49, None, "raptor_3", "beast", "nature",
                               ["Bite", "Flanking Leap", "Venom Spur"], BASIN),
    "Crater Stegodon":        ("beast_large", 48, 49, None, "ug_stegodon", "bruiser", "physical",
                               ["Tail Spikes", "Plated Charge", "Swept Legs"], BASIN),
    "Young Diemetradon":      ("beast_large", 48, 49, None, "ug_diemetradon", "bruiser", "fire",
                               ["Snap", "Sail Flare", "Sunblind"], BASIN),
    "Crater Pterrordax":      ("beast_fast", 49, 50, None, "ug_pterrordax", "beast", "physical",
                               ["Beak Strike", "Swooping Rake", "Barbed Tail"], BASIN),
    "Lakkari Tar Lurker":     ("elemental_bruiser", 49, 50, None, "ug_tar_lurker", "bruiser", "nature",
                               ["Grasping Tar", "Bubbling Heave", "Stuck Fast"], BASIN),
    "Lakkari Tar Beast":      ("elemental_bruiser", 49, 50, None, "ug_tar_beast", "bruiser", "nature",
                               ["Tar Fist", "Splattering Slam", "Coated in Tar"], BASIN),
    "Bloodpetal Lasher":      ("beast_large", 49, 50, None, "ug_bloodpetal", "beast", "nature",
                               ["Petal Bite", "Vine Whip", "Digestive Sap"], BASIN),
    "Bloodpetal Snapper":     ("beast_large", 48, 49, None, "ug_bloodpetal", "beast", "nature",
                               ["Snap", "Root Trip", "Sticky Pollen"], BASIN),
    "Lakkari Gorilla":        ("beast_large", 49, 50, None, "gorilla_1", "bruiser", "physical",
                               ["Heavy Fist", "Ground Pound", "Chest Beating"], BASIN),
    "Marsh Slitherer":        ("beast_fast", 49, 50, None, "serpent_1", "beast", "nature",
                               ["Fang", "Coiled Strike", "Marsh Venom"], BASIN),
    "Basin Sorting Drone":    ("elemental_caster", 49, 50, None, "ug_sorting_drone", "caster", "arcane",
                               ["Measuring Beam", "Clear the Area", "Marked as Unknown"], BASIN),
    "Crater Devilsaur":       ("beast_large", 50, 50, None, "ug_devilsaur", "bruiser", "physical",
                               ["Crushing Bite", "Terrifying Roar", "Shaken"], BASIN),
    # ---- the Basin's rares
    "Blackmouth":             ("elemental_bruiser", 50, 50, 1.8, "ug_tar_lurker", "rare", "nature",
                               ["Blackmouth's Grasp", "The Pit Heaves", "Pulled Under", "Everything It Swallowed"], BASIN),
    "Old Shingleback":        ("beast_large", 49, 49, 1.8, "ug_stegodon", "rare", "physical",
                               ["Shingleback's Tail", "Plates Rattling", "Flattened", "Too Old to Run"], BASIN),
    "The Vinemother":         ("beast_large", 50, 50, 1.8, "ug_bloodpetal", "rare", "nature",
                               ["The Vinemother's Bite", "Garden of Teeth", "Wrapped in Vines", "In Full Flower"], BASIN),
    "Drone Forty":            ("elemental_caster", 50, 50, 1.8, "ug_sorting_drone", "rare", "arcane",
                               ["Forty's Beam", "Sweep the Area", "Held for Inspection", "Recount"], BASIN),
    # ================================================================ the Terror Run (50-52)
    "Hell Creek Duckbill":    ("beast_large", 50, 51, None, "ug_parasaurolophus", "bruiser", "physical",
                               ["Forefoot Stamp", "Herd Rush", "Trampled"], RUN),
    "Bonehead Ram":           ("beast_large", 50, 51, None, "ug_pachycephalosaurus", "bruiser", "physical",
                               ["Head Butt", "Running Ram", "Seeing Stars"], RUN),
    "Hell Creek Triceratops": ("beast_large", 51, 52, None, "ug_triceratops", "bruiser", "physical",
                               ["Three Horns", "Frill Down, Charge", "Gored Off Your Feet"], RUN),
    "Hell Creek Ankylosaur":  ("beast_large", 51, 52, None, "ug_ankylosaurus", "bruiser", "physical",
                               ["Tail Club", "Wide Swing", "Broken Shin"], RUN),
    "Dakotaraptor":           ("beast_fast", 51, 52, None, "ug_dakotaraptor", "beast", "physical",
                               ["Bite", "Pinning Leap", "Opened Belly"], RUN),
    "Young Tyrant":           ("beast_large", 52, 52, None, "ug_tyrannosaurus", "bruiser", "physical",
                               ["Bone-Breaking Bite", "Shoulder Slam", "Knocked Sprawling"], RUN),
    "Rookery Quetzalcoatlus": ("beast_fast", 51, 52, None, "ug_quetzalcoatlus", "beast", "physical",
                               ["Spear Beak", "Wing Clap", "Stabbed Deep"], RUN),
    "Rookery Pterrordax":     ("beast_fast", 50, 51, None, "ug_pterrordax", "beast", "physical",
                               ["Beak Strike", "Swooping Rake", "Barbed Tail"], RUN),
    "Golakka Bather":         ("elemental_caster", 50, 51, None, "elemental_water", "caster", "frost",
                               ["Scalding Jet", "Boiling Burst", "Blistered"], RUN),
    "Springs Diemetradon":    ("beast_large", 50, 51, None, "ug_diemetradon", "bruiser", "fire",
                               ["Snap", "Sail Flare", "Sunblind"], RUN),
    "Run Ravasaur":           ("beast_fast", 50, 51, None, "raptor_2", "beast", "nature",
                               ["Bite", "Leaping Rake", "Venom Spur"], RUN),
    # THE TWO THAT WALK (world/roaming.py): never a dice roll, always somewhere on the map
    "King Mosh":              ("beast_large", 57, 57, 2.6, "ug_king_mosh", "rare", "physical",
                               ["Crown Breaker", "Tail Across the Trees", "The King's Roar", "Old Hunger"], BASIN),
    "The Duchess":            ("beast_large", 57, 57, 2.6, "ug_the_duchess", "rare", "physical",
                               ["Eleven Tons of Bite", "Shake the Plain", "Pinned Underfoot", "Sixty-Six Million Years"], RUN),
    "Run Devilsaur":          ("beast_large", 51, 52, None, "ug_devilsaur", "bruiser", "physical",
                               ["Crushing Bite", "Terrifying Roar", "Shaken"], RUN),
    "Pylon Sorting Drone":    ("elemental_caster", 51, 52, None, "ug_sorting_drone", "caster", "arcane",
                               ["Measuring Beam", "Clear the Area", "Marked for Removal"], RUN),
    "Way-Down Keeper":        ("elemental_bruiser", 51, 52, None, "titan_stone_keeper", "bruiser", "arcane",
                               ["Stone Palm", "Grinding Step", "Turned Away"], RUN),
    # ---- the Run's rares
    "Rampart":                ("beast_large", 52, 52, 1.8, "ug_triceratops", "rare", "physical",
                               ["Rampart's Horns", "Ground-Shaking Charge", "Lifted and Thrown", "Head of the Herd"], RUN),
    "Two Sisters' Mother":    ("beast_fast", 51, 51, 1.8, "ug_dakotaraptor", "rare", "physical",
                               ["The Mother's Claw", "Pack Tactics", "Pinned by the Shoulders", "Get Away From the Nest"],
                               RUN),
    "The Long Shadow":        ("beast_fast", 52, 52, 1.8, "ug_quetzalcoatlus", "rare", "physical",
                               ["The Shadow's Beak", "Forty Feet of Wing", "Carried Up, Dropped", "Out of the Sun"], RUN),
    "Pebblecount":            ("elemental_bruiser", 52, 52, 1.8, "titan_stone_keeper", "rare", "arcane",
                               ["Pebblecount's Fist", "Tally", "Set Aside", "Lost Count"], RUN),
    # ================================================================ Fire Plume Ridge (52-54)
    "Ridge Pterrordax":       ("beast_fast", 52, 53, None, "ug_pterrordax", "beast", "physical",
                               ["Beak Strike", "Swooping Rake", "Barbed Tail"], RIDGE),
    "Ridge Gorilla":          ("beast_large", 52, 53, None, "gorilla_2", "bruiser", "physical",
                               ["Heavy Fist", "Ground Pound", "Chest Beating"], RIDGE),
    "Ridge Devilsaur":        ("beast_large", 53, 54, None, "ug_devilsaur", "bruiser", "physical",
                               ["Crushing Bite", "Terrifying Roar", "Shaken"], RIDGE),
    "Ashfoot Ankylosaur":     ("beast_large", 53, 54, None, "ug_ankylosaurus", "bruiser", "fire",
                               ["Tail Club", "Ember-Throwing Swing", "Singed Shin"], RIDGE),
    "Plume Cinder":           ("elemental_caster", 52, 53, None, "elemental_fire_1", "caster", "fire",
                               ["Cinder Bolt", "Burst of Sparks", "Smouldering"], RIDGE),
    "Fire Run Scorcher":      ("elemental_bruiser", 53, 54, None, "elemental_fire_3", "bruiser", "fire",
                               ["Burning Fist", "Lava Splash", "Heat Haze"], RIDGE),
    "Living Slag":            ("elemental_bruiser", 53, 54, None, "elemental_fire_2", "bruiser", "fire",
                               ["Molten Swing", "Slag Burst", "Half Set"], RIDGE),
    "Cinder Tar Beast":       ("elemental_bruiser", 53, 54, None, "ug_tar_beast", "bruiser", "fire",
                               ["Burning Tar", "Splattering Slam", "Coated and Lit"], RIDGE),
    "Gorishi Worker":         ("beast_fast", 52, 53, None, "silithid_worker_1", "beast", "nature",
                               ["Mandibles", "Digging Rush", "Acid Dribble"], RIDGE),
    "Gorishi Wasp":           ("beast_fast", 53, 54, None, "wasp", "beast", "nature",
                               ["Sting", "Darting Sting", "Swelling Venom"], RIDGE),
    "Gorishi Reaver":         ("beast_large", 53, 54, None, "fe_silithid_ravager", "bruiser", "physical",
                               ["Scythe Claw", "Reaping Sweep", "Cut Down"], RIDGE),
    "Gorishi Tunneler":       ("beast_large", 53, 54, None, "fe_silithid_tunneler", "bruiser", "nature",
                               ["Shovel Claw", "Up From Below", "Loose Ground"], RIDGE),
    # ---- the Ridge's rares
    "Uhk'loc's Heir":         ("beast_large", 53, 53, 1.8, "gorilla_2", "rare", "physical",
                               ["The Heir's Fists", "Boulder Throw", "Slammed Flat", "The Whole Troop Watching"], RIDGE),
    "Gutterflame":            ("elemental_bruiser", 54, 54, 1.8, "elemental_fire_4", "rare", "fire",
                               ["Gutterflame's Touch", "Spill Over", "Caught in the Flow", "Fed by the Plume"], RIDGE),
    "Clutch-Lord Ssirk":      ("beast_large", 54, 54, 1.8, "fe_silithid_warrior", "rare", "nature",
                               ["Ssirk's Scythes", "Call the Clutch", "Resin Snare", "Below You Already"], RIDGE),
    "Clinkerback":            ("beast_large", 54, 54, 1.8, "ug_ankylosaurus", "rare", "fire",
                               ["Clinkerback's Club", "Shower of Embers", "Bowled Into the Ash", "Red-Hot Plates"], RIDGE),
    # ================================================================ the Understory (53-55)
    "Lampless Stalker":       ("beast_fast", 53, 54, None, "ug_lampless_stalker", "beast", "physical",
                               ["Blind Bite", "Leap at the Sound", "Ragged Wound"], UNDER),
    "Understory Mossback":    ("beast_large", 53, 54, None, "ug_mossback", "bruiser", "nature",
                               ["Slow Bite", "Shell Shove", "Glowing Spores"], UNDER),
    "Garden Moth":            ("beast_fast", 53, 54, None, "cs_lantern_moth", "beast", "nature",
                               ["Wing Buffet", "Glowing Dust", "Itching Scales"], UNDER),
    "Lamplit Bloodpetal":     ("beast_large", 53, 54, None, "ug_bloodpetal", "beast", "nature",
                               ["Petal Bite", "Vine Whip", "Digestive Sap"], UNDER),
    "Garden Sorting Drone":   ("elemental_caster", 53, 54, None, "ug_sorting_drone", "caster", "arcane",
                               ["Measuring Beam", "Clear the Area", "Marked for Removal"], UNDER),
    "Nursery Attendant":      ("elemental_caster", 53, 54, None, "cs_archive_sentinel", "caster", "arcane",
                               ["Attendant's Light", "Hush", "Kept Still"], UNDER),
    "Gallery Keeper":         ("elemental_bruiser", 54, 55, None, "titan_stone_keeper", "bruiser", "arcane",
                               ["Stone Palm", "Grinding Step", "Turned Away"], UNDER),
    "Blind Water Crocolisk":  ("beast_large", 53, 54, None, "crocolisk_1", "bruiser", "physical",
                               ["Blind Snap", "Death Roll", "Dragged Under"], UNDER),
    "Blind Water Crab":       ("beast_large", 53, 54, None, "crab_giant_2", "bruiser", "physical",
                               ["Pincer", "Shell Slam", "Pinned"], UNDER),
    "Pale Wood Spinner":      ("beast_fast", 53, 54, None, "spider_3", "beast", "nature",
                               ["Fang", "Dropped From Above", "Pale Venom"], UNDER),
    "Gorishi Wallbreaker":    ("beast_large", 54, 55, None, "fe_silithid_tunneler", "bruiser", "nature",
                               ["Shovel Claw", "Break Through", "Loose Ground"], UNDER),
    "Gorishi Vanguard":       ("beast_large", 54, 55, None, "fe_silithid_warrior", "bruiser", "physical",
                               ["Scythe Claw", "Reaping Sweep", "Cut Down"], UNDER),
    "Gorishi Swarmer":        ("beast_fast", 54, 55, None, "fe_silithid_swarmer", "beast", "nature",
                               ["Dive Sting", "Darting Cut", "Hive Venom"], UNDER),
    # ---- the Understory's rares
    "Moss-and-Lantern":       ("beast_large", 54, 54, 1.8, "ug_mossback", "rare", "nature",
                               ["Moss-and-Lantern's Bite", "Every Spore at Once", "Sat Upon", "Older Than the Lamps"], UNDER),
    "The One That Listens":   ("beast_fast", 55, 55, 1.8, "ug_lampless_stalker", "rare", "physical",
                               ["The Listener's Claws", "Not a Sound", "Pinned in the Dark", "It Heard That"], UNDER),
    "Attendant Zero":         ("elemental_caster", 55, 55, 1.8, "cs_archive_sentinel", "rare", "arcane",
                               ["Zero's Light", "Bedtime", "Tucked In", "Nobody Left to Mind"], UNDER),
    "Wall-Mother Zeshk":      ("beast_large", 55, 55, 1.8, "fe_boss_deep_mother", "rare", "nature",
                               ["Zeshk's Mandibles", "Hatch", "Sealed in Resin", "Half a Hive Behind Her"], UNDER),
}
WALKERS = {"King Mosh", "The Duchess"}         # listed at weight 0: world/roaming.py puts them on the map
RARES = {n for n, r in ROSTER.items() if r[3]}

BASIN_OPEN = {"King Mosh": 0, "Ravasaur Runner": 4, "Crater Stegodon": 3, "Young Diemetradon": 3, "Bloodpetal Snapper": 2}
RUN_OPEN = {"The Duchess": 0, "Run Ravasaur": 4, "Springs Diemetradon": 3, "Rookery Pterrordax": 2, "Run Devilsaur": 1}
RIDGE_OPEN = {"King Mosh": 0, "Ridge Gorilla": 4, "Ridge Pterrordax": 3, "Ridge Devilsaur": 1}
UNDER_OPEN = {"Lampless Stalker": 3, "Blind Water Crab": 3, "Pale Wood Spinner": 2}
#: map subzone -> its table (None = safe)
TABLES = {
    BASIN: {"open_zone": BASIN_OPEN, "subzones": {
        "The Slope": {"Ravasaur Runner": 4, "Crater Stegodon": 3, "Young Diemetradon": 2},
        "The Lakkari Tar Pits": {"Lakkari Tar Lurker": 4, "Lakkari Tar Beast": 4, "Crater Pterrordax": 2, "Blackmouth": 0},
        "The Refuge's Gate": None,
        "The First Pylon": {"Basin Sorting Drone": 5, "Ravasaur Hunter": 2, "Drone Forty": 0},
        "The Bloodpetal Hollow": {"Bloodpetal Lasher": 5, "Bloodpetal Snapper": 4, "The Vinemother": 0},
        "The Marshlands": {"Marsh Slitherer": 4, "Lakkari Gorilla": 4, "Crater Stegodon": 2, "Old Shingleback": 0},
        "The Great Nest": {"Ravasaur Hunter": 3, "Crater Devilsaur": 2, "Crater Pterrordax": 3}}},
    RUN: {"open_zone": RUN_OPEN, "subzones": {
        "Hell Creek": {"Hell Creek Duckbill": 4, "Bonehead Ram": 3, "Hell Creek Triceratops": 3, "Dakotaraptor": 2,
                       "Rampart": 0},
        "The Golakka Springs": {"Golakka Bather": 4, "Springs Diemetradon": 4, "Run Ravasaur": 2},
        "The Rookery": {"Rookery Quetzalcoatlus": 4, "Rookery Pterrordax": 4, "The Long Shadow": 0},
        "The Duchess's Ground": {"Dakotaraptor": 4, "Young Tyrant": 2, "Hell Creek Ankylosaur": 3, "Two Sisters' Mother": 0},
        "Cutbank Camp": None,
        "The Second Pylon": {"Pylon Sorting Drone": 5, "Hell Creek Ankylosaur": 2, "Pebblecount": 0},
        "The Old Way Down": {"Way-Down Keeper": 4, "Pylon Sorting Drone": 3}}},
    RIDGE: {"open_zone": RIDGE_OPEN, "subzones": {
        "The Plume": {"Plume Cinder": 4, "Fire Run Scorcher": 3, "Ridge Pterrordax": 2, "Uhk'loc's Heir": 0},
        "The Fire Runs": {"Fire Run Scorcher": 4, "Living Slag": 4, "Plume Cinder": 2, "Gutterflame": 0},
        "The Cinder Fields": {"Ashfoot Ankylosaur": 4, "Cinder Tar Beast": 4, "Living Slag": 3, "Clinkerback": 0},
        "The Third Pylon": {"Ridge Gorilla": 3, "Ridge Devilsaur": 2, "Ridge Pterrordax": 3},
        "The Slithering Scar": {"Gorishi Worker": 3, "Gorishi Wasp": 3, "Gorishi Reaver": 4, "Gorishi Tunneler": 4,
                                "Clutch-Lord Ssirk": 0},
        "The Silithus Pass": {"Gorishi Worker": 4, "Gorishi Wasp": 3, "Ridge Gorilla": 2}}},
    UNDER: {"open_zone": UNDER_OPEN, "subzones": {
        "The Old Stair": {"Garden Sorting Drone": 4, "Garden Moth": 3},
        "The Lamp Garden": {"Garden Moth": 4, "Lamplit Bloodpetal": 4, "Garden Sorting Drone": 2},
        "Lampside Camp": None,
        "The Nursery": {"Nursery Attendant": 5, "Gallery Keeper": 2, "Attendant Zero": 0},
        "The Hall Door": {"Gallery Keeper": 4, "Garden Sorting Drone": 3},
        "The Blind Water": {"Blind Water Crocolisk": 4, "Blind Water Crab": 4},
        "The Moss Fields": {"Understory Mossback": 5, "Garden Moth": 3, "Moss-and-Lantern": 0},
        "The Pale Wood": {"Lampless Stalker": 5, "Pale Wood Spinner": 4, "The One That Listens": 0},
        "The Long Gallery": {"Gallery Keeper": 4, "Garden Sorting Drone": 4},
        "The Broken Wall": {"Gorishi Wallbreaker": 4, "Gorishi Vanguard": 4, "Gorishi Swarmer": 4, "Wall-Mother Zeshk": 0}}},
}
BANDS = {BASIN: (48, 50), RUN: (50, 52), RIDGE: (52, 54), UNDER: (53, 55)}

#: rare -> four (name, slot, suffix, (a|w, type) or None, template)
RARE_POOLS = {
    "King Mosh": [
        ("Tooth of King Mosh", "trinket", "of the Assassin", None, "agi_physical"),
        ("The King's Spined Mantle", "shoulder", "of the Ramparts", ("a", "plate"), "str_physical"),
        ("Moshhide Moccasins", "feet", "of the Restorer", ("a", "leather"), "spi_healer"),
        ("Staff of the Long Walk", "two_hand", "of the Pyre", ("w", "staff"), "int_caster")],
    "The Duchess": [
        ("Eye of the Duchess", "trinket", "of the Witchfire", None, "int_caster"),
        ("Duchess-Bitten Greataxe", "two_hand", "of the Executioner", ("w", "axe_2h"), "str_physical"),
        ("Great-Grandmother's Mail Leggings", "legs", "of the Longbow", ("a", "mail"), "agi_physical"),
        ("Ring of the Last Summer", "ring", "of the Dawn", None, "spi_healer")],
    "Blackmouth": [
        ("Tar-Sealed Breastplate", "chest", "of the Unbroken", ("a", "plate"), "str_physical"),
        ("Pit-Swallowed Signet", "ring", "of the Witchfire", None, "int_caster"),
        ("Blackmouth's Slick Handwraps", "hands", "of the Viper", ("a", "leather"), "agi_physical"),
        ("Bone Drawn From the Pit", "main_hand", "of the Lifebloom", ("w", "mace_1h"), "spi_healer")],
    "Old Shingleback": [
        ("Shingleback Shield-Plate", "off_hand", "of the Ramparts", ("w", "shield"), "str_physical"),
        ("Marsh-Softened Leggings", "legs", "of the Restorer", ("a", "leather"), "spi_healer"),
        ("Tail-Spike Dirk", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Hood of Wet Ferns", "head", "of the Torrent", ("a", "cloth"), "int_caster")],
    "The Vinemother": [
        ("Vinemother's Living Staff", "two_hand", "of the Oracle", ("w", "staff"), "spi_healer"),
        ("Garland of Small Teeth", "neck", "of the Pyre", None, "int_caster"),
        ("Thorn-Laced Hauberk", "chest", "of the Stormcaller", ("a", "mail"), "agi_int_hybrid"),
        ("Petal-Stained Bracers", "wrist", "of the Quickblade", ("a", "leather"), "agi_physical")],
    "Drone Forty": [
        ("Forty's Focusing Lens", "off_hand", "of the Moon", None, "int_caster"),
        ("Measured Stone Sabatons", "feet", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Ring of the Miscount", "ring", "of the Hierophant", None, "spi_healer"),
        ("Pylon-Lit Mantle", "shoulder", "of the Hourglass", ("a", "cloth"), "int_caster")],
    "Rampart": [
        ("Rampart's Broken Horn", "two_hand", "of the Executioner", ("w", "polearm"), "str_physical"),
        ("Frill-Hide Spaulders", "shoulder", "of the Longbow", ("a", "mail"), "agi_physical"),
        ("Hell Creek River Beads", "neck", "of the Dawn", None, "spi_healer"),
        ("Herdleader's Cord", "waist", "of the Tempest", ("a", "cloth"), "int_caster")],
    "Two Sisters' Mother": [
        ("The Mother's Toe Claw", "main_hand", "of the Nightstalker", ("w", "fist_weapon"), "agi_physical"),
        ("Hawk-Feather Cloak", "back", "of the Swift Hand", ("a", "cloth"), "spi_healer"),
        ("Nest-Lined Slippers", "feet", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Pinfeather Jerkin", "chest", "of the Thornhide", ("a", "leather"), "agi_physical")],
    "The Long Shadow": [
        ("Spear-Beak Longbow", "ranged", "of the Longbow", ("w", "bow"), "agi_physical"),
        ("Wing-Membrane Robe", "chest", "of the Tempest", ("a", "cloth"), "int_caster"),
        ("High Rookery Helm", "head", "of the Tinkerer", ("a", "mail"), "agi_int_hybrid"),
        ("Shadow-Crossed Handwraps", "hands", "of the Dawn", ("a", "cloth"), "spi_healer")],
    "Pebblecount": [
        ("Pebblecount's Tally Stone", "off_hand", "of the Physician", None, "spi_healer"),
        ("Set-Aside Greaves", "legs", "of the Sentinel", ("a", "plate"), "str_physical"),
        ("Runestitched Sash", "waist", "of the Torrent", ("a", "cloth"), "int_caster"),
        ("Grinding-Step Boots", "feet", "of the Lifebloom", ("a", "mail"), "spi_healer")],
    "Uhk'loc's Heir": [
        ("The Heir's Fur Shoulders", "shoulder", "of the Beastmaster", ("a", "leather"), "agi_physical"),
        ("Boulder-Thrower's Grips", "hands", "of the Dawn", ("a", "mail"), "spi_healer"),
        ("Troop-Leader's Great Club", "two_hand", "of the Unbroken", ("w", "mace_2h"), "str_physical"),
        ("Ridge Fig Pendant", "neck", "of the Nightstalker", None, "agi_physical")],
    "Gutterflame": [
        ("Gutterflame's Last Ember", "main_hand", "of the Pyre", ("w", "sword_1h"), "int_caster"),
        ("Slag-Splashed Vambraces", "wrist", "of the Executioner", ("a", "plate"), "str_physical"),
        ("Heat-Cracked Band", "ring", "of the Quickblade", None, "agi_physical"),
        ("Ash-Walker's Trousers", "legs", "of the Oracle", ("a", "cloth"), "spi_healer")],
    "Clutch-Lord Ssirk": [
        ("Ssirk's Severed Scythe", "main_hand", "of the Viper", ("w", "axe_1h"), "agi_physical"),
        ("Resin-Set Pauldrons", "shoulder", "of the Ramparts", ("a", "plate"), "str_physical"),
        ("Clutch-Shell Cowl", "head", "of the Restorer", ("a", "leather"), "spi_healer"),
        ("Humming Chitin Belt", "waist", "of the Stormcaller", ("a", "mail"), "agi_int_hybrid")],
    "Clinkerback": [
        ("Clinkerback's Tail Club", "main_hand", "of the Warmonger", ("w", "mace_1h"), "str_physical"),
        ("Ember-Plate Helm", "head", "of the Crusade", ("a", "plate"), "str_int_hybrid"),
        ("Cinder Field Gloves", "hands", "of the Witchfire", ("a", "cloth"), "int_caster"),
        ("Scoria-Weighted Boots", "feet", "of the Thornhide", ("a", "leather"), "agi_physical")],
    "Moss-and-Lantern": [
        ("Lantern-Moss Shield", "off_hand", "of the Bulwark", ("w", "shield"), "str_physical"),
        ("Spore-Lit Cowl", "head", "of the Lifebloom", ("a", "cloth"), "spi_healer"),
        ("Mossback Trail Belt", "waist", "of the Falcon", ("a", "leather"), "agi_physical"),
        ("Glow-Cap Pendant", "neck", "of the Moon", None, "int_caster")],
    "The One That Listens": [
        ("The Listener's Whisker-Bow", "ranged", "of the Longbow", ("w", "bow"), "agi_physical"),
        ("Pale-Skin Jerkin", "chest", "of the Nightstalker", ("a", "leather"), "agi_physical"),
        ("Not-a-Sound Slippers", "feet", "of the Swift Hand", ("a", "cloth"), "spi_healer"),
        ("Echoless Sabatons", "feet", "of the Champion", ("a", "plate"), "str_physical")],
    "Attendant Zero": [
        ("Zero's Night-Light", "off_hand", "of the Archmage", None, "int_caster"),
        ("Nursery Keeper's Robe", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Cradle-Glass Ring", "ring", "of the Vanquisher", None, "str_physical"),
        ("Attendant's Mail Gloves", "hands", "of the Tidecaller", ("a", "mail"), "int_caster")],
    "Wall-Mother Zeshk": [
        ("Zeshk's Mandible", "main_hand", "of the Berserker", ("w", "axe_1h"), "str_physical"),
        ("Wall-Mother's Carapace", "chest", "of the Soldier", ("a", "plate"), "str_physical"),
        ("Hatchling-Silk Mantle", "shoulder", "of the Void", ("a", "cloth"), "int_caster"),
        ("Resin-Drop Signet", "ring", "of the Oracle", None, "spi_healer")],
}

#: gathering (tools/qa_gathering_legality.py holds the tiers to the band)
NODES = {
    "the_lakkari_basin": {"slots": 26, "active_percent": 0.42, "table": {
        "herb_sungrass": 3, "herb_golden_sansam": 3, "herb_blindweed": 3, "herb_dreamfoil": 2,
        "ore_thorium": 3, "ore_truesilver": 2, "ore_mithril": 2, "wood_starleaf_tree": 3, "wood_bloodwood_tree": 2}},
    "the_terror_run": {"slots": 26, "active_percent": 0.42, "table": {
        "herb_sungrass": 3, "herb_golden_sansam": 3, "herb_dreamfoil": 3, "herb_blindweed": 2,
        "ore_thorium": 4, "ore_truesilver": 1, "ore_ashen_steel": 2, "wood_starleaf_tree": 3, "wood_stormoak_tree": 2}},
    "fire_plume_ridge": {"slots": 26, "active_percent": 0.42, "table": {
        "herb_firebloom": 3, "herb_dreamfoil": 3, "herb_golden_sansam": 2,
        "ore_thorium": 4, "ore_dark_iron": 3, "ore_ashen_steel": 2, "wood_emberwood_stump": 3, "wood_ebonthorn_stump": 2}},
    "the_understory": {"slots": 22, "active_percent": 0.42, "table": {
        "herb_blindweed": 4, "herb_dreamfoil": 3, "herb_golden_sansam": 1,
        "ore_thorium": 4, "ore_ashen_steel": 3, "ore_truesilver": 1}},
}
FISH = {"slots": 6, "active_percent": 0.6, "table": {"fish_sunscale_salmon": 3, "fish_nightfin_snapper": 3,
                                                      "fish_redgill": 2, "fish_stonescale_eel": 1}}


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if not p.endswith("ungoro_rare_loot.json"):
            names.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8", errors="ignore")))
    return names


def check(rare_loot):
    from tools import handbuilt_ungoro_basin as A, handbuilt_ungoro_run as B, handbuilt_ungoro_ridge as C
    from tools import handbuilt_ungoro_understory as U
    import creature_sprites as CS
    bad = []
    named = set()
    for zone, mod in ((BASIN, A), (RUN, B), (RIDGE, C), (UNDER, U)):
        t = TABLES[zone]
        declared = {s[0] for s in mod.SUBZONES}
        if set(t["subzones"]) != declared:
            bad.append(f"{zone} subzones disagree with the map: {sorted(set(t['subzones']) ^ declared)}")
        lo, hi = BANDS[zone]
        for sz, table in [("open", t["open_zone"])] + list(t["subzones"].items()):
            named |= set(table or {})
            for n in table or {}:
                r = ROSTER[n]
                if n in WALKERS:
                    continue            # above the map on purpose, and King Mosh walks two of them
                if r[1] < lo or r[2] > hi or r[8] != zone:
                    bad.append(f"{zone} / {sz}: {n} is {r[1]}-{r[2]} and rostered to {r[8]}")
    if named != set(ROSTER):
        bad.append(f"tables and roster differ: {sorted(named ^ set(ROSTER))}")
    if set(RARE_POOLS) != RARES:
        bad.append(f"rare pools and rares differ: {sorted(set(RARE_POOLS) ^ RARES)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        if not (ROOT / "assets/creatures" / f"{r[4]}.png").exists():
            bad.append(f"{name}'s sprite {r[4]} is not on disk")
        prev = existing.get(name)
        if prev and (prev.get("ability_kit"), prev.get("template")) != (kit_slug(name), r[0]) or \
                prev and abs(prev["level_range"][1] - r[2]) > 2:      # the kit id alone let a namesake through once
            bad.append(f"{name} is already a different creature in creatures.json")
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
    names = [i["name"] for v in rare_loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    clash = sorted(set(names) & _other_item_names())
    if dup or clash:
        bad.append(f"item names: twice here {dup}, used elsewhere {clash}")
    return bad


SPRITE_HEAD = "    # UN'GORO CRATER (generated by tools/build_ungoro_content.py; do not edit by hand)\n"
SPRITE_FOOT = "    # end of Un'Goro\n"


def write_sprite_rules(roster=None):
    """Each creature's exact name -> its art, at the top of creature_sprites.py's rules."""
    import re
    p = ROOT / "creature_sprites.py"
    s = p.read_text(encoding="utf-8")
    block = SPRITE_HEAD + "".join(f'    (r"^{re.escape(n)}$", "{r[4]}"),\n' for n, r in (roster or ROSTER).items()) + SPRITE_FOOT
    if SPRITE_HEAD in s:
        a, b = s.index(SPRITE_HEAD), s.index(SPRITE_FOOT) + len(SPRITE_FOOT)
        s = s[:a] + block + s[b:]
    else:
        s = s.replace("_RULES = [\n", "_RULES = [\n" + block, 1)
    p.write_text(s, encoding="utf-8")


def main():
    write_sprite_rules()
    D.ROSTER = ROSTER                    # Desolace's kit maker reads its module's roster
    rare_loot, rows = D._make_pool(RARE_POOLS, lambda n: ROSTER[n][2] + 3, "ung_")
    bad = check(rare_loot) + loot_audit(rows)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        if name in WALKERS:
            e["tune"] = {"health": 2.0, "damage": 6.5}       # a party of five at 55, not one hero (21 Dec 2026)
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): D.kit(n) for n in ROSTER}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    indent, newline = _detect_format(enc, raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: ({"name": s, "safe": True, "creatures": {}} if c is None else
                                 {"name": s, "creatures": dict(c)}) for s, c in table["subzones"].items()}
    ENCOUNTERS.write_text(json.dumps(enc, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")

    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    indent, newline = _detect_format(lv, raw)
    lv["zones"].update(ZONE_LEVELS)
    LEVELS.write_text(json.dumps(lv, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    for key, pool in NODES.items():
        nd["zones"][key] = dict(pool, fishing=dict(FISH))
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    out = {"_notes": ("Un'Goro's open-world rares (48-54). ONE item per kill from the rare's four; item_level = the "
                      "rare's level + 3. Hand-authored in tools/build_ungoro_content.py.")}
    out.update(rare_loot)
    RARE_LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(RARES)} rares); {len(rows)} rare items; gathering on {', '.join(NODES)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
